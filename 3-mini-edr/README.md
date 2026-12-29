**3-mini-edr**



**Om uppgiften:**



I den här uppgiften har jag testat hur Windows Defender reagerar på EICAR, en ofarlig testfil som används för att testa antivirusprogram.



Jag har använt Python för att skapa testfilen och räkna ut dess SHA-256-hash. Med PowerShell har jag sedan hämtat information från Windows Defenders loggar.



**Skripten:**



**av-test.py**



Kontrollerar operativsystemet, skapar EICAR-testfilen och kontrollerar om Defender tar bort den.



Körs med: python av-test.py



**get-telemetry.ps1**



Hämtar händelser från Windows Defenders loggar.



Körs med: .\\get-telemetry.ps1



**Resultat**



Windows Defender upptäckte filen som Virus:DOS/EICAR\_Test\_File.



Event ID 1116: Hotet upptäcktes.



Event ID 1117: Filen sattes i karantän.



Threat ID: 2147519003.



**SHA-256**



275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f



VirusTotal – EICAR



**Skärmdump**



\[Visa skärmdump på GitHub] (https://github.com/Oween121/2-mini-hash/blob/main/3-mini-edr/dump.png)





Bonus 1 – VirusTotal



Jag har skapat ett Python-skript som kontrollerar en SHA-256-hash mot VirusTotal.



Skriptet kontrollerar att hashen har rätt format och använder min VirusTotal API-nyckel via miljövariabeln VT\_API\_KEY. API-nyckeln finns inte direkt i skriptet.



Skriptet hanterar olika svar från VirusTotal, till exempel om hashen finns, om den saknas eller om API-nyckeln är felaktig.



Skript:



virustotal-lookup.py



Körs med:



python .\\virustotal-lookup.py SHA256-HASH



Testresultat:



Jag testade skriptet med SHA-256-hashen från av-test.py.



Resultatet blev: Hashen finns inte i VirusTotal.



Det visar att skriptet kunde kontakta VirusTotal och hantera svaret när hashen saknades.







Bonus 2 – GitHub Actions och ClamAV



Jag har skapat ett GitHub Actions-workflow som automatiskt skannar repot efter skadlig kod med ClamAV vid push och pull request till main.



Workflow:



.github/workflows/malware-scan.yml



Skanningen använder ClamAV för att kontrollera filerna i repot. Om skadlig kod hittas avslutas jobbet med felkod 1 och workflowet markeras som misslyckat.



Test med EICAR



Jag testade skanningen med en EICAR-testfil på en separat testbranch.



ClamAV upptäckte testfilen med resultatet Eicar-Signature FOUND.



Workflowet misslyckades med exit code 1.



Efter att testfilen tagits bort kördes skanningen igen och resultatet blev Success.



Repository Ruleset



Jag skapade ett aktivt ruleset med namnet Protect main.



Pull Request krävs innan merge.



ClamAV Scan måste passera.



Regeln gäller för main-branchen.

