# 🚀 ProxyMaster: Fast Proxy Cleaner & Config Updater

`ProxyMaster` ist ein effizientes Python-Tool, um lange Listen von Proxies zu testen und die funktionierenden Proxies automatisch in System-Konfigurationsdateien (wie `proxychains4.conf`) zu integrieren.

## ✨ Features
- **High-Speed Testing:** Nutzt `ThreadPoolExecutor` für parallele Anfragen.
- **Fortschrittsanzeige:** Integrierte `tqdm` Progress-Bar.
- **Konfigurations-Updater:** Ersetzt alte Proxy-Einträge in bestehenden Config-Dateien automatisch.
- **Flexibel:** Alle Parameter (Timeout, Threads, URL, Dateien) sind über die Kommandozeile anpassbar.

## 🛠️ Installation

1. **Repository klonen:**
   ```bash
   git clone https://github.com/xc111cd/proxy_checker
   cd proxy_checker

   Abhängigkeiten installieren:
Stelle sicher, dass du Python 3 installiert hast.
bash

pip install -r requirements.txt
🚀 Anwendung
1. Proxies testen und reinigen
Erstelle eine Datei namens proxies.txt mit deinen Proxies (Format: IP:Port oder http://IP:Port).


# Standard-Check (nutzt proxies.txt -> clean_proxies.txt)
python proxy_cleaner.py

# Custom-Check mit mehr Speed (100 Threads) und anderem Timeout
python proxy_cleaner.py -i meine_liste.txt -o saubere.txt -w 100 -t 5
2. System-Konfiguration aktualisieren
Um die sauberen Proxies direkt in deine proxychains4.conf zu schreiben:


# Standardmäßig /etc/proxychains4.conf (Benötigt ggf. sudo)
sudo python update_config.py -i clean_proxies.txt

# Mit einer benutzerdefinierten Config-Datei
python update_config.py -c meine_config.conf -i clean_proxies.txt
📊 Beispiel-Output


🚀 Starte Check für 500 Proxies (URL: https://www.google.com)...
Fortschritt: 100%|██████████| 500/500 [00:12<00:00, 40.20 prox/s, OK: 45, Fehler: 5]

--- ABSCHLUSS-REPORT ---
Dauer: 12.45s
Gefundene Proxies: 45
Fehler-Details: {'Timeout': 3, 'ConnectionError': 2}
Ergebnisse in: clean_proxies.txt
📝 Lizenz
Dieses Projekt ist unter der MIT-Lizenz verfügbar.

---
ENDE

iel Erfolg beim ersten Upload! Wenn du Fragen zu den Befehlen hast, frag mich einfach! 😊
   
