# Thesis results

> [!WARNING]
> **These are the results of the thesis, kept as they were. They do not match the data published in this repository now.**
>
> - The models were trained and tested on the thesis version of the data: 3,763 patches, including 652 patches from 44 pictures that exist only in SAB, a private dataset. This repository now publishes 3,111 NDB-UFES patches.
> - Experiment 1 used the original Mendeley folds, with the sixth fold as the test set. Experiment 2 used the thesis folds, with fold 5 as the test set. Neither used the folds published here.
> - Patch ids are those of the thesis. A patch id in these files that is not in the patch table is one of the 652 SAB-only patches.
> - Training on the folds published here would give other numbers. These results are not a benchmark for them.
> - The occlusion figures that showed patch photos are not here, because each one showed patches of SAB-only pictures. Their tables are here; the figures are in the private thesis repository.
>
> See [Coming from the thesis?](../../readme.md#coming-from-the-thesis) for what changed.

| Folder | Folds | Test set |
| --- | --- | --- |
| `experiment_1/` | original Mendeley folds | sixth fold |
| `experiment_2/` | thesis folds | fold 5 |

Each folder has a `summary.md` with the scores of every model, and the tables and charts behind the thesis figures.
