"""Headless parser, model and SVG export regression tests."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from smartchart import parse_data, numeric, numeric_columns, chart_advice, build_shapes, svg_document, load_catalog, EMBEDDED_CATALOG_JSON, load_examples, example_svg, MORE_FIELDS


class SmartChartTests(unittest.TestCase):
    def test_csv_and_json_import(self):
        names, rows = parse_data('Year,Value\n2024,17\n2025,12\n2026,8.9')
        self.assertEqual(names, ['Year', 'Value'])
        self.assertEqual(len(rows), 3)
        self.assertEqual(numeric('(1,200.5)'), -1200.5)
        n2, r2 = parse_data('[{"Category":"A","Value":3},{"Category":"B","Value":4}]')
        self.assertEqual(n2, ['Category', 'Value'])
        self.assertEqual(numeric_columns(n2, r2), ['Value'])

    def test_chart_recommendations(self):
        names, rows = parse_data('Year,Value\n2024,17\n2025,12\n2026,8.9')
        self.assertIn("Line", [x[0] for x in chart_advice(names, rows)])

    def test_svg_renderers(self):
        names, rows = parse_data('Label,Value,Second\nA,15,3\nB,30,6\nC,5,9')
        for kind in ('Bar', 'Line', 'Area', 'Scatter', 'Histogram', 'Donut'):
            chart = build_shapes(rows, 'Second' if kind == 'Scatter' else 'Label',
                                 'Value', kind)
            svg = svg_document(chart)
            self.assertIn('<svg ', svg)
            self.assertIn('</svg>', svg)
            self.assertGreater(len(chart), 3)

    def test_reject_bad_data(self):
        with self.assertRaises(ValueError):
            parse_data('name,value')
        with self.assertRaises(ValueError):
            build_shapes([{'x':'a','y':-2}], 'x', 'y', 'Donut')


    def assert_svg_equivalent(self, actual, expected):
        """Compare SVG structure exactly and allow only subpixel numeric drift."""
        import math
        import re
        from xml.etree import ElementTree
        numeric_attributes = {"x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "r",
                              "width", "height", "stroke-width", "font-size", "viewBox", "points", "d"}
        number = re.compile(r"[-+]?(?:[0-9]+(?:[.][0-9]*)?|[.][0-9]+)(?:[eE][-+]?[0-9]+)?")
        def compare(a, b):
            self.assertEqual(a.tag, b.tag)
            self.assertEqual(a.text, b.text)
            self.assertEqual(a.tail, b.tail)
            self.assertEqual(a.attrib.keys(), b.attrib.keys())
            for key, value in a.attrib.items():
                reference = b.attrib[key]
                if key not in numeric_attributes or value == reference:
                    self.assertEqual(value, reference)
                    continue
                self.assertEqual(number.sub("#", value), number.sub("#", reference))
                left, right = number.findall(value), number.findall(reference)
                self.assertEqual(len(left), len(right))
                for x, y in zip(left, right):
                    self.assertTrue(math.isclose(float(x), float(y), rel_tol=0, abs_tol=1e-8),
                                    f"{a.tag} {key}: {x} != {y}")
            self.assertEqual(len(a), len(b))
            for child, other in zip(a, b):
                compare(child, other)
        compare(ElementTree.fromstring(actual), ElementTree.fromstring(expected))

    def test_svg_equivalence_rejects_material_changes(self):
        original = '<svg><line x1="10.0" y1="2" stroke="green"/></svg>'
        self.assert_svg_equivalent(original, original.replace("10.0", "10.000000000001"))
        for altered in (original.replace("10.0", "10.1"), original.replace("green", "red"),
                        original.replace("line", "circle")):
            with self.assertRaises(AssertionError):
                self.assert_svg_equivalent(original, altered)

    def test_embedded_atlas_without_repository_folder(self):
        import json
        import os
        import shutil
        import subprocess
        import tempfile
        self.assertEqual(len(json.loads(EMBEDDED_CATALOG_JSON)["charts"]), 80)
        self.assertEqual(len(load_catalog()), 120)
        from xml.etree import ElementTree
        catalog = load_catalog()
        examples = load_examples()
        self.assertEqual(len(examples), 120)
        self.assertEqual(set(examples), {c["id"] for c in catalog})
        root = Path(__file__).resolve().parent.parent
        for chart in catalog:
            with self.subTest(chart=chart["id"]):
                svg = example_svg(chart["id"])
                self.assertEqual(ElementTree.fromstring(svg).tag.rsplit("}", 1)[-1], "svg")
                artwork = root / chart["illustration"]
                if chart["id"] not in MORE_FIELDS:
                    self.assertEqual(svg, artwork.read_text(encoding="utf-8"))
                elif chart["legacy_number"] is not None and artwork.is_file() and chart["id"] != "silhouette":
                    self.assert_svg_equivalent(svg, artwork.read_text(encoding="utf-8"))
                # The historical silhouette SVG contains an invalid mean-line coordinate;
                # keep that legacy artifact intact and test the corrected live renderer.
                # New-format examples are checked against their live data renderers in
                # test_more_renderers; the archive is regenerated and compared in CI.
                # Comparing an older expanded snapshot here would prevent regeneration.
        with self.assertRaises(ValueError):
            example_svg("unknown")
        # Run as an isolated single-file copy, not from a Git checkout.
        source = Path(__file__).with_name("smartchart.py")
        with tempfile.TemporaryDirectory() as directory:
            isolated_script = Path(directory) / "smartchart.py"
            shutil.copyfile(source, isolated_script)
            snippet = (
                "import importlib.util; "
                "spec=importlib.util.spec_from_file_location('single_smartchart', %r); "
                "module=importlib.util.module_from_spec(spec); "
                "spec.loader.exec_module(module); "
                "print(len(module.load_catalog()), len(module.load_examples()), len(module.KINDS))"
            ) % str(isolated_script)
            environment = dict(os.environ)
            environment.pop("PYTHONPATH", None)
            result = subprocess.run([sys.executable, "-c", snippet],
                                    cwd=directory, env=environment,
                                    capture_output=True, text=True, check=True)
            self.assertEqual(result.stdout.strip(), "120 120 120")



if __name__ == '__main__':
    unittest.main()
