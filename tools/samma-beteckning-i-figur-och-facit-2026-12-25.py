# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 323: samma kraft eller vinkel har samma beteckning i figuren och i facit.

I figuren kunde normalkraften heta N medan facit skrev F_N, eller brytningsvinkeln β medan facit skrev α₂.

    python -X utf8 tools/samma-beteckning-i-figur-och-facit-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FR = r'F_{\text{fr}}'
NORMAL = '4.55 4.98 4.99 4.137 4.149 4.199 4.223 4.229 4.257 4.261 4.400 4.404 4.405 4.406 4.410 4.412 4.421 4.800 4.810 6.56'.split()

# (gammalt, nytt) i formler och text
TEXT = {
    '4.134': [(r'F_{\text{fr,max}}', r'f_{\text{max}}'), (FR, 'f')],
    '4.149': [(FR, 'f')],
    '4.264': [('F_D=f', 'F_s=f')],
    '4.302': [('F_H', 'F_h')],
    '4.405': [(FR, 'f')],
    '4.424': [(r'F\cos\theta', r'F_{\text{drag}}\cos\theta'), (r'F\sin\theta', r'F_{\text{drag}}\sin\theta')],
    '4.983': [('f_1=', 'F_{f1}='), ('f_2=', 'F_{f2}=')],
    '4.989': [(r'\ f=1{,}0', r'\ F_f=1{,}0')],
    '4.990': [(r'\ f=1{,}0', r'\ F_f=1{,}0')],
    '4.1419': [(r'F_\text{motstånd}', r'F_\text{mot}'), (r'kraften \(F\)', r'kraften \(F_\text{driv}\)'),
               (r'F_\text{res}=F-', r'F_\text{res}=F_\text{driv}-'), (r'\[F=1200', r'\[F_\text{driv}=1200')],
    '4.1459': [(r'kraften \(F\)', r'kraften \(F_s\)'), (r'F_\text{res}=F-mg', r'F_\text{res}=F_s-mg'), (r'\(F-mg=ma\)', r'\(F_s-mg=ma\)'),
               (r'\[F=', r'\[F_s='), (r'\[F\approx', r'\[F_s\approx'), ('Kraften F från vajern', 'Kraften från vajern')],
    '6.316': [(r'\(F+F_L=F_g\)', r'\(F_s+F_L=F_g\)'), (r'\[F=', r'\[F_s='), ('Bestäm trådens dragkraft.', 'Bestäm spännkraften i tråden.')],
    '6.324': [(r'\(F+F_L=F_g\)', r'\(F_s+F_L=F_g\)'), (r'\[F=', r'\[F_s='), ('Bestäm trådens dragkraft.', 'Bestäm spännkraften i tråden.')],
    '6.470': [(r'\(F+F_L=F_g\)', r'\(F_s+F_L=F_g\)'), (r'\[F=', r'\[F_s=')],
}
for id_ in NORMAL:
    TEXT.setdefault(id_, []).append(('F_N', 'N'))
TEXT2 = {'2.43': [(r'r=L\sin', r'r=l\sin'), (r'\pi^2L', r'\pi^2l'), (r'\pi^2mL', r'\pi^2ml'), (r'\frac{L\cos', r'\frac{l\cos')]}

# (bokstav, gammalt index, nytt index) i figurernas etiketter
ETIKETT = {'4.403': [('F', 'A', 'L')], '4.409': [('F', 'A', 'L')], '4.263': [('N', 'g', 'golv'), ('N', 'v', 'vägg')]}
SVG2 = {i: [('>β = ?<', '>α₂ = ?<')] for i in ('4.301', '4.302', '4.306', '4.344', '4.345', '4.346')}


def byt(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [byt(x, f) for x in o]
    if isinstance(o, dict):
        return {k: byt(v, f) for k, v in o.items()}
    return o


def andra(id_, text, etikett, svg):
    def f(s):
        for a, b in text.get(id_, []) + svg.get(id_, []):
            s = s.replace(a, b)
        for bok, a, b in etikett.get(id_, []):
            s = re.sub(r'(>' + bok + r'<tspan baseline-shift="sub"[^>]*>)' + a + '(</tspan>)', lambda m: m[1] + b + m[2], s)
        if id_ == '4.1459':
            s = re.sub(r'(<text [^>]*>)F(</text>)', r'\1F<tspan baseline-shift="sub" stroke="none" font-size="12">s</tspan>\2', s)
        return s
    return f


if __name__ == '__main__':
    for kurs, text, etikett, svg in (('fy1', TEXT, ETIKETT, {}), ('fy2', TEXT2, {}, SVG2)):
        k = Kortbyte(kurs)
        for id_ in {**text, **etikett, **svg}:
            q = k.kopia(id_)
            ny = byt(q, andra(id_, text, etikett, svg))
            if ny != q:
                k.byt(ny)
        print(kurs, *k.spara('--skriv' in sys.argv), sep='\n')
