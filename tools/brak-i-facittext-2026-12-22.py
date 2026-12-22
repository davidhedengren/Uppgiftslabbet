#!/usr/bin/env python3
"""Kvalitetslyftet omgång 37: bråk och räkningar med snedstreck i facitens löpande text sätts som bråk. Ordformler i rubriker (Tid = volym / flöde) får
samma bråkform som i fysikfaciten. Två formler som
omgång 29 råkade dela mitt i ett verktygskommando rättas. Svarsrader rörs inte.
python -X utf8 tools/brak-i-facittext-2026-12-22.py [--skriv]"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

MR = '[ \\u00a0\\u2009\\u202f]'
TAL = r'(?:\d{1,3}(?:%s\d{3})+|\d+)(?:,\d+)?' % MR
ATOM = r'(?:%s|√\([^()]*\)|\([\d, \u00a0\u2009\u202f·/−+]+\))[²³]?' % TAL
OP = r'%s*(?:·|/|=|≈|−|\+)%s*' % (MR, MR)
KEDJA = re.compile(r'(?<![\w,./°^(−-])(?<!\d%s)(?:−)?%s(?:%s−?%s)+(?![\w,]*\d)(?![²³/·])' % (MR, ATOM, OP, ATOM))
# hela kort som lämnas, eller där texten rättas för hand
HOPPA = {'fy1': {'3.242'}, 'ma1': {'0.862', '1.915'}}
HAND = {
    ('mato1', '3.549'): [('Integral(250t e^(-0.\\(4t\\)), 0, 10)', 'Integral(250t e^(-0.4t), 0, 10)')],
    ('mato1', '3.1007'): [('Integral(e^(0.\\(5x\\)), -1, 2)', 'Integral(e^(0.5x), -1, 2)')],
    ('fy1', '5.61'): [('Med kraften mg/4 längs', 'Med kraften \\(\\frac{mg}{4}\\) längs')],
    ('fy1', '3.104'): [('är 0,8v respektive 1,2v. Varje delsträcka är s/2.', 'är \\(0{,}8v\\) respektive \\(1{,}2v\\). Varje delsträcka är \\(\\frac{s}{2}\\).')],
    ('fy1', '3.58'): [('r + r² + … = r/(1 − r)', '\\(r+r^2+\\ldots=\\frac{r}{1-r}\\)')],
    ('fy1', '8.816'): [('q = ΔE/ΔV = −36 nJ / 12 V = −3 nC', '\\(q=\\frac{\\Delta E}{\\Delta V}=-\\frac{36\\ \\mathrm{nJ}}{12\\ \\mathrm V}=-3\\ \\mathrm{nC}\\)')],
    ('fy2', '3.571'): [('I = F/(Bℓ)', '\\(I=\\frac{F}{B\\ell}\\)'), ('0,021/(0,038 · 0,095) A ≈ 5,82 A', '\\(\\frac{0{,}021}{0{,}038\\cdot0{,}095}\\approx5{,}82\\) A')],
    ('fy2', '3.575'): [('I = mg/(Bℓ)', '\\(I=\\frac{mg}{B\\ell}\\)'), ('I = (0,00102 · 9,82)/(0,032 · 0,080) A ≈ 3,91 A', '\\(I=\\frac{0{,}00102\\cdot9{,}82}{0{,}032\\cdot0{,}080}\\approx3{,}91\\) A')],
    ('fy2', '3.576'): [('B = F/(Iℓ)', '\\(B=\\frac{F}{I\\ell}\\)'), ('(0,538 − 0,462)/2 N = 0,038 N', '\\(\\frac{0{,}538-0{,}462}{2}=0{,}038\\) N'), ('B = 0,038/(3,8 · 0,10) T = 0,10 T', '\\(B=\\frac{0{,}038}{3{,}8\\cdot0{,}10}=0{,}10\\) T')],
    ('fy2', '3.580'): [('Δm = F/g', '\\(\\Delta m=\\frac{F}{g}\\)'), ('Δm = 0,0196/9,82 kg ≈ 0,0020 kg', '\\(\\Delta m=\\frac{0{,}0196}{9{,}82}\\approx0{,}0020\\) kg')],
    ('fy2', '3.584'): [('B = √(B₁² + B₂²)', '\\(B=\\sqrt{B_1^2+B_2^2}\\)'), ('B = √(30² + 15²) mT ≈ 33,54 mT', '\\(B=\\sqrt{30^2+15^2}\\approx33{,}54\\) mT'), ('arctan(15/30) ≈ 27°', '\\(\\arctan\\frac{15}{30}\\approx27^\\circ\\)')],
    ('mato1', '4.541'): [('AC = 10 sin80°/sin40°', '\\(AC=\\frac{10\\sin80^\\circ}{\\sin40^\\circ}\\)')],
    ('ma1', '3.462'): [('2 · 325 = 650', '\\(2\\cdot325=650\\)')],
    ('matf1', '3.125'): [('Faktoren 1/2', 'Faktorn 1/2')],
    ('mato1', '4.559'): [('BD/DC = 10/12', '\\(\\frac{BD}{DC}=\\frac{10}{12}\\)'), ('BD = 14·10/22 = 70/11 cm', '\\(BD=\\frac{14\\cdot10}{22}=\\frac{70}{11}\\) cm')],
    ('mato1', '4.566'): [('AH = 38/7 cm', '\\(AH=\\frac{38}{7}\\) cm')],
    ('mato1', '3.1240'): [('(7−(−1))/(5−1) = 8/4 = 2', '\\(\\frac{7-(-1)}{5-1}=\\frac84=2\\)')],
    ('mato1', '3.1243'): [('Nettot är 3−1 = 2', 'Nettot är \\(3-1=2\\)')],
}


def byt_hand(s, a, b):
    """Byter utan att bry sig om vilken sorts blanksteg som står i banken."""
    rx = re.compile(''.join(MR if c == ' ' else re.escape(c) for c in a))
    return rx.sub(lambda m: b, s)


def tal(s):
    s = re.sub(MR + r'(?=\d{3}(?!\d))', r'\\,', s) if re.fullmatch(TAL, s) else s
    return s.replace(',', '{,}').replace('\\{,}', '\\,')


def tokens(s):
    for m in re.finditer(r'%s|[()·/=≈−+√²³]' % TAL, s):
        yield m.group()


def tolka(s):
    """Skriver om räkningen som LaTeX. a/b blir ett bråk, parenteser runt täljare och nämnare försvinner."""
    t = list(tokens(s))
    pos = 0

    def atom():
        nonlocal pos
        x = t[pos]
        pos += 1
        if x == '−':
            a = atom()
            return ('-' + a[0], None)
        if x == '√':
            assert t[pos] == '('
            pos += 1
            inre = uttryck()
            pos += 1
            ut, rå = r'\sqrt{%s}' % inre, None
        elif x == '(':
            inre = uttryck()
            assert t[pos] == ')'
            pos += 1
            ut, rå = r'\left(%s\right)' % inre if 'frac' in inre else '(%s)' % inre, inre
        else:
            ut, rå = tal(x), None
        while pos < len(t) and t[pos] in '²³':
            ut, rå = ut + {'²': '^2', '³': '^3'}[t[pos]], None
            pos += 1
        return ut, rå

    def uttryck():
        nonlocal pos
        ut = ''
        a = atom()
        while True:
            op = t[pos] if pos < len(t) else None
            if op == '/':
                pos += 1
                b = atom()
                minus = '-' if a[0][0] == '-' else ''
                täljare = a[1] or a[0].lstrip('-')
                # "6 · 5/2" skrivs med hela produkten i täljaren, men "2 · 1/20" behåller stambråket
                prod = re.search(r'(?:[\d{},]+\\cdot)+$', ut)
                if prod and täljare != '1':
                    täljare, ut = prod.group() + (täljare if täljare[0].isdigit() else ' ' + täljare), ut[:prod.start()]
                a = (minus + r'\frac{%s}{%s}' % (täljare, b[1] or b[0]), None)
                continue
            ut += a[0]
            if op is None or op == ')':
                return ut
            pos += 1
            ut += {'·': r'\cdot', '=': '=', '≈': r'\approx', '−': '-', '+': '+'}[op]
            a = atom()
            if ut.endswith('cdot') and a[0][0].isalpha():
                ut += ' '

    r = uttryck()
    assert pos == len(t), s
    return r


def text(s):
    def byt(m):
        r = m.group()
        if '/' not in r or not re.search(r'\d', r):
            return r
        return '\ue000' + tolka(r) + '\ue001'
    return KEDJA.sub(byt, s)


FORTS = re.compile(r'\ue001 ?(=|≈) ?\\\(')
SKYDD = re.compile(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<pre[\s\S]*?</pre>|<code[\s\S]*?</code>|<p class="facit-svar">[\s\S]*?</p>|<strong>Svar:</strong>[\s\S]*?</p>|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|<[^>]+>)')


ORD = r'[A-Za-zÅÄÖåäö0-9°]+'
ORDFORMEL = re.compile(r'([A-ZÅÄÖ][a-zåäö]+(?: [a-zåäö0-9]+){0,2}) = (%s(?: %s){0,3}) / (%s(?: %s){0,2}?)(?= för | och |, |:|</p>|$)' % ((ORD,) * 4))


def ordformel(s):
    """Tid = volym / flöde  ->  samma bråkform som fysikfaciten har."""
    return ORDFORMEL.sub(lambda m: r'\(\text{%s}=\dfrac{\text{%s}}{\text{%s}}\)' % m.groups(), s)


def facit(s):
    s = re.sub(r'(<p class="facit-rubrik">)(.*?</p>)', lambda m: m.group(1) + ordformel(m.group(2)) if 'summa / 4' not in m.group(2) and 'MEDEL' not in m.group(2) else m.group(), s)
    delar = SKYDD.split(s)
    ny = ''.join(d if i % 2 else text(d) for i, d in enumerate(delar))
    if ny == s:
        return s
    # "bråk ≈ \\(…\\)": räkningen fortsätter i en formel som redan finns
    ny = FORTS.sub(lambda m: {'=': '=', '≈': r'\approx '}[m.group(1)], ny)
    return ny.replace('\ue000', '\\(').replace('\ue001', '\\)')


def main():
    skriv, visa = '--skriv' in sys.argv, '--visa' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Strangbyte(kurs)
        n = 0
        for uid in list(k.Q):
            q = k.kopia(uid)
            if q.get('historisk') or uid in HOPPA.get(kurs, ()):
                continue
            fore = q['s']
            for o in [q] + (q.get('spelDelar') or []):
                if isinstance(o.get('s'), str):
                    s = o['s']
                    for a, b in HAND.get((kurs, uid), []):
                        s = byt_hand(s, a, b)
                    o['s'] = facit(s)
            for a, b in HAND.get((kurs, uid), []):
                assert b in q['s'] or facit(b) in q['s'], (uid, a)
            if q['s'] != fore or q != k.kopia(uid):
                n += 1
                if visa:
                    a, b = fore.split('</p>'), q['s'].split('</p>')
                    print(kurs, uid, ' || '.join(re.sub(r'<[^>]+>', '', y).strip() for x, y in zip(a, b) if x != y))
                k.byt(q)
        print(kurs, n)
        k.spara(skriv)


if __name__ == '__main__':
    main()
