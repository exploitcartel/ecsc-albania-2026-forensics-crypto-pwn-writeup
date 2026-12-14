#!/bin/bash
# usage: answers.sh <vpn_access.log> <mine_terminal_history.txt>
V=$1; T=$2
echo "[1] VPN gateway      : $(grep -m1 -o 'bound): \[AF_INET\][0-9.:]*' $V | sed 's/.*\]//')/udp"
echo "[2] first legit auth : $(grep -m1 'AUTH OK' $V | cut -c1-19)"
echo "[3] malicious session: $(grep 'fingerprint mismatch' $V | cut -c1-19)"
echo "[4] attacker IP      : $(grep 'fingerprint mismatch' $V | grep -o '[0-9]*\.[0-9]*\.[0-9]*\.[0-9]*' | head -1)"
echo "[5] spoofed cert     : $(grep 'fingerprint mismatch' $V | sed 's/.*got //; s/)//')"
echo "[6] first command    : $(grep '03:1[0-9]' $T | head -1 | sed 's/.*: //')"
echo "[7] sabotage command : $(grep 'pump.zz07' $T | sed 's/.*: //')"
echo "[8] exfil URL        : $(grep -o 'http://[^ ]*exfil[^ ]*' $T)"
