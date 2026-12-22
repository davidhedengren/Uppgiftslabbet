#!/usr/bin/env python3
r"""Kvalitetslyftet omgång 47: bråk som stod som vanlig text (5/8 = 0,625) blir matematik med bråkstreck.
Gäller frågor, facit, ledtrådar, kommentarer och svarsalternativ i alla sex banker. Enheter, "4/4-takt" och 0/0 lämnas.
Dessutom: ledtrådens hjälpvariabel är densamma som facits, och Ma4 1.132 och 1.289 får egna vinklar (var kopior av 1.09).
python -X utf8 tools/brak-i-lopande-text-2026-12-22.py [--skriv|--visa]   Idempotent."""
import importlib.util
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
_s = importlib.util.spec_from_file_location('brak46', HAR / 'brakstreck-matematik-2026-12-22.py')
B = importlib.util.module_from_spec(_s)
_s.loader.exec_module(B)
from kortbyte import Kortbyte  # noqa: E402

TAL = r'(?:\d{1,3}(?:[ \u00a0]\d{3})+(?!\d)|\d+)(?:,\d+)?…?'
LED = r'[−(]*' + TAL + r'\)*(?:[ \u00a0]?%)?'
UTTR = re.compile(r'(?<![\w,/.:²³⁴⁻)])(?<!\d )' + LED + r'(?: ?[·+−=≈≠/] ?' + LED + r')+(?![\w/]|-[a-zåäö]|,\d)')
DEL = re.compile(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<code[\s\S]*?</code>|<pre[\s\S]*?</pre>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|<[^>]+>)')
SEDDA = []
FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'spelDelar', 'alternativ'}   # aldrig poäng, källa och andra uppgifter om kortet

# kurs: {id: [(fel, rätt), …]}
HAND = {
    'ma1': {'4.116': [('Motstående/hypotenusa = 6/10', r'Motstående katet genom hypotenusan är \(\frac{6}{10}\)'), ('Närliggande/hypotenusa = 8/10', r'Närliggande katet genom hypotenusan är \(\frac{8}{10}\)'),
                      ('Motstående/närliggande = 6/8', r'Motstående katet genom närliggande katet är \(\frac{6}{8}\)')],
            '1.1194': [('3(14/3 − 2) = 8', r'\(3\left(\frac{14}{3}-2\right)=8\)')], '1.1362': [('(3/4)/4 = 3/16', r'\(\frac{3}{4}\div4=\frac{3}{16}\)')],
            '3.512': [('³√1,30', r'\(\sqrt[3]{1{,}30}\)')]},
    'matf1': {'3.312': [('vid π/4', r'vid \(x=\frac{\pi}{4}\)')], '3.349': [('mellan 0 och π', r'mellan \(0\) och \(\pi\)')],
              '3.350': [('Faktorn 12/π', r'Faktorn \(\frac{12}{\pi}\)'), ('derivatan π/12', r'derivatan \(\frac{\pi}{12}\)')], '3.357': [('vid π/2', r'vid \(\frac{\pi}{2}\)')]},
    'mato1': {'1.143': [(r'med \(t\)', r'med \(u\)'), (r'positivt \(t\)', r'positivt \(u\)')], '1.245': [(r'med \(t\)', r'med \(u\)'), (r'positivt \(t\)', r'positivt \(u\)')],
              '3.609': [(r'efter \(T\) sekunder', r'efter \(t\) sekunder')], '3.735': [(r'efter \(T\) minuter', r'efter \(t\) minuter')]},
    'mato2': {'4.431': [('skiljer sig med π', r'skiljer sig med \(\pi\)')], '6.02': [('öka med 2π', r'öka med \(2\pi\)')]},
    'fy1': {'5.58': [('√0,80', r'\(\sqrt{0{,}80}\)')], '2.369': [('Faktorn 4π/3', r'Faktorn \(\frac{4\pi}{3}\)')],
            '6.289': [(f'V₂=2,60·({a}/{b})·({c}/{d})≈{e} L', rf'\(V_2=2{{,}}60\cdot\frac{{{a}}}{{{b}}}\cdot\frac{{{c}}}{{{d}}}\approx{e.replace(",", "{,}")}\) L')
                      for a, b, c, d, e in ((130, 180, 333, 293, '2,13'), (180, 130, 333, 293, '4,09'), (130, 180, 293, 333, '1,65'), (130, 180, 60, 20, '5,63'))]},
    'fy2': {'3.582': [('√2 · 10 mT', r'\(\sqrt{2}\cdot10\) mT')], '4.544': [('18/√2 mm', r'\(\frac{18}{\sqrt{2}}\) mm')]},
}


def tex(m):
    x = m[0]
    if not re.search(r'\d\)* ?/ ?\(*\d', x) or re.fullmatch(r'0/0', x) or x.count('(') != x.count(')'):
        return x
    y = re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))', '\x01', x)
    y = re.sub(r'\s', '', y).replace(',', '{,}').replace('\x01', r'\,').replace('−', '-').replace('…', r'\ldots ').replace('%', r'\,\%')
    for a, b in (('·', r'\cdot'), ('≈', r'\approx'), ('≠', r'\ne')):
        y = y.replace(a, b + ' ')
    y = re.sub(r'(\\cdot|\\approx|\\ne) (?=\d)', r'\1', y)
    # 2/3 · 3/4: flera bråk i samma produkt läses vart för sig
    y = ''.join(re.sub(r'((?:\d|\{,\}|\\,)+)/((?:\d|\{,\}|\\,)+)', r'\\frac{\1}{\2}', d) if d.count('/') > 1 and '(' not in d else d
                for d in re.split(r'(=|\\approx|\\ne)', y))
    y = B.T.formel(y, r'\frac').strip()
    if '/' in y:
        return x
    SEDDA.append((x, y))
    if x[0] == '(' and x[-1] == ')' and x.count('(') == 1:
        return r'(\(' + y + r'\))'
    return r'\(' + y + r'\)'


def text(s):
    if '/' not in s:
        return s
    dl = DEL.split(s)
    for j in range(0, len(dl), 2):
        dl[j] = UTTR.sub(tex, dl[j])
    return ''.join(dl)


def ga(o, par):
    def f(s):
        for a, b in par:
            s = s.replace(a, b)
        return text(s)
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [ga(x, par) for x in o]
    if isinstance(o, dict):
        ny = {a: (ga(b, par) if a in FALT else b) for a, b in o.items()}
        if o.get('alternativ') and isinstance(o.get('rättSvar'), str) and o['rättSvar'] in [a.get('txt') for a in o['alternativ']]:
            ny['rättSvar'] = f(o['rättSvar'])
        return ny
    return o


def egna_vinklar(q):
    """Ma4 1.132 och 1.289 hade samma ekvationer som 1.09. 1.132 får andra värden, 1.289 får intervall som inte är första varvet."""
    U = r'0\le x&lt;360^\circ'
    if q['id'] == '1.132':
        svar = [['240', '300'], ['30', '330'], ['150', '330']]
        par = [(r'\sin x=\dfrac{1}{2}', r'\sin x=-\dfrac{\sqrt3}{2}'), (r'\cos x=-\dfrac{\sqrt2}{2}', r'\cos x=\dfrac{\sqrt3}{2}'), (r'\tan x=-1', r'\tan x=-\dfrac{1}{\sqrt3}'),
               (r'\sin30^\circ=\tfrac12', r'\sin60^\circ=\tfrac{\sqrt3}{2}'), ('Sinus positiv i första och andra kvadranten.', 'Sinus är negativ i tredje och fjärde kvadranten.'),
               (r'Symmetri: \(\sin(180^\circ-v)=\sin v\)', r'\(180^\circ+60^\circ\) och \(360^\circ-60^\circ\)'), (r'x=30^\circ,\quad x=150^\circ', r'x=240^\circ,\quad x=300^\circ'),
               (r'\(x=30^\circ\) eller \(x=150^\circ\)', r'\(x=240^\circ\) eller \(x=300^\circ\)'),
               (r'\cos45^\circ=\tfrac{\sqrt2}{2}', r'\cos30^\circ=\tfrac{\sqrt3}{2}'), ('Cosinus negativ i andra och tredje kvadranten.', 'Cosinus är positiv i första och fjärde kvadranten.'),
               (r'\(180^\circ\mp45^\circ\)', r'Symmetri: \(\cos(360^\circ-v)=\cos v\)'), (r'x=135^\circ,\quad x=225^\circ', r'x=30^\circ,\quad x=360^\circ-30^\circ=330^\circ'),
               (r'\(x=135^\circ\) eller \(x=225^\circ\)', r'\(x=30^\circ\) eller \(x=330^\circ\)'),
               (r'\tan45^\circ=1', r'\tan30^\circ=\tfrac{1}{\sqrt3}'), ('Tangens negativ i andra och fjärde kvadranten.', 'Tangens är negativ i andra och fjärde kvadranten.'),
               (r'x=135^\circ,\quad x=315^\circ', r'x=180^\circ-30^\circ=150^\circ,\quad x=360^\circ-30^\circ=330^\circ'), (r'\(x=135^\circ\) eller \(x=315^\circ\)', r'\(x=150^\circ\) eller \(x=330^\circ\)')]
    else:
        svar = [['-150', '-30'], ['225', '495'], ['-135', '45'], ['420', '660']]
        A, B2, D = r'-180^\circ\le x\le180^\circ', r'180^\circ\le x\le540^\circ', r'360^\circ\le x\le720^\circ'
        par = [(rf'\sin x=\dfrac{{1}}{{2}}\) för \({U}', rf'\sin x=-\dfrac{{1}}{{2}}\) för \({A}'), (rf'\cos x=-\dfrac{{\sqrt2}}{{2}}\) för \({U}', rf'\cos x=-\dfrac{{\sqrt2}}{{2}}\) för \({B2}'),
               (rf'\tan x=1\) för \({U}', rf'\tan x=1\) för \({A}'), (rf'2\cos x-1=0\) för \({U}', rf'2\cos x-1=0\) för \({D}'),
               ('Sinus positiv: första och andra kvadranten.', r'Sinus är negativ i tredje och fjärde kvadranten, under \(x\)-axeln.'), (r'Symmetri: \(\sin(180^\circ-v)=\sin v\)', r'Negativa vinklar går medurs från positiva \(x\)-axeln'),
               (r'x=30^\circ,\quad x=150^\circ', r'x=-30^\circ,\quad x=-180^\circ+30^\circ=-150^\circ'), (r'\(x=30^\circ\) eller \(x=150^\circ\)', r'\(x=-30^\circ\) eller \(x=-150^\circ\)'),
               ('Cosinus negativ: andra och tredje kvadranten.', r'Cosinus är negativ i andra och tredje kvadranten. På första varvet är vinklarna \(135^\circ\) och \(225^\circ\).'),
               ('<p class="facit-rubrik">Vinklarna</p>', r'<p class="facit-rubrik">\(135^\circ\) ligger före intervallet, så lägg till ett varv</p>'),
               (r'x=135^\circ,\quad x=225^\circ', r'x=225^\circ,\quad x=135^\circ+360^\circ=495^\circ'), (r'\(x=135^\circ\) eller \(x=225^\circ\)', r'\(x=225^\circ\) eller \(x=495^\circ\)'),
               ('Tangens positiv: första och tredje kvadranten.', 'Tangens är positiv i första och tredje kvadranten.'), (r'x=45^\circ,\quad x=225^\circ', r'x=45^\circ,\quad x=45^\circ-180^\circ=-135^\circ'),
               (r'\(x=45^\circ\) eller \(x=225^\circ\)', r'\(x=45^\circ\) eller \(x=-135^\circ\)'),
               (r'x=60^\circ,\quad x=300^\circ', r'x=60^\circ+360^\circ=420^\circ,\quad x=300^\circ+360^\circ=660^\circ'), (r'\(60^\circ\), första och fjärde kvadranten', r'\(60^\circ\): \(60^\circ\) och \(300^\circ\) på första varvet. Lägg till ett varv'),
               (r'\(x=60^\circ\) eller \(x=300^\circ\)', r'\(x=420^\circ\) eller \(x=660^\circ\)'),
               ('Vilken av ekvationerna ska skrivas om först? Vilka två vinklar på varvet hör till varje värde?', 'Vilka två vinklar på första varvet hör till varje värde? Hur många varv ska du lägga till eller dra ifrån för att hamna i intervallet?')]
    if q['rättSvar'] == svar:
        return q
    traff = set()

    def g(o):
        if isinstance(o, str):
            for n, (a, b) in enumerate(par):
                if a in o:
                    traff.add(n)
                    o = o.replace(a, b)
            return o
        if isinstance(o, list):
            return [g(x) for x in o]
        return {a: g(b) for a, b in o.items()} if isinstance(o, dict) else o
    q = g(q)
    if len(traff) != len(par):
        sys.exit(q['id'] + ' ' + str([par[n][0] for n in range(len(par)) if n not in traff]))
    q['rättSvar'] = svar
    return q


def main():
    for bank in ('ma1', 'matf1', 'mato1', 'mato2', 'fy1', 'fy2'):
        SEDDA.clear()
        k = Kortbyte(bank)
        n = 0
        for i in list(k.Q):
            q = k.kopia(i)
            if q.get('historisk'):
                continue
            ny = ga(q, HAND.get(bank, {}).get(i, []))
            if bank == 'mato2' and i in ('1.132', '1.289'):
                ny = egna_vinklar(ny)
            if ny != q:
                k.byt(ny)
                n += 1
        print(bank, n)
        k.spara('--skriv' in sys.argv)
        if '--visa' in sys.argv:
            for a, b in dict(SEDDA).items():
                print('   ', a, '  =>  ', b)


if __name__ == '__main__':
    main()
