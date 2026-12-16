# Noisy Labels

A patch carries its own label, and its parent picture carries the NDB-UFES diagnosis. The two were given at different times, maybe by different people, and they often disagree. This page shows where, using only the data: no model results. No label was changed; the disagreement is recorded in the `patch_vs_picture_diagnosis` column of the patch table. Short names in the tables: Dys- is leukoplakia without dysplasia, Dys+ is leukoplakia with dysplasia.

## At a glance

| Item | Count |
| --- | ---: |
| Patches whose picture is in NDB-UFES | 3,111 of 3,111 |
| Patch label differs from the picture's diagnosis | 1,334 (42.9%) |
| Less severe than the picture | 885 |
| More severe than the picture | 449, in 42 pictures |
| Dys+ patches in pictures diagnosed Dys- | 395 (60.0%) |

## Why dysplasia is hard

Oral epithelial dysplasia is graded by eye on stained slides, and pathologists often disagree. When four pathologists graded 68 dysplastic lesions, agreement was low with the WHO system (kappa 0.22) and moderate with a binary high/low-risk system (kappa 0.50) (Kujan et al., *Oral Oncology*, 2006). A meta-analysis of eight studies and 46 pathologists found pooled kappa 0.14 for the WHO system and 0.31 for the binary system (Gopinath et al., *Oral Diseases*, 2025). A label of dysplasia is a judgment, and a dataset carries the judgment of whoever gave it.

## The severity rule

!!! note "Less severe is expected, more severe is flagged"
    The order is Dys- < Dys+ < OSCC. A picture has many regions, so a patch **less severe** than its picture is expected: an OSCC picture can hold leukoplakia around the tumor. A patch **more severe** than its picture is flagged: the picture's label is then milder than part of its content.

## Where the labels differ

Counting the 3,111 patches whose picture is in NDB-UFES, the patch label equals the picture's diagnosis for 57.1% of them, is less severe for 28.4% and more severe for 14.4%.

![How the patch label compares with the diagnosis of its picture, for the pictures of each diagnosis and for all of them](assets/figures/patch_vs_picture.svg)

The second chart shows which labels the patches have, for the pictures of each diagnosis; the hatched parts are patches more severe than their picture.

![For the pictures of each NDB-UFES diagnosis, the share of their patches by patch label](assets/figures/patch_labels.svg)

- **Less severe patches** (885). Pictures diagnosed OSCC hold 522 (34.4%) Dys+ and 65 (4.3%) Dys- patches. Pictures diagnosed Dys+ hold 298 (31.9%) Dys- patches.
- **More severe patches** (449, 14.4% of all patches).
    - Pictures diagnosed Dys- hold no OSCC patch, but 395 (60.0%) of their patches are labeled Dys+: signs of dysplasia in pictures not diagnosed with it. This is the largest disagreement in the dataset.
    - Pictures diagnosed Dys+ hold 54 (5.8%) OSCC patches. OSCC is the serious case, so these pictures should be checked again.

**Why they may differ.** The patches were labeled in a later step, not necessarily by the team that labeled NDB-UFES. The diagnosis of the picture was accessible but not used, and the labeling was not blind.

## Where the more severe patches are

![The pictures that hold patches more severe than their label, one bar each](assets/figures/more_severe_per_picture.svg)

The 449 more severe patches sit in 42 pictures, and half of them in only 14. In 18 pictures every patch is more severe than the picture. The disagreement is concentrated: it is about whole pictures more than scattered patches.

## Across the folds

![Share of the patches of each fold more severe than their picture](assets/figures/label_noise_per_fold.svg)

In the [new folds](folds.md) the share of more severe patches goes from 10.2% (fold 2) to 21.9% (fold 5), with fold 5 as the test fold. The folds balance the patch label and the NDB-UFES diagnosis but not their disagreement, so this spread is reported, not controlled.

## SAB folders that disagree

For the pictures in both datasets, the SAB folder and the NDB-UFES diagnosis disagree for 18 pictures: 8 diagnosed with leukoplakia under `carcinoma` and 10 diagnosed OSCC under `leucoplasia`. The folders are never used as classes; the full table is in the [P-NDB-UFES factsheet](factsheet-p-ndb-ufes.md#sab-folders-against-the-ndb-ufes-diagnosis).

## Related pictures that disagree

Pictures that show the same tissue ([Related pictures](factsheet-p-ndb-ufes.md#related-pictures)) should tell the same story. In 16 groups of related pictures (32 pictures) they do not: the patch labels differ between the pictures.

| Group | Pictures | SAB folders | NDB-UFES diagnoses | Patch labels |
| --- | ---: | ---: | ---: | ---: |
| hp_4aa957089a11 | 2 | leucoplasia | Dys- | Dys-, Dys+ |
| hp_54824458033a | 2 | leucoplasia | Dys- | Dys-, Dys+ |
| hp_5eaeae7b383c | 2 | leucoplasia | Dys- | Dys-, Dys+ |
| hp_a021bdf9977a | 2 | leucoplasia | Dys- | Dys-, Dys+ |
| hp_a1453e364622 | 2 | leucoplasia | Dys- | Dys-, Dys+ |
| hp_a699fd6d6733 | 2 | leucoplasia | Dys+ | Dys-, Dys+ |
| hp_ab9b03c0304d | 2 | leucoplasia | Dys- | Dys-, Dys+ |
| hp_b240305d0f8e | 2 | carcinoma | OSCC | Dys+, OSCC |
| hp_bc0433ba4a4b | 2 | leucoplasia | Dys- | Dys-, Dys+ |
| hp_c27b47a9f9fd | 2 | carcinoma | OSCC | Dys-, Dys+, OSCC |
| hp_c313973f026a | 2 | leucoplasia | Dys+ | Dys-, Dys+ |
| hp_df3971f08c60 | 2 | leucoplasia | Dys- | Dys-, Dys+ |
| hp_e187349b9591 | 2 | carcinoma | OSCC | Dys+, OSCC |
| hp_eb7e97ae9b6d | 2 | carcinoma | OSCC | Dys+, OSCC |
| hp_f5890876b7a5 | 2 | leucoplasia | Dys- | Dys-, Dys+ |
| hp_f9d6e9595430 | 2 | leucoplasia | Dys- | Dys-, Dys+ |

## What this means

Models learn from the patch labels. Where the labels are noisy, a model can be marked wrong for following the picture, or right for following a label that a second pathologist would not give. Dys+ is the class this touches most, so results for it should be read with care.

The way to measure this is to label the patches again, blind, by more than one pathologist or dentist, keeping every label. The agreement between them would show how much of the disagreement is noise, allow training and testing on the patches they agree on, and allow soft labels: a degree of agreement for each class instead of one hard label.
