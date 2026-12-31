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
   git clone https://github.com/DEIN_USERNAME/DEIN_PROJEKT_NAME.git
   cd DEIN_PROJEKT_NAME
