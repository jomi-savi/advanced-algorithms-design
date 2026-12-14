from dataclasses import dataclass
from .geometry import distancia, segmento_valido, longitud_circulo, dentro

@dataclass(frozen=True)
class Arista:
    distancia: float
    riesgo: float
    consumo: float

def grafo_visibilidad(inst):
    g={k:{} for k in inst.puntos}
    for i,a in inst.puntos.items():
        if any(dentro(a,p) for p in inst.poligonos): raise ValueError(f'Punto restringido: {i}')
        for j,b in inst.puntos.items():
            if i==j or not segmento_valido(a,b,inst.poligonos): continue
            d=distancia(a,b)
            if d==0: raise ValueError('Puntos coincidentes')
            r=sum(z['peso']*longitud_circulo(a,b,z['centro'],z['radio']) for z in inst.sensibles)
            g[i][j]=Arista(d,r,d*inst.consumo)
    return g
