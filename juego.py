#PROYECTO FINAL JUEGO RPG - FRUTINOVELA
#ARCHIVO PRINCIPAL: motor del juego y ciclo principal (este es el que se ejecuta)
from finales import (RUTA_FINALES, cargar_finales as _cargar_finales,
                     guardar_final as _guardar_final)
from historia import historia, INTRODUCCION
from personajes import crear_jugador, aplicar_efectos, cumple_requisito

#REGLAS DEL JUEGO (ajustables)
TURNOS_PARA_COBRO = 6      #decisiones seguidas con deuda antes de que vengan los cobradores
ENERGIA_DIGNA = 25         #energia para dejar de estar agotado
DANO_AGOTAMIENTO = 5       #vida que se pierde por decision mientras estas agotado

#LUGARES: el juego sabe donde esta el jugador por el prefijo o el nombre del nodo
CARCEL = {"c5_01", "c5_02", "c5_03", "c5_04", "c5_05", "c5_06"}
FUGA = {"c4_08", "c5_07", "c5_08", "c5_09", "c5_10", "c5_11"}

def contexto(nodo):
    n = str(nodo)
    if n in CARCEL or n.startswith(("c5_d", "c5_t", "c5_k")):
        return "carcel"
    if n in FUGA or n.startswith(("c4_f", "c5_r", "c5_s")):
        return "fugitivo"
    if n.startswith("z_"):
        return "zombie"
    if n.startswith("v_"):
        return "tiempo"
    return "pueblo"

#ACCIONES FIJAS (comer, trabajar, dormir, curarse) segun el lugar.
#"espera" = decisiones que deben pasar antes de repetir la accion.
#"si" = condicion para que aparezca.
def _acc(accion, texto, resultado, efectos, si, espera=0, dinero=None):
    a = {"accion": accion, "texto": texto, "resultado": resultado, "efectos": efectos,
         "si": si, "espera": espera, "destino": None}
    if dinero:
        a["requiere_dinero"] = dinero
    return a

CANSADO = lambda j: j["energia"] < 60
HERIDO = lambda j: j["vida"] < j["vida_max"]
ENDEUDADO = lambda j: j["dinero"] < 0
SIEMPRE = lambda j: True

ACCIONES = {
    "pueblo": [
        _acc("comer", "[Descanso] Comprar algo de comer (25 monedas, +30 energia)", "Te comes unos tacos de papa. Recuperas fuerzas.",
             {"dinero": -25, "energia": 30}, SIEMPRE, dinero=25),
        _acc("trabajar", "[Trabajo] Hacer un turno extra en el mercado (+50 monedas, -25 energia)", "Cargas cajas de fruta toda la tarde. Te pagan 50 monedas.",
             {"dinero": 50, "energia": -25}, ENDEUDADO),
        _acc("dormir", "[Descanso] Dormir un rato (+40 energia)", "Duermes como tronco.",
             {"energia": 40}, CANSADO, espera=6),
        _acc("curar", "[Salud] Ir a la Cruz Roja de Frutilandia (40 monedas, +30 vida)", "Te vendan, te ponen una curita de colores y te cobran.",
             {"dinero": -40, "vida": 30}, HERIDO, espera=4, dinero=40),
    ],
    "carcel": [
        _acc("comer", "[Descanso] Comprar comida extra en la tiendita de la carcel (15 monedas, +25 energia)", "Unas galletas rancias. Algo es algo.",
             {"dinero": -15, "energia": 25}, SIEMPRE, dinero=15),
        _acc("trabajar", "[Trabajo] Trabajar en la lavanderia de la carcel (+30 monedas, -20 energia)", "Doblas sabanas hasta que te sangran los dedos.",
             {"dinero": 30, "energia": -20}, ENDEUDADO),
        _acc("dormir", "[Descanso] Dormir en tu litera (+40 energia)", "Don Tamarindo ronca, pero duermes.",
             {"energia": 40}, CANSADO, espera=6),
        _acc("curar", "[Salud] Ir a la enfermeria (+20 vida)", "La enfermera te pone alcohol sin avisar.",
             {"vida": 20}, HERIDO, espera=8),
    ],
    "fugitivo": [
        _acc("comer", "[Descanso] Comprar pan en una tiendita escondida (20 monedas, +25 energia)", "Comes con la gorra hasta las cejas.",
             {"dinero": -20, "energia": 25}, SIEMPRE, dinero=20),
        _acc("trabajar", "[Trabajo] Trabajar de jornalero sin dar tu nombre (+40 monedas, -25 energia)", "Nadie pregunta quién eres. Te pagan en efectivo.",
             {"dinero": 40, "energia": -25}, ENDEUDADO),
        _acc("dormir", "[Descanso] Dormir escondido (+30 energia)", "Duermes con un ojo abierto.",
             {"energia": 30}, CANSADO, espera=6),
        _acc("curar", "[Salud] Curarte con lo que tengas (+10 vida)", "Te vendas con un trapo. Arde, pero funciona.",
             {"vida": 10}, HERIDO, espera=8),
    ],
    "zombie": [   #en el apocalipsis no hay dinero que valga
        _acc("comer", "[Descanso] Comer de las provisiones del grupo (+20 energia)", "Una lata de frijoles fría. Sabe a gloria.",
             {"energia": 20}, CANSADO, espera=4),
        _acc("dormir", "[Descanso] Dormir mientras otro vigila (+35 energia)", "Piñón hace guardia. Duermes a ratos.",
             {"energia": 35}, CANSADO, espera=6),
        _acc("curar", "[Salud] Vendarte las heridas (+15 vida)", "Rompes una camiseta para hacer vendas.",
             {"vida": 15}, HERIDO, espera=8),
    ],
    "tiempo": [
        _acc("comer", "[Descanso] Comprar comida de esta epoca (25 monedas, +30 energia)", "No sabes qué es, pero llena.",
             {"dinero": -25, "energia": 30}, SIEMPRE, dinero=25),
        _acc("trabajar", "[Trabajo] Hacer trabajos de esta epoca (+40 monedas, -25 energia)", "Nadie entiende tu forma de hablar, pero te pagan.",
             {"dinero": 40, "energia": -25}, ENDEUDADO),
        _acc("dormir", "[Descanso] Dormir donde puedas (+35 energia)", "Sueñas con el túnel de hielo.",
             {"energia": 35}, CANSADO, espera=6),
        _acc("curar", "[Salud] Buscar un curandero (30 monedas, +25 vida)", "Te untan algo verde. Huele horrible, pero cura.",
             {"dinero": -30, "vida": 25}, HERIDO, espera=6, dinero=30),
    ],
}

#Lugares donde Don Mango NO puede cobrar (la cuenta de deuda se pausa)
SIN_COBROS = {"zombie", "tiempo"}

# Escenas en las que no hay tiempo para comer, dormir, trabajar o ir al médico.
SIN_ACCIONES = {
    "c1_06", "c1_07", "c1_07b", "c2_02", "c2_03", "c2_05", "c2_09b", "c2_12",
    "c3_04", "c3_05", "c3_11", "c4_04", "c4_05", "c4_p1", "c4_p2", "c4_p3", "c4_p4",
    "c4_j1", "c4_j2", "c4_j3", "c4_j4", "c4_j5", "c4_j6", "c4_07b",
    "c5_06", "c5_r2", "c5_08", "c5_09", "c5_10", "c5_11",
    "z_r3", "z_06", "z_07", "z_08", "z_c3", "z_c4", "z_c5", "z_09",
    "v_05", "v_ft4", "v_09", "v_80_4",
}

#FUNCIONES PARA EL DESARROLLO DE LA HISTORIA
#FUNCION PARA MOSTRAR EL NOMBRE DEL PERSONAJE Y LA DEUDA EN LOS TEXTOS
def formatear_texto(texto, jugador):
    if jugador is None:
        return texto
    texto = texto.replace("{nombre}", jugador["nombre"])
    return texto.replace("{deuda}", str(abs(jugador["dinero"])))

def es_evento(nodo):
    return str(nodo).startswith("deuda_")

#FUNCION PARA SABER QUE ACCIONES FIJAS PUEDE USAR EL JUGADOR EN ESTE LUGAR
def acciones_disponibles(historia, nodo, jugador):
    if jugador is None or nodo in SIN_ACCIONES or es_evento(nodo) or es_final(historia, nodo):
        return []
    disponibles = []
    for acc in ACCIONES[contexto(nodo)]:
        ultima = jugador["ultimo_uso"].get(acc["accion"], -99)
        if (cumple_requisito(jugador, acc) and acc["si"](jugador)
                and jugador["decisiones"] - ultima >= acc["espera"]):
            disponibles.append(acc)
    return disponibles

#FUNCION PARA FILTRAR LAS OPCIONES BLOQUEADAS
def opciones_disponibles(historia, nodo, jugador):
    opciones = [op for op in historia[nodo]["opciones"] if cumple_requisito(jugador, op)]
    #Cansancio: se ocultan las opciones que cuestan mas energia de la que tienes,
    #salvo que queden menos de 2 (entonces el jugador tiene que forzarse).
    if jugador is not None:
        posibles = [op for op in opciones
                    if -op.get("efectos", {}).get("energia", 0) <= jugador["energia"]]
        if len(posibles) >= min(2, len(opciones)):   #siempre quedan al menos 2 opciones
            opciones = posibles
    return opciones + acciones_disponibles(historia, nodo, jugador)

#FUNCION PARA REVISAR DEUDA Y AGOTAMIENTO DESPUES DE CADA DECISION
def revisar_estado(jugador, siguiente, historia):
    avisos = []
    #Agotamiento
    if jugador["energia"] == 0:
        jugador["agotado"] = True
    elif jugador["energia"] >= ENERGIA_DIGNA:
        jugador["agotado"] = False
    if jugador["agotado"]:
        jugador["vida"] -= DANO_AGOTAMIENTO
        avisos.append(f"Estás agotado: pierdes {DANO_AGOTAMIENTO} de vida. Come algo o duerme.")
    # Pagar liquida la deuda incluso cuando los cobros están pausados.
    if jugador["dinero"] >= 0:
        jugador["turnos_en_deuda"] = 0
        jugador["nivel_deuda"] = 0
        return siguiente, avisos
    #Deuda (se pausa donde Don Mango no puede cobrar o si trabaja para ti)
    if contexto(siguiente) in SIN_COBROS or "mango_esclavo" in jugador["flags"]:
        return siguiente, avisos
    if jugador["dinero"] < 0:
        jugador["turnos_en_deuda"] += 1
        avisos.append(f"Debes {abs(jugador['dinero'])} monedas a Don Mango.")
        llega_cobro = jugador["turnos_en_deuda"] >= TURNOS_PARA_COBRO
        if llega_cobro and not es_final(historia, siguiente) and not es_evento(siguiente):
            jugador["turnos_en_deuda"] = 0
            jugador["nivel_deuda"] += 1
            if jugador["nivel_deuda"] > 3:
                return "f_deuda", avisos          #ya te advirtieron tres veces
            jugador["regreso"] = siguiente         #a donde ibas antes del cobro
            siguiente = f"deuda_{jugador['nivel_deuda']}"
    return siguiente, avisos

#FUNCION PARA PROCESAR LA DECISION TOMADA POR EL JUGADOR
def procesar_decision(historia, nodo, indice, jugador):
    opcion = opciones_disponibles(historia, nodo, jugador)[indice]
    if "personaje" in opcion:                 #decision inicial: elegir personaje
        return opcion["destino"], opcion["resultado"], crear_jugador(opcion["personaje"])

    aplicar_efectos(jugador, opcion.get("efectos", {}))
    jugador["decisiones"] += 1

    if "accion" in opcion:                    #accion fija: te quedas en la misma escena
        siguiente = nodo
        jugador["ultimo_uso"][opcion["accion"]] = jugador["decisiones"]
    elif opcion["destino"] == "REGRESO":      #termina un evento de deuda
        siguiente = jugador.pop("regreso")
    else:
        siguiente = opcion["destino"]

    siguiente, avisos = revisar_estado(jugador, siguiente, historia)
    if jugador["vida"] <= 0:
        siguiente = "f_deuda" if es_evento(nodo) else "game_over"
    resultado = " ".join([opcion.get("resultado", "")] + avisos).strip()
    return siguiente, resultado, jugador

#FUNCION PARA COMPROBAR SI ES UN FINAL DE LA HISTORIA
def es_final(historia, nodo):
    return len(historia[nodo]["opciones"]) == 0

#FUNCIONES DE REVISION DE LA HISTORIA
def validar_historia(historia):
    """Regresa una lista de errores (vacia si todo esta bien)."""
    errores = []
    for clave, nodo in historia.items():
        for op in nodo["opciones"]:
            if op.get("destino") != "REGRESO" and op.get("destino") not in historia:
                errores.append(f"Nodo {clave}: el destino {op.get('destino')!r} no existe")
        condicionales = ("requiere", "requiere_dinero", "bloquea")
        libres = [op for op in nodo["opciones"] if not any(c in op for c in condicionales)]
        if nodo["opciones"] and len(libres) < 2:
            errores.append(f"Nodo {clave}: tiene menos de 2 opciones sin condiciones")
    return errores

def contar_decisiones(historia):
    return sum(1 for nodo in historia.values() if nodo["opciones"])

#FINALES DESBLOQUEADOS (se guardan en un archivo junto al juego)
ARCHIVO_FINALES = RUTA_FINALES

def lista_de_finales(historia):
    return [k for k, n in historia.items() if not n["opciones"]]

def cargar_finales():
    return _cargar_finales(ARCHIVO_FINALES)

def guardar_final(final):
    return _guardar_final(final, ARCHIVO_FINALES)

def nombre_final(historia, final):
    texto = historia[final]["texto"]
    if texto.startswith("FINAL:"):
        return texto.split(".")[0].replace("FINAL: ", "")    #"FINAL: JUSTICIA. ..." -> "JUSTICIA"
    return "GAME OVER"

#FUNCIONES DE INTERFAZ (DE MOMENTO EN CONSOLA)
def pausa():
    input("\n(Presiona Enter para continuar...)")

def mostrar_introduccion():
    for pagina in INTRODUCCION:
        print("\n" + "=" * 60)
        print(pagina)
        pausa()

def mostrar_instrucciones():
    print("\n" + "=" * 60)
    print("COMO JUGAR\n")
    print("- En cada escena escribe el NUMERO de la opcion que quieres y presiona Enter.")
    print("- Tus decisiones cambian la historia: hay 5 lineas distintas y mas de 20 finales.")
    print("- Arriba ves tu Vida, Dinero y Energia.")
    print("  * Si tu dinero queda negativo, le debes a Don Mango y vendran a cobrarte.")
    print("  * Si tu energia llega a 0, quedas agotado y pierdes vida en cada decision.")
    print("- Las opciones [Descanso], [Trabajo] y [Salud] sirven para recuperarte.")
    print("  No avanzan la historia.")
    print("- Algunas opciones solo aparecen si tienes un objeto, dinero suficiente")
    print("  o si hiciste algo antes.")
    pausa()

def mostrar_rutas(historia):
    finales = lista_de_finales(historia)
    obtenidos = cargar_finales()
    print("\n" + "=" * 60)
    print(f"FINALES DESBLOQUEADOS: {len(obtenidos & set(finales))} de {len(finales)}\n")
    for final in finales:
        marca = "[X]" if final in obtenidos else "[ ]"
        nombre = nombre_final(historia, final) if final in obtenidos else "???"
        print(f"  {marca} {nombre}")
    pausa()

def mostrar_escena(texto, opciones, jugador):
    print("\n" + "=" * 60)
    if jugador is not None:
        estado = " | AGOTADO" if jugador["agotado"] else ""
        print(f"{jugador['nombre']} | Vida: {jugador['vida']}/{jugador['vida_max']} | "
              f"Dinero: {jugador['dinero']} | Energia: {jugador['energia']}{estado} | "
              f"Decisiones: {jugador['decisiones']}")
        print("-" * 60)
    print(formatear_texto(texto, jugador))
    for i, op in enumerate(opciones, start=1):
        print(f"  {i}. {formatear_texto(op['texto'], jugador)}")

def pedir_opcion(cantidad):
    """Pide un numero entre 1 y cantidad. Regresa el indice (desde 0). Nunca truena."""
    while True:
        entrada = input(f"Elige una opcion (1-{cantidad}): ").strip()
        if entrada.isascii() and entrada.isdecimal() and len(entrada) <= len(str(cantidad)):
            numero = int(entrada)
            if 1 <= numero <= cantidad:
                return numero - 1
        print(f"Opcion no valida. Escribe un numero del 1 al {cantidad}.")

def mostrar_resultado(resultado, jugador):
    if resultado:
        print(">> " + formatear_texto(resultado, jugador))

#CICLO PRINCIPAL DE UNA PARTIDA
def jugar(historia):
    mostrar_introduccion()
    jugador = None        #todavia no existe: se crea en la primera decision
    nodo = 1
    while not es_final(historia, nodo):
        opciones = opciones_disponibles(historia, nodo, jugador)
        mostrar_escena(historia[nodo]["texto"], opciones, jugador)
        indice = pedir_opcion(len(opciones))
        nodo, resultado, jugador = procesar_decision(historia, nodo, indice, jugador)
        mostrar_resultado(resultado, jugador)
    mostrar_escena(historia[nodo]["texto"], [], jugador)
    try:
        finales = guardar_final(nodo)
    except OSError:
        print("No se pudo guardar el registro de finales. La partida sí terminó.")
        finales = cargar_finales()
    total = len(lista_de_finales(historia))
    print(f"\nTomaste {jugador['decisiones']} decisiones. "
          f"Llevas {len(finales & set(lista_de_finales(historia)))} de {total} finales desbloqueados.")
    return nodo

#MENU PRINCIPAL (seleccion multiple con match-case)
def menu_principal(historia):
    while True:
        print("\n" + "=" * 60)
        print("            F R U T I N O V E L A")
        print("=" * 60)
        print("  1. Jugar")
        print("  2. Como jugar")
        print("  3. Finales desbloqueados")
        print("  4. Salir")
        match pedir_opcion(4) + 1:
            case 1:
                otra_vez = True
                while otra_vez:                      #permite volver a jugar
                    jugar(historia)
                    print("\nQuieres volver a jugar?")
                    print("  1. Si, otra partida")
                    print("  2. Volver al menu principal")
                    print("  3. Salir del juego")
                    match pedir_opcion(3) + 1:
                        case 1:
                            otra_vez = True
                        case 2:
                            otra_vez = False
                        case 3:
                            print("\nGracias por jugar Frutinovela.")
                            return
            case 2:
                mostrar_instrucciones()
            case 3:
                mostrar_rutas(historia)
            case 4:
                break
    print("\nGracias por jugar Frutinovela.")

if __name__ == "__main__":
    errores = validar_historia(historia)
    if errores:
        print("La historia tiene errores:")
        for e in errores:
            print(" -", e)
    else:
        print(f"Historia cargada: {contar_decisiones(historia)} decisiones.")
        try:
            menu_principal(historia)
        except (KeyboardInterrupt, EOFError):     #si el usuario cierra con Ctrl+C
            print("\n\nJuego cerrado. Hasta pronto.")
