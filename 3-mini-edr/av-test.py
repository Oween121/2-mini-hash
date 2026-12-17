
import platform
system = platform.system()

if system == "Windows":
    # Fortsätt med Windows-specifik kod
    print("Windows upptäckt. Scriptet fortsätter..")

elif system == "Linux":
    print("Linux upptäckt. Detta script är avsett för Windows.")
    exit()

elif system == "Darwin":
    print("macOS upptäckt. Detta script är avsett för Windows.")
    exit()

else:
    print(f"Okänt operativsystem ({system}). Detta script är avsett för Windows. Avbryter körning.")
    exit()

import hashlib

# Använd raw string (r"...") så att \P bevaras exakt byte för byte
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

# Beräkna SHA-256 IOC och skriv ut en klickbar länk till VirusTotal
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")


filnamn = "AV-TEST-NOT-DANGEROUS.txt"

with open(filnamn, "w") as f:
    f.write(eicar_str)

import time        # import av lämplig python modul

time.sleep(3)      # Väntar några sekunder på AV/EDR respons

try:
    with open(filnamn, "r") as f:
        fil_innehåll = f.read()

    # Kontrollera om innehållet matchar EICAR-signaturen
    if fil_innehåll == eicar_str:
        print("[+] Filen finns kvar och innehållet stämmer.")
        print("[---] Din AV/EDR-lösning har inte tagit bort testfilen.")
        
except Exception as e:
    # Om ett fel uppstår här pga att filen har tagits bort eller flyttats
    print("[!!!] Filen kunde inte läsas!")
    print("[!!!] AV har tagit bort/karantänat filen.")
