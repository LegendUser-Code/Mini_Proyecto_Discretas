# Integrante1: Samuel Mendoza Padilla – 2569299
# Integrante2: Samuel Zamora González – 2569223
# Integrante3: Johan Henao Toro – 2569195
# Docente: Luis Germán Toro Pareja
# Número de grupo:
# Laboratorio 5

# Descripción del módulo: mide el tiempo de Dijkstra (lineal y heap), BFS y DFS
# en grafos de 8, 50, 100 y 500 vértices; guarda un CSV y genera una gráfica.
# Se ejecuta con: python src/experimentos.py

import random
import time
import platform
import csv
import os
import matplotlib.pyplot as plt

from grafo import grafo as grafo_original
from dijkstra import dijkstra, dijkstra_heap
from recorridos import bfs, dfs

REPETICIONES = 10
TAMANOS = [8, 50, 100, 500]


# Descripción de la función: genera un grafo conexo, no dirigido y con pesos positivos.
# Primero une todos los nodos en cadena (así es conexo) y luego agrega aristas al azar.
# Parámetros: n -> cantidad de vértices; extras_por_nodo -> aristas extra por nodo;
#             semilla -> número para que el grafo sea siempre el mismo.
# Resultado esperado: dict de adyacencia {"0": [("1", peso), ...], ...}
def generar_grafo(n, extras_por_nodo=2, semilla=1):
    random.seed(semilla)
    grafo = {}
    for i in range(n):
        grafo[str(i)] = []

    aristas = set()
    for i in range(n - 1):                       # cadena 0-1-2-...-(n-1)
        aristas.add((i, i + 1))
    while len(aristas) < (n - 1) + extras_por_nodo * n:
        a = random.randint(0, n - 1)
        b = random.randint(0, n - 1)
        if a != b and (a, b) not in aristas and (b, a) not in aristas:
            aristas.add((a, b))

    for a, b in aristas:
        peso = random.randint(10, 1000)
        grafo[str(a)].append((str(b), peso))
        grafo[str(b)].append((str(a), peso))
    return grafo


# Descripción de la función: mide cuánto tarda una función en ejecutarse.
# Hace una ejecución de calentamiento y luego REPETICIONES mediciones.
# Parámetros: funcion -> algoritmo (dijkstra, bfs, ...); grafo, origen, destino.
# Resultado esperado: lista de tiempos en milisegundos.
def medir(funcion, grafo, origen, destino):
    funcion(grafo, origen, destino)              # calentamiento (no se cuenta)
    tiempos = []
    for _ in range(REPETICIONES):
        inicio = time.perf_counter_ns()
        funcion(grafo, origen, destino)
        fin = time.perf_counter_ns()
        tiempos.append((fin - inicio) / 1_000_000)   # ns -> ms
    return tiempos


# Descripción de la función: calcula la mediana de una lista de números.
# Parámetros: lista -> números. Resultado esperado: la mediana (float).
def mediana(lista):
    ordenada = sorted(lista)
    medio = len(ordenada) // 2
    if len(ordenada) % 2 == 1:
        return ordenada[medio]
    return (ordenada[medio - 1] + ordenada[medio]) / 2


# Descripción de la función: corre todos los experimentos y guarda CSV y gráfica.
# Parámetros: ninguno. Resultado esperado: archivos en la carpeta datos/.
def main():
    algoritmos = {"Dijkstra lineal": dijkstra, "Dijkstra heap": dijkstra_heap,
                  "BFS": bfs, "DFS": dfs}
    filas = []

    for n in TAMANOS:
        if n == 8:
            g, origen, destino = grafo_original, "P", "V"
        else:
            g, origen, destino = generar_grafo(n), "0", str(n - 1)

        aristas = sum(len(v) for v in g.values()) // 2
        densidad = aristas / (n * (n - 1) / 2)

        for nombre, funcion in algoritmos.items():
            tiempos = medir(funcion, g, origen, destino)
            promedio = sum(tiempos) / len(tiempos)
            filas.append([n, aristas, round(densidad, 4), nombre,
                          round(mediana(tiempos), 4), round(promedio, 4),
                          round(min(tiempos), 4), round(max(tiempos), 4)])
            print(f"n={n:4d}  {nombre:16s}  mediana={mediana(tiempos):.4f} ms")

    # Guardar CSV
    os.makedirs("datos", exist_ok=True)
    with open("datos/mediciones.csv", "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["vertices", "aristas", "densidad", "algoritmo",
                           "mediana_ms", "promedio_ms", "min_ms", "max_ms"])
        escritor.writerows(filas)

    # Gráfica (mediana vs. tamaño)
    for nombre in algoritmos:
        xs = [f[0] for f in filas if f[3] == nombre]
        ys = [f[4] for f in filas if f[3] == nombre]
        plt.plot(xs, ys, marker="o", label=nombre)
    plt.xlabel("Número de vértices")
    plt.ylabel("Tiempo (mediana, ms)")
    plt.title("Tiempo de ejecución según el tamaño del grafo")
    plt.legend()
    plt.grid(True)
    plt.savefig("datos/grafica_tiempos.png", dpi=150)

    print("\nHardware / entorno (cópialo en el informe):")
    print("Sistema:", platform.platform())
    print("Procesador:", platform.processor())
    print("Python:", platform.python_version())
    print("Estructura de datos: lista de adyacencia (diccionario)")


if __name__ == "__main__":
    main()