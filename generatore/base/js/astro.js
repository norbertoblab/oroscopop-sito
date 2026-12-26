// Calcolo dell'ascendente e del segno solare. Tutto avviene nel browser di chi visita.
const NOMI = ["Ariete","Toro","Gemelli","Cancro","Leone","Vergine","Bilancia","Scorpione","Sagittario","Capricorno","Acquario","Pesci"];
const rad = Math.PI / 180, giro = x => ((x % 360) + 360) % 360;

// Ora locale di una città (con ora legale storica) -> istante in millisecondi UTC
function istante(data, ora, zona) {
  const [a, m, g] = data.split("-").map(Number), [h, mi] = ora.split(":").map(Number);
  const voluto = Date.UTC(a, m - 1, g, h, mi);
  const f = new Intl.DateTimeFormat("en-GB", {timeZone: zona, hourCycle: "h23", year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric", second: "numeric"});
  const locale = t => { const p = Object.fromEntries(f.formatToParts(new Date(t)).map(x => [x.type, +x.value])); return Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute, p.second); };
  let t = voluto;
  for (let i = 0; i < 3; i++) t += voluto - locale(t);
  return t;
}
function ascendente(t, lat, lon) {
  const jd = t / 86400000 + 2440587.5, T = (jd - 2451545) / 36525;
  const e = (23.439291 - 0.0130042 * T) * rad;
  const s = giro(280.46061837 + 360.98564736629 * (jd - 2451545) + 0.000387933 * T * T + lon) * rad;
  return giro(Math.atan2(Math.cos(s), -(Math.sin(s) * Math.cos(e) + Math.tan(lat * rad) * Math.sin(e))) / rad);
}
function sole(t) {
  const T = (t / 86400000 + 2440587.5 - 2451545) / 36525, M = (357.52911 + 35999.05029 * T - 0.0001537 * T * T) * rad;
  const C = (1.914602 - 0.004817 * T) * Math.sin(M) + 0.019993 * Math.sin(2 * M) + 0.000289 * Math.sin(3 * M);
  return giro(280.46646 + 36000.76983 * T + 0.0003032 * T * T + C - 0.00569 - 0.00478 * Math.sin((125.04 - 1934.136 * T) * rad));
}
if (typeof module !== "undefined") module.exports = {istante, ascendente, sole, NOMI};
