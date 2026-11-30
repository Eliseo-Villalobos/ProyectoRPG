"""Partidas JSON validadas y escritura atómica, sin ejecutar contenido del archivo."""
import json
import os
from pathlib import Path
import tempfile

from historia import historia
from personajes import PERSONAJES
from escenarios import NOMBRES
from finales import reemplazar_archivo
from recursos import DATOS

RUTA_PARTIDA = DATOS / "partidas" / "partida.json"


def validar_partida(datos):
    def exigir(condicion):
        if not condicion:
            raise ValueError("La partida está dañada o no es compatible con esta versión.")

    exigir(isinstance(datos, dict) and type(datos.get("version")) is int and datos["version"] == 1)
    n, j = datos.get("nodo"), datos.get("jugador")
    exigir(type(n) in (str, int) and n in historia)
    exigir(isinstance(datos.get("resultado"), str) and len(datos["resultado"]) <= 20000)
    exigir(datos.get("ultimo_fondo") in NOMBRES if isinstance(datos.get("ultimo_fondo"), str) else False)
    exigir(type(datos.get("animaciones")) is bool)
    exigir(isinstance(j, dict) and n != 1)
    for campo in ("vida", "vida_max", "dinero", "energia", "decisiones", "turnos_en_deuda", "nivel_deuda"):
        exigir(type(j.get(campo)) is int)
    exigir(0 <= j["energia"] <= 100 and j["vida"] <= j["vida_max"])
    exigir(all(j[c] >= 0 for c in ("decisiones", "turnos_en_deuda", "nivel_deuda")))
    exigir(type(j.get("agotado")) is bool)
    for campo in ("flags", "inventario"):
        exigir(isinstance(j.get(campo), list) and all(isinstance(x, str) for x in j[campo]))
    claves = [k for k in PERSONAJES if "es_" + k in j["flags"]]
    exigir(len(claves) == 1 and j.get("nombre") == PERSONAJES[claves[0]]["nombre"])
    exigir(j["vida_max"] == PERSONAJES[claves[0]]["vida"])
    exigir(j["vida"] > 0 or not historia[n]["opciones"])
    exigir(isinstance(j.get("ultimo_uso"), dict))
    exigir(all(k in ("comer", "dormir", "curar", "trabajar") and type(v) is int
               and 0 <= v <= j["decisiones"] for k, v in j["ultimo_uso"].items()))
    if str(n).startswith("deuda_") or "regreso" in j:
        r = j.get("regreso")
        exigir(type(r) in (str, int) and r in historia and r != 1
               and not str(r).startswith("deuda_") and bool(historia[r]["opciones"]))
        exigir(str(n).startswith("deuda_") or not historia[n]["opciones"])
    salida = dict(datos)
    salida["jugador"] = dict(j, flags=set(j["flags"]), inventario=list(j["inventario"]),
                              ultimo_uso=dict(j["ultimo_uso"]))
    return salida


def guardar_partida(nodo, jugador, resultado="", ultimo_fondo="mercado", animaciones=True, ruta=RUTA_PARTIDA):
    copia = dict(jugador, flags=sorted(jugador["flags"]))
    datos = dict(version=1, nodo=nodo, jugador=copia, resultado=resultado,
                 ultimo_fondo=ultimo_fondo, animaciones=animaciones)
    validar_partida(datos)
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=ruta.parent,
                                         prefix="partida-", suffix=".tmp", delete=False) as f:
            temporal = Path(f.name)
            json.dump(datos, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        reemplazar_archivo(temporal, ruta)
    finally:
        if temporal and temporal.exists():
            temporal.unlink()
    return ruta


def cargar_partida(ruta=RUTA_PARTIDA):
    ruta = Path(ruta)
    if ruta.stat().st_size > 1_000_000:
        raise ValueError("El archivo de partida es demasiado grande.")
    with ruta.open(encoding="utf-8") as f:
        return validar_partida(json.load(f))
