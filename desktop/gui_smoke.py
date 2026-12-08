"""Tkinter UI smoke checks; run under xvfb-run on Linux."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from xml.etree import ElementTree
from smartchart import SmartChartApp, svg_document


def main():
    app = SmartChartApp()
    try:
        app.update()
        assert len(app.rows) >= 3, "Startup data analysis failed"
        assert app.shapes, "Startup chart preview not rendered"
        app.chart.set("Scatter")
        app.xaxis.set("Year")
        app.yaxis.set("ASIC efficiency J/TH")
        app.draw()
        app.update()
        assert "<svg" in svg_document(app.shapes), "Scatter SVG not rendered"
        for label, dataset in (
            ("CSV", "Label,Value\nA,4\nB,7\nC,5"),
            ("TSV", "Label\tValue\nA\t4\nB\t7\nC\t5"),
            ("JSON", '[{"Label":"A","Value":4},{"Label":"B","Value":7},{"Label":"C","Value":5}]'),
        ):
            app.raw.delete("1.0", "end")
            app.raw.insert("1.0", dataset)
            app.analyze()
            app.update()
            assert len(app.rows) == 3, f"{label} import failed"
            assert "Label" in app.names and "Value" in app.names, (
                f"{label} column headers missing"
            )
        app.chart.set("Donut")
        app.draw()
        app.update()
        assert any(name == "arc" for name, _ in app.shapes), "Donut not rendered"
        assert len(app.atlas_list.get(0, "end")) == 100, "Chart atlas not loaded"
        with TemporaryDirectory() as directory:
            csv_path = Path(directory) / "data.csv"
            svg_path = Path(directory) / "chart.svg"
            with patch("smartchart.filedialog.asksaveasfilename", return_value=str(csv_path)):
                app.export_csv()
            with csv_path.open(encoding="utf-8-sig", newline="") as stream:
                assert list(csv.DictReader(stream)) == [
                    {"Label": "A", "Value": "4"}, {"Label": "B", "Value": "7"},
                    {"Label": "C", "Value": "5"}], "CSV export content mismatch"
            with patch("smartchart.filedialog.asksaveasfilename", return_value=str(svg_path)):
                app.export_svg()
            assert ElementTree.parse(svg_path).getroot().tag.endswith("}svg")
            assert svg_path.read_text(encoding="utf-8") == svg_document(app.shapes)
        # A failed render must clear the previously displayed/exportable chart.
        app.rows = [{"Label": "A", "Value": -1}, {"Label": "B", "Value": 2}]
        app.xaxis.set("Label")
        app.yaxis.set("Value")
        app.chart.set("Donut")
        app.draw()
        assert not app.shapes and not app.canvas.find_all(), "Stale chart after failed render"
        # Invalid import must not leave a previous dataset available for export.
        app.raw.delete("1.0", "end")
        app.raw.insert("1.0", "invalid header")
        with patch("smartchart.messagebox.showerror") as error:
            app.analyze()
            error.assert_called_once()
        assert not app.rows and not app.names and not app.shapes
        assert not app.canvas.find_all(), "Stale canvas after failed analysis"
        print("SmartChart GUI smoke: imports, chart preview, CSV/SVG file exports, invalid input and atlas passed.")
    finally:
        app.destroy()


if __name__ == "__main__":
    main()
