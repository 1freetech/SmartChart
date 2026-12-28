"""SmartChart flow layouts, data semantics and reusable examples."""
import json
from pathlib import Path
import sys
import unittest
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from smartchart import (KINDS, chart_advice, chart_template, load_catalog,
                        more_fixture, read_template, render_more, template_svg)

FLOWS = Path(__file__).resolve().parent.parent / "atlas" / "flows"


def endpoints(shapes):
    return [attrs for kind, attrs in shapes if kind == "rect"][1:]


def ribbons(shapes):
    # Each outer band spans the whole run. Inset strokes have fewer vertices.
    return [attrs["coords"] for kind, attrs in shapes
            if kind == "poly" and len(attrs["coords"]) > 10]


class FlowChartTests(unittest.TestCase):
    def test_catalog_recommender_and_reusable_examples(self):
        records = load_catalog()
        self.assertEqual(records[68]["id"], "sankey")
        for number, key, stem in ((121, "rankedRibbon", "co2-reference"),
                                  (122, "verticalSankey", "ai-reference")):
            with self.subTest(key=key):
                entry = records[number-1]
                self.assertEqual((entry["id"], entry["family"]), (key, "Flows"))
                self.assertEqual(entry["illustration"], f"atlas/flows/{number}-{key}.svg")
                for sample in (f"{number}-{key}", stem):
                    recipe = json.loads((FLOWS / (sample + ".json")).read_text(encoding="utf-8"))
                    self.assertEqual(recipe["chart_id"], key)
                    if sample != stem:
                        self.assertEqual(recipe, chart_template(key))
                    rows = recipe["rows"]
                    self.assertEqual(chart_advice(list(rows[0]), rows)[0][0], KINDS[key])
                    data = (FLOWS / (sample + ".csv")).read_text(encoding="utf-8")
                    svg = template_svg(recipe)
                    self.assertEqual(svg, template_svg(recipe, data))
                    self.assertEqual(svg, (FLOWS / (sample + ".svg")).read_text(encoding="utf-8"))
                    self.assertEqual(svg.count("BitcoinVersus.tech"), 1)
                    root = ElementTree.fromstring(svg)
                    self.assertEqual(root.attrib["viewBox"], "0 0 850 1100" if sample == stem else "0 0 920 550")
                    if sample == stem:
                        self.assertIn("unverified", svg)
                        self.assertIn("Screenshot values", svg)

    def test_ranked_endpoints_independent_order_and_one_scale(self):
        rows = [{"category": c, "period": p, "value": n} for p, c, n in (
            ("Earlier", "A", 8), ("Earlier", "B", 4), ("Earlier", "C", 1),
            ("Later", "B", 16), ("Later", "A", 4), ("Later", "D", 2))]
        shapes = render_more(rows, "rankedRibbon")
        caps = endpoints(shapes)
        self.assertEqual(len(caps), 6)
        self.assertEqual(len(ribbons(shapes)), 2)  # C and D have no counterpart.
        left, right = [sorted(c, key=lambda cap: cap["y"]) for c in (caps[:3], caps[3:])]
        self.assertEqual(left[0]["fill"], right[1]["fill"])
        self.assertEqual(left[1]["fill"], right[0]["fill"])
        self.assertAlmostEqual(right[0]["h"], 4 * left[1]["h"])
        self.assertAlmostEqual(right[1]["h"], left[1]["h"])
        self.assertAlmostEqual(left[2]["h"] * 2, right[2]["h"])
        rows[0]["value"] = 0
        shapes = render_more(rows, "rankedRibbon")
        self.assertEqual(len(ribbons(shapes)), 2)
        self.assertEqual(min(p["h"] for p in endpoints(shapes)), 0)
        self.assertTrue(any(k == "text" and p["text"] == "0" for k, p in shapes))

    def test_fan_out_preserves_width_qualifiers_and_input(self):
        recipe = chart_template("verticalSankey")
        recipe["rows"] = [dict(branch="A & B", value=1400000000, qualifier="est."),
                          dict(branch="C", value=700000000, qualifier="+"),
                          dict(branch="D", value=140000000)]
        original = json.dumps(recipe)
        shapes = read_template(recipe)[-1]
        caps = endpoints(shapes)
        self.assertEqual(len(ribbons(shapes)), 3)
        self.assertEqual(len(caps), 6)
        for top, end in zip(caps[::2], caps[1::2]):
            self.assertEqual(top["w"], end["w"])
            self.assertEqual(top["fill"], end["fill"])
            self.assertLess(top["y"], end["y"])
        self.assertAlmostEqual(caps[0]["w"], caps[2]["w"] * 2)
        self.assertAlmostEqual(caps[0]["w"], caps[4]["w"] * 10)
        svg = template_svg(recipe)
        for text in ("A &amp; B", "1.4B est.", "700M+", "140M"):
            self.assertIn(text, svg)
        self.assertNotIn("2.24B", svg)
        self.assertEqual(original, json.dumps(recipe))

    def test_dense_labels_and_bands_stay_separate(self):
        for count in (7, 8, 9, 10):
            rows = [dict(branch=f"Platform {i}", value=25) for i in range(count)]
            shapes = render_more(rows, "verticalSankey")
            edges = [p[0] for band in ribbons(shapes) for p in band]
            self.assertGreaterEqual(min(edges), 170)
            self.assertLessEqual(max(edges), 750)
            for kind, attrs in shapes:
                if kind == "text" and attrs["text"].startswith("Platform"):
                    self.assertTrue(attrs["x"] < min(edges) or attrs["x"] > max(edges)
                                    or attrs["anchor"] == "middle")

    def test_reject_invalid_schemas_and_weights(self):
        for key in ("rankedRibbon", "verticalSankey"):
            rows = more_fixture(key)
            name = "category" if key == "rankedRibbon" else "branch"
            cases = [rows + [rows[0]], [dict(rows[0], **{name: ""})] + rows[1:]]
            for value in (None, -1, True, "NaN", "1e309"):
                cases.append([dict(rows[0], value=value)] + rows[1:])
            if key == "rankedRibbon":
                cases += [rows[:6], rows + [dict(rows[0], period="2000")],
                          [dict(rows[0], category="X"), dict(rows[-1], category="Y")],
                          [dict(row, value=0) for row in rows]]
            else:
                cases += [[dict(rows[0], value=0), rows[1]],
                          [dict(rows[0], qualifier="maybe"), rows[1]],
                          [dict(branch=i, value=1) for i in range(11)]]
            for bad in cases:
                with self.subTest(key=key, sample=bad[0]), self.assertRaises(ValueError):
                    render_more(bad, key)
            recipe = chart_template(key)
            recipe["metadata"]["layout"] = "unknown"
            with self.assertRaises(ValueError):
                read_template(recipe)


if __name__ == "__main__":
    unittest.main()
