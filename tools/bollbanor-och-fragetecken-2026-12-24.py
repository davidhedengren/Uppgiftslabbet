r"""Kvalitetslyftet omgång 263: figurer som visade svaret eller satte frågetecknet på fel sida.

- Fy2 1.67, 1.72, 1.73, 1.74, 1.75: hela bollbanan var ritad, så att man såg om bollen gick över muren och under ribban.
  Nu ritas bara början.
- Ma1 4.02, 4.50: frågetecknet stod vid en sida som uppgiften inte frågar efter.
- Ma4 4.172: subtraktionerna i polynomdivisionen har parenteser, precis som i facit.

    python -X utf8 tools/bollbanor-och-fragetecken-2026-12-24.py [--skriv]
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

# kort: x-värdet där den ritade banan slutar
BANA = {'1.67': 146, '1.72': 150, '1.73': 170, '1.74': 170, '1.75': 150}
FRAGETECKEN = {'4.02': r'<text x="209\.0" y="120\.0"[^>]*>\?</text>', '4.50': r'<text x="156\.0" y="202"[^>]*>\?</text>'}


def ny_figur(kurs, uid, svg):
    if kurs == 'fy2':
        def kort(m):
            punkter = [p for p in m[1].split() if float(p.split(',')[0]) <= BANA[uid]]
            return '<polyline points="' + ' '.join(punkter) + '"'
        return re.sub(r'<polyline points="([^"]+)"', kort, svg)
    if kurs == 'ma1':
        return re.sub(FRAGETECKEN[uid], '', svg)
    svg = re.sub(r'(<text x="(?:60" y="152|134" y="234|222" y="316)"[^>]*>)−</text>', r'\1−(</text>', svg)
    for plats, term in (('152" y="152', '− 2x²'), ('240" y="234', '− 8x'), ('308" y="316', '− 6')):
        svg = re.sub(rf'(<text x="{plats}"[^>]*>{term})</text>', r'\1)</text>', svg)
    return svg


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    listor = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya, antal = dict(listor), 0
    for kurs, idn in (('fy2', BANA), ('ma1', FRAGETECKEN), ('mato2', ('4.172',))):
        k = cirklar.Strangbyte(kurs)
        for uid in idn:
            def byt(svg):
                ny = ny_figur(kurs, uid, svg)
                if kurs == 'mato2' and 'rest =' not in svg:
                    return svg
                if ny != svg:
                    for f in nya:
                        nya[f] = nya[f].replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ny)} |')
                return ny
            q = k.kopia(uid)
            ny = cirklar.ga(q, byt)
            if ny != k.Q[uid]:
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
