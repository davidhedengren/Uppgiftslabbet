#!/usr/bin/env python3
r"""Omgång 206: tvillingkort med samma tal och samma svar får en egen fråga.

Sjutton kort i Ma1, Ma3c och Ma4 frågade samma sak som ett annat kort i samma område och skilde bara i ordval
(rektangeln med omkretsen 40 cm, konen med r + h = 18 cm, arean mellan y = x + 2 och y = x²). Det ena kortet i varje par
är kvar. Det andra använder nu resultatet till något nytt eller har andra tal.

Körs: python -X utf8 tools/tvillingkort-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte
from ersatt import ersatt


def steg(rubrik, formel='', text='', efter=''):
    rader = formel if isinstance(formel, list) else [formel] if formel else []
    return (f'<li><p class="facit-rubrik">{rubrik}</p>' + (f'<p>{text}</p>' if text else '')
            + ''.join(f'<div class="facit-matte">\\[{f}\\]</div>' for f in rader)
            + (f'<p>{efter}</p>' if efter else '') + '</li>')


def facit(steglista, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steglista)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


# 'byt' ändrar text i frågan (figuren är kvar), 'fraga' är en hel ny fråga utan figur
KORT = {'mato1': {
    '3.398': {
        'byt': [(r'En rektangel har omkretsen 40 cm. Låt ena sidan vara \(x\) cm.', r'En rektangel med sidorna 5 cm och 15 cm har omkretsen 40 cm och arean 75 cm². Sidorna ändras, men omkretsen är hela tiden 40 cm. Låt ena sidan vara \(x\) cm.'),
                ('Bestäm med derivata den största möjliga arean.', 'Hur mycket större än 75 cm² kan arean som mest bli? Använd derivata.')],
        'ledtrad': r'<p>Hur skriver du arean med hjälp av \(x\)? För vilket \(x\) är areans derivata noll?</p>', 'rättSvar': 25,
        's': facit([
            steg('Omkretsen 40 ger den andra sidan', r'y=20-x,\qquad A(x)=x(20-x)=20x-x^2'),
            steg(r"Lös \(A'(x)=0\)", [r"A'(x)=20-2x=0\quad\Rightarrow\quad x=10", r'A(10)=10\cdot10=100\ \text{cm}^2']),
            steg('Jämför med 75 cm²', r'100-75=25\ \text{cm}^2'),
        ], 'Arean kan bli 25 cm² större.'),
    },
    '3.868': {
        'byt': [(r'har omkretsen \(40\) cm', r'har omkretsen \(36\) cm'), (r'blir den andra \(20-x\) cm', r'blir den andra \(18-x\) cm')], 'rättSvar': 9,
        's': facit([
            steg('Arean är en nedåtvänd parabel', r'A(x)=x(18-x)=-x^2+18x'),
            steg('Symmetrilinjen ligger mitt emellan nollställena', r'x=\frac{0+18}{2}=9', 'Nollställena är 0 och 18.'),
        ], r'\(x=9\)'),
    },
    '3.558': {
        'byt': [('Bestäm rektangelns största möjliga area.', 'När rektangeln är 2 längdenheter bred är arean 16 areaenheter. Hur många procent större kan arean som mest bli?')],
        's': facit([
            steg(r'Bredden är \(2x\) och höjden \(9-x^2\)', r'A(x)=2x(9-x^2)=18x-2x^3', r'Det högra övre hörnet har \(x\)-koordinaten \(x\gt0\).'),
            steg(r"Lös \(A'(x)=0\)", [r"A'(x)=18-6x^2", r'x^2=3'], efter=r'Eftersom \(x\gt0\) är \(x=\sqrt3\).'),
            steg(r"Avgör om det är ett maximum: \(A''(x)\lt0\)", r"A''(x)=-12x", efter=r'Andraderivatan är negativ för alla \(x\gt0\), så arean är störst här.'),
            steg('Beräkna den största arean', r'A(\sqrt3)=2\sqrt3\cdot(9-3)=12\sqrt3\approx20{,}8'),
            steg('Jämför med arean 16 areaenheter', r'\frac{12\sqrt3}{16}\approx1{,}30', efter='Förändringsfaktorn 1,30 betyder en ökning med 30 %.'),
        ], 'Arean kan bli cirka 30 % större.'),
    },
    '3.401': {
        'byt': [('Bestäm rektangelns största möjliga area.', 'Hur hög är rektangeln när arean är så stor som möjligt?')], 'rättSvar': 8,
        's': facit([
            steg(r'Hörnet \((x,\ 12-x^2)\) ger bredd och höjd', r'A(x)=2x(12-x^2)=24x-2x^3'),
            steg(r"Lös \(A'(x)=0\)", r"A'(x)=24-6x^2=0\quad\Rightarrow\quad x^2=4\quad\Rightarrow\quad x=2", efter=r"\(A'\) går från + till −, så arean är störst där."),
            steg(r'Höjden är \(12-x^2\)', r'12-2^2=8'),
        ], 'Rektangeln är 8 längdenheter hög.'),
    },
    '3.169': {
        'byt': [('Bestäm rektangelns största möjliga area.', 'Linjen och koordinataxlarna bildar en triangel. Hur stor del av triangeln kan rektangeln som mest täcka?')],
        'ledtrad': r'<p>Hur skriver du hörnets \(y\)-koordinat med hjälp av \(x\)? Hur stor area har triangeln?</p>',
        's': facit([
            steg(r'Hörnet ligger på linjen \(2x+y=12\)', r'y=12-2x'),
            steg(r'Arean är basen gånger höjden: \(A=xy\)', r'A(x)=x(12-2x)=12x-2x^2,\quad 0\lt x\lt6'),
            steg(r"Lös \(A'(x)=0\)", [r"A'(x)=12-4x", r'12-4x=0\quad\Leftrightarrow\quad x=3'], efter=r"Eftersom \(A''(x)=-4\lt0\) är detta ett maximum."),
            steg('Beräkna den största arean', r'A(3)=3\cdot(12-6)=18'),
            steg('Triangeln har basen 6 och höjden 12', [r'\frac{6\cdot12}{2}=36', r'\frac{18}{36}=\frac12']),
        ], 'Rektangeln kan täcka högst hälften av triangeln.'),
    },
    '3.323': {
        'byt': [(r'Bestäm arean mellan kurvorna \(y=x+2\) och \(y=x^2\).', r'Linjen \(y=x+2\) och parabeln \(y=x^2\) innesluter ett område. \(y\)-axeln delar området i två delar. Bestäm arean av den högra delen.')],
        'ledtrad': r'<p>Vid vilka \(x\)-värden börjar och slutar den högra delen? Vilken graf ligger överst där?</p>', 'rättSvar': '10/3',
        's': facit([
            steg(r'Skärningar: \(x^2=x+2\) med pq-formeln', [r'x^2-x-2=0\quad\Rightarrow\quad x=\frac12\pm\sqrt{\frac14+2}=\frac12\pm\frac32', r'x=-1\quad\text{eller}\quad x=2'], efter=r'Den högra delen går från \(x=0\) till \(x=2\).'),
            steg(r'Area mellan graferna: \(\int_a^b(\text{övre}-\text{undre})\,dx\)', r'A=\int_0^2(x+2-x^2)\,dx=\left[\frac{x^2}{2}+2x-\frac{x^3}{3}\right]_0^2'),
            steg('Övre minus undre gräns', r'\left(2+4-\frac83\right)-0=\frac{10}{3}'),
        ], r'Arean är \(\dfrac{10}{3}\) areaenheter.'),
    },
    '3.393': {
        'byt': [('Bestäm den största möjliga volymen.', 'Hur hög är konen när volymen är så stor som möjligt?')],
        'rättSvar': 6, 'svarstyp': 'numeriskt', 'svarFormat': 'numeriskt', 'svarEnhet': 'cm',
        's': facit([
            steg(r'Konens volym med \(h=18-r\)', r'V(r)=\frac{\pi r^2(18-r)}{3}=6\pi r^2-\frac{\pi r^3}{3}'),
            steg(r'Derivatan är 0 vid \(r=12\)', r"V'(r)=12\pi r-\pi r^2=\pi r(12-r)", efter=r"\(V'\) går från + till −, så volymen är störst där."),
            steg(r'Höjden är \(18-r\)', r'h=18-12=6\ \text{cm}'),
        ], 'Konen är 6 cm hög.'),
    },
    '3.782': {
        'byt': [('84 m stängsel', '96 m stängsel'), ('Bestäm de yttre måtten som ger största möjliga totala area.', 'Hur stor kan den totala arean som mest bli?')],
        's': facit([
            steg(r'Stängselvillkoret: \(4x+y=96\)', r'y=96-4x', r'Djupet är \(x\) och bredden längs väggen \(y\). Två yttersidor och två skiljeväggar har längden \(x\).'),
            steg(r'Arean: \(A=xy\)', r'A(x)=x(96-4x)=96x-4x^2'),
            steg(r"Lös \(A'(x)=0\)", [r"A'(x)=96-8x", r'96-8x=0\quad\Leftrightarrow\quad x=12'], efter=r"Eftersom \(A''(x)=-8\lt0\) är detta ett maximum."),
            steg('Beräkna den största arean', r'A(12)=12\cdot(96-48)=576\ \text{m}^2'),
        ], 'Den totala arean kan bli högst 576 m².'),
    },
    '3.402': {
        'byt': [(r'Bestäm de punkter på kurvan \(y=x^2\) som ligger närmast punkten \((0,3)\).', r'Hur långt är det kortaste avståndet från punkten \((0,\,3)\) till kurvan \(y=x^2\)?')],
        's': facit([
            steg('Avståndets kvadrat med Pythagoras sats', r'D(x)=x^2+(x^2-3)^2=x^4-5x^2+9', 'Avståndet är minst när dess kvadrat är minst.'),
            steg(r"Lös \(D'(x)=0\)", r"D'(x)=4x^3-10x=2x(2x^2-5)", efter=r'Derivatan är noll för \(x=0\) och \(x=\pm\sqrt{2{,}5}\).'),
            steg('Jämför värdena', [r'D(0)=9', r'D(\pm\sqrt{2{,}5})=2{,}5^2-5\cdot2{,}5+9=2{,}75']),
            steg('Avståndet är roten ur det minsta värdet', r'\sqrt{2{,}75}=\sqrt{\frac{11}{4}}=\frac{\sqrt{11}}{2}\approx1{,}66'),
        ], r'Det kortaste avståndet är \(\dfrac{\sqrt{11}}{2}\approx1{,}66\) längdenheter.'),
    },
    '3.69': {
        'byt': [(r'f^{\prime}(x)=x(x-2)^2', r'f^{\prime}(x)=x(x+3)^2')],
        'ledtrad': r'<p>Dela in tallinjen i intervallen \(x\lt-3\), \(-3\lt x\lt0\) och \(x\gt0\). Vilket tecken har derivatan i varje intervall?</p>',
        's': facit([
            steg(r"Nollställen till \(f'(x)=x(x+3)^2\)", text=r'Nollproduktmetoden ger \(x=0\) och \(x=-3\).'),
            steg('Faktorernas tecken', text=r'Faktorn \(x\) är negativ för \(x\lt0\) och positiv för \(x\gt0\). Faktorn \((x+3)^2\) är positiv i alla tre intervallen.'),
            steg('Teckentabell', r"\begin{array}{c|ccccc}x & & -3 & & 0 & \\ \hline f'(x) & - & 0 & - & 0 & +\\ f(x) & \searrow & \text{terrass} & \searrow & \text{min} & \nearrow\end{array}"),
            steg('Motivering', text=r'Derivatan byter tecken vid \(x=0\), så punkten är en extrempunkt. Den byter inte tecken vid \(x=-3\), så punkten är en terrasspunkt.'),
        ], r'Derivatan är noll vid \(x=-3\) och \(x=0\). Terrasspunkt vid \(x=-3\), minimipunkt vid \(x=0\).'),
    },
    '2.381': {
        'byt': [(r'f^{\prime}(x)=4-x^2', r'f^{\prime}(x)=x^2-x-6')],
        'ledtrad': '<p>För vilka \\(x\\) är derivatan noll? Vilket tecken har den i varje intervall?</p>',
        's': facit([
            steg(r'Lös \(x^2-x-6=0\) med pq-formeln', [r'x=\frac12\pm\sqrt{\frac14+6}=\frac12\pm\frac52', r'x=-2\quad\text{eller}\quad x=3']),
            steg(r'Parabeln \(y=x^2-x-6\) öppnar uppåt', text=r'Den ligger under \(x\)-axeln mellan nollställena och ovanför axeln utanför dem.'),
            steg('Teckentabell', r"\begin{array}{c|ccccc}x & & -2 & & 3 & \\ \hline f'(x) & + & 0 & - & 0 & +\\ f(x) & \nearrow & \text{max} & \searrow & \text{min} & \nearrow\end{array}", efter='Från + till − ger en maximipunkt och från − till + en minimipunkt.'),
        ], r'\(f\) är växande för \(x\le-2\), avtagande för \(-2\le x\le3\) och växande för \(x\ge3\). Maximipunkt vid \(x=-2\), minimipunkt vid \(x=3\).'),
    },
    '2.667': {
        'byt': [(r"f'(x)=3(x+2)(x-1)", r"f'(x)=-2(x+1)(x-4)")], 'rättSvar': -1,
        's': facit([
            steg(r"Nollställen till \(f'(x)=-2(x+1)(x-4)\)", r'x=-1\quad\text{och}\quad x=4'),
            steg(r"Teckentabell: \(f'\) är negativ till höger om 4", r"\begin{array}{c|ccccc}x & & -1 & & 4 & \\ \hline f'(x) & - & 0 & + & 0 & -\\ f(x) & \searrow & \text{min} & \nearrow & \text{max} & \searrow\end{array}"),
            steg(r'Från − till + vid \(x=-1\)', text='Där finns minimipunkten.'),
        ], r'\(x=-1\)'),
    },
    '3.1062': {
        'byt': [('i 3 timmar', 'i 4 timmar')], 'rättSvar': 8,
        's': facit([steg('Konstant effekt: energi = effekt · tid', r'2\cdot4=8\ \text{kWh}')], '8 kWh'),
    },
    '3.645': {
        'byt': [('f(x)=x^3-3x', 'f(x)=x^3-4x')], 'rättSvar': [8, -16],
        's': facit([
            steg('Lutningen', r"f'(x)=3x^2-4\quad\Rightarrow\quad k=f'(2)=8"),
            steg(r'Punkten \((2,\,f(2))=(2,\,0)\) ger \(m\)', r'0=8\cdot2+m\quad\Rightarrow\quad m=-16'),
        ], r'\(k=8\), \(m=-16\)'),
    },
    '2.205': {
        'allt': [('anger ett fordons position i meter', 'anger hur många meter en skidåkare har åkt'), (r'\frac{s(8)-s(5)}{8-5}', r'\frac{s(12)-s(10)}{12-10}'), (r's^{\prime}(5)', r's^{\prime}(10)'),
                 (r'\(s(8)-s(5)\) är förflyttningen i meter, \(8-5\) är tiden i sekunder.', r'\(s(12)-s(10)\) är sträckan i meter, \(12-10\) är tiden i sekunder.'), ('Kvoten är fordonets medelhastighet i m/s mellan 5 s och 8 s.', 'Kvoten är skidåkarens medelhastighet i m/s mellan 10 s och 12 s.'),
                 (r'Medelhastighet \((m/s)\) mellan 5 s och 8 s', 'Skidåkarens medelhastighet i m/s mellan 10 s och 12 s'), (r"\(s'(5)\) är hur snabbt positionen ändras just vid \(t=5\), i m/s.", r"\(s'(10)\) är hur snabbt sträckan ökar just vid \(t=10\), i m/s."),
                 (r'Hastigheten \((m/s)\) vid tiden 5 s', 'Skidåkarens hastighet i m/s vid tiden 10 s'), ('Vad kallas förändringshastigheten för ett fordons position?', 'Vad kallas förändringshastigheten för en sträcka?')],
    },
}, 'mato2': {
    '6.09': {
        'byt': [('roterar ett helt varv kring \\(x\\)-axeln. Bestäm volymen.', 'roterar ett helt varv kring \\(x\\)-axeln. Kroppen sågas av vinkelrätt mot \\(x\\)-axeln vid \\(x=a\\), så att de två delarna får lika stor volym. Bestäm \\(a\\).')],
        'ledtrad': r'<p>Hur stor är hela volymen? Vilka gränser har integralen för delen till vänster om snittet?</p>', 'rättSvar': '3/sqrt(2)', 'kgInstruktion': 'Svara exakt.',
        's': facit([
            steg(r'Rotationsvolym kring \(x\)-axeln: \(V=\pi\displaystyle\int_a^by^2\,dx\)', [r'V=\pi\int_0^3(\sqrt{2x})^2\,dx=\pi\int_0^32x\,dx', r'V=\pi\left[x^2\right]_0^3=9\pi']),
            steg(r'Volymen från \(x=0\) till snittet vid \(x=a\)', r'\pi\int_0^a2x\,dx=\pi a^2'),
            steg('Den vänstra delen är hälften av hela volymen', [r'\pi a^2=\frac{9\pi}{2}', r'a=\frac{3}{\sqrt2}\approx2{,}12'], efter=r'Bara den positiva roten ligger mellan 0 och 3.'),
        ], r'\(a=\dfrac{3}{\sqrt2}\)'),
    },
}, 'ma1': {
    '2.687': {
        'byt': [('<td>2</td><td>5</td><td>8</td><td>11</td>', '<td>1</td><td>4</td><td>7</td><td>10</td>'), ('<td>13</td><td>22</td><td>31</td><td>40</td>', '<td>20</td><td>14</td><td>8</td><td>2</td>')], 'rättSvar': '-2*x+22',
        's': facit([
            steg(r'\(y\) minskar med 6 för varje 3 steg i \(x\)', r'k=\dfrac{-6}{3}=-2'),
            steg(r'Gå ett steg åt vänster från \(x=1\) till \(x=0\)', r'm=20+2=22'),
            steg(r'Kontroll med \(x=7\)', r'-2\cdot7+22=8'),
        ], r'\(y=-2x+22\)'),
    },
}}

for kurs, kort in KORT.items():
    k = Kortbyte(kurs)
    for uid, nytt in kort.items():
        q = k.kopia(uid)
        fore, nytt = repr(q), dict(nytt)
        for gammalt, ny in nytt.pop('byt', []):
            assert gammalt in q['t'] or ny in q['t'], (uid, gammalt)
            q['t'] = q['t'] if ny in q['t'] else q['t'].replace(gammalt, ny)
        if 'allt' in nytt:
            ersatt(q, nytt.pop('allt'))
        q.update(nytt)
        if repr(q) != fore:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
