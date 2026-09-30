# Aquaculture data download record

Verified on 2026-09-30.

## Aquaculture Earth

Downloaded and verified all 17 country ZIP archives from Clark University: 2,768,413,009 bytes, containing 124 GeoTIFFs. All archive sizes match HTTP Content-Length; all ZIP CRC checks passed. SHA-256 checksums and embedded documentation are in download_manifest.json.

Archives are in `../aquaculture_earth/`, have been uploaded to the project Drive
folder, and are distributed for repository users through the versioned GitHub
release `data-aquaculture-earth-2026-09-30`.

Full extraction would require 212,799,836,029 bytes (about 212.8 GB), so the archives are preserved compressed. Extract only the country/year files needed or use GIS ZIP access.

Source: https://www.clarku.edu/geospatial-analytics/aquaculture-data-download/
Viewer: https://www.aquaculture.earth/coastal/index.html

Raster grid: 15 m; WGS84 Cylindrical Equal Area, central meridian 0°, standard parallel 15°, metres. These are coastal maps, not complete national coverage.

Land-cover legend: 1 mangrove; 2 coastal wetland; 3 pond aquaculture; 4 water; 5 other land cover; 6 missing. Change/persistence rasters use a separate legend. Retain the per-archive README when using the data. The README and provider page say CC BY 4.0, but the provider page additionally restricts use to non-commercial purposes; clarify with cga@clarku.edu before commercial use.

| Country | ZIP bytes | GeoTIFF files |
|---|---:|---:|
| Bangladesh | 46,943,637 | 7 |
| Brazil | 334,153,032 | 7 |
| Cambodia | 10,363,281 | 7 |
| China | 223,987,026 | 7 |
| Ecuador | 28,895,391 | 8 |
| El Salvador | 4,326,542 | 7 |
| Honduras | 17,230,062 | 7 |
| India | 171,898,946 | 7 |
| Indonesia | 976,983,850 | 8 |
| Malaysia | 99,731,345 | 7 |
| Mexico | 265,426,927 | 7 |
| Myanmar | 145,400,736 | 8 |
| Nicaragua | 39,306,158 | 7 |
| Philippines | 179,270,537 | 7 |
| Sri Lanka | 19,527,628 | 7 |
| Thailand | 87,699,848 | 8 |
| Vietnam | 117,268,063 | 8 |

## Ottinger et al. 2022

Inventory metadata is filled; the pond dataset has not been downloaded. The paper is saved in ../ottinger_2022/. See ../ottinger_2022/ACCESS_STATUS.md for source links and the author-request blocker. No author message has been sent.

## Tracker edit scope

The shared tracker contains the current task status and a Drive file chip for the
Aquaculture Earth folder. Repository users should use the versioned release and
this manifest for reproducible downloads.
