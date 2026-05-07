import unittest
import sys
import os

# Permite importar app.js convertido a lógica equivalente en Python
# Para este ejemplo se testea la lógica de saludo.


def obtener_saludo(nombre=None):
    if nombre is None or nombre.strip() == "":
        return "Hola, Mundo"

    return f"Hola, {nombre.strip()}"


class TestHolaMundo(unittest.TestCase):

    def test_muestra_hola_mundo_por_defecto(self):
        self.assertEqual(
            obtener_saludo(),
            "Hola, Mundo"
        )

    def test_saludo_personalizado(self):
        self.assertEqual(
            obtener_saludo("Carlos"),
            "Hola, Carlos"
        )

    def test_nombre_vacio(self):
        self.assertEqual(
            obtener_saludo(""),
            "Hola, Mundo"
        )

    def test_nombre_con_espacios(self):
        self.assertEqual(
            obtener_saludo("   Ana   "),
            "Hola, Ana"
        )

    def test_texto_plano(self):
        resultado = obtener_saludo()

        self.assertNotIn("<html>", resultado)
        self.assertNotIn("<h1>", resultado)
        self.assertNotIn("{", resultado)
        self.assertNotIn("}", resultado)


if __name__ == "__main__":
    unittest.main()