# Integrante1: Samuel Mendoza Padilla – 2569299
# Integrante2: Samuel Zamora González – 2569223
# Integrante3: Johan Henao Toro – 2569195
# Docente: Luis Germán Toro Pareja
# Descripción del módulo: implementación desde cero del algoritmo de Dijkstra
# (versión con selección lineal) para encontrar la ruta de costo mínimo en un
# grafo no dirigido y ponderado con pesos no negativos.
import heapq
INFINITO = float("inf")


# Descripción de la función: verifica que el origen y el destino existan en el
# grafo y que ninguna arista tenga peso negativo (Dijkstra no lo admite).
# Parámetros: grafo -> dict {nodo: [(vecino, peso), ...]}
#             origen, destino -> nodos a validar.
# Resultado esperado: no devuelve nada; lanza ValueError si algo es inválido.
def validar_entrada(grafo, origen, destino):
    if origen not in grafo:
        raise ValueError(f"El origen '{origen}' no existe en el grafo.")
    if destino not in grafo:
        raise ValueError(f"El destino '{destino}' no existe en el grafo.")
    for nodo, vecinos in grafo.items():
        for vecino, peso in vecinos:
            if peso < 0:
                raise ValueError(
                    f"Peso negativo en la arista {nodo}-{vecino} ({peso}). "
                    "Dijkstra no admite pesos negativos."
                )


# Descripción de la función: reconstruye la ruta recorriendo los predecesores
# desde el destino hasta el origen y luego la invierte.
# Parámetros: predecesores -> dict {nodo: nodo_anterior o None}
#             origen, destino -> extremos de la ruta.
# Resultado esperado: lista de nodos [origen, ..., destino].
# Ejemplo: predecesores {"V":"F","F":"D","D":"B","B":"P","P":None} -> P,B,D,F,V
def reconstruir_ruta(predecesores, origen, destino):
    ruta = []
    actual = destino
    while actual is not None:
        ruta.append(actual)
        actual = predecesores[actual]
    ruta.reverse()
    return ruta


# Descripción de la función: calcula la ruta de costo mínimo entre origen y
# destino con Dijkstra, seleccionando en cada paso el nodo no fijado de menor
# distancia (búsqueda lineal) y relajando sus aristas.
# Parámetros: grafo -> dict {nodo: [(vecino, peso), ...]}
#             origen, destino -> nodos de inicio y fin.
# Resultado esperado: dict con las claves:
#   "ruta"                -> lista de nodos, o None si no hay ruta
#   "costo"               -> costo total, o None si no hay ruta
#   "distancias"          -> dict con la distancia final conocida a cada nodo
#   "predecesores"        -> dict con el predecesor de cada nodo
#   "nodos_extraidos"     -> cantidad de nodos fijados
#   "orden_extraccion"    -> lista de nodos en el orden en que se fijaron
#   "relajaciones"        -> cantidad de relajaciones exitosas
#   "mensaje"             -> texto descriptivo del resultado
# Ejemplo: dijkstra(grafo, "P", "V") -> ruta P,B,D,F,V y costo 1310
def dijkstra(grafo, origen, destino):
    validar_entrada(grafo, origen, destino)

    # Inicialización
    distancias = {nodo: INFINITO for nodo in grafo}
    predecesores = {nodo: None for nodo in grafo}
    distancias[origen] = 0
    fijados = set()
    orden_extraccion = []
    relajaciones = 0

    # Bucle principal
    while len(fijados) < len(grafo):
        # Selección lineal: nodo no fijado con menor distancia provisional
        actual = None
        for nodo in grafo:
            if nodo not in fijados:
                if actual is None or distancias[nodo] < distancias[actual]:
                    actual = nodo

        # Si lo que queda es inalcanzable, se termina
        if distancias[actual] == INFINITO:
            break

        fijados.add(actual)
        orden_extraccion.append(actual)

        # Si el destino quedó fijado, su distancia ya es definitiva
        if actual == destino:
            break

        # Relajación de aristas
        for vecino, peso in grafo[actual]:
            if vecino not in fijados:
                nueva = distancias[actual] + peso
                if nueva < distancias[vecino]:
                    distancias[vecino] = nueva
                    predecesores[vecino] = actual
                    relajaciones += 1

    # Resultado
    if distancias[destino] == INFINITO:
        ruta = None
        costo = None
        mensaje = f"No existe ruta entre {origen} y {destino}."
    else:
        ruta = reconstruir_ruta(predecesores, origen, destino)
        costo = distancias[destino]
        mensaje = f"Ruta encontrada de {origen} a {destino}."

    return {
        "ruta": ruta,
        "costo": costo,
        "distancias": distancias,
        "predecesores": predecesores,
        "nodos_extraidos": len(orden_extraccion),
        "orden_extraccion": orden_extraccion,
        "relajaciones": relajaciones,
        "mensaje": mensaje,
    }


# Descripción de la función: calcula la ruta de costo mínimo con Dijkstra
# usando una cola de prioridad (heapq) en lugar de selección lineal.
# Usa "eliminación perezosa": se permiten entradas repetidas en el heap y las
# desactualizadas (nodo ya fijado) se descartan al extraerlas.
# Parámetros: grafo -> dict {nodo: [(vecino, peso), ...]}
#             origen, destino -> nodos de inicio y fin.
# Resultado esperado: el mismo dict que dijkstra() (mismas claves).
# Ejemplo: dijkstra_heap(grafo, "P", "V") -> ruta P,B,D,F,V y costo 1310
def dijkstra_heap(grafo, origen, destino):
    validar_entrada(grafo, origen, destino)

    distancias = {nodo: INFINITO for nodo in grafo}
    predecesores = {nodo: None for nodo in grafo}
    distancias[origen] = 0
    fijados = set()
    orden_extraccion = []
    relajaciones = 0

    # Cada entrada del heap es (distancia, nodo)
    cola = [(0, origen)]

    while cola:
        dist, actual = heapq.heappop(cola)

        # Entrada desactualizada: el nodo ya se fijó con una distancia menor
        if actual in fijados:
            continue

        fijados.add(actual)
        orden_extraccion.append(actual)

        if actual == destino:
            break

        for vecino, peso in grafo[actual]:
            if vecino not in fijados:
                nueva = dist + peso
                if nueva < distancias[vecino]:
                    distancias[vecino] = nueva
                    predecesores[vecino] = actual
                    relajaciones += 1
                    heapq.heappush(cola, (nueva, vecino))

    if distancias[destino] == INFINITO:
        ruta = None
        costo = None
        mensaje = f"No existe ruta entre {origen} y {destino}."
    else:
        ruta = reconstruir_ruta(predecesores, origen, destino)
        costo = distancias[destino]
        mensaje = f"Ruta encontrada de {origen} a {destino}."

    return {
        "ruta": ruta,
        "costo": costo,
        "distancias": distancias,
        "predecesores": predecesores,
        "nodos_extraidos": len(orden_extraccion),
        "orden_extraccion": orden_extraccion,
        "relajaciones": relajaciones,
        "mensaje": mensaje,
    }

if __name__ == "__main__":
    from grafo import grafo

    r = dijkstra(grafo, "P", "V")
    print(r["mensaje"])
    print("Ruta:", " -> ".join(r["ruta"]))
    print("Costo:", r["costo"])
    print("Distancias:", r["distancias"])
    print("Predecesores:", r["predecesores"])
    print("Nodos extraídos:", r["nodos_extraidos"], r["orden_extraccion"])
    print("Relajaciones exitosas:", r["relajaciones"])