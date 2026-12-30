# Newsroom templates

These examples use synthetic data. Each preview has a matching editable CSV and JSON recipe. The old horizontal bar presets have been removed. Select a chart by ID because the catalog numbers have been reused.

## 123 · Event raster

Each tick marks an event. Vertical alignment reveals coincident events across racks. Use a shared clock in minutes and short lane names. Simultaneous events in one lane overlap.

![Rack event timing](123-eventRaster.svg)

## 124 · Packed circles

Area encodes a positive amount, such as installed megawatts by energy source. Use 2–10 distinct short labels and consistent units. The packing algorithm chooses the positions. Nearby circles do not indicate related sources.

![Illustrative generation capacity](124-circlePack.svg)

## 125 · Stem-and-leaf plot

Read the stem as all digits except the last and each leaf as one final digit. Repeated leaves retain repeated readings, such as identical latency measurements in milliseconds. Supply nonnegative whole numbers in one unit.

![Illustrative latency readings](125-stemLeaf.svg)

From the repository root, run `python desktop/smartchart.py --render-template atlas/newsroom/123-eventRaster.json --data atlas/newsroom/123-eventRaster.csv --output chart.svg`. Substitute the matching filenames for other templates.
