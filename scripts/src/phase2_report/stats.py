"""Stage stats: every table and statistic the wiki shows, as one CSV file each, from the published tables and the patient data."""

from __future__ import annotations

import argparse
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
from scipy.stats import chi2_contingency

from src.phase0_dataset_builder.sources import NDB_METADATA, SEVERITY
from src.phase1_folds.clusters import load_embeddings, reduce_embeddings
from src.phase1_folds.embeddings import EMBEDDINGS
from src.phase1_folds.folds import add_patch_attributes, original_folds
from src.utils.logger import logger


TABLES = Path("results/phase0/dataset_tables")
FOLDS = Path("results/phase1/folds")
CLUSTERS = Path("results/phase1/clusters/patch_clusters.csv")
OUTPUT_DIR = Path("results/phase2/tables")
LARGEST_GROUPS = 12  # the case groups shown patch by patch in the chart of how the folds divide a patient
RANDOM_DRAWS = 20  # random divisions of the patches, averaged, as the level that no structure gives
SEED = 42
LABELS = [diagnosis.value for diagnosis, _ in sorted(SEVERITY.items(), key=lambda item: item[1])]  # from least to most severe
PATCH_SIDE = 512
NDB_VARIABLES = ["diagnosis", "gender", "age_group", "skin_color", "localization", "tobacco_use", "alcohol_consumption", "sun_exposure"]
NDB_LISTED_VALUES = 8  # a column with at most this many distinct values is listed with them in the column table
UNITS = {"cases": "case_pseudonym", "case groups": "case_group", "parent pictures": "histopath_id", "groups of related pictures": "picture_group"}
FOLD_VARIABLES = {"patch label": "patch_diagnosis", "NDB-UFES diagnosis": "ndb", "gender": "gender", "age group": "age_group", "morphology cluster": "morph_cluster"}
PATCH_VARIABLES = {"patch label": "patch_diagnosis", "NDB-UFES diagnosis": "ndb", "gender": "gender", "age group": "age_group", "morphology cluster": "morph_cluster", "SAB folder": "sab_folder"}


def cramers_v(first: pd.Series, second: pd.Series) -> float:
    """How strongly two categorical variables are tied, from 0 (not at all) to 1 (one decides the other): Cramér's V of their counts."""
    table = pd.crosstab(first, second)
    smaller = min(table.shape) - 1
    if smaller == 0:
        return float("nan")
    chi2 = chi2_contingency(table, correction=False)[0]
    return float(np.sqrt(chi2 / (table.to_numpy().sum() * smaller)))


def correlation_matrix(frame: pd.DataFrame, columns: dict[str, str]) -> pd.DataFrame:
    """Cramér's V between every two variables; ``columns`` maps the name shown to the column of ``frame``."""
    matrix = pd.DataFrame({a: {b: round(cramers_v(frame[columns[a]], frame[columns[b]]), 3) for b in columns} for a in columns})
    return matrix.rename_axis("variable").reset_index()


def fold_sets(assignments: pd.DataFrame) -> dict[str, pd.Series]:
    """patch id -> fold, for the new folds and for the original folds."""
    original = original_folds()  # every P-NDB-UFES patch; only those in the tables here are compared
    return {"new folds": assignments[assignments["fold"] != ""].set_index("patch_id")["fold"], "original folds": original[original.index.isin(assignments["patch_id"])]}


def fold_balance(patch: pd.DataFrame, sets: dict[str, pd.Series]) -> pd.DataFrame:
    """For each value of each balanced variable: how far apart the folds are, as the share of the patches of the fold that have it
    in the fold with the highest share minus the fold with the lowest, in percentage points."""
    rows = []
    for name, folds in sets.items():
        frame = patch[patch["patch_id"].isin(folds.index)].assign(fold=lambda f: f["patch_id"].map(folds))
        for variable, column in FOLD_VARIABLES.items():
            shares = pd.crosstab(frame["fold"], frame[column], normalize="index") * 100
            rows += [{"fold_set": name, "variable": variable, "value": value, "spread_points": round(float(shares[value].max() - shares[value].min()), 1)} for value in shares.columns]
    return pd.DataFrame(rows)


def fold_spread(patch: pd.DataFrame, sets: dict[str, pd.Series]) -> pd.DataFrame:
    """For each kind of unit: how many units have their patches in one fold, in two folds, and so on."""
    rows = []
    for name, folds in sets.items():
        frame = patch[patch["patch_id"].isin(folds.index)].assign(fold=lambda f: f["patch_id"].map(folds))
        for unit, column in UNITS.items():
            in_folds = frame.groupby(column)["fold"].nunique().value_counts()
            rows += [{"fold_set": name, "unit": unit, "folds": int(count), "units": int(units)} for count, units in sorted(in_folds.items())]
    return pd.DataFrame(rows)


def largest_groups(patch: pd.DataFrame, sets: dict[str, pd.Series]) -> pd.DataFrame:
    """For the largest case groups: how many of their patches are in each fold, for the new folds and the original folds."""
    largest = patch["case_group"].value_counts().head(LARGEST_GROUPS).index
    rows = []
    for name, folds in sets.items():
        frame = patch[patch["case_group"].isin(largest)].assign(fold=lambda f: f["patch_id"].map(folds))
        counts = frame.dropna(subset=["fold"]).groupby(["case_group", "fold"]).size()
        rows += [{"fold_set": name, "case_group": group, "fold": fold, "patches": int(n)} for (group, fold), n in counts.items()]
    return pd.DataFrame(rows)


def pair_distances(distance: np.ndarray, folds: np.ndarray) -> dict[tuple[int, int], float]:
    """The energy distance between every two folds, on the distances between all the patches: 0 when two folds cover the space in the same way, larger the more differently."""
    names = sorted(set(folds))
    rows = {name: np.flatnonzero(folds == name) for name in names}
    within = {name: distance[np.ix_(rows[name], rows[name])].mean() for name in names}
    return {
        (a, b): float(np.sqrt(max(2 * distance[np.ix_(rows[names[a]], rows[names[b]])].mean() - within[names[a]] - within[names[b]], 0)))
        for a, b in combinations(range(len(names)), 2)
    }


def fold_distances(embeddings: Path, patch_table: Path, sets: dict[str, pd.Series]) -> pd.DataFrame:
    """How far apart the folds are in the plane of the first two PCA components of the patch embeddings, for the new folds, the original folds and random divisions."""
    patch_ids, matrix = load_embeddings(embeddings, patch_table)
    coordinates = pd.DataFrame(reduce_embeddings(matrix, 2), index=patch_ids)
    rows = []
    for name, folds in sets.items():
        known = coordinates.index.intersection(folds.index)
        points, labels = coordinates.loc[known].to_numpy(), folds.loc[known].to_numpy()
        for (a, b), value in pair_distances(cdist(points, points), labels).items():
            rows.append({"fold_set": name, "fold_a": sorted(set(labels))[a], "fold_b": sorted(set(labels))[b], "distance": value})
    known = coordinates.index.intersection(sets["new folds"].index)
    points, sizes = coordinates.loc[known].to_numpy(), sets["new folds"].loc[known].value_counts().sort_index().to_numpy()
    distance, rng = cdist(points, points), np.random.default_rng(SEED)
    draws = [pair_distances(distance, rng.permutation(np.repeat(np.arange(len(sizes)), sizes))) for _ in range(RANDOM_DRAWS)]
    rows += [{"fold_set": "random division", "fold_a": str(a), "fold_b": str(b), "distance": float(np.mean([draw[(a, b)] for draw in draws]))} for (a, b) in draws[0]]
    table = pd.DataFrame(rows)
    table["distance"] = table["distance"].round(2)
    return table


def overlapping_patches(patch: pd.DataFrame, sets: dict[str, pd.Series], shares=(0.25, 0.5, 0.75)) -> pd.DataFrame:
    """Pairs of patches from one parent picture that share at least the given part of their area, how many such pairs are in different folds,
    and the same counted in patches: those with such a neighbour, and those whose such neighbour is in another fold."""
    pairs = []
    for _, group in patch.groupby("histopath_id"):
        x, y = group["x"].astype(int).to_numpy(), group["y"].astype(int).to_numpy()
        first, second = np.triu_indices(len(group), k=1)
        shared = np.clip(PATCH_SIDE - np.abs(x[first] - x[second]), 0, None) * np.clip(PATCH_SIDE - np.abs(y[first] - y[second]), 0, None) / PATCH_SIDE**2
        ids = group["patch_id"].to_numpy()
        pairs.append(pd.DataFrame({"a": ids[first], "b": ids[second], "shared": shared}))
    pairs = pd.concat(pairs)
    rows = []
    for name, folds in sets.items():
        known = pairs[pairs["a"].isin(folds.index) & pairs["b"].isin(folds.index)]
        different = known["a"].map(folds).to_numpy() != known["b"].map(folds).to_numpy()
        for share in shares:
            chosen = known["shared"].to_numpy() >= share
            near, far = known[chosen], known[chosen & different]
            rows.append({"fold_set": name, "shared_area_at_least": f"{share:.0%}", "pairs": int(chosen.sum()), "pairs_in_different_folds": int((chosen & different).sum()),
                         "share_in_different_folds": round(float((chosen & different).sum() / max(chosen.sum(), 1)), 4),
                         "patches": len(folds), "patches_with_neighbour": len(set(near["a"]) | set(near["b"])), "patches_in_different_folds": len(set(far["a"]) | set(far["b"]))})
    return pd.DataFrame(rows)


def ndb_tables(metadata: pd.DataFrame, picture: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """The NDB-UFES images: what is in them, and how the diagnosis relates to the patient data. The unit is the image."""
    distributions = pd.DataFrame([
        {"variable": variable, "value": value, "images": int(count), "share": round(count / len(metadata), 4)}
        for variable in NDB_VARIABLES for value, count in metadata[variable].replace("", "missing").value_counts().items()
    ])
    with_patches = set(picture.loc[picture["n_patches"].astype(int) > 0, "ndb_origin_id"]) - {""}
    origin = metadata["path"].map(lambda path: Path(path).stem)
    glance = pd.DataFrame([
        {"item": "images", "value": len(metadata)}, {"item": "patients", "value": metadata["patient_id"].nunique()},
        {"item": "lesions", "value": metadata["lesion_id"].nunique()}, {"item": "images with patches in P-NDB-UFES", "value": int(origin.isin(with_patches).sum())},
        {"item": "images without patches", "value": int((~origin.isin(with_patches)).sum())},
    ])
    patched = pd.crosstab(metadata["diagnosis"], origin.isin(with_patches).map({True: "with patches", False: "without patches"})).reindex(LABELS).fillna(0).astype(int).reset_index()
    correlations = correlation_matrix(metadata.replace("", "missing"), {variable: variable for variable in NDB_VARIABLES})
    columns = pd.DataFrame([
        {"column": column, "filled": int((metadata[column] != "").sum()), "values": ", ".join(sorted(set(metadata[column]) - {""})) if metadata[column].nunique() <= NDB_LISTED_VALUES else f"{metadata[column].nunique()} distinct"}
        for column in metadata.columns
    ])
    return {"ndb_at_a_glance": glance, "ndb_columns": columns, "ndb_distributions": distributions, "ndb_images_with_patches": patched, "ndb_correlations": correlations}


def picture_tables(patch: pd.DataFrame, picture: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """The parent pictures: patches per picture, SAB folder against the NDB-UFES diagnosis, and how related pictures differ in zoom."""
    sizes = patch.groupby("histopath_id").size()
    summaries = [{"pictures": "pictures with patches", "count": len(sizes), "mean": round(float(sizes.mean()), 1), "median": float(sizes.median()), "q1": float(sizes.quantile(0.25)), "q3": float(sizes.quantile(0.75)), "smallest": int(sizes.min()), "largest": int(sizes.max())}]
    in_both = picture[picture["datasets"] == "ndb+sab"]
    folder_vs_diagnosis = pd.crosstab(in_both["sab_folders"], in_both["ndb_diagnosis"]).reindex(columns=LABELS, fill_value=0).reset_index()
    pairs, published = {}, set(picture["histopath_id"])
    for row in picture.itertuples():
        for part in filter(None, row.overlap_with_group.split(" | ")):
            other, values = part.split(": ")
            if other not in published:  # a related picture only in SAB is not published
                continue
            seen = dict(item.split("=") for item in values.split())
            key = tuple(sorted((row.histopath_id, other)))
            if key not in pairs:
                scale = float(seen["scale"])
                pairs[key] = {"picture_a": key[0], "picture_b": key[1], "zoom_factor": round(max(scale, 1 / scale), 2), "zoomed": max(scale, 1 / scale) > 1.25}
    return {"patches_per_picture": pd.DataFrame(summaries), "sab_folder_vs_diagnosis": folder_vs_diagnosis, "related_pictures": pd.DataFrame(pairs.values())}


def label_noise_tables(patch: pd.DataFrame, picture: pd.DataFrame, sets: dict[str, pd.Series]) -> dict[str, pd.DataFrame]:
    """Where the patch label and the NDB-UFES diagnosis of its picture disagree: by diagnosis, by picture, by fold, and the related pictures that disagree."""
    relation = patch.groupby(["ndb", "patch_diagnosis"]).agg(patches=("patch_id", "size"), relation=("patch_vs_picture_diagnosis", "first")).reset_index()
    relation["share_of_diagnosis"] = (relation["patches"] / relation.groupby("ndb")["patches"].transform("sum")).round(4)
    order = {name: rank for rank, name in enumerate(LABELS)}
    matrix = relation.sort_values(["ndb", "patch_diagnosis"], key=lambda column: column.map(order)).rename(columns={"ndb": "ndb_diagnosis", "patch_diagnosis": "patch_label"})

    per_picture = patch.groupby("histopath_id").agg(ndb_diagnosis=("ndb", "first"), patches=("patch_id", "size"), more_severe=("patch_vs_picture_diagnosis", lambda s: int((s == "patch_more_severe").sum())))
    per_picture = per_picture[per_picture["more_severe"] > 0].assign(share_more_severe=lambda f: (f["more_severe"] / f["patches"]).round(4))
    per_picture = per_picture.sort_values(["more_severe", "share_more_severe"], ascending=False).reset_index()

    rows = []
    for name, folds in sets.items():
        frame = patch[patch["patch_id"].isin(folds.index)].assign(fold=lambda f: f["patch_id"].map(folds))
        for fold, group in frame.groupby("fold"):
            counts = group["patch_vs_picture_diagnosis"].value_counts()
            rows.append({"fold_set": name, "fold": fold, "patches": len(group), **{key: int(counts.get(key, 0)) for key in ("match", "patch_less_severe", "patch_more_severe")}})
    per_fold = pd.DataFrame(rows)
    per_fold["share_more_severe"] = (per_fold["patch_more_severe"] / per_fold["patches"]).round(4)

    conflicts = picture.loc[picture["group_conflicts"] != "", ["histopath_id", "picture_group", "sab_folders", "ndb_diagnosis", "n_patches", "patch_diagnoses", "group_conflicts"]]
    return {"label_noise_matrix": matrix, "more_severe_per_picture": per_picture, "label_noise_per_fold": per_fold, "group_conflicts": conflicts.sort_values(["picture_group", "histopath_id"])}


def run_stats(args: argparse.Namespace) -> dict:
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    patch_table = pd.read_csv(args.tables / "patch_table_public.csv", dtype=str, keep_default_na=False)
    picture = pd.read_csv(args.tables / "picture_table_public.csv", dtype=str, keep_default_na=False)
    assignments = pd.read_csv(args.folds / "fold_assignments.csv", dtype=str, keep_default_na=False)
    metadata = pd.read_csv(args.ndb_metadata, dtype=str, keep_default_na=False)
    patch = add_patch_attributes(patch_table, args.ndb_metadata, args.clusters, "cluster_k3")
    patch["ndb"] = patch["ndb_diagnosis"]
    sets = fold_sets(assignments)

    tables = {
        "fold_balance": fold_balance(patch, sets), "fold_spread": fold_spread(patch, sets), "fold_largest_groups": largest_groups(patch, sets),
        "overlapping_patches": overlapping_patches(patch, sets), "fold_distances": fold_distances(args.embeddings, args.tables / "patch_table_public.csv", sets), "patch_correlations": correlation_matrix(patch, PATCH_VARIABLES),
        **ndb_tables(metadata, picture), **picture_tables(patch, picture), **label_noise_tables(patch, picture, sets),
    }
    for name, table in tables.items():
        table.to_csv(output_dir / f"{name}.csv", index=False)
        logger.info(f"{name}: {len(table)} rows")
    logger.info(f"Outputs saved under {output_dir}")
    return {"tables": len(tables), "folder": str(output_dir)}


def stats_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Write every table and statistic the wiki shows, one CSV file each.")
    parser.add_argument("--tables", type=Path, default=TABLES)
    parser.add_argument("--folds", type=Path, default=FOLDS)
    parser.add_argument("--clusters", type=Path, default=CLUSTERS)
    parser.add_argument("--ndb-metadata", type=Path, default=NDB_METADATA)
    parser.add_argument("--embeddings", type=Path, default=EMBEDDINGS)
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR)
    return parser
