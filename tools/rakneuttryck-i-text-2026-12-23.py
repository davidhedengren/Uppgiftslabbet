# Omgång 62: räkneuttryck i löptext får mellanrum (16 − 8 = 8), punkter i mattebankerna sätts som
# \((2,\,4)\) och formler som delats i bitar eller skrivits med upphöjda bokstäver sätts ihop.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro')
SKYDD = re.compile(r'(<svg.*?</svg>|<code.*?</code>|<table.*?</table>|<[^>]*>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)
OP = re.compile(r'(?<=[\d)°%])([·−×÷+])(?=\(?−?\d)(?!10(?:[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]|$))')
LIKA = re.compile(r'(?<=[\d)°%])([=≈])(?=−?\d)')
PUNKT = re.compile(r'(?<![\w)])\((−?\d+(?:,\d+)?)([,;]) (−?\d+(?:,\d+)?)\)')
KOD = re.compile(r'\^|sqrt|Integral\(|OM\(|(?:^|\s)=[A-Z]')
MATTE = {'ma1', 'matf1', 'mato1', 'mato2'}
HAND = {
    ('fy1', '3.415'): [('\\)\\(=0\\)', '=0\\)')], ('fy1', '3.433'): [('\\)\\(=0\\)', '=0\\)')],
    ('ma1', '1.1566'): [('(\\(25-x\\)) kg', '\\((25-x)\\) kg')],
    ('matf1', '3.54'): [('√(\\(x^2\\))=x', '\\(\\sqrt{x^2}=x\\)'), ('Symbolen √ anger', 'Symbolen \\(\\sqrt{\\phantom{x}}\\) anger')],
    ('matf1', '3.338'): [('Skriv in y=eˣ och y=3x i GeoGebra', 'Rita \\(y=e^x\\) och \\(y=3x\\) i GeoGebra')],
    ('matf1', '4.570'): [('5eᵏˣ &gt; 0', '\\(5e^{kx}\\gt0\\)')],
    ('matf1', '4.574'): [('(\\(2+a\\))\\(D=0\\)', '\\((2+a)D=0\\)')],
    ('matf1', '4.590'): [('eᵏˣ', '\\(e^{kx}\\)')],
    ('mato1', '2.812'): [('(a, \\(\\sqrt{a}\\))', '\\((a,\\,\\sqrt{a})\\)')],
    ('mato1', '4.547'): [('(\\(x+2\\))\\(\\sin80^\\circ=x\\)', '\\((x+2)\\sin80^\\circ=x\\)')],
    ('mato1', '2.1381'): [('C · aᵗ. Vad är a?', '\\(C\\cdot a^t\\). Vad är \\(a\\)?')],
    ('mato1', '2.1394'): [('eᵏ = ?', '\\(e^k=\\;?\\)')],
    ('mato1', '2.1400'): [('0,92ᵗ', '\\(0{,}92^t\\)'), ('eᵏ', '\\(e^k\\)')],
    ('mato1', '2.1676'): [('800 · aᵗ', '\\(800\\cdot a^t\\)')],
    ('mato1', '1.1660'): [('(a, \\(a^2\\))', '\\((a,\\,a^2)\\)')],
    ('mato1', '1.1668'): [('0,8ᵗ', '\\(0{,}8^t\\)')],
    ('mato1', '1.1689'): [('b · 0,8ᵗ', '\\(b\\cdot0{,}8^t\\)')],
    ('mato2', '2.740'): [('rv och (\\(r+1{,}20\\))\\(v\\)', '\\(rv\\) och \\((r+1{,}20)v\\)')],
    ('mato2', '2.13'): [('Kan \\(a\\) och \\(b\\) skrivas om', 'Kan a) och b) skrivas om'), ('i c och d?', 'i c) och d)?')],
}
logg = []


def punkt(m):
    t = lambda x: x.replace('−', '-').replace(',', '{,}')
    return f'\\(({t(m[1])}{m[2]}\\,{t(m[3])})\\)'


def text(s, matte):
    delar = SKYDD.split(s)
    for i in range(0, len(delar), 2):
        d = delar[i]
        if KOD.search(d):
            continue
        n = OP.sub(r' \1 ', d)
        if OP.search(d) or re.search(r' [·−×÷+] ', n):
            n = LIKA.sub(r' \1 ', n)
        if matte:
            n = PUNKT.sub(punkt, n)
        if n != d:
            logg.append((d, n))
        delar[i] = n
    return ''.join(delar)


def ga(o, hand, matte):
    for f in FALT:
        if isinstance(o.get(f), str):
            s = o[f]
            for a, b in hand:
                s = s.replace(a, b)
            o[f] = text(s, matte)
    for d in o.get('spelDelar') or []:
        ga(d, hand, matte)
    for a in o.get('alternativ') or []:
        if isinstance(a, dict):
            fore = a.get('txt')
            ga(a, hand, matte)
            if fore is not None and o.get('rättSvar') == fore:
                o['rättSvar'] = a['txt']


def main(skriv, visa):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = k.kopia(uid)
            fore = repr(q)
            logg.clear()
            ga(q, HAND.get((kurs, uid), []), kurs in MATTE)
            if repr(q) != fore:
                k.byt(q)
                if visa:
                    for a, b in dict.fromkeys(logg):
                        i = next((j for j in range(min(len(a), len(b))) if a[j] != b[j]), 0)
                        print(kurs, uid, '|', ' '.join(b[max(0, i - 30):i + 60].split()))
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--visa' in sys.argv)
