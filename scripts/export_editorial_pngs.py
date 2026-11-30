import pathlib, io, urllib.request, json
import cairosvg
from PIL import Image, ImageOps
root=pathlib.Path("atlas/data-rendered")
out=pathlib.Path("reports/smartchart-100")
out.mkdir(parents=True,exist_ok=True)
names=["93-eye","95-psychrometric","88-weibull","85-shap","98-lorenz","99-efficientfrontier"]
for name in names:
    cairosvg.svg2png(url=str(root/(name+".svg")),write_to=str(out/(name+".png")),output_width=1380,output_height=810)
    with Image.open(out/(name+".png")) as im:
        assert im.size==(1380,810)
        im.verify()
# Original technical editorial montage of the six data-generated graphs; omit chart footer from cover tiles.
cover=Image.new("RGB",(1200,630),"#080808")
for i,name in enumerate(names):
    with Image.open(out/(name+".png")) as im:
        crop=im.convert("RGB").crop((0,45,1380,740))
        tile=ImageOps.contain(crop,(394,245),Image.Resampling.LANCZOS)
        cover.paste(tile,(3+(i%3)*400,5+(i//3)*250))
url="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png"
req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
with urllib.request.urlopen(req,timeout=30) as res:
    watermark=Image.open(io.BytesIO(res.read())).convert("RGBA")
assert watermark.width/watermark.height>2.8
mark=ImageOps.contain(watermark,(315,105),Image.Resampling.LANCZOS)
cover.paste(mark,(12,630-mark.height-12),mark)
cover.save(out/"smartchart-100-cover.png")
assert cover.size==(1200,630)
print("Six PNGs and 1200x630 cover; exact approved watermark downloaded and composited once.")
