# SmartChart 120: reversed atlas and twenty new formats

The original 100 formats retain their stable renderer IDs. New display number = 101 − legacy number for these 100 records. The new formats have display numbers 101–120. The original authoring JSON and historical 100-image archive remain unchanged. The current exporter includes both display and legacy numbers in its manifest.

| Display # | Chart | Required fields |
|---:|---|---|
| 101 | Floating range bars | category, low, high |
| 102 | Population pyramid | age_group, male, female |
| 103 | Marimekko chart | category, segment, amount |
| 104 | UpSet plot | sets, count |
| 105 | Connected scatterplot | order, x, y |
| 106 | Wind rose | direction_deg, frequency |
| 107 | Taylor diagram | model, stddev, correlation |
| 108 | Bias–centered RMSE diagram | model, bias, centered_rmse |
| 109 | Option payoff diagram | underlying, strike, premium, option_type |
| 110 | Yield curve | maturity_years, yield_percent |
| 111 | Volatility smile | moneyness, implied_vol_percent |
| 112 | Break-even chart | units, revenue, total_cost |
| 113 | Earned value chart | period, planned_value, earned_value, actual_cost |
| 114 | p control chart | sample, defectives, inspected |
| 115 | c control chart | sample, defects |
| 116 | u control chart | sample, defects, exposure |
| 117 | Moving range chart | sequence, value |
| 118 | Proportion funnel plot | sample_size, proportion, benchmark |
| 119 | Hovmöller diagram | time, position, intensity |
| 120 | Renko chart | sequence, close, brick_size |

All 20 use supplied data and deterministic synthetic fixtures through the existing Python Tkinter and SVG geometry pipeline. The recommendation engine evaluates required fields and rejects invalid numeric semantics. The examples are not measured data. Taylor diagrams do not infer reference standard deviation; the bias–centered RMSE diagram does not infer the sign of dispersion error; wind rose requires 30-degree pre-binned bearings; Renko uses closes and two-brick reversals. Control limits depend on the stated statistical assumptions.

Run `python -m unittest discover -s desktop -p "test_*.py" -v` and `python scripts/export_data_renderings.py build/data-renderings`. Verify all 120 generated SVGs and CSVs, the manifest, and packaged GUI smoke tests before release. The expanded archive workflow writes to a separate directory on main, retaining historical chart references.
