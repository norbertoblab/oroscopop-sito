#!/usr/bin/env python3
"""Transiti astrologici reali del giorno, visti da ogni segno. Uso: transiti.py AAAA-MM-GG"""
import sys, math, json
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
try:
    import ephem
except ImportError:
    sys.exit("Manca ephem: esegui  pip install --break-system-packages ephem")
RM = ZoneInfo("Europe/Rome")
SEGNI = "Ariete Toro Gemelli Cancro Leone Vergine Bilancia Scorpione Sagittario Capricorno Acquario Pesci".split()
PIANETI = dict(Sole="Sun", Luna="Moon", Mercurio="Mercury", Venere="Venus", Marte="Mars", Giove="Jupiter",
               Saturno="Saturn", Urano="Uranus", Nettuno="Neptune", Plutone="Pluto")
GIORNI = "Lunedì Martedì Mercoledì Giovedì Venerdì Sabato Domenica".split()
MESI = "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()
ASPETTI = {0: "congiunzione", 60: "sestile", 90: "quadratura", 120: "trigono", 180: "opposizione"}

def lon(p, t):
    d = ephem.Date(t.astimezone(ZoneInfo("UTC")).replace(tzinfo=None))
    b = getattr(ephem, PIANETI[p])(); b.compute(d, epoch=d)
    return math.degrees(ephem.Ecliptic(b, epoch=d).lon) % 360

def festivo(g):
    a = g.year % 19; b, c = divmod(g.year, 100); d, e = divmod(b, 4); f = (b + 8) // 25
    h = (19 * a + b - d - (b - f + 1) // 3 + 15) % 30; i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    mese, gg = divmod(h + l - 7 * m + 114, 31); pasqua = date(g.year, mese, gg + 1)
    fissi = {(1,1),(1,6),(4,25),(5,1),(6,2),(8,15),(10,4),(11,1),(12,8),(12,25),(12,26)}
    return (g.month, g.day) in fissi or g in (pasqua, pasqua + timedelta(1))

def main():
    g = date.fromisoformat(sys.argv[1])
    t0 = datetime(g.year, g.month, g.day, tzinfo=RM); noon = t0.replace(hour=12)
    fine = t0.replace(hour=23, minute=59)
    pos, note = {}, []
    for p in PIANETI:
        l = lon(p, noon); moto = (lon(p, noon + timedelta(hours=12)) - lon(p, noon - timedelta(hours=12)) + 180) % 360 - 180
        pos[p] = l; a, z = int(lon(p, t0) // 30), int(lon(p, fine) // 30)
        r = " retrogrado" if moto < 0 else ""
        print(f"{p}: {SEGNI[int(l//30)]} {l%30:.1f}°{r}")
        if a != z:
            lo, hi = t0, fine
            while hi - lo > timedelta(minutes=1):
                m = lo + (hi - lo) / 2
                if int(lon(p, m) // 30) == a: lo = m
                else: hi = m
            note.append(f"{p} passa da {SEGNI[a]} a {SEGNI[z]} alle {hi:%H:%M}: nei testi usa la posizione valida per la maggior parte della giornata")
    el = (pos["Luna"] - pos["Sole"]) % 360
    for gr, nome in ((0, "Luna nuova"), (90, "Primo quarto"), (180, "Luna piena"), (270, "Ultimo quarto")):
        if abs((el - gr + 180) % 360 - 180) < 6.5: note.append(f"{nome} (o vicinissima)")
    print("\nASPETTI STRETTI (scarto massimo 4°)")
    k = list(pos)
    for i in range(10):
        for j in range(i + 1, 10):
            d = abs((pos[k[i]] - pos[k[j]] + 180) % 360 - 180)
            for a, n in ASPETTI.items():
                if abs(d - a) <= 4: print(f"- {k[i]} e {k[j]}: {n} (scarto {abs(d-a):.1f}°)")
    if note: print("\nEVENTI\n" + "\n".join("- " + n for n in note))
    print("\nVISTI DA OGNI SEGNO (relazione tra segni)")
    rel = {0: "nel segno", 2: "sestile", 3: "quadratura", 4: "trigono", 6: "opposti"}
    for s, n in enumerate(SEGNI):
        out = {}
        for p, l in pos.items():
            d = (int(l // 30) - s) % 12; d = min(d, 12 - d)
            if d in rel: out.setdefault(rel[d], []).append(p)
        print(f"- {n}: " + "; ".join(f"{r}: {', '.join(out[r])}" for r in rel.values() if r in out))
    ora = 9 if g.weekday() >= 5 or festivo(g) else 7
    print(f"\nDATA PER LE GRAFICHE: {GIORNI[g.weekday()]} {g.day}{'º' if g.day == 1 else ''} {MESI[g.month-1]}")
    print(f"PUBBLICAZIONE (dueAt): {t0.replace(hour=ora).isoformat()}")
    print(f"STORIA (dueAt): {t0.replace(hour=12, minute=30).isoformat()}")
main()
