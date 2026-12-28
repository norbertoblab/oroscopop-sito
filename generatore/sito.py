#!/usr/bin/env python3
"""Genera il sito Oroscopop dai testi del giorno.
Uso: sito.py AAAA-MM-GG testi.json CARTELLA [--dominio https://www.esempio.it]
Senza dominio: una pagina sola (prototipo). Con dominio: anche una pagina per segno, sitemap.xml e robots.txt."""
import html, json, os, re, shutil, subprocess, sys
from datetime import date
from pathlib import Path
QUI = Path(__file__).resolve().parent
from segni_testi import FISSI, affinita
import inglese
TR = next(p for p in (QUI/"transiti.py", Path("/home/claude/oroscopop-quotidiano/scripts/transiti.py")) if p.exists())
g, J, OUT = date.fromisoformat(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8")), Path(sys.argv[3])
DOM = sys.argv[sys.argv.index("--dominio")+1].rstrip("/") if "--dominio" in sys.argv else ""
S = {"Ariete":("21 marzo – 19 aprile","#C2412A","#FFD9A0","#FFF6E6"),"Toro":("20 aprile – 20 maggio","#5F6A2C","#F0E6A0","#FFF6E6"),"Gemelli":("21 maggio – 20 giugno","#E5B23F","#7A2E0E","#3A200A"),
"Cancro":("21 giugno – 22 luglio","#28707A","#BFF0E6","#FFF6E6"),"Leone":("23 luglio – 22 agosto","#A63D22","#FFC46B","#FFF6E6"),"Vergine":("23 agosto – 22 settembre","#ABA850","#3B3F0C","#24260A"),
"Bilancia":("23 settembre – 22 ottobre","#DE9AB0","#7A1740","#3F1226"),"Scorpione":("23 ottobre – 21 novembre","#124B52","#8FE0CF","#FFF6E6"),"Sagittario":("22 novembre – 21 dicembre","#BD5A17","#FFE3A0","#FFF6E6"),
"Capricorno":("22 dicembre – 19 gennaio","#4A5228","#E9DB86","#FFF6E6"),"Acquario":("20 gennaio – 18 febbraio","#3D5F9E","#CFE2FF","#FFF6E6"),"Pesci":("19 febbraio – 20 marzo","#62B5AB","#0E474B","#0B2F32")}
e = html.escape
u = subprocess.run([sys.executable, str(TR), g.isoformat()], capture_output=True, text=True, check=True).stdout
cielo = re.findall(r"^(\w+): (\w+) ([\d.]+)°( retrogrado)?$", u, re.M); assert len(cielo) == 10
estesa = re.search(r"DATA PER LE GRAFICHE: (.+)", u)[1]; assert estesa == J["data"], f"La data nei testi ({J['data']}) non corrisponde a {estesa}"
assert all(s in J["segni"] for s in S)
data = estesa[0].lower() + estesa[1:]; luna = next(c[1] for c in cielo if c[0] == "Luna")
FAQ = [("Come nasce l'oroscopo di Oroscopop?","Partiamo dalle posizioni reali di Sole, Luna e pianeti, calcolate per ogni giorno. Da lì nascono i testi dei 12 segni: li scrive un'intelligenza artificiale con il nostro tono, e prima di uscire passano una serie di controlli automatici su transiti, date e linguaggio."),
("A che ora esce l'oroscopo del giorno?","Su Instagram, @oroscopo.pop, esce alle 7:00 dal lunedì al venerdì e alle 9:00 nel weekend e nei festivi."),
("Come si calcola l'ascendente?","Servono data, ora e luogo di nascita. L'ascendente è il segno che sorgeva a est in quel momento e cambia circa ogni due ore, quindi l'ora conta molto. Il nostro calcolo tiene conto anche dell'ora legale in vigore in quell'anno."),
("Dove trovo la mia ora di nascita?","Sull'estratto per riassunto o sulla copia integrale dell'atto di nascita, che si chiede al Comune in cui è stata registrata la nascita."),
("Che differenza c'è tra segno e ascendente?","Il segno zodiacale dipende dalla posizione del Sole nel giorno in cui si nasce. L'ascendente dipende dall'ora e dal luogo. Per l'astrologia il primo racconta chi siamo, il secondo come ci vedono gli altri."),
("Quali segni zodiacali vanno più d'accordo?","Per la tradizione, quelli dello stesso elemento: fuoco (Ariete, Leone, Sagittario), terra (Toro, Vergine, Capricorno), aria (Gemelli, Bilancia, Acquario) e acqua (Cancro, Scorpione, Pesci). Vanno bene anche fuoco con aria e terra con acqua."),
("Quanto è affidabile l'affinità di coppia?","Quanto un amico simpatico al terzo spritz. Il punteggio parte dalla distanza tra i due segni nello zodiaco e aggiunge un po' di gioco. Per le decisioni importanti, parlatevi.")]

PIVA = ""  # se presente, compare nel piede di ogni pagina, come richiesto a chi ha partita IVA
TITOLARE = "Norberto Bizzarri"
MAIL = os.environ.get("CONTATTO_EMAIL", "").strip()  # la imposta il titolare, fuori dal codice
if DOM and "@" not in MAIL: sys.exit("Manca CONTATTO_EMAIL: la privacy deve indicare un contatto, quindi non pubblico.")
STAT = (QUI/"statistiche.txt").read_text().strip() if (QUI/"statistiche.txt").exists() else ""  # codice del sito su Umami Cloud
assert not STAT or re.fullmatch(r"[0-9a-f-]{36}", STAT), "statistiche.txt deve contenere solo il codice del sito"
SCRIPT_STAT = f'<script defer src="https://cloud.umami.is/script.js" data-website-id="{STAT}" data-domains="loroscopop.it,www.loroscopop.it,loroscopop-sito-ua9ix.ondigitalocean.app" data-do-not-track="true" data-exclude-search="true"></script>' if STAT and DOM else ""
P_STAT = "<h3>Statistiche anonime</h3><p>Contiamo le visite con Umami, senza cookie e senza riconoscerti tra un sito e l'altro. Il servizio elabora pagina vista, sito di provenienza, tipo di dispositivo e browser, Paese e segno scelto; l'indirizzo IP serve solo al momento della visita e non viene conservato. I dati di nascita non sono mai inclusi. La base giuridica è il legittimo interesse a capire quali pagine funzionano. Se nel browser hai attivato «Non tracciare», non contiamo la tua visita.</p>" if STAT else ""
PRIVACY = f'''<h2 id="t-privacy">Privacy</h2><p>Informativa ai sensi dell'articolo 13 del Regolamento (UE) 2016/679 (GDPR). Vale per il sito loroscopop.it e per l'app Oroscopop. Aggiornata al 27 dicembre 2026.</p>
<h3>Chi tratta i dati</h3><p>Titolare del trattamento: {TITOLARE}. Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h3>Dati di nascita</h3><p>Data, ora e città inserite per calcolare l'ascendente sono elaborate solo nel tuo browser. Non ci arrivano e non vengono conservate.</p>
<h3>Dati tecnici</h3><p>Per mostrarti le pagine e proteggere il sito, il fornitore di hosting tratta dati tecnici come indirizzo IP, data e ora della richiesta e tipo di browser. La base giuridica è il legittimo interesse a far funzionare il sito in sicurezza. Non li usiamo per identificarti o profilarti.</p>
{P_STAT}<h3>Chi li riceve e dove</h3><p>Il sito è ospitato da DigitalOcean, che può trattare i dati tecnici anche fuori dall'Unione europea con le garanzie previste dal GDPR. Li conserva per il tempo necessario alla sicurezza e al funzionamento del servizio, secondo le proprie regole.</p>
<h3>App Oroscopop per Android</h3><p>L'app non richiede registrazione, non contiene pubblicità né statistiche e non raccoglie dati personali. Il segno scelto, l'orario del promemoria e l'ultima edizione letta restano sul tuo telefono: si cancellano svuotando i dati dell'app o disinstallandola. I dati di nascita per l'ascendente sono elaborati sul telefono e non vengono né inviati né salvati. Per scaricare l'oroscopo del giorno l'app si collega a loroscopop.it: il fornitore di hosting tratta i dati tecnici descritti sopra. Le notifiche partono solo se le attivi e sono create dal telefono stesso.</p>
<h3>Se ci scrivi</h3><p>Usiamo il tuo indirizzo e il contenuto del messaggio solo per risponderti, e li cancelliamo quando non servono più.</p>
<h3>Link a Instagram</h3><p>Se apri il nostro profilo Instagram valgono le regole sulla privacy di Meta.</p>
<h3>I tuoi diritti</h3><p>Puoi chiedere accesso, rettifica, cancellazione, limitazione e opposizione scrivendo all'indirizzo qui sopra. Puoi anche presentare reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>'''
PRIVACY_EN = f'''<h2>Privacy policy</h2><p>Notice under Article 13 of Regulation (EU) 2016/679 (GDPR). It covers the Oroscopop app for Android and the website loroscopop.it. Updated 27 December 2026.</p>
<h3>Who is responsible</h3><p>Data controller: {TITOLARE}. Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h3>The Oroscopop app</h3><p>The app needs no account, shows no ads, uses no analytics and collects no personal data. The sign you choose, the reminder time and the last edition you read stay on your phone: clear the app's data or uninstall it to delete them.</p>
<h3>Birth details</h3><p>Date, time and city of birth are used on your device to work out your rising sign. They are never sent to us or saved.</p>
<h3>Technical data</h3><p>To download the daily horoscope the app connects to loroscopop.it. The hosting provider processes technical data such as IP address, date and time of the request. The legal basis is our legitimate interest in running the service safely. We don't use this data to identify or profile you. Hosting is provided by DigitalOcean, which may process technical data outside the European Union with the safeguards required by the GDPR, for as long as security and operation require.</p>
<h3>Notifications</h3><p>The daily reminder is off unless you turn it on, and it is created by your own phone.</p>
<h3>If you write to us</h3><p>We use your address and message only to reply, and delete them when they are no longer needed.</p>
<h3>Website statistics</h3><p>The website, not the app, counts visits with Umami, without cookies and without recognising you across sites. The service processes the page viewed, the referring site, device and browser type, country and the sign you choose; your IP address is only used at the time of the visit and is not stored. Birth details are never included. The legal basis is our legitimate interest in understanding which pages work. If “Do Not Track” is on in your browser, we don't count your visit.</p>
<h3>Links to Instagram</h3><p>If you open our Instagram profile, Meta's privacy rules apply.</p>
<h3>Your rights</h3><p>You can ask for access, correction, deletion, restriction or object to processing by writing to the address above. You can also complain to the Italian data protection authority (garanteprivacy.it) or to the authority in your country.</p>'''
COOKIE = '''<h2 id="t-cookie">Informativa cookie</h2><p>Questo sito usa solo strumenti tecnici, che non richiedono consenso. Non ci sono cookie di statistica, di profilazione o di pubblicità.</p>
<h3>Cosa salviamo sul tuo dispositivo</h3><p><b>oroscopop-segno</b>: il segno che hai scelto, per mostrartelo subito alla prossima visita. <b>oroscopop-lingua</b>: la lingua che hai scelto. <b>oroscopop-consenso</b>: la tua scelta sui cookie, se la esprimi. Restano nella memoria del browser finché non li cancelli.</p>
<h3>Se qualcosa cambia</h3><p>Banner pubblicitari o statistiche che usano cookie partiranno solo dopo il tuo consenso, e qui troverai fornitori, finalità e durata. Puoi cambiare idea in ogni momento da «Preferenze cookie», in fondo alla pagina principale.</p>'''
def legale(nome, testo):
    return f'''<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><title>{nome} | Oroscopop</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{nome} del sito Oroscopop."><link rel="icon" href="../favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="../img/icona.png?v=2"><link rel="apple-touch-icon" href="../img/icona-telefono.png"><link rel="stylesheet" href="../css/caratteri.css"><link rel="stylesheet" href="../css/sito.css"></head>
<body><header><a href="../" aria-label="Oroscopop, pagina principale"><img src="../img/logo.webp" alt="Oroscopop" width="1600" height="542"></a><nav><a href="../">Torna all'oroscopo</a></nav></header><main class="fascia legale"><div class="dentro">{testo.replace("<h2","<h1",1).replace("</h2>","</h1>",1)}</div></main></body></html>'''

def profilo(s):
    il, del_, elem, qual, pian, car, amo = FISSI[s]; plur = il.startswith("i "); Il = il[0].upper() + il[1:]
    voti = sorted(((affinita(s, x), x) for x in S), reverse=True)
    righe = "".join(f'<li><a href="../{x.lower()}/"><img src="../img/{x.lower()}.webp" alt="" width="526" height="470" loading="lazy"><span>{s} e {x}</span><strong>{v}/100</strong></a></li>' for v, x in voti)
    return f'''<section class="fascia profilo" id="profilo"><div class="dentro griglia"><div><h2>{Il}: carattere e amore</h2><p>{car}</p><p>{amo}</p>
<dl><div><dt>Date</dt><dd>{S[s][0]}</dd></div><div><dt>Elemento</dt><dd>{elem}</dd></div><div><dt>Qualità</dt><dd>{qual}</dd></div><div><dt>Pianeta</dt><dd>{pian}</dd></div></dl></div>
<div><h2>Con chi {"vanno" if plur else "va"} d'accordo {il}?</h2><p>La classifica delle affinità {del_} con i 12 segni. In cima c'è {FISSI[voti[0][1]][0]}, in fondo {FISSI[voti[-1][1]][0]}: ma le classifiche si ribaltano.</p><ol>{righe}</ol></div></div></section>'''

def alternative(segno):
    """Collega tra loro le versioni italiana e inglese della stessa pagina, per i motori di ricerca."""
    it, en = (f"{DOM}/{segno.lower()}/", f"{DOM}/en/{inglese.slug(segno)}/") if segno else (DOM + "/", DOM + "/en/")
    return "".join(f'<link rel="alternate" hreflang="{l}" href="{u}">' for l, u in (("it", it), ("en", en), ("x-default", en)))

def pagina(segno=None):
    b = "../" if segno else ""; url = f"{DOM}/{segno.lower()}/" if segno else f"{DOM}/"
    tit = f"Oroscopo {segno} oggi, {data} | Oroscopop" if segno else (f"Oroscopo di oggi, {data}: i 12 segni | Oroscopop" if DOM else "Oroscopo di oggi | Oroscopop")
    des = f"Oroscopo {segno} di oggi, {data} {g.year}: {J['segni'][segno][0]} E poi carattere e affinità {FISSI[segno][1]}." if segno else f"L'oroscopo di oggi, {data}, per i 12 segni: breve, divertente e con i transiti veri. Calcolo dell'ascendente e affinità di coppia, gratis."
    ld = [{"@type":"WebSite","name":"Oroscopop","inLanguage":"it",**({"url":DOM+"/"} if DOM else {})},{"@type":"WebPage","name":tit,"description":des,"inLanguage":"it","dateModified":g.isoformat()},
          {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
    if segno: ld.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Oroscopo di oggi","item":DOM+"/"},{"@type":"ListItem","position":2,"name":segno,"item":url}]})
    link = lambda s: (f"../{s.lower()}/" if segno else f"{s.lower()}/") if DOM else f"#{s.lower()}"
    ass = (DOM + "/" if DOM else "") + "img/anteprima.jpg"
    tasti = "".join(f'<li><a href="{link(s)}" data-s="{s.lower()}" style="background:{v[1]};color:{v[3]}"><img src="{b}img/{s.lower()}.webp" alt="" width="526" height="470">{s}</a></li>' for s,v in S.items())
    schede = "".join(f'''<article class="scheda" id="{s.lower()}" data-nome="{s}" style="background:{v[1]};color:{v[3]};--acc:{v[2]}"{"" if s == (segno or luna) else " hidden"}>
<div class="cima"><span>{e(estesa)}</span><span>{v[0]}</span></div><img src="{b}img/{s.lower()}.webp" alt="{s}, illustrazione del segno zodiacale" width="526" height="470"{"" if s == (segno or luna) else ' loading="lazy"'}>
<h2>{s}</h2><p class="testo">{e(J["segni"][s][0])}</p><p class="transito">{e(J["segni"][s][1])}</p>
<div class="azioni"><button class="bottone copia-segno" type="button">Copia e manda</button><button class="bottone prova-affinita" type="button" data-nome="{s}">Con chi va d'accordo?</button></div></article>''' for s,v in S.items())
    scelte = lambda sel: "".join(f"<option{' selected' if s == sel else ''}>{s}</option>" for s in S)
    leg = f'<a href="{b}privacy/">Privacy</a><a href="{b}cookie/">Informativa cookie</a>' if DOM else '<button type="button" data-apri="privacy">Privacy</button><button type="button" data-apri="cookie-info">Informativa cookie</button>'
    canon = f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">' + (alternative(segno) if EN else "") if DOM else ""
    ing = f"{b}en/" + (f"{inglese.slug(segno)}/" if segno else "")
    barra = f'<div id="altra-lingua" lang="en" hidden><a href="{ing}" hreflang="en" data-lingua="en">Read this in English</a><button type="button" id="resta">No thanks</button></div>\n' if EN else ""
    voce = f'<a class="lingua" href="{ing}" hreflang="en" lang="en" data-lingua="en">English</a>' if EN else ""
    return f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><title>{e(tit)}</title>
{META}<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(des)}">{canon}
<meta property="og:type" content="website"><meta property="og:locale" content="it_IT"><meta property="og:site_name" content="Oroscopop"><meta property="og:title" content="{e(tit)}"><meta property="og:description" content="{e(des)}"><meta property="og:image" content="{ass}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFF6E6"><link rel="icon" href="{b}favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="{b}img/icona.png?v=2"><link rel="apple-touch-icon" href="{b}img/icona-telefono.png">
<link rel="stylesheet" href="{b}css/caratteri.css"><link rel="stylesheet" href="{b}css/sito.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False).replace("<","\\u003c")}</script></head>
<body data-base="{b}" data-giorno="{g.isoformat()}" data-data="{e(data)}" data-apertura="{luna.lower()}"{f' data-segno="{segno.lower()}"' if segno else ""}>
<a class="salta" href="#lettura">Vai all'oroscopo</a>
{barra}<header><a href="{b or '#oroscopo'}" aria-label="Oroscopop, inizio pagina"><img src="{b}img/logo.webp" alt="Oroscopop" width="1600" height="542"></a>
<nav aria-label="Principale"><a href="#oroscopo">Oroscopo</a><a href="#affinita">Affinità</a><a href="#ascendente">Ascendente</a><a href="#domande">Domande</a>{voce}</nav></header>
<main>
<section class="apertura" id="oroscopo"><div class="sinistra"><div class="titolo"><h1>{"Oroscopo " + segno + " di oggi" if segno else "Oroscopo di oggi"}</h1><p>{e(estesa)} {g.year}. Scegli il tuo segno: due righe, transiti veri, zero giri di parole.</p><p id="nota-data" hidden>Stai leggendo l'edizione di {e(data)}: la nuova sta arrivando.</p></div>
<ul class="segni">{tasti}</ul></div><div id="lettura">{schede}</div></section>
<aside class="fascia" aria-label="Oroscopop su Instagram"><div id="banner"><a class="promo" href="https://www.instagram.com/oroscopo.pop/" rel="noopener" data-umami-event="Instagram dal banner"><span class="adesivi" aria-hidden="true"><img src="{b}img/gemelli.webp" alt="" width="526" height="470"><img src="{b}img/leone.webp" alt="" width="526" height="470"><img src="{b}img/scorpione.webp" alt="" width="526" height="470"></span><span class="invito"><strong>Le stelle fanno la spia ogni mattina</strong><span>I 12 segni su Instagram, pronti da mandare a chi se lo merita.</span><b class="bottone">Segui @oroscopo.pop</b></span></a></div></aside>
{profilo(segno) if segno else ""}<section class="fascia coppia" id="affinita"><div class="dentro griglia"><div><h2>Affinità di coppia tra segni zodiacali</h2><p style="margin-top:16px">Quanto sono compatibili i vostri segni? Un voto in centesimi e la prima lite già prevista. Serietà scientifica: nessuna.</p>
<form id="form-affinita"><div class="due"><label for="segno-a">Il tuo segno<select id="segno-a">{scelte(segno or "Leone")}</select></label><label for="segno-b">L'altra metà<select id="segno-b">{scelte("Leone" if segno == "Acquario" else "Acquario")}</select></label></div><button class="bottone pieno" type="submit">Calcola l'affinità</button></form></div>
<div class="gara" aria-live="polite"><div class="facce"><div id="lato-a"><img id="foto-a" alt="" src="{b}img/leone.webp" width="526" height="470"></div><div id="lato-b"><img id="foto-b" alt="" src="{b}img/acquario.webp" width="526" height="470"></div><div class="voto"><span id="punti"></span><small>/100</small></div></div>
<div class="esito"><h3 id="verdetto"></h3><p id="tipo"></p><div id="barre"></div><p id="porta"></p><p id="lite"></p><p id="consiglio"></p><button class="bottone" id="copia-affinita" type="button">Copia il risultato</button></div></div></div></section>
<section class="fascia asc" id="ascendente"><div class="dentro griglia"><div><h2>Calcola il tuo ascendente</h2><p style="margin-top:16px">Calcolo gratis e preciso: il segno dice chi sei, l'ascendente come entri in una stanza. Bastano data, ora e città di nascita.</p>
<form id="form-asc" novalidate><div class="due"><label for="nascita-data">Data di nascita<input type="date" id="nascita-data" min="1900-01-01"></label><label for="nascita-ora">Ora di nascita<input type="time" id="nascita-ora"></label></div>
<label for="nascita-citta">Città di nascita<input id="nascita-citta" list="elenco-citta" autocomplete="off" placeholder="Per esempio Bologna"></label><datalist id="elenco-citta"></datalist><p id="errore-asc" role="alert" hidden></p><button class="bottone pieno" type="submit">Calcola l'ascendente</button><p class="piccolo">I tuoi dati restano sul tuo dispositivo: il calcolo avviene qui, senza inviare né salvare nulla.</p></form></div>
<div id="esito-asc" aria-live="polite"><img id="asc-foto" alt="" width="526" height="470" hidden><h3 id="asc-nome">Non sai l'ora esatta?</h3><p id="asc-testo">La trovi sull'estratto dell'atto di nascita. La memoria di mamma vale, ma con un margine di errore.</p><p id="asc-dati"></p><p id="asc-confine"></p></div></div></section>
<section class="fascia cielo" id="cielo"><div class="dentro"><h2>Il cielo di oggi</h2><p style="margin-top:14px">Dove si trovano i pianeti a mezzogiorno, ora italiana. È da qui che partono i testi.</p><ul>{"".join(f"<li><span>{p}{' retrogrado' if r else ''}</span><strong>{int(float(x))}° {s}</strong></li>" for p,s,x,r in cielo)}</ul></div></section>
<section class="fascia domande" id="domande"><div class="dentro griglia"><h2>Domande frequenti</h2><div>{"".join(f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for i,(q,a) in enumerate(FAQ))}</div></div></section>
<section class="fascia segui"><div class="dentro"><div><h2>L'oroscopo ti segue</h2><p>I 12 segni ogni mattina su Instagram, pronti da mandare a chi se lo merita.</p></div><a class="bottone pieno" href="https://www.instagram.com/oroscopo.pop/" rel="noopener" data-umami-event="Instagram dal fondo pagina">Segui @oroscopo.pop</a></div></section>
</main>
<footer class="fascia"><div class="dentro"><img src="{b}img/logo.webp" alt="Oroscopop" width="1600" height="542" loading="lazy"><p>Oroscopop è intrattenimento: non sostituisce il parere di medici, avvocati o consulenti. I testi sono scritti con l'intelligenza artificiale.</p>
<div class="link">{leg}<button type="button" data-apri="cookie">Preferenze cookie</button><a href="https://www.instagram.com/oroscopo.pop/" rel="noopener">Instagram</a></div><p>© {g.year} Oroscopop, {TITOLARE}{", P.IVA " + PIVA if PIVA else ""}. Contatti: {MAIL}. Elenco delle città: GeoNames, licenza CC BY 4.0.</p></div></footer>
<dialog id="privacy" aria-labelledby="t-privacy"><div>{PRIVACY}<button class="bottone" type="button" data-chiudi>Chiudi</button></div></dialog>
<dialog id="cookie-info" aria-labelledby="t-cookie"><div>{COOKIE}<button class="bottone" type="button" data-chiudi>Chiudi</button></div></dialog>
<section id="cookie" role="dialog" aria-labelledby="t-ck" hidden><h2 id="t-ck">Cookie: scegli tu</h2><p>Quelli tecnici servono a far funzionare il sito. Statistiche e pubblicità partono solo se dici di sì.</p><fieldset><label><input type="checkbox" checked disabled>Tecnici, sempre attivi</label><label for="ck-stat"><input type="checkbox" id="ck-stat">Statistiche</label><label for="ck-ads"><input type="checkbox" id="ck-ads">Pubblicità</label></fieldset><div class="azioni"><button class="bottone" id="ck-no" type="button">Rifiuta</button><button class="bottone" id="ck-scelte" type="button">Salva le scelte</button><button class="bottone" id="ck-si" type="button">Accetta</button></div></section>
{SCRIPT_STAT}<script src="{b}js/config.js"></script><script src="{b}js/astro.js"></script><script>const COLORI={json.dumps({s:v[1] for s,v in S.items()})},TESTI={json.dumps({s:v[3] for s,v in S.items()})};</script><script src="{b}js/lingua-it.js"></script><script src="{b}js/app.js"></script>
{HOT}</body></html>'''
META = "" if DOM else '<meta name="claude:search" content="Sito dell\'oroscopo quotidiano Oroscopop, con ascendente e affinità di coppia.">\n'
HOT = (QUI/"hot.html").read_text() if (QUI/"hot.html").exists() and not DOM else ""
def edizione_inglese():
    """L'ultima edizione valida in testi/en fino a oggi, con il cielo di quel giorno. Un file sbagliato non ferma il sito."""
    for x in sorted((x for x in (Path(sys.argv[2]).resolve().parent/"en").glob("????-??-??.json") if x.stem <= g.isoformat()), reverse=True):
        try:
            E = json.load(open(x, encoding="utf-8"))["segni"]
            assert all(len(E[s]) == 2 and all(isinstance(y, str) and y.strip() for y in E[s]) for s in S)
        except Exception as err: print(f"Edizione inglese {x.name} scartata: {err!r}"); continue
        c = re.findall(r"^(\w+): (\w+) ([\d.]+)°( retrogrado)?$", subprocess.run([sys.executable, str(TR), x.stem], capture_output=True, text=True, check=True).stdout, re.M); assert len(c) == 10
        return {"giorno": date.fromisoformat(x.stem), "segni": {s: E[s] for s in S}, "cielo": [[p, s, int(float(v)), bool(z)] for p, s, v, z in c]}
EN = edizione_inglese()
shutil.copytree(QUI/"base", OUT, dirs_exist_ok=True)
(OUT/"index.html").write_text(pagina(), encoding="utf-8")
(OUT/"dati").mkdir(exist_ok=True)  # letto dall'app Android
(OUT/"dati"/"oggi.json").write_text(json.dumps({"giorno":g.isoformat(),"data":estesa,"segni":{s:J["segni"][s] for s in S},"cielo":[[p,s,int(float(x)),bool(r)] for p,s,x,r in cielo]},ensure_ascii=False),encoding="utf-8")
if EN: (OUT/"dati"/"oggi-en.json").write_text(json.dumps({**EN,"giorno":EN["giorno"].isoformat()},ensure_ascii=False),encoding="utf-8")  # letto dall'app Android
if EN and DOM:
    for s in (None, *S):
        d = OUT/"en"/(inglese.slug(s) if s else ""); d.mkdir(parents=True, exist_ok=True)
        (d/"index.html").write_text(inglese.pagina(s, EN, DOM, S, "", SCRIPT_STAT, TITOLARE, MAIL, alternative(s)), encoding="utf-8")
    (OUT/"en"/"cookies").mkdir(exist_ok=True); (OUT/"en"/"cookies"/"index.html").write_text(inglese.cookie(), encoding="utf-8")
if DOM:
    for s in S: (OUT/s.lower()).mkdir(exist_ok=True); (OUT/s.lower()/"index.html").write_text(pagina(s), encoding="utf-8")
    for n, d, t in (("Privacy","privacy",PRIVACY),("Informativa cookie","cookie",COOKIE)): (OUT/d).mkdir(exist_ok=True); (OUT/d/"index.html").write_text(legale(n, t), encoding="utf-8")
    (OUT/"privacy-en").mkdir(exist_ok=True); (OUT/"privacy-en"/"index.html").write_text(legale("Privacy policy", PRIVACY_EN).replace('<html lang="it">','<html lang="en">').replace("Privacy policy del sito Oroscopop.","Privacy policy of the Oroscopop app and website.").replace("Torna all'oroscopo","Oroscopop"), encoding="utf-8")
    (OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n")
    (OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{x}</loc><lastmod>{g}</lastmod></url>\n" for x in [DOM+"/"]+[f"{DOM}/{s.lower()}/" for s in S]+([DOM+"/en/"]+[f"{DOM}/en/{inglese.slug(s)}/" for s in S] if EN else [])) + "</urlset>\n")
print("OK:", OUT, f"({len(list(OUT.rglob('*.html')))} pagine)")
