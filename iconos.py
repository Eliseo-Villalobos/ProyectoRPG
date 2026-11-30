"""Iconos pixel art de 16×16, dibujados en la misma cuadrícula del juego."""
import tkinter as tk

PALETA = {"#": "#382333", "r": "#f26864", "R": "#b63e57", "w": "#fff1bc",
          "y": "#ffd468", "o": "#b9743e", "t": "#65cfbf", "T": "#317b80",
          "p": "#b782ab", "b": "#8c583c", "s": "#dbac71"}


def crear_icono(master, nombre, escala=2):
    pixels = [["." for _ in range(16)] for _ in range(16)]

    def rect(x, y, w, h, color):
        for fila in range(y, min(16, y+h)):
            for col in range(x, min(16, x+w)):
                if fila >= 0 and col >= 0:
                    pixels[fila][col] = color

    if nombre == "vida":
        for y, linea in enumerate([".###..###.", "#####R####", "##wwrrRR##", "#rwrrrrRR#",
                                   "#rrrrrRRR#", ".#rrrRRR#.", "..#rRRR#..", "...#RR#...", "....##...."]):
            for x, color in enumerate(linea):
                pixels[y+3][x+3] = color
    elif nombre == "monedas":
        rect(5, 2, 6, 12, "#"); rect(3, 4, 10, 8, "#")
        rect(5, 3, 6, 10, "o"); rect(4, 5, 8, 6, "y")
        rect(6, 4, 4, 8, "y"); rect(6, 4, 1, 6, "w"); rect(9, 6, 1, 4, "o")
    elif nombre == "energia":
        for y, linea in enumerate([".....####...", "....#yyy#...", "...#yyy#....", "..#yyy#.....",
                                   ".#yyy####...", ".#yyyyyy#...", "..###yy#....", "....#y#.....",
                                   "...#y#......", "..#y#.......", ".###........"]):
            for x, color in enumerate(linea):
                pixels[y+2][x+2] = color
    elif nombre == "llave":
        rect(2, 3, 6, 6, "#"); rect(3, 4, 4, 4, "y"); rect(4, 5, 2, 2, "#")
        rect(7, 6, 7, 3, "#"); rect(7, 7, 6, 1, "y"); rect(10, 9, 2, 3, "y")
    elif nombre in ("libreta", "manual", "autografo"):
        rect(3, 2, 11, 13, "#"); rect(4, 3, 9, 11, "s")
        rect(5, 3, 2, 11, "T" if nombre == "libreta" else "r")
        for y in [5, 8, 11]: rect(8, y, 4, 1, "w")
    elif nombre == "telefono":
        rect(4, 1, 8, 14, "#"); rect(5, 2, 6, 12, "T")
        rect(5, 3, 6, 8, "t"); rect(7, 12, 2, 1, "w"); rect(6, 4, 2, 4, "w")
    elif nombre == "hielo":
        rect(3, 3, 10, 10, "#"); rect(4, 4, 8, 8, "T")
        rect(4, 4, 6, 6, "t"); rect(5, 5, 2, 4, "w"); rect(8, 8, 3, 3, "w")
    elif nombre == "congelador":
        rect(2, 3, 12, 11, "#"); rect(3, 4, 10, 9, "T")
        rect(4, 5, 8, 6, "t"); rect(8, 5, 1, 6, "#"); rect(10, 7, 1, 3, "w")
    elif nombre == "campana":
        rect(7, 2, 2, 2, "#"); rect(5, 4, 6, 6, "#")
        rect(6, 5, 4, 5, "y"); rect(3, 10, 10, 3, "#"); rect(4, 10, 8, 2, "y")
        rect(7, 13, 2, 1, "o")
    elif nombre == "bicicleta":
        for x in [1, 10]:
            rect(x, 8, 5, 5, "#"); rect(x+1, 9, 3, 3, "t"); rect(x+2, 10, 1, 1, "#")
        rect(4, 6, 7, 2, "r"); rect(6, 8, 3, 2, "r")
        rect(10, 4, 2, 6, "s"); rect(10, 3, 4, 2, "#"); rect(4, 4, 4, 2, "#")
    elif nombre == "saborizador":
        rect(4, 2, 8, 12, "#"); rect(5, 3, 6, 10, "p")
        rect(6, 4, 4, 5, "t"); rect(7, 5, 2, 3, "w"); rect(7, 11, 2, 1, "y")
    elif nombre == "descanso":
        rect(1, 5, 2, 9, "#"); rect(13, 7, 2, 7, "#")
        rect(3, 7, 10, 5, "T"); rect(3, 6, 4, 3, "w"); rect(7, 7, 6, 3, "t")
        rect(3, 12, 10, 1, "s")
    elif nombre == "soplete":
        rect(4, 8, 6, 7, "#"); rect(5, 9, 4, 5, "T")
        rect(7, 5, 2, 4, "s"); rect(8, 5, 4, 2, "s")
        rect(11, 2, 3, 4, "r"); rect(12, 3, 2, 2, "y")
    elif nombre == "secadora":
        rect(2, 4, 11, 6, "#"); rect(3, 5, 9, 4, "r")
        rect(12, 5, 2, 4, "s"); rect(7, 10, 3, 5, "#"); rect(8, 10, 1, 4, "r")
    elif nombre == "extension":
        rect(3, 4, 9, 9, "#"); rect(4, 5, 7, 7, "y")
        rect(5, 6, 5, 5, "#"); rect(6, 7, 3, 3, "y")
        rect(11, 10, 3, 3, "T"); rect(12, 8, 1, 2, "w"); rect(14, 8, 1, 2, "w")
    elif nombre == "documento":
        rect(3, 1, 10, 14, "#"); rect(4, 2, 8, 12, "w")
        for y in (5, 7, 9): rect(5, y, 6, 1, "o")
        rect(8, 11, 3, 2, "r")
    elif nombre == "foto":
        rect(2, 2, 12, 12, "#"); rect(3, 3, 10, 10, "w")
        rect(4, 4, 8, 7, "T"); rect(5, 5, 2, 2, "y")
        rect(6, 8, 4, 3, "t"); rect(8, 7, 2, 1, "t")
    elif nombre == "semillas":
        rect(5, 2, 6, 3, "s"); rect(3, 5, 10, 9, "#"); rect(4, 6, 8, 7, "o")
        rect(7, 8, 2, 4, "t"); rect(5, 8, 2, 2, "T"); rect(9, 7, 2, 2, "t")
    elif nombre == "sombrero":
        rect(5, 3, 7, 6, "#"); rect(6, 4, 5, 5, "s")
        rect(2, 9, 12, 4, "#"); rect(3, 9, 10, 3, "y"); rect(5, 8, 7, 2, "r")
    elif nombre == "guante":
        rect(5, 2, 2, 8, "w"); rect(8, 1, 2, 9, "w"); rect(11, 3, 2, 8, "w")
        rect(2, 6, 2, 5, "s"); rect(4, 8, 8, 6, "w"); rect(5, 13, 6, 2, "t")
    elif nombre == "latas":
        rect(4, 2, 8, 12, "#"); rect(5, 3, 6, 10, "s")
        rect(5, 5, 6, 6, "T"); rect(6, 7, 4, 2, "y"); rect(6, 3, 4, 1, "w")
    elif nombre == "yate":
        rect(2, 9, 12, 4, "#"); rect(3, 10, 10, 2, "w")
        rect(6, 5, 6, 4, "w"); rect(7, 6, 3, 2, "t"); rect(10, 2, 1, 3, "s")
        rect(2, 14, 12, 1, "T")
    elif nombre == "collar":
        rect(3, 2, 2, 7, "y"); rect(11, 2, 2, 7, "y")
        rect(4, 8, 8, 2, "y"); rect(6, 9, 4, 5, "T"); rect(7, 10, 2, 3, "t")
    elif nombre == "meteorito":
        rect(3, 5, 10, 7, "T"); rect(5, 3, 6, 11, "T")
        rect(5, 5, 6, 6, "t"); rect(6, 6, 3, 3, "w"); rect(11, 2, 2, 2, "t")
    elif nombre == "menu":
        for y in [4, 7, 10]: rect(3, y, 10, 2, "y")
    elif nombre == "pantalla":
        for x in [2, 10]:
            for y in [2, 10]:
                rect(x, y, 4, 4, "y"); rect(x+(1 if x == 2 else 0), y+(1 if y == 2 else 0), 3, 3, ".")
    else:  # Mochila y objetos futuros conservan un icono legible.
        rect(5, 1, 6, 4, "#"); rect(6, 2, 4, 2, "s")
        rect(2, 4, 12, 11, "#"); rect(3, 5, 10, 9, "b")
        rect(4, 6, 8, 2, "s"); rect(5, 9, 6, 4, "o"); rect(7, 9, 2, 2, "y")
    imagen = tk.PhotoImage(master=master, width=16, height=16)
    for y, fila in enumerate(pixels):
        for x, color in enumerate(fila):
            if color in PALETA:
                imagen.put(PALETA[color], (x, y))
    return imagen.zoom(escala, escala)


def icono_objeto(nombre):
    for termino, icono in [("llaves", "llave"), ("llavero", "llave"), ("libreta", "libreta"), ("manual", "manual"),
                           ("telefono", "telefono"), ("congelador", "congelador"),
                           ("bicicleta", "bicicleta"), ("hielo", "hielo"),
                           ("campana", "campana"), ("saborizador", "saborizador"),
                           ("autografo", "autografo"), ("soplete", "soplete"), ("secadora", "secadora"),
                           ("extension", "extension"), ("foto", "foto"), ("video", "foto"),
                           ("semillas", "semillas"), ("sombrero", "sombrero"), ("guante", "guante"),
                           ("latas", "latas"), ("yate", "yate"), ("collar", "collar"),
                           ("meteorito", "meteorito"), ("libro", "manual"),
                           ("tarjeta", "documento"), ("credencial", "documento"),
                           ("recibo", "documento"), ("nota", "documento")]:
        if termino in nombre.lower():
            return icono
    return "mochila"
