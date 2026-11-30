"""Validación y experimentación reproducible. Python 3.8+, Linux."""
import argparse
import csv
import itertools
import json
import platform
import random
import time
import tracemalloc
from pathlib import Path
from algorithms import lcs_recursiva, lcs_hirschberg, lcs_dp_tabular

FUNCIONES = {'A': lcs_recursiva, 'B': lcs_hirschberg, 'C': lcs_dp_tabular}
SALIDA = Path(__file__).resolve().parent / 'resultados'


def subsecuencia(z, x):
    it = iter(x)
    return all(any(c == a for a in it) for c in z)


def validar(z, x, y, longitud):
    if len(z) != longitud or not subsecuencia(z, x) or not subsecuencia(z, y):
        raise ValueError('LCS incorrecta')


def pruebas():
    cadenas = [''.join(p) for n in range(5) for p in itertools.product('AB', repeat=n)]
    for x in cadenas:
        for y in cadenas:
            # Oráculo independiente: enumeración de subsecuencias de x.
            longitud = max(len(z) for k in range(len(x)+1)
                           for p in itertools.combinations(x, k)
                           if subsecuencia(z := ''.join(p), y))
            for f in FUNCIONES.values():
                validar(f(x,y), x,y,longitud)
    for x,y,k in [('ABCBDAB','BDCABA',4), ('A'*1000,'BA',1), ('BA','A'*1000,1), ('AAAA','BBBB',0)]:
        for nombre,f in FUNCIONES.items():
            if nombre != 'A' or len(x)+len(y)<30:
                validar(f(x,y),x,y,k)
    print('Pruebas superadas: 961 parejas exhaustivas y casos adicionales.')


def medir(f,x,y):
    tiempos=[]
    for _ in range(5):
        inicio=time.process_time()
        z=f(x,y)
        if _ == 0:
            primera = z
        elif z != primera:
            raise ValueError("Resultado no reproducible")
        tiempos.append(time.process_time()-inicio)
    tracemalloc.start()
    try:
        f(x,y)
        pico=tracemalloc.get_traced_memory()[1]/1024
    finally:
        tracemalloc.stop()
    return z, sum(tiempos)/len(tiempos), pico


def guardar(nombre, filas):
    with (SALIDA/nombre).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(filas[0]))
        w.writeheader(); w.writerows(filas)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-n',type=int,default=10000,choices=[12,100,500,1000,2000,5000,10000])
    args=parser.parse_args()
    pruebas()
    SALIDA.mkdir(exist_ok=True)
    info={'sistema':platform.platform(),'python':platform.python_version(),'procesador':platform.processor() or platform.machine()}
    for archivo,clave,prefijo in [('/proc/cpuinfo','cpu','model name'),('/proc/meminfo','ram','MemTotal')]:
        try:
            info[clave]=next(l.split(':',1)[1].strip() for l in Path(archivo).read_text().splitlines() if l.startswith(prefijo))
        except (OSError,StopIteration):
            pass
    (SALIDA/'entorno.json').write_text(json.dumps(info,ensure_ascii=False,indent=2),encoding='utf-8')
    rng=random.Random(42)
    filas=[]
    for n in [4,6,8,10,12,100,500,1000,2000,5000,10000]:
        if n>args.max_n:
            break
        print(f"Iniciando N={n}",flush=True)
        x,y=(''.join(rng.choices('ACGT',k=n)) for _ in range(2))
        (SALIDA/f'dataset_N{n}.txt').write_text(f'X={x}\nY={y}\n',encoding='utf-8')
        longitud=None
        fila={'N':n,'LCS_len':None}
        for nombre,f in FUNCIONES.items():
            if nombre=='A' and n>12:
                fila.update({f'CPU_{nombre}_s':'',f'Mem_{nombre}_KiB':'',f'Estado_{nombre}':'No ejecutado'})
                continue
            print(f"  Algoritmo {nombre}: CPU y memoria",flush=True)
            z,t,m=medir(f,x,y)
            if longitud is None:
                longitud=len(z)
                fila['LCS_len']=longitud
            validar(z,x,y,longitud)
            fila.update({f'CPU_{nombre}_s':f'{t:.9f}',f'Mem_{nombre}_KiB':f'{m:.3f}',f'Estado_{nombre}':'OK'})
        filas.append(fila)
        print(f'N={n}: LCS={longitud}',flush=True)
        guardar('resultados_experimentos.csv',filas)
    casos=[]
    for n in [4,6,8,10,12]:
        for caso,x,y,k in [('Identicas','A'*n,'A'*n,n),('Disjuntas','A'*n,'C'*n,0)]:
            fila={'N':n,'Caso':caso,'LCS_len':k}
            for nombre,f in FUNCIONES.items():
                z,t,m=medir(f,x,y)
                validar(z,x,y,k)
                fila.update({f'CPU_{nombre}_s':f'{t:.9f}',f'Mem_{nombre}_KiB':f'{m:.3f}',f'Estado_{nombre}':'OK'})
            casos.append(fila)
            guardar('resultados_casos.csv',casos)
    print('Resultados guardados en resultados/.')

if __name__=='__main__':
    main()
