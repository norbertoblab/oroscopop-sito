# Oroscopop per Android

App in inglese di loroscopop.it (Capacitor). Ogni giorno legge `https://loroscopop.it/dati/oggi-en.json`, quindi i testi cambiano da soli senza aggiornare l'app.

- `www/`: l'app. `android/`: progetto Android. `grafica/`: icona e immagini dello store.
- A ogni modifica GitHub costruisce i pacchetti **non firmati** nel ramo `app-build`. La firma avviene fuori da qui: la chiave non va mai caricata in questo repository.
- Per una nuova versione: aumentare `versionCode` e `versionName` in `android/app/build.gradle`.
