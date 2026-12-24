r"""Kvalitetslyftet omgång 218: figurerna i frågan ska visa förutsättningarna, inte lösningens idé.

I sex figurer i Matf1 stod nyckeltanken som bildtext (”Värsta fallet: två av varje färg …”). Den texten är borttagen; samma
sak står redan i ledtråden eller facit. Dessutom skrivs ”liter” ut i figurerna, som i resten av kortet.

    python -X utf8 tools/bildtexter-utan-ledtrad-2026-12-24.py [--skriv]
"""
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)

# id: (bildtextens början, ny höjd i viewBox och bild)
BORT = {
    '1.169': ('Två val per element', (305, 280), (300, 274)),
    '1.171': ('Snittet: delbara med', (275, 252), (250, 234)),
    '1.59': ('Värsta fallet', (235, 140), (230, 137)),
    '1.134': ('5 möjliga rester', (210, 170), (205, 166)),
    '4.40': ('Lika stort in- och', (305, 278), (300, 272)),
    '1.42': ('Bilarna är namngivna', (235, 198), (230, 194)),
}
BESKRIVNING = {
    '1.59': ('Åtta färger av strumpor där högst två av varje färg kan tas utan att få tre lika', 'Strumpor i åtta olika färger'),
    '1.134': ('Sex heltal ska fördelas på de fem restklasserna modulo 5', 'Sex heltal och fem rutor, märkta rest 0 till rest 4'),
}
LITER = {
    'ma1': ['8.02', '0.1253', '1.1675', '1.1677'],
    'matf1': ['4.40'],
    'mato1': ['5.12', '2.1780'],
    'mato2': ['3.10', '3.121', '3.543', '3.557'],
    'fy1': ['2.87', '6.124', '7.3', '7.8', '2.367'],
}
EGNA = {
    ('fy1', '4.272'): [('>0,625 l<', '>0,625L<')],
    ('mato2', '3.543'): [('>V (L)<', '>V (liter)<')],
}
UTSKRIVET = re.compile(r'(?<=[\dt] )l(?=/min|\b)|(?<=\()l(?=/min|\))')


def bildtext(uid, svg):
    borjan, (vg, vn), (hg, hn) = BORT[uid]
    svg = re.sub(rf'<text\b[^>]*>{re.escape(borjan)}[^<]*</text>\s*', '', svg)
    svg = svg.replace(f' {vg}" xmlns', f' {vn}" xmlns', 1).replace(f'height="{hg}"', f'height="{hn}"', 1)
    if uid == '1.59':
        svg = re.sub(r'<circle cx="\d+" cy="1[57]2" r="7"[^>]*/>\s*', '', svg)
    for gammal, ny in [BESKRIVNING[uid]] if uid in BESKRIVNING else []:
        svg = svg.replace(gammal, ny)
    return svg


def liter(svg):
    return re.sub(r'(<text\b[^>]*>)([^<]*)', lambda m: m[1] + UTSKRIVET.sub('liter', m[2]), svg)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    lista = open(cirklar.LISTA, encoding='utf-8', newline='').read()
    ny_lista = lista
    for kurs in LITER:
        k = Strangbyte(kurs)
        for uid in dict.fromkeys([*LITER[kurs], *(BORT if kurs == 'matf1' else []), *(u for k2, u in EGNA if k2 == kurs)]):
            def byt(svg):
                global ny_lista
                ut = bildtext(uid, svg) if kurs == 'matf1' and uid in BORT else svg
                for gammal, ny in EGNA.get((kurs, uid), ()):
                    ut = ut.replace(gammal, ny)
                ut = liter(ut) if uid in LITER[kurs] else ut
                ny_lista = ny_lista.replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ut)} |')
                return ut
            q = cirklar.ga(k.kopia(uid), byt)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
    if ny_lista != lista and skriv:
        open(cirklar.LISTA, 'w', encoding='utf-8', newline='').write(ny_lista)
