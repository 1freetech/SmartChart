"""Regression and numerical tests for the 40 SmartChart advanced additions."""
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree
sys.path.insert(0,str(Path(__file__).resolve().parent))
from smartchart import (KINDS, MORE_FIELDS, more_fixture, render_more, build_shapes,
    svg_document, example_svg, load_catalog, chart_advice,
    _more_roc_pr, _more_survival, _more_lorenz, _more_darcy, _more_humidity)

class MoreRendererTests(unittest.TestCase):
    def test_all_forty_render_and_export(self):
        self.assertEqual(len(MORE_FIELDS),40)
        self.assertEqual(len(KINDS),120)
        self.assertEqual(len(set(KINDS.values())),120)
        self.assertEqual(len(load_catalog()),120)
        for key in MORE_FIELDS:
            with self.subTest(key=key):
                rows=more_fixture(key)
                cols=list(rows[0])
                shapes=build_shapes(rows,cols[0],cols[-1],KINDS[key])
                self.assertGreater(len(shapes),4)
                svg=svg_document(shapes)
                self.assertEqual(ElementTree.fromstring(svg).tag.rsplit("}",1)[-1],"svg")
                self.assertEqual(svg,example_svg(key))
                self.assertNotIn('="nan"',svg.lower())
                self.assertNotIn('="inf"',svg.lower())
                self.assertNotIn('="-inf"',svg.lower())
                with self.assertRaises(ValueError):render_more([{"unrelated":0}],key)
    def test_roc_ties_and_perfect(self):
        _,_,auc,ap=_more_roc_pr([0,0,1,1],[.1,.2,.8,.9])
        self.assertAlmostEqual(auc,1);self.assertAlmostEqual(ap,1)
        _,_,auc,ap=_more_roc_pr([0,1],[.5,.5])
        self.assertAlmostEqual(auc,.5);self.assertAlmostEqual(ap,.5)
    def test_survival_and_gini(self):
        pts,_=_more_survival([1,2,3],[1,0,1])
        self.assertAlmostEqual(pts[2][1],2/3)
        self.assertEqual(pts[-1][1],0)
        _,g=_more_lorenz([1,1,1]);self.assertAlmostEqual(g,0)
        _,g=_more_lorenz([0,0,3]);self.assertAlmostEqual(g,2/3)
    def test_engineering_numerics(self):
        self.assertAlmostEqual(_more_darcy(1000,0),.064)
        self.assertAlmostEqual(_more_darcy(100000,0),.0179898,places=6)
        self.assertAlmostEqual(_more_humidity(25,50,101.325),9.88,delta=.04)
        with self.assertRaises(ValueError):_more_darcy(3000,0)
        with self.assertRaises(ValueError):_more_humidity(25,101,101.325)
    def test_data_changes_geometry(self):
        for key,field,replacement in (
            ("lorenz","amount",300),("eye","amplitude",3),
            ("shap","shap_value",8),("weibull","failure_time",2000),
            ("psychrometric","rh_percent",15),("efficientfrontier","expected_return",.9),
        ):
            with self.subTest(key=key):
                a=more_fixture(key);b=[dict(r) for r in a];b[0][field]=replacement
                self.assertNotEqual(svg_document(render_more(a,key)),svg_document(render_more(b,key)))
    def test_recommendation(self):
        for key in ("eye","shap","psychrometric","efficientfrontier","confusion"):
            rows=more_fixture(key)
            self.assertIn(KINDS[key],[r[0] for r in chart_advice(list(rows[0]),rows)])
    def test_bad_semantics(self):
        cases=[("roc",[{"label":1,"score":.1},{"label":1,"score":.2}]),
               ("lorenz",[{"amount":-1}]),
               ("kaplanmeier",[{"time":1,"event":2},{"time":2,"event":1}]),
               ("silhouette",[{"cluster":"a","silhouette":2},{"cluster":"b","silhouette":0}]),
               ("efficientfrontier",[{"risk":-1,"expected_return":.5},{"risk":1,"expected_return":.2}])]
        for key,rows in cases:
            with self.subTest(key=key):
                with self.assertRaises(ValueError):render_more(rows,key)

if __name__=="__main__":
    unittest.main()
