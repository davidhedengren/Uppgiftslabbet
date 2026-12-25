r"""Kvalitetslyftet omgång 237: formler i Fy2:s frågor är matematik och inte kursiv text.

"farten 0,75<em>c</em>" är nu "farten \(0{,}75c\)", och "4,5·10<sup>4</sup> N/C" är "\(4{,}5\cdot10^{4}\) N/C". Tabeller
och figurer rörs inte. Dessutom skrivs "svartkropp" likadant i alla kort ("svart kropp" i elva kort).

    python -X utf8 tools/formler-i-fy2-fragor-2026-12-24.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKYDD = re.compile(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<img[^>]*>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])')
FASTA = [
    ('<em>E</em><sub>n</sub> = −13,6/<em>n</em><sup>2</sup> eV, där <em>n</em> = 1, 2, 3, …',
     r'\(E_n=-\dfrac{13{,}6}{n^2}\) eV, där \(n=1,\,2,\,3,\,\ldots\)'),
    ('<em>E</em><sub>n</sub> = −13,6/<em>n</em><sup>2</sup> eV', r'\(E_n=-\dfrac{13{,}6}{n^2}\) eV'),
    ('<em>M</em> = −2,81·lg <em>P</em> − 1,43, där <em>P</em>', r'\(M=-2{,}81\cdot\lg P-1{,}43\), där \(P\)'),
    ('<em>v</em> = 150 Mm/s', r'\(v=150\) Mm/s'),
    ('<em>v</em> = 0,600<em>c</em>', r'\(v=0{,}600c\)'),
    ('μ = 6,0·10<sup>−3</sup> kg/m', r'\(\mu=6{,}0\cdot10^{-3}\) kg/m'),
    ('laddningen +e och', r'laddningen \(+e\) och'),
    ('<em>hc</em>', r'\(hc\)'),
]
MONSTER = [
    (re.compile(r'<em>n</em> = (\d+)'), lambda m: rf'\(n={m[1]}\)'),
    (re.compile(r'(\d+),(\d+)<em>c</em>'), lambda m: rf'\({m[1]}{{,}}{m[2]}c\)'),
    (re.compile(r'(\d+),(\d+)·10<sup>([−-]?)(\d+)</sup>'),
     lambda m: rf'\({m[1]}{{,}}{m[2]}\cdot10^{{{"-" if m[3] else ""}{m[4]}}}\)'),
    (re.compile(r'<em>([cgmnvP])</em>'), lambda m: rf'\({m[1]}\)'),
    (re.compile(r'\b([Ee])n svart kropp\b'), lambda m: f'{m[1]}n svartkropp'),
    (re.compile(r'För den svarta kroppen är'), lambda m: 'För en svartkropp är'),
]
FALT = ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'txt', 'kommentar', 'kgInstruktion')


def byt(text):
    delar = SKYDD.split(text)
    for i in range(0, len(delar), 2):
        for gammalt, nytt in FASTA:
            delar[i] = delar[i].replace(gammalt, nytt)
        # Det som nyss blev matematik ska inte läsas igen.
        bitar = SKYDD.split(delar[i])
        for j in range(0, len(bitar), 2):
            for rx, f in MONSTER:
                bitar[j] = rx.sub(f, bitar[j])
        delar[i] = ''.join(bitar)
    return ''.join(delar)


def ga(x):
    if isinstance(x, list):
        for y in x:
            ga(y)
    elif isinstance(x, dict):
        for nyckel, v in x.items():
            if nyckel in FALT and isinstance(v, str):
                x[nyckel] = byt(v)
            elif nyckel in ('spelDelar', 'alternativ'):
                ga(v)


if __name__ == '__main__':
    k = Kortbyte('fy2')
    for id_, gammal in k.Q.items():
        if gammal.get('historisk'):
            continue
        q = k.kopia(id_)
        ga(q)
        if q != gammal:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
