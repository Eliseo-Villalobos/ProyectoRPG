import random, collections, juego
from historia import historia as h
def jugar(seed, personaje, estrategia):
    random.seed(seed); j=None; n=1; pasos=0; eventos=collections.Counter(); minE=999; deuda=False
    while not juego.es_final(h,n):
        ops=juego.opciones_disponibles(h,n,j); assert ops,n
        if j is None: i=personaje
        elif estrategia=="sensato":
            acc={o.get("accion"):k for k,o in enumerate(ops) if "accion" in o}
            if juego.es_evento(n): i=0
            elif j["vida"]<j["vida_max"]*0.5 and "curar" in acc: i=acc["curar"]
            elif j["energia"]<30 and ("comer" in acc or "dormir" in acc): i=acc.get("comer",acc.get("dormir"))
            elif "trabajar" in acc and j["energia"]>=40: i=acc["trabajar"]
            else: i=random.choice([k for k,o in enumerate(ops) if "accion" not in o])
        elif estrategia=="cuidadoso":
            # descansa si lo necesita, si no elige al azar entre opciones de historia
            acc=[k for k,o in enumerate(ops) if "accion" in o]
            i = acc[0] if acc and j["energia"]<30 else random.choice([k for k,o in enumerate(ops) if "accion" not in o] or acc)
        else: i=random.randrange(len(ops))
        n,_,j=juego.procesar_decision(h,n,i,j); pasos+=1
        if juego.es_evento(n): eventos[n]+=1
        if j: minE=min(minE,j["energia"]); deuda |= j["dinero"]<0
        assert pasos<5000
    return n, pasos, eventos, deuda
for est in ["azar","sensato"]:
    for p,nom in enumerate(["Cocardo","Manzanuela","Melonie","Naranjo"]):
        fin=collections.Counter(); ev=collections.Counter(); deu=0; P=[]
        for s in range(3000):
            n,pasos,e,d=jugar(s,p,est); fin[n]+=1; ev+=e; deu+=d; P.append(pasos)
        print(f"{est:10} {nom:10} game_over {fin['game_over']/30:5.1f}%  f_deuda {fin['f_deuda']/30:5.1f}%  cayo en deuda {deu/30:5.1f}%  pasos prom {sum(P)/len(P):.0f}  finales {len(fin)}")
