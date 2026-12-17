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
