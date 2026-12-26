// Impostazioni del sito. Finché statistiche e pubblicità sono spente il sito non usa cookie di terzi
// e l'avviso cookie non compare da solo. Mettendone una a true, l'avviso compare al primo accesso.
const SITO = {statistiche: false, pubblicita: false};
// Codice da caricare SOLO dopo il consenso (statistiche e banner pubblicitario).
const DOPO_CONSENSO = {
  statistiche() { /* inserire qui il codice delle statistiche */ },
  pubblicita(spazio) { /* inserire qui il codice del banner; spazio è il riquadro #banner */ }
};
