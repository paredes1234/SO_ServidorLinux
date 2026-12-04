#!/usr/bin/env bash
# Reproducción de las operaciones del informe, no script original.
set -euo pipefail
export LC_ALL=C
out=${1:?Indique un directorio de salida, por ejemplo pruebas_locales/io}
mkdir -p "$out"
out=$(realpath "$out")
if [[ $(findmnt -n -o FSTYPE -T "$out") == tmpfs ]]; then
  echo 'Use un volumen de disco, no tmpfs.' >&2; exit 1
fi
free_kib=$(df -Pk "$out" | awk 'NR==2 {print $4}')
if (( free_kib < 2097152 )); then echo 'Se requieren al menos 2 GiB libres.' >&2; exit 1; fi
work=$(mktemp -d "$out/io.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
{
  dd if=/dev/zero of="$work/original.bin" bs=1M count=256 status=none
  echo 'Copia'; time cp "$work/original.bin" "$work/copia.bin"
  echo 'Compresion'; time gzip -c "$work/original.bin" > "$work/original.gz"
  echo 'Descompresion'; time gzip -dc "$work/original.gz" > "$work/restaurado.bin"
  echo 'Copias concurrentes'
  time (cp "$work/original.bin" "$work/par1.bin" & p1=$!; cp "$work/original.bin" "$work/par2.bin" & p2=$!; cp "$work/original.bin" "$work/par3.bin" & p3=$!; wait "$p1"; wait "$p2"; wait "$p3")
} 2>&1 | tee "$out/tiempos.txt"
