"""Métricas de minimización sobre objetivos normalizados."""
from math import dist
from itertools import combinations

def normalizar(puntos, escalas):
    return [tuple(x/s for x,s in zip(p,escalas)) for p in puntos]

def hipervolumen(puntos, referencia):
    """Unión exacta de cajas mediante barrido recursivo por coordenadas."""
    if any(len(p)!=len(referencia) or any(x>r for x,r in zip(p,referencia)) for p in puntos):
        raise ValueError('Referencia no domina todos los puntos')
    def volumen(ps, ref):
        if not ps: return 0.
        if len(ref)==1: return ref[0]-min(p[0] for p in ps)
        cortes=sorted({p[0] for p in ps}|{ref[0]})
        return sum((b-a)*volumen([p[1:] for p in ps if p[0]<=a],ref[1:]) for a,b in zip(cortes,cortes[1:]))
    return volumen(puntos,referencia)

def diversidad(puntos):
    pares=list(combinations(set(puntos),2))
    return sum(dist(a,b) for a,b in pares)/len(pares) if pares else 0.
