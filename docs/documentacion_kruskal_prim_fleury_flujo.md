# Documentación conceptual: Kruskal, Prim, Fleury y flujo máximo

- Integrante 1: Samuel Mendoza Padilla – 2569299
- Integrante 2: Samuel Zamora González – 2569223
- Integrante 3: Johan Henao Toro – 2569195
- Docente: Luis Germán Toro Pareja

Este documento explica cuatro algoritmos del curso que **no se implementan** en el proyecto. Para cada uno se indica para qué sirve, qué resuelve y qué no, y por qué no reemplaza a Dijkstra en el problema de la ruta de costo mínimo entre el campus Príncipe (P) y Villa Campestre (V).

# Punto de partida: qué problema resuelve Dijkstra

Dijkstra responde una pregunta concreta: **¿cuál es el camino de menor costo entre un origen y un destino?** Sobre el grafo del ejercicio (8 nodos, 13 aristas, pesos positivos) el resultado es:

- Ruta: **P → B → D → F → V**
- Costo: **1310** metros simulados

Los cuatro algoritmos siguientes resuelven otras preguntas. El grafo y sus pesos son datos sintéticos, igual que en el resto del proyecto.

| Algoritmo  | Pregunta que responde    |      ¿Da el camino P–V de menor costo? |
|------------|--------------------------------------------------------------|----|
| Kruskal    | ¿Cómo conectar todos los nodos con el menor costo total?     | No |
| Prim       | ¿Cómo conectar todos los nodos con el menor costo total?     | No |
| Fleury     | ¿Se pueden recorrer todas las aristas una sola vez?          | No |
|Flujo máximo| ¿Cuánto se puede enviar de origen a destino con capacidades? | No |

---

# 1. Kruskal

**Para qué sirve.** Construye un **árbol de expansión mínima** (AEM): un subconjunto de aristas que conecta todos los vértices, sin ciclos, con la menor suma de pesos posible. Un grafo conexo de V vértices produce un árbol con V − 1 aristas.

**Cómo funciona.**

1. Ordenar todas las aristas de menor a mayor peso.
2. Recorrerlas en ese orden. Aceptar la arista si **no forma un ciclo** con las ya elegidas; si lo forma, descartarla.
3. Parar cuando haya V − 1 aristas.

Para detectar ciclos se usa una estructura de conjuntos disjuntos (unión-búsqueda). Su complejidad es O(E log E), dominada por el ordenamiento.

**Ejemplo en el grafo del ejercicio.** Orden de revisión y decisión:

| Arista |Peso | Decisión |
|--------|-----|----------|
| D–F    | 180 | Aceptada |
| B–D    | 220 | Aceptada |
| C–D    | 250 | Aceptada |
| E–F    | 250 | Aceptada |
| D–E    | 300 | Descartada (D y E ya están conectados por F) |
| P–A    | 350 | Aceptada |
| E–V    | 350 | Aceptada |
| F–V    | 390 | Descartada (ciclo) |
| A–C    | 400 | Aceptada (une {P, A} con el resto) |
| C–F, B–E, P–B, A–D | 450, 500, 520, 600 | Descartadas (ya hay 7 aristas) |

Aristas del AEM: D–F, B–D, C–D, E–F, P–A, E–V, A–C. **Costo total: 2000.**

**Qué resuelve y qué no.** Garantiza el menor costo total para conectar todos los nodos. No dice nada sobre el costo de ir de un nodo a otro en particular: lo minimizado es la suma de todas las aristas del árbol, no la distancia entre dos puntos.

**Por qué no reemplaza a Dijkstra.** El único camino de P a V dentro del AEM es P → A → C → D → F → E → V, con costo 350 + 400 + 250 + 180 + 250 + 350 = **1780**. La ruta óptima de Dijkstra cuesta **1310**. El árbol deja por fuera aristas como P–B (520) que son clave para el camino mínimo. Un AEM sirve, por ejemplo, para tender una red de cables con el menor material, no para viajar rápido entre dos puntos.

---

# 2. Prim

**Para qué sirve.** Resuelve el mismo problema que Kruskal (árbol de expansión mínima) con otra estrategia: **crece un solo árbol** desde un nodo inicial.

**Cómo funciona.**

1. Elegir un nodo inicial y marcarlo como parte del árbol.
2. Entre todas las aristas que salen del árbol hacia un nodo que aún no está en él, escoger la de **menor peso** y agregar ese nodo.
3. Repetir hasta incluir todos los nodos.

Con lista de adyacencia y cola de prioridad su complejidad es O(E log V); con búsqueda lineal del mínimo, O(V²). Se parece estructuralmente a Dijkstra, y de ahí viene la confusión frecuente entre ambos.

**Ejemplo desde P.** Orden en que entran los nodos al árbol:

| Paso | Nodo agregado |Arista usada|Peso |
|------|---------------|------------|-----|
|  1   |       A       |    P–A     | 350 |
|  2   |       C       |    A–C     | 400 |
|  3   |       D       |    C–D     | 250 |
|  4   |       F       |    D–F     | 180 |
|  5   |       B       |    D–B     | 220 |
|  6   |       E       |    F–E     | 250 |
|  7   |       V       |    E–V     | 350 |

**Costo total: 2000**, el mismo que Kruskal. Las aristas coinciden con las de Kruskal; lo que cambia es el orden en que se descubren.

**Diferencia clave con Dijkstra.** Ambos eligen en cada paso la mejor opción disponible, pero con criterios distintos:

- **Prim** elige la arista de menor peso que sale del árbol: compara pesos de **aristas**.
- **Dijkstra** elige el nodo con menor distancia **acumulada desde el origen**: compara sumas de **caminos**.

Por eso en el paso 2, Prim toma A–C (400) y Dijkstra, en cambio, fija B (520) antes de pasar por C (750).

**Qué resuelve y qué no.** Conecta todo el grafo con costo mínimo total; no minimiza ninguna distancia entre dos nodos.

**Por qué no reemplaza a Dijkstra.** El camino de P a V dentro del árbol de Prim es el mismo que en Kruskal (costo 1780), peor que el óptimo de 1310.

---

# 3. Fleury

**Para qué sirve.** Construye un **recorrido euleriano**: un recorrido que pasa por **cada arista exactamente una vez**. Si empieza y termina en el mismo vértice es un **circuito euleriano**; si termina en otro, es un **camino euleriano**.

**Condiciones de existencia** (grafo no dirigido y conexo):

- **Circuito euleriano:** todos los vértices tienen grado par.
- **Camino euleriano:** exactamente dos vértices tienen grado impar (el recorrido empieza en uno y termina en el otro).
- Con más de dos vértices de grado impar, no existe ningún recorrido euleriano.

**Cómo funciona.** Se parte de un vértice de grado impar (o de cualquiera si todos son pares) y, en cada paso, se recorre una arista **sin elegir un puente** (arista cuya eliminación desconecta el grafo) a menos que no haya otra opción. Se elimina la arista usada y se continúa hasta agotarlas. Su complejidad es aproximadamente O(E²), porque verificar si una arista es puente cuesta O(E) en cada paso.

**Verificación en el grafo del ejercicio.** Grados de los vértices:

| Nodo  | P | A | B | C | D | E | F | V |
|-------|---|---|---|---|---|---|---|---|
| Grado | 2 | 3 | 3 | 3 | 5 | 4 | 4 | 2 |

Hay **cuatro vértices de grado impar** (A, B, C y D). Como son más de dos, **este grafo no tiene recorrido euleriano**: Fleury no puede aplicarse tal cual. Como comprobación, la suma de grados es 26 = 2 × 13 aristas.

**Qué resuelve y qué no.** Responde si se pueden recorrer todas las aristas sin repetir y entrega ese recorrido. No considera los pesos: da igual si una arista cuesta 180 o 600, solo importa que se recorra una vez. Además, **no minimiza distancia ni busca llegar a un destino**.

**Por qué no reemplaza a Dijkstra.** Fleury busca *cubrir* todas las aristas; Dijkstra busca llegar de P a V *gastando lo mínimo*, usando solo las aristas necesarias. La ruta óptima P → B → D → F → V usa 4 de las 13 aristas, algo contrario al objetivo de Fleury.

---

# 4. Flujo máximo

**Para qué sirve.** Se aplica sobre una **red de flujo**: un grafo dirigido donde cada arista tiene una **capacidad** (cantidad máxima que puede pasar por ella). El problema consiste en hallar la mayor cantidad de flujo que se puede enviar desde un nodo **fuente** hasta un nodo **sumidero**.

**Reglas del flujo.**

- **Capacidad:** el flujo por una arista no supera su capacidad.
- **Conservación:** en los nodos intermedios, lo que entra es igual a lo que sale.

**Cómo funciona (Ford-Fulkerson / Edmonds-Karp).**

1. Empezar con flujo cero.
2. Buscar un **camino aumentante** de fuente a sumidero en la red residual (un camino con capacidad sobrante en todas sus aristas).
3. Enviar por él tanto flujo como permita su arista más restrictiva (el cuello de botella).
4. Actualizar las capacidades residuales y repetir hasta que no haya más caminos aumentantes.

Edmonds-Karp usa BFS para buscar el camino aumentante y tiene complejidad O(V·E²).

**Teorema flujo máximo – corte mínimo.** El valor del flujo máximo es igual a la capacidad del **corte mínimo**: el conjunto de aristas de menor capacidad total que, al quitarse, separa la fuente del sumidero.

**Ejemplo pequeño (capacidades inventadas, solo para ilustrar).** Fuente P, sumidero V:

|  Arista   | P→A | P→B | A→B | A→V | B→V |
|-----------|-----|-----|-----|-----|-----|
| Capacidad |  10 |  5  | 15  |  5  |  10 |

Caminos aumentantes encontrados:

1. P → A → V, flujo 5.
2. P → B → V, flujo 5.
3. P → A → B → V, flujo 5.

**Flujo máximo = 15.** Se confirma con el corte mínimo: las aristas que entran a V (A→V = 5 y B→V = 10) suman 15, y no es posible enviar más que eso.

**Qué resuelve y qué no.** Calcula cuánto se puede transportar, no por dónde conviene ir ni a qué costo. En esta red, el flujo máximo no depende de que un camino sea corto o largo.

**Por qué no reemplaza a Dijkstra.** Hay que **no confundir capacidad con distancia**. En el grafo del ejercicio, los pesos (350, 520, 180…) son **costos de desplazamiento**, donde menos es mejor. En una red de flujo, las capacidades son **límites de transporte**, donde más es mejor. Son magnitudes con significados opuestos: el proyecto no define capacidades, y aunque se usaran los pesos como si lo fueran, el resultado no sería una ruta de costo mínimo.

---

# Resumen comparativo

| Aspecto | Dijkstra | Kruskal | Prim | Fleury | Flujo máximo |
|---------|----------|---------|------|--------|--------------|
|Objetivo |Camino de menor costo entre dos nodos|AEM (conectar todo al mínimo costo)|AEM|Recorrer cada arista una vez|Máximo envío fuente → sumidero|
| Tipo de grafo | Ponderado, pesos ≥ 0 | Ponderado, no dirigido, conexo | Ponderado, no dirigido, conexo | No dirigido, conexo, ≤ 2 grados impares | Dirigido, con capacidades |
| Sentido del peso | Costo (menos es mejor) | Costo | Costo | No usa pesos | Capacidad (más es mejor) |
| Resultado en el grafo del ejercicio | P→B→D→F→V, 1310 | AEM de costo 2000 | AEM de costo 2000 | No existe (4 grados impares) | Requiere capacidades |
| ¿Resuelve el camino P–V? | **Sí** | No (daría 1780) | No (daría 1780) | No | No |

# Conclusión

Los cuatro algoritmos son herramientas distintas para problemas distintos: conectar todo con el menor costo (Kruskal, Prim), recorrer todas las aristas (Fleury) y maximizar el transporte (flujo máximo). Ninguno minimiza el costo del camino entre dos nodos dados, por eso **Dijkstra es el algoritmo adecuado** para el problema planteado: encontrar la ruta de menor costo entre el campus Príncipe y el campus Villa Campestre.
