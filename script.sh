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
df -h

echo ""
echo "[+] MINNE"
free -h

echo ""
echo "[+] PROCESSOR"
lscpu

echo ""
echo "[+] AKTUELLA PROCESSER"
ps aux

echo ""
echo "[+] AKTUELLT DATUM"
date

echo ""
echo "[+] HÅRDVARA"
sudo lshw --short

echo ""
echo "[+] VÄRDNAMN"
hostname

echo ""
echo "[+] NÄTVERK"
ip addr

echo ""
echo "============================================================"
echo "                 INSAMLING KLAR"
echo "============================================================"
