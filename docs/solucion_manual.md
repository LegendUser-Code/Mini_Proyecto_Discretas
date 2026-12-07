# Solución manual de Dijkstra (P → V)

- Integrante 1: Samuel Mendoza Padilla – 2569299
- Integrante 2: Samuel Zamora González – 2569223
- Integrante 3: Johan Henao Toro       – 2569195
- Docente: Luis Germán Toro Pareja
- Mini_Proyecto_5

## 1. Grafo del ejercicio

Grafo no dirigido, ponderado, conexo y con pesos positivos (metros simulados). Origen: **P** (Campus Príncipe). Destino: **V** (Campus Villa Campestre).

### Tabla de aristas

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

## 2. Procedimiento

1. Origen P y destino V.
2. Inicializar la distancia de P en 0 y las demás en infinito.
3. Seleccionar el vértice no fijado con menor distancia provisional.
4. Relajar sus aristas: si distancia del nodo actual + peso de la arista < distancia del vecino, actualizarla.
5. Registrar el predecesor cada vez que haya una mejora.
6. Detenerse cuando V quede fijado y reconstruir la ruta con los predecesores.
7. Sumar los pesos de la ruta.

## 3. Tabla de iteraciones

Formato: distancia (predecesor). Un nodo fijado se marca con - .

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

### Observaciones por iteración

- **Iteración 1:** se fija P. Se relajan A (0 + 350 = 350) y B (0 + 520 = 520).
- **Iteración 2:** se fija A. Se relajan C (350 + 400 = 750) y D (350 + 600 = 950).
- **Iteración 3:** se fija B. D mejora de 950 a **740** (520 + 220) y su predecesor cambia de A a B. E queda en 1020 (520 + 500).
- **Iteración 4:** se elige D (740) antes que C (750), porque 740 < 750. F queda en 920 (740 + 180). No mejoran C por D (990 > 750) ni E por D (1040 > 1020).
- **Iteración 5:** se fija C. F por C daría 1200, que no mejora 920.
- **Iteración 6:** se fija F. V queda en 1310 (920 + 390). E por F daría 1170, que no mejora 1020.
- **Iteración 7:** se fija E. V por E daría 1370, que no mejora 1310.
- **Iteración 8:** se fija V y el algoritmo se detiene.

## 4. Resultado final

|    Nodo   | P  | A | B | C | D | E  | F | V  |
|-----------|----|---|---|---|---|----|---|----|
| Distancia | 0  |350|520|750|740|1020|920|1310|
| Predecesor|None| P | P | A | B | B  | D | F  |

**Reconstrucción de la ruta** (de V hacia atrás): V ← F ← D ← B ← P

**Ruta óptima: P → B → D → F → V**

**Costo total:** 520 + 220 + 180 + 390 = **1310 m simulados**

La alternativa más cercana, P → A → C → F → V, cuesta 350 + 400 + 450 + 390 = 1590. No hay empate, así que la ruta óptima es única.

## 5. Datos de referencia para validar el código

- Nodos extraídos/seleccionados: **8** (orden: P, A, B, D, C, F, E, V)
- Relajaciones exitosas: **8** (A, B, C, D, D otra vez, E, F, V)

## 6. Justificación de por qué se aplica Dijkstra

Dijkstra es aplicable porque **todos los pesos del grafo son positivos** (las 13 aristas tienen peso mayor que 0). Esto garantiza que, cuando un vértice se fija, su distancia ya es la mínima posible: cualquier otro camino hacia él tendría que pasar por vértices aún no fijados, que están al menos igual de lejos, y sumarle pesos no negativos no puede reducir el costo. Si existieran pesos negativos, esa garantía se perdería y el algoritmo podría dar rutas incorrectas.