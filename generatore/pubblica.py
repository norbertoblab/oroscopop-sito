#!/usr/bin/env python3
"""Aggiorna la cartella pubblico/ con l'edizione di oggi (ora italiana), se i testi approvati ci sono."""
import json, shutil, subprocess, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

R = Path(__file__).resolve().parent.parent
oggi = sys.argv[1] if len(sys.argv) > 1 else datetime.now(ZoneInfo("Europe/Rome")).date().isoformat()
dominio = (R / "dominio.txt").read_text().strip()
testi, pub, nuovo = R / "testi" / f"{oggi}.json", R / "pubblico", R / ".nuovo"
if not testi.exists():
    print(f"Nessun testo approvato per {oggi}: il sito resta com'è.")
    sys.exit(0)
json.loads(testi.read_text(encoding="utf-8"))
shutil.rmtree(nuovo, ignore_errors=True)
subprocess.run([sys.executable, str(R / "generatore" / "sito.py"), oggi, str(testi), str(nuovo), "--dominio", f"https://{dominio}"], check=True)
home = (nuovo / "index.html").read_text(encoding="utf-8")
assert f'data-giorno="{oggi}"' in home and len(list(nuovo.rglob("*.html"))) in (16, 30), "Sito incompleto: non pubblico"
shutil.rmtree(pub, ignore_errors=True)
nuovo.rename(pub)
print(f"Pubblicata l'edizione del {oggi}.")
