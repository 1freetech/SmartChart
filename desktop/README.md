# SmartChart — Python/Tkinter desktop

Run `python desktop/smartchart.py` from the repository root with Python 3.12+ and Tkinter installed. The Python application imports local CSV, TSV and JSON datasets (or pasted tabular data), infers numeric columns, recommends compatible chart types, previews charts in a native Tkinter canvas, and exports data to CSV and the rendered chart to SVG. No data is sent to a server.

## Chart support and limitations

The atlas contains **122 named data-driven chart methods**. The original 40-format engine is preserved, and the advanced engine for methods 41–122 is implemented directly in `smartchart.py`. All 122 use the same shape protocol for native Tkinter preview and SVG export. Required fields and valid semantics vary; a renderer's presence does not imply that arbitrary input is appropriate.

The original and advanced regression suites exercise representative datasets and validate SVG structure. Fixture coverage is not certification of every numerical or visual interpretation.

All 122 definitions, synthetic examples and rendering engines are available in the standalone Python source. Select any entry in the Atlas tab for required fields or export its original example SVG. See [advanced input schemas](../docs/advanced-chart-inputs.md) for supported input contracts and computational boundaries. Both original authoring catalogs and SVG illustrations remain in the same repository. The subsequent definitions and fixtures live in the same script. See [legacy charts 81–100](../docs/more-chart-inputs.md), [charts 101–120](../docs/expanded-chart-inputs.md) and [flow layouts 121–122](../atlas/flows/README.md).

## Browser frontend and parity

The earlier JavaScript/HTML frontend is preserved on the [archive/browser-fallback branch](https://github.com/1freetech/SmartChart/tree/archive/browser-fallback), pinned to the pre-retirement revision `29eb6f8`. The current main branch remains Python-only; the `atlas` illustrations are static reference SVGs. The archived frontend is a historical 40-chart fallback, not a 100-chart browser port. Browser execution and parity remain unverified; see [issue #5](https://github.com/1freetech/SmartChart/issues/5).

## Cross-platform downloads and testing

[Python desktop build](https://github.com/1freetech/SmartChart/actions/workflows/python-desktop.yml) builds Windows, macOS and Linux PyInstaller artifacts. Select the latest successful run **for the desired source commit** and download the matching operating-system artifact. GitHub Actions package-launch smoke tests check basic executable startup, but do not establish complete manual GUI functionality on each OS. Unsigned binaries may require local operating-system approval.

Run the source regression suites:

```sh
python -m unittest discover -s desktop -p "test_*.py" -v
python -m unittest discover -s tests -p "test_*.py" -v
```

Linux CI also runs the Tkinter GUI smoke test under Xvfb, including actual CSV/SVG file exports and invalid-input cleanup. A successful individual OS job provides evidence only for that OS; check the commit SHA and artifact expiration before downloading. Remaining release acceptance includes real platform launches, file dialogs, accessibility, renderer-specific visual checks, data/units validation and import/export round trips. See the workflow run logs for tests actually executed.
