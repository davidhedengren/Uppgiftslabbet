#!/usr/bin/env python3
r"""Omgång 184: nio mängdkort i Ma3c som bara skilde sig åt i siffrorna får ett nytt innehåll.

I sex kort om lokala maximipunkter låg maximipunkten alltid i det minsta nollstället. Nu gäller två av dem
minimipunkten, och två har en derivata med omvänt tecken. 2.612/2.714 hade samma svar och nästan samma siffror.
Metoden och nivån är oförändrade.

Körs: python -X utf8 tools/ny-frageform-3-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte

SKRIV = '--skriv' in sys.argv


def steg(rubrik, formel='', text='', efter=''):
    rader = formel if isinstance(formel, list) else [formel] if formel else []
    return (f'<li><p class="facit-rubrik">{rubrik}</p>' + (f'<p>{text}</p>' if text else '')
            + ''.join(f'<div class="facit-matte">\\[{f}\\]</div>' for f in rader)
            + (f'<p>{efter}</p>' if efter else '') + '</li>')


def facit(steglista, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steglista)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


def tabell(a, b, tecken):
    """Teckentabell med nollställena a < b; tecken är t.ex. '+-+'."""
    pil = {'+': r'\nearrow', '-': r'\searrow'}
    punkt = {'+-': r'\text{max}', '-+': r'\text{min}'}
    x, y, z = tecken
    return (r'\begin{array}{c|ccccc}x & & ' + f'{a} & & {b} & ' + r'\\ \hline f' + "'" + rf'(x) & {x} & 0 & {y} & 0 & {z}\\ f(x) & '
            + f'{pil[x]} & {punkt[x + y]} & {pil[y]} & {punkt[y + z]} & {pil[z]}' + r'\end{array}')


KORT = {
    '2.613': {
        't': r"<p>För funktionen \(f\) gäller att \(f'(x)=(5-x)(x-7)\). Vid vilket \(x\)-värde har \(f\) en lokal maximipunkt?</p>",
        'rättSvar': 7,
        's': facit([
            steg(r"Nollställen till \(f'(x)=(5-x)(x-7)\)", r'x=5\quad\text{och}\quad x=7'),
            steg(r"Teckentabell: \(f'\) är positiv mellan 5 och 7", tabell('5', '7', '-+-'),
                 r"Pröva till exempel \(x=6\): \(f'(6)=(-1)\cdot(-1)=1\)."),
            steg(r'Från + till − vid \(x=7\)', text='Där finns maximipunkten.'),
        ], r'\(x=7\)'),
    },
    '2.666': {
        't': r"<p>För funktionen \(f\) gäller att \(f'(x)=3(x+2)(x-1)\). Vid vilket \(x\)-värde har \(f\) en lokal minimipunkt?</p>",
        'ledtrad': r'<p>Hur ändras derivatans tecken i en minimipunkt? I vilket nollställe händer det?</p>',
        'rättSvar': 1,
        's': facit([
            steg(r"Nollställen till \(f'(x)=3(x+2)(x-1)\)", r'x=-2\quad\text{och}\quad x=1'),
            steg(r"Teckentabell: \(f'\) är negativ mellan \(-2\) och 1", tabell('-2', '1', '+-+')),
            steg(r'Från − till + vid \(x=1\)', text='Där finns minimipunkten.'),
        ], r'\(x=1\)'),
    },
    '3.973': {
        't': r"<p>Funktionen \(f\) har derivatan \(f'(x)=-(x+3)(x+2)\). Bestäm \(x\)-koordinaten för funktionens lokala maximipunkt.</p>",
        'rättSvar': -2,
        's': facit([
            steg(r"Nollställen till \(f'(x)=-(x+3)(x+2)\)", r'x=-3\quad\text{och}\quad x=-2'),
            steg(r"Teckentabell: \(f'\) är positiv mellan \(-3\) och \(-2\)", tabell('-3', '-2', '-+-'),
                 'Minustecknet framför parenteserna byter tecken på hela produkten.'),
            steg(r'Från + till − ger lokalt maximum vid \(x=-2\)', text='Funktionen växer fram till −2 och avtar sedan.'),
        ], r'\(x=-2\)'),
    },
    '3.1018': {
        't': r"<p>Funktionen \(f\) har derivatan \(f'(x)=x^2-x-30\). Bestäm \(x\)-koordinaten för funktionens lokala minimipunkt.</p>",
        'ledtrad': r'<p>Kan du faktorisera derivatan eller använda pq-formeln? I vilket nollställe går den från minus till plus?</p>',
        'rättSvar': 6,
        's': facit([
            steg(r"Lös \(f'(x)=0\) med pq-formeln",
                 ['x^2-x-30=0', r'x=0{,}5\pm\sqrt{0{,}25+30}=0{,}5\pm5{,}5', r'x=-5\quad\text{eller}\quad x=6']),
            steg(r"Teckentabell för \(f'(x)=(x+5)(x-6)\)", tabell('-5', '6', '+-+')),
            steg(r'Från − till + ger lokalt minimum vid \(x=6\)', text='Vid −5 finns i stället en maximipunkt.'),
        ], r'\(x=6\)'),
    },
    '2.714': {
        't': r'<p>För funktionen \(f\) gäller att \(f(x)=ax^3\). Tangenten vid \(x=2\) är parallell med linjen \(y=6x-5\). Bestäm \(a\).</p>',
        'rättSvar': 0.5,
        's': facit([
            steg(r"Tangentens lutning vid \(x=2\) är \(f'(2)\)", r"f'(x)=3ax^2\quad\Rightarrow\quad f'(2)=12a"),
            steg(r"Parallella linjer har samma lutning: \(f'(2)=6\)", r'12a=6\quad\Rightarrow\quad a=0{,}5'),
        ], r'\(a=0{,}5\)'),
    },
    '2.715': {
        't': r'<p>För funktionen \(f\) gäller att \(f(x)=x^3+ax\). Tangenten vid \(x=1\) är parallell med linjen \(y=2-2x\). Bestäm \(a\).</p>',
        'rättSvar': -5,
        's': facit([
            steg(r"Tangentens lutning vid \(x=1\) är \(f'(1)\)", r"f'(x)=3x^2+a\quad\Rightarrow\quad f'(1)=3+a"),
            steg(r"Parallella linjer har samma lutning: \(f'(1)=-2\)", r'3+a=-2\quad\Rightarrow\quad a=-5',
                 r'Linjen \(y=2-2x\) har lutningen \(-2\).'),
        ], r'\(a=-5\)'),
    },
    '3.951': {
        't': r'<p>Integralen \(\int_0^b 6x\,dx\) kan tolkas som arean av en triangel. För vilket positivt \(b\) är integralens värde 48?</p>',
        'ledtrad': r'<p>Rita grafen till \(y=6x\). Hur lång är triangelns bas, och hur hög är triangeln vid \(x=b\)?</p>',
        'rättSvar': 4,
        's': facit([
            steg(r'Under \(y=6x\) bildas en triangel', text=r'Basen är \(b\) och höjden är \(6b\).'),
            steg(r'Triangelns area: \(\tfrac{\text{bas}\cdot\text{höjd}}{2}\)', r'\frac{b\cdot6b}{2}=3b^2'),
            steg('Arean ska vara 48', [r'3b^2=48', r'b^2=16\quad\Rightarrow\quad b=4'], efter=r'Bara den positiva lösningen passar, eftersom \(b\gt0\).'),
        ], r'\(b=4\)'),
    },
    '3.1098': {
        't': r'<p>Integralen \(\int_0^5(20-4x)\,dx\) kan tolkas som arean av en triangel. Bestäm integralens värde genom att beräkna triangelns area.</p>',
        'ledtrad': r'<p>Rita grafen till \(y=20-4x\). Var skär den axlarna?</p>',
        'rättSvar': 50,
        's': facit([
            steg(r'Linjen \(y=20-4x\) och axlarna bildar en triangel',
                 text=r'Linjen skär \(y\)-axeln vid 20 och \(x\)-axeln vid 5. Höjden är alltså 20 och basen 5.'),
            steg(r'Triangelns area: \(\tfrac{\text{bas}\cdot\text{höjd}}{2}\)', r'\frac{5\cdot20}{2}=50'),
        ], 'Integralens värde är 50.'),
    },
    '3.837': {
        't': r"<p>Derivatan till funktionen \(f\) är \(f'(x)=x(x+9)(x+3)\). Hur många nollställen har derivatan?</p>",
        'rättSvar': 3,
        's': facit([
            steg('Varje faktor ger ett nollställe', [r'x=0', r'x+9=0\ \Rightarrow\ x=-9', r'x+3=0\ \Rightarrow\ x=-3']),
            steg('0, −9 och −3 är olika', text='Derivatan har alltså tre nollställen.'),
        ], '3 nollställen'),
    },
}


def main():
    k = Kortbyte('mato1')
    for uid, falt in KORT.items():
        q = k.kopia(uid)
        assert not q.get('spelDelar') and '<svg' not in q['t'], uid
        if any(q.get(f) != v for f, v in falt.items()):
            q.update(falt)
            k.byt(q)
    print('mato1', *k.spara(SKRIV))


if __name__ == '__main__':
    main()
