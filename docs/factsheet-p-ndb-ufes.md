# Factsheet: P-NDB-UFES

The patch dataset and how its patches were tied to their parent pictures. Every number on this page comes from the published tables. How the four datasets differ is in [About the Data](about-the-data.md), the folds are in [New Folds](folds.md), and every column is in the [data dictionary](data-dictionary.md).

## At a glance

| Item | Count |
| --- | ---: |
| Patches (512 × 512 pixels) | 3,111 |
| Pictures | 237 |
| Pictures with patches | 203 |
| Pictures without patches | 34 |
| Patches per picture, median | 17 (2 to 40) |
| Diagnostic classes | 3 |
| Exact duplicate patches | 3 (one of each pair of twins) |

## Where the patches come from

The patches are the P-NDB-UFES patches whose parent picture is an NDB-UFES image. P-NDB-UFES holds 3,763 patches; the other 652 were cut from pictures that exist only in SAB, an internal dataset, and are left out of these tables and folds. A picture can also be in SAB, and two files with identical pixels count as one picture.

| Found in | Pictures | Patches |
| --- | ---: | ---: |
| NDB-UFES and SAB | 217 | 3,111 |
| NDB-UFES only | 20 | 0 |

## SAB folders against the NDB-UFES diagnosis

SAB files its images in three folders, `carcinoma`, `leucoplasia` and `benigno`. These are not the three NDB-UFES classes. For the 217 pictures that exist in both datasets:

| SAB folder | Pictures | Leukoplakia without dysplasia | Leukoplakia with dysplasia | OSCC |
| --- | ---: | ---: | ---: | ---: |
| carcinoma | 81 | 0 | 8 | 73 |
| leucoplasia | 136 | 53 | 73 | 10 |

`carcinoma` holds mostly OSCC but also pictures NDB-UFES diagnoses with dysplasia, and `leucoplasia` is a broad folder that holds all three diagnoses. No `benigno` picture is in NDB-UFES, so none is in these tables. The SAB folders come from the SAB database and were not re-validated one by one, which is why they are never used as classes.

![SAB folders against the NDB-UFES diagnosis](assets/figures/sab_folders.svg)

## Classes

| Patch label | Patches | Percentage |
| --- | ---: | ---: |
| Leukoplakia without dysplasia | 626 | 20.1% |
| Leukoplakia with dysplasia | 1,499 | 48.2% |
| OSCC | 986 | 31.7% |

The patch label is the label models train on. The NDB-UFES diagnosis belongs to the whole picture:

| NDB-UFES diagnosis of the parent picture | Patches | Percentage |
| --- | ---: | ---: |
| Leukoplakia without dysplasia | 658 | 21.2% |
| Leukoplakia with dysplasia | 934 | 30.0% |
| OSCC | 1,519 | 48.8% |

A picture has many regions, so a patch can differ from its picture's label. No label was changed. The disagreement is recorded in `patch_vs_picture_diagnosis`.

| Patch against its picture | Patches | Percentage of all patches |
| --- | ---: | ---: |
| match | 1,777 | 57.1% |
| patch_less_severe | 885 | 28.4% |
| patch_more_severe | 449 | 14.4% |

## Where the labels differ

The patch label equals the picture's diagnosis for 57.1% of the patches, is less severe for 28.4% and is more severe for 14.4%. Less severe patches are expected, because a picture has many regions; more severe ones mean the picture's label is milder than part of its content. Where they are, how they spread over the folds, and why dysplasia is the class most affected are in [Noisy Labels](label-noise.md).

## Patches per picture

| Pictures | Count | Mean | Median | First quartile | Third quartile | Smallest | Largest |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| pictures with patches | 203 | 15.3 | 17 | 12 | 20 | 2 | 40 |

![How many patches were cut from each picture](assets/figures/patches_per_picture.svg)

The patch extractor kept at most 20 patches from an image file. 4 pictures have more, up to 40, because SAB holds two similar images of them, with identical pixels, and each gave its own patches.

## Related pictures

Some pictures show the same tissue: a wide view and a close-up, or two shots of one region. 70 pairs of pictures are tied by matching SIFT features, in 60 groups of related pictures that hold 125 of the 237 pictures (53%). In 66 of the 70 pairs (94%) the zoom differs, usually by about four times, so one picture is a close-up of a part of the other. This fits how the images were taken, with the 10x and 40x objectives: the two differ by a factor of four. [Matching and Atlases](matching-and-atlases.md) shows how they were found and has the atlas.

![Zoom between related pictures](assets/figures/related_zoom.svg)

## How the patch variables relate

Each patch has its label, the diagnosis, gender and age group of its picture's patient, a morphology cluster (how the patch looks) and the SAB folder of its picture. The heatmap shows how strongly every two of them are tied, from 0 (not tied) to 1 (one decides the other); [how to read the heatmaps](factsheet-ndb-ufes.md#how-to-read-the-heatmaps).

![How strongly the patch variables are tied together](assets/figures/patch_correlations.svg)

The patch label and the morphology cluster are tied with V = 0.30: related, but a cluster is not a class. [New Folds](folds.md) shows the clusters by label.

## How each patch was tied to its picture

Every patch has a parent picture, checked in three independent ways:

| Check | Result |
| --- | ---: |
| Exact pixel match inside the parent picture | 3,111 of 3,111 exact |
| Template search over all pictures names the picture in the SAB file name | 3,111 of 3,111 agree |
| SAB patch crop with the same pixels, file name and class | 3,111 of 3,111 verified |

989 patches (32%) also appear, confirmed by projection, in a related picture (a zoomed or shifted view of the same tissue). 6 patches have an exact twin, three pairs saved twice.

## Things to know

- **Only the NDB-UFES part is here.** The 652 P-NDB-UFES patches cut from pictures that exist only in SAB, all of the `benigno` folder among them, are left out. See [Coming from the thesis?](index.md#coming-from-the-thesis)
- **The patch label and the picture's diagnosis differ.** See [Noisy Labels](label-noise.md).
- **The SAB images are not published.** Publishing them would first need each image to be relabeled and verified, the way NDB-UFES was. The atlases show only pictures that are also in NDB-UFES. Case prefixes and file paths are private as well; the published tables use pseudonyms.
