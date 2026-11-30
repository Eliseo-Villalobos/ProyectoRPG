"""Verificar los cuadros superpuestos y los controles en la ventana mínima."""
from types import SimpleNamespace

from historia import historia
from interfaz import Frutinovela
from personajes import crear_jugador
from juego import formatear_texto


def verificar():
    app = Frutinovela(autoguardado=False)
    errores = []
    app.report_callback_exception = lambda tipo, valor, traza: errores.append(valor)
    try:
        app.state("normal")
        app.geometry("960x640")
        app.animaciones.set(False)
        app.cambiar_animaciones()
        app.update()
        # Todos los nodos deben conservar sus opciones dentro del cuadro visible.
        for nodo in historia:
            app.nodo = nodo
            app.jugador = None if nodo == 1 else crear_jugador("cocardo")
            app.resultado = "Una consecuencia anterior."
            app.cambios = {}
            app.mostrar()
            app.update_idletasks()
            assert app.dialogo.winfo_y() > 180, nodo
            assert app.dialogo.winfo_y() + app.dialogo.winfo_height() <= app.canvas.winfo_height(), nodo
            assert app.dialogo.winfo_x() >= 0, nodo
            for boton in app.decisiones.winfo_children():
                assert boton.winfo_ismapped(), nodo
                assert boton.winfo_height() >= boton.winfo_reqheight(), nodo
                assert boton.winfo_rooty() + boton.winfo_height() <= app.dialogo.winfo_rooty() + app.dialogo.winfo_height(), nodo
            assert formatear_texto(historia[nodo]["texto"], app.jugador) in app.relato.get("1.0", "end-1c"), nodo
        app.nodo, app.jugador, app.resultado = "c1_01", crear_jugador("cocardo"), ""
        app.jugador["dinero"] = -150
        app.mostrar()
        assert app.stats["dinero"].cget("text").strip() == "-150"
        assert all(label.cget("image") for label in app.stats.values())
        todos = {op["efectos"]["item"] for n in historia.values() for op in n["opciones"]
                 if "item" in op.get("efectos", {})}
        app.jugador["inventario"] += sorted(todos) * 3
        app.mostrar()
        app.alternar_mochila()
        app.update()
        assert app.inventario.winfo_ismapped()
        assert len(app.items_inventario.winfo_children()) == len(app.jugador["inventario"])
        assert app.inventario.winfo_y() + app.inventario.winfo_height() <= app.canvas.winfo_height()
        app.scroll_inventario.yview_moveto(1)
        app.update_idletasks()
        assert app.scroll_inventario.yview()[0] > 0
        nodo = app.nodo
        app.atajo(SimpleNamespace(char="1"))
        assert app.nodo == nodo  # No elegir accidentalmente detrás de la mochila.
        app.escapar()
        assert not app.inventario.winfo_ismapped()
        app.alternar_menu()
        app.update_idletasks()
        assert app.menu.winfo_ismapped()
        app.cerrar_paneles()
        assert not app.menu.winfo_ismapped()
        app.alternar_pantalla()
        app.update()
        assert app.attributes("-fullscreen")
        app.escapar()
        app.update()
        assert not app.attributes("-fullscreen")
        assert not errores, errores
    finally:
        app.destroy()
    print(f"OK: {len(historia)} cuadros a 960×640, iconos, deuda, mochila con scroll, menú y pantalla completa.")


if __name__ == "__main__":
    verificar()
