# About the Data

This is a study of the NDB-UFES dataset and of P-NDB-UFES, the dataset of patches cut from its images. Two other datasets, internal ones that hold earlier information, were used to link each patch to the image it was cut from and to verify that link: **SAB** and **patches_data**. They are the internal material the published P-NDB-UFES was made from. They are not published here.

## The four datasets

| Dataset | Public | What it is | Classes |
| --- | --- | --- | --- |
| NDB-UFES | Yes | Whole histopathology images with patient data and a diagnosis for each image. | OSCC, leukoplakia with dysplasia, leukoplakia without dysplasia |
| P-NDB-UFES | Yes | Patches cut from parent images, labelled one by one. | OSCC, leukoplakia with dysplasia, leukoplakia without dysplasia |
| SAB | No | The internal dataset the patches were generated from: the parent images, filed by the SAB database. | `carcinoma`, `leucoplasia`, `benigno` (three folders) |
| patches_data | No | The internal patches with the labels the dental team gave them, divided into hold-out sets. | `carcinoma`, `with_dysplasia`, `no_dysplasia` (three folders), which correspond to OSCC, leukoplakia with dysplasia and leukoplakia without dysplasia |

## NDB-UFES

NDB-UFES (de Assis et al., 2023, [Mendeley Data](https://data.mendeley.com/datasets/bbmmm4wgr8/4)) was built with the Oral Pathological Anatomy Service of the Dentistry Course of the Federal University of Espírito Santo, also known as SAP Bucal. It includes patients of the extension project Oral Diagnosis Center, from January 2010 to December 2021, who were diagnosed with oral leukoplakia or oral squamous cell carcinoma (OSCC).

The images were taken from the selected slides with an attached camera, with the 10x and 40x objectives, and saved at 2048 × 1536 pixels. Each image comes from the most representative area of the lesion (the epithelial dysplasia or the OSCC), or from the most prevalent area, according to the slide. Each image comes with patient data and a diagnosis, which the [factsheet of NDB-UFES](factsheet-ndb-ufes.md) describes column by column.

## P-NDB-UFES

The number of whole images is small for training deep learning models, so the images were divided into smaller patches. Each image went through Scikit-Learn's PatchExtractor (Pedregosa et al., 2011), set to at most 20 patches of 512 × 512 pixels per image. Pathologists of SAP Bucal labeled the patches, and P-NDB-UFES holds only the patches that were put in one of three classes: OSCC, leukoplakia with dysplasia and leukoplakia without dysplasia. The [factsheet of P-NDB-UFES](factsheet-p-ndb-ufes.md) has the counts.

P-NDB-UFES was not built specifically on NDB-UFES. It does contain patches for most of the NDB-UFES images, but it also contains patches that do not belong to any NDB-UFES image: they were cut from other parent images that exist only in the internal SAB dataset. This repository leaves those patches out: its tables, folds and atlases cover only the patches whose parent picture is an NDB-UFES image. The [home page](index.md#coming-from-the-thesis) says how this differs from the version used in the thesis.

Not every NDB-UFES image has patches. Some are also in SAB but were never cut into usable patches, and some images exist only in NDB-UFES: they are not in SAB, and they have no patches in P-NDB-UFES. The two factsheets have the counts.

## SAB

SAB is the internal dataset that was used to generate the patches. It contains the parent images, and many of them are also in NDB-UFES: the same image is found in both datasets. The rest exist only in SAB.

Its classes differ from the NDB-UFES classes. SAB files its images in three folders, `carcinoma`, `leucoplasia` and `benigno`, and these are not one to one with the three NDB-UFES classes. They also conflict with them: `carcinoma` holds mostly OSCC but also pictures NDB-UFES diagnoses with dysplasia, `leucoplasia` is a broad folder that holds all three diagnoses, and `benigno` has no picture in NDB-UFES at all. This is because SAB is an internal dataset: its information comes from the SAB database, and not from the later work of validating each image and its class. For that reason the SAB folders are never used as classes in this study.

The SAB images are not published. Publishing them would first need each image to be relabeled and verified, the way NDB-UFES was. The atlases show only pictures that are also in NDB-UFES.

SAB image names carry specific hashes: a masked patient prefix and a photo identifier. Those names are what tie a patch back to a patient and to a parent image.

## patches_data

patches_data is the earlier division of the patches. It uses the same classes as P-NDB-UFES, under folder names, and it holds the joint information of the labelling work the dental team did on the patches afterwards. It does not conflict with P-NDB-UFES: it only organizes the patches into hold-out divisions (train and test) instead of folds, and those divisions are not used here.

It keeps the original names. A patch is named after its parent image's hash, then its patch number: `hash_1`, `hash_2` and so on.

Here it was used afterwards, together with SAB, as a confirmation: it shows that the SIFT and template matching algorithms had grouped the information properly. The patch in patches_data with the same pixels as a P-NDB-UFES patch must carry the same name and the same class.

## Patches that were not kept

Many patches were cut from each parent image, but not all of them were saved. Some showed only background, some were too blurry, and some were too hard to label or were judged unusable. So P-NDB-UFES holds only the patches that could be labelled, and some parent images have no patches at all.

## Two ways to organize the data, one result

The data was organized in two different ways, and they arrived at the same results:

1. **By the images themselves.** Template matching finds each patch in its parent image, and SIFT finds the pictures that show the same tissue. Template matching suits patches because a patch is a straight crop: its size and color do not vary. SIFT is used between pictures, because pictures vary in zoom, color and rotation.
2. **By the names.** The SAB file names carry the masked patient prefix and the photo identifier, and patches_data keeps those names, so a prefix search ties each patch to a photo and a patient.

For every patch, the picture that template matching finds is the picture its name points to: all of them agree. The one place where the names and the pixels do not line up is a single photo that the SAB database filed under two different prefixes. It is flagged for review, and its cases are kept together. The [reproducibility page](reproducibility.md) describes each step and what it guarantees.

## How the data was reconstructed

The prefixes were added late. They come from archived files that were hard to locate and were recovered only after a long search, so they could not be used from the start. This reflects how the project has run: it has many fronts and many steps, involves different people, and the organization of the data was rebuilt step by step as new material was found. The two routes above were therefore not planned together. They were built at different times from different material, which is why their agreement is meaningful.

## How the pieces are linked

1. Every patch is searched, by exact pixels, in every parent image from NDB-UFES and SAB.
2. The image found must be the one named in the patch's SAB file name, and the patch must match the patches_data patch with the same name and class.
3. Parent images that show the same tissue, zoomed or shifted, are tied together, and so are the images and patients that share evidence, into case groups.
4. The folds are cut on case groups, so patches of the same patient are never on both sides of an evaluation.

The [data dictionary](data-dictionary.md) explains every column of the tables this produces.

## References

- Falcao Ribeiro de Assis, Maria Clara; Lima, Leandro Muniz de; de Barros, Liliana Aparecida Pimenta; Velloso, Tania Regina; Krohling, Renato; Camisasca, Danielle. 2023. "NDB-UFES: An oral cancer and leukoplakia dataset composed of histopathological images and patient data." Mendeley Data, V4. doi: 10.17632/bbmmm4wgr8.4. <https://data.mendeley.com/datasets/bbmmm4wgr8/4>
- Pedregosa, F. et al. 2011. "Scikit-learn: Machine Learning in Python." Journal of Machine Learning Research 12: 2825-2830.
