r"""Kvalitetslyftet omgång 218: pilen i Matf1 3.100 pekade bort från kajen fast båten dras mot den.

    python -X utf8 tools/baten-mot-kajen-2026-12-24.py [--skriv]
"""
import importlib.util
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)

BYTEN = [
    ('<line x1="169" y1="177" x2="150" y2="177"', '<line x1="157" y1="177" x2="176" y2="177"'),
    ('<polygon points="146,177 156,172 156,182"', '<polygon points="184,177 174,172 174,182"'),
    ('<text x="154" y="195" font-size="12"', '<text x="120" y="208" font-size="13"'),
    ('>3 m</text>', '>3,0 m</text>'),
    ('<text x="311" y="123" font-size="14"', '<text x="342" y="127" font-size="14"'),
]


def rita(svg):
    for gammal, ny in BYTEN:
        assert gammal in svg or ny in svg, gammal
        svg = svg.replace(gammal, ny)
    return svg


if __name__ == '__main__':
    k = Strangbyte('matf1')
    q = cirklar.ga(k.kopia('3.100'), rita)
    if q != k.Q['3.100']:
        k.byt(q)
    k.spara('--skriv' in sys.argv)
