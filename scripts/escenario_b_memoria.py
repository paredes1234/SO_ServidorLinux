
import os
import time
import csv

bloques = []
asignado = 0
inicio = time.monotonic()


def leer(ruta):
    datos = {}
    with open(ruta) as archivo:
        for linea in archivo:
            partes = linea.split()
            datos[partes[0].rstrip(":")] = int(partes[1])
    return datos


mem_inicial = leer("/proc/meminfo")
vm_inicial = leer("/proc/vmstat")

limite = min(
    2560,
    max(0, (mem_inicial["MemAvailable"]
            + mem_inicial["SwapFree"]) // 1024 - 512)
)

with open("memoria_resultados.csv", "w",
          newline="", buffering=1) as archivo:

    escritor = csv.writer(archivo)

    escritor.writerow([
        "tiempo_s",
        "fase",
        "asignado_mib",
        "ram_usada_mib",
        "ram_disponible_mib",
        "swap_usado_mib",
        "fallos_totales",
        "fallos_mayores",
        "paginas_swap_in",
        "paginas_swap_out"
    ])

    def registrar(fase):
        mem = leer("/proc/meminfo")
        vm = leer("/proc/vmstat")

        ram = (mem["MemTotal"] - mem["MemAvailable"]) / 1024
        disponible = mem["MemAvailable"] / 1024
        swap = (mem["SwapTotal"] - mem["SwapFree"]) / 1024

        fallos = vm["pgfault"] - vm_inicial["pgfault"]
        mayores = vm["pgmajfault"] - vm_inicial["pgmajfault"]

        tiempo = round(time.monotonic() - inicio, 2)

        escritor.writerow([
            tiempo, fase, asignado,
            round(ram, 2),
            round(disponible, 2),
            round(swap, 2),
            fallos, mayores,
            vm["pswpin"] - vm_inicial["pswpin"],
            vm["pswpout"] - vm_inicial["pswpout"]
        ])

        print(
            f"{tiempo:6.1f}s | {fase:12} | "
            f"Asignado: {asignado} MiB | "
            f"RAM: {ram:.1f} MiB | "
            f"Disponible: {disponible:.1f} MiB | "
            f"Swap: {swap:.1f} MiB | "
            f"Fallos: {fallos} | Mayores: {mayores}",
            flush=True
        )

        return swap

    print("ESCENARIO B: SOBRECARGA DE MEMORIA")
    print("PID:", os.getpid())
    print("Limite:", limite, "MiB")

    swap_inicial = (
        mem_inicial["SwapTotal"]
        - mem_inicial["SwapFree"]
    ) / 1024

    try:
        for _ in range(5):
            registrar("reposo")
            time.sleep(2)

        while asignado + 64 <= limite:

            mem = leer("/proc/meminfo")

            if mem["MemAvailable"] < 128 * 1024:
                break

            if mem["MemAvailable"] + mem["SwapFree"] < 512 * 1024:
                break

            bloque = bytearray(64 * 1024 * 1024)

            for i in range(0, len(bloque),
                           os.sysconf("SC_PAGE_SIZE")):
                bloque[i] = 1

            bloques.append(bloque)
            del bloque
            asignado += 64

            time.sleep(2)
            swap = registrar("sobrecarga")

            if swap - swap_inicial >= 128:
                break

        for _ in range(30):
            registrar("carga_maxima")
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nPrueba interrumpida.")

    except MemoryError:
        print("\nLimite de memoria alcanzado.")

    finally:
        bloques.clear()
        asignado = 0

        print("\nLiberando memoria...")

        for _ in range(5):
            registrar("recuperacion")
            time.sleep(2)

print("Prueba finalizada.")
print("Resultados: memoria_resultados.csv")
