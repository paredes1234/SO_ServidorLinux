#!/usr/bin/env bash
# Reproducción basada en el informe; no es el script original.
set -euo pipefail
export LC_ALL=C
out=${1:?Indique un directorio de salida nuevo, por ejemplo pruebas_locales/cpu}
mkdir -p "$out"
command -v stress-ng >/dev/null
command -v mpstat >/dev/null
mpstat -P ALL 1 > "$out/mpstat.txt" &
monitor=$!
trap 'kill "$monitor" 2>/dev/null || true; wait "$monitor" 2>/dev/null || true' EXIT
stress-ng --cpu 2 --timeout 60s --metrics-brief 2>&1 | tee "$out/stress_ng.txt"
uptime | tee "$out/uptime_final.txt"
