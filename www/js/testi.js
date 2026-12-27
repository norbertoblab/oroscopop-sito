// Match score: same formula as the website
const BASE = [78, 58, 82, 52, 91, 55, 74];
const VOCI = ["Passione", "Chiacchiere", "Divano", "Vacanze insieme"]; // seeds only, never shown
const caso = (t, n) => { let h = 2166136261; for (const c of t) h = Math.imul(h ^ c.charCodeAt(0), 16777619); h ^= h >>> 13; return (h >>> 0) % n; };
function affinita(a, b) {
  const [x, y] = [a, b].sort((p, q) => NOMI.indexOf(p) - NOMI.indexOf(q)), d0 = Math.abs(NOMI.indexOf(x) - NOMI.indexOf(y)), d = Math.min(d0, 12 - d0), k = x + y;
  const p = BASE[d] + caso(k, 13) - 6;
  return {d, p, voci: VOCI.map(v => [v, Math.max(21, Math.min(99, p + caso(k + v, 41) - 20))]), lite: [x, y][caso(k + "lite", 2)]};
}
const semplice = t => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’`]/g, "'").trim().toLowerCase();
