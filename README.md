# TissUUmaps 4 workshop

Open public spatial omics data in [TissUUmaps 4](https://tissuumaps.github.io/app/), from raw Xenium files to an interactive view in the browser.

```
git clone https://github.com/cavenel/tissuumaps4-workshop
cd tissuumaps4-workshop/part1_handson
pixi run lab
```

Needs [pixi](https://pixi.sh), Chrome or Edge, and about 8 GB of disk. The first run installs everything (several minutes), then opens the notebook.

- **Slides:** [slides.pdf](slides.pdf)
- **TissUUmaps:** [app](https://tissuumaps.github.io/app/), [documentation](https://tissuumaps.github.io/docs/), [all public examples](https://tissuumaps4.serve.scilifelab.se)

## Tour

1. [Image channels](https://tissuumaps.github.io/app/4.0/?project=https://tissuumaps4.serve.scilifelab.se/examples/luca-7color_qptiff.tm4)
2. [Visium spots](https://tissuumaps.github.io/app/4.0/?project=https://tissuumaps4.serve.scilifelab.se/examples/visium-mouse-brain_ome-zarr_spots.tm4)
3. [Cells and genes](https://tissuumaps.github.io/app/4.0/?project=https://tissuumaps4.serve.scilifelab.se/examples/xenium-lung_ome-zarr_table-per-element.tm4)
4. [Xenium transcripts](https://tissuumaps.github.io/app/4.0/?project=https://tissuumaps4.serve.scilifelab.se/examples/xenium-lung_ome-zarr_labels-points-shapes.tm4)
5. [Mass spectrometry imaging, with a plugin](https://user.it.uu.se/~chrav452/TissUUmaps4/MSITDP_2026_12_04/?spatialdata=https%3A%2F%2Fuser.it.uu.se%2F%7Echrav452%2FTissUUmaps4%2FMSITDP_2026_12_04%2FFMP10_75_s01.zarr)

## AI plugin

[The AID of DIA](plugins/tissuumaps-ai-chat.js), by Alessia Giustolisi. In TissUUmaps: plugins menu > **Load plugin from file…**, or **Load plugin from URL…** with:

```
https://cdn.jsdelivr.net/gh/cavenel/tissuumaps4-workshop@main/plugins/tissuumaps-ai-chat.js
```

## Problems

- **The notebook does not start:** `pixi run check` says what is missing.
- **"Can't open this folder because it contains system files":** move the `.zarr` folder to a normal subfolder.

Notebook data: [10x Genomics](https://www.10xgenomics.com/support/software/xenium-onboard-analysis/latest/resources/xenium-example-data), CC BY 4.0.
