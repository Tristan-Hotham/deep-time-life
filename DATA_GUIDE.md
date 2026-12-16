# Life on the Moving Map · Data and reuse

The Paleobiology Database (https://paleobiodb.org/), data accessed 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Records were selected, grouped, binned by age and location and plotted in Equal Earth. Ancient positions come from the database’s PALEOMAP-based palaeocoordinates. The downloadable frames contain fossil cells. The map switches between ancient and present-day positions.

The Pangaea index describes the share of land in the largest connected mass. The original analysis used C. R. Scotese’s PALEOMAP project through the [GPlates Web Service](https://gwsdoc.gplates.org/models/) at EarthByte, University of Sydney. This edition retains the summary statistic. It supplies no coastline polygons or outlines and grants no rights over the underlying model. Rebuilding the index needs separately sourced inputs and permission for the intended use.

Natural Earth supplied public-domain present-day geography. Tristan Hotham’s original text, charts and derived analysis are CC BY 4.0. Original code is MIT. Retain attribution and indicate changes. The licence for original contributions excludes third-party rights.

Run python code/fossil_plots.py to draw the grid figures from the supplied frames with pyproj, reportlab and PyMuPDF. Serve index.html from a local HTTP server. No historical coastline data are needed to view it.

# Data guide: Life on the Moving Map: 540 Million Years of Animal Fossils on the Drifting Continents, from the Paleobiology Database and the PALEOMAP Plate Model

This guide describes the data files offered alongside the PDF and the data-and-code archive in this record. The files are the same as those in the archive's `data/` folder, unchanged. Each section gives the row count and, for every column, its type and an example value taken from the file. A column description is given only where the study's README or code documents it; otherwise it is left blank.

## Files

- `extinctions.csv`
- `genera.csv`
- `groups_through_time.csv`
- `latitude_bands.csv`
- `pangaea_index.csv`

## extinctions.csv

What it is (from the README): The last-appearance measure at the five mass extinctions.

Rows: 5 (plus a header row). Columns: 6.

| Column | Type | Example | Description |
|---|---|---|---|
| k | text | eor |  |
| name | text | End-Ordovician |  |
| age | integer | 445 |  |
| standing | integer | 362 |  |
| lost | integer | 223 |  |
| lost_pct | number | 61.6 |  |

## genera.csv

What it is (from the README): Every genus: group, occurrences, collections, continents, oldest and youngest midpoint age.

Rows: 30,959 (plus a header row). Columns: 7.

| Column | Type | Example | Description |
|---|---|---|---|
| genus | text | Abadehceras |  |
| oldest_mid_ma | number | 257.00 |  |
| youngest_mid_ma | number | 257.00 |  |
| occurrences | integer | 1 |  |
| ncoll | integer | 1 |  |
| continents | integer | 1 |  |
| group | text | Ammonites |  |

## groups_through_time.csv

What it is (from the README): Genera and occurrences per group per 5 million years.

Rows: 869 (plus a header row). Columns: 6.

| Column | Type | Example | Description |
|---|---|---|---|
| group | text | Trilobites |  |
| group_key | text | tri |  |
| bin_young_ma | number | 250.0 |  |
| bin_old_ma | number | 255.0 |  |
| genera | integer | 6 |  |
| occurrences | integer | 46 |  |

## latitude_bands.csv

What it is (from the README): Palaeo-latitude of collections per group per 10 million years (10th, 50th, 90th percentiles).

Rows: 416 (plus a header row). Columns: 9.

| Column | Type | Example | Description |
|---|---|---|---|
| group | text | Trilobites |  |
| group_key | text | tri |  |
| bin_young_ma | number | 250.0 |  |
| bin_old_ma | number | 260.0 |  |
| collections | integer | 64 |  |
| palaeolat_p10 | number | -17.3 |  |
| palaeolat_median | number | 5.9 |  |
| palaeolat_p90 | number | 18.9 |  |
| abs_palaeolat_median | number | 8.3 |  |

## pangaea_index.csv

What it is (from the README): Land area, largest land mass and its share at each outline age.

Rows: 66 (plus a header row). Columns: 5.

| Column | Type | Example | Description |
|---|---|---|---|
| age | integer | 0 |  |
| largest_pct | number | 54.4 |  |
| land_mkm2 | number | 148.07 |  |
| largest_mkm2 | number | 80.49 |  |
| n_blocks_1mkm2 | integer | 5 |  |

