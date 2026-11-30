#PROYECTO FINAL JUEGO RPG - FRUTINOVELA
#ARCHIVO DE PERSONAJES: datos de los personajes jugables y funciones del jugador

#DECLARACION DE LOS PERSONAJES JUGABLES (estadisticas iniciales)
#La vida inicial tambien es la vida maxima de cada personaje.
PERSONAJES = {
    "cocardo": {
        "nombre": "Cocardo",
        "vida": 100,
        "dinero": 500,       #empieza con mas dinero
        "energia": 60,
        "inventario": ["llaves de la neveria", "congelador"],
    },
    "manzanuela": {
        "nombre": "Manzanuela",
        "vida": 90,
        "dinero": 200,
        "energia": 80,
        "inventario": ["libreta de pistas"],
    },
    "melonie": {
        "nombre": "Melonie",
        "vida": 120,         #mas resistente
        "dinero": 100,
        "energia": 70,
        "inventario": ["telefono"],
    },
    "naranjo": {
        "nombre": "Naranjo",
        "vida": 100,
        "dinero": 50,
        "energia": 100,      #el mas energico, pero el mas pobre
        "inventario": ["copia de las llaves de la neveria", "bicicleta"],
    },
}

ENERGIA_MAX = 100

#FUNCION PARA CREAR UN JUGADOR NUEVO A PARTIR DEL PERSONAJE ELEGIDO
def crear_jugador(clave_personaje):
    base = PERSONAJES[clave_personaje]
    return {
        "nombre": base["nombre"],
        "vida": base["vida"],
        "vida_max": base["vida"],
        "dinero": base["dinero"],               #si queda negativo, es deuda
        "energia": base["energia"],
        "inventario": list(base["inventario"]), #copia de la lista
        "flags": {"es_" + clave_personaje},
        #Contadores que usa el motor:
        "decisiones": 0,          #decisiones tomadas en la partida
        "turnos_en_deuda": 0,     #decisiones seguidas con dinero negativo
        "nivel_deuda": 0,         #cuantas veces han venido los cobradores
        "agotado": False,         #True cuando la energia llego a 0
        "ultimo_uso": {},         #en que decision uso cada accion fija (comer, dormir...)
    }

#FUNCION PARA APLICAR LAS CONSECUENCIAS DE UNA DECISION AL JUGADOR
def aplicar_efectos(jugador, efectos):
    #Si hay reinicio de tiempo se aplica primero, para no borrar los efectos nuevos
    for clave, valor in sorted(efectos.items(), key=lambda e: e[0] != "reiniciar_tiempo"):
        if clave == "item":
            jugador["inventario"].append(valor)
        elif clave == "flag":
            jugador["flags"].add(valor)
        elif clave == "liberar_frutas":          #ya nadie sigue congelado
            jugador["flags"] = {f for f in jugador["flags"] if not f.startswith("congelo_")}
        elif clave == "reiniciar_tiempo":        #se borra lo que paso en esa linea del tiempo
            jugador["flags"] = {f for f in jugador["flags"] if f.startswith("es_")}
            jugador["flags"].add("viajo_en_el_tiempo")
        elif clave == "saldar_deuda":
            jugador["dinero"] = max(jugador["dinero"], 0)
        else:
            jugador[clave] += valor
    #Limites: la vida no pasa del maximo y la energia queda entre 0 y 100.
    #El dinero SI puede quedar negativo: eso es deuda.
    jugador["vida"] = min(jugador["vida"], jugador["vida_max"])
    jugador["energia"] = max(0, min(jugador["energia"], ENERGIA_MAX))

#FUNCION PARA VERIFICAR SI EL JUGADOR CUMPLE CON LOS REQUISITOS DE UNA OPCION
def tiene(jugador, cosa):
    return cosa in jugador["inventario"] or cosa in jugador["flags"]

def cumple_requisito(jugador, opcion):
    req = opcion.get("requiere")
    bloq = opcion.get("bloquea")
    din = opcion.get("requiere_dinero")
    if req is None and bloq is None and din is None:
        return True
    if jugador is None:          #todavia no se elige personaje
        return False
    if req is not None and not tiene(jugador, req):
        return False
    if bloq is not None and tiene(jugador, bloq):   #la opcion se oculta si ya tienes eso
        return False
    if din is not None and jugador["dinero"] < din:
        return False
    return True