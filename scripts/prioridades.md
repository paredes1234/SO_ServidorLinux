# Prueba de prioridades

En una sesión SSH, iniciar una carga acotada:

```bash
stress-ng --cpu 1 --cpu-method loop --timeout 90s &
pgrep -a stress-ng
```

Identificar el PID del trabajador propio `stress-ng-cpu` y sustituir PID por su valor numérico:

```bash
renice 15 -p PID
ps -o pid,ni,stat,pcpu,comm -p PID
```

La figura 24 muestra una prueba con 300 s y la figura 25 muestra la modificación a nice 15. Aquí se propone una duración menor para reproducir la verificación. No demuestra por sí sola el reparto cuantitativo entre procesos.
