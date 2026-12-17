"""Byt tal i Ma3c-derivatakort som var dubbletter (lärarbeslut 2026-12-17, ”kör dina förslag” i
granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 1). Kortet behåller id, nivå och familj; text, facit,
ledtråd, alternativ och svar skrivs om och kontrolleras med sympy.

f′(x) = x(x − 2)² stod i fyra kort (2.377, 3.362, 3.69, 3.91) och f′(x) = (x − 2)² i tre (2.691, 2.718, 3.978);
två av vardera får nya derivator, så att teckenstudiet ger olika svar.

Användning: python -X utf8 tools/sprak/omskr/mato1_dubbletter_derivata.py [--skriv]
"""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dubbletthjalp import facit, arbete, andra, k

x, t, a = sp.symbols('x t a')


def tecken(fp, punkter):
    """Tecknet på f′ strax till vänster och höger om varje punkt."""
    return [(sp.sign(fp.subs(x, p - sp.Rational(1, 10))), sp.sign(fp.subs(x, p + sp.Rational(1, 10)))) for p in punkter]


# 2.253 (≈ 2.237)
a3 = sp.symbols('a')
assert sp.simplify(sp.diff(3 * x**(a3 + 3) / (a3 + 3), x) - 3 * x**(a3 + 2)) == 0
andra('2.253', r'<p>Låt \(a\) vara en konstant med \(a\neq-2\). Derivera för \(x\gt 0\).</p><p>\[f(x)=\frac{2x^{a+2}}{a+2}.\]</p><p>Förenkla svaret så långt som möjligt.</p>',
      t=r'<p>Låt \(a\) vara en konstant med \(a\neq-3\). Derivera för \(x\gt 0\).</p><p>\[f(x)=\frac{3x^{a+3}}{a+3}.\]</p><p>Förenkla svaret så långt som möjligt.</p>',
      s=facit([(r'Konstantfaktorn \(\tfrac{3}{a+3}\) följer med', r'f(x)=\frac{3}{a+3}\cdot x^{a+3}'),
               (r'Potensregeln: exponenten \(a+3\) blir faktor', r"f'(x)=\frac{3}{a+3}\cdot(a+3)x^{a+2}"),
               (r'Förkorta bort \(a+3\)', [r"f'(x)=3x^{a+2}", r'<p>Det går eftersom \(a\ne-3\).</p>'])],
              r'\(3x^{a+2}\)'),
      ledtrad=r'<p>Se \(\tfrac{3}{a+3}\) som en konstant faktor och använd potensregeln på \(x^{a+3}\).</p>',
      rättSvar='3x^(a+2)')

# 2.618 (= 2.384)
f = x**2 - 2 * x
assert (f.subs(x, 4) - f.subs(x, 1)) / 3 == 3
andra('2.618', r'<p>För funktionen \(f\) gäller att \(f(x)=x^2+1\). Bestäm den genomsnittliga förändringshastigheten från \(x=1\) till \(x=3\).</p>',
      t=r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-2x\). Bestäm den genomsnittliga förändringshastigheten från \(x=1\) till \(x=4\).</p>',
      s=facit([(r'Beräkna \(f(1)\) och \(f(4)\)', r'f(1)=1-2=-1,\qquad f(4)=16-8=8'),
               ('Dela ändringen i f med ändringen i x', r'\frac{8-(-1)}{4-1}=\frac93=3')], '3'),
      rättSvar=3)

# 2.281 (= 2.140)
fp = (x + 2) * (x - 4)
assert tecken(fp, [-2, 4]) == [(1, -1), (-1, 1)]
andra('2.281', r'<p>En funktion har derivatan</p><p>\[f^{\prime}(x)=(x+1)(x-3).\]</p><p>Bestäm var \(f\) är växande respektive avtagande och klassificera extrempunkterna.</p>',
      t=r'<p>En funktion har derivatan</p><p>\[f^{\prime}(x)=(x+2)(x-4).\]</p><p>Bestäm var \(f\) är växande respektive avtagande och klassificera extrempunkterna.</p>',
      s=arbete([r'Derivatan är noll för \(x=-2\) och \(x=4\).',
                r'Teckenstudium ger \(f^{\prime}&gt;0\) för \(x&lt;-2\),',
                r'\(f^{\prime}&lt;0\) för \(-2\lt x&lt;4\) och \(f^{\prime}&gt;0\) för \(x&gt;4\).',
                r'Alltså är \(f\) växande för \(x\le-2\) och \(x\ge4\) och avtagande för \(-2\le x\le4\). '
                r'Funktionen har en maximipunkt vid \(x=-2\) och en minimipunkt vid \(x=4\).']))

# 3.261 (= 2.155)
fp = x**2 * (x + 2)
assert tecken(fp, [-2, 0]) == [(-1, 1), (1, 1)]
andra('3.261', r'<p>En polynomfunktion \(f\) har derivatan</p><p>\[f^{\prime}(x)=x^2(x-3).\]</p><p>Bestäm vid vilka \(x\)-värden grafen har horisontell tangent och avgör om punkterna är extrempunkter eller terrasspunkter. Du behöver inte bestämma \(f(x)\).</p>',
      t=r'<p>En polynomfunktion \(f\) har derivatan</p><p>\[f^{\prime}(x)=x^2(x+2).\]</p><p>Bestäm vid vilka \(x\)-värden grafen har horisontell tangent och avgör om punkterna är extrempunkter eller terrasspunkter. Du behöver inte bestämma \(f(x)\).</p>',
      s=arbete([r'Derivatan är noll för \(x=-2\) och \(x=0\).',
                r'Faktorn \(x^2\) är positiv på båda sidor om 0.',
                r'Därför har derivatan samma tecken före och efter \(x=0\), så där finns en terrasspunkt.',
                r'Vid \(x=-2\) byter derivatan från negativ till positiv.',
                'Där finns därför en minimipunkt.'], ram=True))

# 3.105 (= 2.282 på nivå 3)
assert sorted(sp.solve(3 * x**2 - 6 * x - 9, x)) == [-1, 3]
andra('3.105', r'<p>För en funktion gäller</p><p>\[f^{\prime}(x)=3x^2-12x+9.\]</p><p>För vilka \(x\)-värden har grafen till \(f\) en horisontell tangent?</p>',
      t=r'<p>För en funktion gäller</p><p>\[f^{\prime}(x)=3x^2-6x-9.\]</p><p>För vilka \(x\)-värden har grafen till \(f\) en horisontell tangent?</p>',
      s=facit([(r"Horisontell tangent betyder \(f'(x)=0\)", r'3x^2-6x-9=0'),
               ('Dela med 3 och använd pq-formeln', [r'x^2-2x-3=0', r'x=1\pm\sqrt{1^2+3}=1\pm2'])],
              r'\(x=-1\) och \(x=3\)'),
      rättSvar=[-1, 3])

# 3.362 (= 2.377): f′(x) = (x − 1)(x + 2)²
fp = (x - 1) * (x + 2)**2
assert tecken(fp, [-2, 1]) == [(-1, -1), (-1, 1)]
andra('3.362', r'<p>För en funktion gäller</p><p>\[f^{\prime}(x)=x(x-2)^2.\]</p><p>Derivatan är noll vid \(x=0\) och \(x=2\). Vilken beskrivning är korrekt?</p>',
      t=r'<p>För en funktion gäller</p><p>\[f^{\prime}(x)=(x-1)(x+2)^2.\]</p><p>Derivatan är noll vid \(x=-2\) och \(x=1\). Vilken beskrivning är korrekt?</p>',
      s=facit([(r'\((x+2)^2\) är aldrig negativ',
                r'<p>Derivatans tecken bestäms av faktorn \(x-1\), utom i \(x=-2\) där den är 0.</p>'),
               (r"Teckentabell för \(f'(x)=(x-1)(x+2)^2\)",
                r'\begin{array}{c|ccccc}x &  & -2 &  & 1 & \\ \hline f'+"'"+r'(x) & - & 0 & - & 0 & +\\ f(x) & \searrow & \text{terrass} & \searrow & \text{min} & \nearrow\end{array}')],
              r'\(x=-2\) ger en terrasspunkt och \(x=1\) en minimipunkt.'),
      alternativ=[{"txt": r"\(x=-2\) ger en maximipunkt och \(x=1\) en minimipunkt.", "ratt": False,
                   "kommentar": r"f' är negativ på båda sidor om \(x=-2\), så där finns ingen extrempunkt."},
                  {"txt": r"\(x=-2\) ger en terrasspunkt och \(x=1\) en minimipunkt.", "ratt": True},
                  {"txt": r"\(x=-2\) ger en minimipunkt och \(x=1\) en terrasspunkt.", "ratt": False,
                   "kommentar": r"f' byter tecken vid \(x=1\), så där finns en extrempunkt."},
                  {"txt": r"Både \(x=-2\) och \(x=1\) ger minimipunkter.", "ratt": False,
                   "kommentar": r"Vid \(x=-2\) är f' negativ på båda sidor, så där finns ingen extrempunkt."}])

# 3.91 (= 3.69): f′(x) = −x(x + 3)²
fp = -x * (x + 3)**2
assert tecken(fp, [-3, 0]) == [(1, 1), (1, -1)]
andra('3.91', r'<p>För en funktion gäller \(f^{\prime}(x)=x(x-2)^2\).</p><p>Bestäm var funktionen har extrempunkt respektive terrasspunkt och motivera med derivatans tecken.</p>',
      t=r'<p>För en funktion gäller \(f^{\prime}(x)=-x(x+3)^2\).</p><p>Bestäm var funktionen har extrempunkt respektive terrasspunkt och motivera med derivatans tecken.</p>',
      s=arbete([r'Derivatan är noll vid \(-3\) och \(0\).',
                r'Faktorn \((x+3)^2\) är aldrig negativ, så tecknet bestäms av \(-x\).',
                r'Vid \(-3\) är derivatan positiv på båda sidor och byter inte tecken; där finns en terrasspunkt.',
                r'Vid 0 byter tecknet från positivt till negativt, alltså finns en maximipunkt.']))

# 3.978 och 2.718 (= 2.691): f′(x) = −(x + 1)² och (x + 3)²
TERRASS_ALT = lambda tecken_ord: [  # noqa: E731
    {"txt": "En terrasspunkt", "ratt": True},
    {"txt": "En maximipunkt", "ratt": False, "kommentar": f"Derivatan är {tecken_ord} på båda sidor, så den går inte från + till −."},
    {"txt": "En minimipunkt", "ratt": False, "kommentar": f"Derivatan är {tecken_ord} på båda sidor, så den går inte från − till +."}]
assert tecken(-(x + 1)**2, [-1]) == [(-1, -1)]
andra('3.978', r"<p>För en funktion \(f\) gäller \(f'(x)=(x-2)^2\). Vilken sorts punkt har grafen där \(x=2\)?</p>",
      t=r"<p>För en funktion \(f\) gäller \(f'(x)=-(x+1)^2\). Vilken sorts punkt har grafen där \(x=-1\)?</p>",
      s=facit([('En kvadrat är aldrig negativ, så minus en kvadrat är aldrig positiv',
                r"\begin{array}{c|ccc}x &  & -1 & \\ \hline f'(x) & - & 0 & -\\ f(x) & \searrow & \text{terrass} & \searrow\end{array}"),
               (r'Inget teckenbyte vid \(x=-1\)', '<p>Funktionen avtar på båda sidor, så punkten är en terrasspunkt.</p>')],
              'En terrasspunkt'),
      alternativ=TERRASS_ALT('negativ'))
q = k.kopia('2.718')
assert tecken((x + 3)**2, [-3]) == [(1, 1)]
alt = q['alternativ']
for d in alt:
    if 'kommentar' in d:
        d['kommentar'] = d['kommentar'].replace('höger om 2', 'höger om −3').replace('vänster om 2', 'vänster om −3').replace(r"\(f'(2)=0\)", r"\(f'(-3)=0\)")
andra('2.718', r"<p>Funktionen \(f\) har derivatan \(f'(x)=(x-2)^2\). Vilket påstående är korrekt om \(x=2\)?</p>",
      t=r"<p>Funktionen \(f\) har derivatan \(f'(x)=(x+3)^2\). Vilket påstående är korrekt om \(x=-3\)?</p>",
      s=facit([(r'\((x+3)^2\) är aldrig negativ',
                r"\begin{array}{c|ccc}x &  & -3 & \\ \hline f'(x) & + & 0 & +\\ f(x) & \nearrow & \text{terrass} & \nearrow\end{array}"),
               ('Horisontell tangent utan teckenbyte', '<p>Funktionen fortsätter att växa genom punkten.</p>')],
              'Där finns en terrasspunkt men ingen extrempunkt.'),
      alternativ=alt)

# 2.590 (= 2.138)
s_ = t**3 - 4 * t**2 + 10 * t
assert sp.diff(s_, t).subs(t, 3) == 13
andra('2.590', r'<p>Läget för en partikel är \(s(t)=t^3-6t^2+15t\) meter efter \(t\) sekunder. Bestäm hastigheten vid \(t=2\) s.</p>',
      t=r'<p>Läget för en partikel är \(s(t)=t^3-4t^2+10t\) meter efter \(t\) sekunder. Bestäm hastigheten vid \(t=3\) s.</p>',
      s=facit([('Derivera läget term för term', r'v(t)=3t^2-8t+10'),
               (r'Sätt in \(t=3\)', r'27-24+10=13\ \text{m/s}')], '13 m/s'),
      ledtrad=r'<p>Derivera lägesfunktionen och sätt sedan in \(t=3\).</p>',
      rättSvar=13)

# 2.328 (≈ 2.313, samma familj x³ − 3ax): nu x⁴ − 2ax²
fa = x**4 - 2 * a * x**2
assert sp.factor(sp.diff(fa, x)) == 4 * x * (x**2 - a)
andra('2.328', r'<p>Hur förändras antalet extrempunkter på grafen till \(f_a(x)=x^3-3ax\) när parametern \(a\) passerar 0? Undersök.</p>',
      t=r'<p>Hur förändras antalet extrempunkter på grafen till \(f_a(x)=x^4-2ax^2\) när parametern \(a\) passerar 0? Undersök.</p>',
      s=arbete([r'Derivatan är \(4x^3-4ax=4x(x^2-a)\).',
                r'För \(a&gt;0\) är derivatan noll i \(x=0\) och \(x=\pm\sqrt a\). Tecknet byter i alla tre, så grafen har '
                r'tre extrempunkter: minimipunkter i \(x=\pm\sqrt a\) och en maximipunkt i \(x=0\).',
                r'För \(a\le0\) är \(x^2-a&gt;0\) när \(x\ne0\), så derivatan är noll bara i \(x=0\) och byter där från '
                r'negativ till positiv. Grafen har en enda extrempunkt, en minimipunkt.',
                r'När \(a\) passerar 0 från negativa till positiva värden ökar alltså antalet extrempunkter från en till tre.'],
               ram=True),
      ledtrad=r'<p>Faktorisera derivatan \(4x^3-4ax\) och undersök när \(x^2-a=0\) har lösningar.</p>')

# 3.517 (≈ 3.44): volymen 1000 cm³ i stället för 500 cm³
r = (1000 / sp.pi)**sp.Rational(1, 3)
assert abs(float(r) - 6.83) < 0.005
q = k.kopia('3.517')
if '500' in q['t']:
    q['t'] = q['t'].replace(r'\(500\text{ cm}^3\)', r'\(1000\text{ cm}^3\)')
    q['s'] = ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
              r'<li><p>Volymvillkoret ger</p><p>\[\pi r^2h=1000\Rightarrow h=\frac{1000}{\pi r^2}.\]</p></li>'
              r'<li><p>Ytan utan lock är</p><p>\[A(r)=\pi r^2+2\pi rh=\pi r^2+\frac{2000}{r}.\]</p>'
              r'<p>\[A^{\prime}(r)=2\pi r-\frac{2000}{r^2}=0\Rightarrow r^3=\frac{1000}{\pi}.\]</p></li>'
              r'<li><p>Alltså \(r\approx6{,}83\) cm.</p></li>'
              r'<li><p>Då blir \(h=1000/(\pi r^2)\approx6{,}83\) cm.</p></li></ol>'
              r'<p class="facit-svar"><strong>Svar:</strong> ungefär \(\boxed{r=h=6{,}83\text{ cm}}\).</p></div>')
    k.byt(q)

k.spara('--skriv' in sys.argv)
