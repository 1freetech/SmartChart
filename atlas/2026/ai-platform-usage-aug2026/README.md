# AI Platform Usage: Mobile App vs Web (August 2026)

![BitcoinVersus.tech grouped vertical usage indexes](ai-usage.webp)

This editorial example reuses SmartChart's existing **Grouped bars** renderer
(stable ID `groupedBars`, display number 91 in the 120-chart atlas). It adds no
renderer, changes no catalog entries, and does not duplicate a chart format.

## Source and interpretation

[Digital 2027 Global Overview](https://wearesocial.com/wp-content/uploads/2026/10/Digital-2027-Global-Overview.pdf#page=196),
pp. 196–197, Similarweb App Intelligence mobile app MAU and Similarweb web user
indexes, global August 2026. The 14 reported index values in `data.csv`
are reproduced without converting them to counts. Both indexes separately
normalize ChatGPT to 100; mobile and website audiences can overlap and cannot
be added, deduplicated, or interpreted as market shares. The graphic orders
platforms by the mobile app measurement. A higher web index than mobile index
does not establish a larger absolute website audience: the denominators differ.

## Reuse the native chart

From the repository root:

```sh
python desktop/smartchart.py --validate-template atlas/2026/ai-platform-usage-aug2026/recipe.json
python desktop/smartchart.py --render-template atlas/2026/ai-platform-usage-aug2026/recipe.json --output native.svg
python desktop/smartchart.py --render-template atlas/2026/ai-platform-usage-aug2026/recipe.json --data atlas/2026/ai-platform-usage-aug2026/data.csv --output native-csv.svg
```

The native SVG is a structural preview (it is not the styled publication chart).
The CSV re-import generated identical native SVG bytes with the same interpreter.

## Publication design

The optional `render.py` script applies the black editorial background,
neon-green mobile series (#39FF14), orange web series (#FF941F), thinner vertical
grouped bars, zero baseline, precise labels, channel legend and source notes.
It uses a single byte-exact approved WordPress watermark #34354 at bottom-left
and refuses substitutes. It is editorial tooling, separate from the standard
library-only desktop application and its 120 supported renderer definitions.

With Python 3.12, Matplotlib 3.10.8, Pillow 13.0.0 and NumPy 2.3.5 installed,
download the approved watermark and run the optional script from this directory:

```sh
curl -fsSL https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png -o watermark.png
python render.py --data data.csv --watermark watermark.png --output ai-usage.webp
```

The publication image is 1920 × 1080; SHA-256
`bfb5e0f20f216ff1848498a3e26d88a470ab3d9dd01fbb2c37320c07d5ac1006`.
The final script reproduced byte-identical WebP on the tested environment;
different renderer/font versions may affect raster bytes. The actual WordPress
media #63474 [published asset](https://bitcoinversus.tech/wp-content/uploads/2026/12/ai-mobile-app-web-usage-index-august-2026-smartchart.webp)
returned the same SHA-256 independently.

Validation: catalog sync (80 authoring definitions and original SVGs), all 29
desktop unit tests plus 3 catalog tests, native template validation, CSV
re-import parity, and inspection of the final branded WebP. No cross-platform
packaged GUI claim.
