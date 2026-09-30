# Aquaculture Pond Mapping

This repository tracks an ICME Xplore project to build and evaluate a scalable
machine-learning workflow for mapping land-based aquaculture ponds from
satellite imagery.

The primary quarter deliverable is a geographically evaluated proof of concept,
not a global production map. The planned workflow combines existing pond maps
with Sentinel-1 and Sentinel-2 imagery, compares an interpretable segmentation
baseline with an Earth foundation model, and tests whether multimodal model
review improves on unfiltered and rule-based outputs.

## Current status

- The research scope and evaluation plan are drafted.
- The data inventory covers Wang et al. (2022), Jiang et al., Ottinger et al.
  (2022), Aquaculture Earth, and Sentinel imagery.
- Astoria's Aquaculture Earth download is complete: 17 country archives,
  124 GeoTIFFs, and 2,768,413,009 compressed bytes. Size and ZIP CRC checks
  passed, and SHA-256 checksums are recorded in
  `data/inventory/download_manifest.json`.
- The Ottinger paper and metadata have been reviewed, but no public download for
  the 2019 individual-pond polygons was found. See
  `data/ottinger_2022/ACCESS_STATUS.md`.
- Earth Engine setup, pilot-region selection, label harmonization, independent
  annotation, and modeling remain to be completed.

## Repository layout

- `build_revised_proposal.py` — source used to build the revised proposal.
- `output/` — final proposal and presentation artifacts.
- `data/inventory/` — source inventory, download manifest, checksums, and
  validation tooling.
- `data/aquaculture_earth/` — documentation for Astoria's downloaded dataset.
  The large ZIP archives are distributed through a GitHub Release rather than
  Git history.
- `data/ottinger_2022/` — access notes for the Ottinger source.
- `docs/` — project briefs and collaboration notes.

## Data downloads

The Aquaculture Earth archives are attached to the repository release
[`data-aquaculture-earth-2026-09-30`](../../releases/tag/data-aquaculture-earth-2026-09-30).
After downloading the assets into `data/aquaculture_earth/`, run:

```bash
python3 data/inventory/validate_downloads.py
```

The raw ZIP and GeoTIFF files are intentionally excluded from Git history.
GitHub blocks regular Git objects larger than 100 MiB, and keeping multi-gigabyte
data out of commits makes the repository faster to clone and maintain.

## Team workflow

Create a short-lived branch for each task, commit code and metadata, and open a
pull request for review. Add new raw datasets as versioned release assets or in
project storage, then commit a manifest containing the source URL, version,
license, size, checksum, and expected local path.

Iris and Dakota own their respective dataset uploads; this initial data release
contains only Astoria's Aquaculture Earth download.
