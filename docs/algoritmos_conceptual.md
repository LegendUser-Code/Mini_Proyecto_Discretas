# Análisis conceptual de los demás algoritmos

Grafo usado: el de 8 nodos del enunciado (P, A, B, C, D, E, F, V), no dirigido y con pesos positivos.

## BFS (anchura)
Recorre el grafo por niveles: primero los vecinos de P, luego los vecinos de esos vecinos, y así. Encuentra el camino con **menos aristas**, pero no mira los pesos. En nuestro grafo BFS da P → B → E → V (3 aristas) con costo 1370, mientras que Dijkstra da P → B → D → F → V (4 aristas) con costo 1310. Por eso BFS no sirve para el menor costo en un grafo ponderado.

## DFS (profundidad)
Se va por un camino hasta el fondo y solo se devuelve cuando no puede seguir. Muestra un orden de exploración, pero la ruta que encuentra depende del orden de los vecinos y no garantiza el menor costo ni el menor número de aristas.

## Kruskal y Prim
Los dos buscan un **árbol de expansión mínima**: un conjunto de aristas que conecta todos los vértices con el menor costo total y sin ciclos. Kruskal ordena todas las aristas de menor a mayor peso y las agrega si no forman ciclo. Prim empieza en un nodo y va agregando la arista más barata que conecta el árbol con un nodo nuevo. No resuelven el camino P–V, porque minimizan el costo de conectar todo el grafo y no el costo de ir de un nodo a otro; en un árbol de expansión mínima la ruta entre P y V puede ser más larga que la de Dijkstra.

## Fleury
Sirve para encontrar un **recorrido (circuito o camino) euleriano**, que pasa por todas las aristas exactamente una vez. Para que exista, el grafo debe ser conexo y tener 0 o 2 vértices de grado impar. En nuestro grafo los grados son P=2, A=3, B=3, C=3, D=5, E=4, F=4, V=2, o sea que hay 4 vértices de grado impar (A, B, C, D), así que **no existe** recorrido euleriano. Además, Fleury busca recorrer aristas, no minimizar distancia.

## Flujo máximo
Trabaja con una red donde cada arista tiene una **capacidad** (cuánto puede pasar), no una distancia. Busca la mayor cantidad que se puede enviar de un origen a un destino (por ejemplo con Ford-Fulkerson). No hay que confundir capacidad con distancia: un peso grande en Dijkstra es malo (más costo), pero una capacidad grande en flujo máximo es buena.