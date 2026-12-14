r"""Felrapporter från Kunskapsgymmet 2026-12-14 08:04.

- Fy1 8.133 a: delkortet frågade bara ”Bestäm ersättningsresistansen.”, så en elev räknade hela kretsens
  ersättningsresistans (100 Ω) i stället för parallellgrenens (50 Ω). Facit är rätt. Frågan säger nu vilka
  resistorer som avses, och b- och c-delkorten säger R₂ och R₃ respektive R₁ i stället för ”en resistor på 50 Ω”.
- Fy1 6.105: ”Lite otydligt om man ska räkna med lufttryck eller inte.” Texten säger nu att trycket vid ytan är
  lufttrycket och att trycket på djupet är 700 kPa högre än så. Facit följer FACITMALL med givet och sökt, ett steg
  om att lufttrycket tar ut sig och formeln i rubriken. Svaret är oförändrat (71,4 m).
- Fy1 8.963: figuren gick inte att läsa av vid 20 mA (stödlinjer bara var 50:e mA). Värdet 20 är nu utsatt på
  strömaxeln med en streckad stödlinje fram till kurvan.
- Ma2 4.239 b: delkortets fråga nämner ingen rubrik, men facit bedömde rubriken. Delfacit räknar nu bara den
  omräknade medeltiden och jämför med år 1. Huvuduppgiften (b med rubriken) är oförändrad.

  python tools/sprak/felrapporter_2026-12-14_0804.py
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from sprakverktyg import Bank, lit  # noqa: E402


def byt(B, id_, gammal, ny, antal):
    txt = B.byte.get(id_, B.text(id_))
    g = lit(gammal)[1:-1]
    assert txt.count(g) == antal, (id_, gammal[:60], txt.count(g), antal)
    txt = txt.replace(g, lit(ny)[1:-1])
    json.loads(txt)
    B.byte[id_] = txt


def li(r, *d):
    return f'<li><p class="facit-rubrik">{r}</p>{"".join(d)}</li>'


def mt(x):
    return f'<div class="facit-matte">\\[{x}\\]</div>'


def facit(steg, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steg)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


# ------------------------------------------------------------------ Fy1
B = Bank('fy1')
byt(B, '8.133', '<p>a) Bestäm parallellgrenens ersättningsresistans.</p>',
    '<p>a) Bestäm ersättningsresistansen för de parallellkopplade resistorerna R₂ och R₃.</p>', 1)
byt(B, '8.133', 'Bestäm ersättningsresistansen.',
    'Bestäm ersättningsresistansen för de parallellkopplade resistorerna R₂ och R₃.', 2)
byt(B, '8.133', 'En resistor på 50 Ω ligger i serie med en parallellgren vars ersättningsresistans är 50 Ω. Bestäm totalresistansen.',
    'Ersättningsresistansen för R₂ och R₃ är 50 Ω. Bestäm kretsens totalresistans.', 2)
byt(B, '8.133', 'Strömmen genom en resistor på 50 Ω är 0,12 A. Bestäm spänningen över resistorn.',
    'Strömmen genom R₁ är 0,12 A. Bestäm spänningen över R₁.', 2)

q = B.obj('6.105')
byt(B, '6.105', '<p>På ett visst djup i vatten är trycket 700 kPa högre än vid vattenytan.</p>',
    '<p>Vid vattenytan är trycket lika med lufttrycket. På ett visst djup är trycket 700 kPa högre än så.</p>', 1)
ny_s = facit([
    li('Givet och sökt',
       mt('\\begin{aligned}&\\Delta p=700\\ \\mathrm{kPa}=700\\,000\\ \\mathrm{Pa}\\\\'
          '&\\rho=998\\ \\mathrm{kg/m^3}\\ \\text{(vatten)}\\\\&g=9{,}82\\ \\mathrm{m/s^2}\\end{aligned}'),
       '<p>Sökt: djupet \\(h\\).</p>'),
    li('Lufttrycket tar ut sig',
       '<p>Lufttrycket verkar både vid ytan och på djupet. Skillnaden på 700 kPa beror bara på vattnet ovanför.</p>'),
    li('Vätsketryck: \\(\\Delta p=\\rho gh\\)',
       '<p>Lös ut djupet och sätt in.</p>',
       mt('h=\\frac{\\Delta p}{\\rho g}=\\frac{700\\,000\\ \\mathrm{Pa}}{998\\ \\mathrm{kg/m^3}\\cdot9{,}82\\ \\mathrm{m/s^2}}\\approx71{,}4\\ \\mathrm m')),
], '71,4 m.')
byt(B, '6.105', q['s'], ny_s, 1)

svg_gammal = ('<text x="249.1" y="186.4" font-family="Arial,sans-serif" font-size="13" text-anchor="middle" '
              'fill="#4a5b6a">vila</text></svg>')
svg_ny = ('<text x="249.1" y="186.4" font-family="Arial,sans-serif" font-size="13" text-anchor="middle" '
          'fill="#4a5b6a">vila</text>'
          '<line x1="48.0" y1="212.4" x2="128.4" y2="212.4" stroke="#2f6fca" stroke-width="1.2" stroke-dasharray="4 3"/>'
          '<line x1="43.0" y1="212.4" x2="48.0" y2="212.4" stroke="#172b3a" stroke-width="1.6"/>'
          '<text x="42.0" y="216.4" font-family="Arial,sans-serif" font-size="13" text-anchor="end" fill="#2f6fca" '
          'font-weight="600">20</text></svg>')
byt(B, '8.963', svg_gammal, svg_ny, 1)
print('fy1', B.spara())

# ------------------------------------------------------------------ Ma2
B = Bank('ma2')
q = B.obj('4.239')
d = q['spelDelar'][1]
ny_ds = facit([
    li('År 1:s gruppfördelning med år 2:s medeltider',
       '<p>20 nybörjare som behöver 55 min och 80 erfarna som behöver 15 min, alltså 100 deltagare.</p>'),
    li('Medelvärde: \\(\\bar x=\\dfrac{\\text{sammanlagd tid}}{\\text{antal deltagare}}\\)',
       mt('\\bar x=\\frac{20\\cdot55+80\\cdot15}{100}=\\frac{1100+1200}{100}=\\frac{2300}{100}=23')),
    li('Jämför med år 1',
       '<p>Båda grupperna är snabbare år 2 (60 → 55 min och 20 → 15 min). Med samma gruppfördelning sjunker '
       'medeltiden därför från 28 till 23 minuter.</p>'),
], '23 min.')
# Huvudfacit innehåller samma b-facit inbäddat; byt bara delkortets hela fältvärde.
txt = B.text('4.239')
assert txt.count(lit(d['s'])) == 1
B.byte['4.239'] = txt.replace(lit(d['s']), lit(ny_ds))
assert json.loads(B.byte['4.239'])['spelDelar'][1]['s'] == ny_ds
print('ma2', B.spara())
