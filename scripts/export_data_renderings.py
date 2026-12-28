"""Export data-driven SVG images and fixture CSV files for visual QA.

Use --all for the current atlas. The default reproduces the 120-chart archive
checked byte-for-byte by the existing snapshot workflow.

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
from smartchart import KINDS, load_catalog, build_shapes, svg_document, template_fixture


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", default="build/data-renderings", type=Path)
    parser.add_argument("--all", action="store_true", help="Include the entire current catalog")
    args = parser.parse_args()
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    manifest = []
    records = load_catalog() if args.all else load_catalog()[:120]
    for i, record in enumerate(records, 1):
        key = record["id"]
        name = KINDS[key]
        rows, x, y = template_fixture(key)
        names = list(rows[0])
        stem = f"{i:02d}-{key}"
        image = svg_document(build_shapes(rows, x, y, name, metadata={"data_status": "synthetic"}))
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
    count = len(KINDS) if args.all else 120
    if len(manifest) != count or len({r["id"] for r in manifest}) != count:
        raise ValueError(f"Expected exactly {count} unique chart renderings")
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Exported {count} data-driven SVG images and {count} matching fixture datasets.")


if __name__ == "__main__":
    main()
