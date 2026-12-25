# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 321: tretton kort ställde samma fråga om samma tal som ett annat kort i banken. Här får de egna tal.

    python -X utf8 tools/egna-tal-i-lika-kort-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
from ersatt import ersatt  # noqa: E402

GAMMAL_LADA = '<rect x="68" y="43" width="255" height="150"'
ETIKETT = ' fill="#203746" font-family="Arial,sans-serif" font-size="13" text-anchor="end" stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round"'
RADER = {
    'fy1': {
        # Samma fjädrar som 4.8 a.
        '4.1179': ([('En fjäder med fjäderkonstanten 60 N/m och en med 40 N/m', 'En fjäder med fjäderkonstanten 60 N/m och en med 30 N/m'),
                    (r'\frac{F}{60}+\frac{F}{40}', r'\frac{F}{60}+\frac{F}{30}'),
                    (r'\frac{1}{\frac{1}{60}+\frac{1}{40}}=24\ ', r'\frac{1}{\frac{1}{60}+\frac{1}{30}}=20\ '),
                    ('</strong> 24 N/m.', '</strong> 20 N/m.')], {'rättSvar': 20, 'tolerans': 0.2}),
    },
    'fy2': {
        # Samma hus som 2.310.
        '2.515': ([('svänger med frekvensen 0,17 Hz. Den största accelerationen är 2,0 % av tyngdaccelerationen på jorden. Bestäm amplituden.',
                    'svänger i blåsten med frekvensen 0,30 Hz. Den största accelerationen är 1,0 % av tyngdaccelerationen. Hur många centimeter är amplituden?'),
                   (r'f=0{,}17\ \mathrm{Hz},\quad a_{\max}=0{,}020\cdot9{,}82\approx0{,}196\ ', r'f=0{,}30\ \mathrm{Hz},\quad a_{\max}=0{,}010\cdot9{,}82=0{,}0982\ '),
                   (r'\frac{0{,}196}{(2\pi\cdot0{,}17)^2}\approx0{,}17\ \mathrm m', r'\frac{0{,}0982}{(2\pi\cdot0{,}30)^2}\approx0{,}028\ \mathrm m=2{,}8\ \mathrm{cm}'),
                   ('Amplituden är 0,17 m.', 'Amplituden är 2,8 cm.')],
                  {'rättSvar': 2.7638167, 'tolerans': 0.08, 'svarEnhet': 'cm'}),
    },
    'ma1': {
        # Samma båtresa som 1.478. Strömmens fart heter u, för s är sträckan i formeln.
        '1.1027': ([('En båt åker 24 km uppströms på 3 timmar. Samma sträcka nedströms tar 2 timmar.', 'En båt åker 45 km uppströms på 5 timmar. Samma sträcka nedströms tar 3 timmar.'),
                    (r'\frac{24}{3}=8\,', r'\frac{45}{5}=9\,'), (r'\frac{24}{2}=12\,', r'\frac{45}{3}=15\,'),
                    (r'Kalla strömmens fart \(s\) km/h.', r'Kalla strömmens fart \(u\) km/h.'), (r'\[8+s=12-s\]', r'\[9+u=15-u\]'),
                    (r'Lös ut \(s\)', r'Lös ut \(u\)'), (r'\[2s=4\]', r'\[2u=6\]'), (r'\[s=2\]', r'\[u=3\]'),
                    (r'\[8+2=12-2=10\ ', r'\[9+3=15-3=12\ '), ('</strong> 2 km/h.', '</strong> 3 km/h.')], {'rättSvar': 3}),
        # Samma tabell som 2.649.
        '2.711': ([(r'enligt formeln \(y=80-2x\).', r'enligt formeln \(y=90-3x\).'), ('<td>80</td><td>76</td><td>73</td><td>68</td>', '<td>90</td><td>84</td><td>79</td><td>72</td>'),
                   (r'\[y=-2\cdot 4+80=72\]', r'\[y=90-3\cdot 4=78\]'), (r'stämmer med \(y=80-2x\)', r'stämmer med \(y=90-3x\)'),
                   ('<td>80</td><td>76</td><td>72</td><td>68</td>', '<td>90</td><td>84</td><td>78</td><td>72</td>'), ('</strong> 72.', '</strong> 78.'),
                   (r'Vad blir \(80-2x\) för', r'Vad blir \(90-3x\) för')], {'rättSvar': 78}),
        # Samma minskning som 3.101.
        '6.109': ([('från 250 m³ till 215 m³', 'från 180 m³ till 153 m³'), (r'\[250-215=35\]', r'\[180-153=27\]'),
                   (r'\frac{35}{250}=0{,}14=14\,', r'\frac{27}{180}=0{,}15=15\,'), ('minskat med 14 %.', 'minskat med 15 %.'),
                   ('Hur stor del av 250 är det?', 'Hur stor del av 180 är det?')], {'rättSvar': 15}),
    },
    'matf1': {
        # Samma tal och rester som 2.563.
        '2.529': ([(r'gäller att \(a\equiv2\pmod 7\). Vilken rest får \(a+3\) vid division med 7?', r'gäller att \(a\equiv5\pmod 8\). Vilken rest får \(a+6\) vid division med 8?'),
                   (r'\[a+3\equiv2+3=5\pmod{7}\]', r'\[a+6\equiv5+6=11\equiv3\pmod{8}\]'), ('Resten är 5.', 'Resten är 3.'), ('Är summan mindre än 7?', 'Är summan mindre än 8?')], {'rättSvar': 3}),
    },
    'mato2': {
        # Samma sannolikhet som 3.19.
        '3.506': ([(r'P(X\le0{,}5)', r'P(X\le0{,}3)'), (r'\int_0^{0{,}5}2x', r'\int_0^{0{,}3}2x'), (r'\Big]_0^{0{,}5}=0{,}25\]', r'\Big]_0^{0{,}3}=0{,}09\]'),
                   (r'0{,}3)=0{,}25\)', r'0{,}3)=0{,}09\)'), (r'vid \(x=0{,}5\)?', r'vid \(x=0{,}3\)?')], {'rättSvar': 0.09}),
    },
    'mato1': {
        # Samma tangent som 2.612.
        '2.725': ([(r'Tangenten vid \(x=2\) har riktningskoefficienten 12.', r'Tangenten vid \(x=3\) har riktningskoefficienten 30.'),
                   (r"Tangentens lutning vid \(x=2\) är \(f'(2)\)", r"Tangentens lutning vid \(x=3\) är \(f'(3)\)"), (r"f'(2)=4a\]", r"f'(3)=6a\]"),
                   (r"Riktningskoefficienten är 12: \(f'(2)=12\)", r"Riktningskoefficienten är 30: \(f'(3)=30\)"),
                   (r'\[4a=12\quad\Rightarrow\quad a=3\]', r'\[6a=30\quad\Rightarrow\quad a=5\]'), (r'\(a=3\)', r'\(a=5\)'),
                   (r"Vad är \(f'(2)\), uttryckt", r"Vad är \(f'(3)\), uttryckt")], {'rättSvar': 5}),
        # Samma lutning som 2.598.
        '2.741': ([('tangentens riktningskoefficient 8?', r'tangentens riktningskoefficient \(-14\)?'), ('Sätt derivatan lika med 8', r'Sätt derivatan lika med \(-14\)'),
                   (r'\[2x=8\quad\Rightarrow\quad x=4\]', r'\[2x=-14\quad\Rightarrow\quad x=-7\]'), (r'\(x=4\)', r'\(x=-7\)'), ('är den 8?', r'är den \(-14\)?')], {'rättSvar': -7}),
        # Samma villkor som 2.1376.
        '2.143': ([(r'där \(x=2\) har lutningen 7.', r'där \(x=4\) har lutningen 3.'), (r"Villkoret \(f'(2)=7\)", r"Villkoret \(f'(4)=3\)"),
                   (r'\[4+a=7\quad\Rightarrow\quad a=3\]', r'\[8+a=3\quad\Rightarrow\quad a=-5\]'), (r'\(a=3\)', r'\(a=-5\)')], {'rättSvar': -5}),
        # Samma rektangel som 1.1174. Bara skalan på y-axeln ändras i figuren.
        '3.1347': ([(r'linjen \(y=6-2x\)', r'linjen \(y=12-4x\)'), ('linjen y = 6 minus 2x', 'linjen y = 12 minus 4x'), ('>y = 6 − 2x<', '>y = 12 − 4x<'),
                    *[(f'y="{y}"{ETIKETT}>{n}<', f'y="{y}"{ETIKETT}>{2 * n}<') for n, y in enumerate((180.8, 153.5, 126.2, 98.9, 71.6, 44.3), 1)],
                    (r'\((x,\,6-2x)\)', r'\((x,\,12-4x)\)'), (r'\(A(x)=x(6-2x)\)', r'\(A(x)=x(12-4x)\)'), (r'\[A(x)=6x-2x^2\]', r'\[A(x)=12x-4x^2\]'),
                    ("A'(x)=6-4x=0", "A'(x)=12-8x=0"), (r'\cdot(6-3)=4{,}5\]', r'\cdot(12-6)=9\]'), ('arean är 4,5 areaenheter', 'arean är 9 areaenheter')], {'rättSvar': 9}),
        # Samma tabell som 2.225.
        '2.1127': ([(r"Uppskatta \(f'(2)\) med", r"Uppskatta \(f'(3)\) med"), (r'\dfrac{f(2{,}1)-f(1{,}9)}{0{,}2}', r'\dfrac{f(3{,}1)-f(2{,}9)}{0{,}2}'),
                    ('<th>1,9</th><th>2,0</th><th>2,1</th>', '<th>2,9</th><th>3,0</th><th>3,1</th>'),
                    ('<td>3,61</td><td>4,00</td><td>4,41</td>', '<td>5,51</td><td>6,00</td><td>6,51</td>'),
                    (r'runt \(x=2\) med', r'runt \(x=3\) med'),
                    (r'\frac{f(2{,}1)-f(1{,}9)}{0{,}2}=\frac{4{,}41-3{,}61}{0{,}2}=\frac{0{,}80}{0{,}2}=4\]',
                     r'\frac{f(3{,}1)-f(2{,}9)}{0{,}2}=\frac{6{,}51-5{,}51}{0{,}2}=\frac{1{,}00}{0{,}2}=5\]'),
                    (r"\(f'(2)\approx4\).", r"\(f'(3)\approx5\)."), (r'från \(x=1{,}9\) till \(x=2{,}1\)?', r'från \(x=2{,}9\) till \(x=3{,}1\)?')], {'rättSvar': 5}),
        # Samma kartong som 3.389.
        '3.413': ([('En öppen låda görs av en kartong 32 cm × 20 cm', 'En öppen låda görs av en kartong som är 45 cm × 24 cm'),
                   (GAMMAL_LADA, '<rect x="68" y="50" width="255" height="136"'),
                   ('<rect x="68" y="43" width="34" height="34"', '<rect x="68" y="50" width="28" height="28"'),
                   ('<rect x="289" y="43" width="34" height="34"', '<rect x="295" y="50" width="28" height="28"'),
                   ('<rect x="68" y="159" width="34" height="34"', '<rect x="68" y="158" width="28" height="28"'),
                   ('<rect x="289" y="159" width="34" height="34"', '<rect x="295" y="158" width="28" height="28"'),
                   ('<text x="196" y="220" text-anchor="middle" font-size="13">32 cm<', '<text x="196" y="213" text-anchor="middle" font-size="13">45 cm<'),
                   ('font-size="13">20 cm<', 'font-size="13">24 cm<'), ('<text x="84" y="65" font-size="13" fill="#B43123">x<', '<text x="78.5" y="68" font-size="13" fill="#B43123">x<'),
                   (r'botten \((32-2x)(20-2x)\)', r'botten \((45-2x)(24-2x)\)'), (r'x(32-2x)(20-2x)=4x^3-104x^2+640x', r'x(45-2x)(24-2x)=4x^3-138x^2+1080x'),
                   (r'\(V(x)=x(32-2x)(20-2x)\)', r'\(V(x)=x(45-2x)(24-2x)\)'),
                   (r'x^2-\frac{52}{3}x+\frac{160}{3}=0\quad\Rightarrow\quad x=4\ \text{eller}\ x=\frac{40}{3}', r'x^2-23x+90=0\quad\Rightarrow\quad x=5\ \text{eller}\ x=18'),
                   (r'Bara \(x=4\) ligger i \(0\lt x\lt10\)', r'Bara \(x=5\) ligger i \(0\lt x\lt12\)'),
                   (r'V(4)=4\cdot24\cdot12=1152\ ', r'V(5)=5\cdot35\cdot14=2450\ '), ('</strong> 1152 cm³', '</strong> 2450 cm³')],
                  {'rättSvar': ['x*(45-2*x)*(24-2*x)', 2450]}),
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, (par, falt) in kort.items():
            q = k.kopia(id_)
            andrad = ersatt(q, par)
            for namn, v in falt.items():
                if q[namn] != v:
                    q[namn] = v
                    andrad = True
            if andrad:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
