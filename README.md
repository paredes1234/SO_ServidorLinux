# Análisis del rendimiento de un servidor Linux bajo carga

Trabajo final integrador de Sistemas Operativos — Universidad Nacional de San Agustín, Ingeniería de Sistemas, 2026-B.

## Objetivo
Implementar un servidor Linux virtualizado y evaluar la gestión de procesos, memoria y entrada/salida en reposo y bajo carga.

## Estructura
| Directorio | Contenido |
|---|---|
| [configuracion](configuracion/) | Instalación, usuarios, red y SSH |
| [scripts](scripts/) | Programas, comandos y guías de ejecución |
| [resultados](resultados/) | Registros originales y tablas experimentales |
| [evidencias](evidencias/) | Capturas y diagramas del informe |
| [graficas](graficas/) | Gráficas de memoria, CPU, disco y comparación |
| [documentacion](documentacion/) | Informe final y presentación |

## Entorno
- Ubuntu Server 26.04.1 LTS, VirtualBox, 2 vCPU y 2048 MB de RAM configurada.
- Linux reportó 1642,5 MiB utilizables en la prueba de memoria. Disco observado en auditoría: 20 GiB; el apartado 4.2 del informe indica 25 GB (diferencia pendiente de verificar).
- Red NAT; puerto 2222 del anfitrión redirigido al 22 del invitado.

## Ejecución
Desde el equipo anfitrión: `ssh -p 2222 USUARIO@127.0.0.1`.
Dentro de Ubuntu, instalar las herramientas indicadas en el módulo 1 y consultar [configuracion](configuracion/) y [scripts](scripts/). Ejecutar las cargas únicamente en la VM de laboratorio, una por vez, con trabajo guardado y espacio disponible. No ejecutar los scripts de estrés en el anfitrión ni en producción. Los resultados nuevos deben guardarse en `pruebas_locales/`, para no reemplazar evidencias originales.

## Resultados destacados de los módulos originales
- CPU: 100 % de utilización; load average de hasta 2,62.
- Memoria: 1216 MiB asignados, 95,5 % de RAM usada (MemTotal − MemAvailable), 71,45 MiB de swap máximo y 318 096 fallos de página totales (71 mayores).
- E/S: copia 0,029 s, compresión 0,418 s, descompresión 0,096 s y copias concurrentes 0,036 s; estos tiempos dependen también de CPU y caché.

El análisis comparativo incluye experimentos adicionales con stress-ng, que no son las mismas ejecuciones de los módulos originales. En la prueba combinada, CPU alcanzó primero una utilización cercana al 100 %, con presión de memoria casi simultánea; el disco llegó a 74,2 % de utilización, sin demostrar saturación completa.

## Procedencia y límites de los archivos
El programa Python y los registros de memoria son los originales entregados. Las capturas y gráficas numeradas se extrajeron del informe final; las tablas CSV con sufijo `informe` son transcripciones de tablas publicadas, no telemetría cruda. Los scripts de CPU, E/S y pruebas adicionales son guías de reproducción elaboradas a partir de los comandos y procedimientos del informe; no son los archivos originales de los compañeros ni se han ejecutado en la VM. Los CSV crudos de CPU/E/S/comparación y el recolector de telemetría adicional no estaban disponibles; deben incorporarse si se recuperan. Las unidades de las tasas de swap adicionales requieren comprobar el recolector original.

## Integrantes
- Chirinos Rojas Kennedy
- Choque Sánchez Alejandra Camila
- Coaquira Suyo Gabriela Dayana
- Flores Nuñez Rodrigo Francisco
- Jimenez Parede Fabricio Gabriel

La imagen OVA se comparte por separado por su tamaño. No se incluyen contraseñas ni claves privadas como archivos. Revisar capturas antes de publicar en un repositorio público (pueden mostrar identificadores y nombres de cuentas).
