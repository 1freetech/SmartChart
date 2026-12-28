# BitcoinVersus.Tech Data Visualization Atlas

The **Python/Tkinter SmartChart application** has 122 chart types. See the [ranked ribbon and vertical Sankey fan-out gallery](flows/README.md) for entries 121–122. The historical guide below covers the original **40 chart types** across eight families using their original numbers. Each entry has historical methodology, textbook notes, citations, reporting cautions, and illustrative SVG artwork.

## Open in the Python desktop app

Download the complete SmartChart repository and run `python desktop/smartchart.py`. Select the **122-chart atlas** tab to browse the catalog. No browser, JavaScript, or web server is needed. A historical HTML edition is available in the [original chart-atlas project](https://github.com/1freetech/Bitcoinversus.tech/tree/main/editorial/chart-atlas) but is not part of the Python-only SmartChart runtime.

## Illustrated guide

[40 Types of Charts Explained, With Examples and When to Use Them](https://bitcoinversus.tech/2026/10/31/40-types-of-charts-explained-visual-guide-examples/) features all 40 independently linked SVG chart illustrations with simple encyclopedic explanations and supporting videos.

## Chart examples

All graphics are **schematic, synthetic examples**. They are not actual reported measurements. Replace example values with source-verified data before use in a quantitative story.

| # | Chart type | Family | Image |
|---:|---|---|---|
| 1 | Line chart | Trends | [SVG](examples/01-line.svg) |
| 2 | Area chart | Trends | [SVG](examples/02-area.svg) |
| 3 | Stacked area | Trends | [SVG](examples/03-stackedArea.svg) |
| 4 | Step chart | Trends | [SVG](examples/04-step.svg) |
| 5 | Candlestick | Trends | [SVG](examples/05-candlestick.svg) |
| 6 | Sparkline | Trends | [SVG](examples/06-spark.svg) |
| 7 | Slopegraph | Trends | [SVG](examples/07-slope.svg) |
| 8 | Bump chart | Trends | [SVG](examples/08-bump.svg) |
| 9 | Horizontal / vertical bar | Comparisons | [SVG](examples/09-bars.svg) |
| 10 | Grouped bars | Comparisons | [SVG](examples/10-groupedBars.svg) |
| 11 | Stacked bars | Comparisons | [SVG](examples/11-stackedBars.svg) |
| 12 | 100% stacked bars | Comparisons | [SVG](examples/12-percentBars.svg) |
| 13 | Lollipop | Comparisons | [SVG](examples/13-lollipop.svg) |
| 14 | Dumbbell | Comparisons | [SVG](examples/14-dumbbell.svg) |
| 15 | Bullet | Comparisons | [SVG](examples/15-bullet.svg) |
| 16 | Waterfall | Comparisons | [SVG](examples/16-waterfall.svg) |
| 17 | Pareto | Comparisons | [SVG](examples/17-pareto.svg) |
| 18 | Tornado | Comparisons | [SVG](examples/18-tornado.svg) |
| 19 | Histogram | Distributions | [SVG](examples/19-histogram.svg) |
| 20 | Box-and-whisker | Distributions | [SVG](examples/20-boxplot.svg) |
| 21 | Violin | Distributions | [SVG](examples/21-violin.svg) |
| 22 | Dot / beeswarm | Distributions | [SVG](examples/22-dot.svg) |
| 23 | Density curve | Distributions | [SVG](examples/23-density.svg) |
| 24 | Scatter plot | Relationships | [SVG](examples/24-scatter.svg) |
| 25 | Bubble chart | Relationships | [SVG](examples/25-bubble.svg) |
| 26 | Heatmap | Relationships | [SVG](examples/26-heatmap.svg) |
| 27 | Hexbin plot | Relationships | [SVG](examples/27-hexbin.svg) |
| 28 | Pie / donut | Composition | [SVG](examples/28-donut.svg) |
| 29 | Treemap | Composition | [SVG](examples/29-treemap.svg) |
| 30 | Waffle | Composition | [SVG](examples/30-waffle.svg) |
| 31 | Sunburst | Composition | [SVG](examples/31-sunburst.svg) |
| 32 | Sankey | Flows | [SVG](examples/32-sankey.svg) |
| 33 | Funnel | Flows | [SVG](examples/33-funnel.svg) |
| 34 | Gantt / timeline | Operations | [SVG](examples/34-gantt.svg) |
| 35 | Calendar heatmap | Operations | [SVG](examples/35-calendar.svg) |
| 36 | Control chart | Operations | [SVG](examples/36-control.svg) |
| 37 | Gauge | Operations | [SVG](examples/37-gauge.svg) |
| 38 | Radar / spider | Operations | [SVG](examples/38-radar.svg) |
| 39 | Choropleth map | Geography | [SVG](examples/39-choropleth.svg) |
| 40 | Proportional-symbol map | Geography | [SVG](examples/40-symbolMap.svg) |

## Editorial data standards

- Choose the format according to the analytical question, not visual fashion.
- Use the correct units, scales, date windows and denominators; show measured data separately from forecasts.
- Cite the exact primary data source and methodology adjacent to charts.
- Do not imply causation from correlation.
- For geographic maps, verify places and use rates when region size or population would otherwise distort the comparison.
- In BitcoinVersus.Tech WordPress stories, embed images as native image blocks, verify live display and supply descriptive alt text.

Further reading: [Datawrapper's chart-type guide](https://www.datawrapper.de/blog/chart-types-guide) and the [Financial Times Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary).
