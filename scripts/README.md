# Ejecución de pruebas

Ejecutar los comandos desde la raíz del repositorio dentro de Ubuntu Server, salvo indicación contraria.

## CPU y prioridades
Las figuras 19–25 y `../resultados/cpu_resumen_informe.csv` corresponden a las pruebas del informe. El script de reproducción usa el comando stress-ng de 60 s y captura mpstat; no es el script original. En la figura 23 la ejecución original reportó 145,60 s, aunque se configuraron 60 s; no se ha determinado la causa.

Desde la raíz del repositorio dentro de Ubuntu:

```bash
mkdir -p pruebas_locales/cpu
bash scripts/escenario_a_cpu.sh pruebas_locales/cpu
```

En otra sesión SSH: `htop`, `uptime`, `ps -eo pid,ppid,ni,stat,pcpu,comm --sort=-pcpu | head`.

Para verificar prioridades, consultar `prioridades.md`. No se incluye el CSV crudo original de CPU.

## Memoria y swap
El script `escenario_b_memoria.py`, `../resultados/memoria_resultados.csv` y `../resultados/vmstat_resultados.txt` son los archivos originales. El CSV contiene 59 muestras. El registro vmstat contiene más de un ciclo y no tiene marcas horarias; no sincronizarlo artificialmente con el CSV.

Desde la raíz del repositorio dentro de Ubuntu:

```bash
mkdir -p pruebas_locales/memoria
cd pruebas_locales/memoria
free -h
swapon --show
python3 ../../scripts/escenario_b_memoria.py
```

Comprobar primero que swap está activo. En otras sesiones SSH: `vmstat -w 1`, `htop` y `grep -E '^(pgfault|pgmajfault|pswpin|pswpout) ' /proc/vmstat`. Para detener la prueba, Ctrl+C. Los límites del programa reducen, pero no eliminan, el riesgo de pérdida de respuesta.

La figura 34 contiene la gráfica de las 59 mediciones. Los CSV de resumen reproducen las tablas del informe. Las capturas originales adicionales conservan los nombres de la guía de captura.

## Entrada/salida
El informe utiliza un archivo de 256 MB, operaciones de copia, compresión/descompresión y tres copias simultáneas. Las figuras 35–39 y la tabla de tiempos son las evidencias originales del informe. El script de reproducción no es el original; usa un directorio temporal dentro del directorio de salida para evitar sobrescribir archivos de usuario. Ejecutar en un volumen de disco de la VM, no en tmpfs; verificar espacio libre (al menos 2 GiB).

```bash
mkdir -p pruebas_locales/io
bash scripts/escenario_c_io.sh pruebas_locales/io
```

En otra sesión: `iostat -xz 1`, `sudo iotop`, `vmstat -w 1`. Para logs: `sudo dmesg` y `sudo journalctl -k`. Los tiempos de las operaciones dependen de caché, CPU y almacenamiento, y no constituyen un benchmark de velocidad física del disco.

## Pruebas adicionales
Las figuras 40–48 y las tablas de `../resultados/` proceden del capítulo 8 corregido. Se distinguen las pruebas individuales de los módulos y las pruebas adicionales con stress-ng (20 s de reposo, 35 s por carga independiente, 20 s de carga combinada). La carga combinada y el análisis de memoria adicional no sustituyen al módulo Python.

`pruebas_adicionales.md` reproduce el protocolo documentado. No se dispone del recolector original ni de las series crudas adicionales, por lo que no se presentan datos simulados ni se reconstruye una serie temporal a partir de promedios. Las tasas de swap conservan la unidad reportada pendiente de verificar. No comparar contadores acumulados con tasas por segundo ni métricas distintas de RAM usada.

Las gráficas originales están en `../graficas/`.
