import unittest

from check_senha import (
    SIMBOLOS,
    TAMANHO_MAXIMO,
    TAMANHO_MINIMO,
    avaliar,
    gerar,
)


class GerarSenhaTests(unittest.TestCase):
    def test_default_length_and_character_classes(self):
        senha = gerar()
        self.assertEqual(len(senha), 16)
        self.assertRegex(senha, r"[a-z]")
        self.assertRegex(senha, r"[A-Z]")
        self.assertRegex(senha, r"\d")
        self.assertTrue(any(char in SIMBOLOS for char in senha))

    def test_requested_lengths(self):
        for tamanho in (TAMANHO_MINIMO, 12, 32, TAMANHO_MAXIMO):
            with self.subTest(tamanho=tamanho):
                self.assertEqual(len(gerar(tamanho)), tamanho)

    def test_invalid_lengths_raise_value_error(self):
        for tamanho in (0, 1, 7, TAMANHO_MAXIMO + 1, -1, 3.5, True, "16"):
            with self.subTest(tamanho=tamanho):
                with self.assertRaises(ValueError):
                    gerar(tamanho)

    def test_generated_password_is_evaluated_as_strong(self):
        for _ in range(100):
            veredito, _, _ = avaliar(gerar(16))
            self.assertTrue(veredito.startswith("Forte"))


if __name__ == "__main__":
    unittest.main()
