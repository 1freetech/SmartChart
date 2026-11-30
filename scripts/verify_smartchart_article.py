"""Verify every chart image on the signed-out WordPress article at two viewport sizes."""
import json,pathlib
from playwright.sync_api import sync_playwright
URL="https://bitcoinversus.tech/2026/11/29/smartchart-20-new-chart-types-primary-secondary-use-cases-81-100/"
out=pathlib.Path("build/wordpress-qa")
out.mkdir(parents=True,exist_ok=True)
results=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,args=["--no-sandbox"])
    for width,height in [(1440,900),(390,844)]:
        page=browser.new_page(viewport={"width":width,"height":height},device_scale_factor=1)
        resp=page.goto(URL,wait_until="domcontentloaded",timeout=90000)
        assert resp and resp.ok,(width,resp.status if resp else None)
        for number in range(81,101):
            aid=37885+number-81
            loc=page.locator("img.wp-image-"+str(aid))
            assert loc.count()==1,(width,number,loc.count())
            loc.scroll_into_view_if_needed(timeout=20000)
            loc.evaluate("async im => {await im.decode();}")
            info=loc.evaluate("""im=>({src:im.currentSrc,width:im.naturalWidth,height:im.naturalHeight,displayWidth:im.getBoundingClientRect().width,displayHeight:im.getBoundingClientRect().height,complete:im.complete,withinViewport:im.getBoundingClientRect().left>=-1 && im.getBoundingClientRect().right<=innerWidth+1})""")
            assert info["complete"] and info["width"]>0 and info["height"]>0 and info["displayWidth"]>0 and info["displayHeight"]>0 and info["withinViewport"],(width,number,info)
            assert abs(info["width"]/info["height"]-1380/825)<.035,(width,number,info)
            loc.screenshot(path=str(out/f"{width}-{number}.png"),timeout=20000)
            results.append({"viewport":width,"chart":number,"attachment":aid,**info})
        page.close()
    browser.close()
(out/"verification.json").write_text(json.dumps(results,indent=2))
assert len(results)==40
print("PASS: 20/20 chart images decoded, visibly laid out, and individually captured at both desktop and mobile widths.")
