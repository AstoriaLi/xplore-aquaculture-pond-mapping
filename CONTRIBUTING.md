# Contributing

## Branch and review workflow

1. Start from `main` and create a descriptive branch such as
   `data/wang-2022` or `model/baseline-segmentation`.
2. Commit code, documentation, configuration, and small derived artifacts.
3. Do not commit raw satellite imagery, GeoTIFFs, or large archives.
4. For every external dataset, update the inventory and add a machine-readable
   manifest with source, version, license, byte size, checksum, and local path.
5. Open a pull request and have another team member review changes before merge.

## Data ownership

- Astoria: Aquaculture Earth and Ottinger access investigation.
- Iris: Wang et al. data and Earth Engine setup.
- Dakota: Jiang et al. data.

Each owner should publish their raw data separately and commit only the metadata,
checksums, download/reproduction instructions, and processing code needed by the
rest of the team.

## Reproducibility

- Record the exact imagery dates and dataset versions used in experiments.
- Keep training, validation, and geographic test regions separate.
- Treat missing product coverage as unknown, not as a negative label.
- Preserve original source archives and create derived data through scripts.
