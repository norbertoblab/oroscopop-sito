# Oroscopop

Sito dell'oroscopo quotidiano di Oroscopop.

- `testi/AAAA-MM-GG.json`: i testi approvati di ogni giorno
- `generatore/`: crea le pagine dai testi
- `pubblico/`: il sito finito, l'unica cartella che va online

Ogni notte, dopo mezzanotte, il sito passa all'edizione del giorno. Se i testi non sono stati approvati, resta l'ultima edizione.

L'email di contatto non sta nel codice: si imposta in Settings > Secrets and variables > Actions > Variables, con il nome `CONTATTO_EMAIL`. Senza, il sito non si aggiorna.
