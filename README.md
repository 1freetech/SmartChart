# SmartChart — Python-only desktop chart studio

SmartChart is an offline **Python 3.12+ / Tkinter** desktop application. The application and automated tests are written in Python; **no Node.js, JavaScript, HTML browser frontend, CSS, or web server is required**. JSON chart metadata and SVG illustrations are retained as data/assets, not executable application code.

## Single-file 125-chart data-driven studio

The canonical executable source is [`desktop/smartchart.py`](desktop/smartchart.py). All **125 chart definitions, synthetic examples, and data-driven chart renderers** are included in the standalone Python file. Copy it into a clean directory and run it with Python 3.12+ and Tkinter. No external JSON, SVG, Node.js, internet connection or other repository is required for chart rendering or example export.

- Legacy charts 01–40: the original Python data-driven engine, with its standalone fallback embedded.
- Legacy charts 41–80: advanced statistical, engineering, scientific, financial and network visualization code, using the same Tkinter preview and SVG export pipeline.
- Legacy charts 81–100: machine learning, reliability, process control, communications, thermal/fluid engineering, economics and finance. Definitions, fixture datasets and rendering code are in the same Python file; the 20 example SVGs are generated directly from their fixtures at runtime.
- Charts 101–120: twenty additional data-driven comparison, set, financial, engineering and quality-control formats; see [expanded catalog](docs/expanded-chart-inputs.md).
- Charts 123–125 add [benchmark gaps, available power and daily mining electricity costs](atlas/newsroom). Replace the synthetic CSV rows with your own observations. Use short, unique labels (12 characters or fewer).
- Charts 121–122 add the [ranked ribbon and vertical Sankey fan-out](atlas/flows/README.md). The gallery includes portrait previews, editable CSV data and JSON recipes.
- Existing charts are displayed in reverse order: old 100 is new 1, old 1 is new 100. Stable IDs and historical example paths are preserved. New charts are appended at 101–125.
- Select a chart in the Atlas tab to see its required input columns or export its original synthetic SVG.
- The recommender considers all 125 types and checks advanced schemas before recommending a candidate. See [advanced chart input schemas](docs/advanced-chart-inputs.md) for required columns, calculations and limitations; see [charts 81–100](docs/more-chart-inputs.md) for the new schemas.
- Keep the two authoring catalogs and 80 original illustrations in this repository synchronized with the embedded copy using `python scripts/sync_catalog.py --check`.

Advanced plots that require upstream scientific computation (e.g. contour paths, streamlines, spectral estimates, closed-loop poles or triangulated isosurfaces) render supplied numeric results; SmartChart does not claim to solve those underlying models.

## Run from source

Download `desktop/smartchart.py` alone, or clone the repository for development and tests. Python must include Tkinter.

```sh
python desktop/smartchart.py
```

For packaged Windows, macOS, and Linux executables, check the [Python desktop build](https://github.com/1freetech/SmartChart/actions/workflows/python-desktop.yml) for the exact source commit. Download only an unexpired artifact from a successful job for your OS. A Linux artifact does not validate Windows or macOS, and old artifacts do not validate current main. PyInstaller packages are unsigned and automated packaged GUI self-tests are not full manual GUI acceptance.

The historical 40-chart browser frontend is preserved on [archive/browser-fallback](https://github.com/1freetech/SmartChart/tree/archive/browser-fallback), independently of the Python-only main branch. Browser execution and 100-chart parity are not certified. See [issue #5](https://github.com/1freetech/SmartChart/issues/5).

## Features

- Load or paste CSV, TSV, and JSON tables (local only); inspect columns and values.
- Recommend compatible charts, select axes, and preview all 125 atlas chart formats where required fields and valid semantics are supplied. Base renderers are Bar, Line, Area, Scatter, Histogram and Donut; the atlas engine covers specialized formats.
- Export the current dataset as UTF-8 CSV and rendered charts as SVG.
- Browse all **125 chart types**, methodological cautions, available source links and synthetic SVG examples through Python's atlas tab. Export any embedded example; data-driven chart studio previews and matching SVG exports remain available for all 125 when the required input schema is supplied.
- Keep reported measurements distinct from synthetic examples; name units, data sources, and time periods.

**Scope/portability:** The chart studio now offers 125 formats and evaluates all 125 as recommendation candidates. Some specialized types need strict schemas: OHLC for candlesticks, normalized 0–100 measures for radar, task/start/end for Gantt, source/target/weight for Sankey, verified latitude/longitude for symbols and GeoJSON Polygon or MultiPolygon geometry for choropleths. The algorithm provides heuristics, not domain validation; verify units, aggregations, dates and map joins before publishing. The standalone script bundles an offline fallback engine, while the complete repository also contains its maintainable source in `desktop/atlas_renderers.py`.

## Repository layout

- `desktop/smartchart.py`: Python application, 125 source-contained definitions and examples, 125 data-driven renderers (original fallback and advanced engine), parsing, advice, and desktop interface.
- `desktop/atlas_renderers.py`: maintainable full-atlas layout engine and forty-format suitability heuristics.
- `desktop/gui_smoke.py`, `desktop/test_smartchart.py`, `desktop/test_atlas_renderers.py`: Python GUI, model and per-chart regression checks; `desktop/test_advanced_renderers.py` exercises charts 41–80; `desktop/test_more_renderers.py` exercises legacy charts 81–100 plus new charts 101–125, `desktop/test_flow_renderers.py` checks both flow layouts and their sample data, and `desktop/test_expanded_atlas.py` checks numbering and new renderers.
- `tests/test_catalog.py`: Python atlas integrity and Python-only source audit.
- `atlas/catalog.json` and `atlas/extension/catalog.json`: authoring metadata for charts 01–40 and 41–80.
- `atlas/examples/` and `atlas/extension/examples/`: 80 synthetic SVG authoring illustrations; `atlas/2026/`: editorial chart assets.
- `docs/`: original 40-chart textbook, selection methodology, and migration notes.
- `.github/workflows/`: Python tests, headless GUI smoke checks and PyInstaller packaging.

## Reusable templates for all 125 chart formats

Every chart has a versioned JSON recipe with a stable renderer ID, sample data,
axis selection, input notes and provenance metadata. Use the atlas's **Use
editable template** / **Save template JSON** buttons, or use the same standalone
Python program without opening a GUI:

```sh
python desktop/smartchart.py --list-templates
python desktop/smartchart.py --template line --output chart.json
python desktop/smartchart.py --validate-template chart.json
python desktop/smartchart.py --render-template chart.json --output chart.svg
python desktop/smartchart.py --export-templates build/templates
```

Use `--data your-data.csv` for replacement data when validating/rendering a
recipe. The full export includes 125 JSON recipes, 125 editable CSVs, 125 live
SVG previews and an index. These are available from the Python-only workflow's
`SmartChart-120-templates` artifact (historical name) on successful runs. Templates contain
synthetic starter data, not real observations. See [Template authoring and
renderer audit](docs/chart-templates.md) for data contracts, human/AI workflows,
and verification scope.

## Test

```sh
python scripts/sync_catalog.py --check
python -m unittest discover -s desktop -p "test_*.py" -v
python -m unittest discover -s tests -p "test_*.py" -v
```

Linux CI exercises Tkinter using Xvfb. Every OS packages and runs the executable's GUI self-test in a clean temporary directory, checking imports, chart previews, real CSV/SVG exports, atlas loading and invalid-input cleanup. Run interactively on target operating systems before treating installer/GUI behavior as fully validated.

## Data-rendered example images

Generate all 125 SVGs and matching CSVs from synthetic fixtures, including a numbered manifest.

```sh
python scripts/export_data_renderings.py --all build/current-renderings
```

Without `--all`, this script reproduces the original 120-chart selection for the [snapshot workflow](https://github.com/1freetech/SmartChart/actions/workflows/test.yml). The existing `atlas/data-rendered/` and `atlas/data-rendered-v120/` archives retain their historical numbering. The [flow gallery](atlas/flows/README.md) stores the two additional examples and reference recipes. The desktop app and `--export-templates` include all 125 formats by default.

## Editorial standards

For publication, verify the underlying data and units, put normal bar charts on zero baselines, distinguish observations from forecasts, and avoid interpreting correlation as causation. Atlas SVG thumbnails illustrate chart shapes; they are **not observed data**.

Original atlas attribution: [BitcoinVersus.Tech chart atlas](https://github.com/1freetech/Bitcoinversus.tech/tree/main/editorial/chart-atlas).


## Default SmartChart editorial theme — November 29, 2026

User-authorized standing preference: apply the BitcoinVersus.Tech black-background / neon-green technical theme to all newly created editorial SmartCharts by default, including financial, PEI, scientific and engineering charts and recurring chart updates, unless the editor explicitly requests another style. The three supplied PEI chart references establish the visual language, not reusable data or a mandatory chart type.

- Solid black or near-black plot and figure background (#000000 or #080808); no navy background.
- Primary series and BitcoinVersus.Tech branding: bright neon green (suggested #39FF14). Comparison series: orange (#FF941F), white/light gray (#E6E6E6), red (#FF4545) or blue (#438BFF) when meaningful. Preserve semantic colors, readable contrast and differentiate series with line styles/markers as well as color.
- Bold, prominent, high-contrast title; clear subtitle when useful; white or green axis labels, subtle dark gray/green grids, readable legends and precise value labels where they do not overlap.
- For new branded editorial visuals, use exactly one canonical BitcoinVersus.tech watermark: neon-green text on a solid black backplate, always bottom-left, preserving the approved typography, proportions and padding. Preserve units, date range, scale, source, methodology and relevant uncertainty/observed-versus-model distinctions. Avoid decorative callout boxes and crowded labels. This is an editorial requirement, not a claim that every application export already implements it.
- Choose the best applicable chart from all 125 catalog/reference formats independently of the theme. Do not force line charts, red/green semantics, PEI labels, data or numerical assumptions onto unrelated subjects. Use zero-based ordinary bars and appropriate linear/log scales; never change data for visual effect.
- Use wide landscape proportions when appropriate, responsive legibility and inspect the exported chart and actual published view; distinguish static images from interactive charts. Do not claim visibility or playback from saved markup.
- Applies prospectively; do not bulk restyle existing articles or historical figures without instruction.


## Editorial governance — December 1, 2026

[Master Recursive Learning & Content Engineer v12.0](https://github.com/1freetech/Bitcoinversus.tech/blob/main/editorial/MASTER_RECURSIVE_LEARNING_CONTENT_ENGINEER_V12.0.md). BitcoinVersus editorial chart selection follows v12.0: use the entire current executable catalog, verified data and meaningful comparisons, accurate units, approved styling and actual rendering evidence. This reference does not change SmartChart software or claim its tests were run.

## SmartChart Title & Description GODLAW — December 19, 2026

**Describe the data. Do not debate the data. Verify rigorously, visualize professionally, and present confidently.**

- Use concise, professional, metric-first titles that directly identify the statistics displayed. Include the subject, measurement units and reporting period where useful.
- Avoid rhetorical questions, argumentative titles, awkward phrasing, defensive commentary and unnecessary skepticism toward verified data.
- Select the chart format that best communicates the statistics. Use faithful scales, accurate proportions, readable labels and uncluttered layouts.
- Write professional SmartCaptions (3–6 complete sentences, italicized in editorial articles) explaining the actual findings, trends, comparisons and relevant context without fighting or undermining the chart.
- Preserve verified sources, material methodological limitations and distinctions between confirmed measurements, reported figures, estimates, projections and synthetic examples.
- Retain approved BitcoinVersus.tech styling and exactly one watermark per branded editorial visual.

Examples of preferred titles:

- Bitcoin Network Hashrate Growth
- Annual Revenue by Company
- NBA Player Salaries vs. Estimated Market Value
- ASIC Energy Efficiency (J/TH)
- Global AI Accelerator Market Share
- Electricity Generation by Energy Source

**The chart presents the statistics. The caption explains the statistics. The article provides the broader analysis.**

This standing editorial rule applies across all categories and all 125 SmartChart formats. It does not change application code or imply that synthetic examples are verified real-world measurements.
