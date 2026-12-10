# Integrante1: Samuel Mendoza Padilla – 2569299
# Integrante2: Samuel Zamora González – 2569223
# Integrante3: Johan Henao Toro – 2569195
# Docente: Luis Germán Toro Pareja
# Número de grupo:
# Laboratorio 5

# Descripción del módulo: recorridos BFS (anchura) y DFS (profundidad).
# Sirven para comparar con Dijkstra: ninguno de los dos tiene en cuenta los pesos.


# Descripción de la función: recorre el grafo por niveles (primero los vecinos
# directos, luego los vecinos de los vecinos, etc.) usando una cola.
# Parámetros: grafo -> dict {nodo: [(vecino, peso), ...]}
#             origen, destino -> nodos de inicio y fin.
# Resultado esperado: dict con "ruta" (menor número de aristas, o None si no hay),
#                     "costo" (suma de pesos de esa ruta) y "orden" (orden de visita).
# Ejemplo: bfs(grafo, "P", "V") -> ruta con menos aristas, aunque no sea la más barata
def bfs(grafo, origen, destino):
    visitados = [origen]
    cola = [origen]
    predecesores = {origen: None}

    while len(cola) > 0:
        actual = cola.pop(0)          # sacamos el primero de la cola
        if actual == destino:
            break
        for vecino, peso in grafo[actual]:
            if vecino not in visitados:
                visitados.append(vecino)
                predecesores[vecino] = actual
                cola.append(vecino)   # entra al final de la cola

    return armar_resultado(grafo, predecesores, visitados, origen, destino)


# Descripción de la función: recorre el grafo yendo lo más profundo posible
# antes de devolverse, usando una pila.
# Parámetros: grafo -> dict {nodo: [(vecino, peso), ...]}
#             origen, destino -> nodos de inicio y fin.
# Resultado esperado: dict con "ruta", "costo" y "orden" (igual que bfs).
# Ejemplo: dfs(grafo, "P", "V") -> una ruta cualquiera, sin garantía de ser la mejor
def dfs(grafo, origen, destino):
    visitados = []
    pila = [origen]
    predecesores = {origen: None}

    while len(pila) > 0:
        actual = pila.pop()           # sacamos el último de la pila
        if actual in visitados:
            continue
        visitados.append(actual)
        if actual == destino:
            break
        for vecino, peso in grafo[actual]:
            if vecino not in visitados:
                predecesores[vecino] = actual
                pila.append(vecino)

    return armar_resultado(grafo, predecesores, visitados, origen, destino)


# Descripción de la función: arma el diccionario de resultado de BFS/DFS
# reconstruyendo la ruta con los predecesores y sumando sus pesos.
# Parámetros: grafo, predecesores, visitados (orden de visita), origen, destino.
# Resultado esperado: dict con "ruta", "costo" y "orden".
def armar_resultado(grafo, predecesores, visitados, origen, destino):
    if destino not in visitados:
        return {"ruta": None, "costo": None, "orden": visitados}

    ruta = []
    actual = destino
    while actual is not None:
        ruta.append(actual)
        actual = predecesores[actual]
    ruta.reverse()

    costo = 0
    for i in range(len(ruta) - 1):
        for vecino, peso in grafo[ruta[i]]:
            if vecino == ruta[i + 1]:
                costo = costo + peso
    return {"ruta": ruta, "costo": costo, "orden": visitados}


if __name__ == "__main__":
    from grafo import grafo
    from dijkstra import dijkstra

    print("BFS     :", bfs(grafo, "P", "V"))
    print("DFS     :", dfs(grafo, "P", "V"))
    d = dijkstra(grafo, "P", "V")
    print("Dijkstra:", d["ruta"], d["costo"])