{
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const slug = n => n.toLowerCase();
const IMG = document.body.dataset.base + "img/";
const mem = {get(k) { try { return JSON.parse(localStorage.getItem("oroscopop-" + k)); } catch { return null; } }, set(k, v) { try { localStorage.setItem("oroscopop-" + k, JSON.stringify(v)); } catch {} }};

/* Statistiche anonime, se attive: mai dati di nascita */
const conta = (nome, dati) => { try { window.umami?.track(nome, dati); } catch {} };

/* Oroscopo: un segno alla volta */
const schede = $$(".scheda"), tasti = $$(".segni a");
function mostra(s, scorri) {
  if (!schede.some(x => x.id === s)) return;
  schede.forEach(x => x.hidden = x.id !== s);
  tasti.forEach(x => x.setAttribute("aria-current", x.dataset.s === s));
  if (scorri && matchMedia("(max-width:899px)").matches) $("#lettura").scrollIntoView({behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth"});
}
const fisso = document.body.dataset.segno, daIndirizzo = () => location.hash.slice(1);
const primo = [daIndirizzo(), fisso, mem.get("segno"), document.body.dataset.apertura].find(s => s && schede.some(x => x.id === s));
mostra(primo);
if (!fisso) tasti.forEach(a => a.addEventListener("click", e => { e.preventDefault(); mem.set("segno", a.dataset.s); conta("Segno letto", {segno: a.dataset.s}); mostra(a.dataset.s, true); }));
addEventListener("hashchange", () => mostra(daIndirizzo(), true));

/* Se la pagina non è di oggi, non dire "oggi" */
const o = new Date(), oggi = [o.getFullYear(), String(o.getMonth() + 1).padStart(2, 0), String(o.getDate()).padStart(2, 0)].join("-");
if (oggi > document.body.dataset.giorno) $("#nota-data").hidden = false;

/* Copia negli appunti */
async function copia(testo, b) {
  const era = b.textContent; conta("Testo copiato");
  try { await navigator.clipboard.writeText(testo); b.textContent = "Copiato"; }
  catch { b.textContent = "Copia non riuscita"; }
  setTimeout(() => b.textContent = era, 1800);
}
$$(".copia-segno").forEach(b => b.addEventListener("click", () => {
  const s = b.closest(".scheda");
  copia(`${s.dataset.nome}, ${document.body.dataset.data}: ${s.querySelector(".testo").textContent}\nOroscopop, su Instagram @oroscopo.pop`, b);
}));

/* Affinità di coppia */
const PORTA = {Ariete:"entusiasmo e zero pazienza",Toro:"la cena e la coperta buona",Gemelli:"tutti gli argomenti, insieme",Cancro:"i ricordi, anche quelli scomodi",Leone:"lo spettacolo, e aspetta l'applauso",Vergine:"la lista e il piano B",Bilancia:"buon gusto e dodici dubbi",Scorpione:"intensità e una memoria di ferro",Sagittario:"i biglietti, solo andata",Capricorno:"il calendario e la puntualità",Acquario:"un'idea strana che poi funziona",Pesci:"la poesia, e perde le chiavi"};
const LITE = {Ariete:"ha deciso per tutti, due minuti fa",Toro:"non si sposta dal divano",Gemelli:"ha già raccontato tutto a tutti",Cancro:"dice «niente», e non è niente",Leone:"si aspettava più entusiasmo",Vergine:"ha rifatto la lavastoviglie",Bilancia:"non ha ancora scelto il ristorante",Scorpione:"sapeva già la risposta",Sagittario:"ha detto la verità, tutta",Capricorno:"ha portato l'agenda in vacanza",Acquario:"è sparito per pensare",Pesci:"ha capito un altro giorno"};
const BASE = [78, 58, 82, 52, 91, 55, 74]; // distanza tra i segni: stesso, vicino, sestile, quadratura, trigono, quinconce, opposto
const TIPO = ["Stesso segno: vi capite al volo, anche quando avete torto.","Segni vicini di casa: stessa scala, abitudini diverse.","Segni in sestile: amici prima, complici poi.","Segni in quadratura: scintille, nel bene e nel male.","Segni in trigono: stesso elemento, stessa playlist.","Segni in quinconce: due lingue diverse, ottimo motivo per ascoltarsi.","Segni opposti: vi attraete, e ogni tanto vi tamponate."];
const CONSIGLIO = ["Uno guida, l'altro mette la musica. Poi si cambia.","Fissate una serata a testa: decide chi non ha deciso l'ultima volta.","Continuate a farvi ridere: è già metà del lavoro.","Litigate a stomaco pieno. Sempre.","Uscite dalla comodità: provate un posto nuovo ogni mese.","Prima di rispondere, ripetete quello che avete capito.","Prendete dall'altro ciò che vi manca, non solo i vestiti."];
const VERDETTO = p => p >= 90 ? "Le famiglie possono conoscersi" : p >= 80 ? "Qui c'è sintonia" : p >= 70 ? "Si può fare, e anche bene" : p >= 60 ? "Serve una trattativa" : p >= 52 ? "Coraggio, ne vale la pena" : "Amore da stunt, casco consigliato";
const VOCI = ["Passione", "Chiacchiere", "Divano", "Vacanze insieme"];
const caso = (t, n) => { let h = 2166136261; for (const c of t) h = Math.imul(h ^ c.charCodeAt(0), 16777619); h ^= h >>> 13; return (h >>> 0) % n; };
function affinita(a, b) {
  const [x, y] = [a, b].sort((p, q) => NOMI.indexOf(p) - NOMI.indexOf(q)), d0 = Math.abs(NOMI.indexOf(x) - NOMI.indexOf(y)), d = Math.min(d0, 12 - d0), k = x + y;
  const p = BASE[d] + caso(k, 13) - 6;
  return {d, p, voci: VOCI.map(v => [v, Math.max(21, Math.min(99, p + caso(k + v, 41) - 20))]), lite: [x, y][caso(k + "lite", 2)]};
}
function calcolaAffinita() {
  const a = $("#segno-a").value, b = $("#segno-b").value, r = affinita(a, b);
  $("#foto-a").src = IMG + slug(a) + ".webp"; $("#foto-b").src = IMG + slug(b) + ".webp";
  $("#foto-a").alt = a; $("#foto-b").alt = b;
  $("#lato-a").style.background = COLORI[a]; $("#lato-b").style.background = COLORI[b];
  $("#punti").textContent = r.p; $("#verdetto").textContent = VERDETTO(r.p);
  $("#tipo").textContent = TIPO[r.d];
  $("#porta").textContent = a === b ? `Qui arriva in doppia dose: ${PORTA[a]}.` : `${a} porta ${PORTA[a]}. ${b} porta ${PORTA[b]}.`;
  $("#lite").textContent = `Prima lite prevista: ${r.lite} ${LITE[r.lite]}.`;
  $("#consiglio").textContent = "Il consiglio: " + CONSIGLIO[r.d][0].toLowerCase() + CONSIGLIO[r.d].slice(1);
  $("#barre").innerHTML = r.voci.map(([v, n]) => `<div><span>${v}</span><i><b style="width:${n}%"></b></i><strong>${n}</strong></div>`).join("");
}
$("#form-affinita").addEventListener("submit", e => { e.preventDefault(); calcolaAffinita(); conta("Affinità calcolata", {coppia: $("#segno-a").value + " e " + $("#segno-b").value}); });
$("#segno-a").addEventListener("change", calcolaAffinita); $("#segno-b").addEventListener("change", calcolaAffinita);
$("#copia-affinita").addEventListener("click", e => copia(`${$("#segno-a").value} e ${$("#segno-b").value}: ${$("#punti").textContent}/100. ${$("#verdetto").textContent}.\nCalcolato da Oroscopop, su Instagram @oroscopo.pop`, e.target));
$$(".prova-affinita").forEach(b => b.addEventListener("click", () => { $("#segno-a").value = b.dataset.nome; calcolaAffinita(); $("#affinita").scrollIntoView({behavior: "smooth"}); }));
calcolaAffinita();

/* Ascendente */
const ASC = {Ariete:"Entri in una stanza come se fossi già in ritardo. La prima impressione è energia pura.",Toro:"Trasmetti calma. Poi qualcuno tocca il tuo piatto e scopre l'altro lato.",Gemelli:"Attacchi discorso anche con il navigatore. E quello ti risponde.",Cancro:"Sembri a distanza di sicurezza, poi offri da mangiare a tutti.",Leone:"Non entri: appari. Le luci si accendono da sole.",Vergine:"Noti il quadro storto prima della persona che ti saluta.",Bilancia:"Metti tutti a loro agio, tranne chi ti chiede dove andare a cena.",Scorpione:"Parli poco, guardi molto. Gli altri confessano senza che tu chieda.",Sagittario:"Ti presenti con una battuta e un programma per il weekend.",Capricorno:"Sembri avere un piano. Di solito ce l'hai, con allegati.",Acquario:"Fai la domanda che nessuno si aspettava, e la serata svolta.",Pesci:"Hai l'aria di chi pensa ad altro. Spesso è vero, ed è un bel posto."};
let citta = null;
const semplice = t => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’`]/g, "'").trim().toLowerCase();
const carica = () => citta ??= fetch(document.body.dataset.base + "js/citta.json").then(r => { if (!r.ok) throw 0; return r.json(); }).catch(e => { citta = null; throw e; });
/* L'elenco è lungo: si carica quando serve e si suggeriscono solo i primi risultati */
$("#nascita-citta").addEventListener("focus", () => carica().catch(() => {}));
$("#nascita-citta").addEventListener("input", async e => {
  const q = semplice(e.target.value); if (q.length < 2) return $("#elenco-citta").replaceChildren();
  let l; try { l = await carica(); } catch { return; }
  if (q !== semplice(e.target.value)) return;
  $("#elenco-citta").replaceChildren(...l.filter(c => semplice(c[0]).startsWith(q)).sort((a, b) => a[0].length - b[0].length).slice(0, 12).map(c => { const o = document.createElement("option"); o.value = c[0]; return o; }));
});
const errore = t => { $("#errore-asc").textContent = t; $("#errore-asc").hidden = !t; };
$("#form-asc").addEventListener("submit", async e => {
  e.preventDefault(); errore("");
  const data = $("#nascita-data").value, ora = $("#nascita-ora").value, nome = $("#nascita-citta").value;
  if (!data) return errore("Inserisci la data di nascita completa.");
  if (!ora) return errore("Serve l'ora di nascita: l'ascendente cambia circa ogni due ore. La trovi sull'estratto dell'atto di nascita.");
  let l; try { l = await carica(); } catch { return errore("L'elenco delle città non si è caricato. Ricarica la pagina e riprova."); }
  const q = semplice(nome), c = q && (l.find(x => semplice(x[0]) === q) || (p => p.length === 1 ? p[0] : null)(l.filter(x => semplice(x[0]).startsWith(q))));
  if (!c) return errore(q ? "Scegli la città dai suggerimenti. Se non c'è, usa quella più vicina: il risultato cambia pochissimo." : "Scegli la città di nascita.");
  const t = istante(data, ora, c[3] || "Europe/Rome");
  if (t > Date.now()) return errore("Questa data è nel futuro. Controlla l'anno.");
  const g = ascendente(t, c[1], c[2]), a = NOMI[Math.floor(g / 30)], s = NOMI[Math.floor(sole(t) / 30)];
  const vicini = [-10, 10].map(m => NOMI[Math.floor(ascendente(t + m * 60000, c[1], c[2]) / 30)]).find(x => x !== a);
  $("#nascita-citta").value = c[0]; conta("Ascendente calcolato");
  $("#esito-asc").style.background = COLORI[a]; $("#esito-asc").style.color = TESTI[a];
  $("#asc-foto").src = IMG + slug(a) + ".webp"; $("#asc-foto").alt = a; $("#asc-foto").hidden = false;
  $("#asc-nome").textContent = "Ascendente " + a;
  $("#asc-testo").textContent = ASC[a];
  $("#asc-dati").textContent = `Segno solare ${s}, ascendente a ${Math.floor(g % 30)}° ${a}. Calcolato per ${c[0]}.`;
  $("#asc-confine").textContent = vicini ? `Sei vicino al confine con ${vicini}: bastano dieci minuti di differenza. Controlla l'ora esatta.` : "";
  $("#esito-asc").scrollIntoView({behavior: "smooth", block: "nearest"});
});

/* Finestre e consenso cookie */
$$("[data-apri]").forEach(b => b.addEventListener("click", () => b.dataset.apri === "cookie" ? avviso(true) : document.getElementById(b.dataset.apri).showModal()));
$$("dialog").forEach(d => d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-chiudi]")) d.close(); }));
const box = $("#cookie"), scelta = mem.get("consenso"), SEI_MESI = 15552000000;
function attiva(c) { if (SITO.statistiche && c.statistiche) DOPO_CONSENSO.statistiche(); if (SITO.pubblicita && c.pubblicita) DOPO_CONSENSO.pubblicita($("#banner")); }
function avviso(si) { const c = mem.get("consenso") || {}; $("#ck-stat").checked = !!c.statistiche; $("#ck-ads").checked = !!c.pubblicita; box.hidden = !si; if (si) box.querySelector("button").focus({preventScroll: true}); }
function salva(statistiche, pubblicita) { const prima = mem.get("consenso"), c = {statistiche, pubblicita, quando: Date.now()}; mem.set("consenso", c); box.hidden = true; if (prima && (prima.statistiche > statistiche || prima.pubblicita > pubblicita) && (SITO.statistiche || SITO.pubblicita)) location.reload(); else attiva(c); }
$("#ck-no").addEventListener("click", () => salva(false, false));
$("#ck-si").addEventListener("click", () => salva(true, true));
$("#ck-scelte").addEventListener("click", () => salva($("#ck-stat").checked, $("#ck-ads").checked));
if (scelta && Date.now() - scelta.quando < SEI_MESI) attiva(scelta);
else if (SITO.statistiche || SITO.pubblicita) avviso(true);
}
