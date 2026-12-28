"""Rasterize every data-rendered SVG and create numbered contact sheets.
Development/CI dependencies: cairosvg and Pillow (not desktop runtime dependencies).
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import cairosvg
from PIL import Image, ImageDraw, ImageFont

def main():
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    args=p.parse_args()
    root=args.folder
    manifest=json.loads((root/"manifest.json").read_text())
    count = len(manifest)
    assert count in (120, 122), "Expected the v120 archive or the current atlas"
    assert [r["number"] for r in manifest]==list(range(1,count+1))
    assert len({r["id"] for r in manifest})==count
    assert len(list(root.glob("*.svg")))==len(list(root.glob("*.csv")))==count
    out=root/"visual-qa"
    out.mkdir(exist_ok=True)
    font=ImageFont.truetype("DejaVuSans.ttf",18)
    checks=[]
    for offset in range(0,count,12):
        last = min(count, offset+12)
        sheet=Image.new("RGB",(1380,4*305),"#242424")
        draw=ImageDraw.Draw(sheet)
        for j,r in enumerate(manifest[offset:offset+12]):
            svg=(root/r["image"]).read_bytes()
            data=(root/r["data"]).read_bytes()
            png=cairosvg.svg2png(bytestring=svg,output_width=920,output_height=550)
            rgba=Image.open(io.BytesIO(png)).convert("RGBA")
            im=Image.new("RGB",rgba.size,"white")
            im.paste(rgba,mask=rgba.getchannel("A"))
            assert im.getbbox() and len(im.getcolors(1000000) or [])>2, r["id"]
            assert im.getpixel((0,0)) is not None
            thumb=im.resize((460,275),Image.Resampling.LANCZOS)
            x=(j%3)*460;y=(j//3)*305
            sheet.paste(thumb,(x,y+30))
            draw.text((x+8,y+4),f'{r["number"]:03d} {r["name"]}'[:43],font=font,fill="white")
            checks.append({"number":r["number"],"id":r["id"],"svg_sha256":hashlib.sha256(svg).hexdigest(),
                           "csv_sha256":hashlib.sha256(data).hexdigest(),"raster_size":[920,550],
                           "nonblank_raster":True,"contact_sheet":f"sheet-{offset+1:03d}-{last:03d}.jpg"})
        sheet.save(out/f"sheet-{offset+1:03d}-{last:03d}.jpg",quality=88,optimize=True)
    (out/"raster-report.json").write_text(json.dumps(checks,indent=2)+"\n")
    print(f"Checked {count} SVGs and generated {(count+11)//12} contact sheets.")
    print("Automated raster checks do not replace visual review.")

if __name__=="__main__":
    main()
