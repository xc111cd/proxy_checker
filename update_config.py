import os
import argparse

def update_system_proxy_config(config_path, new_proxies_file):
    """Aktualisiert eine Konfigurationsdatei (z.B. proxychains4.conf) mit neuen Proxies."""
    if not os.path.exists(new_proxies_file):
        print(f"❌ Fehler: {new_proxies_file} nicht gefunden!")
        return

    if not os.path.exists(config_path):
        print(f"❌ Fehler: Config-Datei '{config_path}' nicht gefunden!")
        return

    with open(config_path, "r") as f:
        lines = f.readlines()

    # Finde den Bereich, in dem die alten Proxies stehen
    proxy_start_index = -1
    for i, line in enumerate(lines):
        clean_line = line.strip().lower()
        if clean_line.startswith(('socks', 'http', 'socks4')):
            proxy_start_index = i
            break

    if proxy_start_index != -1:
        settings = lines[:proxy_start_index]
        # Sicherstellen, dass die Datei sauber getrennt ist
        if settings and not settings[-1].endswith('\n'):
            settings[-1] += '\n'
        if settings and settings[-1].strip() != "":
            settings.append("\n")
        print(f"✅ Alte Proxies ab Zeile {proxy_start_index + 1} werden entfernt.")
    else:
        settings = lines
        print("⚠️ Keine alten Proxies gefunden. Füge neue am Ende an.")

    with open(new_proxies_file, "r") as f:
        new_proxies = f.readlines()

    formatted_new_proxies = [line if line.endswith('\n') else line + '\n' for line in new_proxies]
    final_content = settings + formatted_new_proxies

    try:
        with open(config_path, "w") as f:
            f.writelines(final_content)
        print(f"✅ Erfolg! {config_path} wurde aktualisiert ({len(formatted_new_proxies)} Proxies).")
    except PermissionError:
        print(f"❌ FEHLER: Keine Berechtigung für {config_path}!")
        print(f"   Tipp: Nutze 'sudo python3 update_config.py --config {config_path}'")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Proxychains4 Config Updater")
    parser.add_argument("-c", "--config", default="/etc/proxychains4.conf", help="Pfad zur Proxychains Config (Standard: /etc/proxychains4.conf)")
    parser.add_argument("-i", "--input", default="clean_proxies.txt", help="Datei mit sauberen Proxies (Standard: clean_proxies.txt)")
    
    args = parser.parse_args()
    update_system_proxy_config(args.config, args.input)
