"""Cross-renderer template parity, editability, and isolated CLI regression tests."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from smartchart import (KINDS, load_catalog, chart_template, template_fixture,
                        template_csv, template_json, read_template, template_svg,
                        svg_document, export_templates)


class TemplateTests(unittest.TestCase):
    def test_all_templates_match_native_render_and_csv(self):
        catalog = load_catalog()
        self.assertEqual(len(catalog), 120)
        self.assertEqual(set(KINDS), {r["id"] for r in catalog})
        for record in catalog:
            key = record["id"]
            with self.subTest(chart=key):
                recipe = json.loads(template_json(chart_template(key)))
                self.assertEqual(recipe["number"], record["number"])
                self.assertEqual(recipe["metadata"]["data_status"], "synthetic")
                names, rows, x, y, shapes = read_template(recipe)
                self.assertEqual(names, recipe["example_columns"])
                self.assertEqual((rows, x, y), template_fixture(key))
                self.assertEqual(shapes, read_template(recipe, template_csv(rows))[-1])
                root = ElementTree.fromstring(template_svg(recipe))
                self.assertEqual(root.tag.rsplit("}", 1)[-1], "svg")
                # Metadata adornment may not alter rendered geometry.
                del root[:2]
                self.assertEqual(ElementTree.tostring(root),
                                 ElementTree.tostring(ElementTree.fromstring(svg_document(shapes))))
                self.assertTrue(len(shapes) >= 3)

    def test_every_template_responds_to_changed_data(self):
        for record in load_catalog():
            key = record["id"]
            with self.subTest(chart=key):
                recipe = chart_template(key)
                original = read_template(recipe)[-1]
                if key == "ternary":
                    changed = json.loads(template_json(recipe))
                    changed["rows"][0].update(a=.25, b=.25)
                    self.assertNotEqual(original, read_template(changed)[-1])
                    continue
                if key == "choropleth":
                    changed = json.loads(template_json(recipe))
                    changed["rows"][0]["Value"] = 30
                    self.assertNotEqual(original, read_template(changed)[-1])
                    continue
                hit = False
                for i, row in enumerate(recipe["rows"]):
                    if hit:
                        break
                    for name, value in row.items():
                        if isinstance(value, (float, int)):
                            candidates = [value+1, value*.7, value*1.4, value+.1, value-1]
                        elif isinstance(value, str):
                            try:
                                candidates = [(date.fromisoformat(value)+timedelta(days=1)).isoformat()]
                            except ValueError:
                                candidates = [value+"2", "A", "B"]
                        else:
                            continue
                        for replacement in candidates:
                            edited = dict(recipe, rows=[dict(r) for r in recipe["rows"]])
                            edited["rows"][i][name] = replacement
                            try:
                                hit = read_template(edited)[-1] != original
                            except (ValueError, ArithmeticError, TypeError, IndexError):
                                continue
                            if hit:
                                break
                        if hit:
                            break
                self.assertTrue(hit, "No tested valid data edit changed the renderer")

    def test_silhouette_mean_line_has_valid_canvas_coordinates(self):
        _, _, _, _, shapes = read_template(chart_template("silhouette"))
        line = next(p for kind, p in shapes if kind == "line" and p.get("fill") == "#ff941f")
        self.assertEqual(line["x1"], line["x2"])
        self.assertGreater(line["y2"], line["y1"])
        from unittest.mock import patch
        with patch("smartchart.build_shapes", return_value=[("line", {"x1": 0, "y1": 0, "x2": 2, "y2": "#ff941f", "fill": 1})]*3):
            with self.assertRaisesRegex(ValueError, "invalid line coordinates"):
                read_template(chart_template("silhouette"))

    def test_invalid_recipes_and_escaped_metadata(self):
        recipe = chart_template("line")
        for update in ({"schema_version": 2}, {"chart_id": "nope"}, {"x": "missing"}, {"rows": []},
                       {"metadata": {"data_status": "invented"}}):
            with self.subTest(update=update), self.assertRaises(ValueError):
                read_template(dict(recipe, **update))
        recipe["metadata"]["title"] = 'A & B < 10'
        self.assertIn("A &amp; B &lt; 10", template_svg(recipe))
        with self.assertRaises(ValueError):
            read_template(chart_template("ternary"), "a,b,c\n1,1,1")

    def test_generated_library_and_standalone_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            standalone = root / "smartchart.py"
            shutil.copyfile(Path(__file__).with_name("smartchart.py"), standalone)
            target = root / "templates"
            expected = root / "expected"
            index = export_templates(expected)
            cmd = [sys.executable, str(standalone)]
            subprocess.run(cmd + ["--export-templates", str(target)], cwd=root, check=True, capture_output=True)
            self.assertEqual(len(index), 120)
            self.assertEqual(len(list(target.glob("*.csv"))), 120)
            self.assertEqual(len(list(target.glob("*.svg"))), 120)
            for entry in index:
                for key in ("template", "data", "preview"):
                    self.assertEqual((target / entry[key]).read_bytes(), (expected / entry[key]).read_bytes())
            result = subprocess.run(cmd + ["--validate-template", str(target / index[0]["template"])],
                                    cwd=root, check=True, capture_output=True, text=True)
            self.assertIn("Valid template", result.stdout)
            result = subprocess.run(cmd + ["--render-template", str(target / index[0]["template"]),
                                            "--data", str(target / index[0]["data"])],
                                    cwd=root, check=True, capture_output=True, text=True)
            self.assertEqual(ElementTree.fromstring(result.stdout).tag.rsplit("}", 1)[-1], "svg")
            result = subprocess.run(cmd + ["--template", "not-a-chart"], cwd=root, capture_output=True)
            self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
