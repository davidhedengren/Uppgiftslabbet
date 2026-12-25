r"""Kvalitetslyftet omgång 217: större text i figurer där den blev under 8,5 px på en mobilskärm.

Varje figur i de sex bankerna har ritats ut 343 px bred, som i mobilen. Där texten blev för liten har den förstorats så långt
att den fortfarande går fri från linjer, annan text och kanter. Raderna i textfilen: kurs id nyckel | textens nummer=ny storlek.

    python -X utf8 tools/storre-text-i-figurer-2026-12-24.py [--skriv]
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

RADER = os.path.join(HAR, 'storre-text-i-figurer-2026-12-24.txt')
LISTOR = [cirklar.LISTA, os.path.join(HAR, 'figurbeskrivningar-2026-12-22.txt')]
TEXT = re.compile(r'<text\b[^>]*>')

# Etiketter som dessutom behövde flyttas eller kortas för att få plats.
FLYTT = {
    ('fy1', '9.474'): [('>Radiovågor<', '>Radio<')],
    ('ma1', '2.114'): [('<text x="100.8" y="202.84615384615387"', '<text x="108.0" y="202.8"')],
    ('mato2', '4.66'): [('<text x="173.0" y="264.0"', '<text x="166.0" y="280.0"'), ('<text x="297.0" y="264.0"', '<text x="297.0" y="280.0"')],
    ('mato2', '4.172'): [('<text x="311" y="353"', '<text x="357" y="362"')],
}


def forstora(svg, byten):
    nr = -1

    def byt(m):
        nonlocal nr
        nr += 1
        return re.sub(r'font-size="[^"]*"', f'font-size="{byten[nr]}"', m[0]) if nr in byten else m[0]
    return TEXT.sub(byt, svg)


def las():
    ut = {}
    for rad in open(RADER, encoding='utf-8').read().splitlines():
        if not rad or rad.startswith('#'):
            continue
        fore, efter = rad.split(' | ')
        kurs, uid, nyckel = fore.split()
        byten = dict(par.split('=') for par in efter.split(','))
        ut.setdefault(kurs, {}).setdefault(uid, {})[nyckel] = {int(n): v for n, v in byten.items()}
    return ut


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    listor = {fil: open(fil, encoding='utf-8', newline='').read() for fil in LISTOR}
    nya = dict(listor)
    for kurs, kort in las().items():
        k = Strangbyte(kurs)
        for uid, figurer in kort.items():
            def byt(svg):
                n = cirklar.nyckel(svg)
                if n not in figurer:
                    return svg
                ut = forstora(svg, figurer[n])
                for gammal, ny in FLYTT.get((kurs, uid), ()):
                    assert gammal in ut, (uid, gammal)
                    ut = ut.replace(gammal, ny)
                for fil in nya:
                    nya[fil] = nya[fil].replace(f'{kurs} {uid} {n} |', f'{kurs} {uid} {cirklar.nyckel(ut)} |')
                return ut
            q = cirklar.ga(k.kopia(uid), byt)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
    for fil, text in nya.items():
        if skriv and text != listor[fil]:
            open(fil, 'w', encoding='utf-8', newline='').write(text)
