"""Genera las tres gráficas exigidas a partir del resumen experimental."""
import argparse
import csv
from pathlib import Path


def generar(carpeta):
    import matplotlib.pyplot as plt
    carpeta = Path(carpeta)
    with (carpeta / 'resumen.csv').open(encoding='utf-8') as f:
        filas = list(csv.DictReader(f))
    for campo, titulo, unidad, log in (
        ('cpu_s', 'Tiempo medio frente a N', 'Tiempo CPU (s)', True),
        ('hipervolumen', 'Hipervolumen por instancia', 'Hipervolumen normalizado', False),
        ('diversidad', 'Diversidad de Pareto', 'Distancia media normalizada', False),
    ):
        fig, ax = plt.subplots(figsize=(7, 4))
        for alg in ('A', 'B', 'C'):
            grupo = sorted((r for r in filas if r['algoritmo'] == alg), key=lambda r: int(r['N']))
            ax.plot([int(r['N']) for r in grupo], [float(r[campo+'_media']) for r in grupo], marker='o', label=alg)
        if log:
            ax.set_yscale('log')
        ax.set_xticks(sorted({int(r['N']) for r in filas}))
        ax.set(xlabel='Destinos (N)', ylabel=unidad, title=titulo)
        ax.grid(alpha=.25); ax.legend(); fig.tight_layout()
        fig.savefig(carpeta / (campo+'.png'), dpi=200); plt.close(fig)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('carpeta', nargs='?', default='resultados'); generar(p.parse_args().carpeta)
