"""Analisis de coherencia: que flags/objetos PUEDE tener el jugador al llegar a cada nodo."""
import sys, re, collections
sys.path.insert(0, ".")
from historia import historia as H
from personajes import PERSONAJES

INV={i for p in PERSONAJES.values() for i in p['inventario']}
def estados_posibles(H):
    pos = collections.defaultdict(set); pos[1] = set()
    cola = [1]; vistos = {1: frozenset()}
    while cola:
        n = cola.pop()
        for op in H[n]["opciones"]:
            s = set(pos[n])
            if "personaje" in op:
                s = {"es_" + op["personaje"], *PERSONAJES[op["personaje"]]["inventario"]}
            ef = op.get("efectos", {})
            if ef.get("liberar_frutas"): s={x for x in s if not x.startswith("congelo_")}
            if ef.get("reiniciar_tiempo"): s={x for x in s if x.startswith("es_") or x in INV}|{"viajo_en_el_tiempo"}
            for k in ("flag", "item"):
                if k in ef: s.add(ef[k])
            d = op["destino"]
            if d=='REGRESO': continue
            if d in H and not s <= pos[d]:
                pos[d] |= s; cola.append(d)
    return pos

pos = estados_posibles(H)
print("== Opciones con requisito imposible en ese punto ==")
for n, nodo in H.items():
    for op in nodo["opciones"]:
        r = op.get("requiere")
        if r and r not in pos[n]:
            print(f"  {n}: '{op['texto']}' requiere {r!r}")

QUITA = {"Durazna": ["congelo_durazna"], "Banano": ["congelo_banano"], "Uva": ["congelo_uva"],
         "Lima": ["congelo_lima"], "Piñata": ["congelo_pinata"], "Guayaba": ["congelo_guayaba"],
         "Cereza": ["congelo_cereza", "cereza_presa"], "Sandío": ["abandono_sandio"]}
print("\n== Personajes que reaparecen cuando podrían estar congelados o fuera ==")
for n, nodo in H.items():
    textos = [nodo["texto"]] + [op["texto"] + " " + op["resultado"] for op in nodo["opciones"]]
    for nombre, flags in QUITA.items():
        f = [x for x in flags if x in pos[n]]
        if f and any(nombre in t for t in textos):
            print(f"  {n}: menciona a {nombre} y puede tener {f}")

print("\n== Cereza presente sin haber sido socia (no socia_cereza en algun camino) ==")
def sin_flag(H, flag):
    # nodos alcanzables por algun camino que NO pase por una opcion que active 'flag'
    alc = {1}; cola=[1]
    while cola:
        n=cola.pop()
        for op in H[n]["opciones"]:
            if op.get("efectos",{}).get("flag") in (flag, "cereza_empleada", "cereza_resentida"): continue
            d=op["destino"]
            if d in H and d not in alc: alc.add(d); cola.append(d)
    return alc
s = sin_flag(H, "socia_cereza")
for n in ["c2_07","c3_06","c3_c2","c3_14","c3_x1","c4_03"]:
    print(f"  {n}: alcanzable sin ser socia = {n in s}")
