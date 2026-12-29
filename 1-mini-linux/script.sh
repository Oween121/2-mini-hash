#!/bin/bash

echo "============================================================"
echo "                 SYSTEMINFO - LINUX"
echo "============================================================"

echo ""
echo "[+] SYSTEMINFORMATION"
uname -a

echo ""
echo "[+] ANVÄNDARE"
whoami

echo ""
echo "[+]ANVÄNDARES GRUPPER OCH RÄTTIGHETER"
id

echo ""
echo "[+] DISKUTRYMME"
df -h /

echo ""
echo "[+] MINNE"
free -h

echo ""
echo "[+] PROCESSORKÄRNOR"
nproc

echo ""
echo "[+] SYSTEMBELASTNING"
uptime

echo ""
echo "[+] AKTUELLT DATUM"
date



echo ""
echo "[+] VÄRDNAMN"
hostname

echo ""
echo "[+] NÄTVERK"
hostname -I

echo ""
echo "============================================================"
echo "                 INSAMLING KLAR"
echo "============================================================"


echo ""
echo "[+] SUID-FILER"
# Hämtat från linpeas.sh rad 23657
find / -perm -4000 -type f ! -path "/dev/*" 2>/dev/null

echo ""
echo "[+] CAPABILITIES"
# Hämtat från linpeas.sh rad 24008
getcap -r / 2>/dev/null | head -n 51
