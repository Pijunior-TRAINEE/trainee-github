import sys
import unittest
from pathlib import Path

# TODO(organizacao): depois de organizar o projeto, o código-fonte
# deixa de ficar na mesma pasta que este arquivo. Ajuste o caminho abaixo.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from calcular_aprovacao import calcular_media, esta_aprovado  # noqa: E402


class TestCalculo(unittest.TestCase):
    def test_media_simples(self):
        self.assertEqual(calcular_media([6, 8, 10]), 8)

    def test_media_sete_aprova(self):
        self.assertTrue(esta_aprovado(7.0))

    def test_media_abaixo_de_sete_reprova(self):
        self.assertFalse(esta_aprovado(6.9))


if __name__ == "__main__":
    unittest.main()
