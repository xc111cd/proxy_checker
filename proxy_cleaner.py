import requests
import argparse
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

def parse_proxy_line(line):
    """Extrahiert Protokoll, IP und Port aus einer Zeile."""
    line = line.strip()
    if not line: return None
    try:
        if "://" in line:
            protocol, rest = line.split("://", 1)
        else:
            protocol = "http"
            rest = line
        if ":" in rest:
            ip, port = rest.split(":", 1)
        else:
            return None
        return protocol.lower(), ip.strip(), port.strip()
    except:
        return None

def test_proxy(line, test_url, timeout):
    """Testet einen einzelnen Proxy."""
    parsed = parse_proxy_line(line)
    if not parsed:
        return None, "Format-Fehler"
    
    proto, ip, port = parsed
    proxy_url = f"{proto}://{ip}:{port}"
    proxy_dict = {"http": proxy_url, "https": proxy_url}

    try:
        # stream=True sorgt für schnelles Testen, da nicht der ganze Inhalt geladen wird
        response = requests.get(test_url, proxies=proxy_dict, timeout=timeout, stream=True)
        if response.status_code == 200:
            return f"{proto} {ip} {port}", "OK"
        else:
            return None, f"Status {response.status_code}"
    except Exception as e:
        return None, type(e).__name__

def main():
    parser = argparse.ArgumentParser(description="Professional Proxy Cleaner & Checker")
    parser.add_argument("-i", "--input", default="proxies.txt", help="Input Datei (Standard: proxies.txt)")
    parser.add_argument("-o", "--output", default="clean_proxies.txt", help="Output Datei (Standard: clean_proxies.txt)")
    parser.add_argument("-u", "--url", default="https://www.google.com", help="Test URL (Standard: google.com)")
    parser.add_argument("-t", "--timeout", type=int, default=7, help="Timeout in Sekunden (Standard: 7)")
    parser.add_argument("-w", "--workers", type=int, default=50, help="Anzahl der Threads (Standard: 50)")
    
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"❌ Fehler: Input-Datei '{args.input}' nicht gefunden!")
        return

    start_time = time.time()
    
    with open(args.input, "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f.readlines() if l.strip()]

    print(f"🚀 Starte Check für {len(lines)} Proxies (URL: {args.url})...")
    
    success_count = 0
    error_counts = {}

    # Datei vorbereiten
    with open(args.output, "w", encoding="utf-8") as f:
        pass

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = [executor.submit(test_proxy, line, args.url, args.timeout) for line in lines]
        
        with tqdm(total=len(lines), desc="Fortschritt", unit="prox") as pbar:
            for future in as_completed(futures):
                result, status = future.result()
                
                if result:
                    success_count += 1
                    with open(args.output, "a", encoding="utf-8") as f_out:
                        f_out.write(result + "\n")
                else:
                    error_counts[status] = error_counts.get(status, 0) + 1
                
                pbar.update(1)
                pbar.set_postfix({"OK": success_count, "Fehler": sum(error_counts.values())})

    end_time = time.time()
    print(f"\n--- ABSCHLUSS-REPORT ---")
    print(f"Dauer: {end_time - start_time:.2f}s")
    print(f"Gefundene Proxies: {success_count}")
    print(f"Fehler-Details: {error_counts}")
    print(f"Ergebnisse in: {args.output}")

if __name__ == "__main__":
    main()
