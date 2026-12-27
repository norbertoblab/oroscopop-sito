(() => {
"use strict";
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const P = window.NATIVO || {}, NATIVA = !!P.nativa;
const DATI = "https://loroscopop.it/dati/oggi.json", SITO = "https://loroscopop.it/";
const mem = {get(k, d = null) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} }};
const img = s => `img/${s.toLowerCase()}.webp`;
const crea = (t, p = {}, ...f) => { const n = Object.assign(document.createElement(t), p); n.append(...f); return n; };
// "oggi" è sempre quello italiano, come le edizioni
const oggiIT = () => new Intl.DateTimeFormat("en-CA", {timeZone: "Europe/Rome"}).format(new Date());

let qui = "oggi", ed = null, mio = mem.get("segno"), aperto = mio;
if (!SEGNI[mio]) mio = aperto = null;

/* Avvisi e condivisione */
let tAvviso;
function avvisa(t) { const a = $("#avviso"); a.textContent = t; a.hidden = false; clearTimeout(tAvviso); tAvviso = setTimeout(() => a.hidden = true, 2600); }
async function manda(testo) {
  try {
    if (P.Share && NATIVA) await P.Share.share({text: testo, dialogTitle: "Manda a chi se lo merita"});
    else if (navigator.share) await navigator.share({text: testo});
    else { await navigator.clipboard.writeText(testo); avvisa("Testo copiato"); }
  } catch (e) { if (!/cancel|abort/i.test(String(e?.message || e))) avvisa("Condivisione non riuscita. Riprova."); }
}

/* Edizione del giorno: prima quella in memoria, poi quella nuova dal sito */
const valida = d => d && /^\d{4}-\d\d-\d\d$/.test(d.giorno) && typeof d.data === "string" && NOMI.every(s => Array.isArray(d.segni?.[s]) && d.segni[s].length === 2 && d.segni[s].every(x => typeof x === "string")) && Array.isArray(d.cielo);
async function scarica() {
  const url = DATI + "?g=" + oggiIT();
  if (NATIVA && P.CapacitorHttp) { const r = await P.CapacitorHttp.get({url, connectTimeout: 12000, readTimeout: 12000}); if (r.status !== 200) throw 0; return typeof r.data === "string" ? JSON.parse(r.data) : r.data; }
  const r = await fetch(url, {cache: "no-store"}); if (!r.ok) throw 0; return r.json();
}
let inCorso = false, fallito = false;
async function aggiorna(forza) {
  if (inCorso || (!forza && ed?.giorno === oggiIT())) return;
  inCorso = true;
  try { const d = await scarica(); if (!valida(d)) throw 0; fallito = false; if (!ed || d.giorno >= ed.giorno) { ed = d; mem.set("edizione", d); } }
  catch { fallito = true; }
  inCorso = false; disegna();
}

/* Oggi */
function barre() { if (!NATIVA) return; const chiaro = qui === "oggi" && $("#benvenuto").hidden && scrollY < 40 && SEGNI[aperto || "Ariete"].testo === "#FFF6E6"; P.SystemBars.setStyle({style: chiaro ? "DARK" : "LIGHT", bar: "StatusBar"}).catch(() => {}); }
function disegna() {
  if (!ed) return;
  const s = aperto || "Ariete", v = SEGNI[s], [testo, transito] = ed.segni[s], c = $("#scheda");
  c.style.cssText = `background:${v.fondo};color:${v.testo};--acc:${v.acc};--txt:${v.testo};--bg:${v.fondo}`;
  const vecchia = ed.giorno !== oggiIT();
  c.replaceChildren(
    crea("div", {className: "cima"}, crea("span", {textContent: ed.data}), crea("span", {textContent: v.date})),
    ...(vecchia ? [crea("p", {className: "nota", textContent: fallito ? "Questa è l'ultima edizione salvata. Controlla la connessione." : "Questa è l'ultima edizione uscita: la nuova arriva tra poco."})] : []),
    crea("img", {src: img(s), alt: ""}), crea("h1", {textContent: s}), crea("p", {className: "testo", textContent: testo}), crea("p", {className: "transito", textContent: transito}),
    crea("div", {className: "azioni"},
      crea("button", {className: "bottone pieno", type: "button", textContent: "Manda", onclick: () => manda(`${s}, ${ed.data[0].toLowerCase() + ed.data.slice(1)}: ${testo}\n\nOroscopop, ${SITO}`)}),
      ...(vecchia && fallito ? [crea("button", {className: "bottone", type: "button", textContent: "Riprova", onclick: () => aggiorna(true)})] : s !== mio ? [crea("button", {className: "bottone", type: "button", textContent: "Torna al mio segno", onclick: () => apri(mio)})] : [crea("button", {className: "bottone", type: "button", textContent: "Affinità di coppia", onclick: () => { $("#segno-a").value = s; affinitaOra(); vista("affinita"); }})])));
  $$("#tutti button").forEach(b => b.setAttribute("aria-pressed", b.dataset.s === s));
  const nome = v.nome[0].toUpperCase() + v.nome.slice(1);
  $("#carattere").replaceChildren(crea("h2", {textContent: `${nome}: carattere e amore`}), crea("p", {textContent: v.carattere}), crea("p", {textContent: v.amore}),
    crea("dl", {}, ...[["Elemento", v.elemento], ["Qualità", v.qualita], ["Pianeta", v.pianeta]].map(([a, b]) => crea("div", {}, crea("dt", {textContent: a}), crea("dd", {textContent: b})))));
  $("#pianeti").replaceChildren(...ed.cielo.map(([p, seg, g, r]) => crea("li", {}, crea("span", {textContent: p + (r ? " retrogrado" : "")}), crea("strong", {textContent: `${g}° ${seg}`}))));
  barre();
}
function apri(s) { aperto = s; disegna(); scrollTo(0, 0); }
function griglia(dove, fai) { $(dove).replaceChildren(...NOMI.map(s => { const b = crea("button", {type: "button", onclick: () => fai(s)}, crea("img", {src: img(s), alt: ""}), s); b.dataset.s = s; b.style.cssText = `background:${SEGNI[s].fondo};color:${SEGNI[s].testo}`; return b; })); }
function scegliMio(s) { mio = aperto = s; mem.set("segno", s); $("#mio-segno").value = s; $("#segno-a").value = s; if ($("#segno-b").value === s) $("#segno-b").value = NOMI[(NOMI.indexOf(s) + 4) % 12]; affinitaOra(); disegna(); }

/* Sezioni */
function vista(v) { qui = v; $$(".vista").forEach(x => x.hidden = x.id !== v); $$("#barra button").forEach(b => b.dataset.vista === v ? b.setAttribute("aria-current", "page") : b.removeAttribute("aria-current")); scrollTo(0, 0); barre(); }
let eraSu = true; addEventListener("scroll", () => { const su = scrollY < 40; if (su !== eraSu) { eraSu = su; barre(); } }, {passive: true});
$$("#barra button").forEach(b => b.addEventListener("click", () => { if (b.dataset.vista === "oggi" && qui === "oggi" && mio) apri(mio); vista(b.dataset.vista); }));

/* Affinità */
let testoAff = "";
function affinitaOra() {
  const a = $("#segno-a").value, b = $("#segno-b").value, r = affinita(a, b);
  for (const [l, s] of [["a", a], ["b", b]]) { $("#foto-" + l).src = img(s); $("#foto-" + l).alt = s; $("#lato-" + l).style.background = SEGNI[s].fondo; }
  $("#punti").textContent = r.p; $("#verdetto").textContent = VERDETTO(r.p); $("#tipo").textContent = TIPO[r.d];
  $("#porta").textContent = a === b ? `Qui arriva in doppia dose: ${PORTA[a]}.` : `${a} porta ${PORTA[a]}. ${b} porta ${PORTA[b]}.`;
  $("#lite").textContent = `Prima lite prevista: ${r.lite} ${LITE[r.lite]}.`;
  $("#consiglio").textContent = "Il consiglio: " + CONSIGLIO[r.d][0].toLowerCase() + CONSIGLIO[r.d].slice(1);
  $("#barre").replaceChildren(...r.voci.map(([v, n]) => { const b = crea("b"); b.style.width = n + "%"; return crea("div", {}, crea("span", {textContent: v}), crea("i", {}, b), crea("strong", {textContent: n})); }));
  testoAff = `${a} e ${b}: ${r.p}/100. ${VERDETTO(r.p)}.\n\nCalcolato da Oroscopop, ${SITO}`;
}
$("#manda-affinita").addEventListener("click", () => manda(testoAff));

/* Ascendente: tutto sul telefono */
let citta = null, testoAsc = "";
const carica = () => citta ??= fetch("js/citta.json").then(r => r.json()).catch(e => { citta = null; throw e; });
const campo = $("#nascita-citta"), sug = $("#suggerimenti");
campo.addEventListener("focus", () => carica().catch(() => {}));
campo.addEventListener("input", async () => {
  const q = semplice(campo.value); if (q.length < 2) { sug.hidden = true; return; }
  let l; try { l = await carica(); } catch { return; }
  if (q !== semplice(campo.value)) return;
  const t = l.filter(c => semplice(c[0]).startsWith(q)).sort((a, b) => a[0].length - b[0].length).slice(0, 5);
  sug.replaceChildren(...t.map(c => crea("button", {type: "button", textContent: c[0], onclick: () => { campo.value = c[0]; sug.hidden = true; campo.blur(); }}))); sug.hidden = !t.length;
});
const errore = t => { $("#errore-asc").textContent = t; $("#errore-asc").hidden = !t; };
$("#form-asc").addEventListener("submit", async e => {
  e.preventDefault(); errore(""); sug.hidden = true; campo.blur();
  const data = $("#nascita-data").value, ora = $("#nascita-ora").value;
  if (!data) return errore("Inserisci la data di nascita completa.");
  if (!ora) return errore("Serve l'ora di nascita: l'ascendente cambia circa ogni due ore. La trovi sull'estratto dell'atto di nascita.");
  let l; try { l = await carica(); } catch { return errore("L'elenco delle città non si è caricato. Riprova."); }
  const q = semplice(campo.value), c = q && (l.find(x => semplice(x[0]) === q) || (p => p.length === 1 ? p[0] : null)(l.filter(x => semplice(x[0]).startsWith(q))));
  if (!c) return errore(q ? "Scegli la città dai suggerimenti. Se non c'è, usa quella più vicina: il risultato cambia pochissimo." : "Scegli la città di nascita.");
  const t = istante(data, ora, c[3] || "Europe/Rome");
  if (t > Date.now()) return errore("Questa data è nel futuro. Controlla l'anno.");
  const g = ascendente(t, c[1], c[2]), a = NOMI[Math.floor(g / 30)], s = NOMI[Math.floor(sole(t) / 30)];
  const vicino = [-10, 10].map(m => NOMI[Math.floor(ascendente(t + m * 60000, c[1], c[2]) / 30)]).find(x => x !== a);
  const r = $("#esito-asc"); r.style.background = SEGNI[a].fondo; r.style.color = SEGNI[a].testo; r.hidden = false;
  $("#asc-foto").src = img(a); $("#asc-nome").textContent = "Ascendente " + a; $("#asc-testo").textContent = ASC[a];
  $("#asc-dati").textContent = `Segno solare ${s}, ascendente a ${Math.floor(g % 30)}° ${a}. Calcolato per ${c[0]}.`;
  $("#asc-confine").textContent = vicino ? `Il confine con ${vicino} è vicino: bastano dieci minuti di differenza. Controlla l'ora esatta.` : ""; $("#asc-confine").hidden = !vicino;
  testoAsc = `Segno ${s}, ascendente ${a}. ${ASC[a]}\n\nCalcolato da Oroscopop, ${SITO}`;
  r.scrollIntoView({behavior: "smooth", block: "nearest"});
});
$("#manda-asc").addEventListener("click", () => manda(testoAsc));

/* Promemoria: notifica creata dal telefono, solo se richiesta */
const N = P.LocalNotifications, prom = mem.get("promemoria", {attivo: false, ora: "08:00"});
const nota = t => { $("#nota-prom").textContent = t; $("#nota-prom").hidden = !t; };
function mostraProm() { $("#promemoria").setAttribute("aria-checked", prom.attivo); $("#riga-ora").hidden = !prom.attivo; $("#ora-promemoria").value = prom.ora; }
async function programma() {
  await N.cancel({notifications: [{id: 1}]}); if (!prom.attivo) return;
  const [hour, minute] = prom.ora.split(":").map(Number);
  await N.schedule({notifications: [{id: 1, channelId: "oroscopo", title: "Le stelle hanno fatto la spia", body: "L'oroscopo di oggi è pronto. Vai a vedere cosa dicono del tuo segno.", isExactNotification: false, schedule: {on: {hour, minute}}, smallIcon: "ic_notifica", iconColor: "#D6006E"}]});
}
$("#promemoria").addEventListener("click", async () => {
  nota("");
  if (!N || !NATIVA) return nota("Il promemoria funziona nell'app installata sul telefono.");
  try {
    if (!prom.attivo) {
      let p = await N.checkPermissions(); if (p.display !== "granted") p = await N.requestPermissions();
      if (p.display !== "granted") return nota("Le notifiche sono bloccate. Attivale per Oroscopop nelle impostazioni del telefono, poi riprova.");
      await N.createChannel({id: "oroscopo", name: "Promemoria quotidiano", importance: 3});
    }
    prom.attivo = !prom.attivo; await programma(); mem.set("promemoria", prom); mostraProm();
  } catch { prom.attivo = false; mostraProm(); nota("Il promemoria non si è attivato. Riprova."); }
});
$("#ora-promemoria").addEventListener("change", async e => { if (!e.target.value) return; prom.ora = e.target.value; mem.set("promemoria", prom); try { await programma(); avvisa(`Promemoria alle ${prom.ora}`); } catch { nota("L'orario non è stato salvato. Riprova."); } });

/* Avvio */
for (const s of ["#segno-a", "#segno-b", "#mio-segno"]) $(s).replaceChildren(...NOMI.map(n => new Option(n, n)));
$("#segno-a").value = mio || "Leone"; $("#segno-b").value = NOMI[(NOMI.indexOf(mio || "Leone") + 4) % 12]; if (mio) $("#mio-segno").value = mio;
["#segno-a", "#segno-b"].forEach(s => $(s).addEventListener("change", affinitaOra)); $("#mio-segno").addEventListener("change", e => { scegliMio(e.target.value); avvisa("Segno salvato"); });
griglia("#tutti", apri); griglia("#scelta-iniziale", s => { $("#benvenuto").hidden = true; scegliMio(s); vista("oggi"); });
affinitaOra(); mostraProm(); vista("oggi"); $("#benvenuto").hidden = !!mio;
P.App?.addListener?.("backButton", () => { if (qui !== "oggi") vista("oggi"); else if (mio && aperto !== mio) apri(mio); else P.App.exitApp(); });
P.App?.getInfo?.().then(i => $("#versione").textContent = i.version).catch(() => {});
P.LocalNotifications?.addListener?.("localNotificationActionPerformed", () => { vista("oggi"); if (mio) apri(mio); });
document.addEventListener("visibilitychange", () => { if (!document.hidden) { disegna(); aggiorna(); } });
(async () => {
  const salvata = mem.get("edizione"), base = await fetch("js/edizione.json").then(r => r.json()).catch(() => null);
  ed = [salvata, base].filter(valida).sort((a, b) => b.giorno.localeCompare(a.giorno))[0] || null;
  disegna(); aggiorna();
})();
})();
