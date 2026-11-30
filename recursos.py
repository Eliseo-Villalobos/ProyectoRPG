"""Carpetas de imágenes y partidas, iguales al correr con Python o desde Frutinovela.exe."""
import sys
from pathlib import Path

CARPETA_JUEGO = Path(__file__).resolve().parent
EJECUTABLE = getattr(sys, "frozen", False)

# El .exe trae las imágenes empaquetadas y PyInstaller las descomprime en sys._MEIPASS.
RECURSOS = Path(getattr(sys, "_MEIPASS", CARPETA_JUEGO))

# Las partidas se guardan junto al .exe; la carpeta temporal se borra al cerrar el juego.
DATOS = Path(sys.executable).resolve().parent if EJECUTABLE else CARPETA_JUEGO
