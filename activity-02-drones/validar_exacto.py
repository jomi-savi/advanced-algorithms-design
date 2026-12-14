
from time import process_time
from generate_instances import generar
from common.graph import grafo_visibilidad
from common.evaluation import evaluar_ruta
from exact_bb.algorithm import resolver

inst, _ = generar(5, semilla=42)
g = grafo_visibilidad(inst)

inicio = process_time()

frente, completo, estados = resolver(
    inst, g, limite=1000000
)

tiempo = process_time() - inicio

print("Destinos:", len(inst.destinos))
print("Busqueda completa:", completo)
print("Estados explorados:", estados)
print("Tiempo CPU:", round(tiempo, 6), "s")
print("Soluciones Pareto:", len(frente))

for i, solucion in enumerate(frente, 1):
    evaluada = evaluar_ruta(inst, g, solucion.ruta)
    print(f"\nSolucion {i}")
    print("Ruta:", solucion.ruta)
    print("Objetivos:", evaluada.objetivos)

