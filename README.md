# 🚀 Proxy Checker: Fast Proxy Cleaner & Config Updater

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

# 🚀 Proxy Checker: Fast Proxy Cleaner & Config Updater

`Proxy Checker` is an efficient Python tool designed to test long lists of proxies and automatically integrate the working ones into system configuration files (such as `proxychains4.conf`).

## ✨ Features
- **High-Speed Testing:** Utilizes `ThreadPoolExecutor` for highly efficient parallel requests.
- **Progress Bar:** Integrated `tqdm` progress bar for real-time monitoring.
- **Config Updater:** Automatically replaces old proxy entries in existing configuration files.
- **Highly Flexible:** All parameters (timeout, threads, URL, files) are fully customizable via the command line.

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/xc111cd/proxy_checker.git
   cd proxy_checker
Install dependencies:
Make sure you have Python 3 installed.

pip install -r requirements.txt
🚀 Usage
1. Testing and cleaning proxies
Create a file named proxies.txt containing your proxies (Format: IP:Port or http://IP:Port).

# Standard check (uses proxies.txt -> clean_proxies.txt)
python proxy_cleaner.py

# Custom check with higher speed (100 threads) and custom timeout
python proxy_cleaner.py -i my_list.txt -o clean.txt -w 100 -t 5
2. Updating system configuration
To write the clean proxies directly into your proxychains4.conf:

# Default: /etc/proxychains4.conf (may require sudo)
sudo python update_config.py -i clean_proxies.txt

# Using a custom configuration file
python update_config.py -c my_config.conf -i clean_proxies.txt
📊 Example Output

🚀 Starting check for 500 proxies (URL: https://www.google.com)...
Progress: 100%|██████████| 500/500 [00:12<00:00, 40.20 prox/s, OK: 45, Error: 5]

--- FINAL REPORT ---
Duration: 12.45s
Proxies found: 45
Error details: {'Timeout': 3, 'ConnectionError': 2}
Results saved in: clean_proxies.txt
📝 License
This project is licensed under the MIT License.

---
END
