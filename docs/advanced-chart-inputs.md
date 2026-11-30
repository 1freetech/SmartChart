# Advanced chart input schemas (41–80)

All fields below are case-insensitive CSV/TSV/JSON column names. Advanced plots use these named fields (rather than the generic X/Y dropdowns). Supply finite numeric data in consistent units. The default theme is black with neon-green primary marks. All outputs are actual shapes from supplied data, previewed in Tkinter and exportable as SVG; the embedded example SVGs are separate synthetic illustrations.

| # | Chart | Required columns and interpretation |
|---|---|---|
| 41 | Ridgeline | group, value — common Gaussian KDE bandwidth |
| 42 | Q–Q | value — fitted normal quantiles versus ordered sample |
| 43 | P–P | value — fitted normal CDF versus plotting positions |
| 44 | ECDF | value — empirical cumulative step function |
| 45 | Forest | label, estimate, lower, upper — supplied interval endpoints |
| 46 | Error bar | x, estimate, lower, upper — supplied intervals |
| 47 | Residual | fitted, observed — computes observed minus fitted |
| 48 | ACF | value — ordered, equally spaced samples; biased sample ACF |
| 49 | PACF | value — ordered equally spaced samples; Durbin–Levinson recursion |
| 50 | Lag | value — lag one, in input order |
| 51 | Bode | frequency, gain_db, phase_deg — positive frequencies, supplied gain/phase |
| 52 | Nyquist | real, imag — supplied complex response, input order |
| 53 | Smith | real, imag — passive normalized reflection coefficients in unit disk |
| 54 | Nichols | phase_deg, gain_db — supplied response in order |
| 55 | Root locus | gain, real, imag, branch — supplied closed-loop poles, grouped by branch |
| 56 | Spectrogram | time, frequency, power — regularly spaced supplied spectral bins; no FFT |
| 57 | PSD | frequency, psd — supplied nonnegative spectral density, no estimator |
| 58 | Quiver | x, y, u, v — vector components with common display scale |
| 59 | Streamline | path, x, y — supplied ordered streamline vertices; no field integration |
| 60 | Contour | level, path, x, y — supplied ordered contour vertices; no interpolation |
| 61 | 3D scatter | x, y, z — normalized-axis oblique 2D projection |
| 62 | 3D surface | x, y, z — complete rectangular sample grid, projected quadrilateral faces |
| 63 | 3D mesh | face, x, y, z — three supplied vertices per face |
| 64 | Isosurface | face, x, y, z, level — one supplied threshold, three vertices per face; no volume solver |
| 65 | Ternary | a, b, c — nonnegative fractions summing to one |
| 66 | Parallel coordinates | 3–8 complete numeric columns; independent axis normalization |
| 67 | Scatterplot matrix | 3–8 complete numeric columns, max 500 observations; diagonal histograms |
| 68 | Carpet | u, v, x, y — supplied response grid, two parameter families |
| 69 | Polar | angle_deg, radius — degrees counterclockwise from right, nonnegative radius |
| 70 | Icicle | path, value — unique slash-separated leaf paths; parent totals computed |
| 71 | OHLC | date, open, high, low, close — validated bounds, ordered dates |
| 72 | Fan | time, median, lower50, upper50, lower90, upper90 — supplied nested intervals |
| 73 | Horizon | time, value — signed series; three magnitude bands in separate sign lanes |
| 74 | Streamgraph | time plus at least two nonnegative numeric components; centered baseline |
| 75 | Drawdown | time, value — positive values; percent decline from running peak |
| 76 | Order book | side (bid/ask), price, quantity — noncrossed snapshot; cumulative depth |
| 77 | Load duration | value — nonnegative equally spaced samples, sorted descending |
| 78 | Learning | cumulative, value — positive cumulative output; measured performance, no fitted model |
| 79 | Pareto frontier | x, y — both objectives minimized; computes nondominated points |
| 80 | Network | source, target — undirected edge list, circular layout, up to 80 nodes |

For time columns use increasing numeric times or chronologically sorted ISO-like labels. For sample-based methods, preserve sampling order and spacing. Supply model/estimator details, measurement units and interval definitions in publication. Projection and layout are not physical coordinates unless explicitly supplied. SVG images are static; the desktop GUI provides chart selection and export, not interactive 3D rotation.

## Example

```csv
time,value
1,100
2,120
3,90
4,130
```

Choose Drawdown chart to render 0%, 0%, -25%, 0%. The output derives from the supplied series, not from the synthetic atlas image.

## Verify

```sh
python scripts/sync_catalog.py --check
python -m unittest discover -s desktop -p "test_*.py" -v
```
