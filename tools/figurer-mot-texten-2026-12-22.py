#!/usr/bin/env python3
"""Kvalitetslyftet omgång 40: alla figurer i Ma1 och Matf1 jämförda med uppgiftstexten. Figurer som visade fel riktning, fel skala,
fel sak eller själva svaret är rättade.
python -X utf8 tools/figurer-mot-texten-2026-12-22.py [--skriv]"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

A = 'font-family="Arial,sans-serif"'


def pil(x1, y1, x2, y2, farg):
    """Linje med pilspets i (x2, y2), vågrät eller lodrät."""
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    bx, by = x2 - 10 * dx, y2 - 10 * dy
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx}" y2="{by}" stroke="{farg}" stroke-width="2.4"/>'
            f'<polygon points="{x2},{y2} {bx + 5 * dy},{by + 5 * dx} {bx - 5 * dy},{by - 5 * dx}" fill="{farg}"/>')


def vagar(aria, vx, hy, ax, ay, bx, by, text):
    """Två vinkelräta vägar med korsningen i (vx, hy), ett fordon på vardera vägen och trianglens sidor."""
    return (f'<svg width="360" height="220" viewBox="0 0 420 255" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}">'
            '<rect x="15" y="15" width="390" height="225" rx="8" fill="white" stroke="#d0d0d0"/>'
            f'<rect x="{vx - 24}" y="16" width="48" height="223" fill="#ececec"/><rect x="16" y="{hy - 24}" width="388" height="48" fill="#ececec"/>'
            f'<path d="M{vx} {hy - 12} H{vx + (12 if bx > vx else -12)} V{hy}" fill="none" stroke="#333" stroke-width="1.4"/>'
            f'<line x1="{vx}" y1="{hy}" x2="{ax}" y2="{ay}" stroke="#8b1e3f" stroke-width="2"/><line x1="{vx}" y1="{hy}" x2="{bx}" y2="{by}" stroke="#0e5d9e" stroke-width="2"/>'
            f'<line x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="#b48a18" stroke-width="2.2"/>'
            f'<rect x="{ax - 9}" y="{ay - 12}" width="18" height="24" rx="3" fill="#c95477" stroke="#8b1e3f"/><rect x="{bx - 12}" y="{by - 9}" width="24" height="18" rx="3" fill="#5fa8dd" stroke="#0e5d9e"/>'
            + text + '</svg>')


def t(x, y, s, farg='#222', ank='start', st=14):
    return f'<text x="{x}" y="{y}" {A} font-size="{st}" text-anchor="{ank}" fill="{farg}">{s}</text>'


V09 = vagar('Två vinkelräta vägar. Bil A är 300 m norr om korsningen och kör söderut. Bil B är 400 m öster om korsningen och kör österut.', 150, 160, 150, 70, 270, 160,
            pil(118, 60, 118, 92, '#8b1e3f') + pil(288, 160, 326, 160, '#0e5d9e') + t(110, 80, '90 km/h', '#8b1e3f', 'end') + t(300, 148, 'v', '#0e5d9e')
            + t(168, 58, 'A') + t(264, 146, 'B') + t(140, 122, 'y', '#8b1e3f', 'end') + t(208, 178, 'x', '#0e5d9e', 'middle') + t(222, 112, 's', '#8a6a10') + t(140, 200, 'korsning', '#555', 'end'))
V112 = vagar('Två vinkelräta vägar. En buss är 500 m väster om korsningen och kör österut. En lastbil är 1200 m norr om korsningen och kör norrut.', 230, 200, 230, 62, 172, 200,
             pil(262, 74, 262, 36, '#8b1e3f') + pil(98, 200, 150, 200, '#0e5d9e') + t(270, 58, 'v', '#8b1e3f') + t(92, 190, '72 km/h', '#0e5d9e')
             + t(272, 80, 'lastbil') + t(160, 172, 'buss', '#222', 'end') + t(240, 134, 'y', '#8b1e3f') + t(203, 218, 'x', '#0e5d9e', 'middle') + t(186, 126, 's', '#8a6a10', 'end') + t(262, 217, 'korsning', '#555'))


def lan():
    """Månadsbetalningarna för de två lånen i 3.99, ritade i rätt skala."""
    k, r, n, D, bet = 150 / 3430, 0.02, 48, 84000.0, 2738.55
    ut = ['<svg width="470" height="300" viewBox="0 0 470 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Två diagram över månadsbetalningarna under 48 månader. Lån A har lika stor amortering varje månad och en räntedel som minskar. Lån B har lika stor betalning varje månad, där räntedelen minskar och amorteringen ökar.">',
          '<rect x="1" y="1" width="468" height="298" rx="10" fill="#fff" stroke="#E4E3E6"/>']
    for namn, x0 in (('A', 55), ('B', 280)):
        skuld, topp, delning = D, [], []
        for m in range(n):
            ranta = r * skuld
            am = D / n if namn == 'A' else bet - ranta
            x = x0 + 140 * m / (n - 1)
            topp.append((x, 225 - k * (am + ranta)))
            delning.append((x, 225 - k * am))
            skuld -= am
        assert abs(skuld) < 1
        p = lambda q: ' L'.join(f'{x:.1f} {y:.1f}' for x, y in q[::4] + [q[-1]])  # noqa: E731
        ut.append(f'<path d="M{x0} 225 L{p(delning)} L{x0 + 140} 225 Z" fill="#C9DAEA" stroke="#315F91"/>')
        ut.append(f'<path d="M{p(topp)} L{p(delning[::-1])} Z" fill="#F3CFC6" stroke="#B43123"/>'.replace('Z', 'Z'))
        ut.append(f'<path d="M{x0} 65 V225 H{x0 + 150}" fill="none" stroke="#2B2527" stroke-width="1.6"/>')
        ut.append(f'<text x="{x0 + 70}" y="35" text-anchor="middle" {A} font-size="16">Lån {namn}</text>')
        ut.append(f'<text x="{x0 + 150}" y="243" text-anchor="end" {A} font-size="13" fill="#50494B">tid</text>')
    ut.append(f'<rect x="55" y="262" width="13" height="13" fill="#C9DAEA" stroke="#315F91"/><text x="75" y="273" {A} font-size="14">amortering</text>'
              f'<rect x="180" y="262" width="13" height="13" fill="#F3CFC6" stroke="#B43123"/><text x="200" y="273" {A} font-size="14">ränta</text>')
    return ''.join(ut) + '</svg>'


KOCH = ('<svg width="500" height="170" viewBox="0 0 500 170" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="En sida före och efter ett steg. Den mittersta tredjedelen av sträckan har ersatts av två lika långa sträckor som bildar en spets.">'
        f'<rect x="1" y="1" width="498" height="168" rx="10" fill="#fff" stroke="#E4E3E6"/><text x="120" y="32" text-anchor="middle" {A} font-size="16">en sida</text>'
        '<line x1="30" y1="130" x2="210" y2="130" stroke="#315F91" stroke-width="2.5"/>'
        f'<text x="380" y="32" text-anchor="middle" {A} font-size="16">efter ett steg</text>'
        '<polyline points="290,130 350,130 380,78 410,130 470,130" fill="none" stroke="#B43123" stroke-width="2.5" stroke-linejoin="round"/></svg>')

SKYLT = ('<svg width="460" height="240" viewBox="0 0 460 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Två likformiga rektangulära namnskyltar med arean 80 cm² och 180 cm². Texten på den mindre är 5,0 cm bred.">'
         '<rect x="1" y="1" width="458" height="238" rx="10" fill="#fff" stroke="#e2e8f0"/>'
         '<rect x="40" y="84" width="120" height="96" rx="6" fill="#fff7d6" stroke="#172b3a" stroke-width="2"/><rect x="230" y="36" width="180" height="144" rx="9" fill="#fff7d6" stroke="#172b3a" stroke-width="2"/>'
         f'<text x="100" y="130" text-anchor="middle" {A} font-size="28" font-weight="bold" textLength="60" lengthAdjust="spacingAndGlyphs" fill="#172b3a">EMMA</text>'
         f'<text x="320" y="105" text-anchor="middle" {A} font-size="42" font-weight="bold" textLength="90" lengthAdjust="spacingAndGlyphs" fill="#172b3a">EMMA</text>'
         '<path d="M70 142 H130 M70 137 V147 M130 137 V147 M275 124 H365 M275 119 V129 M365 119 V129" fill="none" stroke="#6b7280" stroke-width="1.3"/>'
         f'<text x="100" y="164" text-anchor="middle" {A} font-size="15" fill="#c2410c">5,0 cm</text><text x="320" y="148" text-anchor="middle" {A} font-size="15" fill="#c2410c">?</text>'
         f'<text x="100" y="206" text-anchor="middle" {A} font-size="15">80 cm²</text><text x="320" y="206" text-anchor="middle" {A} font-size="15">180 cm²</text></svg>')

# ritningsmallen: rum med dörr och fönster
RUM = ('<rect x="70" y="60" width="280" height="150" fill="#fbfaf6" stroke="#24262b" stroke-width="5"/>', '<path d="M110 210 a40 40 0 0 1 40 -40" fill="none" stroke="#6b7280" stroke-width="1"/>',
       '<line x1="110" y1="210" x2="110" y2="170" stroke="#6b7280" stroke-width="1.5"/>', '<line x1="350" y1="100" x2="350" y2="160" stroke="#a9d3f0" stroke-width="5"/>')


def ritning(ny, aria, *mer):
    return [(RUM[0], ny), (RUM[1], ''), (RUM[2], ''), (RUM[3], ''), ('aria-label="En ritning sedd ovanifrån"', f'aria-label="{aria}"'), *mer]


SANG = ('<rect x="70" y="65" width="280" height="140" rx="8" fill="#fbfaf6" stroke="#24262b" stroke-width="2.5"/><rect x="82" y="85" width="50" height="100" rx="10" fill="#fff" stroke="#6b7280" stroke-width="1.5"/>'
        '<path d="M150 66 H342 Q349 66 349 73 V197 Q349 204 342 204 H150 Z" fill="#dbe7f3" stroke="#6b7280" stroke-width="1.5"/>')
BADKAR = ('<rect x="70" y="65" width="280" height="130" rx="30" fill="#eef2f6" stroke="#24262b" stroke-width="2.5"/><rect x="84" y="79" width="252" height="102" rx="42" fill="#dceefa" stroke="#6b7280" stroke-width="1.5"/>'
          '<circle cx="312" cy="130" r="5" fill="#fff" stroke="#6b7280" stroke-width="1.5"/>')
TRADGARD = ('<rect x="40" y="55" width="340" height="155" rx="4" fill="#eaf5e4" stroke="#7a9a6b" stroke-width="2"/><rect x="70" y="112" width="280" height="34" fill="#e3d9c6" stroke="#8a7a5c" stroke-width="1.5"/>'
            '<g fill="#bcd9ab" stroke="#7a9a6b" stroke-width="1.2"><circle cx="85" cy="84" r="17"/><circle cx="330" cy="180" r="19"/><circle cx="300" cy="82" r="14"/></g>')
ALTAN = ('<rect x="70" y="60" width="280" height="150" fill="#f1e3cb" stroke="#24262b" stroke-width="2.5"/><path d="' + ' '.join(f'M70 {y} H350' for y in range(75, 210, 15) if y not in (135,)) + '" stroke="#c9b28a" stroke-width="1"/>')

STEGE = [('<line x1="115" y1="195" x2="320" y2="85" stroke="#9c5e2d"', '<line x1="212" y1="195" x2="320" y2="51" stroke="#9c5e2d"'), ('<line x1="127" y1="188" x2="307" y2="92"', '<line x1="218" y1="187" x2="314" y2="59"'),
         ('<line x1="115" y1="195" x2="320" y2="195"', '<line x1="212" y1="195" x2="320" y2="195"'), ('<line x1="320" y1="195" x2="320" y2="85"', '<line x1="320" y1="195" x2="320" y2="51"'),
         ('<circle cx="115" cy="195"', '<circle cx="212" cy="195"'), ('<circle cx="320" cy="85"', '<circle cx="320" cy="51"'), ('<text x="198" y="133"', '<text x="222" y="118"'),
         ('<text x="205" y="188"', '<text x="243" y="188"'), ('<text x="328" y="145"', '<text x="334" y="128"'), ('<rect x="320" y="35" width="8" height="168"', '<rect x="321" y="35" width="8" height="168"'),
         ('<line x1="118" y1="208" x2="142" y2="208" stroke="#2e8b57" stroke-width="2.3"/>', '<line x1="206" y1="210" x2="180" y2="210" stroke="#2e8b57" stroke-width="2.3"/>'),
         ('<polygon points="146,208 136,203 136,213"', '<polygon points="172,210 182,205 182,215"'), ('<text x="77" y="223"', '<text x="110" y="214"')]
ROR = [('<line x1="338" y1="24" x2="338" y2="75" stroke="#3b97ff" stroke-width="5" stroke-linecap="round"/>', '<path d="M%d 26 H%d V60" fill="none" stroke="#3b97ff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'),
       ('<line x1="338" y1="75" x2="300" y2="75" stroke="#3b97ff" stroke-width="5" stroke-linecap="round"/>', ''), ('<polygon points="296,75 307,69 307,81" fill="#3b97ff"/>', '<polygon points="%d,72 %d,61 %d,61" fill="#3b97ff"/>')]


def ror(x0, x, text):
    return [(ROR[0][0], ROR[0][1] % (x0, x)), ROR[1], (ROR[2][0], ROR[2][1] % (x, x - 6, x + 6)), (f'<text x="286" y="18" font-size="13" fill="#2d76c2">{text}', f'<text x="18" y="31" font-size="13" fill="#2d76c2">{text}')]


def kon(b, y, r):
    """Kon med spetsen i (205, 220), toppen på y=48 med halva bredden b och vattenytan på höjden y med radien r."""
    return [('<line x1="95" y1="48" x2="205" y2="220"', f'<line x1="{205 - b}" y1="48" x2="205" y2="220"'), ('<line x1="315" y1="48" x2="205" y2="220"', f'<line x1="{205 + b}" y1="48" x2="205" y2="220"'),
            ('<line x1="95" y1="48" x2="315" y2="48"', f'<line x1="{205 - b}" y1="48" x2="{205 + b}" y2="48"'), ('<polygon points="167,160 243,160 205,220"', f'<polygon points="{205 - r},{y} {205 + r},{y} 205,220"'),
            ('<line x1="167" y1="160" x2="243" y2="160"', f'<line x1="{205 - r}" y1="{y}" x2="{205 + r}" y2="{y}"'), ('<line x1="205" y1="220" x2="205" y2="160"', f'<line x1="205" y1="220" x2="205" y2="{y}"'),
            ('<line x1="205" y1="160" x2="243" y2="160"', f'<line x1="205" y1="{y}" x2="{205 + r}" y2="{y}"')]


def cyl(x1, x2, y, mitt):
    return [(f'<line x1="130.0" y1="{y}" x2="{x2}" y2="{y}"', f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}"'), (f'<circle cx="130.0" cy="{y}" r="3" fill="#172b3a"/>', '')] + mitt


HELA = {('matf1', '3.09'): V09, ('matf1', '3.112'): V112, ('ma1', '3.99'): lan(), ('ma1', '3.166'): KOCH, ('ma1', '7.93'): SKYLT}
BYT = {
    'matf1': {
        '3.09': [('bil B:\\(s\\) avstånd', 'bil B:s avstånd'), ('bil A:\\(s\\) avstånd', 'bil A:s avstånd')], '3.19': STEGE, '3.47': STEGE,
        '3.28': [('<path d="M60 40 L300 175"', '<path d="M60 40 L300 220"'), ('L240 130 L240 220 L120 220 Z', 'L240 175 L240 220 L120 220 Z')],
        '3.114': [('<path d="M87 197 A18 18 0 0 1 96 181"', '<path d="M123 205 A18 18 0 0 0 121.566 197.959"'), ('<text x="92" y="186" font-size="13" fill="#333">v</text>', '<text x="145" y="202" font-size="13" fill="#333">v</text>'), ('<text x="128" y="198" font-size="13" fill="#333">v</text>', '<text x="145" y="202" font-size="13" fill="#333">v</text>')],
        '3.27': [('<text x="118" y="42"', '<text x="98" y="42"'), ('<text x="55" y="110"', '<text x="55" y="84"')],
        '3.11': kon(86, 105.3, 57.3) + ror(100, 160, '50 liter/min') + [('<text x="214" y="194"', '<text x="214" y="170"'), ('<text x="221" y="152"', '<text x="229" y="98"'), ('<line x1="205" y1="34" x2="315" y2="34"', '<line x1="205" y1="34" x2="291" y2="34"'),
                                                                 ('<line x1="315" y1="29" x2="315" y2="39"', '<line x1="291" y1="29" x2="291" y2="39"')],
        '3.48': kon(57.3, 120, 33.3) + ror(132, 180, 'dV/dt = 2,0 dm³/s') + [('<text x="214" y="194"', '<text x="211" y="160"'), ('<text x="221" y="152"', '<text x="248" y="125"')],
        '3.16': [('<line x1="55" y1="215" x2="355" y2="215"', '<line x1="8" y1="215" x2="355" y2="215"'), ('<line x1="80" y1="230" x2="80" y2="25" stroke="#222" stroke-width="2"/>', '<line x1="18" y1="230" x2="18" y2="25" stroke="#222" stroke-width="2"/><line x1="80" y1="215" x2="80" y2="70" stroke="#222" stroke-width="1.5"/><text x="4" y="232" font-size="13">0</text>'),
                 ('<path d="M 80.0,70.0 L 83.1,83.5', '<path d="M 75.0,43.7 L 80.0,70.0 L 83.1,83.5'), ('<text x="88" y="32" font-size="15">y</text>', '<text x="26" y="32" font-size="15">y</text>')],
        '1.144': [('<text x="34" y=', '<text x="8" y=')],
        '4.133': [('x="313.2" y="64.9">(1,5; 0,875)', 'x="306.2" y="94" text-anchor="middle">(1,5; 0,875)'), ('x="328.0" y="53.3">(2; 0,9375)', 'x="348.0" y="48">(2; 0,9375)'), ('x="62.0" y="228.0">(0; 0)', 'x="72" y="229">(0; 0)'),
                  ('x="145.8" y="134.8">(0,5; 0,5)', 'x="147" y="152">(0,5; 0,5)'), ('x="229.5" y="88.2">(1; 0,75)', 'x="216" y="114">(1; 0,75)')],
    },
    'mato2': {'4.652': [('Bil B:\\(s\\) graf', 'Bil B:s graf'), ('bil B:\\(s\\) graf', 'bil B:s graf'), ('Bil A:\\(s\\) graf', 'Bil A:s graf')]},
    'ma1': {
        '4.17': [('I halvcirkeln är', 'I cirkeln är')],
        '7.100': ritning(SANG, 'En säng ritad ovanifrån, 4 cm lång på ritningen.', ('<text x="210" y="141"', '<text x="250" y="141"')),
        '7.413': ritning(BADKAR, 'Ett badkar ritat ovanifrån. Längden på ritningen är okänd.', ('<text x="210" y="141"', '<text x="205" y="135"')),
        '7.206': ritning(TRADGARD, 'En trädgård ritad ovanifrån med en rak gång som är 6,5 cm lång på ritningen.', ('<text x="210" y="141" text-anchor="middle" font-family="Arial" font-size="14">trädgård', '<text x="210" y="134" text-anchor="middle" font-family="Arial" font-size="14">gång')),
        '7.416': ritning(ALTAN, 'En altan ritad ovanifrån, 4,5 cm bred på ritningen.'),
        '4.713': cyl(100.2, 159.8, 219.5, [('<rect x="108.4" y="230.5" width="73.0"', '<rect x="93.5" y="230.5" width="73.0"'), ('<text x="144.9" y="243.5"', '<text x="130" y="243.5"')]),
        '4.715': cyl('65.0', '195.0', 103.6, [('<rect x="117.9" y="114.6" width="89.2"', '<rect x="85.4" y="125.6" width="89.2"'), ('<text x="162.5" y="127.6"', '<text x="130" y="139.6"')]),
        '7.701': [('<ellipse cx="76" cy="115" rx="24" ry="13" fill="#3a2e2a"/>', '<path d="M112 113 L96 96 L88 97 M118 113 L116 95 L109 91 M125 113 L137 96 L145 95 M112 117 L96 132 L88 131 M118 117 L116 134 L109 138 M125 117 L137 132 L145 133 M157 106 L161 95 L169 91 M157 122 L161 132 L169 136" fill="none" stroke="#3a2e2a" stroke-width="2" stroke-linejoin="round"/><ellipse cx="78" cy="115" rx="28" ry="14" fill="#3a2e2a"/>'),
                  ('<ellipse cx="114" cy="115" rx="15" ry="10" fill="#3a2e2a"/>', '<ellipse cx="119" cy="115" rx="17" ry="8" fill="#3a2e2a"/>'), ('<ellipse cx="152" cy="113" rx="15" ry="11" fill="#3a2e2a"/>', '<ellipse cx="152" cy="114" rx="18" ry="11" fill="#3a2e2a"/>'),
                  ('<line x1="50.0" y1="146.0" x2="170.0" y2="146.0"', '<line x1="50.0" y1="147.0" x2="170.0" y2="147.0"')],
        '3.663': [(f'y="{a}.0" width="40" height="{b}.0" fill="#c2410c"', f'y="{100 - c}" width="40" height="{c}" fill="#c2410c"') for a, b, c in ((52, 48, 12), (56, 44, 11), (60, 40, 10), (64, 36, 9))],
        '4.45': [('<text x="176" y="105" font-family="monospace"', '<text x="160" y="106" text-anchor="end" font-family="monospace"')],
        '4.48': [('<text x="170.84302325581396" y="114.5"', '<text x="170" y="112" text-anchor="end"')],
        '4.139': [('<text x="223.0" y="184.5"', '<text x="224" y="206"')],
        '4.169': [('<path d="M 99.0 205.0 A 34 34 0 0 0 98.3 198.2"', '<path d="M 185 205 A 120 120 0 0 0 182.6 181.1"'), ('<text x="113" y="190" font-family="monospace" font-size="13.78">11,5°', '<text x="193" y="200" font-family="monospace" font-size="13.78">11,5°')],
        '4.158': [('<text x="123.4" y="191.4"', '<text x="130" y="203"'), ('<text x="192.9" y="174.7"', '<text x="196" y="203"')],
        '2.122': [('<text font-size="17.06" x="344.25" y="56.29"', '<text font-size="17.06" x="346" y="78"')],
    },
}
# träddiagram som skrev ut produkterna, alltså svaren
TRAD = ('5.02', '5.16', '5.21', '5.123', '5.155', '5.157', '5.605')
PROD = re.compile(r'<rect x="[\d.]+" y="240\.0" width="[\d.]+" height="22"[^>]*/>\s*<text x="[\d.]+" y="256\.0"[^>]*>[^<]*</text>')


def trad(s):
    def fig(m):
        x, n = PROD.subn('', m.group())
        if not n:
            return m.group()
        return x.replace('height="284" viewBox', 'height="254" viewBox').replace(' 284"', ' 254"').replace('height="282"', 'height="252"').replace('height="176.0"', 'height="146.0"')
    return re.sub(r'<svg[\s\S]*?</svg>', fig, s)


def ga(o, f, nyckel=''):
    if isinstance(o, dict):
        return {k: ga(v, f, k) for k, v in o.items()}
    if isinstance(o, list):
        return [ga(v, f, nyckel) for v in o]
    return f(o, nyckel) if isinstance(o, str) else o


def main():
    for kurs in ('ma1', 'matf1', 'mato2'):
        k = Strangbyte(kurs)
        for uid in sorted(set(BYT[kurs]) | {u for x, u in HELA if x == kurs} | (set(TRAD) if kurs == 'ma1' else set())):
            q = k.kopia(uid)

            def byt(s, nyckel):
                if (kurs, uid) in HELA and '<svg' in s:
                    s = re.sub(r'<svg[\s\S]*?</svg>', lambda m: HELA[kurs, uid], s)
                for a, b in BYT[kurs].get(uid, []):
                    s = s.replace(a, b) if a not in b or b not in s else s
                return trad(s) if uid in TRAD and nyckel != 's' and kurs == 'ma1' else s
            ny = ga(q, byt)
            if ny != q:
                text = str(ny)
                for a, b in BYT[kurs].get(uid, []):
                    if b and b not in text and b.replace('\\', '\\\\') not in text and a.lower() == a:
                        print('  saknas', uid, b[:70])
                k.byt(ny)
        print(kurs)
        k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
