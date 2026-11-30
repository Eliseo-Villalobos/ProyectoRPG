"""Ilustraciones de los protagonistas, independientes de las reglas del juego."""
from pathlib import Path

from personajes import PERSONAJES
from PIL import Image

RETRATOS = Path(__file__).resolve().parent / "assets" / "pixel_art" / "personajes"
HOJAS_EXPRESIONES = RETRATOS / "expresiones"
EXPRESIONES = {
    "normal": "En calma", "feliz": "Alegre", "preocupado": "Preocupado",
    "asustado": "Asustado", "decidido": "Decidido",
}
CELDAS = {"feliz": (0, 0), "preocupado": (1, 0),
          "asustado": (0, 1), "decidido": (1, 1)}

# Contexto narrativo explícito: una ganancia no convierte un desastre en alegría.
ESCENAS_EXPRESION = {
    "feliz": "c1_09 c2_06 c2_13 t_03 t_04 t_05 t_08 g_09 f_retiro f_triunfo_limpio f_z_heroe f_z_negocio f_v_legal f_v_reinicio f_g_exito f_g_heroe",
    "preocupado": "c1_01 c2_14 c3_01 c3_02 c3_03 c3_07 c4_01 c4_02 c4_03 c4_06 c4_07 c4_07b c5_01 c5_02 c5_04 c5_05 f_canon f_fugitivo f_justicia f_redencion f_socios f_imperio f_v_pasado",
    "asustado": "c1_06 c1_07 c1_07b c2_02 c2_03 c2_09b c2_15 c2_16 c3_04 c3_05 c3_11 c4_04 c4_05 c4_08 c5_08 c5_11 v_05 v_06 v_07 f_congelado f_z_huida f_z_hielo game_over",
    "decidido": "c1_lib c3_13 c5_06 c5_07 c5_09 c5_10 t_01 t_02 z_06 z_08 z_09 v_09 g_06 f_venganza",
}
POR_ESCENA = {n: exp for exp, nodos in ESCENAS_EXPRESION.items() for n in nodos.split()}


def expresion_para(nodo, jugador, cambios=None):
    if jugador is None:
        return "normal"
    if jugador["vida"] <= 0:
        return "asustado"
    if nodo == "f_v_origen":
        return "feliz"
    if nodo in ("deuda_2", "deuda_3", "f_deuda"):
        return "asustado"
    if nodo in ("deuda_1", "f_confesion"):
        return "preocupado"
    if nodo in POR_ESCENA:
        return POR_ESCENA[nodo]
    if str(nodo).startswith("z_"):
        return "decidido" if str(nodo).startswith("z_c") else "asustado"
    if str(nodo).startswith(("c4_j", "c5_d", "c5_t", "c5_k")):
        return "preocupado"
    if str(nodo).startswith(("c4_p", "c4_f", "v_ft")):
        return "asustado"
    if str(nodo).startswith(("c5_r", "c5_s", "t_l", "v_col")):
        return "decidido"
    cambios = cambios or {}
    if cambios.get("vida", 0) < 0:
        return "asustado"
    if jugador["vida"] <= 25 or jugador["energia"] <= 15 or jugador.get("agotado"):
        return "preocupado"
    if cambios.get("dinero", 0) < 0 or cambios.get("energia", 0) <= -15:
        return "preocupado"
    if cambios.get("dinero", 0) > 0 or cambios.get("energia", 0) > 0:
        return "feliz"
    return "normal"


def cargar_sprite(clave, expresion="normal"):
    """Extraer una celda de la hoja 2×2; los pies se alinean al dibujarla."""
    hoja = HOJAS_EXPRESIONES / f"{clave}.png"
    if expresion in CELDAS and hoja.is_file():
        with Image.open(hoja) as im:
            col, fila = CELDAS[expresion]
            w, h = im.size
            imagen = im.convert("RGBA").crop((col*w//2, fila*h//2,
                                               (col+1)*w//2, (fila+1)*h//2))
    else:
        with Image.open(RETRATOS / f"{clave}.png") as im:
            imagen = im.convert("RGBA")
    caja = imagen.getchannel("A").getbbox()
    return imagen.crop(caja) if caja else imagen
DESCRIPCIONES = {
    "cocardo": "Comerciante con más deudas que pulpa.",
    "manzanuela": "Observadora, desconfiada y siempre tomando notas.",
    "melonie": "Resistente y lista para lo que venga.",
    "naranjo": "Pura energía y cero ahorros.",
}


def clave_jugador(jugador):
    if jugador is None:
        return None
    return next((clave for clave, datos in PERSONAJES.items()
                 if "es_" + clave in jugador["flags"]
                 or datos["nombre"] == jugador["nombre"]), None)
