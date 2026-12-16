# New Folds

The folds of the rebuilt dataset. Every number on this page comes from the published tables.

## What they guarantee

- Every case group is in exactly one fold, so patches of the same patient are never on both sides of an evaluation. Neither is any parent picture, nor any group of related pictures.
- Every fold holds all three classes.
- The largest fold holds 1.042 times the patches of the smallest (the limit is 1.10).
- The same input always gives the same folds.

There is no separate test split: each of the six folds is held out in turn.

## Cases and case groups

The SAB file name carries a patient prefix, shown here as a masked case. Cases are tied into a case group when the same picture, related pictures, or one NDB-UFES patient appear under more than one prefix. 0 case group holds more than one case; every other group is one case. There are 61 cases in 61 case groups.

| Largest case groups | Patches |
| --- | ---: |
| group_002 | 135 |
| group_019 | 129 |
| group_061 | 119 |
| group_001 | 116 |
| group_054 | 116 |

## How they were made

The unit of assignment is the case group, so everything from one patient stays together. That alone does not make good folds, because case groups differ a lot in size and in what they hold: some are one picture, one is 135 patches. So each fold was also balanced on other information about the patches, all with equal weight:

- the patch label,
- the NDB-UFES diagnosis of the picture,
- the gender and the age group of the NDB-UFES patient,
- the morphology cluster of the patch, which is how the patch looks (see below).

A greedy algorithm does the dividing. The case groups are dealt out largest first, and each goes to the fold where it keeps all those counts closest to an equal share. A greedy choice is the best one at that step, and it is never revisited, so the result is then improved: single groups are moved, and pairs of groups exchanged between two folds, for as long as that lowers the total deviation from an equal share. The whole search is repeated from 201 starting points (one greedy, 200 shuffled with a fixed seed) and the best result is kept. The 3,108 patches counted are those left after the three duplicate pairs are counted once.

## The folds in numbers

Each table is one variable. Counts are patches, followed by their percentage of the fold. The last row, `spread`, is the percentage of the fold with the highest share minus that of the fold with the lowest, in percentage points: for the OSCC column, the fold with the most OSCC patches has that many points more of them than the fold with the fewest. Small numbers mean the folds look alike.

### Size

| Fold | Case groups | Patches |
| --- | ---: | ---: |
| fold 0 | 12 | 504 |
| fold 1 | 7 | 518 |
| fold 2 | 10 | 521 |
| fold 3 | 9 | 518 |
| fold 4 | 12 | 522 |
| fold 5 | 11 | 525 |
| all folds | 61 | 3,108 |

Only the patches are balanced, not the number of case groups: groups differ a lot in size, so a fold can hold fewer groups and still be as large.

### Patch label

| Fold | OSCC | Leukoplakia with dysplasia | Leukoplakia without dysplasia |
| --- | ---: | ---: | ---: |
| fold 0 | 158 (31%) | 239 (47%) | 107 (21%) |
| fold 1 | 179 (35%) | 249 (48%) | 90 (17%) |
| fold 2 | 178 (34%) | 241 (46%) | 102 (20%) |
| fold 3 | 152 (29%) | 259 (50%) | 107 (21%) |
| fold 4 | 167 (32%) | 250 (48%) | 105 (20%) |
| fold 5 | 152 (29%) | 261 (50%) | 112 (21%) |
| all folds | 986 (32%) | 1,499 (48%) | 623 (20%) |
| spread | 5.6 points | 3.7 points | 4.0 points |

### NDB-UFES diagnosis of the picture

| Fold | OSCC | Leukoplakia with dysplasia | Leukoplakia without dysplasia |
| --- | ---: | ---: | ---: |
| fold 0 | 242 (48%) | 150 (30%) | 112 (22%) |
| fold 1 | 234 (45%) | 177 (34%) | 107 (21%) |
| fold 2 | 270 (52%) | 150 (29%) | 101 (19%) |
| fold 3 | 246 (47%) | 161 (31%) | 111 (21%) |
| fold 4 | 260 (50%) | 149 (29%) | 113 (22%) |
| fold 5 | 267 (51%) | 144 (27%) | 114 (22%) |
| all folds | 1,519 (49%) | 931 (30%) | 658 (21%) |
| spread | 6.6 points | 6.7 points | 2.8 points |

### Gender of the NDB-UFES patient

| Fold | Female | Male |
| --- | ---: | ---: |
| fold 0 | 205 (41%) | 299 (59%) |
| fold 1 | 212 (41%) | 306 (59%) |
| fold 2 | 218 (42%) | 303 (58%) |
| fold 3 | 210 (41%) | 308 (59%) |
| fold 4 | 191 (37%) | 331 (63%) |
| fold 5 | 200 (38%) | 325 (62%) |
| all folds | 1,236 (40%) | 1,872 (60%) |
| spread | 5.3 points | 5.3 points |

### Age group of the NDB-UFES patient

| Fold | Group 0, < 40 years | Group 1, 40-60 years | Group 2, > 60 years |
| --- | ---: | ---: | ---: |
| fold 0 | 0 (0%) | 254 (50%) | 250 (50%) |
| fold 1 | 40 (8%) | 223 (43%) | 255 (49%) |
| fold 2 | 0 (0%) | 242 (46%) | 279 (54%) |
| fold 3 | 60 (12%) | 227 (44%) | 231 (45%) |
| fold 4 | 36 (7%) | 234 (45%) | 252 (48%) |
| fold 5 | 63 (12%) | 218 (42%) | 244 (46%) |
| all folds | 199 (6%) | 1,398 (45%) | 1,511 (49%) |
| spread | 12.0 points | 8.9 points | 9.0 points |

Age group 0 is only 199 patches in a few case groups, so two folds hold none of it.

### Morphology cluster

| Fold | Cluster 0 | Cluster 1 | Cluster 2 |
| --- | ---: | ---: | ---: |
| fold 0 | 217 (43%) | 187 (37%) | 100 (20%) |
| fold 1 | 209 (40%) | 203 (39%) | 106 (20%) |
| fold 2 | 218 (42%) | 208 (40%) | 95 (18%) |
| fold 3 | 211 (41%) | 210 (41%) | 97 (19%) |
| fold 4 | 231 (44%) | 198 (38%) | 93 (18%) |
| fold 5 | 227 (43%) | 202 (38%) | 96 (18%) |
| all folds | 1,313 (42%) | 1,208 (39%) | 587 (19%) |
| spread | 3.9 points | 3.4 points | 2.6 points |

## Morphology clusters

Patches of different pictures can look alike, and a fold made mostly of one kind of appearance would test something different from the other folds. So the folds are balanced on how the patches look as well. Each patch is turned into a list of numbers (an embedding) by the Virchow pathology model. Reduced to the two directions that vary most (the first two PCA components), the patches form the picture below, where each dot is a patch. The same patches are coloured by patch label on the left and by cluster on the right. The clusters describe appearance, not diagnosis: every class spreads over several of them.

![The patches in the plane of the first two PCA components, by patch label and by morphology cluster](assets/figures/embedding_view.svg)

The patches are grouped into 3 clusters with K-Means (seed 42). The number of PCA components and of clusters was chosen by how well separated the clusters are (the silhouette, higher is better), among the choices whose clusters were not too small or too uneven. The chart shows every choice tried; the red square is the one used (silhouette 0.65), and numbers in grey italics are choices that were set aside for their cluster sizes.

![How well separated the clusters are, for each number of PCA components and of clusters](assets/figures/cluster_choices.svg)

| Cluster | Patches | Leukoplakia without dysplasia | Leukoplakia with dysplasia | OSCC |
| --- | ---: | ---: | ---: | ---: |
| cluster 0 | 1,313 | 389 (30%) | 431 (33%) | 493 (38%) |
| cluster 1 | 1,211 | 205 (17%) | 841 (69%) | 165 (14%) |
| cluster 2 | 587 | 32 (5%) | 227 (39%) | 328 (56%) |

## Distance between the folds

The chart gives, for every two folds, how far apart they are in the plane of the first two PCA components of the patch embeddings (the picture under [Morphology clusters](folds.md#morphology-clusters)). The distance is 0 when two folds cover the space in exactly the same way and grows the more differently they cover it. The panels are the original folds, the new folds, and a random division of the patches into six folds of the same sizes as the new folds (the average of 20 divisions), which is the distance that chance alone gives. The number in each title is the mean distance. In each panel both axes are the folds: the square where a row and a column meet is the distance between those two folds, and the diagonal is empty because a fold has no distance to itself.

![Distance between every two folds, for the original folds, the new folds and a random division](assets/figures/fold_distances.svg)

The original folds are about as close as a random division (mean 0.23 against 0.28), because they deal the patches out one by one. The new folds are about 2.4 times as far apart (mean 0.65), and the farthest are folds 0 and 1 (1.13). Patches of one case group look alike and sit close together, so keeping case groups in one fold makes each fold cover the space a little differently.

## Using the folds

Use `results/phase1/folds/fold_assignments.csv` and its `fold` column instead of a random patch-level split. Skip the three patches with an empty `fold`: they are exact duplicates of a patch that stays in the folds. The label to predict is `patch_diagnosis`. To rebuild everything, see [Reproducibility](reproducibility.md).
