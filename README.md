# Mini Proyecto Discretas

Proyecto de Matemáticas Discretas II, Laboratorio 5, de la Universidad del Valle seccional Tuluá.

## Integrantes

- Samuel Mendoza Padilla – 2569299
- Samuel Zamora González – 2569223
- Johan Henao Toro – 2569195

Docente: Luis Germán Toro Pareja

## De qué trata

En este proyecto buscamos la ruta más corta desde el campus Príncipe hasta el campus Villa Campestre. Para eso hicimos un grafo con 8 nodos o puntos, que son: P, A, B, C, D, E, F y V, y 13 caminos o aristas. Para los pesos que hay entre los nodos nos inventamos datos para el ejercicio.

Hicimos el algoritmo de Dijkstra desde cero en dos versiones: una normal y otra con heapq. También medimos lo que se demoraba cada una en grafos de 8, 50, 100 y 500 nodos, y armamos un agente de IA local que explica los resultados. La IA no calcula nada: Python hace las cuentas y la IA solo las explica.

Con el grafo original, la ruta más corta de P a V es P → B → D → F → V y cuesta 1310.

## Qué hay en cada carpeta

**Carpeta `src` (el código):**

- `grafo.py`: el grafo del ejercicio.
- `dijkstra.py`: el algoritmo de Dijkstra, normal y con heapq.
- `pruebas.py`: las pruebas para revisar que Dijkstra funcione bien.
- `experimentos.py`: mide los tiempos.
- `agente.py`: el agente de IA que se usa desde la consola.

**Carpeta `docs` (los documentos):**

- `InformeFinal.md`: el informe final del proyecto.
- `solucion_manual.md`: Dijkstra resuelto a mano, con la tabla de iteraciones.
- `algoritmos_conceptual.md`: explicación corta de Kruskal, Prim, Fleury y flujo máximo.
- `documentacion_kruskal_prim_fleury_flujo.md`: la explicación completa de esos cuatro algoritmos, con ejemplos.

**Carpeta `datos` (los resultados):**

- `Grafo.png`: la imagen del grafo del ejercicio.
- `Datos_prueba-Dijkstra.xlsx`: los tiempos medidos y el hardware del computador.
- `grafica_tiempos.png`: la gráfica de los tiempos.
- `PruebasDeAgente.xlsx`: las consultas que le hicimos al agente y si respondió bien.
- `evidencia_analisis_dijkstra.txt`: el análisis que hizo el agente de nuestro código.

## Qué hay que instalar

1. Python 3, que se descarga de https://www.python.org/downloads/ (el código no necesita ninguna otra librería).
2. Ollama, que se descarga de https://ollama.com/download. Solo se necesita para el agente.
3. El modelo `qwen2.5:0.5b-instruct`. Con Ollama instalado, se escribe en la terminal `ollama pull qwen2.5:0.5b-instruct` y se espera a que termine de descargar.

## Cómo se ejecuta

Hay que abrir la terminal dentro de la carpeta principal del proyecto (la que tiene `src`, `docs` y `datos`) y escribir `python` seguido de la ruta del archivo que se quiere correr:

- `python src/grafo.py` muestra el grafo y revisa que esté bien armado.
- `python src/dijkstra.py` calcula la ruta de P a V y muestra el costo, las distancias y los predecesores.
- `python src/pruebas.py` corre las 12 pruebas y dice cuáles pasaron.
- `python src/experimentos.py` mide los tiempos.
- `python src/agente.py` abre el agente. Antes hay que tener Ollama prendido.

## Cómo usar el agente

Cuando se abre el agente se pueden escribir preguntas normales, por ejemplo:

- ¿Cuál es la ruta de menor costo entre P y V?
- ¿Qué sucede si cambio el peso de D-F a 1000 entre P y V?
- Analiza el código de dijkstra.py

Para cerrarlo se escribe `salir`. Si Ollama no está prendido, el agente avisa que no se pudo conectar.

## Cosas para tener en cuenta

- Los grafos de 50, 100 y 500 nodos se generan al azar, pero con una semilla fija, así que siempre salen iguales.
- Los tiempos cambian según el computador. El que usamos está anotado en el archivo de Excel de los tiempos.
- El agente es un modelo pequeño y a veces se equivoca, por eso en las pruebas del agente no acertó todas las respuestas.
