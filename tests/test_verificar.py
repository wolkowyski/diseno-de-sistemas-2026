"""Tests for verificar.py: it must catch the problems it promises to catch.

    py -m unittest
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import verificar  # noqa: E402

PAGE = (
    '<diagram name="{name}" id="{name}"><mxGraphModel><root>'
    '<mxCell id="0"/><mxCell id="1" parent="0"/>{cells}'
    '</root></mxGraphModel></diagram>'
)
SHAPE = '<mxCell id="a" value="Clase" style="rounded=0;" vertex="1" parent="1"/>'


def drawio(*pages: str) -> str:
    return '<mxfile host="test">' + ''.join(pages) + '</mxfile>'


class CheckTest(unittest.TestCase):
    def check(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'prueba.drawio'
            path.write_text(text, encoding='utf8')
            return verificar.check(path)

    def test_valid_diagram_has_no_problems(self):
        self.assertEqual(self.check(drawio(PAGE.format(name='Hoja 1', cells=SHAPE))), [])

    def test_embedded_image_is_rejected(self):
        cell = SHAPE.replace('rounded=0;', 'shape=image;image=data:image/png,AAAA;')
        self.assertIn('tiene imágenes', self.check(drawio(PAGE.format(name='Hoja 1', cells=cell))))

    def test_linked_image_is_rejected(self):
        cell = SHAPE.replace('rounded=0;', 'shape=image;image=https://example.com/a.png;')
        self.assertIn('tiene imágenes', self.check(drawio(PAGE.format(name='Hoja 1', cells=cell))))

    def test_html_image_in_a_label_is_rejected(self):
        cell = SHAPE.replace('value="Clase"', 'value="&lt;img src=&quot;a.png&quot;&gt;"')
        self.assertIn('tiene imágenes', self.check(drawio(PAGE.format(name='Hoja 1', cells=cell))))

    def test_invalid_xml_is_reported(self):
        problems = self.check('<mxfile><diagram>')
        self.assertEqual(len(problems), 1)
        self.assertTrue(problems[0].startswith('XML inválido'))

    def test_file_without_pages_is_reported(self):
        self.assertIn('no tiene páginas', self.check(drawio()))

    def test_empty_page_is_reported_by_name(self):
        text = drawio(PAGE.format(name='Hoja 1', cells=SHAPE), PAGE.format(name='Vacía', cells=''))
        self.assertEqual(self.check(text), ['la página «Vacía» está vacía'])

    def test_compressed_page_is_not_accepted_as_valid(self):
        # draw.io can save pages compressed; the check only accepts plain XML,
        # so a compressed page shows up as empty instead of passing unseen.
        text = drawio('<diagram name="Hoja 1" id="x">7ZxRb5swEMc/TR4bgQ0kfWzSdHuYtEmdNO3RBRe8Gow</diagram>')
        self.assertEqual(self.check(text), ['la página «Hoja 1» está vacía'])


class RepositoryTest(unittest.TestCase):
    def test_every_published_diagram_passes(self):
        files = sorted(verificar.ROOT.glob('*/*.drawio'))
        self.assertTrue(files)
        for path in files:
            with self.subTest(path=path.name):
                self.assertEqual(verificar.check(path), [])


if __name__ == '__main__':
    unittest.main()
