#!/usr/bin/env python3
"""Kvalitetslyftet omgång 41: alla figurer i Ma4 och Ma3c jämförda med uppgiftstexten. Figurer som visade svaret, hade fel skala,
fel axelnamn eller kurvor som klämts fast mot kanten är rättade, och etiketter som låg på linjer är flyttade.
python -X utf8 tools/figurer-mot-texten-2-2026-12-22.py [--skriv]
Etiketterna flyttas enligt figur-etiketter-2026-12-22.json (figurens md5 -> gammal och ny text-tagg)."""
import hashlib
import json
import math
import re
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR / 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

SVG = re.compile(r'<svg[\s\S]*?</svg>')


def ga(v, f):
    if isinstance(v, str):
        return f(v)
    if isinstance(v, list):
        return [ga(x, f) for x in v]
    if isinstance(v, dict):
        return {k: ga(x, f) for k, x in v.items()}
    return v


def huvud(b, h, aria):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{b}" height="{h}" viewBox="0 0 {b} {h}" style="max-width:100%;height:auto" role="img" aria-label="{aria}">'
            f'<rect x="1" y="1" width="{b - 2}" height="{h - 2}" rx="10" fill="#fff" stroke="#E4E3E6"/>')


def t(x, y, s, farg='#2B2527', ank='middle', st=14, extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="{ank}" font-family="Arial,sans-serif" font-size="{st}" fill="{farg}"{extra}>{s}</text>'


def li(x1, y1, x2, y2, farg='#2B2527', w=1.6, extra=''):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{farg}" stroke-width="{w}"{extra}/>'


def kurva(f, a, b, x, y, farg, n=80):
    p = ' '.join(f'{x(a + (b - a) * i / n):.1f},{y(f(a + (b - a) * i / n)):.1f}' for i in range(n + 1))
    return f'<polyline points="{p}" fill="none" stroke="{farg}" stroke-width="2.5"/>'


def bage(cx, cy, r, a, b, farg='#2B2527'):
    """Vinkelbåge från a till b grader, motsols i vanlig mening."""
    p = [(cx + r * math.cos(math.radians(v)), cy - r * math.sin(math.radians(v))) for v in (a, b)]
    return f'<path d="M {p[0][0]:.1f} {p[0][1]:.1f} A {r} {r} 0 0 0 {p[1][0]:.1f} {p[1][1]:.1f}" fill="none" stroke="{farg}" stroke-width="1.5"/>'


BLA, ROD, GRA, TEAL = '#2D70B3', '#B43123', '#6B6670', '#268FA3'
X15 = lambda x: 70 + 70 * x  # noqa: E731
Y15 = lambda y: 205 - 13.5 * y  # noqa: E731

HELA = {
    ('mato1', '3.80'): huvud(390, 240, 'Rektangulär hundrastgård intill en flod. Sidan längs floden saknar stängsel. Den motstående sidan är x och de två andra sidorna är (60 − x)/2.')
    + '<rect x="50" y="30" width="300" height="32" fill="#D6E8F5"/>' + t(200, 51, 'flod', '#2A5D9E')
    + '<rect x="96" y="62" width="205" height="126" fill="#F5F8FC"/><path d="M96 62 V188 H301 V62" fill="none" stroke="#2B2527" stroke-width="2.5"/>'
    + t(198, 209, 'x', '#2A5D9E') + t(86, 130, '(60 − x)/2', '#2A5D9E', 'end') + '</svg>',
    ('mato1', '3.415'): huvud(390, 240, 'Rektangel med ett hörn i origo och det motsatta hörnet i punkten (x, 12 − x²) på parabeln i första kvadranten')
    + f'<rect x="70" y="{Y15(9.75):g}" width="105" height="{205 - Y15(9.75):g}" fill="#E7F0FA" stroke="{BLA}" stroke-width="2"/>'
    + li(55, 205, 350, 205) + li(70, 218, 70, 24) + kurva(lambda x: 12 - x * x, 0, 3.5, X15, Y15, ROD)
    + f'<circle cx="175" cy="{Y15(9.75):g}" r="4" fill="{ROD}"/>' + t(184, 68, '(x, 12 − x²)', ank='start') + t(290, 130, 'y = 12 − x²', ROD, 'start')
    + t(122, 222, 'x') + t(358, 210, 'x') + t(58, 32, 'y') + '</svg>',
    ('mato1', '3.448'): huvud(390, 230, 'Rännans tvärsnitt: en horisontell botten och två vertikala sidor med höjden x. Rännan är öppen upptill.')
    + '<rect x="130" y="80" width="130" height="100" fill="#EAF2FB"/>' + f'<path d="M130 80 V180 H260 V80" fill="none" stroke="{BLA}" stroke-width="3"/>'
    + t(116, 134, 'x') + t(274, 134, 'x') + t(195, 203, 'botten') + t(195, 45, 'plåtens tvärsnitt efter vikning', GRA, st=13) + '</svg>',
    ('mato1', '3.451'): huvud(390, 235, 'Rektangel inskriven i en halvcirkel med radien 6 cm. Basen ligger på diametern och de övre hörnen ligger på cirkelbågen.')
    + f'<rect x="95" y="{190 - 78.3:g}" width="200" height="78.3" fill="#E7F0FA" stroke="{BLA}" stroke-width="2"/>'
    + f'<path d="M68 190 A127 127 0 0 1 322 190" fill="none" stroke="{ROD}" stroke-width="2.5"/>' + li(68, 190, 322, 190)
    + '<circle cx="195" cy="190" r="3" fill="#2B2527"/>' + li(195, 204, 322, 204, GRA, 1.3) + li(195, 199, 195, 209, GRA, 1.3) + li(322, 199, 322, 209, GRA, 1.3)
    + t(258, 222, '6 cm', GRA) + '</svg>',
    ('mato1', '4.110'): huvud(390, 255, 'Triangelformad tomt med sidorna 42 m, 55 m och 63 m. En väg går längs sidan 63 m.')
    + '<rect x="25" y="206" width="340" height="16" fill="#DADCE0"/><polygon points="55,205 335,205 150.6,44.6" fill="#EEF4EA" stroke="#2B2527" stroke-width="2"/>'
    + t(195, 242, '63 m') + t(345, 219, 'väg', GRA, 'end', 13) + t(92, 120, '42 m', ank='end') + t(254, 118, '55 m', ank='start') + '</svg>',
    ('mato2', '2.611'): '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 310" role="img" aria-label="En strålkastare på golvet 5 meter från en vägg. Ljuset träffar väggen på höjden h. Vinkeln v mellan golvet och ljusstrålen är markerad." style="width:100%;max-width:420px">'
    + '<rect x="260" y="14" width="20" height="256" fill="#d9dee5"/>' + li(70, 270, 340, 270, '#172b3a', 2) + li(160, 270, 260, 30, '#e0a21a', 3)
    + '<rect x="148" y="258" width="24" height="14" rx="3" fill="#172b3a"/>' + bage(160, 270, 44, 0, 67.4, '#172b3a')
    + t(212, 252, 'v', '#172b3a', st=17, extra=' font-style="italic"') + t(210, 294, '5 m', '#172b3a', st=16)
    + li(300, 270, 300, 30, '#2f6fca', 2) + li(294, 30, 306, 30, '#2f6fca', 2) + li(294, 270, 306, 270, '#2f6fca', 2) + t(312, 156, 'h', '#2f6fca', 'start', 17, ' font-style="italic"') + '</svg>',
}


def enhet(aria, linje, lapp):
    c = '#172b3a'
    return (huvud(360, 290, aria) + f'<circle cx="175" cy="145" r="96" fill="none" stroke="{c}" stroke-width="2.4"/>'
            + li(45, 145, 318, 145, c, 2) + li(175, 268, 175, 24, c, 2) + t(328, 150, 'x', c, st=15) + t(186, 26, 'y', c, st=15) + t(280, 163, '1', c, st=15) + t(166, 43, '1', c, 'end', 15)
            + li(*linje, ROD, 2.2, ' stroke-dasharray="6 4"') + lapp + '</svg>')


R2, R3 = 96 * math.sqrt(2) / 2, 96 * math.sqrt(3) / 2
HELA.update({
    ('mato1', '4.159'): enhet('Enhetscirkel med den streckade linjen y = −1/2', (50, 193, 300, 193), t(304, 198, 'y = −½', ROD, 'start', 15)),
    ('mato1', '4.162'): enhet('Enhetscirkel med en streckad vertikal linje genom roten ur två delat med två på den horisontella axeln', (round(175 + R2, 1), 262, round(175 + R2, 1), 30), t(250, 40, '√2/2', ROD, 'start', 15)),
    ('mato1', '4.189'): enhet('Enhetscirkel med den streckade linjen y = x', (75, 245, 279, 41), t(284, 46, 'y = x', ROD, 'start', 15)),
    ('mato1', '4.409'): enhet('Enhetscirkel med den streckade linjen y = roten ur tre delat med två', (50, round(145 - R3, 1), 300, round(145 - R3, 1)), t(306, 66, '√3/2', ROD, 'start', 15)),
})

STANGSEL = [('y1="65"', 'y1="40"')]
# (gammalt, nytt) i figurerna; varje gammalt ska finnas i figuren
BYT = {
    ('mato1', '3.271'): [('<text x="112" y="130"', '<text x="308" y="152"'), ('<text x="188" y="207"', '<text x="198" y="209"'), ('<text x="266" y="157"', '<text x="48" y="190"')],
    ('mato1', '3.347'): [('totalt så kort som möjligt m stängsel', 'arean är 200 m²'), ('aria-label="Rektangulärt område intill en strand"', 'aria-label="Rektangulärt område med arean 200 m² intill en strand. Sidorna är x och y, och sidan y ligger längs stranden."')],
    ('mato1', '3.387'): STANGSEL + [('96 - 3x', '96 − 3x')],
    ('mato1', '3.405'): STANGSEL + [('120 - 4x', '120 − 4x')],
    ('mato1', '3.782'): [('y1="50"', 'y1="48"'), ('y1="52"', 'y1="48"')],
    ('mato1', '4.105'): [('<path d="M 87.6 202.4 L 88.7 203.3 L 89.7 204.2 L 90.6 205.2 L 91.5 206.2 L 92.3 207.3 L 93.1 208.4 L 93.8 209.6 L 94.4 210.8 L 94.9 212.0 L 95.4 213.3 L 95.7 214.6 L 96.0 216.0 L 96.2 217.3 L 96.3 218.6 L 96.4 220.0" fill="none" stroke="#2B2527" stroke-width="1.4" />', bage(206.3, 45, 22, 233, 302, '#2B2527')), ('<text x="108.4" y="207.0" text-anchor="middle" font-size="12">53°</text>', '<text x="204.5" y="83" text-anchor="middle" font-size="12">69°</text>')],
    ('mato1', '4.419'): [('<text x="199.327" y="177.871" text-anchor="middle" dominant-baseline="middle" font-size="13" fill="currentColor">105°</text>',
                                   bage(75, 245, 30, 0, 44, 'currentColor') + bage(385, 245, 38, 149, 180, 'currentColor') + '<text x="117" y="232" text-anchor="middle" font-size="13" fill="currentColor">44°</text><text x="332" y="236" text-anchor="middle" font-size="13" fill="currentColor">31°</text>')],
    ('mato1', '2.812'): [('<text x="250" y="302" text-anchor="middle"', '<text x="454" y="256" text-anchor="start"'), ('<text x="188.33333333333331" y="28" text-anchor="start"', '<text x="188.33333333333331" y="34" text-anchor="middle"')],
    ('mato1', '2.547'): [('<text x="200" y="125" font-size="13"', '<text x="222" y="152" font-size="13"')],
    ('mato1', '3.609'): [('>v (m/s)</text>', '>v (m/s)</text><text x="322" y="22" text-anchor="end" font-size="14" fill="#2D70B3">v₁</text><text x="350" y="124" text-anchor="middle" font-size="14" fill="#B43123">v₂</text>')],
    ('mato2', '1.02'): [('>40 m</text>', '>största höjd</text>'), ('>4 m</text>', '>minsta höjd</text>'), ('<text x="309.0" y="267.0"', '<text x="291" y="267" text-anchor="end"'), ('width="430" height="320" viewBox="0 0 430 320"', 'width="450" height="320" viewBox="0 0 450 320"'), ('width="428" height="318"', 'width="448" height="318"'),
                                 ('aria-label="Pariserhjul vars lägsta punkt ligger 4 m över marken och högsta punkt 40 m över marken"', 'aria-label="Pariserhjul där gondolens största och minsta höjd över marken är markerade"')],
    ('mato2', '3.81'): [('<line x1="238" y1="215" x2="238" y2="119" stroke="#5C6570" stroke-width="1.4" stroke-dasharray="5 4"/>', ''), ('<text x="245" y="232" font-family="sans-serif" font-size="14.11">6</text>', ''),
                                 ('<text x="278" y="89"', '<text x="100" y="148"'), ('>in</text>', '>inflöde</text>'), ('<text x="292" y="128"', '<text x="150" y="196"'), ('>ut</text>', '>utflöde</text>'),
                                 ('<text x="390" y="235" font-family="sans-serif" font-size="14.11">t</text>', '<text x="390" y="235" text-anchor="end" font-family="sans-serif" font-size="14.11">t (min)</text><text x="80" y="42" font-family="sans-serif" font-size="14.11">liter/min</text>'),
                                 ('aria-label="Två linjära flöden som skär varandra vid sex minuter"', 'aria-label="Inflödet och utflödet som räta linjer. Inflödet är störst från början, men utflödet växer snabbare och linjerna skär varandra."')],
    ('mato2', '2.12'): [('<rect x="55" y="91" width="160" height="134"', '<rect x="55" y="138.75" width="100" height="86.25"'), ('<circle cx="215" cy="91"', '<circle cx="155" cy="138.75"'),
                                 ('<line x1="215" y1="91" x2="215" y2="225" stroke="#268FA3" stroke-width="1.4" stroke-dasharray="5 4"/>', ''), ('<text x="224" y="84"', '<text x="168" y="137"'), ('<text x="215" y="242"', '<text x="155" y="242"'), ('<text x="318" y="62"', '<text x="140" y="70"')],
    ('mato2', '3.64'): [('<text x="101.5" y="57.6"', '<text x="258" y="70"'), ('y = 4 - x²', 'y = 4 − x²'), ('y = 2 - x', 'y = 2 − x')],
    ('mato2', '1.117'): [('<text x="118.9" y="88.4"', '<text x="94" y="90"')],
    ('mato2', '2.121'): [('width="430" height="280" viewBox="0 0 430 280"', 'width="450" height="280" viewBox="0 0 450 280"'), ('<text x="352" y="144"', '<text x="393" y="144"')],
    ('mato2', '4.104'): [('>konj z</text>', '>z̄</text>')],
    ('mato2', '1.129'): [('font-size="11">x</text>', 'font-size="14">t (min)</text>'), ('font-size="11">y</text>', 'font-size="14">h (m)</text>')],
    ('mato2', '4.632'): [('font-size="11" fill="#2B2527">x</text>', 'font-size="13" fill="#2B2527">t (min)</text>'), ('font-size="11" fill="#2B2527">y</text>', 'font-size="13" fill="#2B2527">nettoflöde (liter/min)</text>'),
                                  ('aria-label="Nettoflöde till behållare"', 'aria-label="Graf över nettoflödet, alltså inflödet minus utflödet, i liter per minut under de första tio minuterna"')],
}
# uppgiftstext
TEXT = {
    ('mato2', '3.543'): [('I en cykelpump trycks luften ihop så långsamt att temperaturen inte ändras.', 'Luft trycks ihop av en kolv i en cylinder så långsamt att temperaturen inte ändras.')],
    ('mato2', '4.632'): [('q_{in}', r'q_{\text{in}}')],
}
# tidsaxlar som hette x och y
AXLAR = {'3.609': ('t (s)', 'v (m/s)'), '3.593': ('t (min)', 'r (liter/min)'), '3.597': ('t (min)', 'r (liter/min)'), '3.601': ('t (s)', 'a (m/s²)'), '3.604': ('t (min)', 'q (liter/min)'),
         '3.605': ('t (s)', 'v (m/s)'), '3.734': ('t (år)', 'ökningstakt (kg/år)'), '3.556': ('t (s)', 'v (m/s)')}
KLAMD = ['3.428', '3.430', '3.434', '3.464', '3.484', '3.502', '3.503', '3.504', '3.523', '1.566']


def axlar(s, x, y):
    if '>x</text>' not in s:
        return s
    s = re.sub(r'<text [^>]*>x</text>', f'<text x="210" y="252" text-anchor="middle" font-size="14" fill="#2B2527">{x}</text>', s)
    s = s.replace('>y</text>', f'>{y}</text>')
    s, n = re.subn(r'(<svg[^>]*?) height="247" viewBox="0 -2 390 247"', r'\1 height="264" viewBox="0 -2 390 264"', s)
    assert n == 1
    return re.sub(r'(<rect x="1" y="1" width="388" height=")(\d+)', lambda m: m[1] + str(int(m[2]) + 17), s)


def slapp(s):
    """Tar bort den vågräta biten där en kurva klämts fast mot diagrammets kant."""
    def f(m):
        tal = re.findall(r'-?\d+(?:\.\d+)?', m[2])
        p = list(zip(tal[::2], tal[1::2]))
        for _ in range(2):
            while len(p) > 20 and p[0][1] == p[1][1] == p[2][1]:
                p.pop(0)
            if len(p) > 20 and p[0][1] == p[1][1]:
                p.pop(0)
            p.reverse()
        return m[1] + 'M' + ' L'.join(' '.join(q) for q in p) + '"' if len(p) * 2 < len(tal) else m[0]
    s = re.sub(r'(<path d=")(M[^"CQAZHV]*)"', f, s)
    return re.sub(r'(<polyline points=")([^"]*)"', lambda m: f(m).replace('"M', '"').replace(' L', '|').replace(' ', ',').replace('|', ' ').replace('<polyline,', '<polyline ') if len(m[2]) > 400 else m[0], s)


def gles(s):
    """Glesar ut talen på y-axeln när de står tätare än texten är hög."""
    T = [(m, float(m[1]), m[2]) for m in re.finditer(r'<text (?=[^>]*text-anchor="end")[^>]*?\by="([\d.]+)"[^>]*>([−-]?\d+)</text>', s)]
    if len(T) < 12:
        return s
    y = sorted(v for _, v, _ in T)
    fs = float(re.search(r'font-size="([\d.]+)"', T[0][0][0])[1])
    steg = min(b - a for a, b in zip(y, y[1:]) if b > a)
    if steg >= fs * .95:
        return s
    k = next(q for q in (2, 5, 10, 20, 50) if steg * q / max(1, abs(int(T[1][2].replace('−', '-')) - int(T[0][2].replace('−', '-')))) >= fs * 1.3)
    for m, _, v in T:
        if int(v.replace('−', '-')) % k:
            s = s.replace(m[0], '', 1)
    return s


FORMEL = {'f(x)=4x-7', '40 - 2x', 'y = x² - 4x + 3', 'y = 4 - x', 'y = 4 - x²', '20-x', '(60-x)/2', '14 - x', '30 - 2x', '20 - x', 'y = 12 - x²', '36 - x', '4-x²', '24 - x',
          'y=√(4-x²)', '4-x', '9 - x²', '(-0,77; 0,64)', 'x = -2', 'x = -1', '-π/2', '-π', 'y = x - 2', '(5,-2)', 'y = 2 - x', 'y=2-x', 'y = 4x - x²', 'y = x² - 1', 'μ-2σ', 'μ-σ'}


def minus(s):
    def f(m):
        if re.fullmatch(r'-\d[\d,]*°?', m[1]):
            return '>−' + m[1][1:] + '</text>'
        if m[1] not in FORMEL:
            return m[0]
        r = re.sub(r'(?<=[\w)²]) ?- ?(?=[\dxσ(])', ' − ', m[1])
        return '>' + r.replace('-', '−') + '</text>'
    return re.sub(r'>([^<>]*-[^<>]*)</text>', f, s)


# gränserna i 3.501–3.505 står redan på x-axeln
GRANSTAL = re.compile(r'<text (?=[^>]*fill="#6B6670")(?=[^>]*text-anchor="middle")[^>]*\by="35"[^>]*>[−-]?\d</text>\s*')


def rensa(s):
    s = GRANSTAL.sub('', s)
    s = s.replace('>y=f<', '>y = f(x)<').replace('>y=f(x)<', '>y = f(x)<').replace('>y=f′<', '>y = f′(x)<').replace('>y=f′(x)<', '>y = f′(x)<')
    return s.replace('Heldragen: graf   Streckad: tangent', 'Heldragen linje: grafen. Streckad linje: tangenten.')


def main():
    skriv = '--skriv' in sys.argv
    etik = json.loads((HAR / 'figur-etiketter-2026-12-22.json').read_text('utf8')) if (HAR / 'figur-etiketter-2026-12-22.json').exists() else {}
    for bank in ('fy1', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Strangbyte(bank)
        n = glesa = 0
        for q in k.Q.values():
            if q.get('historisk') or '<svg' not in json.dumps(q, ensure_ascii=False):
                continue
            nyckel = (bank, q['id'])

            def svg(s):
                nonlocal glesa
                if bank == 'mato1':
                    if q['id'] in KLAMD:
                        s = slapp(s)
                    if q['id'] in AXLAR:
                        s = axlar(s, *AXLAR[q['id']])
                    s = rensa(s)
                    e = gles(s)
                    if e != s:
                        glesa += 1
                        print('  glesare y-axel', q['id'])
                    s = e
                for a, b in BYT.get(nyckel, []):
                    s = s.replace(a, b) if a not in b or b not in s else s
                if nyckel == ('mato1', '4.419'):
                    s = re.sub(r'<polyline points="172\.312,151\.02[^>]*>\s*', '', s)
                s = minus(s)
                for a, b in etik.get(hashlib.md5(s.encode()).hexdigest(), []):
                    assert s.count(a) == 1, (q['id'], a)
                    s = s.replace(a, b)
                return s

            forsta = SVG.search(q['t'])

            def text(s):
                if nyckel in HELA and forsta:
                    s = s.replace(forsta[0], HELA[nyckel])
                s = SVG.sub(lambda m: svg(m[0]), s)
                for a, b in TEXT.get(nyckel, []):
                    s = s.replace(a, b)
                return s

            ny = k.kopia(q['id'])
            for falt, v in list(ny.items()):
                ny[falt] = ga(v, text)
            hel = json.dumps(ny, ensure_ascii=False)
            for a, b in BYT.get(nyckel, []) + TEXT.get(nyckel, []):
                if (b and json.dumps(b, ensure_ascii=False)[1:-1] not in hel) or (not b and json.dumps(a, ensure_ascii=False)[1:-1] in hel):
                    print('  saknas', nyckel, b[:80])
            if ny != q:
                for falt in ('id', 'omr', 'kurs'):
                    assert ny.get(falt) == q.get(falt)
                k.byt(ny)
                n += 1
        print(bank, 'ändrade kort', n, 'glesade', glesa)
        k.spara(skriv)


if __name__ == '__main__':
    main()
