r"""Felrapporter från Kunskapsgymmet 2026-12-10 10:57.

- Ma2 4.2070: tabellen med relativa frekvenser låg på bredden och bröts fult på mobilen. Den står nu på höjden
  (årstid och relativ frekvens i två kolumner). Facit och svar är oförändrade.
- Fy1 8.636: svaret 2,4 h kan också skrivas 2 h 24 min. Kunskapsgymmets rättning godtar nu tider i flera enheter
  (index.html, delSvarRatt). Här får facit svarsraden ”2,4 h, det vill säga 2 h 24 min”.
- Ma4 3.58: läraren tolkade området som det mellan kurvan och linjen y = 5. Området mellan kurvan och x-axeln är nu
  skuggat i figuren och utpekat i texten. Facit är omskrivet enligt FACITMALL med samma svar 1088π/15.
- Ma2 2.1002 har status ”Granskad – inget fel” och ingen kommentar; den lämnas orörd.

  python tools/sprak/felrapporter_2026-12-10_1057.py
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from sprakverktyg import Bank  # noqa: E402

# ------------------------------------------------------------------ Ma2 4.2070
B = Bank('ma2')
q = B.obj('4.2070')
gammal = re.search(r'<table\b.*?</table>', q['t'], re.S).group(0)
assert '<td>Relativ frekvens</td><td>0,22</td><td>?</td><td>0,18</td><td>0,12</td>' in gammal
rader = [('Vår', '0,22'), ('Sommar', '?'), ('Höst', '0,18'), ('Vinter', '0,12')]
ny = ('<table class="data" style="width:100%;max-width:300px;text-align:center"><thead><tr><th scope="col">Årstid</th>'
      '<th scope="col">Relativ frekvens</th></tr></thead><tbody>'
      + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rader) + '</tbody></table>')
B.ersatt('4.2070', [(q['t'], q['t'].replace(gammal, ny), 't')])
print('ma2', B.spara())

# ------------------------------------------------------------------ Fy1 8.636
B = Bank('fy1')
q = B.obj('8.636')
gs = '<p class="facit-svar"><strong>Svar:</strong> 2,4 h.</p>'
assert q['s'].count(gs) == 1 and q['rättSvar'] == 2.4
B.ersatt('8.636', [(q['s'], q['s'].replace(gs, '<p class="facit-svar"><strong>Svar:</strong> 2,4 h, det vill säga 2 h 24 min.</p>'), 's')])
print('fy1', B.spara())

# ------------------------------------------------------------------ Ma4 3.58
B = Bank('mato2')
q = B.obj('3.58')
assert q['rättSvar'] == '(1088*pi)/(15)'
t = q['t']
gtext = r'<p>Området mellan kurvan \(y=4-x^2\) och x-axeln roteras kring linjen \(y=5\).</p>'
assert t.count(gtext) == 1
t = t.replace(gtext, r'<p>Området mellan kurvan \(y=4-x^2\) och x-axeln är skuggat i figuren. Området roteras kring linjen \(y=5\).</p>')
# Skugga området under kurvan: samma punkter som kurvan, som börjar och slutar på x-axeln (y = 205,8).
kurva = re.search(r'<polyline points="([^"]+)" fill="none" stroke="#B43123"', t).group(1)
assert kurva.startswith('72.1,205.8 ') and kurva.endswith(' 414.9,205.8')
axel = '<line x1="55" y1="205.8" x2="432" y2="205.8" stroke="#2B2527" stroke-width="1.6"/>'
assert t.count(axel) == 1
t = t.replace(axel, f'<polygon points="{kurva}" fill="#f2a493" fill-opacity="0.45" stroke="none"/>' + axel)
t = t.replace('aria-label="Område roteras kring linjen y=5"',
              'aria-label="Området mellan kurvan y = 4 − x² och x-axeln är skuggat. Det roteras kring linjen y = 5"')
assert t.count('<polygon') == 1
# Kurvans etikett låg på kurvan. Den flyttas till höger om kurvan, utanför det skuggade området.
assert t.count('x="387.4" y="155.2" text-anchor="end"') == 2
t = t.replace('x="387.4" y="155.2" text-anchor="end"', 'x="362" y="112" text-anchor="start"')


def li(r, *d):
    return f'<li><p class="facit-rubrik">{r}</p>{"".join(d)}</li>'


def mt(x):
    return f'<div class="facit-matte">\\[{x}\\]</div>'


s = ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
     + li(r'Gränserna: kurvan skär x-axeln där \(4-x^2=0\)', mt(r'x=-2\quad\text{och}\quad x=2'))
     + li('Radierna mäts från rotationsaxeln \\(y=5\\)',
          '<p>Ytterradien går ned till x-axeln och innerradien ned till kurvan.</p>',
          mt(r'\begin{aligned}&R=5-0=5\\&r=5-(4-x^2)=1+x^2\end{aligned}'))
     + li(r'Skivor med hål: \(V=\pi\displaystyle\int_{-2}^{2}\left(R^2-r^2\right)dx\)',
          mt(r'V=\pi\int_{-2}^{2}\left(25-(1+x^2)^2\right)dx'))
     + li(r'Kvadreringsregeln: \((1+x^2)^2=1+2x^2+x^4\)', mt(r'25-(1+2x^2+x^4)=24-2x^2-x^4'))
     + li(r'Integranden är jämn: integrera från \(0\) till \(2\) och dubblera',
          mt(r'\begin{aligned}V&=2\pi\left[24x-\frac{2x^3}{3}-\frac{x^5}{5}\right]_0^2\\&=2\pi\left(48-\frac{16}{3}-\frac{32}{5}\right)\\'
             r'&=2\pi\cdot\frac{544}{15}=\frac{1088\pi}{15}\end{aligned}'))
     + '</ol><p class="facit-svar"><strong>Svar:</strong> Volymen är \\(\\dfrac{1088\\pi}{15}\\approx228\\) volymenheter.</p></div>')
assert abs(2 * (48 - 16 / 3 - 32 / 5) - 1088 / 15) < 1e-12
led = (r'<p>Rotationsaxeln \(y=5\) ligger ovanför området. Ytterradien är avståndet från axeln ned till x-axeln och '
       r'innerradien avståndet ned till kurvan.</p>')
B.ersatt('3.58', [(q['t'], t, 't'), (q['s'], s, 's'), (q['ledtrad'], led, 'ledtrad')])
print('mato2', B.spara())
