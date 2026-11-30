"""Registro compartido de finales, validado y con escritura atómica."""
import json
import os
from pathlib import Path
import tempfile
import time

from historia import historia
from recursos import DATOS

RUTA_FINALES = DATOS / "partidas" / "finales_desbloqueados.json"


def reemplazar_archivo(temporal, ruta, intentos=8):
    """En Windows, el antivirus u OneDrive pueden abrir el archivo un instante y
    os.replace falla con 'Acceso denegado'; se reintenta unas veces antes de rendirse."""
    for intento in range(intentos):
        try:
            os.replace(temporal, ruta)
            return
        except PermissionError:
            if intento == intentos - 1:
                raise
            time.sleep(0.05 * (intento + 1))


def cargar_finales(ruta=RUTA_FINALES):
    ruta = Path(ruta)
    if ruta == RUTA_FINALES and not ruta.exists():
        ruta = ruta.parent.parent / "finales_desbloqueados.json"  # Versión anterior de consola.
    try:
        if ruta.stat().st_size > 1_000_000:
            return set()
        datos = json.loads(ruta.read_text(encoding="utf-8"))
        if not isinstance(datos, list) or not all(isinstance(x, str) for x in datos):
            return set()
        return {k for k in datos if k in historia and not historia[k]["opciones"]}
    except (OSError, ValueError, RecursionError):
        return set()


def guardar_final(final, ruta=RUTA_FINALES):
    if not isinstance(final, str) or final not in historia or historia[final]["opciones"]:
        raise ValueError("Ese nodo no es un final válido.")
    ruta = Path(ruta)
    finales = cargar_finales(ruta) | {final}
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=ruta.parent,
                                         prefix="finales-", suffix=".tmp", delete=False) as f:
            temporal = Path(f.name)
            json.dump(sorted(finales), f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        reemplazar_archivo(temporal, ruta)
    finally:
        if temporal and temporal.exists():
            temporal.unlink()
    return finales
