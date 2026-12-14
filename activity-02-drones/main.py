"""Experimentos reproducibles. Tiempo y memoria se miden por separado."""
import argparse,csv,json,platform,sys,time,tracemalloc,statistics
from pathlib import Path
from common.models import Instancia
from common.graph import grafo_visibilidad
from common.evaluation import evaluar_ruta
from common.metrics import normalizar,hipervolumen,diversidad
from exact_bb.algorithm import resolver as exacto
from geo_heuristic.algorithm import resolver as voraz, escalas
from metaheuristic.algorithm import resolver as recocido

def guardar(path,filas):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(filas[0])); w.writeheader(); w.writerows(filas)

def ejecutar(args):
    out=Path(args.salida); out.mkdir(parents=True,exist_ok=True)
    filas=[]; soluciones=[]; resumen=[]
    for archivo in args.instancias:
        inst=Instancia.cargar(archivo); g=grafo_visibilidad(inst); n=len(inst.destinos)
        grupos=[]
        for nombre in ('A','B','C'):
            for replica in range(args.replicas):
                semilla=args.semilla+replica
                def run():
                    if nombre=='A': return exacto(inst,g,args.limite)
                    if nombre=='B': return voraz(inst,g),None,None
                    return recocido(inst,g,semilla=semilla,iteraciones=args.iteraciones),None,None
                inicio=time.process_time(); frente,completo,estados=run(); cpu=time.process_time()-inicio
                pico=None
                if replica==0:
                    tracemalloc.start()
                    try:
                        otro=run(); pico=tracemalloc.get_traced_memory()[1]
                    finally: tracemalloc.stop()
                    assert (frente,completo,estados)==otro, 'Ejecuciones no reproducibles'
                for s in frente:
                    assert evaluar_ruta(inst,g,s.ruta)==s
                    soluciones.append(dict(instancia=str(archivo),algoritmo=nombre,replica=replica+1,distancia=s.objetivos[0],riesgo=s.objetivos[1],recargas=s.objetivos[2],ruta=json.dumps(s.ruta)))
                fila=dict(instancia=str(archivo),N=n,algoritmo=nombre,replica=replica+1,semilla=semilla,cpu_s=cpu,memoria_bytes=pico,completo=completo,estados=estados,soluciones=len(frente))
                grupos.append((fila,[s.objetivos for s in frente])); print(f'{archivo} {nombre} réplica {replica+1}: {cpu:.3f}s, {len(frente)} soluciones',flush=True)
        esc=escalas(inst)
        todos=[p for _,ps in grupos for p in normalizar(ps,esc)]
        ref=tuple(max(1.,max((p[i] for p in todos),default=0.))*1.1 for i in range(3))
        for fila,ps in grupos:
            norm=normalizar(ps,esc); fila.update(hipervolumen=hipervolumen(norm,ref),diversidad=diversidad(norm),referencia=json.dumps(ref),escalas=json.dumps(esc)); filas.append(fila)
        for nombre in ('A','B','C'):
            fs=[f for f,_ in grupos if f['algoritmo']==nombre]; r=dict(instancia=str(archivo),N=n,algoritmo=nombre,replicas=len(fs),completas=sum(f['completo'] is True for f in fs))
            for k in ('cpu_s','memoria_bytes','hipervolumen','diversidad','soluciones'):
                vs=[f[k] for f in fs if f[k] is not None]; r[k+'_media']=statistics.mean(vs); r[k+'_desv']=statistics.stdev(vs) if len(vs)>1 else (None if k=='memoria_bytes' else 0.)
            r['replicas_memoria']=sum(f['memoria_bytes'] is not None for f in fs)
            resumen.append(r)
        guardar(out/'replicas.csv',filas); guardar(out/'resumen.csv',resumen)
        if soluciones: guardar(out/'pareto.csv',soluciones)
    (out/'entorno.json').write_text(json.dumps(dict(python=sys.version,plataforma=platform.platform(),procesador=platform.processor(),replicas_memoria_por_algoritmo_instancia=1,parametros=vars(args)),indent=2),encoding='utf-8')

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('instancias',nargs='*',default=[f'instances/N{n}.json' for n in (10,15,20,25)]); p.add_argument('--replicas',type=int,default=5); p.add_argument('--limite',type=int,default=10000); p.add_argument('--iteraciones',type=int,default=100); p.add_argument('--semilla',type=int,default=42); p.add_argument('--salida',default='resultados'); a=p.parse_args()
    if a.replicas<1 or a.limite<1 or a.iteraciones<0: p.error('Parámetros inválidos')
    ejecutar(a)
