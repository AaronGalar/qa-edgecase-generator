import unittest
from generator import generar_dni, LETRAS_DNI

class TestGenerator(unittest.TestCase):

    def test_dni_valido_tiene_letra_correcta(self):
        dni = generar_dni(valido=True)
        numero = int(dni[:-1])
        letra = dni[-1]
        letra_esperada = LETRAS_DNI[numero % 23]
        self.assertEqual(letra, letra_esperada)

    def test_dni_invalido_tiene_letra_incorrecta(self):
        dni = generar_dni(valido=False)
        numero = int(dni[:-1])
        letra = dni[-1]
        letra_esperada = LETRAS_DNI[numero % 23]
        self.assertNotEqual(letra, letra_esperada)

if __name__ == "__main__":
    unittest.main()