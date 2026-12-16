# Solución manual de Dijkstra (P → V)

- Integrante 1: Samuel Mendoza Padilla – 2569299
- Integrante 2: Samuel Zamora González – 2569223
- Integrante 3: Johan Henao Toro – 2569195
- Docente: Luis Germán Toro Pareja
- Laboratorio 5

## 1. El grafo del ejercicio

Antes de programar, resolvimos el problema a mano. El grafo es no dirigido, tiene pesos y es conexo, y todos los pesos son positivos. Los pesos no los inventamos. Queremos ir del campus Príncipe al campus Villa Campestre gastando lo menos posible.

### Tabla de aristas

Estas son las 13 aristas del enunciado. Como el grafo no es dirigido, cada una se puede recorrer en los dos sentidos.

|Arista|Peso | Arista | Peso |
|------|-----|--------|------|
| P–A  | 350 | P–B    | 520  |
| A–C  | 400 | A–D    | 600  |
| B–D  | 220 | B–E    | 500  |
| C–D  | 250 | C–F    | 450  |
| D–F  | 180 | D–E    | 300  |
| E–F  | 250 | E–V    | 350  |
| F–V  | 390 | —      | —    |

### Lista de adyacencia

Con la tabla de arriba armamos la lista de vecinos de cada nodo. Esta misma lista es la que usamos después en el código.

|Nodo| Vecinos (peso)                         |
|----|----------------------------------------|
| P  | A(350), B(520)                         |
| A  | P(350), C(400), D(600)                 |
| B  | P(520), D(220), E(500)                 |
| C  | A(400), D(250), F(450)                 |
| D  | A(600), B(220), C(250), F(180), E(300) |
| E  | B(500), D(300), F(250), V(350)         |
| F  | C(450), D(180), E(250), V(390)         |
| V  | E(350), F(390)                         |

## 2. Cómo lo hicimos

Seguimos estos pasos, que son los que pide el enunciado:

1. Ubicamos el origen (P) y el destino (V).
2. Le pusimos distancia 0 a P y distancia infinito a todos los demás.
3. Escogimos el nodo que todavía no estuviera fijado y tuviera la distancia más pequeña hasta ese momento.
4. Revisamos sus vecinos y comparabamos sus pesos para elegir el camino con menos peso.
5. Cada vez que una distancia mejoraba, anotábamos de qué nodo veniamos.
6. Paramos cuando V quedó fijado y armamos la ruta yendo hacia atrás con los anteriores nodos.
7. Sumamos los pesos de la ruta para sacar el costo total.

## 3. Tabla de iteraciones

En la tabla cada casilla muestra la distancia y, entre paréntesis, el predecesor. Un guion (-) significa que ese nodo ya quedó fijado.

|Iter|Nodo fijado  | P |    A    |    B    |    C    |    D    |     E    |    F    | V        |
|----|-------------|---|---------|---------|---------|---------|----------|---------|----------|
| 0  | (inicio)    | 0 | ∞       | ∞       | ∞       | ∞       | ∞        | ∞       | ∞        |
| 1  | **P** (0)   | 0 | 350 (P) | 520 (P) | ∞       | ∞       | ∞        | ∞       | ∞        |
| 2  | **A** (350) | - | 350  -  | 520 (P) | 750 (A) | 950 (A) | ∞        | ∞       | ∞        |
| 3  | **B** (520) | - |    -    | 520  -  | 750 (A) | 740 (B) | 1020 (B) | ∞       | ∞        |
| 4  | **D** (740) | - |    -    |    -    | 750 (A) | 740  -  | 1020 (B) | 920 (D) | ∞        |
| 5  | **C** (750) | - |    -    |    -    | 750  -  |      -  | 1020 (B) | 920 (D) | ∞        |
| 6  | **F** (920) | - |    -    |    -    |    -    |      -  | 1020 (B) | 920 -   | 1310 (F) |
| 7  | **E** (1020)| - |    -    |    -    |    -    |      -  | 1020  -  |    -    | 1310 (F) |
| 8  | **V** (1310)| - |    -    |    -    |    -    |      -  |     -    |    -    | 1310 -   |

### Qué pasó en cada iteración

- **Iteración 1:** fijamos P. Con eso A queda en 350 (0 + 350) y B en 520 (0 + 520).
- **Iteración 2:** fijamos A. C queda en 750 (350 + 400) y D en 950 (350 + 600).
- **Iteración 3:** fijamos B. Aquí D mejora de 950 a **740** (520 + 220), así que su predecesor cambia de A a B. E queda en 1020 (520 + 500).
- **Iteración 4:** tocaba escoger entre D (740) y C (750), y elegimos D porque 740 es menor. F queda en 920 (740 + 180). Por D no mejoraban ni C (990 > 750) ni E (1040 > 1020).
- **Iteración 5:** fijamos C. Por C, F daría 1200, que es peor que 920, así que no cambia nada.
- **Iteración 6:** fijamos F. V queda en 1310 (920 + 390). Por F, E daría 1170, que tampoco mejora 1020.
- **Iteración 7:** fijamos E. Por E, V daría 1370, que no mejora 1310.
- **Iteración 8:** fijamos V y ahí terminamos.

## 4. Resultado final

Estas son las distancias definitivas desde P y el anterior de cada nodo:

|    Nodo   | P  | A | B | C | D | E  | F | V  |
|-----------|----|---|---|---|---|----|---|----|
| Distancia | 0  |350|520|750|740|1020|920|1310|
| Predecesor|None| P | P | A | B | B  | D | F  |

Para armar la ruta empezamos en V y vamos hacia atrás con los predecesores: V ← F ← D ← B ← P.

**Ruta óptima: P → B → D → F → V**

**Costo total:** 520 + 220 + 180 + 390 = **1310 m simulados**

Para comparar, miramos la siguiente mejor opción, P → A → C → F → V, que cuesta 350 + 400 + 450 + 390 = 1590. Es más cara, y no hay ninguna ruta con el mismo costo, así que solo existe una ruta optima.

## 5. Datos para comparar con el código

Cuando hicimos el programa, usamos estos números para saber si nos estaba dando lo mismo que a mano:

- Nodos extraídos o seleccionados: **8**, en este orden: P, A, B, D, C, F, E, V.
- Relajaciones exitosas: **8** (A, B, C, D, D otra vez, E, F y V).

## 6. Por qué se puede usar Dijkstra

Dijkstra sirve aquí porque todos los pesos del grafo son positivos: las 13 aristas pesan más que 0. Eso es importante porque, cuando un nodo se fija, su distancia ya es la mejor posible. Cualquier otro camino para llegar a él tendría que pasar por nodos que todavía no están fijados, que están igual de lejos o más, y sumar pesos que no son negativos nunca puede hacer el costo más pequeño. Si hubiera pesos negativos, eso ya no se cumpliría y el algoritmo podría darnos rutas equivocadas.