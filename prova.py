import subprocess,time,sys
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(["python3","-m","http.server","8123","-d","www"],stderr=subprocess.DEVNULL); time.sleep(1)
LOC=sys.argv[1] if len(sys.argv)>1 else "it-IT"; err=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={"width":360,"height":740},device_scale_factor=2,locale=LOC,timezone_id="Europe/Rome",has_touch=True)
    g=c.new_page(); g.on("pageerror",lambda e:err.append(str(e))); g.on("console",lambda m:m.type=="error" and err.append(m.text))
    g.route("https://loroscopop.it/**",lambda r:r.abort())
    g.goto("http://localhost:8123"); g.wait_for_timeout(700); g.screenshot(path="/tmp/a1.png")
    g.click("#scelta-iniziale button[data-s=Leone]"); g.wait_for_timeout(500); g.screenshot(path="/tmp/a2.png"); g.screenshot(path="/tmp/a2f.png",full_page=True)
    g.click("#tutti button[data-s=Bilancia]"); g.wait_for_timeout(300); g.screenshot(path="/tmp/a3.png")
    g.click("[data-vista=affinita]"); g.wait_for_timeout(300); g.screenshot(path="/tmp/a4.png",full_page=True)
    g.click("[data-vista=ascendente]"); g.fill("#nascita-data","1990-05-10"); g.fill("#nascita-ora","14:30"); g.click("#nascita-citta"); g.keyboard.type("orviet"); g.wait_for_timeout(600); g.screenshot(path="/tmp/a5.png"); g.click("#suggerimenti button"); g.click("#form-asc [type=submit]"); g.wait_for_timeout(900); g.screenshot(path="/tmp/a6.png",full_page=True)
    g.click("[data-vista=altro]"); g.click("#promemoria"); g.wait_for_timeout(200); g.screenshot(path="/tmp/a7.png")
    for w in (320,412,600):
        g.set_viewport_size({"width":w,"height":740})
        for v in ("oggi","affinita","ascendente","altro"):
            g.click(f"[data-vista={v}]"); o=g.evaluate("document.documentElement.scrollWidth-innerWidth"); assert o<=0,(w,v,o)
    g.reload(); g.wait_for_timeout(500); print("segno ricordato:",g.inner_text("#scheda h1"), "| benvenuto nascosto:",g.is_hidden("#benvenuto"))
    b.close()
srv.kill(); print("errori:",[e for e in err if "ERR_FAILED" not in e])
from PIL import Image
I=[Image.open(f"/tmp/a{i}.png").convert("RGB") for i in (1,2,3,4,5,6,7)]
W=sum(i.width for i in I)+20*6; H=max(i.height for i in I); f=Image.new("RGB",(W,H),"#888"); x=0
for i in I: f.paste(i,(x,0)); x+=i.width+20
f.resize((W//2,H//2)).save("/tmp/app.png")
