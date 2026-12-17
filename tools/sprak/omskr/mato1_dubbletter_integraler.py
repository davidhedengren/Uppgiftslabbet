"""Byt tal i Ma3c-integralkort som var dubbletter (lärarbeslut 2026-12-17, ”kör dina förslag” i
granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 1). Kortet behåller id, nivå och familj; text, facit,
ledtråd och svar skrivs om och svaret kontrolleras med sympy. NP-uppgiften 3.738 står kvar oförändrad, så dess
två kopior 3.95 och 3.113 är de som ändras.

Användning: python -X utf8 tools/sprak/omskr/mato1_dubbletter_integraler.py [--skriv]
"""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kortbyte import Kortbyte

x = sp.symbols('x')
k = Kortbyte('mato1')


def facit(steg, svar):
    li = ''.join(f'<li><p class="facit-rubrik">{r}</p><div class="facit-matte">\\[{m}\\]</div></li>' for r, m in steg)
    return (f'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">{li}</ol>'
            f'<p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


HUVUDSATS = r'Integralkalkylens huvudsats: \(\int_a^b f(x)\,dx=F(b)-F(a)\)'
POTENS = r'Primitiv funktion till \(x^n\): \(\dfrac{x^{n+1}}{n+1}\)'


def byt(uid, gammal_t, t, s, ledtrad, svar, kontroll):
    q = k.kopia(uid)
    if q['t'] == t:
        return
    assert q['t'] in (gammal_t, *TIDIGARE.get(uid, ())), uid
    if isinstance(svar, (int, float)):
        assert abs(float(kontroll) - svar) < 1e-3, (uid, kontroll, svar)
    else:
        assert sp.simplify(sp.sympify(svar.replace('^', '**'), locals={'e': sp.E}) - kontroll) == 0, (uid, kontroll, svar)
    q['t'], q['s'], q['ledtrad'], q['rättSvar'] = t, s, ledtrad, svar
    k.byt(q)


I = sp.integrate
# Första versionen 2026-12-17 krockade med 3.950 och 3.123; skriptet godtar den som utgångsläge.
TIDIGARE = {'3.886': (r'<p>Beräkna \(\int_1^3 3x^2\,dx\).</p>',),
            '3.714': (r'<p>Beräkna \(\int_{0}^{3} (2x+1)\,dx\).</p>',)}
byt('3.127', r'<p>Beräkna integralen algebraiskt:</p><p>\[\int_{0}^{2}3 x^{2}\,dx.\]</p>',
    r'<p>Beräkna integralen algebraiskt:</p><p>\[\int_{0}^{3}x^{2}\,dx.\]</p>',
    facit([(POTENS, r'F(x)=\frac{x^3}{3}'), (HUVUDSATS, r'\frac{3^3}{3}-\frac{0^3}{3}=9')], '9'),
    r'<p>Vilken funktion har derivatan \(x^2\)? Sätt in gränserna 3 och 0.</p>', 9, I(x**2, (x, 0, 3)))
byt('3.886', r'<p>Beräkna \(\int_1^2 3x^2\,dx\).</p>',
    r'<p>Beräkna \(\int_1^4 3x^2\,dx\).</p>',
    facit([(POTENS, r'F(x)=x^3'), (HUVUDSATS, r'4^3-1^3=63')], '63'),
    r'<p>Vilken funktion har derivatan \(3x^2\)?</p>', 63, I(3 * x**2, (x, 1, 4)))
byt('3.714', r'<p>Beräkna \(\int_{1}^{4} (2x+1)\,dx\).</p>',
    r'<p>Beräkna \(\int_{1}^{3} (2x+1)\,dx\).</p>',
    facit([('Primitiv funktion term för term', r'F(x)=x^2+x'), (HUVUDSATS, r'(9+3)-(1+1)=10')], '10'),
    '<p>Bestäm en primitiv funktion. Ta sedan värdet vid den övre gränsen minus värdet vid den undre.</p>',
    10, I(2 * x + 1, (x, 1, 3)))
byt('3.95', r'<p>Beräkna</p><p>\[\int_{-1}^{2}(2x+3)\,dx.\]</p>',
    r'<p>Beräkna</p><p>\[\int_{-1}^{3}(2x-1)\,dx.\]</p>',
    facit([('Primitiv funktion term för term', r'F(x)=x^2-x'),
           (HUVUDSATS + ' – parentes runt F(−1)', r'(9-3)-\bigl(1+1\bigr)=6-2=4')], '4'),
    '<p>Sätt in övre gränsen minus undre gränsen, med parentes runt det undre värdet.</p>',
    4, I(2 * x - 1, (x, -1, 3)))
byt('3.113', r'<p>Beräkna integralen</p><p>\[\int_{-1}^{2}(2 x + 3)\,dx.\]</p>',
    r'<p>Beräkna integralen</p><p>\[\int_{-2}^{1}(2 x + 3)\,dx.\]</p>',
    facit([('Primitiv funktion term för term', r'F(x)=x^2+3x'),
           (HUVUDSATS + ' – parentes runt F(−2)', r'(1+3)-(4-6)=4-(-2)=6')], '6'),
    r'<p>Bestäm en primitiv funktion och beräkna \(F(1)-F(-2)\). Sätt parentes runt \(F(-2)\).</p>',
    6, I(2 * x + 3, (x, -2, 1)))
byt('3.632', r'<p>Beräkna integralen</p><p>\[\int_{0}^{4} \sqrt{x}\,dx.\]</p>',
    r'<p>Beräkna integralen</p><p>\[\int_{1}^{4} \sqrt{x}\,dx.\]</p>',
    facit([(POTENS + r' med \(\sqrt x=x^{1/2}\)', r'F(x)=\frac23x^{3/2}'),
           (HUVUDSATS + r', med \(4^{3/2}=8\) och \(1^{3/2}=1\)', r'\frac23\cdot8-\frac23\cdot1=\frac{14}{3}')],
          r'\(\dfrac{14}{3}\)'),
    r'<p>Skriv roten som \(x^{1/2}\) innan du integrerar.</p>', '14/3', I(sp.sqrt(x), (x, 1, 4)))
byt('3.627', r'<p>Beräkna integralen</p><p>\[\int_{0}^{1} e^{x}\,dx.\]</p>',
    r'<p>Beräkna integralen</p><p>\[\int_{0}^{2} e^{x}\,dx.\]</p>',
    facit([(r'\(e^x\) är sin egen primitiva funktion', r'\int_0^2e^x\,dx=e^2-e^0=e^2-1')], r'\(e^2-1\)'),
    r'<p>En primitiv funktion till \(e^x\) är \(e^x\). Sätt in övre och undre gränsen.</p>',
    'e^2-1', I(sp.exp(x), (x, 0, 2)))
byt('3.580', r'<p>Bestäm värdet av integralen</p><p>\[\int_{0}^{2} e^{- x^{2}}\,dx\]</p><p>med tre decimaler.</p>',
    r'<p>Bestäm värdet av integralen</p><p>\[\int_{0}^{1} e^{- x^{2}}\,dx\]</p><p>med tre decimaler.</p>',
    '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list"><li><p class="facit-rubrik">'
    r'\(e^{-x^2}\) saknar primitiv funktion inom kursen</p><p>Beräkna därför integralen numeriskt: '
    'Integral(e^(-x^2), 0, 1).</p></li><li><p class="facit-rubrik">Avrunda till tre decimaler</p>'
    r'<div class="facit-matte">\[\int_0^1e^{-x^2}\,dx\approx0{,}7468\approx0{,}747\]</div></li></ol>'
    '<p class="facit-svar"><strong>Svar:</strong> 0,747</p></div>',
    r'<p>Mata in integranden \(e^{-x^2}\) och gränserna 0 och 1 i ett digitalt verktyg. Avrunda först i slutsvaret.</p>',
    0.747, sp.N(I(sp.exp(-x**2), (x, 0, 1))))
byt('3.1135', r'<p>Bestäm exakt arean mellan linjen \(y=x\) och parabeln \(y=x^2\) då \(0\le x\le1\).</p>',
    r'<p>Bestäm exakt arean mellan linjen \(y=2x\) och parabeln \(y=x^2\) då \(0\le x\le2\).</p>',
    facit([(r'\(2x\ge x^2\) när \(0\le x\le2\)', r'A=\int_0^2(2x-x^2)\,dx'),
           ('Primitiv funktion och gränserna', r'\left[x^2-\frac{x^3}{3}\right]_0^2=4-\frac83=\frac43')],
          r'\(\dfrac43\)'),
    '<p>Avgör först vilken graf som ligger överst och integrera skillnaden.</p>', '4/3', I(2 * x - x**2, (x, 0, 2)))
k.spara('--skriv' in sys.argv)
