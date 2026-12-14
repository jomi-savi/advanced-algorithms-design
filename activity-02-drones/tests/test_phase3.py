import unittest
from generate_instances import generar
from common.graph import grafo_visibilidad
from common.evaluation import evaluar_ruta
from common.pareto import domina
from geo_heuristic.algorithm import resolver as greedy
from metaheuristic.algorithm import resolver as annealing

class Fase3(unittest.TestCase):
    def comprobar(self,i,g,f):
        self.assertTrue(f)
        for s in f:
            self.assertEqual(evaluar_ruta(i,g,s.ruta),s)
            self.assertFalse(any(domina(t.objetivos,s.objetivos) for t in f))
    def test_greedy(self):
        for n in (10,15,20,25):
            i,_=generar(n); g=grafo_visibilidad(i); self.comprobar(i,g,greedy(i,g))
    def test_annealing(self):
        i,_=generar(10); g=grafo_visibilidad(i); f=annealing(i,g,iteraciones=5)
        self.comprobar(i,g,f); self.assertEqual(f,annealing(i,g,iteraciones=5))
