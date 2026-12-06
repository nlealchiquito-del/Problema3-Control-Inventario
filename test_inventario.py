import unittest

from inventario import INVENTARIO, cantidad_a_pedir, lista_de_solicitud


class InventarioTests(unittest.TestCase):
    def test_solicita_diferencia_cuando_stock_es_insuficiente(self):
        self.assertEqual(cantidad_a_pedir(3, 8), 5)

    def test_no_solicita_cuando_stock_alcanza_o_supera_minimo(self):
        self.assertEqual(cantidad_a_pedir(8, 8), 0)
        self.assertEqual(cantidad_a_pedir(10, 8), 0)

    def test_inventario_y_lista_de_solicitud(self):
        self.assertGreaterEqual(len(INVENTARIO), 5)
        solicitudes = lista_de_solicitud(INVENTARIO)
        self.assertEqual(solicitudes[0], {"nombre": "Cuaderno", "cantidad_solicitada": 2})
        self.assertEqual(solicitudes[1], {"nombre": "Lapiz", "cantidad_solicitada": 0})


if __name__ == "__main__":
    unittest.main()
