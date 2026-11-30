"""Fondos reutilizables por escena; no altera las reglas de la historia."""
from pathlib import Path

FONDOS = Path(__file__).resolve().parent / "assets" / "pixel_art" / "fondos"
NOMBRES = {
    "mercado": "Frutilandia", "neveria": "La nevería",
    "sotano": "El secreto bajo cero", "prision": "Tras las rejas",
    "hielo": "Frutilandia bajo cero", "tiempo": "Más allá de −273°",
    "callejon": "Un trato en las sombras", "almacen": "El almacén abandonado",
    "tribunal": "El juicio de Frutilandia", "cocina_prision": "La cocina de la prisión",
    "neveria_noche": "La nevería después del cierre", "caldera": "La caldera municipal",
    "futuro": "Frutilandia · Año 3026", "era_hielo": "La Era de Hielo",
    "playa": "Lejos de Frutilandia", "concurso": "El gran concurso gastronómico",
    "taqueria": "La taquería", "karaoke": "Canta y no llores",
    "aguas_frescas": "El puesto de aguas frescas", "laboratorio": "Laboratorio de Pitahaya",
    "aldea_1726": "Frutilandia · 1726", "pista_1986": "Pista de patines · 1986",
    "museo_2076": "Museo del Crono-3000 · 2076", "plaza_2076": "Frutilandia · 2076",
    "base_resistencia": "La base de la resistencia", "iglesia_refugio": "La iglesia refugio",
    "ferreteria": "La ferretería de Don Jícama", "supermercado": "Supermercado El Racimo",
    "vagon_abandonado": "El vagón abandonado", "huerto": "El huerto de Don Membrillo",
    "puente": "El puente del río", "restaurante": "El restaurante de Don Aguacate",
}

# Las excepciones permiten afinar escenas sin tocar los datos narrativos.
GRUPOS = {
    "mercado": "c1_01 c1_02 c1_03 c4_05 t_05 t_06 v_02 v_03 v_04 f_v_legal f_v_pasado f_v_reinicio f_g_exito f_g_heroe",
    "sotano": "c1_04 c1_06 c1_07 c1_07b c1_pol c1_lib c1_08 c1_08c c2_02 c2_03 c2_05 c2_09b c2_12 c2_16 c3_04 c3_05 c3_06 c3_07 c3_11 c3_13 c5_08 c5_09 c5_10 c5_11 g_06 v_09 f_venganza f_congelado",
    "prision": "c4_07 c5_01 c5_02 c5_04 c5_05 c5_06 f_canon f_justicia f_redencion",
    "hielo": "f_z_huida f_z_hielo f_z_heroe f_z_negocio",
    "tiempo": "v_01 v_05",
    "callejon": "c3_08",
    "almacen": "c4_01 c4_02 c4_08",
    "tribunal": "c4_07b",
    "cocina_prision": "c5_03",
    "neveria_noche": "c2_15 c5_07",
    "caldera": "z_08 z_09",
    "futuro": "v_06 v_07",
    "era_hielo": "v_08",
    "playa": "f_retiro",
    "concurso": "g_08 g_09",
}
# Escenas de la ampliación: se reutiliza el arte existente por lugar.
AMPLIACION = {
    "mercado": "c1_m1 c1_m2 c1_m3 c1_d2 c2_p4 c2_mo1 c2_fin2 c3_c4 c4_p1 c4_p2 c4_p3 c4_p4 c4_f2 c4_f3 t_s1 t_s3 t_s4 t_c1 t_c2 t_c3 t_c4 z_a1 z_a2 z_a3 z_a4 z_a5 v_fu1 v_fu2 f_v_origen",
    "neveria_noche": "c1_m4 c1_m5 c2_li4 c3_v4 c5_r1 c5_r4 t_c5 v_80_3",
    "almacen": "c1_l1 c1_l2 c1_l3 c4_f1 c4_f4 c4_f6 c5_r3 c5_r5 z_r1 z_r2 z_p1 z_p2 z_p3 z_p4",
    "sotano": "c1_r3 c2_p3 c2_luz1 c3_s1 c3_s3 c3_x2 c3_x3 c3_lib g_rec c5_s3 t_l1 t_l2 t_l3 t_l4 t_l5 v_80_4 v_80_5 v_fu3 v_fu4 v_fu5 v_fu6",
    "callejon": "c2_mo2 c2_mo3 c5_r2 deuda_1 deuda_2 deuda_3 f_deuda",
    "prision": "c5_d2 c5_d3 c5_d4 c5_d5 c5_t1 c5_t2 c5_k3 c5_k4 f_confesion",
    "cocina_prision": "c5_d1 c5_k1 c5_k2",
    "tribunal": "c4_j1 c4_j2 c4_j3 c4_j4 c4_j5 c4_j6",
    "hielo": "z_r3 z_r4 z_r5 z_p5 z_s1 z_s2 z_s3 z_s4 z_s5",
    "caldera": "z_c1 z_c2 z_c3 z_c4 z_c5",
    "concurso": "g_y1 g_y2 g_y3",
}
for fondo, nodos in AMPLIACION.items():
    GRUPOS[fondo] = (GRUPOS.get(fondo, "") + " " + nodos).strip()

# Lugares de la rama historia que ahora tienen arte propio.
ESCENARIOS_NUEVOS = {
    "taqueria": "g_ta1 g_ta2 g_ta3 g_ta4 g_ta5",
    "karaoke": "g_ka1 g_ka2 g_ka3 g_ka4 g_ka5",
    "aguas_frescas": "g_ag1 g_ag2 g_ag3 g_ag4 g_ag5",
    "laboratorio": "t_l1 t_l2 t_l3 t_l4 t_l5",
    "aldea_1726": "v_col1 v_col2 v_col3 v_col4 v_col5 v_col6",
    "pista_1986": "v_80_3 v_80_6",
    "museo_2076": "v_fu3 v_fu4 v_fu5 v_fu6",
    "plaza_2076": "v_fu1 v_fu2",
    "base_resistencia": "v_ft1 v_ft2 v_ft3 v_ft5 v_07",
    "iglesia_refugio": "z_s1 z_s2 z_s3 z_s4 z_s5",
    "ferreteria": "z_p2 z_p3 z_p4",
    "supermercado": "z_r1 z_r2 z_r3",
    "vagon_abandonado": "c4_f1",
    "huerto": "c4_f2 c4_f3",
    "puente": "c4_p3",
    "restaurante": "c3_f1 c3_f2 c3_f3",
}
NODOS_CON_ARTE_NUEVO = {n for nodos in ESCENARIOS_NUEVOS.values() for n in nodos.split()}
# Retirar las asignaciones anteriores evita dos fondos para la misma escena.
GRUPOS = {fondo: " ".join(n for n in nodos.split() if n not in NODOS_CON_ARTE_NUEVO)
          for fondo, nodos in GRUPOS.items()}
GRUPOS.update(ESCENARIOS_NUEVOS)
POR_NODO = {nodo: fondo for fondo, nodos in GRUPOS.items() for nodo in nodos.split()}

PREFIJOS = (("v_ft", "futuro"), ("v_ic", "era_hielo"),
            ("v_pa", "mercado"), ("v_col", "aldea_1726"),
            ("g_ta", "taqueria"), ("g_ka", "karaoke"), ("g_ag", "aguas_frescas"),
            ("t_l", "laboratorio"),
            ("c1_m", "mercado"), ("c3_v", "mercado"), ("c3_f", "mercado"),
            ("c5_d", "prision"), ("c5_t", "prision"), ("c5_k", "prision"))


def fondo_para(nodo, jugador=None):
    if nodo == 1:
        return "mercado"
    if str(nodo).startswith("deuda_") and jugador:
        regreso = jugador.get("regreso")
        if regreso is not None and not str(regreso).startswith("deuda_"):
            return fondo_para(regreso)
    if nodo in POR_NODO:
        return POR_NODO[nodo]
    for prefijo, fondo in PREFIJOS:
        if str(nodo).startswith(prefijo):
            return fondo
    if str(nodo).startswith("z_"):
        return "hielo"
    if str(nodo).startswith("g_"):
        return "neveria" if str(nodo).startswith(("g_ta", "g_ka")) else "mercado"
    return POR_NODO.get(nodo, "neveria")


def nombre_escenario(nodo, jugador=None):
    if nodo in ("v_fu3", "v_fu4", "v_fu5", "v_fu6"):
        return NOMBRES["museo_2076"]
    if nodo in ("v_80_3", "v_80_6"):
        return NOMBRES["pista_1986"]
    prefijos = (("g_ta", "Taquería"), ("g_ka", "Karaoke"), ("g_ag", "Aguas frescas"),
                ("v_col", "Frutilandia · 1726"), ("v_80", "Frutilandia · 1986"),
                ("v_fu", "Frutilandia · 2076"), ("t_l", "Laboratorio de Pitahaya"))
    if str(nodo).startswith("deuda_"):
        return f"Don Mango · Cobro {str(nodo).split('_')[-1]}"
    for prefijo, nombre in prefijos:
        if str(nodo).startswith(prefijo):
            return nombre
    return NOMBRES[fondo_para(nodo, jugador)]
