# Aquaculture Earth data

Astoria downloaded the official Aquaculture Earth country archives from Clark
University on 2026-09-30.

- Source: https://www.clarku.edu/geospatial-analytics/aquaculture-data-download/
- Coverage: 17 coastal countries in Asia and Latin America.
- Years: 1999, 2014, 2018, 2020, and 2022; 2024 is also present for Ecuador,
  Indonesia, Myanmar, Thailand, and Vietnam.
- Grid: 15 m WGS84 Cylindrical Equal Area.
- Contents: 17 ZIP archives containing 124 GeoTIFFs plus README, projection, and
  raster sidecar files.
- Compressed size: 2,768,413,009 bytes.
- Fully extracted size: approximately 212.8 GB.

The archives are attached to the GitHub release
[`data-aquaculture-earth-2026-09-30`](../../../releases/tag/data-aquaculture-earth-2026-09-30).
They are ignored by Git to keep repository history small.

Checksums and archive contents are recorded in
`../inventory/download_manifest.json`. Place all release assets in this
directory and run `python3 ../inventory/validate_downloads.py` from the repository
root to verify byte sizes, ZIP CRCs, and SHA-256 checksums.

## Label interpretation

For the land-cover rasters, class 3 is pond aquaculture and class 6 is missing
coverage. Missing coverage must not be treated as a negative label. Change and
persistence rasters use a separate legend; retain and consult each archive's
README.

## License note

The embedded README and provider page reference CC BY 4.0, while the provider
page also states that the data are for non-commercial use. Course research is
the intended use here, but commercial or broader redistribution should be
clarified with Clark CGA at cga@clarku.edu.
