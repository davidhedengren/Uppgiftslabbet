r"""Kvalitetslyftet omgång 308: samma storhet har samma beteckning i alla facit i Fysik 2.

- Gitterekvationen skrivs d sin α = nλ. Ordningen hette n, m eller k, och vinkeln α eller θ.
- Rörelseenergin heter E_k, även i relativitetsteorin där den hette K.
- Pendelns längd heter l och ledarens längd i ett magnetfält l (inte ℓ).
- Laddningen i E_k = qU heter q.
- "Snells lag" och "Gitterformeln" heter Brytningslagen och Gitterekvationen, som i de andra korten.
Tre facit som slutade med arcsin utan värde visar nu vinkeln.

    python -X utf8 tools/en-beteckning-i-fysik-2-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

GITTER = '4.64 4.65 4.66 4.319 4.332 4.333 4.422 4.429 4.431 4.435 4.437'.split()  # 4.5, 4.23, 4.320 och 4.516 har vinkeln θ i figuren
KINETISK = '6.36 6.43 6.44 6.48 6.50 6.58 6.66 6.344 6.345 6.349'.split()
LEDARE = '3.571 3.572 3.573 3.574 3.575 3.576 3.577 3.578 3.579 3.581'.split()
PENDEL = '2.638 2.639 2.640 2.642 2.643 2.645'.split()
LADDNING = '3.619 3.631 3.639'.split()
VINKEL = {'4.64': (r'\arcsin(0{,}300)', '17{,}5'), '4.66': (r'\arcsin(0{,}390)', '23{,}0'), '4.332': (r'\arcsin(0{,}316)', '18{,}4')}


def gitter(s, id_):
    s = re.sub(r'(\\(?:theta|alpha)\s*=\s*)[mk]\\lambda', r'\1n\\lambda', s)
    s = s.replace(r'\quad k=2\]', r'\quad n=2\]').replace(r'\theta', r'\alpha').replace('Gitterformeln', 'Gitterekvationen')
    s = re.sub(r'(>Gitterekvationen) (?=\\\()', r'\1: ', s)
    if id_ in VINKEL:
        a, v = VINKEL[id_]
        s = s.replace(a + r'\]', a + rf'\approx{v}^\circ\]')
    return s


def ledare(s, id_):
    return s.replace(r'B_\perp I\ell', r'B_\perp Il').replace(r'BI\ell', 'BIl').replace(r'B\ell', 'Bl').replace(r'I\ell', 'Il').replace('noll, BIℓ = mg', r'noll: \(BIl=mg\)')


def pendel(s, id_):
    return re.sub(r'(?<![A-Za-z\\])L(?![A-Za-zåäö])', 'l', s)


def kinetisk(s, id_):
    s = s.replace(r'K_{\text{tot}}', r'E_{k,\text{tot}}')
    return re.sub(r'(?<![A-Za-z\\{,])K(?=&?(?:=|\\approx))', 'E_k', s)


def laddning(s, id_):
    s = s.replace('W_k', 'E_k')
    return re.sub(r'(?<![A-Za-z\\])Q(?=U|=)', 'q', s)


def namn(s, id_):
    return s.replace('Vinklarna i Snells lag', 'Vinklarna i brytningslagen').replace('Snells lag', 'Brytningslagen').replace(r'\theta', r'\alpha')


BYTEN = [(GITTER, gitter), (KINETISK, kinetisk), (LEDARE, ledare), (PENDEL, pendel), (LADDNING, laddning), (['4.305', '4.403'], namn)]

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Kortbyte('fy2')
    for idn, f in BYTEN:
        for id_ in idn:
            q = k.kopia(id_)
            fore = [q['s']] + [d.get('s') for d in q.get('spelDelar') or []]
            q['s'] = f(q['s'], id_)
            for d in q.get('spelDelar') or []:
                if d.get('s'):
                    d['s'] = f(d['s'], id_)
            if fore != [q['s']] + [d.get('s') for d in q.get('spelDelar') or []]:
                k.byt(q)
    k.spara(skriv)
