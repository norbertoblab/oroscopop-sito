"""Pagine inglesi del sito, in /en/. Usate da sito.py: stesso stile e stesso codice delle italiane, testi propri."""
import html, json
from datetime import date
from segni_testi import affinita
from segni_testi_en import NOMI, PIANETI, DATE, FISSI
e = html.escape
MESI = "January February March April May June July August September October November December".split()
GIORNI = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
slug = lambda s: NOMI[s].lower()
IG = "https://www.instagram.com/oroscopo.pop/"
FAQ = [("How is the Oroscopop horoscope written?","We start from the real positions of the Sun, the Moon and the planets, worked out for every single day. The texts for the 12 signs come from there: artificial intelligence writes them in our tone, and automatic checks on transits, dates and language run before they go out."),
("When is the daily horoscope updated?","Every day at midnight, Italian time. If you live west of Italy, you may get tomorrow's horoscope tonight. Consider it a head start."),
("How do you calculate a rising sign?","You need date, time and place of birth. The rising sign, or ascendant, is the sign coming up in the east at that moment. It changes about every two hours, so the time matters a lot. Our calculator also takes into account the daylight saving time in force that year."),
("Where can I find my time of birth?","Often on your birth certificate, or on hospital records. It depends on the country. Your mother's memory works too, with a margin of error."),
("What's the difference between sun sign and rising sign?","Your sun sign depends on where the Sun was on the day you were born. Your rising sign depends on the time and place. In astrology the first says who you are, the second how others see you."),
("Which zodiac signs are most compatible?","Traditionally, those of the same element: fire (Aries, Leo, Sagittarius), earth (Taurus, Virgo, Capricorn), air (Gemini, Libra, Aquarius) and water (Cancer, Scorpio, Pisces). Fire with air and earth with water also get along."),
("How reliable is the love match?","As reliable as a funny friend after the third spritz. The score starts from the distance between the two signs and adds a bit of play. For the big decisions, talk to each other.")]
COOKIE = '''<h2 id="t-cookie">Cookie policy</h2><p>This website only uses technical tools, which don't require consent. There are no analytics, profiling or advertising cookies.</p>
<h3>What we store on your device</h3><p><b>oroscopop-segno</b>: the sign you chose, so you find it on your next visit. <b>oroscopop-lingua</b>: the language you chose. <b>oroscopop-consenso</b>: your cookie choice, if you make one. They stay in your browser's memory until you delete them.</p>
<h3>If something changes</h3><p>Any advertising banners or analytics that use cookies will only start after you agree, and this page will list providers, purposes and duration. You can change your mind at any time from “Cookie settings”, at the bottom of the main page.</p>'''

def testa(b, tit, des, extra=""):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{e(tit)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(des)}">{extra}
<meta name="theme-color" content="#FFF6E6"><link rel="icon" href="{b}favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="{b}img/icona.png?v=2"><link rel="apple-touch-icon" href="{b}img/icona-telefono.png">
<link rel="stylesheet" href="{b}css/caratteri.css"><link rel="stylesheet" href="{b}css/sito.css">'''

def cookie():
    return testa("../../", "Cookie policy | Oroscopop", "Cookie policy of the Oroscopop website.") + f'''</head>
<body><header><a href="../" aria-label="Oroscopop, main page"><img src="../../img/logo.webp" alt="Oroscopop" width="1600" height="542"></a><nav><a href="../">Back to the horoscope</a></nav></header><main class="fascia legale"><div class="dentro">{COOKIE.replace("<h2","<h1",1).replace("</h2>","</h1>",1)}</div></main></body></html>'''

def profilo(s, S):
    n = NOMI[s]; elem, qual, pian, car, amo = FISSI[s]
    voti = sorted(((affinita(s, x), x) for x in S), key=lambda v: (-v[0], NOMI[v[1]]))
    righe = "".join(f'<li><a href="../{slug(x)}/"><img src="../../img/{x.lower()}.webp" alt="" width="526" height="470" loading="lazy"><span>{n} and {NOMI[x]}</span><strong>{v}/100</strong></a></li>' for v, x in voti)
    return f'''<section class="fascia profilo" id="profilo"><div class="dentro griglia"><div><h2>{n}: character and love</h2><p>{car}</p><p>{amo}</p>
<dl><div><dt>Dates</dt><dd>{DATE[s]}</dd></div><div><dt>Element</dt><dd>{elem}</dd></div><div><dt>Quality</dt><dd>{qual}</dd></div><div><dt>Ruling planet</dt><dd>{pian}</dd></div></dl></div>
<div><h2>Who is {n} most compatible with?</h2><p>How {n} gets on with all 12 signs. {NOMI[voti[0][1]]} is at the top, {NOMI[voti[-1][1]]} at the bottom: but rankings are made to be overturned.</p><ol>{righe}</ol></div></div></section>'''

def pagina(segno, ed, DOM, S, privacy, script_stat, titolare, mail, alternative):
    """ed: {"giorno": date, "segni": {...}, "cielo": [...]}"""
    g, T = ed["giorno"], ed["segni"]; b = "../../" if segno else "../"; url = f"{DOM}/en/" + (f"{slug(segno)}/" if segno else "")
    lunga = f"{GIORNI[g.weekday()]}, {MESI[g.month-1]} {g.day}"; corta = f"{MESI[g.month-1]} {g.day}"
    luna = next(c[1] for c in ed["cielo"] if c[0] == "Luna"); primo = segno or luna; n = NOMI.get(segno)
    tit = f"{n} Horoscope Today, {corta} | Oroscopop" if segno else f"Daily Horoscope for {corta}: All 12 Signs | Oroscopop"
    des = f"{n} horoscope for {lunga}, {g.year}: {T[segno][0]} Plus {n} character and compatibility." if segno else f"Today's horoscope, {lunga}, for all 12 zodiac signs: short, witty and based on real transits. Free rising sign calculator and love match."
    ld = [{"@type":"WebSite","name":"Oroscopop","inLanguage":"en","url":DOM+"/en/"},{"@type":"WebPage","name":tit,"description":des,"inLanguage":"en","dateModified":g.isoformat()},
          {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
    if segno: ld.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Daily horoscope","item":DOM+"/en/"},{"@type":"ListItem","position":2,"name":n,"item":url}]})
    link = lambda s: f"../{slug(s)}/" if segno else f"{slug(s)}/"
    it = f"../../{segno.lower()}/" if segno else "../"
    tasti = "".join(f'<li><a href="{link(s)}" data-s="{s.lower()}" style="background:{v[1]};color:{v[3]}"><img src="{b}img/{s.lower()}.webp" alt="" width="526" height="470">{NOMI[s]}</a></li>' for s,v in S.items())
    schede = "".join(f'''<article class="scheda" id="{s.lower()}" data-nome="{NOMI[s]}" style="background:{v[1]};color:{v[3]};--acc:{v[2]}"{"" if s == primo else " hidden"}>
<div class="cima"><span>{lunga}</span><span>{DATE[s]}</span></div><img src="{b}img/{s.lower()}.webp" alt="{NOMI[s]}, illustration of the zodiac sign" width="526" height="470"{"" if s == primo else ' loading="lazy"'}>
<h2>{NOMI[s]}</h2><p class="testo">{e(T[s][0])}</p><p class="transito">{e(T[s][1])}</p>
<div class="azioni"><button class="bottone copia-segno" type="button">Copy and send</button><button class="bottone prova-affinita" type="button" data-nome="{s}">Who's my match?</button></div></article>''' for s,v in S.items())
    scelte = lambda sel: "".join(f'<option value="{s}"{" selected" if s == sel else ""}>{NOMI[s]}</option>' for s in S)
    extra = f'''<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">{alternative}
<meta property="og:type" content="website"><meta property="og:locale" content="en_US"><meta property="og:site_name" content="Oroscopop"><meta property="og:title" content="{e(tit)}"><meta property="og:description" content="{e(des)}"><meta property="og:image" content="{DOM}/img/anteprima.jpg"><meta name="twitter:card" content="summary_large_image">'''
    return testa(b, tit, des, extra) + f'''
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False).replace("<","\\u003c")}</script></head>
<body data-base="{b}" data-giorno="{g.isoformat()}" data-data="{lunga}" data-apertura="{luna.lower()}"{f' data-segno="{segno.lower()}"' if segno else ""}>
<a class="salta" href="#lettura">Skip to the horoscope</a>
<div id="altra-lingua" lang="it" hidden><a href="{it}" hreflang="it" data-lingua="it">Preferisci leggere in italiano?</a><button type="button" id="resta">No, resto qui</button></div>
<header><a href="{"../" if segno else "#oroscopo"}" aria-label="Oroscopop, {"main page" if segno else "top of the page"}"><img src="{b}img/logo.webp" alt="Oroscopop" width="1600" height="542"></a>
<nav aria-label="Main"><a href="#oroscopo">Horoscope</a><a href="#affinita">Love match</a><a href="#ascendente">Rising sign</a><a href="#domande">FAQ</a><a class="lingua" href="{it}" hreflang="it" lang="it" data-lingua="it">Italiano</a></nav></header>
<main>
<section class="apertura" id="oroscopo"><div class="sinistra"><div class="titolo"><h1>{n + " horoscope today" if segno else "Today's horoscope"}</h1><p>{lunga}, {g.year}. Pick your sign: two lines, real transits, no waffle.</p><p id="nota-data" hidden>You're reading the {corta} edition: the new one is on its way.</p></div>
<ul class="segni">{tasti}</ul></div><div id="lettura">{schede}</div></section>
<aside class="fascia" aria-label="Oroscopop on Instagram"><div id="banner"><a class="promo" href="{IG}" rel="noopener" data-umami-event="Instagram dal banner"><span class="adesivi" aria-hidden="true"><img src="{b}img/gemelli.webp" alt="" width="526" height="470"><img src="{b}img/leone.webp" alt="" width="526" height="470"><img src="{b}img/scorpione.webp" alt="" width="526" height="470"></span><span class="invito"><strong>The stars tell on you every morning</strong><span>All 12 signs on Instagram, in Italian. The drawings need no translation.</span><b class="bottone">Follow @oroscopo.pop</b></span></a></div></aside>
{profilo(segno, S) if segno else ""}<section class="fascia coppia" id="affinita"><div class="dentro griglia"><div><h2>Zodiac love match</h2><p style="margin-top:16px">How compatible are your signs? A score out of 100 and your first argument, already scheduled. Scientific value: none.</p>
<form id="form-affinita"><div class="due"><label for="segno-a">Your sign<select id="segno-a">{scelte(segno or "Leone")}</select></label><label for="segno-b">Other half<select id="segno-b">{scelte("Leone" if segno == "Acquario" else "Acquario")}</select></label></div><button class="bottone pieno" type="submit">Get the score</button></form></div>
<div class="gara" aria-live="polite"><div class="facce"><div id="lato-a"><img id="foto-a" alt="" src="{b}img/leone.webp" width="526" height="470"></div><div id="lato-b"><img id="foto-b" alt="" src="{b}img/acquario.webp" width="526" height="470"></div><div class="voto"><span id="punti"></span><small>/100</small></div></div>
<div class="esito"><h3 id="verdetto"></h3><p id="tipo"></p><div id="barre"></div><p id="porta"></p><p id="lite"></p><p id="consiglio"></p><button class="bottone" id="copia-affinita" type="button">Copy the result</button></div></div></div></section>
<section class="fascia asc" id="ascendente"><div class="dentro griglia"><div><h2>Rising sign calculator</h2><p style="margin-top:16px">Free and accurate: your sign says who you are, your rising sign how you walk into a room. All you need is date, time and city of birth.</p>
<form id="form-asc" novalidate><div class="due"><label for="nascita-data">Date of birth<input type="date" id="nascita-data" min="1900-01-01"></label><label for="nascita-ora">Time of birth<input type="time" id="nascita-ora"></label></div>
<label for="nascita-citta">City of birth<input id="nascita-citta" list="elenco-citta" autocomplete="off" placeholder="For example London"></label><datalist id="elenco-citta"></datalist><p id="errore-asc" role="alert" hidden></p><button class="bottone pieno" type="submit">Find my rising sign</button><p class="piccolo">Your details stay on your device: the calculation happens here, nothing is sent or saved.</p></form></div>
<div id="esito-asc" aria-live="polite"><img id="asc-foto" alt="" width="526" height="470" hidden><h3 id="asc-nome">Not sure of the exact time?</h3><p id="asc-testo">Check your birth certificate. Your mother's memory counts too, with a margin of error.</p><p id="asc-dati"></p><p id="asc-confine"></p></div></div></section>
<section class="fascia cielo" id="cielo"><div class="dentro"><h2>Today's sky</h2><p style="margin-top:14px">Where the planets are at noon, Italian time. This is where the texts come from.</p><ul>{"".join(f"<li><span>{PIANETI[p]}{' retrograde' if r else ''}</span><strong>{x}° {NOMI[s]}</strong></li>" for p,s,x,r in ed["cielo"])}</ul></div></section>
<section class="fascia domande" id="domande"><div class="dentro griglia"><h2>Frequently asked questions</h2><div>{"".join(f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for i,(q,a) in enumerate(FAQ))}</div></div></section>
</main>
<footer class="fascia"><div class="dentro"><img src="{b}img/logo.webp" alt="Oroscopop" width="1600" height="542" loading="lazy"><p>Oroscopop is entertainment: it doesn't replace advice from doctors, lawyers or other professionals. The texts are written with artificial intelligence. Made in Italy.</p>
<div class="link"><a href="{b}privacy-en/">Privacy policy</a><a href="{b}en/cookies/">Cookie policy</a><button type="button" data-apri="cookie">Cookie settings</button><a href="{IG}" rel="noopener">Instagram</a><a href="{it}" hreflang="it" lang="it" data-lingua="it">Italiano</a></div><p>© {g.year} Oroscopop, {titolare}. Contact: {mail}. City list: GeoNames, CC BY 4.0 licence.</p></div></footer>
<section id="cookie" role="dialog" aria-labelledby="t-ck" hidden><h2 id="t-ck">Cookies: your choice</h2><p>The technical ones make the site work. Analytics and advertising only start if you say yes.</p><fieldset><label><input type="checkbox" checked disabled>Technical, always on</label><label for="ck-stat"><input type="checkbox" id="ck-stat">Analytics</label><label for="ck-ads"><input type="checkbox" id="ck-ads">Advertising</label></fieldset><div class="azioni"><button class="bottone" id="ck-no" type="button">Reject</button><button class="bottone" id="ck-scelte" type="button">Save choices</button><button class="bottone" id="ck-si" type="button">Accept</button></div></section>
{script_stat}<script src="{b}js/config.js"></script><script src="{b}js/astro.js"></script><script>const COLORI={json.dumps({s:v[1] for s,v in S.items()})},TESTI={json.dumps({s:v[3] for s,v in S.items()})};</script><script src="{b}js/lingua-en.js"></script><script src="{b}js/app.js"></script>
</body></html>'''
