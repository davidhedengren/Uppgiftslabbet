"""Byt tal i Ma3c-algebra- och derivatakort som var dubbletter (lärarbeslut 2026-12-17, ”kör dina förslag” i
granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 1). Kortet behåller id, nivå och familj; text, facit,
ledtråd och svar skrivs om, och svaren kontrolleras med sympy.

Användning: python -X utf8 tools/sprak/omskr/mato1_dubbletter_algebra.py [--skriv]
"""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kortbyte import Kortbyte

x, h = sp.symbols('x h')
k = Kortbyte('mato1')


def facit(steg, svar):
    def li(r, m):
        mm = m if isinstance(m, (list, tuple)) else [m]
        return (f'<li><p class="facit-rubrik">{r}</p>'
                + ''.join(f'<div class="facit-matte">\\[{z}\\]</div>' if not z.startswith('<') else z for z in mm)
                + '</li>')
    return (f'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
            f'{"".join(li(r, m) for r, m in steg)}</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


def andra(uid, gammal_t, **falt):
    q = k.kopia(uid)
    if q['t'] == falt['t']:
        return
    assert q['t'] == gammal_t, uid
    delar = falt.pop('delar', None)
    q.update(falt)
    if delar:
        for d in q['spelDelar']:
            d.update(delar[d['etikett']])
    k.byt(q)


# 1.282 (samma som 1.06: 6x³ − 24x)
assert sp.factor(3 * x**3 - 27 * x) == 3 * x * (x - 3) * (x + 3)
andra('1.282', r'<p>Faktorisera så långt som möjligt:</p><p>\[6x^3-24x.\]</p>',
      t=r'<p>Faktorisera så långt som möjligt:</p><p>\[3x^3-27x.\]</p>',
      s=facit([(r'Både \(3x^3\) och \(27x\) är delbara med \(3x\)', r'3x^3-27x=3x(x^2-9)'),
               (r'\(x^2-9\) är en differens av två kvadrater', r'x^2-9=(x-3)(x+3)'),
               ('Sätt ihop faktorerna', r'3x^3-27x=3x(x-3)(x+3)')], r'\(3x(x-3)(x+3)\)'),
      rättSvar='3x(x-3)(x+3)')

# 1.287 (samma som 1.102: (x² − 16)/(x − 4))
assert sp.cancel((x**2 - 25) / (x + 5)) == x - 5
andra('1.287', r'<p>Förkorta uttrycket:</p><p>\[\frac{x^2-16}{x-4}.\]</p><p>Ange för vilka \(x\) uttrycket inte är definierat.</p>',
      t=r'<p>Förkorta uttrycket:</p><p>\[\frac{x^2-25}{x+5}.\]</p><p>Ange för vilka \(x\) uttrycket inte är definierat.</p>',
      s=facit([('Börja med nämnaren: när är den noll?', r'x+5=0\quad\Leftrightarrow\quad x=-5'),
               (r'Skriv \(25\) som \(5^2\) och använd konjugatregeln', r'x^2-25=(x+5)(x-5)'),
               (r'Förkorta med \((x+5)\)', r'\frac{(x+5)(x-5)}{x+5}=x-5')], r'\(x-5\), där \(x\ne-5\).'),
      rättSvar=['x-5', [-5]])

# 1.533 (samma som 1.68: (x + 1)/(x − 1) = 2)
assert sp.solve(sp.Eq((x + 2) / (x - 2), 3), x) == [4]
andra('1.533', r'<p>Lös ekvationen \(\frac{x+1}{x-1}=2\).</p>',
      t=r'<p>Lös ekvationen \(\frac{x+2}{x-2}=3\).</p>',
      s=facit([('Notera det förbjudna värdet', r'x\ne2'), ('Multiplicera bort nämnaren', r'x+2=3(x-2)=3x-6'),
               (r'Samla \(x\) i ett led', r'8=2x\quad\Rightarrow\quad x=4')], '4'),
      ledtrad=r'<p>Multiplicera båda leden med \(x-2\) och samla \(x\)-termerna i ett led.</p>',
      rättSvar=4)

# 1.98 (samma uttryck som 1.23: (x² − 9)/(x − 3))
assert sp.cancel((x**2 - 4) / (x + 2)) == x - 2 and (5**2 - 4) / (5 + 2) == 3
R = r'<p>Det rationella uttrycket \[R(x)=\frac{x^2-4}{x+2}\] kan förenklas.</p>'
fa = facit([('Faktorisera täljaren: en differens av två kvadrater', r'x^2-4=(x-2)(x+2)'),
            (r'Förkorta med \((x+2)\), tillåtet när \(x\ne-2\)', r'R(x)=\frac{(x-2)(x+2)}{x+2}=x-2')], r'\(R(x)=x-2\)')
fb = facit([('Uteslut det x som gör nämnaren noll',
             [r'x+2=0\quad\Leftrightarrow\quad x=-2', '<p>x får vara alla andra reella tal.</p>'])], r'\(x\ne -2\)')
fc = facit([(r'Sätt in \(x=5\) i den förenklade formen', r'R(5)=5-2=3'),
            ('Samma värde fås ur originalet', r'R(5)=\frac{25-4}{5+2}=\frac{21}{7}=3')], '3')
helt = ('<div class="facit-v2 facit-stegvis">' + ''.join(f'<p><strong>{e})</strong></p>{f}' for e, f in
                                                       (('a', fa), ('b', fb), ('c', fc))) + '</div>')
andra('1.98', r'<p>Det rationella uttrycket \[R(x)=\frac{x^2-9}{x-3}\] kan förenklas.</p><p>a) Förenkla uttrycket.<br>b) Ange definitionsmängden.<br>c) Beräkna \(R(5)\).</p>',
      t=R + r'<p>a) Förenkla uttrycket.<br>b) Ange definitionsmängden.<br>c) Beräkna \(R(5)\).</p>',
      s=helt, rättSvar=['x-2', 'x≠-2', 3],
      ledtrad=r'<p>a) Faktorisera täljaren med konjugatregeln och förkorta. b) Vilket \(x\) gör nämnaren \(x+2\) lika med noll? c) Sätt in \(x=5\).</p>',
      delar={'a': {'t': R + '<div class="spel-en-del">Förenkla uttrycket.</div>', 's': fa,
                   'ledtrad': r'<p>Faktorisera täljaren \(x^2-4\) med konjugatregeln och förkorta sedan med \(x+2\).</p>'},
             'b': {'t': R + '<div class="spel-en-del">Ange definitionsmängden.</div>', 's': fb,
                   'ledtrad': r'<p>Uttrycket är inte definierat där nämnaren \(x+2\) är noll. Det gäller även efter förkortningen.</p>'},
             'c': {'t': R + r'<div class="spel-en-del">Beräkna \(R(5)\).</div>', 's': fc,
                   'ledtrad': r'<p>Sätt in \(x=5\) i \(R(x)\). Nämnaren blir inte noll, så värdet går att räkna ut direkt.</p>'}})

# 1.564 (samma som 1.476: (x − 2)(x + 2) = 0)
andra('1.564', r'<p>Ekvationen \((x-2)(x+2)=0\) har en positiv och en negativ lösning. Vilken är den positiva?</p>',
      t=r'<p>Ekvationen \((x-3)(x+4)=0\) har en positiv och en negativ lösning. Vilken är den positiva?</p>',
      s=facit([('En produkt är noll om en faktor är noll', r'x-3=0\Rightarrow x=3,\qquad x+4=0\Rightarrow x=-4'),
               ('Välj det positiva', '<p>3 är positivt.</p>')], '3'),
      rättSvar=3)

# 1.18 (samma som 1.135 på nivå 4)
uttr = (x**2 - 9) / (x**2 - x - 6) / ((x + 3) / (x - 2))
assert sp.simplify(uttr - (x - 2) / (x + 2)) == 0
andra('1.18', r'<p>Förenkla uttrycket så långt som möjligt:</p><p>\[\frac{x^2-4}{x^2-x-2}\div\frac{x+2}{x-1}.\]</p><p>Ange för vilka \(x\) uttrycket inte är definierat.</p>',
      t=r'<p>Förenkla uttrycket så långt som möjligt:</p><p>\[\frac{x^2-9}{x^2-x-6}\div\frac{x+3}{x-2}.\]</p><p>Ange för vilka \(x\) uttrycket inte är definierat.</p>',
      s=facit([('Faktorisera täljare och nämnare i första bråket', [r'x^2-9=(x-3)(x+3)', r'x^2-x-6=(x-3)(x+2)']),
               ('Division med ett bråk = multiplikation med det omvända bråket',
                r'\frac{(x-3)(x+3)}{(x-3)(x+2)}\cdot\frac{x-2}{x+3}'),
               (r'Stryk \((x-3)\) och \((x+3)\)', r'\frac{x-2}{x+2}'),
               ('Uttrycket är inte definierat där någon nämnare i originalet är noll',
                [r'(x-3)(x+2)\ne0\ \Rightarrow\ x\ne3,\ x\ne-2', r'x-2\ne0\ \Rightarrow\ x\ne2']),
               (r'Man får inte dela med noll: \(\tfrac{x+3}{x-2}\ne0\)', r'x+3\ne0\quad\Rightarrow\quad x\ne-3')],
              r'\(\dfrac{x-2}{x+2}\), där \(x\ne-3,\ -2,\ 2,\ 3\)'),
      rättSvar=['(x-2)/(x+2)', [-3, -2, 2, 3]])

# 1.56 (samma som 1.128 på nivå 4)
assert sorted(sp.solve(x**3 - 2 * x**2 - 16 * x + 32, x)) == [-4, 2, 4]
andra('1.56', r'<p>Lös polynomekvationen</p><p>\[x^{3} - 4 x^{2} - 9 x + 36=0.\]</p>',
      t=r'<p>Lös polynomekvationen</p><p>\[x^{3} - 2 x^{2} - 16 x + 32=0.\]</p>',
      s=facit([(r'Gruppera: de två första termerna har \(x^2\), de två sista har \(-16\)',
                r'x^3-2x^2-16x+32=x^2(x-2)-16(x-2)'),
               (r'Bryt ut den gemensamma parentesen \((x-2)\)', r'(x-2)(x^2-16)=0'),
               (r'\(x^2-16\) är en differens av kvadrater', r'(x-2)(x-4)(x+4)=0'),
               ('Nollproduktmetoden: en produkt är noll när någon faktor är noll', r'x=2,\quad x=4,\quad x=-4')],
              r'\(x=-4,\ 2,\ 4\)'),
      rättSvar=[-4, 2, 4])

# 2.109 (samma som 2.408 på nivå 2)
andra('2.109', r'<p>Derivera \(f(x)=4^{x}\).</p>',
      t=r'<p>Derivera \(f(x)=5^{x}\).</p>',
      s=facit([(r'Derivatan av \(a^x\): \((a^x)'+"'"+r'=a^x\ln a\)', '<p>Regeln finns i formelsamlingen.</p>'),
               (r'Med \(a=5\)', r"f'(x)=5^x\ln5")], r'\(5^x\ln5\)'),
      rättSvar='5^xln5')

# 2.817 (samma som 2.806: f′(2) för 1/x)
assert sp.limit(((2 / (2 + h)) - 1) / h, h, 0) == sp.Rational(-1, 2)
andra('2.817', r'<p>Bestäm \(f'+"'"+r'(2)\) för \(f(x)=\dfrac1x\) med hjälp av derivatans definition.</p>',
      t=r'<p>Bestäm \(f'+"'"+r'(2)\) för \(f(x)=\dfrac2x\) med hjälp av derivatans definition.</p>',
      s=facit([('Gör täljaren liknämnig', r'\frac2{2+h}-\frac22=\frac{2-(2+h)}{2+h}=\frac{-h}{2+h}'),
               ('Dela med h och låt h gå mot 0', r"f'(2)=\lim_{h\to0}\frac{-1}{2+h}=-\frac12"),
               (r"Kontroll med deriveringsregeln \(f'(x)=-\tfrac2{x^2}\)", r"f'(2)=-\frac24=-\frac12")],
              r"\(f'(2)=-\tfrac12=-0{,}5\)"),
      rättSvar=-0.5)

# 2.707 (samma som 2.427: e^x − x)
assert sp.solve(sp.diff(sp.exp(x) - sp.E * x, x), x) == [1]
andra('2.707', r'<p>För funktionen \(f\) gäller att \(f(x)=e^x-x\). Vid vilket \(x\)-värde är tangenten horisontell?</p>',
      t=r'<p>För funktionen \(f\) gäller att \(f(x)=e^x-ex\). Vid vilket \(x\)-värde är tangenten horisontell?</p>',
      s=facit([('Derivatan ska vara 0', r'e^x-e=0\quad\Rightarrow\quad e^x=e'),
               (r'\(e^x=e\) bara när \(x=1\)', r'x=1')], '1'),
      ledtrad=r'<p>Horisontell tangent betyder att derivatan är 0. Talet \(e\) framför \(x\) är en konstant.</p>',
      rättSvar=1)

k.spara('--skriv' in sys.argv)
