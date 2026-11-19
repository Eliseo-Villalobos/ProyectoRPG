#DECLARACION DE LOS PERSONAJES JUGABLES
PERSONAJES = {
    "cocardo": {
        "nombre": "Cocardo",
        "vida": 100,
        "dinero": 500,       #dueño de la neveria: empieza con mas dinero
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
#DECLARACION DE FUNCIONES
#FUNCIONES DEL JUGADOR
def crear_jugador(clave_personaje):
    base=PERSONAJES[clave_personaje]
    return{
        "nombre": base["nombre"],
        "vida": base["vida"],
        "dinero": base["dinero"],
        "energia": base["energia"],
        "inventario": list(base["inventario"]),
        "flags": {"es_" + clave_personaje}
    }
def aplicar_efectos(jugador, efectos):
    for clave, valor in efectos.items():
        if clave == "item":
            jugador["inventario"].append(valor)
        elif clave == "flag":
            jugador["flags"].add(valor)
        else:
            jugador[clave] += valor

#FUNCION PARA VERFICAR SI EL JUGADOR CUMPLE CON LOS REQUSITOS PARA TOMAR ALGUNA OPCION
def cumple_requisito(jugador, opcion):
    req = opcion.get("requiere")
    return req is None or req in jugador["inventario"] or req in jugador["flags"]
