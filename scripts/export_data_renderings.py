"""Export 120 data-driven SVG images and fixture CSV files for visual QA.

The bundled synthetic datasets are test fixtures, not real observations.
Run from any directory: python scripts/export_data_renderings.py [output-folder]
"""
import argparse
import csv
import json
import sys
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "desktop"))
from smartchart import KINDS, EXTENDED_FIELDS, MORE_FIELDS, more_fixture, load_catalog, build_shapes, svg_document
from test_atlas_renderers import fixture as original_fixture
from test_advanced_renderers import fixture as advanced_fixture


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", default="build/data-renderings", type=Path)
    args = parser.parse_args()
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    manifest = []
    for i, record in enumerate(load_catalog(), 1):
        key = record["id"]
        name = KINDS[key]
        if key in MORE_FIELDS:
            rows = more_fixture(key)
            names = list(rows[0])
            x, y = names[0], names[-1]
        elif key in EXTENDED_FIELDS:
            rows = advanced_fixture(key)
            names = list(rows[0])
            x, y = names[0], names[-1]
        else:
            rows, x, y = original_fixture(name)
            names = list(rows[0])
        stem = f"{i:02d}-{key}"
        image = svg_document(build_shapes(rows, x, y, name))
        if ElementTree.fromstring(image).tag.rsplit("}", 1)[-1] != "svg":
            raise ValueError("Invalid rendering: " + key)
        (out / (stem + ".svg")).write_text(image, encoding="utf-8")
        with (out / (stem + ".csv")).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=names)
            writer.writeheader()
            writer.writerows(rows)
        manifest.append({"number": i, "legacy_number": 101-i if i<=100 else None, "id": key, "name": name,
                         "image": stem + ".svg", "data": stem + ".csv",
                         "source": "synthetic regression fixture; not measured data"})
    if len(manifest) != 120 or len({r["id"] for r in manifest}) != 120:
        raise ValueError("Expected exactly 120 unique chart renderings")
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("Exported 120 data-driven SVG images and 120 matching fixture datasets.")


if __name__ == "__main__":
    main()
