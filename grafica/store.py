"""Immagini del Play Store: schermate vere dell'app e grafica in evidenza."""
import subprocess,time,base64,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
LG=sys.argv[1]; OUT=Path("consegna/immagini-"+("italiano" if LG=="it" else "inglese")); OUT.mkdir(parents=True,exist_ok=True); srv=subprocess.Popen(["python3","-m","http.server","8124","-d","www"],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL); time.sleep(1)
u=lambda f:"data:image/"+("webp" if str(f).endswith("webp") else "png")+";base64,"+base64.b64encode(Path(f).read_bytes()).decode()
CSS=Path("www/css/caratteri.css").read_text()
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={"width":400,"height":760},device_scale_factor=2.3,locale="it-IT" if LG=="it" else "en-GB",timezone_id="Europe/Rome")
    g=c.new_page(); g.route("https://loroscopop.it/**",lambda r:r.abort()); g.goto("http://localhost:8124"); g.wait_for_timeout(600)
    s=lambda n:(g.wait_for_timeout(500),g.screenshot(path=f"/tmp/s{n}.png"))
    s(2); g.click("#scelta-iniziale [data-s=Leone]"); s(1)
    g.evaluate("document.querySelector('.cielo').scrollIntoView();scrollBy(0,-90)"); s(5)
    g.evaluate("scrollTo(0,0)"); g.click("#tutti [data-s=Scorpione]"); s(6)
    g.click("[data-vista=affinita]"); s(3)
    g.click("[data-vista=ascendente]"); g.evaluate("document.activeElement.blur()"); g.fill("#nascita-data","1990-05-10"); g.fill("#nascita-ora","14:30"); g.fill("#nascita-citta","Bologna" if LG=="it" else "London (GB)"); g.click("#form-asc [type=submit]"); g.wait_for_timeout(900)
    g.evaluate("document.querySelectorAll('#esito-asc')[0].scrollIntoView({block:'end'});scrollBy(0,100)"); g.evaluate("scrollBy(0,0)"); s(4)
    T={1:("Due righe.<br>Tutta la verità.","#D6006E","#fff"),2:("12 segni,<br>nessuno si salva","#35D3D8","#2B1A14"),3:("Quanto andate<br>d'accordo?","#FFD21F","#2B1A14"),4:("Scopri il tuo<br>ascendente","#3D5F9E","#fff"),5:("Transiti veri,<br>zero giri di parole","#D6006E","#fff"),6:("Mandalo a chi<br>se lo merita","#62B5AB","#0B2F32")}
    if LG=="en": T={n:(x,*T[n][1:]) for n,x in {1:"Two lines.<br>The whole truth.",2:"12 signs,<br>nobody's safe",3:"How well do<br>you two match?",4:"Find your<br>rising sign",5:"Real planets,<br>no waffle",6:"Send it to someone<br>who deserves it"}.items()}
    q=b.new_context(viewport={"width":1080,"height":1920}).new_page()
    for n,(t,f,i) in T.items():
        q.set_content(f"<style>{CSS}body{{margin:0;height:1920px;overflow:hidden;background:{f};color:{i};text-align:center;font-family:Lora}}h1{{font-size:104px;line-height:1.06;letter-spacing:-.025em;font-weight:600;margin:84px 0 60px}}img{{width:900px;border-radius:52px 52px 0 0;border:14px solid #1b100c;border-bottom:0;display:block;margin:auto}}</style><h1>{t}</h1><img src='{u(f'/tmp/s{n}.png')}'>"); q.wait_for_timeout(400); q.screenshot(path=OUT/f"schermata-{n}.png")
    q=b.new_context(viewport={"width":1024,"height":500}).new_page()
    im=lambda s:u(f"www/img/{s}.webp")
    q.set_content(f"<style>{CSS}body{{margin:0;width:1024px;height:500px;overflow:hidden;background:#35D3D8;position:relative}}img{{position:absolute}}p{{position:absolute;left:0;right:0;top:236px;text-align:center;margin:0;font:600 38px Lora;color:#2B1A14;letter-spacing:-.01em}}</style><img src='{im('logo')}' style='width:560px;left:232px;top:34px'><p>{"Le stelle fanno la spia ogni giorno" if LG=="it" else "The stars tell on you, every day"}</p><img src='{im('gemelli')}' style='height:215px;left:20px;top:285px'><img src='{im('scorpione')}' style='height:215px;right:20px;top:285px'><img src='{im('cancro')}' style='height:205px;left:255px;top:305px'><img src='{im('capricorno')}' style='height:205px;right:255px;top:305px'><img src='{im('leone')}' style='height:225px;left:391px;top:290px'>"); q.wait_for_timeout(400); q.screenshot(path=OUT/"grafica-in-evidenza-1024x500.png")
    b.close()
srv.kill()
from PIL import Image
for f in OUT.glob("*.png"): Image.open(f).convert("RGB").save(f)
Image.open("grafica/icona-512.png").save(OUT/"icona-512.png")
f=Image.new("RGB",(1080*6//3+100,640+20+330),"#888")
for n in range(1,7): f.paste(Image.open(OUT/f"schermata-{n}.png").resize((360,640)),((n-1)*376,0))
f.paste(Image.open(OUT/"grafica-in-evidenza-1024x500.png").resize((676,330)),(0,660)); f.paste(Image.open(OUT/"icona-512.png").resize((330,330)),(700,660)); f.save("/tmp/store.png")
