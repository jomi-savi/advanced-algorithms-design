"""Generación reproducible de instancias y testigos de factibilidad."""
import json
import random
from pathlib import Path
from common.models import Instancia
from common.graph import grafo_visibilidad
from common.evaluation import evaluar_ruta
from common.geometry import segmento_valido


def generar(n, semilla=42):
    rng = random.Random(semilla)
    pol = [[(12,12),(23,12),(23,23),(12,23)],
           [(72,15),(85,15),(85,28),(72,28)],
           [(72,72),(85,72),(85,85),(72,85)]]
    puntos = {'H':(50,50),'S1':(30,50),'S2':(50,25),'S3':(50,75)}
    auxiliares = []
    for i,p in enumerate(pol):
        x,y=p[0]; X,Y=p[2]
        for j,q in enumerate([(x-1,y-1),(X+1,y-1),(X+1,Y+1),(x-1,Y+1)]):
            k=f'W{i}_{j}'; puntos[k]=q; auxiliares.append(k)
    destinos=[]; testigo=['H','S1']
    for i in range(n):
        s=('S1','S2','S3')[i%3]
        x,y=puntos[s]
        while True:
            q=(rng.randint(x-18,x+18),rng.randint(y-18,y+18))
            if q not in puntos.values() and segmento_valido(puntos[s],q,pol): break
        k=f'D{i+1}'; puntos[k]=q; destinos.append(k)
        if testigo[-1]!=s: testigo.append(s)
        testigo.extend([k,s])
    testigo.append('H')
    inst=Instancia(puntos,'H',tuple(destinos),('S1','S2','S3'),tuple(auxiliares),pol,
        [{'centro':(38,42),'radio':14,'peso':2},{'centro':(57,62),'radio':17,'peso':3},{'centro':(55,20),'radio':10,'peso':1}],150)
    evaluar_ruta(inst,grafo_visibilidad(inst),testigo)
    return inst,testigo

if __name__=='__main__':
    carpeta=Path(__file__).parent/'instances'; carpeta.mkdir(exist_ok=True)
    for n in (10,15,20,25):
        inst,ruta=generar(n)
        (carpeta/f'N{n}.json').write_text(json.dumps(vars(inst),indent=2),encoding='utf-8')
        print(n,evaluar_ruta(inst,grafo_visibilidad(inst),ruta).objetivos)
