# Course assistant meeting brief

## Project goal

Develop and evaluate a scalable machine-learning workflow for delineating
land-based aquaculture ponds from Sentinel-1 and Sentinel-2 imagery. The quarter
goal is a validated proof of concept across geographically distinct regions.
Global mapping is a stretch goal.

## Planned comparison

1. Harmonize existing pond products and temporally matched satellite imagery.
2. Build independent manually reviewed validation and test references.
3. Train an interpretable segmentation baseline.
4. Compare an Earth foundation model on the same geographic splits.
5. Compare unfiltered outputs, geometric rules, and multimodal model review.
6. Report IoU, precision, recall, F1, area error, regional performance, and
   common failure modes.

## Current status

- Aquaculture Earth: downloaded, verified, documented, and ready for release.
- Ottinger et al. 2022: metadata documented; individual-pond polygons are not
  publicly downloadable and may require an author request.
- Wang and Jiang sources: assigned to Iris and Dakota and still in progress.
- Earth Engine, pilot regions, annotation protocol, and computing resources:
  unresolved.
- No model results yet; the project remains in data acquisition and scoping.

## Decisions needed

- Confirm segmentation as the primary target and detection as a fallback.
- Choose three to five pilot regions with overlapping labels and contrasting
  pond landscapes.
- Set the size and review protocol for an independent reference dataset.
- Decide whether to proceed without Ottinger if the author does not respond.
- Confirm Earth Engine and model-training resources.
- Decide whether multimodal review is core scope or a stretch experiment.
