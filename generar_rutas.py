"""Generar rutas reproducibles con el motor integrado, sin escribir partidas."""
import json
from pathlib import Path
import random

from historia import historia
from juego import es_final, opciones_disponibles, procesar_decision, nombre_final, lista_de_finales


def generar():
    rutas = {}
    for semilla in range(20000):
        rng = random.Random(semilla)
        nodo, jugador, numeros, pasos = 1, None, [], []
        for _ in range(1000):
            if es_final(historia, nodo):
                break
            opciones = opciones_disponibles(historia, nodo, jugador)
            indice = semilla % 4 if jugador is None else rng.randrange(len(opciones))
            opcion = opciones[indice]
            anterior = nodo
            nodo, _, jugador = procesar_decision(historia, nodo, indice, jugador)
            numeros.append(indice+1)
            pasos.append(dict(nodo=anterior, opcion=indice+1, texto=opcion["texto"],
                              accion=opcion.get("accion"), destino=nodo))
        if es_final(historia, nodo) and nodo not in rutas:
            rutas[nodo] = dict(final=nodo, personaje=jugador["nombre"], decisiones=jugador["decisiones"],
                               secuencia=numeros, pasos=pasos)
        if set(rutas) == set(lista_de_finales(historia)):
            break
    if set(rutas) != set(lista_de_finales(historia)):
        raise RuntimeError("No se encontraron todos los finales; se conservan los documentos anteriores.")
    salida = [rutas[k] for k in lista_de_finales(historia)]
    texto = ["# Rutas verificadas de Frutinovela", "",
             "Estas rutas corresponden al motor integrado, con las correcciones de deuda, compras y escenas urgentes.",
             "Hay 307 nodos de decisión en el grafo completo. Una partida no recorre todos.", "",
             "Cada número elige una opción del motor. La primera entrada selecciona personaje y no incrementa el contador de decisiones.",
             "En consola, avanza primero las tres páginas de introducción con Enter. En la interfaz gráfica, abre **C** en los pasos de cuidados indicados antes de pulsar su número.", "",
             "El esquema general se conserva en `rutas.png` y `rutas.pdf`. `rutas.json` permite verificar automáticamente estas secuencias.", "",
             "| Final | Personaje | Entradas | Decisiones del jugador |", "|---|---|---:|---:|"]
    for r in salida:
        texto.append(f"| {nombre_final(historia,r['final'])} | {r['personaje']} | {len(r['secuencia'])} | {r['decisiones']} |")
    for r in salida:
        cuidados = [str(i+1) for i,p in enumerate(r["pasos"]) if p["accion"]]
        texto.extend(["", "## " + nombre_final(historia,r["final"]), "",
                      f"**Personaje:** {r['personaje']} · **Decisiones:** {r['decisiones']} · **Nodo final:** `{r['final']}`", "",
                      "**Secuencia de números:**", "", "```", " ".join(map(str,r["secuencia"])), "```", "",
                      "**Pasos que requieren C en la interfaz:** " + (", ".join(cuidados) if cuidados else "ninguno") + ".", "",
                      "> " + historia[r["final"]]["texto"].replace("{nombre}",r["personaje"])])
    Path("docs").mkdir(exist_ok=True)
    Path("docs/rutas.json").write_text(json.dumps(salida,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    Path("docs/RUTAS.md").write_text("\n".join(texto)+"\n",encoding="utf-8")
    print(f"Generadas {len(salida)} rutas con el motor integrado.")


if __name__ == "__main__":
    generar()
