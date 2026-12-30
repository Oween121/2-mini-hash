# Mina script från AS20 på Frans
Övning 2 – MD5 Hash Cracker med Hashcat

Syfte

Syftet med laborationen är att undersöka MD5-hashning, testa lösenord med olika längder och använda Hashcat för att återställa lösenord från hashvärden.

Filer

hash.py – genererar numeriska lösenord och deras MD5-hashar.

safe-hash.py – använder Python-modulen secrets för att generera 10 numeriska lösenord med 10 siffror och beräkna MD5-hashar.

my_passwords.txt – innehåller 10 genererade MD5-hashar.

crack-hash.sh – kör Hashcat med MD5 och mask attack.


Hashcat – resultat

Hashcat-version: 7.1.2

Hash type: MD5 (0)

Attack mode: Mask attack (3)

Mask: ?d?d?d?d?d?d?d?d?d?d

Antal hashvärden: 10

Återställda lösenord: 10 av 10

Körtid: cirka 30 sekunder


Övning 1 – Linux systeminformation

Syftet med skriptet är att samla information om Linux-systemet, användaren, diskutrymme, minne, processor och nätverk.

Köra skriptet

Kör följande kommando i terminalen:

./script.sh

Skärmdump
 
![Skärmdump](https://github.com/Oween121/2-mini-hash/blob/main/dump.png)




Bonus 1 – LinPEAS


Jag använde LinPEAS för att kolla igenom mitt Linux-system och se vilka filer som har speciella behörigheter.

Jag valde två kommandon från LinPEAS och lade till dem i mitt eget script.sh.

SUID-filer: Letar efter filer som har SUID-behörighet. Hämtat från linpeas.sh rad 23657.

Capabilities: Letar efter filer som har särskilda behörigheter. Hämtat från linpeas.sh rad 24008.

Jag körde scriptet utan sudo och fick fram en lista över SUID-filer och capabilities som finns i systemet.


Källa: https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS





Bonus 2 – SSH-signering

Jag har skapat ett SSH-nyckelpar och kopplat den publika nyckeln till GitHub och ställt in Git så att mina commits signeras automatiskt.


Bonus 1 – SSM-PIN2

Jag skapade ett Python-script som löser SSM-PIN2 genom att testa sexsiffriga numeriska PIN-koder.

Scriptet använder MD5 följt av SHA-1 på MD5-resultatets råa bytes. Det testar möjliga PIN-koder tills en matchning hittas.

Fil: solve-pin2.py

Resultat: PIN-koden hittades och verifierades på utmaningssidan.
