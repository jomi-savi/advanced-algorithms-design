"""Genera tablas Markdown de resultados sin modificar los CSV originales."""
import argparse
import csv
from pathlib import Path


def generar(carpeta):
    carpeta = Path(carpeta)
    with (carpeta / 'resumen.csv').open(encoding='utf-8') as f:
        filas = list(csv.DictReader(f))
    if not filas:
        raise ValueError('Resumen vacío')
    lineas = ['# Resultados experimentales', '', '| N | Alg. | CPU (s) | Memoria (KiB) | HV | Diversidad | Soluciones | Búsquedas A completas |', '|---:|:---:|---:|---:|---:|---:|---:|:---:|']
    for r in sorted(filas, key=lambda r: (int(r['N']), r['algoritmo'])):
        def fmt(k, escala=1):
            if k=='memoria_bytes' and not r[k+'_desv']: return f"{float(r[k+'_media'])/escala:.4g}"
            return f"{float(r[k+'_media'])/escala:.4g} ± {float(r[k+'_desv'])/escala:.3g}"
        completas = f"{r['completas']}/{r['replicas']}" if r['algoritmo']=='A' else '—'
        lineas.append('| ' + ' | '.join([r['N'], r['algoritmo'], fmt('cpu_s'), fmt('memoria_bytes',1024), fmt('hipervolumen'), fmt('diversidad'), fmt('soluciones'), completas]) + ' |')
    lineas += ['', 'Valores: media ± desviación estándar muestral, salvo memoria (una medición por algoritmo e instancia). Con una réplica, la desviación exportada es cero por convenio, no una estimación de variabilidad.', 'Comparar HV únicamente dentro de cada instancia. Una frontera vacía no representa una solución factible.']
    destino = carpeta / 'tablas.md'
    destino.write_text('\n'.join(lineas)+'\n', encoding='utf-8')
    return destino

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('carpeta', nargs='?', default='resultados'); print(generar(p.parse_args().carpeta))
