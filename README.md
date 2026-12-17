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
