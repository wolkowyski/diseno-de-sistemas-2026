"""Checks that every .drawio file opens (valid XML with at least one page with shapes) and
that none has embedded or linked images: the repository only publishes the group's own
diagrams.

    py verificar.py
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).parent


def has_image(text: str) -> bool:
    return 'data:image' in text or 'image=' in text or '<img' in text.lower()


def check(path: Path) -> list[str]:
    problems = []
    text = path.read_text(encoding='utf8')
    try:
        root = ET.fromstring(text)
    except ET.ParseError as e:
        return [f'XML inválido: {e}']
    # Labels with HTML are stored escaped inside the value attribute
    # (value="&lt;img ..."), so the images are searched in the decoded values.
    values = [v for element in root.iter() for v in element.attrib.values()]
    if any(has_image(v) for v in [text, *values]):
        problems.append('tiene imágenes')
    pages = root.findall('diagram')
    if not pages:
        problems.append('no tiene páginas')
    for page in pages:
        model = page.find('mxGraphModel')
        shapes = model.findall('./root/mxCell[@vertex="1"]') if model is not None else []
        if not shapes:
            problems.append(f'la página «{page.get("name")}» está vacía')
    return problems


def main() -> int:
    # Windows uses the ANSI code page when the output is redirected, which turns
    # "pág." into "p?g."; force UTF-8 like a modern terminal.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf8')
    files = sorted(ROOT.glob('*/*.drawio'))
    failed = 0
    for path in files:
        problems = check(path)
        pages = len(re.findall(r'<diagram ', path.read_text(encoding='utf8')))
        status = 'OK' if not problems else 'ERROR: ' + '; '.join(problems)
        print(f'{path.relative_to(ROOT).as_posix():60} {pages:2} pág.  {status}')
        failed += bool(problems)
    print(f'\n{len(files)} archivos, {failed} con problemas')
    return 1 if failed or not files else 0


if __name__ == '__main__':
    sys.exit(main())
