# Integrante1: Samuel Mendoza Padilla – 2569299
# Integrante2: Samuel Zamora González – 2569223
# Integrante3: Johan Henao Toro – 2569195
# Docente: Luis Germán Toro Pareja


# Descripción del módulo: agente de consola que recibe preguntas en lenguaje natural,
# hace que Python calcule la respuesta (Dijkstra) y usa un modelo local (Ollama + Qwen)
# solo para explicar el resultado. La IA no calcula rutas ni costos.
# Se ejecuta con: python src/agente.py

# Librerías estándar de Python (no hay que instalar nada)
import json              # convertir datos a texto JSON y leerlos de vuelta
import re                # buscar patrones dentro de las frases (nodos, números, aristas)
import subprocess        # ejecutar pruebas.py como un programa aparte
import sys               # sys.executable: el mismo Python que está corriendo este archivo
import time              # medir el tiempo total de cada consulta
import urllib.error      # capturar el error cuando Ollama no está encendido
import urllib.request    # enviar la pregunta al servicio local de Ollama
from pathlib import Path # manejar rutas de archivos de forma sencilla

# Código propio del proyecto
from grafo import ARISTAS, construir_grafo, grafo   # aristas, constructor y grafo de 8 nodos
from dijkstra import dijkstra                       # algoritmo implementado por el grupo

# Dirección donde Ollama escucha en este mismo computador (localhost = esta máquina)
URL_OLLAMA = "http://localhost:11434/api/chat"
MODELO = "qwen2.5:0.5b-instruct"

# Carpeta donde está este archivo; sirve para encontrar dijkstra.py y pruebas.py
SRC = Path(__file__).resolve().parent

# Patrón de búsqueda: una letra mayúscula, un guion (normal o largo) y otra letra mayúscula.
# Reconoce aristas escritas como D-F o D–F.
PATRON_ARISTA = r"\b([A-Z])\s*[-–—]\s*([A-Z])\b"

# Reglas fijas que se le dan al modelo antes de cada pregunta.
# Evitan que invente números: solo debe explicar los datos que recibe.
REGLAS = (
    "Eres un asistente que explica resultados de rutas en un grafo ponderado. "
    "Responde en español, en pocas frases. Usa exclusivamente los datos que se te entregan. "
    "No calcules rutas ni costos por tu cuenta y no cambies ningún número."
)


# Descripción de la función: envía la pregunta y los datos calculados por Python al modelo
# local de Ollama y devuelve el texto que responde.
# Parámetros: pregunta -> texto escrito por el usuario;
#             contexto -> datos que el modelo debe usar (resultado de Dijkstra, código, etc.).
# Resultado esperado: texto con la explicación del modelo.
# Ejemplo: preguntar_modelo("¿Costo de P a V?", "{...costo: 1310...}") -> "El costo es 1310."
def preguntar_modelo(pregunta, contexto):
    # Paquete que se envía a Ollama: modelo, mensajes y opciones
    cuerpo = json.dumps({
        "model": MODELO,
        "stream": False,                                # recibir la respuesta completa de una vez
        "options": {"temperature": 0, "num_ctx": 8192, "num_predict": 1500, "repeat_penalty": 1.1},
        "messages": [
            {"role": "system", "content": REGLAS},      # las reglas fijas
            {"role": "user", "content": f"Pregunta: {pregunta}\n\n{contexto}"},
        ],
    }).encode("utf-8")                                  # texto -> bytes, para poder enviarlo

    peticion = urllib.request.Request(
        URL_OLLAMA, data=cuerpo, headers={"Content-Type": "application/json"}
    )
    # Espera hasta 300 s porque un modelo local puede tardar en responder
    with urllib.request.urlopen(peticion, timeout=300) as respuesta:
        # La respuesta llega como JSON; el texto del modelo está en message -> content
        return json.loads(respuesta.read().decode("utf-8"))["message"]["content"].strip()


# Descripción de la función: busca en una frase las palabras que son nodos del grafo.
# Parámetros: texto -> frase escrita por el usuario.
# Resultado esperado: lista de nodos en el orden en que aparecen en la frase.
# Ejemplo: nodos_en("ruta entre P y V") -> ["P", "V"]
def nodos_en(texto):
    # Parte la frase en palabras y se queda solo con las que son nodos (distingue mayúsculas)
    return [t for t in re.findall(r"[A-Za-z0-9]+", texto) if t in grafo]


# Descripción de la función: prepara los datos para una pregunta de ruta normal.
# El primer nodo de la frase es el origen y el segundo el destino.
# Parámetros: texto -> pregunta del usuario.
# Resultado esperado: texto con el resultado de Dijkstra en formato JSON.
# Lanza ValueError si en la frase no hay dos nodos.
# Ejemplo: contexto_ruta("ruta entre P y V") -> "...ruta P, B, D, F, V, costo 1310..."
def contexto_ruta(texto):
    nodos = nodos_en(texto)
    if len(nodos) < 2:
        raise ValueError("Indica el origen y el destino, por ejemplo: ruta de P a V.")
    # Python calcula; el modelo solo recibirá este resultado para explicarlo
    resultado = dijkstra(grafo, nodos[0], nodos[1])
    return "Resultado calculado por Python (JSON):\n" + json.dumps(resultado, ensure_ascii=False)


# Descripción de la función: prepara los datos para una pregunta de cambio de peso.
# Calcula la ruta con el grafo original y con una copia donde la arista tiene el peso nuevo.
# Parámetros: texto -> pregunta que incluye la arista, el nuevo peso, el origen y el destino.
# Resultado esperado: texto con los resultados "antes" y "después" en formato JSON.
# Lanza ValueError si la arista no existe o si falta el origen, el destino o el peso.
# Ejemplo: contexto_cambio("¿Qué pasa si cambio D-F a 1000 entre P y V?")
#          -> antes: P, B, D, F, V (1310); después: P, B, E, V (1370)
def contexto_cambio(texto):
    a, b = re.search(PATRON_ARISTA, texto).groups()       # extremos de la arista, por ejemplo D y F
    resto = re.sub(PATRON_ARISTA, " ", texto)             # frase sin "D-F" para no contarlos como nodos
    nodos = nodos_en(resto)                               # origen y destino de la ruta
    numeros = re.findall(r"\d+", resto)                   # el último número es el peso nuevo
    # Comprobar que la arista exista en el grafo original
    if not any({u, v} == {a, b} for u, v, _ in ARISTAS):
        raise ValueError(f"La arista {a}-{b} no existe en el grafo.")
    # No se asumen valores: si falta algo, se le pide al usuario
    if len(nodos) < 2 or not numeros:
        raise ValueError(f"Indica origen, destino y nuevo peso, por ejemplo: "
                         f"¿Qué sucede si cambio el peso de {a}-{b} a 1000 entre P y V?")
    nuevo = int(numeros[-1])
    # Copia de las aristas con el peso cambiado; el grafo original no se modifica
    aristas = [(u, v, nuevo if {u, v} == {a, b} else w) for u, v, w in ARISTAS]
    datos = {
        "arista_modificada": f"{a}-{b}",
        "peso_nuevo": nuevo,
        "antes": dijkstra(grafo, nodos[0], nodos[1]),
        "despues": dijkstra(construir_grafo(aristas), nodos[0], nodos[1]),
    }
    return "Resultados calculados por Python (JSON):\n" + json.dumps(datos, ensure_ascii=False)

# Descripción de la función: muestra el grafo antes de la primera consulta para que el usuario
# sepa qué nodos y aristas existen.
# Parámetros: ninguno.
# Resultado esperado: imprime una línea por nodo con sus vecinos y el peso de cada arista.
# Ejemplo: mostrar_contexto() imprime "  P: A(350)  B(520)" para el nodo P.
def mostrar_contexto():
    print("Grafo disponible (nodo: vecino(peso)). P es el origen y V el destino.")
    for nodo in grafo:
        # Vecinos del nodo: la otra punta de cada arista que lo contiene
        vecinos = [(v if u == nodo else u, w) for u, v, w in ARISTAS if nodo in (u, v)]
        print(f"  {nodo}: " + "  ".join(f"{n}({w})" for n, w in vecinos))

# Descripción de la función: prepara los datos para analizar el código de un archivo.
# Junta el código con el resultado de ejecutar pruebas.py para que el modelo los contraste.
# Parámetros: texto -> pregunta; puede incluir el nombre de un archivo .py de la carpeta src.
# Resultado esperado: texto con el código, el resultado de las pruebas y la petición de análisis.
# Lanza ValueError si el archivo indicado no existe.
# Ejemplo: contexto_codigo("analiza el código de dijkstra.py") -> "Código de dijkstra.py: ..."
def contexto_codigo(texto):
    m = re.search(r"[\w.-]+\.py", texto)
    # Si no se nombra ningún archivo, se analiza dijkstra.py
    archivo = SRC / (m.group() if m else "dijkstra.py")
    if not archivo.exists():
        raise ValueError(f"No encuentro el archivo {archivo.name} en {SRC}.")
    # Ejecuta pruebas.py como programa aparte y guarda lo que imprime (PASS/FAIL)
    pruebas = subprocess.run([sys.executable, str(SRC / "pruebas.py")],
                             capture_output=True, text=True, cwd=str(SRC))
    return (
        f"Código de {archivo.name}:\n{archivo.read_text(encoding='utf-8')}\n\n"
        f"Resultado de las pruebas de Python:\n{pruebas.stdout}{pruebas.stderr}\n\n"
        "Analiza la estructura, la lógica, las condiciones de funcionamiento y los posibles "
        "errores del código, y contrasta tus observaciones con las pruebas."
    )


# Descripción de la función: decide qué tipo de pregunta es, prepara los datos con la función
# correspondiente, consulta al modelo y mide el tiempo total.
# Parámetros: texto -> pregunta del usuario.
# Resultado esperado: tupla (respuesta, milisegundos). Si falta información, la respuesta
# es el mensaje que pide el dato que falta.
# Ejemplo: consultar("ruta entre P y V") -> ("La ruta de menor costo es P, B, D, F, V...", 1520.3)
def consultar(texto):
    inicio = time.perf_counter()    # arranca el cronómetro
    try:
        # El orden importa: primero código, luego cambio de peso, y si no, ruta normal
        if re.search(r"c[oó]digo|\.py\b", texto.lower()):
            contexto = contexto_codigo(texto)
        elif re.search(PATRON_ARISTA, texto):
            contexto = contexto_cambio(texto)
        else:
            contexto = contexto_ruta(texto)
        respuesta = preguntar_modelo(texto, contexto)
    except ValueError as error:
        # Faltó información: se devuelve el mensaje de aviso en lugar de la respuesta del modelo
        respuesta = str(error)
    return respuesta, (time.perf_counter() - inicio) * 1000   # segundos -> milisegundos


# Descripción de la función: interfaz de consola. Lee preguntas hasta que se escriba "salir".
# Parámetros: ninguno.
# Resultado esperado: imprime la respuesta del agente y el tiempo total de cada consulta.
def main():
    print(f"Agente local ({MODELO}). Escribe 'salir' para terminar.")
    mostrar_contexto()
    while True:
        try:
            texto = input("\nConsulta> ").strip()
        except (EOFError, KeyboardInterrupt):    # Ctrl+C o cierre de la consola
            break
        if texto.lower() in ("salir", "exit"):
            break
        if not texto:                            # línea vacía: volver a preguntar
            continue
        try:
            respuesta, ms = consultar(texto)
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            # Ollama apagado o sin responder: aviso corto en vez de un error largo
            print("No se pudo conectar con Ollama en localhost:11434. Verifica que esté en ejecución.")
            continue
        print(f"\n{respuesta}\n\nTiempo total del agente: {ms:.1f} ms")


# Solo abre la consola si se ejecuta este archivo directamente;
# si otro archivo hace "import agente", no se abre.
if __name__ == "__main__":
    main()