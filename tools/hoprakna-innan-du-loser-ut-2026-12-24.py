r"""Kvalitetslyftet omgång 270: facit visar den hopräknade ekvationen innan den okända löses ut.

I många stötkort gick facit direkt från 2,5·4,0 + 4,0·1,8 = (2,5 + 4,0)u till u = 17,2/6,5. Eleven fick själv lista ut
var 17,2 och 6,5 kom ifrån. Nu står raden 17,2 = 6,5u emellan. Raden läggs bara till när ekvationen är linjär, har minst
en term att räkna ihop och när skriptet själv får samma tal som facit (inom en procent).

    python -X utf8 tools/hoprakna-innan-du-loser-ut-2026-12-24.py [--skriv]
"""
import glob
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

VAR = r'(?:[A-Za-z](?:_(?:\w|\{\w+\}))?)'
TAL = r'-?\d[\d{},\\]*?'
# sista ekvationen, eventuellt nytt steg med rubrik och text, och så x = täljare/nämnare
PAR = re.compile(r'(<div class="facit-matte">\\\[(?P<ekv>[^\]<]*?)\\\]</div>)(?P<mitt>(?:<p>[^<]*</p>)?(?:</li><li><p class="facit-rubrik">[^<]*</p>)?(?:<p>[^<]*</p>)?)'
                 r'(?P<los><div class="facit-matte">\\\[(?P<x>' + VAR + r')=\\frac\{(?P<n>' + TAL + r')\}\{(?P<d>' + TAL + r')\}(?=\\approx|=))')


def varde(uttryck, x, tal):
    u = uttryck.replace('{,}', '.').replace(r'\,', '').replace(x, 'X').replace(r'\cdot', '*')
    u = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', u)
    u = re.sub(r'(?<=[\d.)])\s*(?=[X(])', '*', u)
    if re.search(r'[^\d.+\-*/()X\s]', u):
        raise ValueError(u)
    return eval(u.replace('X', f'({tal})'))


def rad(ekv, x, n, d):
    r"""Den hopräknade ekvationen, eller None när den inte behövs."""
    if ekv.count('=') != 1 or x not in ekv:
        return None
    v, h = ekv.split('=')
    if v.strip() == x or not re.search(r'[+\-(]', ekv):
        return None
    try:
        g = [varde(v, x, t) - varde(h, x, t) for t in (0, 1, 2)]
        tn, td = varde(n, x, 0), varde(d, x, 0)
    except (ValueError, SyntaxError, TypeError):
        return None
    k = g[1] - g[0]
    if abs(g[2] - 2 * g[1] + g[0]) > 1e-9 * abs(k) or abs(abs(k) - abs(td)) > .01 * abs(td) or abs(-g[0] / k - tn / td) > .01 * abs(tn / td):
        return None
    ny = f'{n}={d}{x}' if x in h and x not in v and v.strip() != '0' else f'{d}{x}={n}'
    return None if ny == ekv else ny


EGNA = [  # andragradstermerna tar ut varandra i Matf1 4.546; raderna i Ma1 4.123 står i samma uppställning
    (r'\[D^2-10D+25=D^2-7D\]</div><div class="facit-matte">\[D=\frac{25}{3}', r'\[D^2-10D+25=D^2-7D\]</div><div class="facit-matte">\[3D=25\]</div><div class="facit-matte">\[D=\frac{25}{3}'),
    (r'&-10+6k=0\\&k=\frac{10}{6}', r'&-10+6k=0\\&6k=10\\&k=\frac{10}{6}'),
]


def lagg(s):
    def byt(m):
        ny = rad(m['ekv'], m['x'], m['n'], m['d'])
        return m[0] if ny is None else m[1] + m['mitt'] + rf'<div class="facit-matte">\[{ny}\]</div>' + m['los']
    for gammalt, nytt in EGNA:
        s = s.replace(gammalt, nytt)
    return PAR.sub(byt, s)


if __name__ == '__main__':
    skriv, alla = '--skriv' in sys.argv, []
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1'):
        k = Kortbyte(kurs)
        for id_ in list(k.Q):
            if k.Q[id_].get('historisk') or lagg(k.Q[id_].get('s') or '') == (k.Q[id_].get('s') or ''):
                continue
            q = k.kopia(id_)
            for obj in [q, *(q.get('spelDelar') or [])]:
                fore, obj['s'] = obj.get('s') or '', lagg(obj.get('s') or '')
                if obj is q:
                    alla += [(kurs, id_, a) for a in re.findall(r'\\\[(.*?)\\\]', obj['s']) if a not in re.findall(r'\\\[(.*?)\\\]', fore)]
            k.byt(q)
        k.spara(skriv)
    for a in alla:
        print(' ', *a)
    # rubriklistorna beskriver samma steg och ska säga samma sak
    for namn in glob.glob(os.path.join(HAR, 'fy[12]-rubriker-*-2026-12-21.txt')):
        with open(namn, encoding='utf-8', newline='') as f:
            text = f.read()
        nl = '\r\n' if '\r\n' in text else '\n'
        ut, block, ekv = [], '', ''
        for r in text.split(nl):
            block = r[3:].strip() if r.startswith('## ') else block
            m = re.match(r'\$ (' + VAR + r')=\\frac\{(-?[\d\\,]+)\}\{(-?[\d\\,]+)\}(?=\\approx|=)', r)
            if m:
                t = lambda s: re.sub(r'(?<=\d),(?=\d)', '{,}', s)
                ny = rad(t(ekv), m[1], t(m[2]), t(m[3]))
                if ny:
                    ut.append('$ ' + ny.replace('{,}', ','))
            ekv = r[2:] if r.startswith('$ ') else ekv
            ut.append(r)
        if nl.join(ut) != text:
            print('  lista:', os.path.basename(namn))
            if skriv:
                with open(namn, 'w', encoding='utf-8', newline='') as f:
                    f.write(nl.join(ut))
