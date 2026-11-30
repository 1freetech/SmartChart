"""Regression fixtures for all forty advanced data-driven renderers."""
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree
sys.path.insert(0, str(Path(__file__).resolve().parent))
from smartchart import KINDS, EXTENDED_FIELDS, build_shapes, svg_document, chart_advice, example_svg

def records(fields, values):
    return [dict(zip(fields.split(), row)) for row in values]

def fixture(key):
    values = records("value", [(2,), (4,), (3,), (8,), (6,), (5,), (9,), (7,)])
    if key in ("qq", "pp", "ecdf", "acf", "pacf", "lag", "loadduration"):
        return values
    if key=="ridgeline":
        return records("group value",[("A",2),("A",3),("A",5),("B",4),("B",6),("B",7)])
    if key=="forest":return records("label estimate lower upper",[("A",2,1,3),("B",4,2,6)])
    if key=="errorbar":return records("x estimate lower upper",[(1,2,1,3),(2,4,2,6)])
    if key=="residual":return records("fitted observed",[(1,2),(2,1),(3,4)])
    if key=="bode":return records("frequency gain_db phase_deg",[(1,10,-5),(10,4,-45),(100,-8,-120)])
    if key=="nyquist":return records("real imag",[(1,0),(.2,-.6),(-.3,-.2)])
    if key=="smith":return records("real imag",[(.1,0),(.2,.3),(-.3,.2)])
    if key=="nichols":return records("phase_deg gain_db",[(-10,8),(-50,3),(-110,-9)])
    if key=="rootlocus":return records("gain real imag branch",[(0,-1,0,"A"),(1,-2,1,"A"),(0,-1,0,"B"),(1,-2,-1,"B")])
    if key=="spectrogram":return records("time frequency power",[(0,10,1),(0,20,2),(1,10,5),(1,20,3)])
    if key=="psd":return records("frequency psd",[(1,.1),(2,.5),(3,.2)])
    if key=="quiver":return records("x y u v",[(0,0,1,2),(1,1,-2,1),(2,1,0,1)])
    if key=="streamline":return records("path x y",[("A",0,0),("A",1,1),("A",2,1)])
    if key=="contour":return records("level path x y",[(10,"A",0,0),(10,"A",1,1),(20,"B",1,0),(20,"B",2,1)])
    if key in ("scatter3d","surface3d"):return records("x y z",[(0,0,1),(0,1,2),(1,0,3),(1,1,5)])
    if key=="mesh3d":return records("face x y z",[("A",0,0,0),("A",1,0,1),("A",0,1,2),("B",1,0,1),("B",1,1,3),("B",0,1,2)])
    if key=="isosurface":return [dict(r,level=10) for r in fixture("mesh3d")]
    if key=="ternary":return records("a b c",[(.2,.3,.5),(.5,.2,.3),(.1,.1,.8)])
    if key in ("parallel","scattermatrix"):return records("a b c",[(1,3,6),(2,2,4),(3,5,2)])
    if key=="carpet":return records("u v x y",[(0,0,0,0),(0,1,1,2),(1,0,2,1),(1,1,3,4)])
    if key=="polar":return records("angle_deg radius",[(0,1),(90,3),(180,2),(270,1)])
    if key=="icicle":return records("path value",[("A/one",4),("A/two",2),("B/three",3)])
    if key=="ohlc":return records("date open high low close",[("2026-01-01",4,8,3,7),("2026-01-02",7,9,5,6)])
    if key=="fan":return records("time median lower50 upper50 lower90 upper90",[(1,5,4,6,3,7),(2,6,4,8,2,10),(3,8,5,11,1,15)])
    if key=="horizon":return records("time value",[(1,-3),(2,2),(3,5),(4,-4)])
    if key=="streamgraph":return records("time a b c",[(1,3,2,4),(2,5,1,2),(3,2,5,3)])
    if key=="drawdown":return records("time value",[(1,100),(2,120),(3,90),(4,130)])
    if key=="orderbook":return records("side price quantity",[("bid",99,2),("bid",98,3),("ask",101,2),("ask",102,4)])
    if key=="learning":return records("cumulative value",[(1,100),(2,90),(4,80),(8,70)])
    if key=="paretofrontier":return records("x y",[(1,8),(2,6),(3,9),(4,3)])
    if key=="network":return records("source target",[("A","B"),("B","C"),("C","D"),("D","A")])
    raise AssertionError(key)

class AdvancedChartTests(unittest.TestCase):
    def test_all_eighty_registered(self):
        self.assertEqual(len(KINDS),100)
        self.assertEqual(len(set(KINDS.values())),100)
        self.assertEqual(len(EXTENDED_FIELDS),40)

    def test_advanced_data_to_svg(self):
        for key in EXTENDED_FIELDS:
            with self.subTest(chart=key):
                rows=fixture(key)
                names=list(rows[0])
                shapes=build_shapes(rows,names[0],names[-1],KINDS[key])
                self.assertGreater(len(shapes),3)
                svg=svg_document(shapes)
                root=ElementTree.fromstring(svg)
                self.assertEqual(root.tag.rsplit("}",1)[-1],"svg")
                self.assertNotEqual(svg,example_svg(key))
                self.assertNotIn("nan",svg.lower())
                self.assertNotIn('="inf"',svg.lower())

    def test_advanced_data_changes_output(self):
        a=fixture("drawdown")
        b=[dict(row) for row in a];b[2]["value"]=60
        self.assertNotEqual(build_shapes(a,"time","value",KINDS["drawdown"]),
                            build_shapes(b,"time","value",KINDS["drawdown"]))
        a=fixture("network");b=[dict(row) for row in a];b[0]["target"]="Z"
        self.assertNotEqual(build_shapes(a,"source","target",KINDS["network"]),
                            build_shapes(b,"source","target",KINDS["network"]))

    def test_recommendation_and_invalid_semantics(self):
        for key in ("bode","forest","network","fan","ohlc"):
            rows=fixture(key)
            self.assertIn(KINDS[key],[c[0] for c in chart_advice(list(rows[0]),rows)])
        for key,rows in (
            ("ternary",[{"a":1,"b":1,"c":1}]),
            ("forest",[{"label":"A","estimate":4,"lower":5,"upper":6}]),
            ("bode",[{"frequency":0,"gain_db":2,"phase_deg":3}]),
            ("surface3d",[{"x":0,"y":0,"z":1},{"x":1,"y":1,"z":2}]),
            ("orderbook",[{"side":"bid","price":100,"quantity":1},{"side":"ask","price":99,"quantity":1}]),
        ):
            with self.subTest(invalid=key):
                with self.assertRaises(ValueError):build_shapes(rows,"x","y",KINDS[key])

if __name__=="__main__":
    unittest.main()
