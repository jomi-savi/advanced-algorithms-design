import unittest
from itertools import permutations
from generate_instances import generar
from common.models import Instancia
from common.graph import grafo_visibilidad
from common.evaluation import evaluar_ruta
from common.pareto import actualizar_pareto
from exact_bb.algorithm import resolver

class Fase2(unittest.TestCase):
    def test_instancias(self):
        for n in (10,15,20,25):
            i,r=generar(n); self.assertEqual(len(i.destinos),n)
            evaluar_ruta(i,grafo_visibilidad(i),r)
    def test_exhaustivo(self):
        i=Instancia({'H':(0,0),'A':(2,0),'B':(0,3),'C':(4,4)},'H',('A','B','C'),(),(),[],[{'centro':(2,2),'radio':1,'peso':2}],100)
        g=grafo_visibilidad(i); esperado=[]
        for p in permutations(i.destinos): actualizar_pareto(esperado,evaluar_ruta(i,g,('H',)+p+('H',)))
        f,c,_=resolver(i,g); self.assertTrue(c)
        self.assertEqual({s.objetivos for s in f},{s.objetivos for s in esperado})
    def test_recarga(self):
        i=Instancia({'H':(0,0),'A':(6,0),'S':(3,0)},'H',('A',),('S',),(),[],[],7)
        g=grafo_visibilidad(i); f,c,_=resolver(i,g); self.assertTrue(c); self.assertTrue(f)
        self.assertEqual(f[0].objetivos,(12.,0.,2))
        for s in f: self.assertEqual(evaluar_ruta(i,g,s.ruta),s)
    def test_limite(self):
        i,r=generar(10); f,c,k=resolver(i,grafo_visibilidad(i),1); self.assertFalse(c); self.assertEqual(k,1)
