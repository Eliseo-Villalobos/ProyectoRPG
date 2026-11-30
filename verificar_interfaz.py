"""Comprobación funcional sin iniciar una partida interactiva."""
from PIL import Image

from escenarios import FONDOS, NOMBRES, GRUPOS, POR_NODO, fondo_para
from historia import historia
from interfaz import Frutinovela
from juego import opciones_disponibles
from personajes import PERSONAJES, crear_jugador
from arte_personajes import RETRATOS, clave_jugador


def verificar():
    for clave in PERSONAJES:
        assert clave_jugador(crear_jugador(clave)) == clave
        with Image.open(RETRATOS / f"{clave}.png") as imagen:
            assert imagen.mode == "RGBA", f"Falta transparencia: {clave}"
            alpha = imagen.getchannel("A")
            assert alpha.getextrema()[0] == 0 and alpha.getextrema()[1] == 255
    asignados = [nodo for nodos in GRUPOS.values() for nodo in nodos.split()]
    assert len(asignados) == len(set(asignados)), "Hay escenas con fondos duplicados"
    assert set(asignados) <= set(historia), "Hay referencias a escenas inexistentes"
    for nodo, fondo in POR_NODO.items():
        assert fondo_para(nodo) == fondo, f"Asignación ignorada: {nodo}"
    for fondo in NOMBRES:
        with Image.open(FONDOS / f"{fondo}.png") as imagen:
            imagen.verify()
    app = Frutinovela(autoguardado=False)
    app.withdraw()
    try:
        assert len(app.decisiones.winfo_children()) == 4
        app.elegir(0)
        assert app.nodo == "c1_01" and app.jugador["nombre"] == "Cocardo"
        app.elegir(0)
        assert app.jugador["dinero"] == 400
        for personaje in PERSONAJES:
            for nodo in historia:
                app.jugador = crear_jugador(personaje)
                app.nodo = nodo
                app.mostrar()
                assert fondo_para(nodo) in NOMBRES
                esperadas = len(opciones_disponibles(historia, nodo, app.jugador))
                botones = app.decisiones.winfo_children() + app.acciones.winfo_children()
                assert len(botones) == max(1, esperadas)
                if esperadas:
                    assert sorted(b.indice_opcion for b in botones) == list(range(esperadas))
        # Los requisitos deben conservar las diferencias de inventario.
        for personaje, cantidad in [("cocardo", 3), ("melonie", 2)]:
            app.nodo = "c1_03"
            app.jugador = crear_jugador(personaje)
            app.mostrar()
            assert len(app.decisiones.winfo_children()) == cantidad
        app.jugador = crear_jugador("melonie")
        app.nodo = "c1_03"  # La renta es un servicio que sí puede generar deuda.
        app.elegir(0)
        assert app.jugador["dinero"] == -50
        app.jugador["vida"] = 1
        app.nodo = "c1_04"
        app.elegir(2)
        assert app.nodo == "game_over"
        # Comprobar que los recursos activos se dibujan, además de poder abrirse.
        app.deiconify()
        app.update()
        app.nodo, app.jugador, app.resultado = 1, None, ""
        app.mostrar()
        app.update_idletasks()
        app.dibujar_fondo()
        assert len(app.canvas.find_withtag("personaje")) == 4
        for indice, clave in enumerate(PERSONAJES):
            app.nodo, app.jugador = 1, None
            app.elegir(indice)
            assert clave_jugador(app.jugador) == clave
            assert len(app.canvas.find_withtag("personaje")) == 1
        for fondo in NOMBRES:
            app.ultimo_fondo = fondo
            app.dibujar_fondo()
            assert fondo in app.imagenes, f"No se dibujó el fondo: {fondo}"
            assert len(app.canvas.find_withtag("personaje")) == 1
    finally:
        app.destroy()
    print(f"OK: {len(NOMBRES)} fondos, {len(historia)} nodos, cuatro personajes, requisitos, efectos y derrota.")


if __name__ == "__main__":
    verificar()
