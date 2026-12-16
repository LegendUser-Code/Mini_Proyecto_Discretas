# Informe final – Mini Proyecto de Dijkstra
## Ruta de menor costo entre el campus Príncipe y el campus Villa Campestre

| | |
|---|---|
| **Integrante 1** | Samuel Mendoza Padilla – 2569299 |
| **Integrante 2** | Samuel Zamora González – 2569223 |
| **Integrante 3** | Johan Henao Toro – 2569195 |
| **Docente** | Luis Germán Toro Pareja |
| **Práctica** | Mini Proyecto |

---

## 1. Introducción

Este informe cuenta cómo resolvimos el problema de encontrar la ruta más corta entre el campus Príncipe (P) y el campus Villa Campestre (V). Primero lo resolvimos a mano, después lo programamos en Python, lo probamos, medimos qué tan rápido es y, por último, construimos un pequeño agente con un modelo de lenguaje local para que explicara los resultados con palabras.

El mapa se representa como un grafo no dirigido y ponderado con 8 puntos (P, A, B, C, D, E, F y V) y 13 caminos entre ellos. El peso de cada camino es una distancia en metros simulados. Es importante aclarar que **los datos son sintéticos**: los números se inventaron para el ejercicio y no son distancias reales entre los campus.

Durante el proyecto también se había probado incluir los recorridos BFS y DFS, pero el grupo decidió eliminarlos, y no hacen parte de la entrega final.

---
**Representación del grafo:**

![Representacion del grafo](../datos/Grafo.png)

## 2. Cómo lo hicimos

### 2.1 Armar el grafo

Empezamos pasando el mapa del enunciado a una tabla de aristas y de ahí a una lista de adyacencia, que es la forma en que el programa guarda el grafo: para cada nodo, la lista de sus vecinos con el peso del camino.

| Arista | Peso | Arista | Peso |
|---|---|---|---|
| P–A | 350 | P–B | 520 |
| A–C | 400 | A–D | 600 |
| B–D | 220 | B–E | 500 |
| C–D | 250 | C–F | 450 |
| D–F | 180 | D–E | 300 |
| E–F | 250 | E–V | 350 |
| F–V | 390 | | |

En `grafo.py` cada arista se agrega en los dos sentidos, porque se puede caminar de ida y de vuelta. Con eso el grafo queda con 8 nodos y 26 entradas de vecinos (13 caminos por dos). Escribimos además una función que comprueba que el grafo sea simétrico, para estar seguros de que no se nos había pasado ninguna arista en un solo sentido.

### 2.2 Resolverlo a mano

Antes de programar hicimos Dijkstra a mano. La idea es sencilla: se parte del origen con distancia 0 y a todos los demás se les pone infinito; en cada paso se fija el nodo no fijado más cercano y se revisa si pasando por él se llega más barato a sus vecinos.

| Paso | Nodo fijado | Lo que pasó |
|---|---|---|
| 1 | P (0) | A queda en 350 y B en 520 |
| 2 | A (350) | C queda en 750 y D en 950 |
| 3 | B (520) | D mejora de 950 a **740** y E queda en 1020 |
| 4 | D (740) | F queda en 920; se elige D antes que C porque 740 < 750 |
| 5 | C (750) | no mejora nada |
| 6 | F (920) | V queda en 1310 |
| 7 | E (1020) | por E, V costaría 1370, no mejora |
| 8 | V (1310) | el algoritmo termina |

Lo más interesante de la tabla está en el paso 3: D se había alcanzado primero por A con un costo de 950, pero pasando por B se llega por 740, y el algoritmo corrige el camino. El resultado es la ruta **P → B → D → F → V con costo 1310** (520 + 220 + 180 + 390). La alternativa más cercana, P → A → C → F → V, cuesta 1590, así que la ruta óptima es única.

También dejamos por escrito por qué Dijkstra sirve aquí: todos los pesos son positivos. Eso garantiza que, cuando un nodo se fija, ninguna ruta posterior puede mejorarlo, porque sumar pesos positivos solo encarece. Con pesos negativos esa garantía se perdería.

### 2.3 Programarlo

Implementamos el algoritmo desde cero en `dijkstra.py`, en dos versiones que reciben lo mismo y devuelven lo mismo:

- **Versión lineal:** en cada paso recorre todos los nodos para encontrar el no fijado de menor distancia. Es la traducción directa de lo que hicimos a mano.
- **Versión con heap:** usa una cola de prioridad (`heapq`), de modo que el nodo más cercano sale directamente sin recorrer todos los demás.

Las dos validan primero la entrada y lanzan un error si el origen o el destino no existen o si hay una arista con peso negativo. Además de la ruta y el costo, devuelven las distancias a todos los nodos, los predecesores, el orden en que se fijaron los nodos y el número de relajaciones, datos que nos sirvieron para comparar contra la solución manual.

### 2.4 Probarlo

En `pruebas.py` escribimos 12 pruebas. Las más importantes fueron:

- Reproducir la solución manual completa (ruta, costo, distancias, orden de extracción y 8 relajaciones).
- Revisar los casos raros: un destino inalcanzable, un peso negativo, un nodo que no existe, rutas empatadas y el caso de origen igual a destino.
- Comparar todos los pares de nodos contra **Floyd-Warshall**, un algoritmo distinto que implementamos solo como referencia. Esta fue la prueba que más confianza nos dio, porque no depende de nuestro Dijkstra.
- Cambiar el peso de D–F de 180 a 1000 y comprobar que la ruta cambia a P → B → E → V con costo 1370.
- Verificar que la versión con heap da los mismos resultados que la lineal.

Las 12 pruebas pasan.

### 2.5 Medir el tiempo

Para ver qué tanto ayuda el heap, `experimentos.py` mide las dos versiones en grafos de 8, 50, 100 y 500 vértices. Los grafos de 50, 100 y 500 los genera el propio programa: une los nodos en cadena para que el grafo sea conexo y agrega aristas al azar con pesos entre 10 y 1000, con una semilla fija para que siempre salga el mismo grafo.

Cada medición se hace con una ejecución de calentamiento que no se cuenta, seguida de 10 repeticiones. Con esas 10 repeticiones se calcula la **mediana**, que usamos como valor principal porque no se deja afectar tanto por una repetición que salga anormalmente lenta.

### 2.6 El agente local

Por último, construimos en `agente.py` un agente de consola. El usuario escribe una pregunta en lenguaje natural, por ejemplo "¿cuál es la ruta de menor costo entre P y V?", y el agente responde. Usa Ollama con el modelo Qwen2.5 de 0.5 mil millones de parámetros, que corre en el mismo computador.

La regla de diseño más importante fue separar los roles: **Python calcula y la IA solo explica**. El programa detecta qué tipo de pregunta es, ejecuta Dijkstra y le entrega el resultado al modelo junto con la instrucción de no calcular ni cambiar ningún número. Soporta tres tipos de consulta:

1. **Ruta entre dos nodos**, calculada con nuestro Dijkstra.
2. **Cambio de peso de una arista**, para lo cual calcula la ruta antes y después del cambio.
3. **Análisis de un archivo de código**, para lo cual le entrega al modelo el código y el resultado de ejecutar las pruebas.

Para saber qué tan confiable era, preparamos una hoja con 11 consultas (9 de ruta y 2 de cambio de peso) y comparamos la respuesta del agente con el resultado de Python.

---
 
## 3. Proceso de desarrollo
 
El trabajo se realizó en el repositorio de GitHub, con 25 commits entre el 5 y el 15 de diciembre de 2026. Usamos issues, una rama por tarea y pull requests hacia `main`. 
 
- **5 de diciembre:** Samuel Mendoza creó el repositorio y la estructura de carpetas.
- **6 y 7 de diciembre:** Samuel Mendoza hizo la base del proyecto: la solución manual, el grafo, Dijkstra con selección lineal, las pruebas y la versión con heap.
- **10 de diciembre:** Johan agregó los experimentos de tiempo. También había agregado BFS y DFS, pero ese mismo día se eliminaron del proyecto por decisión del grupo.
- **14 de diciembre:** Samuel Zamora subió el agente de IA con sus pruebas.
- **15 de diciembre:** cierre del proyecto. Samuel Mendoza hizo ajustes a la documentación y Johan completó el README, quitó la gráfica de `experimentos.py` y corrigió la solución manual.
- **15 de diciembre:** Samuel Zamora añadió el informe final como última parte de la documentación.
 
---

## 4. Resultados

### 4.1 Dijkstra

La ruta de P a V es **P → B → D → F → V con costo 1310**, y es la misma en la solución manual, en la versión lineal, en la versión con heap y en la comparación contra Floyd-Warshall. Las 12 pruebas pasaron.

### 4.2 Tiempos

Las mediciones se hicieron en un equipo con Windows 11, procesador AMD Ryzen 7 730U, 16 GB de RAM y Python 3.14.11. Estas son las medianas:

| Vértices | Aristas | Lineal (ms) | Heap (ms) | Heap es… |
|---|---|---|---|---|
| 8 | 13 | 0.0140 | 0.0094 | 1.5 veces más rápido |
| 50 | 149 | 0.0459 | 0.0270 | 1.7 veces más rápido |
| 100 | 299 | 0.0729 | 0.0384 | 1.9 veces más rápido |
| 500 | 1499 | 4.4662 | 0.3654 | 12.2 veces más rápido |

La diferencia entre las dos versiones es pequeña mientras el grafo es chico, pero con 500 vértices la versión lineal tarda más de 4 ms y la del heap menos de 0.4 ms.

![Tiempo de ejecución según el tamaño del grafo](../datos/grafica_tiempos.png)

### 4.3 El agente

| N.º | Consulta | Resultado de Python | Lo que respondió el agente | ¿Correcta? | Tiempo (ms) |
|---|---|---|---|---|---|
| 1 | P → V | P→B→D→F→V, 1310 | Igual | Sí | 4455.0 |
| 2 | P → F | P→B→D→F, 920 | Igual | Sí | 4196.6 |
| 3 | A → V | A→D→F→V, 1170 | Igual | Sí | 3167.0 |
| 4 | B → V | B→D→F→V, 790 | Igual | Sí | 3268.5 |
| 5 | C → V | C→D→F→V, 820 | Igual | Sí | 3215.5 |
| 6 | P → E | P→B→E, 1020 | Igual | Sí | 3141.2 |
| 7 | D → V | D→F→V, 570 | Igual | Sí | 3221.5 |
| 8 | E → C | E→D→C, 550 | E→F→C, 550 | **No** | 3191.3 |
| 9 | V → P | V→F→D→B→P, 1310 | Igual | Sí | 3457.9 |
| 10 | D–F pasa a 1000 | P→B→E→V, 1370 | Respuesta confusa, sin ruta ni costo | **No** | 4799.6 |
| 11 | P–B pasa a 1000 | P→A→D→F→V, 1520 | P-B-D-F-V con 1520 | **No** | 4427.5 |

Análisis. El agente acertó 8 de las 11 consultas (72.73 %). En las consultas de ruta entre dos nodos acertó 8 de 9, y solo falló en E → C, donde cambió la ruta pero dejó el costo original. En las dos consultas de cambio de peso no acertó ninguna: en una no dio ni la ruta ni el costo, y en la otra mezcló la ruta original con el costo de la ruta nueva. En los tres casos incorrectos el cálculo de Python estaba bien; el error estuvo en cómo el modelo explicó el resultado. Esto muestra que el modelo responde bien cuando recibe un solo resultado, pero se confunde cuando debe comparar dos. Cada consulta tardó unos 3.7 segundos en promedio, mucho más que el algoritmo, que resuelve el mismo problema en una fracción de milisegundo.


---

## 5. Discusión

### 5.1 Algoritmo frente a agente

La diferencia de exactitud es clara. El algoritmo pasó todas las pruebas y coincide con Floyd-Warshall en todos los pares de nodos; el agente falló en 3 de 11 consultas. En tiempo la distancia es enorme: Dijkstra resuelve el grafo de 8 nodos en centésimas de milisegundo, mientras que el agente tarda varios segundos, y casi todo ese tiempo es el modelo generando el texto, no el cálculo de la ruta.

La memoria no se midió en el proyecto, así que no damos cifras. Lo que sí se puede decir es que el algoritmo solo guarda diccionarios del tamaño del grafo, mientras que el agente además necesita tener cargado el modelo de lenguaje.

Lo que el agente aporta es la explicación: convierte un resultado numérico en una frase en español. El precio es que esa frase no está garantizada.

### 5.2 Lo que se calculó frente a lo que se explicó

Lo más importante que descubrimos es que **en los tres casos incorrectos Python calculó bien y el error estuvo en la explicación del modelo**. Lo comprobamos ejecutando directamente las funciones que preparan los datos para el modelo: para la consulta 8 entregan E→D→C con 550, y para la 10 entregan los dos resultados correctos, 1310 antes y 1370 después.

- En la consulta 8 el modelo cambió la ruta a E→F→C pero dejó el costo en 550. En el grafo esa ruta costaría 700 (250 + 450), así que cambió la ruta y se quedó con un número que ya no le correspondía, justo lo que la instrucción le prohibía.
- En la consulta 10 el modelo no dio ni la ruta nueva ni el costo; habló de una "nueva arista" y no respondió la pregunta.
- En la consulta 11 dio la ruta original (P-B-D-F-V) con el costo de la ruta nueva (1520). Parece que mezcló los datos de "antes" y "después", aunque esto es una interpretación nuestra, no algo que podamos confirmar.

Las preguntas de ruta, donde el modelo recibe un solo resultado, casi siempre salieron bien; las de cambio de peso, donde debe comparar dos resultados, fallaron. Con solo dos casos de ese tipo no se puede decir qué tan frecuente es el fallo, solo que apareció en ambos.

### 5.3 Lo que encontramos revisando el código del agente

Al leer `agente.py` y probar sus funciones sin el modelo encontramos varias cosas, que dejamos anotadas sin corregirlas:

- **Nada revisa la respuesta del modelo.** Python calcula bien, pero el texto final llega al usuario tal cual, aunque contradiga el cálculo.
- **Una ruta escrita con guion se confunde con un cambio de peso.** Si se pregunta "ruta entre P-V", el agente cree que se habla de la arista P–V y responde que no existe.
- **Solo cuenta los dos primeros nodos de la frase.** Si se escriben más, los demás se ignoran sin avisar.
- **Solo usa la versión lineal de Dijkstra y el grafo de 8 nodos.**
- **La consulta de código es lenta,** porque ejecuta las pruebas y le entrega el archivo completo al modelo. La evidencia guardada marca 21.1 segundos.

### 5.4 Cuando le pedimos al agente analizar el código

Guardamos en `datos/evidencia_analisis_dijkstra.txt` la respuesta del agente al pedirle que analizara `dijkstra.py`. Al compararla con el código real, resultó poco confiable:

- Dijo que `dijkstra` usa una cola de prioridad con `heapq`, pero esa es la versión con heap; la función `dijkstra` usa selección lineal. Probablemente lo confundió el `import heapq` que está al inicio del archivo.
- Dijo que la prueba de cambio de peso verifica que el algoritmo no admite cambios de peso, cuando en realidad comprueba que la ruta cambia al subir D–F a 1000.
- Dijo que algunas pruebas "podrían considerarse errores", aunque las 12 pasan.
- Dijo que la validación de entrada no estaba implementada, después de haberla descrito unas líneas antes.
- Concluyó que el código es correcto "en todos los casos posibles", una afirmación demasiado fuerte.

Nuestra conclusión es que un modelo de este tamaño sirve para redactar un resultado ya calculado, pero no para auditar código, aunque se le dé el código y el resultado de las pruebas.

---

## 6. Limitaciones y conclusiones

### 6.1 Limitaciones

- Los datos son sintéticos y el grafo del ejercicio es pequeño (8 nodos). Los grafos de 50, 100 y 500 nodos son aleatorios y solo sirven para medir tiempo.
- Los tiempos se midieron en un solo equipo y con una sola semilla de grafo, así que sirven para comparar las dos versiones entre sí, no como valores absolutos.
- No se midió el consumo de memoria.
- La prueba del agente es pequeña: 11 consultas, solo 2 de cambio de peso. El 72.73 % es una referencia, no una cifra definitiva.
- El modelo usado es muy pequeño y se equivoca incluso con temperatura 0 y con instrucciones estrictas.
- Hay detalles menores por pulir en el repositorio: el README casi no tiene contenido y en `pruebas.py` un comentario habla de 56 pares de nodos cuando el código recorre 64.

### 6.2 Conclusiones

1. La ruta de menor costo entre el campus Príncipe y Villa Campestre es **P → B → D → F → V, con costo 1310**. Lo confirmamos de tres formas: a mano, con las dos versiones del programa y contra Floyd-Warshall.
2. Dijkstra es adecuado para este problema porque todos los pesos son positivos.
3. La versión con heap es más rápida que la lineal y la diferencia crece con el tamaño del grafo: 1.5 veces en 8 nodos y 12 veces en 500.
4. El agente sirve para explicar, pero no para decidir. Separar el cálculo (Python) de la explicación (IA) evitó errores de cálculo, aunque no evitó errores al explicar: 3 de las 11 respuestas fueron incorrectas. En un uso real habría que verificar el texto del modelo contra el resultado calculado.
5. Como decisión del grupo, BFS y DFS se eliminaron del proyecto.



 ## Lo necesario para compilar
 
**Requisitos.** Python 3 (las mediciones se hicieron con 3.14.11). El código solo usa la biblioteca estándar. Para el agente hace falta además tener [Ollama](https://ollama.com) instalado y en ejecución, con el modelo descargado:

```bash
ollama pull qwen2.5:0.5b-instruct
```


Dentro del agente se pueden escribir preguntas como `¿Cuál es la ruta de menor costo entre P y V?`, `¿Qué sucede si cambio el peso de D-F a 1000 entre P y V?` o `Analiza el código de dijkstra.py`, y `salir` para terminar.

