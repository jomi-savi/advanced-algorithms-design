import unittest
from common.geometry import *
from common.models import Instancia
from common.graph import grafo_visibilidad
from common.evaluation import evaluar_ruta, Solucion
from common.pareto import actualizar_pareto, domina

class Pruebas(unittest.TestCase):
    def test_distancia(self): self.assertEqual(distancia((0,0),(3,4)),5)
    def test_cruce(self): self.assertTrue(interseccion((0,0),(2,2),(0,2),(2,0)))
    def test_contacto(self): self.assertTrue(interseccion((0,0),(2,0),(2,0),(3,0)))
    def test_separados(self): self.assertFalse(interseccion((0,0),(1,0),(2,0),(3,0)))
    def test_poligono(self):
        p=[(1,1),(3,1),(3,3),(1,3)]
        self.assertTrue(dentro((2,2),p)); self.assertTrue(dentro((1,2),p)); self.assertFalse(dentro((0,0),p))
        self.assertFalse(segmento_valido((0,2),(4,2),[p])); self.assertTrue(segmento_valido((0,0),(4,0),[p]))
    def test_riesgo(self):
        self.assertAlmostEqual(longitud_circulo((-3,0),(3,0),(0,0),2),4)
        self.assertAlmostEqual(longitud_circulo((0,0),(1,0),(0,0),2),1)
        self.assertEqual(longitud_circulo((-3,2),(3,2),(0,0),2),0)
    def test_ruta(self):
        i=Instancia({'H':(0,0),'D':(3,0),'S':(4,0)},'H',('D',),('S',),(),[],[],5)
        g=grafo_visibilidad(i)
        self.assertEqual(evaluar_ruta(i,g,['H','D','S','H']).objetivos,(8,0,1))
        with self.assertRaises(ValueError): evaluar_ruta(i,g,['H','D','H'])
        with self.assertRaises(ValueError): evaluar_ruta(i,g,['H','D','S','D','H'])
    def test_pareto(self):
        f=[]
        for v in [(2,2,1),(1,2,1),(2,1,1),(3,3,2),(1,2,1)]: actualizar_pareto(f,Solucion((),v))
        self.assertEqual({s.objetivos for s in f},{(1,2,1),(2,1,1)})
if __name__=='__main__': unittest.main()
