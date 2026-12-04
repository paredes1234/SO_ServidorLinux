# Protocolo adicional documentado

Ejecutar exclusivamente en la VM de laboratorio, con autorización, espacio suficiente y una instantánea o copia de respaldo. Las cargas de memoria y combinada son intensivas y pueden provocar pérdida temporal de respuesta u OOM. No ejecutar todas las cargas a la vez excepto la prueba combinada explícita. Detener con Ctrl+C si es necesario. Para pruebas de disco, situarse en un directorio de trabajo de un volumen real (no tmpfs) con al menos 2 GiB libres.

Comandos del capítulo 8 (no incluyen el recolector original):

```bash
# Reposo: 20 s de observación sin carga artificial
# A: CPU
stress-ng --cpu 2 --timeout 35s --metrics-brief
# B: memoria
stress-ng --vm 2 --vm-bytes 1500M --vm-keep --timeout 35s --metrics-brief
# C: disco
stress-ng --hdd 2 --hdd-bytes 512M --hdd-opts wr-seq,fdatasync --timeout 35s --metrics-brief
# Combinada (solo después de recuperar el estado inicial)
stress-ng --cpu 2 --vm 1 --vm-bytes 1200M --vm-keep --hdd 1 --hdd-bytes 512M --hdd-opts wr-seq,fdatasync --timeout 20s
```

Monitoreo en sesiones separadas: `mpstat -P ALL 1`, `vmstat -w 1`, `iostat -xz 1`, `free -m`, `cat /proc/pressure/{cpu,memory,io}`. El informe reporta muestreo cada 1 s y cada 0,5 s en la prueba combinada. Estos comandos manuales no reproducen por sí solos esa sincronización.
