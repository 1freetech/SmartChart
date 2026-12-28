# SmartChart flow charts

Use **121** to compare rankings over two periods. Use **122** to compare the sizes of branches in one snapshot. Both work offline in [SmartChart](../../desktop/smartchart.py). The two portrait previews use figures transcribed from supplied screenshots. Treat them as layout references. The figures have not been independently verified.

| 121 · Ranked ribbon chart | 122 · Vertical Sankey fan-out |
|:---:|:---:|
| [![Ranked ribbons comparing ten countries in 1990 and 2024](co2-reference.svg)](co2-reference.svg) | [![Seven AI platforms with proportional bands and estimate labels](ai-reference.svg)](ai-reference.svg) |
| [CO₂ recipe](co2-reference.json) · [Values](co2-reference.csv) | [AI recipe](ai-reference.json) · [Values](ai-reference.csv) |
| [Synthetic starter](121-rankedRibbon.json) · [CSV](121-rankedRibbon.csv) · [Desktop preview](121-rankedRibbon.svg) | [Synthetic starter](122-verticalSankey.json) · [CSV](122-verticalSankey.csv) · [Desktop preview](122-verticalSankey.svg) |

## How to reuse them

Open a JSON recipe in SmartChart, or select a chart under **Atlas → Use editable template**. Edit the rows, click **Analyze pasted data** and export SVG. For automated use, run these commands from the repository root.

```sh
python desktop/smartchart.py --template rankedRibbon --output ranks.json
python desktop/smartchart.py --template verticalSankey --output branches.json
python desktop/smartchart.py --validate-template ranks.json --data atlas/flows/121-rankedRibbon.csv
python desktop/smartchart.py --render-template ranks.json --data atlas/flows/121-rankedRibbon.csv --output ranks.svg
python desktop/smartchart.py --render-template branches.json --data atlas/flows/122-verticalSankey.csv --output branches.svg
```

Set `metadata.layout` to `portrait` (850 × 1100) or `landscape` (920 × 550). Update the visible title, units, period, source, data status and optional note whenever you replace the data. The `--data` option replaces only the rows. The full source remains in the SVG description if the footer shortens it. Keep labels concise. Use the same unit throughout a dataset and supply plain numbers. The renderer abbreviates large values as M, B or T.

## 121 · Ranked ribbon chart

Use `rankedRibbon` for changing ranks and amounts. This [ribbon chart](https://learn.microsoft.com/en-us/power-bi/visuals/desktop-ribbon-charts) has an alluvial-style layout. The curved band connects two observations of the same category. Its thickness can change. It does not measure a transfer between countries or a continuous time series.

- Supply one `category,period,value` row per observation. The first period encountered goes on the left. The second goes on the right.
- Use up to ten distinct categories per side, with at least one shared category. Match spelling and case. Each side sorts independently from largest to smallest, preserving input order for ties.
- Both sides share a scale. Values must be finite and nonnegative, with at least one positive value per period. An observed zero tapers to a point. Omit missing records. The grey endpoints identify one-sided records.

The CO₂ reference reproduces the rounded labels for the ten largest emitters in each year. The graphic credits the Global Carbon Project via Our World in Data for fossil CO₂ and cement and splits the 1990 USSR by republic. Six countries appear in both lists. A country outside one list may still have emissions that year.

## 122 · Vertical Sankey fan-out

Use `verticalSankey` for a single set of weighted branches. Like a [Sankey diagram](https://helpcenter.flourish.studio/hc/en-us/articles/8761554356879-Sankey-diagram-an-overview), the fan-out uses width to encode magnitude. The staggered ends make room for labels. Their height carries no additional measurement. For measured flows between named sources and destinations, use the existing `sankey` renderer, number 69.

- Supply `branch,value` for two to ten distinct branches. Use positive finite weights. Optionally add `qualifier` with `est.` for an estimate, `+` for a lower bound, or an empty field.
- Branches sort by value. Ties retain input order. Each branch keeps the same width at both ends. The short dashes are decorative and do not represent counts.
- The AI reference uses the labels in the @asht_talks screenshot. It gives no common reporting date. Estimates and lower bounds retain their qualifiers. People can use several platforms, so the chart shows no combined audience or market share.

[Instagram reel supplied with the screenshots](https://www.instagram.com/reel/DgItgiiydXA/). The screenshot labels are the source for these examples. Verify the original measurements, scope and reporting dates before publication.
