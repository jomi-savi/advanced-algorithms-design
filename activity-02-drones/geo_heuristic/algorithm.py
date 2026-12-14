"""Construcción voraz con Dijkstra y reserva energética."""
from heapq import heappush, heappop
from math import inf
from common.evaluation import evaluar_ruta
from common.pareto import actualizar_pareto
from common.geometry import EPS

PESOS=((1,0,0),(0,1,0),(0,0,1),(1/3,1/3,1/3),(.8,.1,.1),(.1,.8,.1),(.1,.1,.8))

def escalas(inst):
    n=len(inst.destinos)+1
    return (inst.bateria/inst.consumo*n, inst.bateria/inst.consumo*n*max(1,sum(z['peso'] for z in inst.sensibles)),n)

def coste(obj,pesos,esc):
    return sum(w*x/s for w,x,s in zip(pesos,obj,esc))

def camino(g,a,b,permitidos,pesos,esc):
    cola=[(0.,0.,a,(a,))]; mejor={a:(0.,0.)}
    while cola:
        c,d,u,r=heappop(cola)
        if (c,d)!=mejor[u]: continue
        if u==b: return r
        for v,e in g[u].items():
            if v!=b and v not in permitidos: continue
            k=(c+coste((e.distancia,e.riesgo,0),pesos,esc),d+e.distancia)
            if k<mejor.get(v,(inf,inf)):
                mejor[v]=k; heappush(cola,(*k,v,r+(v,)))
    return None

def construir(inst,g,pesos,orden=None,cache=None):
    esc=escalas(inst); aux=set(inst.auxiliares); estaciones=set(inst.estaciones)
    # Caminos candidatos ponderados y de mínima distancia, sin visitas intermedias.
    if cache is None: cache={}
    def caminos(a,b):
        if (a,b) not in cache:
            cache[a,b]=list(dict.fromkeys(r for w in (pesos,(1,0,0)) if (r:=camino(g,a,b,aux,w,esc)) is not None))
        return cache[a,b]
    def datos(r):
        ar=[g[a][b] for a,b in zip(r,r[1:])]
        return sum(e.distancia for e in ar),sum(e.riesgo for e in ar),sum(e.consumo for e in ar)
    def opciones(a,b,bateria):
        # Explora cadenas de estaciones sin repetirlas entre entregas.
        pila=[((a,),bateria,0.,0.,0,frozenset())]
        while pila:
            r,bat,d,k,n,usadas=pila.pop()
            for v in [b]+sorted(estaciones-usadas-{r[-1]}):
                for p in caminos(r[-1],v):
                    dd,kk,e=datos(p)
                    if e>bat+EPS: continue
                    rr=r+p[1:]
                    if v==b: yield rr,max(0,bat-e),(d+dd,k+kk,n)
                    else: pila.append((rr,inst.bateria,d+dd,k+kk,n+1,usadas|{v}))
    ruta=(inst.hub,); bat=inst.bateria; pendientes=list(orden or inst.destinos)
    while pendientes:
        candidatos=[]
        for b in (pendientes[:1] if orden is not None else pendientes):
            # Reserva para alcanzar alguna estación o, en la última entrega, el hub.
            refugios=estaciones|({inst.hub} if len(pendientes)==1 else set())
            reserva=min((datos(p)[2] for s in refugios for p in caminos(b,s)),default=inf)
            for r,rest,obj in opciones(ruta[-1],b,bat):
                if rest+EPS>=reserva: candidatos.append((coste(obj,pesos,esc),obj,-rest,r,rest,b))
        if not candidatos: return None
        _,_,_,r,bat,b=min(candidatos); ruta+=r[1:]; pendientes.remove(b)
    finales=list(opciones(ruta[-1],inst.hub,bat))
    if not finales: return None
    r,_,_=min(finales,key=lambda x:(coste(x[2],pesos,esc),x[2],x[0]))
    return evaluar_ruta(inst,g,ruta+r[1:])

def resolver(inst,g,pesos=PESOS):
    frente=[]
    for w in pesos:
        s=construir(inst,g,w)
        if s is not None: actualizar_pareto(frente,s)
    return frente
