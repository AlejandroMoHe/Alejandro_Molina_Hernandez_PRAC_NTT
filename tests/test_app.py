import unittest


def obtener_saludo(nombre=None, idioma="es"):
    saludos = {
        "es": "Hola",
        "en": "Hello",
        "fr": "Bonjour"
    }

    base = saludos.get(idioma, "Hola")

    if nombre is None or nombre.strip() == "":
        return f"{base}, Mundo" if idioma != "fr" else "Bonjour, le Monde"

    nombre = nombre.strip()

    if idioma == "fr":
        return f"Bonjour, {nombre}"

    if idioma == "en":
        return f"Hello, {nombre}"

    return f"Hola, {nombre}"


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

    # =========================
    # RF6 - Selección de idioma
    # =========================

    def test_idioma_espanol(self):
        self.assertEqual(
            obtener_saludo(idioma="es"),
            "Hola, Mundo"
        )

    def test_idioma_ingles(self):
        self.assertEqual(
            obtener_saludo(idioma="en"),
            "Hello, World"
        )

    def test_idioma_frances(self):
        self.assertEqual(
            obtener_saludo(idioma="fr"),
            "Bonjour, le Monde"
        )

    def test_idioma_ingles_con_nombre(self):
        self.assertEqual(
            obtener_saludo("Carlos", idioma="en"),
            "Hello, Carlos"
        )

    def test_idioma_frances_con_nombre(self):
        self.assertEqual(
            obtener_saludo("Ana", idioma="fr"),
            "Bonjour, Ana"
        )


if __name__ == "__main__":
    unittest.main()