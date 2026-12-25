r"""Kvalitetslyftet omgång 318: löptext skriver ut "största värdet", "maximipunkt" och så vidare i stället för "max" och "min".

I teckentabeller står \text{max} och \text{min} kvar. Samma byten görs i rubriklistorna med --kallor.

    python -X utf8 tools/hela-ord-for-max-och-min-2026-12-25.py [--skriv] [--kallor]
"""
import glob
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'spelDelar', 'alternativ'}
STORST = 'det största och det minsta värdet'
VARDE = r'((?:−?\d+)|(?:\\\([^)]*?(?:\([^)]*\)[^)]*?)*\\\))) för '
REGLER = {
    'mato2': [
        ('medelvärdet av max och min', 'medelvärdet av ' + STORST),
        ('mitt emellan max och min', 'mitt emellan ' + STORST),
        ('skillnaden mellan max och min', 'skillnaden mellan ' + STORST),
        ('Amplituden och medellinjen ur max och min', 'Amplituden och medellinjen ur ' + STORST),
        ('(Cosinus|Sinus) har sitt max där', r'\1 är störst när'),
        ('(Cosinus|Sinus) har sitt min där', r'\1 är minst när'),
        ('Från max till nästa min är', 'Från en maximipunkt till nästa minimipunkt är'),
        ('Från medellinjen till max är', 'Från medellinjen till en maximipunkt är'),
        (r'Max för ([^.<]*?)(?:,| och) min för ', r'Kurvan är högst för \1 och lägst för '),
        (r'Max för ([^.<]*?)\. Min för ', r'Kurvan är högst för \1. Den är lägst för '),
        (r'Den har max för ([^.<]*?) och min för ', r'Den är högst för \1 och lägst för '),
        (r'Max ' + VARDE, r'Största värdet är \1 för '),
        (r'Min ' + VARDE, r'Minsta värdet är \1 för '),
        (r' och max ' + VARDE, r' och största värdet är \1 för '),
        (r' och min ' + VARDE, r' och minsta värdet är \1 för '),
        ('medellinje, max, medellinje, min', 'medellinje, största värde, medellinje, minsta värde'),
        ('har maxvärde 17, minvärde 5 och', 'har det största värdet 17, det minsta värdet 5 och'),
        ('ge samma max och min', 'ge samma största och minsta värde'),
        ('ger max och min', 'ger ' + STORST),
        ('samband med max och min', 'samband med ' + STORST),
        ('Markera max, min och period', 'Markera maximipunkter, minimipunkter och period'),
    ],
    'mato1': [
        (r'Max om (\\\([^<]*?\\\)), min om ', r'Maximipunkt om \1, minimipunkt om '),
        ('Max om ', 'Maximipunkt om '),
        ('Min om ', 'Minimipunkt om '),
        ('max ovanför och min under', 'maximipunkten ovanför och minimipunkten under'),
        ('Lokalt max och min', 'Lokal maximipunkt och minimipunkt'),
        ('byter tecken mellan max och min', 'byter tecken mellan maximipunkten och minimipunkten'),
    ],
    'ma1': [('ledig kapacitet i procent av max', 'ledig kapacitet i procent av den godkända lasten')],
}
SKYDD = re.compile(r'(<svg[\s\S]*?</svg>|<img[^>]*>|\\\[[\s\S]*?\\\])')


def hela_ord(kurs, text):
    bitar = SKYDD.split(text)
    for i in range(0, len(bitar), 2):
        for a, b in REGLER[kurs]:
            bitar[i] = re.sub(a, b, bitar[i])
    return ''.join(bitar)


def ga(kurs, v, falt=None):
    if isinstance(v, str):
        return hela_ord(kurs, v)
    if isinstance(v, list):
        return [ga(kurs, x, falt) for x in v]
    if isinstance(v, dict):
        return {k: ga(kurs, x, k) if k in FALT else x for k, x in v.items()}
    return v


def listor(skriv):
    for kurs, monster in (('mato1', 'ma3-rubriker-*.txt'), ('mato1', 'ledtradar-mato1-*.txt'), ('mato2', 'ma4-rubriker-*.txt'), ('mato2', 'ledtradar-mato2-*.txt')):
        for fil in sorted(glob.glob(os.path.join(HAR, monster))):
            gammal = open(fil, encoding='utf-8', newline='').read()
            ny = '\n'.join(r if r.startswith('$') else hela_ord(kurs, r) for r in gammal.split('\n'))
            if ny != gammal:
                print(os.path.basename(fil))
                if skriv:
                    open(fil, 'w', encoding='utf-8', newline='').write(ny)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in REGLER:
        k = Kortbyte(kurs)
        for uid, q in list(k.Q.items()):
            if q.get('historisk'):
                continue
            ny = ga(kurs, q)
            if ny != q:
                k.byt(ny)
        print(kurs, end=' ')
        k.spara(skriv)
    if '--kallor' in sys.argv:
        listor(skriv)
