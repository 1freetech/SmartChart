"""Build WordPress-ready PNGs for every chart 81–100, preserving plotted data."""
import io, json, pathlib, urllib.request, xml.etree.ElementTree as ET
import cairosvg
from PIL import Image, ImageOps, ImageDraw
root=pathlib.Path("atlas/data-rendered")
out=pathlib.Path("reports/smartchart-81-100")
out.mkdir(parents=True,exist_ok=True)
manifest=json.loads((root/"manifest.json").read_text())
selected=[r for r in manifest if 81<=r["number"]<=100]
assert [r["number"] for r in selected]==list(range(81,101))
ns="http://www.w3.org/2000/svg"
ET.register_namespace("",ns)
for row in selected:
    stem=pathlib.Path(row["image"]).stem
    svg=ET.fromstring((root/row["image"]).read_bytes())
    # Editorial label-only fixes: categorical labels instead of redundant numeric ticks,
    # separate RH contour annotations from header, move cluster leaves to one row.
    for node in list(svg):
        if node.tag!=f"{{{ns}}}text":continue
        x=float(node.get("x","0")); y=float(node.get("y","0")); t=node.text or ""
        if row["number"] in (85,86) and x==93.0:
            svg.remove(node)
        elif row["number"]==95 and t=="100%":
            node.set("y","79");node.set("x","850")
        elif row["number"]==95 and "Pressure " in t:
            node.text="Pressure 101.325 kPa; RH curves"
        elif row["number"]==96 and t.startswith("e/D="):
            # Move roughness key to empty lower-left area, outside plotted curves.
            node.set("x","122");node.set("y",str(350+(y-66)));node.set("text-anchor","start")
        elif row["number"]==100 and y==494:
            svg.remove(node)
        elif row["number"]==100 and y==508:
            node.set("y","495")
        elif row["number"]==100 and t=="Leaf order":
            node.set("y","520")
    # Preserve the SVG's native aspect ratio exactly.
    png=out/(stem+".png")
    cairosvg.svg2png(bytestring=ET.tostring(svg,encoding="utf-8"),write_to=str(png),output_width=1380,output_height=825)
    with Image.open(png) as im:
        assert im.size==(1380,825)
        im.verify()
cover=Image.new("RGB",(1200,630),"#080808")
# Unique technical cover, deliberately a montage of actual chart renderings.
for i,stem in enumerate(("81-roc","87-kaplanmeier","94-constellation","100-dendrogram")):
    with Image.open(out/(stem+".png")) as im:
        crop=im.convert("RGB").crop((0,0,1380,765))
        tile=ImageOps.contain(crop,(590,245),Image.Resampling.LANCZOS)
        cover.paste(tile,(5+(i%2)*600+(590-tile.width)//2,5+(i//2)*250))
url="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png"
req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
with urllib.request.urlopen(req,timeout=30) as response:
    mark=Image.open(io.BytesIO(response.read())).convert("RGBA")
assert mark.width/mark.height>2.8
mark=ImageOps.contain(mark,(315,105),Image.Resampling.LANCZOS)
cover.paste(mark,(12,630-mark.height-12),mark)
cover.save(out/"smartchart-81-100-cover.png")
assert cover.size==(1200,630)
assert len(list(out.glob("*.png")))==21
print("20 native chart PNGs and one branded 1200×630 cover generated.")
