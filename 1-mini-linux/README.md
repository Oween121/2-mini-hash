Mina script från AS20 på Frans

Övning 1 – Linux systeminformation

Syftet med skriptet är att samla information om mitt Linux-system. Det visar information om användaren, systemet, hårdvaran och nätverket.

Köra skriptet

Kör följande kommando i terminalen:

./script.sh

Skärmdump

![Skärmdump](dump.png)


Bonus 1 – LinPEAS

Jag använde LinPEAS för att undersöka mitt Linux-system. Jag valde två kommandon från LinPEAS och lade till dem i mitt eget script.sh.

SUID-filer: Letar efter filer som har SUID-behörighet. Hämtat från linpeas.sh rad 23657.

Capabilities: Letar efter filer som har särskilda behörigheter. Hämtat från linpeas.sh rad 24008.

Jag körde skriptet utan sudo och fick fram en lista över SUID-filer och capabilities som finns i systemet.

Källa: https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS

Bonus 2 – SSH-signering

Jag har skapat ett SSH-nyckelpar och kopplat den publika nyckeln till GitHub. Jag har även ställt in Git så att mina commits signeras automatiskt.
