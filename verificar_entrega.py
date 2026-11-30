"""Pruebas de rutas, entradas de consola y registro compartido de finales."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from historia import historia
from juego import pedir_opcion, opciones_disponibles, procesar_decision, es_final, lista_de_finales
from finales import cargar_finales, guardar_final


def verificar():
    with patch("builtins.input", side_effect=["²", "hola", "9"*5000, "-1", "0", " 2 "]), redirect_stdout(StringIO()):
        assert pedir_opcion(4) == 1
    rutas = json.loads(Path("docs/rutas.json").read_text(encoding="utf-8"))
    assert {r["final"] for r in rutas} == set(lista_de_finales(historia))
    for r in rutas:
        n, j = 1, None
        for numero in r["secuencia"]:
            ops = opciones_disponibles(historia, n, j)
            assert 1 <= numero <= len(ops), (r["final"], n, numero)
            assert len([o for o in ops if "accion" not in o]) >= 2
            n, _, j = procesar_decision(historia, n, numero-1, j)
        assert n == r["final"] and es_final(historia, n) and j["decisiones"] == r["decisiones"]
    with TemporaryDirectory() as d:
        archivo = Path(d)/"finales_desbloqueados.json"
        for datos in ("[[]]", "{}", "null", '"f_canon"', "{roto", '[1, true]'):
            archivo.write_text(datos, encoding="utf-8")
            assert cargar_finales(archivo) == set()
        archivo.write_text('["f_canon","no_existe"]', encoding="utf-8")
        assert cargar_finales(archivo) == {"f_canon"}
        assert guardar_final("f_g_exito", archivo) == {"f_canon", "f_g_exito"}
        original = archivo.read_bytes()
        with patch("finales.os.replace", side_effect=OSError("prueba")):
            try: guardar_final("f_v_legal", archivo)
            except OSError: pass
            else: raise AssertionError("Falta propagar error de escritura")
        assert archivo.read_bytes() == original and not list(Path(d).glob("*.tmp"))
        from interfaz import Frutinovela
        from personajes import crear_jugador
        app = Frutinovela(archivo_partida=Path(d)/"partida.json")
        try:
            app.withdraw()
            app.nodo, app.jugador = "g_09", crear_jugador("cocardo")
            indice = next(i for i, o in enumerate(opciones_disponibles(historia,app.nodo,app.jugador))
                          if o.get("destino") == "f_g_exito")
            app.elegir(indice)
            assert "f_g_exito" in cargar_finales(archivo)
            assert "/23" in app.boton_finales.cget("text")
        finally:
            app.destroy()
    print("OK: 23 rutas, dos opciones por paso, entradas inválidas y finales persistentes sin errores de JSON.")


if __name__ == "__main__":
    verificar()
