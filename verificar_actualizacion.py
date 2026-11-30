"""Regresiones del motor nuevo y su integración con los botones gráficos."""
from copy import deepcopy
from types import SimpleNamespace

from historia import historia
from juego import (opciones_disponibles, procesar_decision, revisar_estado,
                   contar_decisiones, validar_historia, TURNOS_PARA_COBRO)
from personajes import crear_jugador, aplicar_efectos, cumple_requisito
from escenarios import fondo_para
from iconos import icono_objeto


def elegir_accion(h, nodo, jugador, accion):
    return next(i for i, op in enumerate(opciones_disponibles(h, nodo, jugador))
                if op.get("accion") == accion)


def verificar_motor():
    assert len(historia) == 330 and contar_decisiones(historia) == 307
    assert not validar_historia(historia)
    j = crear_jugador("melonie")
    aplicar_efectos(j, {"vida": 200, "energia": 200})
    assert (j["vida"], j["energia"]) == (120, 100)
    aplicar_efectos(j, {"energia": -200})
    assert j["energia"] == 0
    assert not cumple_requisito(j, {"requiere_dinero": 101})
    j["flags"].add("congelo_fresa")
    assert not cumple_requisito(j, {"bloquea": "congelo_fresa"})
    aplicar_efectos(j, {"liberar_frutas": True})
    assert "congelo_fresa" not in j["flags"]
    j["flags"].add("socia_cereza")
    j["inventario"].append("meteorito azul")
    aplicar_efectos(j, {"reiniciar_tiempo": True})
    assert j["flags"] == {"es_melonie", "viajo_en_el_tiempo"}
    assert "meteorito azul" in j["inventario"]
    assert "meteorito azul" not in crear_jugador("melonie")["inventario"]

    j = crear_jugador("cocardo")
    j.update(energia=0, vida=50, agotado=True)
    indice = elegir_accion(historia, "c1_02", j, "comer")
    n, _, j = procesar_decision(historia, "c1_02", indice, j)
    assert n == "c1_02" and j["energia"] == 30 and not j["agotado"] and j["vida"] == 50
    j["energia"] = 10
    i = elegir_accion(historia, n, j, "dormir")
    n, _, j = procesar_decision(historia, n, i, j)
    j["energia"] = 10
    assert not any(op.get("accion") == "dormir" for op in opciones_disponibles(historia, n, j))
    j["decisiones"] += 6
    assert elegir_accion(historia, n, j, "dormir") >= 0

    # Historia controlada: permite recorrer los tres cobros y el vencimiento final.
    h = {k: deepcopy(historia[k]) for k in ("deuda_1", "deuda_2", "deuda_3", "f_deuda", "game_over")}
    h["puente"] = {"texto": "Esperas.", "opciones": [{"texto": "Esperar", "destino": "puente", "resultado": ""}]}
    j = crear_jugador("cocardo")
    j["dinero"] = -999
    n = "puente"
    for nivel in (1, 2, 3, 4):
        for _ in range(TURNOS_PARA_COBRO - j["turnos_en_deuda"]):
            n, _, j = procesar_decision(h, n, 0, j)
        assert n == (f"deuda_{nivel}" if nivel <= 3 else "f_deuda")
        if nivel <= 3:
            assert j["regreso"] == "puente"
            n, _, j = procesar_decision(h, n, {1: 1, 2: 0, 3: 2}[nivel], j)
            assert n == "puente" and "regreso" not in j
    for destino in ("z_01", "v_01"):
        j = crear_jugador("cocardo")
        j.update(dinero=-200, turnos_en_deuda=5)
        n, _ = revisar_estado(j, destino, historia)
        assert n == destino and j["turnos_en_deuda"] == 5
    j = crear_jugador("cocardo")
    j.update(vida=10, dinero=-500, regreso="c1_01")
    n, _, _ = procesar_decision(historia, "deuda_2", 1, j)
    assert n == "f_deuda"
    j = crear_jugador("cocardo")
    j.update(dinero=-500, regreso="c1_01")
    n, _, j = procesar_decision(historia, "deuda_3", 0, j)
    assert n == "c1_01" and j["dinero"] == 0 and j["nivel_deuda"] == 0
    assert fondo_para("c4_j3") == "tribunal"
    assert fondo_para("c5_k1") == "cocina_prision"
    assert fondo_para("v_ft2") == "base_resistencia"
    assert fondo_para("v_ic4") == "era_hielo"
    assert fondo_para("z_c3") == "caldera"
    assert fondo_para("deuda_2", {"regreso": "c5_03"}) == "cocina_prision"
    items = {op["efectos"]["item"] for n in historia.values() for op in n["opciones"]
             if "item" in op.get("efectos", {})}
    assert all(icono_objeto(item) != "mochila" for item in items)


def verificar_gui():
    from interfaz import Frutinovela
    app = Frutinovela(autoguardado=False)
    errores = []
    app.report_callback_exception = lambda t, v, tr: errores.append(v)
    try:
        app.state("normal")
        app.geometry("960x640")
        app.animaciones.set(False)
        app.cambiar_animaciones()
        app.update()
        app.nodo = "c1_02"
        app.jugador = crear_jugador("manzanuela")
        app.jugador.update(vida=40, energia=20)
        app.mostrar()
        assert app.stats["vida"].cget("text").strip() == "40/90"
        assert app.acciones.winfo_children()
        assert all("accion" not in app.opciones_actuales[b.indice_opcion]
                   for b in app.decisiones.winfo_children())
        app.alternar_acciones()
        app.update()
        assert app.panel_acciones.winfo_ismapped()
        for b in app.acciones.winfo_children():
            assert b.winfo_height() >= b.winfo_reqheight()
        assert app.panel_acciones.winfo_y() + app.panel_acciones.winfo_height() <= app.canvas.winfo_height()
        indice = elegir_accion(historia, app.nodo, app.jugador, "curar")
        esperado = procesar_decision(historia, app.nodo, indice, deepcopy(app.jugador))
        next(b for b in app.acciones.winfo_children() if b.indice_opcion == indice).invoke()
        assert (app.nodo, app.resultado, app.jugador) == esperado
        assert not app.acciones_abiertas
        # Un trabajo puede disparar un cobro: debe mostrarse y permitir REGRESO.
        app.jugador = crear_jugador("cocardo")
        app.jugador.update(dinero=-120, energia=80, turnos_en_deuda=5)
        app.nodo = "c1_02"
        app.mostrar()
        indice = elegir_accion(historia, app.nodo, app.jugador, "trabajar")
        estado = deepcopy(app.jugador)
        app.atajo(SimpleNamespace(char=str(indice+1)))
        assert app.jugador == estado  # Las acciones ocultas no se activan con números.
        app.alternar_acciones()
        app.atajo(SimpleNamespace(char=str(indice+1)))
        assert app.nodo == "deuda_1" and app.jugador["regreso"] == "c1_02"
        app.completar_texto()
        assert "{deuda}" not in app.relato.get("1.0", "end-1c")
        assert "70" in app.relato.get("1.0", "end-1c")
        assert not app.acciones.winfo_children() and not app.acciones_abiertas
        assert "Deuda 70" in app.aviso_estado.cget("text")
        app.elegir(1)
        assert app.nodo == "c1_02" and "regreso" not in app.jugador
        app.jugador.update(agotado=True, energia=0)
        app.mostrar()
        assert "AGOTADO" in app.aviso_estado.cget("text")
        assert not errores, errores
    finally:
        app.destroy()


if __name__ == "__main__":
    verificar_motor()
    verificar_gui()
    print("OK: actualización, requisitos, límites, cansancio, curación, tres cobros, REGRESO y acciones gráficas.")
