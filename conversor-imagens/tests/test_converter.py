import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image


ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from conversor_imagens.converter import converter_imagem, normalizar_formato


class ConversorImagensTestCase(unittest.TestCase):
    def test_normaliza_formato_jpg_para_jpeg(self):
        self.assertEqual(normalizar_formato("jpg"), "JPEG")

    def test_rejeita_formato_nao_suportado(self):
        with self.assertRaises(ValueError):
            normalizar_formato("gif")

    def test_converte_png_para_jpg(self):
        with tempfile.TemporaryDirectory() as pasta:
            pasta_temp = Path(pasta)
            entrada = pasta_temp / "imagem.png"
            Image.new("RGBA", (20, 20), (255, 0, 0, 128)).save(entrada)

            saida = converter_imagem(entrada, "jpg", pasta_temp)

            self.assertTrue(saida.exists())
            self.assertEqual(saida.suffix, ".jpg")

            with Image.open(saida) as imagem:
                self.assertEqual(imagem.format, "JPEG")
                self.assertEqual(imagem.mode, "RGB")

    def test_converte_jpg_para_webp(self):
        with tempfile.TemporaryDirectory() as pasta:
            pasta_temp = Path(pasta)
            entrada = pasta_temp / "foto.jpg"
            Image.new("RGB", (20, 20), (0, 0, 255)).save(entrada)

            saida = converter_imagem(entrada, "webp", pasta_temp)

            self.assertTrue(saida.exists())
            self.assertEqual(saida.suffix, ".webp")

            with Image.open(saida) as imagem:
                self.assertEqual(imagem.format, "WEBP")


if __name__ == "__main__":
    unittest.main()
