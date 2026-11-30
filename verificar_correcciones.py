"""Regresiones de deuda, compras, acciones urgentes y persistencia."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from historia import historia
from juego import opciones_disponibles, procesar_decision, revisar_estado, acciones_disponibles, SIN_ACCIONES
from personajes import crear_jugador
from partidas import guardar_partida, cargar_partida


def verificar():
    j = crear_jugador("cocardo")
    j.update(dinero=-35, turnos_en_deuda=5, nivel_deuda=2)
    ops = opciones_disponibles(historia, "v_fu5", j)
    i = next(i for i, o in enumerate(ops) if o.get("accion") == "trabajar")
    _, _, j = procesar_decision(historia, "v_fu5", i, j)
    assert (j["dinero"], j["turnos_en_deuda"], j["nivel_deuda"]) == (5, 0, 0)
    j["dinero"] = -5
    n, _ = revisar_estado(j, "c1_08", historia)
    assert n == "c1_08" and j["turnos_en_deuda"] == 1 and j["nivel_deuda"] == 0
    for nodo, texto, costo in [("v_pa1", "Comprar fruta", 1), ("v_fu5", "Comprar un recuerdo", 10)]:
        for dinero in [0, costo-1, costo]:
            j = crear_jugador("cocardo"); j["dinero"] = dinero
            ops = opciones_disponibles(historia, nodo, j)
            assert any(o["texto"] == texto for o in ops) == (dinero >= costo)
    assert SIN_ACCIONES <= set(historia)
    for n in SIN_ACCIONES:
        j = crear_jugador("cocardo"); j.update(energia=10, vida=20)
        assert not acciones_disponibles(historia, n, j)
        assert opciones_disponibles(historia, n, j)
    with TemporaryDirectory() as d:
        ruta = Path(d)/"partida.json"
        j = crear_jugador("naranjo")
        j.update(dinero=-50, nivel_deuda=2, regreso="c1_08", decisiones=10, ultimo_uso={"dormir": 5})
        original = deepcopy(j)
        guardar_partida("deuda_2", j, "Debes monedas.", "sotano", False, ruta)
        datos = cargar_partida(ruta)
        assert datos["jugador"] == original and j == original and not datos["animaciones"]
        n, _, _ = procesar_decision(historia, datos["nodo"], 0, datos["jugador"])
        assert n == "c1_08"
        bueno = ruta.read_bytes()
        # Un error de escritura debe dejar intacto el archivo anterior.
        with patch("partidas.os.replace", side_effect=OSError("prueba")):
            try: guardar_partida("deuda_2", j, ruta=ruta)
            except OSError: pass
            else: raise AssertionError("Falta propagar el error de escritura")
        assert ruta.read_bytes() == bueno and not list(Path(d).glob("*.tmp"))
        corrupto = json.loads(bueno)
        for campo, valor in [("energia", -1), ("flags", "es_naranjo"), ("regreso", "no_existe")]:
            copia = deepcopy(corrupto); copia["jugador"][campo] = valor
            ruta.write_text(json.dumps(copia), encoding="utf-8")
            try: cargar_partida(ruta)
            except ValueError: pass
            else: raise AssertionError(campo)
        ruta.write_bytes(bueno)
        from interfaz import Frutinovela
        app = Frutinovela(archivo_partida=ruta)
        try:
            app.withdraw()
            assert app.cargar_actual()
            assert app.nodo == "deuda_2" and app.jugador == original
            app.elegir(0)
            assert cargar_partida(ruta)["nodo"] == "c1_08"
            anterior = deepcopy(app.jugador)
            ruta.write_text("{roto", encoding="utf-8")
            with patch("interfaz.messagebox.showerror"):
                assert not app.cargar_actual()
            assert app.jugador == anterior and app.nodo == "c1_08"
            assert app.guardar_actual()
        finally:
            app.destroy()
    print("OK: deuda liquidada, compras con saldo, escenas urgentes, guardado atómico y carga en la interfaz.")


if __name__ == "__main__":
    verificar()
