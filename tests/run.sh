#!/bin/bash
# Envía un comando al navegador de prueba y espera la respuesta
cd "$(dirname "$0")"
rm -f out.txt
cat > cmd.tmp
mv cmd.tmp cmd.py
for i in $(seq 1 1200); do
  if [ -f out.txt ] && grep -q __done__ out.txt; then cat out.txt | grep -v __done__; exit 0; fi
  sleep 0.1
done
echo TIMEOUT
