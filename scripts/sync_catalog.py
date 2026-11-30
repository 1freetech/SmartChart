"""Regenerate the single-file 80-chart atlas and original SVG examples.

Run: python scripts/sync_catalog.py
CI:  python scripts/sync_catalog.py --check
"""
from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
PROGRAM = ROOT / "desktop" / "smartchart.py"
BEGIN = "# BEGIN GENERATED EMBEDDED ATLAS (regenerate: python scripts/sync_catalog.py)"
END = "# END GENERATED EMBEDDED ATLAS"


def source_assets():
    base = json.loads((ROOT / "atlas/catalog.json").read_text(encoding="utf-8"))
    extension = json.loads((ROOT / "atlas/extension/catalog.json").read_text(encoding="utf-8"))
    extra = [dict(c, bestFor=c["definition"], editorialExample=c["use"],
                  rendererStatus="reference-only") for c in extension["charts"]]
    charts = base["charts"] + extra
    if len(base["charts"]) != 40 or len(extra) != 40 or len({c["id"] for c in charts}) != 80:
        raise ValueError("Expected 40 original and 40 extension chart IDs")
    base["charts"] = charts
    base["families"] = list(dict.fromkeys(base["families"] + [c["family"] for c in extra]))
    examples = {}
    for c in charts:
        svg = (ROOT / c["illustration"]).read_text(encoding="utf-8")
        if ElementTree.fromstring(svg).tag.rsplit("}", 1)[-1] != "svg":
            raise ValueError("Invalid SVG: " + c["id"])
        examples[c["id"]] = svg
    return base, examples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    catalog, examples = source_assets()
    source = PROGRAM.read_text(encoding="utf-8")
    start, finish = source.index(BEGIN), source.index(END) + len(END)
    if source.count(BEGIN) != 1 or source.count(END) != 1:
        raise ValueError("Expected exactly one generated region")
    values = {"EMBEDDED_CATALOG_JSON": catalog, "EMBEDDED_EXAMPLES_JSON": examples}
    if args.check:
        for name, expected in values.items():
            line = next(line for line in source[start:finish].splitlines()
                        if line.startswith(name + " = "))
            actual = json.loads(ast.literal_eval(line.split(" = ", 1)[1]))
            if actual != expected:
                raise SystemExit(name + " is outdated: run python scripts/sync_catalog.py")
        print("80 chart definitions and 80 original SVG examples synchronized.")
    else:
        block = BEGIN + "\n# All 80 chart definitions and original SVG examples, available without repository assets.\n"
        for name, value in values.items():
            block += name + " = " + repr(json.dumps(value, ensure_ascii=False, separators=(",", ":"))) + "\n"
        PROGRAM.write_text(source[:start] + block + END + source[finish:], encoding="utf-8")
        print("Embedded all 80 chart definitions and SVG examples.")


if __name__ == "__main__":
    main()
