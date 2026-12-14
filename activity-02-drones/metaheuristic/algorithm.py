"""Recocido simulado sobre permutaciones de entregas."""
import random
from math import exp
from geo_heuristic.algorithm import construir, coste, escalas, PESOS
from common.pareto import actualizar_pareto

def resolver(inst,g,semilla=42,iteraciones=500,temperatura=1.,alpha=.995,minima=.001,pesos=PESOS):
    if iteraciones<0 or temperatura<=0 or not 0<alpha<1 or minima<=0: raise ValueError('Parámetros inválidos')
    rng=random.Random(semilla); frente=[]; esc=escalas(inst)
    for w in pesos:
        cache={}; actual=construir(inst,g,w,cache=cache)
        if actual is None: continue
        actualizar_pareto(frente,actual)
        orden=[v for v in actual.ruta if v in inst.destinos]; t=temperatura
        for _ in range(iteraciones):
            if t<=minima or len(orden)<2: break
            i,j=sorted(rng.sample(range(len(orden)),2)); vecino=orden.copy()
            if rng.random()<.5: vecino[i],vecino[j]=vecino[j],vecino[i]
            else: vecino[i:j+1]=reversed(vecino[i:j+1])
            s=construir(inst,g,w,vecino,cache)
            if s is not None:
                actualizar_pareto(frente,s)
                delta=coste(s.objetivos,w,esc)-coste(actual.objetivos,w,esc)
                if delta<=0 or rng.random()<exp(-delta/t): actual,orden=s,vecino
            t*=alpha
    return frente
