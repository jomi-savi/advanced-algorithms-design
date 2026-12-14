from dataclasses import dataclass
import json
from math import isfinite

@dataclass
class Instancia:
    puntos: dict
    hub: str
    destinos: tuple
    estaciones: tuple
    auxiliares: tuple
    poligonos: list
    sensibles: list
    bateria: float
    consumo: float = 1.0

    def __post_init__(self):
        ids=(self.hub,)+self.destinos+self.estaciones+self.auxiliares
        if len(set(ids))!=len(ids) or set(ids)!=set(self.puntos):
            raise ValueError('Identificadores inconsistentes')
        if not all(isfinite(v) and v>0 for v in (self.bateria,self.consumo)):
            raise ValueError('Batería o consumo inválidos')
        if any(len(p)!=2 or not all(isfinite(x) for x in p) for p in self.puntos.values()):
            raise ValueError('Coordenadas inválidas')
        if any(len(p)<3 for p in self.poligonos): raise ValueError('Polígono inválido')
        if any(z['radio']<=0 or z['peso']<0 for z in self.sensibles): raise ValueError('Zona sensible inválida')

    @classmethod
    def cargar(cls,ruta):
        with open(ruta,encoding='utf-8') as f: d=json.load(f)
        for k in ('destinos','estaciones','auxiliares'): d[k]=tuple(d[k])
        return cls(**d)
