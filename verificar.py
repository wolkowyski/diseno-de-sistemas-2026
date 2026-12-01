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


def check(path: Path) -> list[str]:
    problems = []
    text = path.read_text(encoding='utf8')
    if 'data:image' in text or 'image=' in text or '<img' in text:
        problems.append('tiene imágenes')
    try:
        root = ET.fromstring(text)
    except ET.ParseError as e:
        return [f'XML inválido: {e}']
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
