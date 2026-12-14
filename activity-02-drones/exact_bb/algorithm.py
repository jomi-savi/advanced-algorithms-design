"""Búsqueda en el grafo con poda multiobjetivo y presupuesto de estados."""
from common.geometry import EPS, distancia
from common.evaluation import Solucion
from common.pareto import actualizar_pareto, domina


def resolver(inst,g,limite=100000):
    if limite<1: raise ValueError('Límite inválido')
    frente=[]; estados=0; completo=True
    # Cota por salida obligatoria: cada destino pendiente debe salir una vez.
    obligatorios=(inst.hub,)+inst.destinos
    salida={v:min((distancia(inst.puntos[v],inst.puntos[t]) for t in obligatorios if t!=v),default=0.) for v in inst.destinos}
    # Un estado equivalente tiene igual posición y destinos pendientes.
    etiquetas={}
    pila=[((inst.hub,),frozenset(inst.destinos),inst.bateria,(0.,0.,0))]
    while pila:
        if estados>=limite:
            completo=False; break
        ruta,pendientes,bateria,costes=pila.pop(); estados+=1
        u=ruta[-1]
        if u==inst.hub and len(ruta)>1:
            actualizar_pareto(frente,Solucion(ruta,costes)); continue
        # Cota: al menos la distancia directa al hub.
        cota=(costes[0]+max(distancia(inst.puntos[u],inst.puntos[inst.hub]),sum(salida[v] for v in sorted(pendientes))),costes[1],costes[2])
        if any(domina(s.objetivos,(cota[0]-EPS*max(1.,cota[0]),cota[1],cota[2])) for s in frente): continue
        clave=(u,pendientes)
        prev=etiquetas.setdefault(clave,[])
        if any(b>=bateria and all(x<=y for x,y in zip(c,costes)) for b,c in prev): continue
        prev[:]=[(b,c) for b,c in prev if not (bateria>=b and all(x<=y for x,y in zip(costes,c)))]
        prev.append((bateria,costes))
        opciones=[]
        for v,a in g[u].items():
            if v==inst.hub and pendientes: continue
            if v in inst.destinos and v not in pendientes: continue
            if a.consumo>bateria+EPS: continue
            recarga=v in inst.estaciones
            nuevo=(costes[0]+a.distancia,costes[1]+a.riesgo,costes[2]+int(recarga))
            opciones.append((ruta+(v,),pendientes-{v},inst.bateria if recarga else max(0,bateria-a.consumo),nuevo))
        # Explorar entregas cercanas primero; no elimina alternativas.
        opciones.sort(key=lambda e:(e[0][-1] not in pendientes,e[3][0]),reverse=True)
        pila.extend(opciones)
    return frente,completo,estados
