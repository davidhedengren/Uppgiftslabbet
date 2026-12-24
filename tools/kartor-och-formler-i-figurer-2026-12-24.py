r"""Kvalitetslyftet omgång 260: kartor, formler och diagram i Ma1 (och några formler i Ma3c, Ma4 och Matf1).

- 7.11, 7.97, 7.98, 7.202: en rak måttpil visade längden på en krökt väg. Nu står vägens längd som text.
- 7.11, 7.97: frågan var svår att läsa; 7.203 "verkligen" betydde "i verkligheten".
- 7.172: figurens rubrik. 3.602, 3.632: linjediagram har punkter, inte staplar.
- Formler i figurerna skrivs "y = 2x + 1" med mellanslag.

    python -X utf8 tools/kartor-och-formler-i-figurer-2026-12-24.py [--skriv]
"""
import glob
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)
from ersatt import ersatt  # noqa: E402

FORMLER = {
    'ma1': '2.671 2.699 2.700 2.704 2.705 2.707 2.719 2.735 2.736 2.747 2.761'.split(),
    'matf1': ['3.52', '3.83'],
    'mato1': '1.190 1.196 1.254 1.255 1.264 1.265 1.266 3.262 3.428 3.501 3.505 3.537 2.1124 2.1131 2.1147'.split(),
    'mato2': ['4.78'],
}
PIL = re.compile(r'<line x1="60" y1="225" x2="380" y2="225"[^>]*/>')
KARTA = {'7.11': ('4,0 cm (verkligen 1,6 km)', 'vägens längd på kartan: 4,0 cm'), '7.97': ('6,0 cm (verkligen 2,4 km)', 'vägens längd på kartan: 6,0 cm'),
         '7.98': ('7,2 cm', 'ledens längd på kartan: 7,2 cm'), '7.202': ('3,2 cm', 'cykelvägens längd på kartan: 3,2 cm')}
TEXT = {
    '7.11': [('På en karta är en väg som i verkligheten är 1,6 km lång 4,0 cm på kartan.', 'En väg är 1,6 km lång i verkligheten. På en karta är den 4,0 cm lång.')],
    '7.97': [('På en karta är en väg som är 2,4 km i verkligheten 6,0 cm lång. En sjö täcker 18 cm² på samma karta.',
              'En väg är 2,4 km lång i verkligheten. På en karta är den 6,0 cm lång. En sjö har arean 18 cm² på samma karta.')],
    '3.602': [('Hur många år är det mellan de två staplarna?', 'Hur många år är det mellan den första och den sista punkten?')],
    '3.632': [('Stapeln för 2024 når 116. År 2020 har index 100.', 'Punkten för 2024 ligger vid 116. År 2020 är index 100.')],
}


def formel(m):
    return m[1] + re.sub(r'(?<=[\w²³)])([+−])(?=[\w(])', r' \1 ', m[2]) + m[3]


def ny_figur(kurs, uid, svg):
    if uid in FORMLER.get(kurs, ()):
        return re.sub(r'(<text\b[^>]*>)([^<]*)(</text>)', formel, svg)
    if kurs != 'ma1':
        return svg
    if uid in KARTA:
        gammal, ny = KARTA[uid]
        return PIL.sub('', svg).replace(f'>{gammal}<', f'>{ny}<')
    return (svg.replace('6,0 cm (verkligen 1,5 km)', '6,0 cm på kartan') if uid == '7.203' else
            svg.replace('Vätskelista (ml) — blått in, rött ut', 'Vätskelista i ml (blått in, rött ut)') if uid == '7.172' else
            svg.replace('23 153', '23 152').replace('23\u00a0153', '23\u00a0152') if uid == '3.602' else svg)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    listor = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya, antal = dict(listor), 0
    for kurs, kort in FORMLER.items():
        k = cirklar.Strangbyte(kurs)
        for uid in [*kort, *([*KARTA, '7.203', '7.172', '3.602', '3.632'] if kurs == 'ma1' else [])]:
            def byt(svg):
                ny = ny_figur(kurs, uid, svg)
                if ny != svg:
                    for f in nya:
                        nya[f] = nya[f].replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ny)} |')
                return ny
            q = k.kopia(uid)
            ny = cirklar.ga(q, byt)
            if kurs == 'ma1' and uid in TEXT:
                ersatt(ny, TEXT[uid])
            if ny != q or ny != k.Q[uid]:
                q.clear()
                q.update(ny)
                k.byt(q)
                antal += 1
        k.spara(skriv)
    if skriv:
        for f, text in nya.items():
            if text != listor[f]:
                open(f, 'w', encoding='utf-8', newline='').write(text)
    print('klart:' if skriv else 'förhandsvisning:', antal, 'kort')
