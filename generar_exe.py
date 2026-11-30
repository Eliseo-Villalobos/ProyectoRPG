"""Genera dist/Frutinovela.exe: el juego completo en un solo archivo, sin instalar Python.

Uso:  python -m pip install -r requirements.txt pyinstaller
      python generar_exe.py
"""
import os
from pathlib import Path

import PyInstaller.__main__
from PIL import Image

RAIZ = Path(__file__).resolve().parent
ARTE = RAIZ / "assets" / "pixel_art"
TRABAJO = RAIZ / "build"

# Solo se empaquetan las imágenes que usa el juego (no los prompts ni las vistas previas).
CARPETAS = ("fondos", "personajes", "personajes/expresiones")


def crear_icono():
    """Icono del .exe hecho con el retrato de Naranjo, recortado en cuadro."""
    TRABAJO.mkdir(exist_ok=True)
    icono = TRABAJO / "frutinovela.ico"
    with Image.open(ARTE / "personajes" / "naranjo.png") as im:
        im = im.convert("RGBA")
        im = im.crop(im.getchannel("A").getbbox() or (0, 0, *im.size))
        lado = max(im.size)
        cuadro = Image.new("RGBA", (lado, lado))
        cuadro.paste(im, ((lado - im.width) // 2, lado - im.height))
        cuadro.save(icono, sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    return icono


def main():
    argumentos = [str(RAIZ / "interfaz.py"), "--name", "Frutinovela", "--onefile", "--windowed",
                  "--noconfirm", "--clean", "--icon", str(crear_icono()),
                  "--distpath", str(RAIZ / "dist"), "--workpath", str(TRABAJO),
                  "--specpath", str(TRABAJO)]
    for carpeta in CARPETAS:
        destino = f"assets/pixel_art/{carpeta}"
        argumentos += ["--add-data", f"{ARTE / carpeta / '*.png'}{os.pathsep}{destino}"]
    PyInstaller.__main__.run(argumentos)
    print("\nListo:", RAIZ / "dist" / "Frutinovela.exe")


if __name__ == "__main__":
    main()
