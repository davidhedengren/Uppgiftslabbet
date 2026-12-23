#!/usr/bin/env python3
r"""Kvalitetslyftet omgång 49: ensamma versaler som är variabler, funktioner eller konstanter i kortet blir matematik
(”Villkoret bestämmer C” → ”Villkoret bestämmer \(C\)”). Punkter, hörn, mängdnamn i figurer, alternativ A–D, enheter och personer lämnas.
python -X utf8 tools/versala-variabler-matematik-2026-12-23.py [--skriv|--visa]   Idempotent."""
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

DEL = re.compile(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<code[\s\S]*?</code>|<pre[\s\S]*?</pre>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|<[^>]+>)')
MATTE = re.compile(r'\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]')
FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'spelDelar', 'alternativ'}
# vilka versaler som är variabler i banken. A, B, P, Q … är oftast punkter, hörn, händelser eller namn och tas bara i korten i MED.
TILLATNA = {'ma1': 'VMUNFTRELDI', 'matf1': 'CJTVMDPQ', 'mato1': 'CFGKZLNVT', 'mato2': 'FGXR'}
MED = {'ma1': {'1.73': 'AB', '1.187': 'AB', '1.405': 'AB', '3.114': 'AB', '3.71': 'AS', '3.116': 'ABC', '1.1177': 'AB', '1.1181': 'ABC', '1.1020': 'C', '1.1551': 'C',
                '1.37': 'P', '1.171': 'P', '1.468': 'P', '7.503': 'P'},
       'matf1': {'4.21': 'A', '3.210': 'A', '3.81': 'I', '3.319': 'I', '3.356': 'I'}, 'mato1': {'3.340': 'A', '2.797': 'A', '2.799': 'A', '4.492': 'R'}, 'mato2': {}}
# punkter, vinklar och figurnamn: vektorer och trigonometri har C, M och T som hörn
UTOM = {'ma1': r'4\.', 'matf1': r'1\.09$|1\.12$|1\.351$|4\.678$|4\.595$', 'mato1': r'3\.352$|3\.1385$|3\.1439$|1\.1223$|1\.1533$|2\.1804$', 'mato2': r'1\.18$'}
# hela uttryck som stod som vanlig text
HAND = {
    'ma1': {'0.568': [(f'{v} = pt/1{b}000', r'\(V=\dfrac{pt}{1\,000}\)') for v in (r'\(V\)', 'V') for b in ' \u00a0\u202f'], '1.100': [('V = lbh', r'\(V=lbh\)')], '1.168': [('U = IR', r'\(U=IR\)')],
            '7.28': [(f'{a} m {x} P {y} {b} m', rf'\({a.replace(",", "{,}")}\text{{ m}}{u} P{v}{b.replace(",", "{,}")}\text{{ m}}\)')
                     for a, x, y, b, u, v in (('38,2', '≤', '&lt;', '38,6', r'\le', r'\lt'), ('38,2', '&lt;', '≤', '38,6', r'\lt', r'\le '), ('38,4', '≤', '&lt;', '38,8', r'\le', r'\lt'), ('38,0', '≤', '&lt;', '38,4', r'\le', r'\lt'))],
            '7.416': [('skala är 1:N', r'skala är \(1:N\)')]},
    'matf1': {'4.674': [('M − 0,25Mh = 0', r'\(M-0{,}25Mh=0\)'), ('M − 0,25Mh', r'\(M-0{,}25Mh\)')], '2.303': [('inte-Q', r'inte \(Q\)')]},
    'mato1': {'2.1392': [('Vad är N(5)', r'Vad är \(N(5)\)')], '2.1252': [('höjdökning Δh', r'höjdökning \(\Delta h\)'), ('A·Δh, där A är', r'\(A\cdot\Delta h\), där \(A\) är'), ('ΔV ≈ A·Δh är A samma kvot ΔV/Δh', r'\(\Delta V\approx A\cdot\Delta h\) är \(A\) samma sak som kvoten \(\dfrac{\Delta V}{\Delta h}\)')]},
    'mato2': {}}
SOM = r"(?<![A-Za-z\\]){v}(?![A-Za-z]*[A-Z])"
VISA = []


def variabler(q):
    f = ' ¤ '.join((m[1] or m[2] or '') for s in strangar(q) for m in MATTE.finditer(s))
    f = re.sub(r'\\(?:text|mathrm|operatorname|overrightarrow|vec)\s*\{[^{}]*\}', ' ', f)
    return {v for v in 'ABCDEFGHIJKLMNPQRSTUVWXYZ' if re.search(SOM.format(v=v), f)}


def strangar(o, falt=None):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from strangar(x)
    elif isinstance(o, dict):
        for a, b in o.items():
            if a in FALT:
                yield from strangar(b)


def text(s, V, i, bank):
    for a, b in HAND[bank].get(i, []):
        s = s.replace(a, b)
    if not V:
        return s
    dl = DEL.split(s)
    pat = re.compile(r'(?<![\wåäöÅÄÖ°−\-–/\\=+·(&;\d])([' + ''.join(sorted(V)) + r'])(?::s)?(?=[ ,;?)]|\.(?:\s|$)|$)')
    for j in range(0, len(dl), 2):
        def r(m):
            k = dl[j]
            # enheter efter tal och början av mening med Ett ord i versal räknas inte
            if re.search(r'[\d¤] ?$', k[:m.start()]) or (m.start() == 0 and j and dl[j - 1].endswith(r'\)')):
                return m[0]
            VISA.append(f'{bank} {i} {m[1]} | {k[max(0, m.start() - 40):m.end() + 25]}')
            return r'\(' + m[1] + r'\)' + (':s' if m[0].endswith(':s') else '')
        dl[j] = pat.sub(r, dl[j])
    return ''.join(dl)


def ga(o, V, i, bank):
    if isinstance(o, str):
        return text(o, V, i, bank)
    if isinstance(o, list):
        return [ga(x, V, i, bank) for x in o]
    if isinstance(o, dict):
        ny = {a: (ga(b, V, i, bank) if a in FALT else b) for a, b in o.items()}
        if o.get('alternativ') and isinstance(o.get('rättSvar'), str) and o['rättSvar'] in [a.get('txt') for a in o['alternativ']]:
            ny['rättSvar'] = text(o['rättSvar'], V, i, bank)
        return ny
    return o


def main():
    for bank in ('ma1', 'matf1', 'mato1', 'mato2'):
        VISA.clear()
        k = Kortbyte(bank)
        n = 0
        for i in list(k.Q):
            q = k.kopia(i)
            if q.get('historisk'):
                continue
            V = variabler(q) & set(TILLATNA[bank] + MED[bank].get(i, ''))
            if bank == 'mato1' and i.startswith('4.'):
                V -= {'C', 'T'}
            ny = ga(q, set() if re.match(UTOM[bank], i) else V, i, bank)
            if ny != q:
                k.byt(ny)
                n += 1
        print(bank, n)
        k.spara('--skriv' in sys.argv)
        if '--visa' in sys.argv:
            print('\n'.join(dict.fromkeys(VISA)))


if __name__ == '__main__':
    main()
