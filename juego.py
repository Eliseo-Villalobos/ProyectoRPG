#PROYECTO FINAL JUEGO RPG
from historia import historia
from personajes import crear_jugador, aplicar_efectos, cumple_requisito

#FUNCIONES PARA EL DESARROLLO DE A HISTORIA
#FUNCION PARA MOSTRAR EL NOMBRE CORRESPONDIENTE DEL PERSONAJE ELEGIDO
def formatear_texto(texto, jugador):
    if jugador is None:
        return texto
    return texto.replace("{nombre}", jugador["nombre"])

#FUNCION PARA FILTRAR LAS OPCIONES BLOQUEADAS Y MOSTRAR LAS OPCIONES QUE BAJO LA SITACUCION SI SE PUEDE TOMAR
def opciones_disponibles(historia, nodo, jugador):
    return [op for op in historia[nodo]["opciones"] if cumple_requisito(jugador, op)]

#FUNCION PARA PROCESAR LAS DECISIONES TOMADAS POR EL JUGADOR
def procesar_decision(historia, nodo, indice, jugador):
    opcion = opciones_disponibles(historia, nodo, jugador)[indice]
    if "personaje" in opcion: #decision inicial: elegir personaje
        jugador = crear_jugador(opcion["personaje"])
    else:
        aplicar_efectos(jugador, opcion.get("efectos", {}))

    siguiente = opcion["destino"]
    if jugador["vida"] <=0:
        siguiente = "game_over"
    return siguiente, opcion.get("resultado", ""), jugador

#FUNCION PARA COMPROBAR SI ES EN FINAL DE LA HISTORIA
def es_final(historia, nodo):
    return len(historia[nodo]["opciones"]) == 0

#FUNCIONES DE REVISION DE LA HISTORIA
def validar_historia(historia):
    errores = []
    for clave, nodo in historia.items():
        for op in nodo["opciones"]:
            if op.get("destino") not in historia:
                errores.append(f"Nodo {clave}: el destino {op.get('destino')!r} no existe")
        if nodo["opciones"] and all("requiere" in op for op in nodo["opciones"]):
            errores.append(f"Nodo {clave}: todas las opciones tienen requisito (el jugador podria atorarse)")
    return errores

def contar_decisiones(historia):
    return sum(1 for nodo in historia.values() if nodo["opciones"])

#FUNCIONES DE INTERFAZ DE MOMENTO EN CONSOLA
def mostrar_escena(texto, opciones, jugador):
    print("\n" + "=" * 50)
    if jugador is not None:
        print(f"{jugador['nombre']} | Vida: {jugador['vida']} | "
              f"Dinero: {jugador['dinero']} | Energia: {jugador['energia']}")
        print("-" * 50)
    print(formatear_texto(texto, jugador))
    for i, op in enumerate(opciones, start=1):
        print(f"  {i}. {formatear_texto(op['texto'], jugador)}")

def pedir_opcion(cantidad):
    while True:
        entrada = input("Elige una opcion: ")
        if entrada.isdigit() and 1 <= int(entrada) <= cantidad:
            return int(entrada) - 1                #convertimos a indice (desde 0)
        print("Opcion no valida, intenta de nuevo.")

def mostrar_resultado(resultado, jugador):
    if resultado:
        print(">> " + formatear_texto(resultado, jugador))

#CICLO PRINCIPAL
def jugar(historia):
    jugador = None        #todavia no existe: se crea en la primera decision
    nodo = 1
    while not es_final(historia, nodo):
        opciones = opciones_disponibles(historia, nodo, jugador)
        mostrar_escena(historia[nodo]["texto"], opciones, jugador)
        indice = pedir_opcion(len(opciones))
        nodo, resultado, jugador = procesar_decision(historia, nodo, indice, jugador)
        mostrar_resultado(resultado, jugador)
    mostrar_escena(historia[nodo]["texto"], [], jugador)

if __name__ == "__main__":
    errores = validar_historia(historia)
    if errores:
        print("La historia tiene errores:")
        for e in errores:
            print(" -", e)
    else:
        print(f"Historia cargada: {contar_decisiones(historia)} decisiones.")
        jugar(historia)

