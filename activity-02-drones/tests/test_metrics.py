import unittest
from common.metrics import hipervolumen,diversidad,normalizar
class Metricas(unittest.TestCase):
    def test_caja(self): self.assertEqual(hipervolumen([(1,1,1)],(3,3,3)),8)
    def test_union(self): self.assertEqual(hipervolumen([(1,2,1),(2,1,1)],(3,3,3)),6)
    def test_vacio(self): self.assertEqual(hipervolumen([], (1,1,1)),0)
    def test_diversidad(self): self.assertEqual(diversidad([(0,0,0),(1,0,0)]),1)
    def test_normalizar(self): self.assertEqual(normalizar([(2,4,6)],(2,2,3)),[(1,2,2)])
