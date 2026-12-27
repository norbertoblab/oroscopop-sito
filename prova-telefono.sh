#!/bin/bash
# Installa l'app sul telefono virtuale, la apre e fotografa le schermate
F=fuori; S() { adb exec-out screencap -p > $F/tel-$1.png; }
adb shell settings put global window_animation_scale 0
adb shell settings put global hide_error_dialogs 1
sleep 25
adb shell setprop persist.sys.timezone Europe/Rome
adb install -r /tmp/prova.apk
adb logcat -c
adb shell am start -W -n it.loroscopop.app/.MainActivity | tee $F/avvio.txt
sleep 12; S 1
tocca1() { adb shell uiautomator dump /sdcard/u.xml >/dev/null 2>&1; adb pull -q /sdcard/u.xml u.xml >/dev/null 2>&1
  P=$(python3 - "$1" <<'P'
import re,sys
t=open("u.xml",encoding="utf-8").read(); r=''
for m in re.finditer(r'<node [^>]*>',t):
    n=m[0]; x=re.search(r'text="([^"]*)"',n)[1].strip(); d=re.search(r'content-desc="([^"]*)"',n)[1].strip()
    if sys.argv[1] in (x,d):
        a=list(map(int,re.findall(r'\d+',re.search(r'bounds="([^"]*)"',n)[1]))); r=f'{(a[0]+a[2])//2} {(a[1]+a[3])//2}'
print(r)
P
); [ -n "$P" ]; }
tocca() { for n in 1 2 3 4; do tocca1 "$1" && break; sleep 4; done; echo "tocco $1: $P" >> $F/avvio.txt; [ -n "$P" ] && adb shell input tap $P || cp u.xml "$F/manca-$1.xml"; sleep 3; }
tocca Leo; sleep 5; S 2
tocca Match; S 3
tocca Rising; S 4
tocca Settings; S 5
tocca "Daily reminder"; S 6
tocca Allow; sleep 2; S 7
adb shell dumpsys alarm | grep -B1 -A6 "it.loroscopop.app" | head -40 > $F/sveglia.txt
adb shell date >> $F/sveglia.txt
adb shell input keyevent 4; sleep 2; S 8
adb shell svc wifi disable; adb shell svc data disable; adb shell am force-stop it.loroscopop.app; adb shell am start -W -n it.loroscopop.app/.MainActivity; sleep 7; S 9
adb logcat -d | grep -E "Capacitor|AndroidRuntime.*(FATAL|Exception)|chromium.*(ERROR|Uncaught)" | tail -80 > $F/registro.txt
adb shell svc wifi enable; adb shell svc data enable; sleep 12
adb uninstall it.loroscopop.app; adb install -r /tmp/intera.apk; adb logcat -c
adb shell am start -W -n it.loroscopop.app/.MainActivity; sleep 12; tocca Leo; sleep 6; S intera
adb logcat -d | grep -E "Capacitor" | tail -40 > $F/registro-intera.txt
exit 0
