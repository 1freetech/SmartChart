"""Regression tests for reversed numbering and new data-driven formats."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from smartchart import (load_catalog, KINDS, SUPPORTED, MORE_FIELDS, more_fixture,
    render_more, svg_document, example_svg, chart_advice, build_shapes)

class ExpandedAtlasTests(unittest.TestCase):
    def test_reversed_existing_order_and_new_numbers(self):
        records=load_catalog()
        self.assertEqual([r["number"] for r in records],list(range(1,123)))
        self.assertEqual([r["legacy_number"] for r in records[:100]],list(range(100,0,-1)))
        self.assertEqual([r["id"] for r in records[:100]],list(reversed(list(KINDS)[:100])))
        self.assertEqual(records[0]["id"],"dendrogram")
        self.assertEqual(records[99]["id"],"line")
        self.assertEqual(records[100]["id"],"rangebar")
        self.assertEqual([r["id"] for r in records[119:]], ["renko", "rankedRibbon", "verticalSankey"])
        self.assertEqual(tuple(KINDS[r["id"]] for r in records),SUPPORTED)
        self.assertEqual(len({r["id"] for r in records}),122)

    def test_new_formats_use_data_not_static_artwork(self):
        for key in list(MORE_FIELDS)[20:]:
            with self.subTest(key=key):
                rows=more_fixture(key)
                cols=list(rows[0])
                result=svg_document(build_shapes(rows,cols[0],cols[-1],KINDS[key]))
                self.assertEqual(result,example_svg(key))
                self.assertGreater(len(result),300)
                with self.assertRaises(ValueError):
                    render_more([{"invalid":1}],key)

    def test_changed_numeric_data_changes_render(self):
        for key,field,value in (
            ("rangebar","high",20),("populationpyramid","male",40),
            ("marimekko","amount",45),("upset","count",30),
            ("connectedscatter","x",9),("windrose","frequency",22),
            ("taylor","correlation",.4),("targetdiagram","bias",1.3),
            ("optionpayoff","underlying",150),("yieldcurve","yield_percent",6),
            ("volatilitysmile","implied_vol_percent",60),("breakeven","revenue",30),
            ("earnedvalue","actual_cost",35),("pchart","defectives",10),
            ("cchart","defects",12),("uchart","exposure",40),
            ("movingrange","value",14),("proportionfunnel","proportion",.9),
            ("hovmoller","intensity",3),("renko","close",90),
        ):
            with self.subTest(key=key):
                rows=more_fixture(key);changed=[dict(r) for r in rows];changed[0][field]=value
                self.assertNotEqual(svg_document(render_more(rows,key)),svg_document(render_more(changed,key)))

    def test_invalid_values(self):
        for key,field,value in (("rangebar","low",100),("populationpyramid","male",-1),
            ("windrose","direction_deg",15),("taylor","correlation",2),
            ("pchart","defectives",10000),("uchart","exposure",0),
            ("proportionfunnel","proportion",1.2),("renko","brick_size",0)):
            with self.subTest(key=key):
                rows=more_fixture(key);rows[0][field]=value
                with self.assertRaises(ValueError):render_more(rows,key)

if __name__=="__main__":
    unittest.main()
