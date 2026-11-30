# SmartChart 81–100: data contracts and methods

All inputs use case-insensitive named CSV, TSV or JSON columns. All examples are synthetic fixtures included in smartchart.py, not observed engineering or market data. The renderers emit native Tkinter preview shapes and static SVG. The new example images are generated from the fixtures, not hand-drawn placeholders.

| # | Chart | Required columns | Method / limitation |
|---|---|---|---|
| 81 | ROC | label, score | Binary labels; grouped thresholds, trapezoidal AUC |
| 82 | Precision-recall | label, score | Binary labels; grouped thresholds, average precision |
| 83 | Confusion matrix | actual, predicted | Class counts and accuracy; up to 20 classes |
| 84 | Calibration | label, score | Probabilities in [0,1], 10 equal-width bins |
| 85 | SHAP beeswarm | feature, shap_value, feature_value | Provided SHAP contributions; deterministic collision spacing, per-feature color normalization |
| 86 | Silhouette | cluster, silhouette | Supplied coefficients in [-1,1], sorted per cluster |
| 87 | Kaplan–Meier | time, event | Right-censored product-limit estimator; event 0/1 |
| 88 | Weibull probability | failure_time | Positive complete uncensored failures, median-rank linear fit |
| 89 | Hazard | time, events, exposure | Interval event count / person-time or equipment-time exposure |
| 90 | Bland–Altman | method_a, method_b | Paired differences versus means; bias and approximate 95% agreement limits |
| 91 | CUSUM | sample, value, target, sigma | Standardized two-sided cumulative sums; k=0.5, h=5 |
| 92 | EWMA | sample, value, target, sigma | Lambda=0.2, time-varying 3-sigma limits |
| 93 | Eye | trace, phase, amplitude | Aligned trace overlay, phase 0–2 UI; no clock recovery or compliance mask |
| 94 | Constellation | i, q | Equal-scale I/Q scatter; no EVM inference |
| 95 | Psychrometric | temperature_c, rh_percent, pressure_kpa | Approximate Buck vapor-pressure correlation, fixed pressure, 0–60 C, RH curves |
| 96 | Moody | reynolds, relative_roughness | Darcy factor 64/Re or Colebrook; excludes transition |
| 97 | Pressure–enthalpy | path, enthalpy_kjkg, pressure_kpa | Supplied state paths; log10 pressure, no equation-of-state solver |
| 98 | Lorenz | amount | Sorted equal-weight nonnegative amounts; trapezoidal Gini |
| 99 | Efficient frontier | risk, expected_return | Nondominated candidate portfolios; not a continuous optimizer |
| 100 | Dendrogram | label, x, y | Average-linkage Euclidean clustering, 2–80 labelled observations |

Supply consistent units and document source, assumptions and model boundaries. For SHAP, silhouette, eye and refrigerant charts, upstream calculations or instrument measurements are required. The psychrometric implementation plots humidity ratio and RH contours, not every line family of a full HVAC design chart. Financial inputs are supplied estimates, not forecasts made by SmartChart.

## Reproduce

```sh
python -m unittest discover -s desktop -p "test_*.py" -v
python scripts/export_data_renderings.py build/data-renderings
```

The exporter writes one SVG and its input CSV for each numbered chart, plus a manifest. The original 80 archived images are preserved.
