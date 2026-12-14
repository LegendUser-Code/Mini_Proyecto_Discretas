# Descripción del módulo: pruebas mínimas de la implementación de Dijkstra.
# Se ejecuta con: python src/pruebas.py
# Integrante1: Samuel Mendoza Padilla – 2569299
# Integrante2: Samuel Zamora González – 2569223
# Integrante3: Johan Henao Toro – 2569195
# Docente: Luis Germán Toro Pareja
import sys
from grafo import ARISTAS, construir_grafo, grafo
from dijkstra import dijkstra , dijkstra_heap

INFINITO = float("inf")


# Descripción de la función: suma los pesos de una ruta usando el grafo.
# Parámetros: g -> diccionario de adyacencia; ruta -> lista de nodos.
# Resultado esperado: costo total de la ruta (int).
# Ejemplo: costo_de_ruta(grafo, ["P","B"]) -> 520
def costo_de_ruta(g, ruta):
    total = 0
    for i in range(len(ruta) - 1):
        pesos = [w for v, w in g[ruta[i]] if v == ruta[i + 1]]
        assert pesos, f"No existe la arista {ruta[i]}-{ruta[i + 1]}"
        total += min(pesos)
    return total


# Descripción de la función: calcula todas las distancias mínimas con
# Floyd-Warshall, como referencia independiente para contrastar Dijkstra.
# Parámetros: g -> diccionario de adyacencia.
# Resultado esperado: dict {(u, v): distancia mínima}.
def distancias_referencia(g):
    nodos = list(g)
    d = {(u, v): (0 if u == v else INFINITO) for u in nodos for v in nodos}
    for u in nodos:
        for v, w in g[u]:
            d[(u, v)] = min(d[(u, v)], w)
    for k in nodos:
        for i in nodos:
            for j in nodos:
                if d[(i, k)] + d[(k, j)] < d[(i, j)]:
                    d[(i, j)] = d[(i, k)] + d[(k, j)]
    return d


# ---------------------------------------------------------------- pruebas

# P -> V debe coincidir con la solución manual.
def prueba_p_a_v_solucion_manual():
    r = dijkstra(grafo, "P", "V")
    assert r["ruta"] == ["P", "B", "D", "F", "V"], r["ruta"]
    assert r["costo"] == 1310, r["costo"]
    assert r["distancias"] == {"P": 0, "A": 350, "B": 520, "C": 750,
                            "D": 740, "E": 1020, "F": 920, "V": 1310}
    assert r["predecesores"] == {"P": None, "A": "P", "B": "P", "C": "A",
                                "D": "B", "E": "B", "F": "D", "V": "F"}
    assert r["nodos_extraidos"] == 8
    assert r["orden_extraccion"] == ["P", "A", "B", "D", "C", "F", "E", "V"]
    assert r["relajaciones"] == 8


# Destino inalcanzable: se agrega el nodo aislado Z.
def prueba_destino_inalcanzable():
    g = construir_grafo(ARISTAS)
    g["Z"] = []
    r = dijkstra(g, "P", "Z")
    assert r["ruta"] is None and r["costo"] is None
    assert "No existe ruta" in r["mensaje"]
    r2 = dijkstra(g, "Z", "P")
    assert r2["ruta"] is None


# Pesos negativos: se debe rechazar con ValueError.
def prueba_pesos_negativos():
    g = construir_grafo(ARISTAS + [("P", "V", -5)])
    try:
        dijkstra(g, "P", "V")
    except ValueError:
        return
    assert False, "Debió lanzar ValueError por peso negativo"


# Nodos que no existen: se debe rechazar con ValueError.
def prueba_nodos_inexistentes():
    for origen, destino in [("X", "V"), ("P", "X")]:
        try:
            dijkstra(grafo, origen, destino)
        except ValueError:
            continue
        assert False, f"Debió rechazar {origen}->{destino}"


# Rutas de igual costo: se acepta cualquiera con costo mínimo.
def prueba_rutas_igual_costo():
    g = construir_grafo([("S", "A", 1), ("S", "B", 1),
                        ("A", "T", 1), ("B", "T", 1)])
    r = dijkstra(g, "S", "T")
    assert r["costo"] == 2
    assert r["ruta"] in (["S", "A", "T"], ["S", "B", "T"])
    assert costo_de_ruta(g, r["ruta"]) == 2


# Varios pares origen-destino con resultado calculado a mano.
def prueba_varios_pares():
    casos = [
        ("A", "F", ["A", "D", "F"], 780),
        ("B", "V", ["B", "D", "F", "V"], 790),
        ("C", "E", ["C", "D", "E"], 550),
        ("P", "D", ["P", "B", "D"], 740),
        ("V", "P", ["V", "F", "D", "B", "P"], 1310),
        ("E", "A", ["E", "D", "A"], 900),
    ]
    for origen, destino, ruta, costo in casos:
        r = dijkstra(grafo, origen, destino)
        assert r["costo"] == costo, (origen, destino, r["costo"])
        assert r["ruta"] == ruta, (origen, destino, r["ruta"])


# Origen igual a destino: ruta de un solo nodo y costo 0.
def prueba_origen_igual_destino():
    r = dijkstra(grafo, "P", "P")
    assert r["ruta"] == ["P"] and r["costo"] == 0


# Los 56 pares ordenados coinciden con Floyd-Warshall y la ruta suma el costo.
def prueba_todos_los_pares():
    ref = distancias_referencia(grafo)
    for u in grafo:
        for v in grafo:
            r = dijkstra(grafo, u, v)
            assert r["costo"] == ref[(u, v)], (u, v, r["costo"], ref[(u, v)])
            assert costo_de_ruta(grafo, r["ruta"]) == r["costo"], (u, v)


# Cambio de peso: D-F pasa de 180 a 1000; la ruta P->V debe cambiar.
def prueba_cambio_de_peso():
    nuevas = [(u, v, 1000 if {u, v} == {"D", "F"} else w)
            for u, v, w in ARISTAS]
    g = construir_grafo(nuevas)
    r = dijkstra(g, "P", "V")
    assert r["ruta"] == ["P", "B", "E", "V"], r["ruta"]
    assert r["costo"] == 1370, r["costo"]


# Descripción de la función: ejecuta todas las pruebas e informa el resultado.
# Parámetros: ninguno.
# Resultado esperado: imprime PASS/FAIL por prueba y termina con código 1 si alguna falla.
def ejecutar_pruebas():
    pruebas = [f for n, f in sorted(globals().items())
            if n.startswith("prueba_") and callable(f)]
    fallidas = 0
    for prueba in pruebas:
        try:
            prueba()
            print(f"PASS  {prueba.__name__}")
        except AssertionError as e:
            fallidas += 1
            print(f"FAIL  {prueba.__name__}  -> {e}")
        except Exception as e:
            fallidas += 1
            print(f"ERROR {prueba.__name__}  -> {type(e).__name__}: {e}")
    print(f"\n{len(pruebas) - fallidas}/{len(pruebas)} pruebas correctas")
    sys.exit(1 if fallidas else 0)


# La versión con heap coincide con la lineal en los 64 pares (costo y ruta válida).
def prueba_heap_igual_a_lineal():
    for u in grafo:
        for v in grafo:
            a = dijkstra(grafo, u, v)
            b = dijkstra_heap(grafo, u, v)
            assert a["costo"] == b["costo"], (u, v, a["costo"], b["costo"])
            assert costo_de_ruta(grafo, b["ruta"]) == b["costo"], (u, v)


# La versión con heap también reproduce la solución manual P -> V.
def prueba_heap_solucion_manual():
    r = dijkstra_heap(grafo, "P", "V")
    assert r["ruta"] == ["P", "B", "D", "F", "V"], r["ruta"]
    assert r["costo"] == 1310
    assert r["relajaciones"] == 8
    assert r["orden_extraccion"] == ["P", "A", "B", "D", "C", "F", "E", "V"]


# La versión con heap maneja destino inalcanzable y pesos negativos.
def prueba_heap_casos_borde():
    g = construir_grafo(ARISTAS)
    g["Z"] = []
    assert dijkstra_heap(g, "P", "Z")["ruta"] is None
    g2 = construir_grafo(ARISTAS + [("P", "V", -5)])
    try:
        dijkstra_heap(g2, "P", "V")
    except ValueError:
        return
    assert False, "Debió lanzar ValueError"


if __name__ == "__main__":
    ejecutar_pruebas()