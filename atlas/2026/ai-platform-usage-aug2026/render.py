from __future__ import annotations
import argparse, csv, hashlib
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

def render(data: Path, watermark: Path, output: Path) -> None:
    with data.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    names=[r["Platform"] for r in rows]
    mobile=[float(r["Mobile app MAU index"]) for r in rows]
    web=[float(r["Web user index"]) for r in rows]
    if not names or len(set(names)) != len(names) or any(not 0 <= v <= 100 for v in mobile+web):
        raise ValueError("Distinct platform names and index values in [0, 100] required")
    if mobile[names.index("ChatGPT")] != 100 or web[names.index("ChatGPT")] != 100:
        raise ValueError("Both indexes must anchor ChatGPT at 100")
    fig, ax = plt.subplots(figsize=(16,9),dpi=120,facecolor="#000000")
    fig.subplots_adjust(left=0.095,right=0.975,bottom=0.19,top=0.765)
    ax.set_facecolor("#000000")
    x = list(range(len(rows))); w=.26
    colors=["#39FF14","#FF941F"]
    for values, offset, color, label in [(mobile,-.18,colors[0],"Mobile app MAU index"),(web,.18,colors[1],"Web user index")]:
        positions=[i+offset for i in x]
        ax.bar(positions,values,width=w,color=color,label=label,zorder=3)
        for pos,val in zip(positions,values):
            labelval=f"{val:.2f}".rstrip("0").rstrip(".")
            ax.text(pos,val+2.1,labelval,ha="center",va="bottom",color=color,fontsize=13,fontweight="bold")
    ax.set_ylim(0,114); ax.set_yticks(range(0,101,20))
    ax.set_ylabel("Relative user index (ChatGPT = 100)",color="#E6E6E6",fontsize=14,labelpad=14)
    ax.set_xticks(x, names,fontsize=15,color="#E6E6E6")
    ax.tick_params(axis="y",colors="#D0D0D0",labelsize=13,length=0)
    ax.tick_params(axis="x",length=0,pad=12)
    ax.grid(axis="y",color="#303030",linewidth=.8,zorder=0)
    for side in ["top","right","left"]:ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#747474")
    fig.text(.045,.935,"AI Platform Usage: Mobile App vs Web",fontsize=30,fontweight="bold",color="#39FF14",ha="left")
    fig.text(.045,.885,"Seven platforms · Global, August 2026 · Relative audience indexes",fontsize=17,color="#E6E6E6")
    ax.legend(loc="upper left",bbox_to_anchor=(0,1.14),frameon=False,labelcolor="#E6E6E6",fontsize=14,ncol=2)
    fig.text(.095,.131,"Each channel independently sets ChatGPT = 100. Index values are not market shares or counts of unique people.",fontsize=12,color="#E6E6E6")
    fig.text(.095,.102,"Platforms are ordered by their mobile app index; audiences may overlap.",fontsize=12,color="#E6E6E6")
    fig.text(.185,.046,"Source: Similarweb App Intelligence / Similarweb, Digital 2027 Global Overview, pp. 196–197.",fontsize=11,color="#C9C9C9")
    fig.canvas.draw()
    im=Image.fromarray(__import__("numpy").asarray(fig.canvas.buffer_rgba())).convert("RGB")
    if hashlib.sha256(watermark.read_bytes()).hexdigest() != "2bcd079133f8132731679e12769a855759e117be268fb8e6153f7ee888827248":
        raise ValueError("Use byte-exact approved watermark #34354")
    mark=Image.open(watermark).convert("RGBA")
    if mark.size!=(2172,724):raise ValueError("Use the original approved WordPress watermark #34354 (2172 × 724)")
    mark=mark.resize((240,80),Image.Resampling.LANCZOS)
    im.paste(mark,(20,im.height-90),mark)
    im.save(output,"WEBP",quality=95)
    plt.close(fig)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Render the editorial grouped vertical comparison from CSV.")
    parser.add_argument("--data",type=Path,required=True)
    parser.add_argument("--watermark",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args(); render(args.data,args.watermark,args.output)
