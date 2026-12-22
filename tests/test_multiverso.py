import unittest

from multiverso import (
    obtener_heroes,
    contar_heroes,
    agregar_heroe,
    existe_heroe,
    eliminar_heroe,
    universos
)


class TestMultiverso(unittest.TestCase):

    def setUp(self):
        """Restaurar los datos antes de cada prueba."""
        universos.clear()
        universos.update({
            "Tierra-616": ["Iron Man", "Thor", "Hulk"],
            "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
            "Tierra-199999": ["Spider-Man", "Ant-Man"],
            "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
            "Tierra-Mística": ["Doctor Strange", "Wong", "Bruja Escarlata"],
            "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
            "Tierra-Asgard": ["Thor", "Loki", "Valkyrie"]
        })

    def test_contar_heroes(self):
        self.assertEqual(
            contar_heroes("Tierra-616"), 3
        )

    def test_obtener_heroes(self):
        self.assertIn(
            "Thor",
            obtener_heroes("Tierra-616")
        )

    def test_agregar_heroe(self):
        agregar_heroe("Tierra-616", "Hawkeye")
        self.assertTrue(
            existe_heroe("Tierra-616", "Hawkeye")
        )

    def test_evitar_duplicados(self):
        agregar_heroe("Tierra-616", "Thor")
        self.assertEqual(
            contar_heroes("Tierra-616"), 3
        )

    def test_universo_inexistente(self):
        self.assertEqual(
            obtener_heroes("Tierra-999"), []
        )

    def test_universo_spiderman(self):
        self.assertEqual(
            contar_heroes("Tierra-120703"), 2
        )

    def test_universo_mistica(self):
        self.assertEqual(
            contar_heroes("Tierra-Mística"), 3
        )

    def test_universo_aracnida(self):
        self.assertEqual(
            contar_heroes("Tierra-Arácnida"), 2
        )

    def test_universo_asgard(self):
        self.assertEqual(
            contar_heroes("Tierra-Asgard"), 3
        )

    def test_eliminar_heroe_normal(self):
        resultado = eliminar_heroe("Tierra-616", "Thor")
        self.assertTrue(resultado)
        self.assertFalse(existe_heroe("Tierra-616", "Thor"))
        self.assertEqual(contar_heroes("Tierra-616"), 2)

    def test_eliminar_ultimo_heroe(self):
        eliminar_heroe("Tierra-838", "Doctor Strange")
        resultado = eliminar_heroe("Tierra-838", "Capitana Marvel")
        self.assertTrue(resultado)
        self.assertEqual(obtener_heroes("Tierra-838"), [])

    def test_eliminar_heroe_inexistente(self):
        resultado = eliminar_heroe("Tierra-616", "Batman")
        self.assertFalse(resultado)
        self.assertEqual(contar_heroes("Tierra-616"), 3)

    def test_eliminar_en_universo_inexistente(self):
        resultado = eliminar_heroe("Tierra-999", "Thor")
        self.assertFalse(resultado)
        self.assertNotIn("Tierra-999", universos)


if __name__ == "__main__":
    unittest.main()
