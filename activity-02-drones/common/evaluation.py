from dataclasses import dataclass
from .geometry import EPS

@dataclass(frozen=True)
class Solucion:
    ruta: tuple
    objetivos: tuple

def evaluar_ruta(inst,g,ruta):
    """Cada visita a estación implica recarga completa; hub solo en extremos."""
    if len(ruta)<2 or ruta[0]!=inst.hub or ruta[-1]!=inst.hub or inst.hub in ruta[1:-1]:
        raise ValueError('Hub incorrecto')
    visitas=[p for p in ruta if p in inst.destinos]
    if len(visitas)!=len(inst.destinos) or set(visitas)!=set(inst.destinos):
        raise ValueError('Entregas incorrectas')
    bateria=inst.bateria; distancia=riesgo=0.0; recargas=0
    for a,b in zip(ruta,ruta[1:]):
        ar=g.get(a,{}).get(b)
        if ar is None: raise ValueError('Arista no permitida')
        bateria-=ar.consumo
        if bateria < -EPS: raise ValueError('Batería insuficiente')
        bateria=max(0,bateria)
        distancia+=ar.distancia; riesgo+=ar.riesgo
        if b in inst.estaciones:
            bateria=inst.bateria; recargas+=1
    return Solucion(tuple(ruta),(distancia,riesgo,recargas))
