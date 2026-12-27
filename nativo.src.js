import {Capacitor, CapacitorHttp, SystemBars} from "@capacitor/core";
import {App} from "@capacitor/app";
import {Share} from "@capacitor/share";
import {LocalNotifications} from "@capacitor/local-notifications";
window.NATIVO = {nativa: Capacitor.isNativePlatform(), CapacitorHttp, SystemBars, App, Share, LocalNotifications};
