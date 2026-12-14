# Descripción del módulo: define el grafo ponderado del ejercicio (8 nodos,
# 13 aristas, no dirigido) y funciones auxiliares para construirlo y verificarlo.
# Integrante1: Samuel Mendoza Padilla – 2569299
# Integrante2: Samuel Zamora González – 2569223
# Integrante3: Johan Henao Toro – 2569195
# Docente: Luis Germán Toro Pareja

# Lista de aristas de la tabla del enunciado: (nodo1, nodo2, peso)
ARISTAS = [
    ("P", "A", 350), ("P", "B", 520),
    ("A", "C", 400), ("A", "D", 600),
    ("B", "D", 220), ("B", "E", 500),
    ("C", "D", 250), ("C", "F", 450),
    ("D", "F", 180), ("D", "E", 300),
    ("E", "F", 250), ("E", "V", 350),
    ("F", "V", 390),
]


# Descripción de la función: construye un diccionario de adyacencia a partir
# de una lista de aristas, agregando cada arista en ambos sentidos (grafo no dirigido).
# Parámetros: aristas -> lista de tuplas (nodo1, nodo2, peso).
# Resultado esperado: dict {nodo: [(vecino, peso), ...]}
# Ejemplo: construir_grafo([("P","A",350)]) -> {"P": [("A",350)], "A": [("P",350)]}
def construir_grafo(aristas):
    grafo = {}
    for u, v, peso in aristas:
        grafo.setdefault(u, []).append((v, peso))
        grafo.setdefault(v, []).append((u, peso))
    return grafo


# Grafo académico original (Figura 1 del enunciado)
grafo = construir_grafo(ARISTAS)


# Descripción de la función: cuenta los nodos y las entradas de vecinos del grafo.
# Parámetros: g -> diccionario de adyacencia.
# Resultado esperado: tupla (numero_de_nodos, numero_de_entradas_de_vecinos).
# Ejemplo: verificar_grafo(grafo) -> (8, 26)
def verificar_grafo(g):
    num_nodos = len(g)
    num_entradas = sum(len(vecinos) for vecinos in g.values())
    return num_nodos, num_entradas


# Descripción de la función: comprueba que el grafo sea simétrico, es decir,
# que cada arista u-v con peso w aparezca también como v-u con el mismo peso.
# Parámetros: g -> diccionario de adyacencia.
# Resultado esperado: True si es simétrico, False en caso contrario.
def es_simetrico(g):
    for u, vecinos in g.items():
        for v, peso in vecinos:
            if (u, peso) not in g.get(v, []):
                return False
    return True


# Descripción de la función: imprime el grafo en consola, un nodo por línea.
# Parámetros: g -> diccionario de adyacencia.
# Resultado esperado: texto en pantalla; no devuelve nada.
def mostrar_grafo(g):
    for nodo in sorted(g):
        print(f"{nodo}: {g[nodo]}")


if __name__ == "__main__":
    mostrar_grafo(grafo)
    nodos, entradas = verificar_grafo(grafo)
    print(f"\nNodos: {nodos} (esperado 8)")
    print(f"Entradas de vecinos: {entradas} (esperado 26)")
    print(f"Simétrico: {es_simetrico(grafo)} (esperado True)")