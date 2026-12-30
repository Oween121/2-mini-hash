import os
import re
import sys
import requests

def lookup_hash(file_hash):
    if not re.fullmatch(r"[a-fA-F0-9]{64}", file_hash):
        print("Fel: Ange en giltig SHA-256-hash.")
        return

    api_key = os.getenv("VT_API_KEY")

    if not api_key:
        print("Fel: VT_API_KEY saknas.")
        return

    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"

    headers = {
        "x-apikey": api_key
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)

        if response.status_code == 200:
            data = response.json()
            stats = data["data"]["attributes"]["last_analysis_stats"]

            print("VirusTotal-resultat:")
            print(f"Harmlösa: {stats.get('harmless', 0)}")
            print(f"Skadliga: {stats.get('malicious', 0)}")
            print(f"Misstänkta: {stats.get('suspicious', 0)}")
            print(f"Oupptäckta: {stats.get('undetected', 0)}")

        elif response.status_code == 404:
            print("Hashen finns inte i VirusTotal.")

        elif response.status_code == 401:
            print("Felaktig API-nyckel.")

        elif response.status_code == 429:
            print("API-gränsen har nåtts. Försök senare.")

        else:
            print(f"HTTP-fel: {response.status_code}")

    except requests.RequestException as error:
        print(f"Nätverksfel: {error}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_hash = sys.argv[1]
    else:
        file_hash = input("Ange SHA-256-hash: ")

    lookup_hash(file_hash)