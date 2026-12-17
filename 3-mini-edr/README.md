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



