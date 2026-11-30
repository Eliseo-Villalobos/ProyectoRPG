"""Comprobar expresiones, texto progresivo y ciclo de vida de las animaciones."""
from PIL import Image

from arte_personajes import (CELDAS, HOJAS_EXPRESIONES, POR_ESCENA,
                             cargar_sprite, expresion_para)
from historia import historia
from interfaz import Frutinovela
from juego import formatear_texto
from personajes import PERSONAJES, crear_jugador


def esperar(app, ms):
    app.after(ms, app.quit)
    app.mainloop()


def verificar():
    assert set(POR_ESCENA) <= set(historia)
    for clave in PERSONAJES:
        with Image.open(HOJAS_EXPRESIONES / f"{clave}.png") as hoja:
            assert hoja.mode == "RGBA"
            assert hoja.getchannel("A").getextrema() == (0, 255)
        frames = [cargar_sprite(clave, exp) for exp in CELDAS]
        assert len({im.tobytes() for im in frames}) == 4
        assert all(min(im.size) > 100 for im in frames)
        j = crear_jugador(clave)
        assert expresion_para("c1_01", j) == "preocupado"
        assert expresion_para("c1_07", j) == "asustado"
        assert expresion_para("z_09", j) == "decidido"
        assert expresion_para("f_g_exito", j) == "feliz"
        assert expresion_para("z_01", j, {"dinero": 500}) == "asustado"
        assert expresion_para("c1_02", j, {"vida": -5}) == "asustado"
        j["vida"] = 0
        assert expresion_para("game_over", j) == "asustado"
    app = Frutinovela(autoguardado=False)
    errores = []
    app.report_callback_exception = lambda tipo, valor, traza: errores.append(valor)
    try:
        app.update()
        esperar(app, 300)
        app.animaciones.set(False)
        app.cambiar_animaciones()
        assert app._anim_job is None and app._texto_job is None
        for clave in PERSONAJES:
            app.jugador = crear_jugador(clave)
            for nodo, exp in [("c1_01", "preocupado"), ("c1_07", "asustado"),
                              ("z_09", "decidido"), ("f_g_exito", "feliz")]:
                app.nodo, app.cambios = nodo, {}
                app.mostrar()
                assert app.expresion_actual == exp
                assert (clave, exp) in app.sprites
                assert len(app.canvas.find_withtag("personaje")) == 1
        # Una nueva decisión cancela el texto anterior aunque se elija rápidamente.
        app.animaciones.set(True)
        app.cambiar_animaciones()
        app.nodo, app.jugador, app.cambios, app.resultado = 1, None, {}, ""
        app.mostrar()
        app.elegir(0)
        app.elegir(0)
        assert app.cambios["dinero"] == -100
        assert "-100" in app.reaccion.cget("text")
        app.completar_texto()
        esperado = (formatear_texto(app.resultado, app.jugador) + "\n" +
                    formatear_texto(historia[app.nodo]["texto"], app.jugador))
        esperar(app, 100)
        assert app.relato.get("1.0", "end-1c") == esperado
        # Verificar que la entrada mueve al actor y no crea sprites duplicados.
        app.mostrar()
        app.update_idletasks()
        app.dibujar_fondo()
        item = app.canvas.find_withtag("personaje")[0]
        antes = app.canvas.coords(item)
        assert len(antes) == 2
        esperar(app, 220)
        assert len(app.canvas.coords(item)) == 2
        assert app.canvas.coords(item) != antes
        assert len(app.canvas.find_withtag("personaje")) == 1
        app.animaciones.set(False)
        app.cambiar_animaciones()
        assert app._anim_job is None and app._texto_job is None
        posicion = app.canvas.coords(item)
        esperar(app, 150)
        assert app.canvas.coords(item) == posicion
        assert not errores, errores
    finally:
        app.destroy()
    print("OK: 16 expresiones, contexto, cambios de estadísticas, texto, movimiento y modo sin animaciones.")


if __name__ == "__main__":
    verificar()
