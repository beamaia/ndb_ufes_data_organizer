# Matching and Atlases

How patches and pictures were tied together, and the two PDF atlases that show it.

## Two kinds of matching

The datasets hold the same material in several forms, so two questions had to be answered: which picture was each patch cut from, and which pictures show the same tissue.

- **Template matching, patch to picture.** A patch is a straight crop of its picture, so its size and colors do not change. The patch is slid over the picture and the position where the pixels are identical is the answer. All 3,111 patches were found this way, exactly, in a picture of NDB-UFES or SAB.
- **SIFT, picture to picture.** Pictures of the same tissue vary in zoom, color and rotation, so exact pixels cannot be used. SIFT finds distinctive points in both pictures, the matching points are checked for one consistent geometry, and a pair counts as related when enough points agree.

## What it found

- 70 pairs of pictures are tied strongly, in 60 groups of related pictures that hold 125 of the 237 pictures (53%).
- In 66 of the 70 pairs (94%) one picture is a zoomed close-up of part of the other, usually about four times. This fits the 10x and 40x objectives the images were taken with, which differ by a factor of four.
- 989 patches (32%) also appear in a second picture. Their position there was found by carrying the patch through the geometry between the two pictures.
- The file names of SAB point to the same pictures: all 3,111 agree (100%). See [About the Data](about-the-data.md).

![Zoom between related pictures](assets/figures/related_zoom.svg)

## The atlases

Both are PDFs, made so that the links can be checked by eye.

- [Patient atlas](https://github.com/beamaia/ndb_ufes_data_organizer/raw/main/atlases/patient_atlas.pdf) (16 MB). One page for each case group: its pictures with a box around each patch, and below them each patch next to the region cut from the picture at those coordinates. The two sides are the same pixels, one the original patch file and the other the crop, so a mismatch would be visible at once.
- [Aligned atlas](https://github.com/beamaia/ndb_ufes_data_organizer/raw/main/atlases/aligned_atlas.pdf) (7 MB). One row for each pair of related pictures. At the same zoom the two pictures are shown as one picture plus another picture equals the joined picture. When one is a close-up, the wide picture is shown with the rotated close-up outlined in it and the share of the close-up that lies inside the wide picture.

The atlases show only pictures that are also in NDB-UFES. Pictures that exist only in SAB, and the relations that involve one, are left out. Case-group and relation numbers are those of the thesis, so some are skipped. The thesis atlases, with the SAB-only pictures, are kept with the thesis version in the private repository.
