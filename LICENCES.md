# Life on the Moving Map · Data and reuse

The Paleobiology Database (https://paleobiodb.org/), data accessed 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Records were selected, grouped, binned by age and location and plotted in Equal Earth. Ancient positions come from the database’s PALEOMAP-based palaeocoordinates. The downloadable frames contain fossil cells. The map switches between ancient and present-day positions.

The Pangaea index describes the share of land in the largest connected mass. The original analysis used C. R. Scotese’s PALEOMAP project through the [GPlates Web Service](https://gwsdoc.gplates.org/models/) at EarthByte, University of Sydney. This edition retains the summary statistic. It supplies no coastline polygons or outlines and grants no rights over the underlying model. Rebuilding the index needs separately sourced inputs and permission for the intended use.

Natural Earth supplied public-domain present-day geography. Tristan Hotham’s original text, charts and derived analysis are CC BY 4.0. Original code is MIT. Retain attribution and indicate changes. The licence for original contributions excludes third-party rights.

Run python code/fossil_plots.py to draw the grid figures from the supplied frames with pyproj, reportlab and PyMuPDF. Serve index.html from a local HTTP server. No historical coastline data are needed to view it.
