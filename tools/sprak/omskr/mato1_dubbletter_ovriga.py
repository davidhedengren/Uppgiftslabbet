"""Byt tal eller fråga i de återstående Ma3c-dubbletterna utan figur (lärarbeslut 2026-12-17, ”kör dina förslag”
i granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 1). Svaren kontrolleras med sympy.

I grupper med tre likadana kort ändras två, så att inget par blir kvar. NP-kortet 2.568 får nya tal och källan
”Variant av NP …”; 3.210 står kvar som originalet.

Användning: python -X utf8 tools/sprak/omskr/mato1_dubbletter_ovriga.py [--skriv]
"""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dubbletthjalp import facit, arbete, andra, k

x, y, t = sp.symbols('x y t')

# 2.417 (= 2.206 och 2.350): x⁴ − 8x²
fp = sp.diff(x**4 - 8 * x**2, x)
assert sp.factor(fp) == 4 * x * (x - 2) * (x + 2)
andra('2.417', r'<p>För funktionen \(f(x)=x^4-4x^2\):</p><p>a) Bestäm derivatans nollställen.<br>b) Avgör vilka som ger maximi- respektive minimipunkt.</p>',
      t=r'<p>För funktionen \(f(x)=x^4-8x^2\):</p><p>a) Bestäm derivatans nollställen.<br>b) Avgör vilka som ger maximi- respektive minimipunkt.</p>',
      s=arbete([r'\(f^{\prime}(x)=4x^3-16x=4x(x^2-4)=4x(x-2)(x+2)\), så nollställena är \(x=-2\), \(x=0\) och \(x=2\).',
                r'Teckenstudium: derivatan går från negativ till positiv vid \(x=\pm2\) och från positiv till negativ vid '
                r'\(x=0\). Alltså finns minimipunkter vid \(x=\pm2\) och en maximipunkt vid \(x=0\).']))

# 3.1068 (≈ 3.1069)
andra('3.1068', r'<p>För en funktion \(f\) gäller att \(\int_0^2 f(x)\,dx=18\) och \(\int_2^5 f(x)\,dx=9\). Bestäm \(\int_0^5 f(x)\,dx\).</p>',
      t=r'<p>För en funktion \(f\) gäller att \(\int_0^3 f(x)\,dx=10\) och \(\int_3^7 f(x)\,dx=6\). Bestäm \(\int_0^7 f(x)\,dx\).</p>',
      s=facit([(r'Additivitet: \(\int_a^b f\,dx+\int_b^c f\,dx=\int_a^c f\,dx\)', r'\int_0^7f\,dx=10+6=16')], '16'),
      ledtrad='<p>Dela upp integralen vid x=3 och använd additiviteten.</p>', rättSvar=16)

# 1.118 och 3.39 (= 1.157): tre kort med (x² − 9)/(x − 3)
assert sp.limit((x**2 - 16) / (x - 4), x, 4) == 8 and sp.limit((x**2 - 4) / (x + 2), x, -2) == -4
andra('1.118', r'<p>Funktionen \(f(x)=\frac{x^2-9}{x-3}\) är inte definierad för \(x=3\). Hur ska \(f(3)\) definieras för att funktionen ska bli kontinuerlig?</p>',
      t=r'<p>Funktionen \(f(x)=\frac{x^2-16}{x-4}\) är inte definierad för \(x=4\). Hur ska \(f(4)\) definieras för att funktionen ska bli kontinuerlig?</p>',
      s=arbete([r'För \(x\neq4\) gäller \(f(x)=\frac{(x-4)(x+4)}{x-4}=x+4\).', r'Gränsvärdet när \(x\to4\) är 8.',
                r'Sätt därför \(f(4)=8\).'], ram=True),
      ledtrad=r'<p>Faktorisera \(x^2-16\) och förkorta. Vilket värde närmar sig uttrycket när \(x\) går mot 4?</p>')
andra('3.39', r'<p>För funktionen \(f\) gäller att</p><p>\[f(x)=\begin{cases}\dfrac{x^2-9}{x-3},&x\ne3\\a,&x=3.\end{cases}\]</p><p>Bestäm \(a\) så att \(f\) är kontinuerlig vid \(x=3\).</p>',
      t=r'<p>För funktionen \(f\) gäller att</p><p>\[f(x)=\begin{cases}\dfrac{x^2-4}{x+2},&x\ne-2\\a,&x=-2.\end{cases}\]</p><p>Bestäm \(a\) så att \(f\) är kontinuerlig vid \(x=-2\).</p>',
      s=facit([('Konjugatregeln och förkortning', r'\frac{(x-2)(x+2)}{x+2}=x-2\qquad(x\ne-2)'),
               ('Värdet som grafen närmar sig', r'\lim_{x\to-2}(x-2)=-4'),
               ('Hålet fylls med samma värde', r'a=-4')], r'\(-4\)'),
      ledtrad=r'<p>Förenkla uttrycket för \(x\ne-2\) och bestäm vilket värde funktionen närmar sig.</p>', rättSvar=-4)

# 1.260 och 1.278 (= 1.133): x² + 1 och ax − 1 vid x = 2
assert sp.solve(sp.Eq(3**2 + 1, 3 * y - 2), y) == [4] and sp.solve(sp.Eq(2**2 - 3, 2 * y + 5), y) == [-2]
andra('1.260', r'<p>För funktionen \(f\) gäller att</p><p>\[f(x)=\begin{cases}x^2+1,&x\le2,\\ ax-1,&x&gt;2.\end{cases}\]</p><p>Bestäm \(a\) så att funktionen blir kontinuerlig vid \(x=2\). Kontrollera svaret genom att sätta in \(x=2\) i båda uttrycken.</p>',
      t=r'<p>För funktionen \(f\) gäller att</p><p>\[f(x)=\begin{cases}x^2+1,&x\le3,\\ ax-2,&x&gt;3.\end{cases}\]</p><p>Bestäm \(a\) så att funktionen blir kontinuerlig vid \(x=3\). Kontrollera svaret genom att sätta in \(x=3\) i båda uttrycken.</p>',
      s=facit([(r'Vänsterdelen ger funktionsvärdet i \(x=3\)', r'f(3)=3^2+1=10'),
               (r'Högerdelen närmar sig \(3a-2\)', r'3a-2=10\quad\Rightarrow\quad a=4'),
               (r'Kontroll: båda delarna ger 10 i \(x=3\)', r'4\cdot3-2=10=3^2+1')], r'\(a=4\)'),
      ledtrad=r'<p>Sätt in \(x=3\) i \(x^2+1\). Vilket \(a\) gör att \(ax-2\) ger samma värde?</p>', rättSvar=4)
andra('1.278', r'<p>För funktionen \(f\) gäller att</p><p>\[f(x)=\begin{cases}x^2+1,&x\le2\\ ax-1,&x&gt;2.\end{cases}\]</p><p>Bestäm \(a\) så att funktionen är kontinuerlig vid \(x=2\).</p>',
      t=r'<p>För funktionen \(f\) gäller att</p><p>\[f(x)=\begin{cases}x^2-3,&x\le2\\ ax+5,&x&gt;2.\end{cases}\]</p><p>Bestäm \(a\) så att funktionen är kontinuerlig vid \(x=2\).</p>',
      s=arbete([r'Vänstervärdet är \(f(2)=2^2-3=1\).',
                r'För kontinuitet måste högergränsvärdet också vara 1: \(2a+5=1\), alltså \(a=-2\).']),
      ledtrad=r'<p>Den högra delen ska närma sig \(f(2)=2^2-3\) när \(x\) går mot 2. Lös ut \(a\).</p>')

# 1.1452 (≈ 1.1616): ny situation och nya tal
assert sp.solve(sp.Eq(sp.Rational(1, 2) * 8**2, 8 * 8 + y), y) == [-32]
andra('1.1452', r'<p>En bil startar från stillastående. Sträckan efter \(t\) sekunder är \(s(t)=t^2\) meter när \(0\le t\le4\) och \(s(t)=8t+b\) meter när \(t\gt4\).</p><p>Eftersom bilen inte kan hoppa från en plats till en annan är \(s\) kontinuerlig. Bestäm \(b\).</p>',
      t=r'<p>En cyklist startar från stillastående. Sträckan efter \(t\) sekunder är \(s(t)=0{,}5t^2\) meter när \(0\le t\le8\) och \(s(t)=8t+b\) meter när \(t\gt8\).</p><p>Eftersom cyklisten inte kan hoppa från en plats till en annan är \(s\) kontinuerlig. Bestäm \(b\).</p>',
      s=facit([('Sträckan får inte hoppa, så funktionen är kontinuerlig vid t = 8', r's(8)=0{,}5\cdot8^2=32'),
               (r'Den andra formeln ska ge 32 m när \(t=8\)', r'\begin{aligned}&8\cdot8+b&=32\\&b&=-32\end{aligned}')],
              r'\(b=-32\)'),
      ledtrad='<p>Hur långt har cyklisten kört efter 8 s enligt den första formeln? Den andra formeln ska ge samma sträcka.</p>',
      rättSvar=-32)

# 1.560 (≈ 1.471): termerna inte i fallande ordning
andra('1.560', r'<p>Bestäm graden av polynomet \(P(x)=4x^2-2x+5\).</p>',
      t=r'<p>Bestäm graden av polynomet \(P(x)=5+3x-x^4\).</p>',
      s=facit([('Graden är den högsta exponenten på x',
                r'<p>I \(5+3x-x^4\) är exponenterna 0, 1 och 4. Termerna behöver inte stå i fallande ordning.</p>'),
               ('Högsta exponenten', r'\text{grad }4')], '4'),
      rättSvar=4)

# 3.997 (≈ 3.864)
F = sp.integrate(12 * x**3, x) - 1
assert F.subs(x, 0) == -1 and F.subs(x, 1) == 2
andra('3.997', r'<p>Funktionen \(F\) är en primitiv funktion till \(f(x)=9x^2\) och \(F(0)=1\). Bestäm \(F(1)\).</p>',
      t=r'<p>Funktionen \(F\) är en primitiv funktion till \(f(x)=12x^3\) och \(F(0)=-1\). Bestäm \(F(1)\).</p>',
      s=facit([(r'Primitiv funktion till \(x^n\): \(\dfrac{x^{n+1}}{n+1}\) på \(12x^3\)', r'F(x)=3x^4+C'),
               (r'\(F(0)=-1\) ger C', r'C=-1'), (r'Sätt in \(x=1\)', r'F(1)=3-1=2')], '2'),
      rättSvar=2)

# 1.159 (≈ 1.213): produkten i stället för summan
H = 2 * x * (36 / x) / (x + 36 / x)
assert sp.simplify(H - 72 * x / (x**2 + 36)) == 0
andra('1.159', r'<p>För två positiva tal \(x\) och \(y\) definieras storheten</p><p>\[H=\frac{2xy}{x+y}.\]</p><p>Talen har summan 12. Skriv \(H\) som en funktion av \(x\) och ange vilka värden på \(x\) som är möjliga i sammanhanget.</p>',
      t=r'<p>För två positiva tal \(x\) och \(y\) definieras storheten</p><p>\[H=\frac{2xy}{x+y}.\]</p><p>Talen har produkten 36. Skriv \(H\) som en funktion av \(x\) och ange vilka värden på \(x\) som är möjliga i sammanhanget.</p>',
      s=arbete([r'Produkten 36 ger \(y=\dfrac{36}{x}\). Då är täljaren \(2xy=72\).',
                r'Insättning ger \(H(x)=\dfrac{72}{x+\frac{36}{x}}\). Förläng med \(x\): \(H(x)=\dfrac{72x}{x^2+36}\).',
                r'Nämnaren \(x^2+36\) blir aldrig noll, men i sammanhanget ska båda talen vara positiva. '
                r'Eftersom \(y=36/x\) är positivt när \(x\) är det, är alla \(x&gt;0\) möjliga.'], ram=True),
      ledtrad=r'<p>Uttryck \(y\) med hjälp av \(x\) och sätt in i formeln. Förläng sedan dubbelbråket med \(x\).</p>')

# 2.568 (= 3.210, samma NP-uppgift): nya tal
g = x**2 + 6 * x
tang = sp.diff(g, x).subs(x, 3) * (x - 3) + g.subs(x, 3)
assert sp.expand(tang) == 12 * x - 9 and sp.solve(tang, x) == [sp.Rational(3, 4)]
q = k.kopia('2.568')
if q.get('kalla') == 'NP Ma3c ht 2012, uppgift 13b':
    q['kalla'] = 'Variant av NP Ma3c ht 2012, uppgift 13b'
    k.byt(q)
andra('2.568', r'<p>För funktionen \(g\) gäller att</p><p>\[g(x)=x^2+8x.\]</p><p>Tangenten till grafen dras i den punkt där \(x=6\). Bestäm koordinaterna för tangentens skärningspunkt med \(x\)-axeln.</p>',
      t=r'<p>För funktionen \(g\) gäller att</p><p>\[g(x)=x^2+6x.\]</p><p>Tangenten till grafen dras i den punkt där \(x=3\). Bestäm koordinaterna för tangentens skärningspunkt med \(x\)-axeln.</p>',
      s=('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
         r"<li><p>\[g'(x)=2x+6\Rightarrow g'(3)=12.\]</p></li>"
         r'<li><p>Punkten på grafen är \((3,27)\).</p></li>'
         r'<li><p>Tangenten:</p><p>\[y-27=12(x-3)\Rightarrow y=12x-9.\]</p></li>'
         r'<li><p>På \(x\)-axeln är \(y=0\), så \(x=9/12=0{,}75\).</p></li></ol>'
         r'<p class="facit-svar"><strong>Skärningspunkten är \((0{,}75;\ 0)\).</strong></p></div>'))

k.spara('--skriv' in sys.argv)
