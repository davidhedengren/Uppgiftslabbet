"""Kvalitetslyftet omgång 52: kort med samma tal och samma svar som ett annat kort får egna tal.

    python -X utf8 tools/dubbletter-tal-2026-12-23.py [--skriv]

Varje rad i ANDRA är (kurs, id, frågetext, facitsteg, svarsrad, ledtråd, fält). None = behåll.
Ett facitsteg är (rubrik, del, ...), där en del som börjar med \\[ blir en formelrad och annan text ett stycke.
Skriptet går att köra om: facit, text och fält skrivs med samma innehåll.
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def facit(steg, svar):
    ut = []
    for rubrik, *delar in steg:
        ut.append('<li><p class="facit-rubrik">' + rubrik + '</p>' + ''.join(
            '<div class="facit-matte">' + d + '</div>' if d.startswith(r'\[')
            else d if d.startswith('<') else '<p>' + d + '</p>' for d in delar) + '</li>')
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(ut)
            + '</ol><p class="facit-svar"><strong>Svar:</strong> ' + svar + '</p></div>')


HUVUD = r'Integralkalkylens huvudsats: \(\int_a^b f(x)\,dx=F(b)-F(a)\)'
GRAD = r'0^\circ\le x\lt360^\circ'


def fig1517():
    """Graferna till y = sin x och y = cos 2x för −180° … 180° med skärningspunkterna markerade."""
    from math import cos, radians, sin
    X = lambda v: 48 + (v + 180) * 302 / 360  # noqa: E731
    Y = lambda y: 142 - 54 * y  # noqa: E731
    tal = lambda n: str(n).replace('-', '−')  # noqa: E731
    d = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 276" role="img" aria-label="Graferna till y = sin x och y = cos 2x mellan −180° och 180°. '
         'De möts för x = −90°, 30° och 150°." style="width:100%;max-width:380px;height:auto"><rect x="1" y="1" width="378" height="274" rx="10" fill="#fff" stroke="#E4E3E6"/>']
    for v in range(-180, 181, 30):
        d.append(f'<line x1="{X(v):.1f}" y1="34" x2="{X(v):.1f}" y2="250" stroke="#E4E3E6"/>')
        if v % 60 == 0:
            d.append(f'<text x="{X(v):.1f}" y="267" text-anchor="middle" font-size="12" fill="#6B6670">{tal(v)}</text>')
    for y in range(-2, 3):
        d.append(f'<line x1="48" y1="{Y(y):.1f}" x2="350" y2="{Y(y):.1f}" stroke="#E4E3E6"/>'
                 f'<text x="41" y="{Y(y) + 4:.1f}" text-anchor="end" font-size="12" fill="#6B6670">{tal(y)}</text>')
    d.append('<line x1="48" y1="142.0" x2="350" y2="142.0" stroke="#2B2527" stroke-width="1.5"/><line x1="199.0" y1="34" x2="199.0" y2="250" stroke="#2B2527" stroke-width="1.5"/>'
             '<text x="360" y="146.0" text-anchor="middle" font-size="13" font-style="italic" fill="#2B2527">x</text><text x="199.0" y="22" text-anchor="middle" font-size="13" font-style="italic" fill="#2B2527">y</text>')
    for f, farg in ((lambda v: sin(radians(v)), '#C74440'), (lambda v: cos(radians(2 * v)), '#2D70B3')):
        d.append('<path d="M ' + ' '.join(f'{X(v):.1f} {Y(f(v)):.1f}' for v in range(-180, 181, 3)) + f'" fill="none" stroke="{farg}" stroke-width="2.5"/>')
    for v in (-90, 30, 150):
        d.append(f'<circle cx="{X(v):.1f}" cy="{Y(sin(radians(v))):.1f}" r="4" fill="#C74440"/>')
    return '<p><span class="fig">' + ''.join(d) + '</svg></span></p>'


FIG1517 = fig1517()
ANDRA = [
    # ---------------------------------------------------------------- Ma3c
    ('mato1', '1.117', r'<p>Förenkla uttrycket:</p><p>\[\frac{x^2-9}{x+2}\div\frac{x-3}{x+2}.\]</p><p>Ange för vilka \(x\) uttrycket inte är definierat.</p>',
     [('Vänd på bråket efter divisionstecknet och multiplicera', r'\[\frac{x^2-9}{x+2}\cdot\frac{x+2}{x-3}\]'),
      (r'Konjugatregeln: \(x^2-9=(x-3)(x+3)\)', r'\[\frac{(x-3)(x+3)}{x+2}\cdot\frac{x+2}{x-3}=x+3\]'),
      ('Två förbud', r'Nämnaren \(x+2\) ger \(x\ne-2\). Divisorn \(\tfrac{x-3}{x+2}\) får inte vara 0, vilket ger \(x\ne3\).')],
     r'\(x+3\); inte definierat för \(x=-2\) och \(x=3\)',
     r'<p>Vad blir bråket efter divisionstecknet när du inverterar det? Hur faktoriserar du \(x^2-9\)?</p>',
     {'rättSvar': ['x+3', [-2, 3]]}),
    ('mato1', '2.384', r'<p>Bestäm ändringskvoten för \(f(x)=x^2+1\) mellan \(x=2\) och \(x=5\).</p>',
     [(r'Funktionsvärdena i \(x=2\) och \(x=5\)', r'\[f(2)=5,\qquad f(5)=26\]'),
      (r'Ändringskvot: \(\dfrac{\Delta y}{\Delta x}=\dfrac{f(b)-f(a)}{b-a}\)', r'\[\frac{26-5}{5-2}=7\]')],
     '7', r'<p>Vad är \(f(2)\) och \(f(5)\)? Hur stor är skillnaden i \(x\)?</p>', {'rättSvar': 7}),
    ('mato1', '1.54', r'<p>Beräkna lutningen för sekanten till kurvan \(y=x^2+1\) mellan kurvans punkter där \(x=1\) respektive \(x=4\).</p>',
     [('Funktionsvärdena i de två punkterna', r'\[f(1)=1^2+1=2,\qquad f(4)=4^2+1=17\]'),
      (r'Sekantens lutning: \(k=\dfrac{\Delta y}{\Delta x}\)', r'\[k=\frac{17-2}{4-1}=\frac{15}3=5\]')],
     '5', r'<p>Vilka \(y\)-värden har punkterna? Hur mycket ändras \(y\) när \(x\) går från 1 till 4?</p>', {'rättSvar': 5}),
    ('mato1', '2.567', r'<p>För funktionen \(f\) gäller att</p><p>\[f(x)=5x^2+3x.\]</p><p>Bestäm det värde på \(x\) där grafen har lutningen 23.</p>',
     [('Lutningen är derivatans värde', r"\[f'(x)=10x+3\]"),
      ('Sätt derivatan lika med 23', r'\[10x+3=23\quad\Rightarrow\quad10x=20\quad\Rightarrow\quad x=2\]')],
     r'\(x=2\)', r'<p>Vad är derivatan? För vilket \(x\) är den 23?</p>', {'rättSvar': 2}),
    ('mato1', '3.461', r'<p>Bestäm integralen</p><p>\[\int_{0}^{1} e^{x^{2}}\,dx\]</p><p>med tre decimaler.</p>',
     [('Numerisk integral med verktyget', 'Skriv Integral(e^(x^2), 0, 1). GeoGebra visar decimaltecknet som punkt.', r'\[\int_0^1e^{x^2}\,dx\approx1{,}463\]')],
     '1,463', r'<p>Hur skriver du in exponenten \(x^2\) i verktyget? Vilka gränser har integralen?</p>', {'rättSvar': 1.463}),
    ('mato1', '3.123', r'<p>Beräkna integralen algebraiskt:</p><p>\[\int_{1}^{3}(4 x + 1)\,dx.\]</p>',
     [('Primitiv funktion term för term', r'\[F(x)=2x^2+x\]'), (HUVUD, r'\[\begin{aligned}F(3)-F(1)&=(18+3)-(2+1)\\&=18\end{aligned}\]')],
     '18', r'<p>Vilken funktion har derivatan \(4x+1\)? Vad är \(F(3)\) och \(F(1)\)?</p>', {'rättSvar': 18}),
    ('mato1', '3.846', r'<p>Beräkna \(\int_3^6 x^2\,dx\).</p>',
     [(r'Primitiv funktion till \(x^n\): \(\dfrac{x^{n+1}}{n+1}\)', r'\[F(x)=\frac{x^3}{3}\]'), (HUVUD, r'\[\frac{6^3}{3}-\frac{3^3}{3}=72-9=63\]')],
     '63', r'<p>Vilken funktion har derivatan \(x^2\)? Vad är \(6^3\) och \(3^3\)?</p>', {'rättSvar': 63}),
    ('mato1', '3.839', r'<p>Beräkna \(\int_0^5(2x+4)\,dx\).</p>',
     [('Primitiv funktion term för term', r'\[F(x)=x^2+4x\]'), (HUVUD, r'\[F(5)-F(0)=25+20=45\]')],
     '45', r'<p>Vilken funktion har derivatan \(2x+4\)? Vad är \(F(5)\) och \(F(0)\)?</p>', {'rättSvar': 45}),
    ('mato1', '3.1417', r'<p>Funktionen \(f(x)=x^3-27x+1\) har två extrempunkter.</p><p>Bestäm funktionens lokala maximivärde.</p>',
     [(r'Extrempunkter där \(f^{\prime}(x)=0\)', r'\[\begin{aligned}&3x^2-27=0\\&x^2=9\\&x=\pm3\end{aligned}\]'),
      (r'Andraderivatan \(f^{\prime\prime}(x)=6x\) avgör karaktären', r'\[\begin{aligned}&f^{\prime\prime}(-3)=-18\lt 0\quad\text{maximipunkt}\\&f^{\prime\prime}(3)=18\gt 0\quad\text{minimipunkt}\end{aligned}\]'),
      (r'Maximivärdet är \(f(-3)\)', r'\[f(-3)=-27+81+1=55\]')],
     r'Maximivärdet är \(55\).', None, {'rättSvar': 55}),
    ('mato1', '5.15', r'<p>I en triangel är \(A=35^\circ\), sidan mitt emot \(A\) är 6 cm och sidan mitt emot \(B\) är 9 cm. Hur många olika trianglar kan uppfylla dessa villkor?</p>',
     [(r'Sinussatsen: \(\dfrac{\sin A}{a}=\dfrac{\sin B}{b}\)', r'\[\begin{aligned}&\frac{\sin B}{9}=\frac{\sin35^\circ}{6}\\&\sin B=\frac{9\sin35^\circ}{6}\approx0{,}860\end{aligned}\]'),
      ('Två vinklar har detta sinusvärde', r'\[B\approx59{,}4^\circ\quad\text{eller}\quad B\approx120{,}6^\circ\]'),
      ('Pröva vinkelsumman med den trubbiga vinkeln', r'\[35^\circ+120{,}6^\circ=155{,}6^\circ\lt180^\circ\]', 'Även den trubbiga vinkeln ger en positiv tredje vinkel, så båda trianglarna finns.')],
     r'\(2\) trianglar', r'<p>Bestäm \(\sin B\) med sinussatsen. Får både en spetsig och en trubbig vinkel plats tillsammans med \(35^\circ\)?</p>', {}),
    ('mato1', '1.1262', r'<p>Ett företags vinst är \(V(x)=-3x^2+48x-60\) tusen kronor när företaget säljer \(x\) hundra produkter.</p><p>Hur stor är vinsten när företaget säljer 500 produkter?</p>',
     [(r'500 produkter betyder \(x=5\)', r'\(x\) räknas i hundratal.'),
      (r'Sätt in: \(V(5)=-3\cdot5^2+48\cdot5-60\)', r'\[V(5)=-75+240-60=105\]')],
     r'Vinsten är 105 000 kr.', None, {'rättSvar': 105}),
    ('mato1', '3.1514', r'<p>En rektangulär hage ska byggas mot en husvägg. Mot väggen behövs inget staket, och det finns 48 m staket till de tre andra sidorna.</p><p>Om sidorna vinkelräta mot väggen är \(x\) m blir arean \(A(x)=x(48-2x)\) m².</p><p>Hur stor kan arean högst bli?</p>',
     [(r'Deriveringsregeln: \(D(x^n)=nx^{n-1}\)', r'\[A(x)=48x-2x^2\quad\Rightarrow\quad A^{\prime}(x)=48-4x\]'),
      (r'Största eller minsta värde där \(A^{\prime}(x)=0\)', r'\[48-4x=0\quad\Rightarrow\quad x=12\]'),
      (r'Sätt in \(x=12\)', r'\[A(12)=12\cdot24=288\]')],
     'Arean kan högst bli 288 m².', None, {'rättSvar': 288}),
    ('mato1', '1.1402', r'<p>Beräkna \(p(4)\) då \(p(x)=x^2-5x+3\).</p>',
     [(r'Sätt in \(x=4\) i varje term', r'\[p(4)=4^2-5\cdot4+3\]'), ('Beräkna potensen först, sedan produkten', r'\[p(4)=16-20+3=-1\]')],
     r'\(p(4)=-1\)', r'<p>Vad är \(4^2\)? Vad blir \(-5\cdot4\)?</p>', {'rättSvar': -1}),
    ('mato1', '3.1436', r'<p>Grafen till \(f(x)=x^2-10x\) har en tangent som är parallell med \(x\)-axeln.</p><p>Bestäm \(x\)-koordinaten för punkten där tangenten nuddar grafen.</p>',
     [(r'En tangent parallell med \(x\)-axeln har lutningen 0: \(f^{\prime}(x)=0\)', r'\[f^{\prime}(x)=2x-10\]'), (r'Lös \(2x-10=0\)', r'\[x=5\]')],
     r'\(x=5\)', None, {'rättSvar': 5}),
    ('mato1', '2.1570', r'<p>För funktionen \(f\) gäller att \(f(x)=2x^2-16x\).</p><p>Lös ekvationen \(f^{\prime}(x)=0\).</p>',
     [(r'Derivera med \(D(x^n)=nx^{n-1}\)', r'\[f^{\prime}(x)=4x-16\]'), ('Sätt derivatan lika med noll', r'\[\begin{aligned}&4x-16=0\\&x=4\end{aligned}\]')],
     r'\(x=4\)', None, {'rättSvar': 4}),
    ('mato1', '2.1451', r'<p>Punkterna \((-2,\,5)\) och \((2,\,-7)\) ligger på grafen till en funktion \(f\).</p><p>Bestäm lutningen för sekanten genom punkterna.</p>',
     [(r'Sekantens lutning: \(k=\dfrac{\Delta y}{\Delta x}\)', r'\[k=\frac{-7-5}{2-(-2)}=\frac{-12}{4}=-3\]'),
      ('Tolkning', r'I genomsnitt minskar \(f\) med 3 per steg i \(x\) mellan punkterna.')],
     r'\(-3\)', r'<p>Hur mycket ändras \(y\) när \(x\) går från \(-2\) till 2? Hur stor är ändringen i \(x\)?</p>', {'rättSvar': -3}),
    ('mato1', '4.872', r'<p>Lös ekvationen \(\sin v=-\dfrac{\sqrt3}{2}\) för \(0^\circ\le v\lt360^\circ\).</p>',
     [(r'Exakt värde: \(\sin60^\circ=\frac{\sqrt3}{2}\)', r'Sinusvärdet är negativt, så punkterna ligger under \(x\)-axeln.'),
      ('Tredje kvadranten', r'\[v_1=180^\circ+60^\circ=240^\circ\]'),
      (r'Fjärde kvadranten, symmetriskt i \(y\)-axeln', r'\[v_2=360^\circ-60^\circ=300^\circ\]')],
     r'\(v=240^\circ\) eller \(v=300^\circ\)', r'<p>Vilka två punkter på enhetscirkeln har \(y\)-koordinaten \(-\frac{\sqrt3}{2}\)?</p>', {'rättSvar': [240, 300]}),
    ('mato1', '4.786', r'<p>En triangel har sidorna 3,0 cm, 7,0 cm och 8,0 cm.</p><p>Bestäm triangelns area.</p>',
     [(r'Cosinussatsen: \(c^2=a^2+b^2-2ab\cos C\) med vinkeln \(C\) mitt emot sidan 7,0 cm', r'\[7^2=3^2+8^2-2\cdot3\cdot8\cos C\]'),
      (r'Lös ut \(\cos C\)', r'\[\begin{aligned}&49=73-48\cos C\\&\cos C=0{,}5\quad\Rightarrow\quad C=60^\circ\end{aligned}\]'),
      (r'Areasatsen: \(T=\dfrac{ab\sin C}{2}\) med sidorna 3,0 och 8,0 cm kring \(C\)', r'\[T=\frac{3\cdot8\cdot\sin60^\circ}{2}=6\sqrt3\approx10{,}39\]')],
     'Arean är 10,4 cm².', None, {'rättSvar': 10.4}),
    ('mato1', '2.1721', r"<p>För vilka \(x\) är \(f'(x)=0\) om \(f(x)=x^3-48x\)?</p>",
     [(r"Derivera term för term: \(f(x)=ax^n+bx^m\ \Rightarrow\ f'(x)=anx^{n-1}+bmx^{m-1}\)", r"\[f'(x)=3x^2-48\]"),
      (r"Lös ekvationen \(f'(x)=0\)", r'\[\begin{aligned}&3x^2-48=0\\&x^2=16\\&x=\pm4\end{aligned}\]')],
     r'\(x=-4\) eller \(x=4\)', None, {'rättSvar': [-4, 4]}),
    ('mato1', '2.1891', r'<p>För funktionen \(f\) gäller att \(f(x)=12\sqrt x\). Bestäm \(f^{\prime}(16)\).</p>',
     [(r'Roten som potens: \(\sqrt x=x^{1/2}\)', r'\[f(x)=12x^{1/2}\]'),
      (r'Potensregeln: \(D\,x^n=nx^{n-1}\), även för negativa och bråkiga \(n\)', r'\[f^{\prime}(x)=12\cdot\frac12x^{-1/2}=\frac{6}{\sqrt x}\]'),
      (r'Sätt in \(x=16\)', r'\[f^{\prime}(16)=\frac64=1{,}5\]')],
     r'\(f^{\prime}(16)=1{,}5\)', r'<p>Hur skriver du \(\sqrt x\) som en potens? Vad blir derivatan när \(x=16\)?</p>', {'rättSvar': 1.5}),
    ('mato1', '4.892', r'<p>Vilka vinklar \(x\) i intervallet \(-180^\circ\le x\le180^\circ\) uppfyller ekvationen \(\cos x=-\dfrac{\sqrt2}{2}\)?</p>',
     [(r'Exakt värde: \(\cos45^\circ=\frac{\sqrt2}{2}\)', 'Cosinusvärdet är negativt, så vinklarna ligger i andra och tredje kvadranten.'),
      (r'Andra kvadranten: \(\cos(180^\circ-v)=-\cos v\)', r'\[x=180^\circ-45^\circ=135^\circ\]'),
      (r'Symmetri i \(x\)-axeln: \(\cos(-v)=\cos v\)', r'\[x=-135^\circ\]')],
     r'\(x=-135^\circ\) och \(x=135^\circ\)', None, {'rättSvar': [-135, 135]}),
    ('mato1', '3.1129', r'<p>Grafen till \(f(x)=6-x\) ligger ovanför \(x\)-axeln för \(0\le x\lt6\). Bestäm arean mellan grafen, \(x\)-axeln och \(y\)-axeln.</p>',
     [(r'Grafen ligger ovanför \(x\)-axeln', r'\[A=\int_0^6(6-x)\,dx\]'),
      ('Primitiv funktion och gränserna', r'\[\left[6x-\frac{x^2}{2}\right]_0^6=36-18=18\]')],
     '18 areaenheter', None, {'rättSvar': 18}),
    ('mato1', '3.908', r'<p>Bestäm det \(x\)-värde där \(f(x)=-x^2+8x-3\) har sitt största värde.</p>',
     [(r"Lös \(f'(x)=0\)", r"\[f'(x)=-2x+8=0\quad\Rightarrow\quad x=4\]"),
      ('Konstanten −3 påverkar inte läget', 'Bara höjden ändras, inte var maximum ligger.')],
     r'\(x=4\)', None, {'rättSvar': 4}),
    ('mato1', '3.1464', lambda t: t.replace('12-x^2', '27-x^2').replace('12 − x²', '27 − x²').replace('12 minus x', '27 minus x'),
     [(r'Rektangeln har bredden \(2x\) och höjden \(27-x^2\)', r'\[A(x)=2x(27-x^2)=54x-2x^3\]', r'Här är \(x\gt0\).'),
      (r'Störst area där \(A^{\prime}(x)=0\)', r'\[\begin{aligned}&A^{\prime}(x)=54-6x^2=0\\&x^2=9\\&x=3\end{aligned}\]'),
      ('Kontrollera att det är ett maximum', r'\(A^{\prime}(x)\gt0\) för \(0\lt x\lt3\) och \(A^{\prime}(x)\lt0\) för \(x\gt3\).'),
      ('Beräkna arean', r'\[A(3)=6\cdot(27-9)=108\]')],
     'Arean är 108 areaenheter.', None, {'rättSvar': 108}),
    ('mato1', '3.1527', lambda t: fig3(t),
     [(r'Hörnet \((x,\,3-x^2)\) ger bredden \(2x\) och höjden \(3-x^2\)', r'\[A(x)=2x(3-x^2)=6x-2x^3\]', r'Här är \(0\lt x\lt\sqrt3\).'),
      (r'Deriveringsregeln: \(D(x^n)=nx^{n-1}\)', r'\[A^{\prime}(x)=6-6x^2=0\quad\Rightarrow\quad x=1\]'),
      (r'Sätt in \(x=1\)', r'\[A(1)=2\cdot2=4\]')],
     'Den största arean är 4.', r'<p>Kalla hörnet till höger på parabeln \((x,\,3-x^2)\). Hur bred och hur hög är rektangeln?</p>', {'rättSvar': 4}),
    # ---------------------------------------------------------------- Ma4
    ('mato2', '1.565', r'<p>Bestäm det exakta värdet av \(\sin120^\circ\).</p>',
     [(r'Symmetri i \(y\)-axeln: \(\sin(180^\circ-v)=\sin v\)', r'\[120^\circ=180^\circ-60^\circ\]'),
      (r'Samma \(y\)-koordinat som vid \(60^\circ\)', r'\[\sin120^\circ=\sin60^\circ=\frac{\sqrt3}{2}\]')],
     r'\(\frac{\sqrt3}{2}\)', None, {'rättSvar': 'sqrt(3)/2'}),
    ('mato2', '1.277', r'<p>Lös \(3\sin^2x=\cos^2x\) för \(' + GRAD + r'\).</p>',
     [(r'Dela båda leden med \(\cos^2x\) (\(\cos x=0\) är ingen lösning)', r'\[\frac{3\sin^2x}{\cos^2x}=1\ \Rightarrow\ \tan^2x=\frac13\]'),
      ('Dra roten ur: två tecken', r'\[\tan x=\frac{1}{\sqrt3}\quad\text{eller}\quad\tan x=-\frac{1}{\sqrt3}\]'),
      (r'Referensvinkel \(30^\circ\) i alla fyra kvadranter', r'\[x=30^\circ,\ 150^\circ,\ 210^\circ,\ 330^\circ\]'),
      (r'Varför är \(\cos x=0\) ingen lösning?', r'Då är \(3\sin^2x=3\) men \(\cos^2x=0\), och de är inte lika.')],
     r'\(x=30^\circ,\ 150^\circ,\ 210^\circ\) och \(330^\circ\)', None, {'rättSvar': ['30', '150', '210', '330']}),
    ('mato2', '1.303', r'<p>Förenkla \(\cos(x-90^\circ)\).</p>',
     [(r'Cosinus för en skillnad', r'\(\cos(u-v)=\cos u\cos v+\sin u\sin v\) med \(u=x\) och \(v=90^\circ\).'),
      (r'\(\cos90^\circ=0\) och \(\sin90^\circ=1\)', r'\[\cos(x-90^\circ)=\cos x\cdot0+\sin x\cdot1=\sin x\]')],
     r'\(\sin x\)', r'<p>Vad blir uttrycket med subtraktionsformeln? Vilka värden har sinus och cosinus för \(90^\circ\)?</p>', {'rättSvar': 'sin(x)'}),
    ('mato2', '1.220', r'<p>Förenkla</p><p>\[\frac{1+\cos2x}{\sin2x}\]</p><p>där uttrycket är definierat.</p>',
     [(r'Välj den form av \(\cos2x\) som tar bort ettan', r'I täljaren tar \(\cos2x=2\cos^2x-1\) bort ettan. I nämnaren är \(\sin2x=2\sin x\cos x\).'),
      ('Skriv om täljare och nämnare', r'\[\frac{1+\cos2x}{\sin2x}=\frac{2\cos^2x}{2\sin x\cos x}\]'),
      (r'Förkorta med \(2\cos x\)', r'\[\frac{\cos x}{\sin x}\]'),
      (r'Tangens: \(\tan x=\dfrac{\sin x}{\cos x}\)', r'\[\frac{\cos x}{\sin x}=\frac{1}{\tan x}\]')],
     r'\(\dfrac{\cos x}{\sin x}\), som också kan skrivas \(\dfrac{1}{\tan x}\)',
     r'<p>Vilken form av \(\cos2x\) tar bort ettan i täljaren? Hur skriver du \(\sin2x\) med \(\sin x\) och \(\cos x\)?</p>', {'rättSvar': 'cos(x)/sin(x)'}),
    ('mato2', '1.745', r'<p>Förenkla \((\sin x-\cos x)^2\).</p>',
     [(r'Kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', r'\[(\sin x-\cos x)^2\]', r'\[=\sin^2x-2\sin x\cos x+\cos^2x\]'),
      (r'Trigonometriska ettan: \(\sin^2x+\cos^2x=1\)', r'\[=1-2\sin x\cos x\]'),
      (r'Dubbla vinkeln för sinus: \(\sin2x=2\sin x\cos x\)', r'\[=1-\sin2x\]'),
      (r'Kontroll med \(x=45^\circ\)', r'\[\left(\tfrac{\sqrt2}2-\tfrac{\sqrt2}2\right)^2=0\]', r'\[1-\sin90^\circ=1-1=0\]')],
     r'\((\sin x-\cos x)^2=1-\sin2x\).', None, {'rättSvar': '1-sin(2x)'}),
    ('mato2', '1.572', r'<p>Skriv \(6\sin x\cos x\) som en enda trigonometrisk funktion.</p>',
     [(r'Dubbla vinkeln för sinus: \(\sin2x=2\sin x\cos x\)', 'Produkten av sinus och cosinus står i formelns högerled.'),
      (r'Bryt ut 3 så att \(2\sin x\cos x\) blir kvar', r'\[\begin{aligned}6\sin x\cos x&=3\cdot2\sin x\cos x\\&=3\sin2x\end{aligned}\]')],
     r'\(3\sin2x\)', r'<p>Vilken formel innehåller produkten \(\sin x\cos x\)? Vilket tal kan du bryta ut?</p>', {'rättSvar': '3*sin(2x)'}),
    ('mato2', '2.698', r'<p>För en vinkel \(v\) gäller \(\sin v=0{,}6\) och \(\cos v=-0{,}8\). Bestäm \(\tan v\).</p>',
     [('Tangens är kvoten mellan sinus och cosinus', r'\[\tan v=\frac{\sin v}{\cos v}=\frac{0{,}6}{-0{,}8}=-0{,}75\]')],
     '−0,75', None, {'rättSvar': -0.75}),
    ('mato2', '1.689', r'<p>För en spetsig vinkel \(v\) gäller \(\sin v=0{,}28\). Bestäm \(\cos v\) exakt med trigonometriska ettan.</p>',
     [(r'Trigonometriska ettan: \(\sin^2v+\cos^2v=1\)', r'\[\cos^2v=1-0{,}28^2=0{,}9216\]'),
      (r'\(\cos v\) är positiv för en spetsig vinkel', r'\[\cos v=\sqrt{0{,}9216}=0{,}96\]')],
     r'\(\cos v=0{,}96\).', None, {'rättSvar': 0.96}),
    ('mato2', '1.244', r'<p>Lös ekvationen</p><p>\[\cos2x=3\cos x+1\]</p><p>för \(' + GRAD + r'\).</p>',
     [(r'Välj formen \(\cos2x=2\cos^2x-1\) så att bara cosinus finns kvar', r'\[2\cos^2x-3\cos x-2=0\]'),
      (r'Sätt \(u=\cos x\) och dela med 2', r'\[u^2-\tfrac32u-1=0\]'),
      (r'Pq-formeln: \(u=-\tfrac p2\pm\sqrt{\left(\tfrac p2\right)^2-q}\)', r'\[u=\frac34\pm\frac54\ \Rightarrow\ u=2\ \text{eller}\ u=-\frac12\]'),
      (r'\(\cos x=2\) saknar lösning, så \(\cos x=-\tfrac12\)', r'\[x=120^\circ,\ 240^\circ\]')],
     r'\(x=120^\circ\) och \(240^\circ\)', None, {'rättSvar': ['120', '240'], 'svarFormat': ['uttryck', 'uttryck']}),
    ('mato2', '1.517', r'<p>Lös \(\sin x=\cos2x\) i intervallet \(-180^\circ\le x\le180^\circ\).</p>',
     [(r'Dubbla vinkeln: \(\cos2x=1-2\sin^2x\)', r'\[\sin x=1-2\sin^2x\]', r'\[2\sin^2x+\sin x-1=0\]'),
      (r'Sätt \(t=\sin x\) och använd pq-formeln', r'\[t^2+\frac t2-\frac12=0\]', r'\[t=-\frac14\pm\sqrt{\frac{1}{16}+\frac12}=-\frac14\pm\frac34\]', r'\[t_1=\frac12\qquad t_2=-1\]'),
      (r'Lös \(\sin x=\frac12\) i intervallet', r'\[x=30^\circ\quad\text{eller}\quad x=150^\circ\]'),
      (r'Lös \(\sin x=-1\) i intervallet', r'\[x=-90^\circ\]', FIG1517)],
     r'\(x=-90^\circ\), \(x=30^\circ\) och \(x=150^\circ\).', None, {'rättSvar': ['-90', '30', '150']}),
    ('mato2', '1.240', r'<p>Lös ekvationen \(2\sin^2x+3\cos x=3\) för \(' + GRAD + r'\).</p>',
     [(r'Skriv \(\sin^2x\) med cosinus med trigonometriska ettan', r'\[2(1-\cos^2x)+3\cos x=3\]'),
      (r'Samla allt i ena ledet – en andragradsekvation i \(\cos x\)', r'\[2\cos^2x-3\cos x+1=0\]'),
      (r'Faktorisera med \(u=\cos x\)', r'\[\begin{gathered}(2u-1)(u-1)=0\quad \Rightarrow \cos x=1\\\text{eller}\quad \cos x=\frac12\end{gathered}\]'),
      (r'\(\cos x=1\) längst till höger på enhetscirkeln', r'\[x=0^\circ\]'),
      (r'\(\cos x=\frac12\) i första och fjärde kvadranten', r'\[\begin{gathered}x=60^\circ,\\x=360^\circ-60^\circ=300^\circ\end{gathered}\]')],
     r'\(x=0^\circ,\ 60^\circ\) eller \(300^\circ\)', r'<p>Vad kan du byta \(\sin^2x\) mot så att bara cosinus finns kvar?</p>', {'rättSvar': [0, '60', '300']}),
    ('mato2', '1.259', r'<p>Skriv \(10^\circ\) i radianer.</p>',
     [(r'Från grader till radianer: multiplicera med \(\frac{\pi}{180^\circ}\)', r'\[10^\circ\cdot\frac{\pi}{180^\circ}=\frac{10}{180}\pi=\frac{\pi}{18}\]')],
     r'\(\frac{\pi}{18}\)', r'<p>Hur många radianer är ett halvt varv? Hur stor del av ett halvt varv är \(10^\circ\)?</p>', {'rättSvar': 'pi/18'}),
    ('mato2', '1.260', r'<p>Skriv \(105^\circ\) i radianer.</p>',
     [(r'Från grader till radianer: multiplicera med \(\frac{\pi}{180^\circ}\)', r'\[105^\circ\cdot\frac{\pi}{180^\circ}=\frac{105}{180}\pi=\frac{7\pi}{12}\]')],
     r'\(\frac{7\pi}{12}\)', r'<p>Hur många radianer är ett halvt varv? Hur stor del av ett halvt varv är \(105^\circ\)?</p>', {'rättSvar': '7*pi/12'}),
    ('mato2', '1.597', r'<p>Skriv \(\frac{4\pi}{3}\) radianer i grader.</p>',
     [(r'Från radianer till grader: multiplicera med \(\frac{180^\circ}{\pi}\)', r'\[\frac{4\pi}{3}\cdot\frac{180^\circ}{\pi}=240^\circ\]')],
     r'\(240^\circ\)', None, {'rättSvar': 240}),
    ('mato2', '3.507', r'<p>Funktionen \(f(x)=k\) för \(0\le x\le5\) är en täthetsfunktion. Bestäm \(k\).</p>',
     [(r'Hela arean under täthetsfunktionen är 1: \(\int f(x)\,dx=1\)', r'\[\int_0^5k\,dx=5k=1\]'), (r'Lös ut \(k\)', r'\[k=0{,}2\]')],
     '0,2', None, {'rättSvar': 0.2}),
    ('mato2', '3.445', r'<p>Täthetsfunktionen är \(f(x)=2x\) för \(0\le x\le1\). Bestäm \(P(X&lt;0{,}6)\).</p>',
     [(r'Sannolikheten är arean under täthetsfunktionen: \(P(a\le X\le b)=\int_a^bf(x)\,dx\)', r'\[P(X&lt;0{,}6)=\int_0^{0{,}6}2x\,dx\]'),
      ('Bestäm en primitiv funktion och sätt in gränserna', r'\[\Big[x^2\Big]_0^{0{,}6}=0{,}36\]')],
     '0,36', None, {'rättSvar': 0.36}),
    ('mato2', '6.10', r'<p>En täthetsfunktion är \(f(x)=kx\) för \(0\le x\le10\) och noll utanför intervallet. Bestäm konstanten \(k\).</p>',
     [('Arean under en täthetsfunktion är 1', r'\[\int_0^{10}kx\,dx=1\]'), ('Beräkna integralen', r'\[\left[\frac{kx^2}{2}\right]_0^{10}=50k\]'),
      (r'Lös \(50k=1\)', r'\[k=\frac1{50}\]')],
     r'\(k=\frac1{50}=0{,}02\)', None, {'rättSvar': 0.02}),
    # ---------------------------------------------------------------- Matf1
    ('matf1', '4.580', r"<p>För differentialekvationen \(y'=3x-y\): vilken lutning har lösningskurvan genom punkten \((2,\ 1)\)?</p>",
     [(r'Sätt in punktens koordinater \(x=2\) och \(y=1\)', r'\[y^{\prime}=3x-y=3\cdot2-1=5\]')],
     'Lutningen är 5.', None, {'rättSvar': 5}),
    ('matf1', '1.495', r'<p>En restaurang har 6 huvudrätter och 4 drycker. Hur många kombinationer av en huvudrätt och en dryck finns?</p>',
     [('Multiplikationsprincipen', 'Varje huvudrätt kan kombineras med alla 4 drycker.', r'\[6\cdot4=24\]')], '24 kombinationer', None, {'rättSvar': 24}),
    ('matf1', '1.729', r'<p>Daniel köper ett paket med en dator och en skärm. Det finns 8 datormodeller och 4 skärmar.</p><p>Hur många olika paket kan han sätta ihop?</p>',
     [('Multiplikationsprincipen: antalet sätt är produkten av antalet val i varje steg', 'Varje dator kan kombineras med varje skärm.', r'\[8\cdot4=32\]')], '32 paket', None, {'rättSvar': 32}),
    ('matf1', '1.730', r'<p>Till mellanmål väljer Pelle en frukt, en dryck och en smörgås. Det finns 4 frukter, 6 drycker och 7 smörgåsar.</p><p>På hur många sätt kan han välja sitt mellanmål?</p>',
     [('Multiplikationsprincipen: antalet sätt är produkten av antalet val i varje steg', r'\[4\cdot6\cdot7=168\]')], '168 sätt', None, {'rättSvar': 168}),
    ('matf1', '1.731', r'<p>Mellan städerna A och B finns 3 vägar, mellan B och C 5 vägar och mellan C och D 2 vägar.</p><p>På hur många sätt kan man köra från A till D via B och C?</p>',
     [('Multiplikationsprincipen: antalet sätt är produkten av antalet val i varje steg', r'\[3\cdot5\cdot2=30\]')], '30 vägval', None, {'rättSvar': 30}),
    # ---------------------------------------------------------------- Ma1
    ('ma1', '0.1148', r'<p>Första dagen målas \(\frac{3}{8}\) av ett trapphus. Andra dagen målas \(\frac{2}{5}\) av det som då är kvar. Hur stor del av trapphuset är fortfarande omålad?</p>',
     [('Kvar efter första dagen', r'\[1-\frac38=\frac58\]'), ('Andra dagen målas en del av det som var kvar', r'\[\frac25\cdot\frac58=\frac{10}{40}=\frac14\]'),
      ('Det som fortfarande är omålat', r'\[\frac58-\frac14=\frac58-\frac28=\frac38\]')],
     r'\(\frac38\) av trapphuset.', r'<p>Hur stor del av hela trapphuset är omålad efter första dagen? Vad är två femtedelar av den delen?</p>', {'rättSvar': '3/8'}),
    ('ma1', '1.1879', r'<p>Beräkna värdet av \(3a^2-4a\) då \(a=-2\).</p>',
     [(r'Sätt in \(a=-2\) med parentes', r'\[3\cdot(-2)^2-4\cdot(-2)\]'),
      (r'\((-2)^2=4\) och \(-4\cdot(-2)=8\)', r'\[3\cdot 4+8=12+8=20\]')],
     r'\(20\)', r'<p>Vad är \((-2)^2\)? Vilket tecken får \(-4\cdot(-2)\)?</p>', {'rättSvar': 20}),
    ('ma1', '1.1672', r'<p>Formeln \(F=1{,}8C+32\) är given.</p><p>Beräkna \(F\) då \(C=15\).</p>',
     [(r'Sätt in \(C=15\)', r'\[F=1{,}8\cdot 15+32\]'), (r'Multiplikation före addition: \(1{,}8\cdot 15=27\)', r'\[27+32\]'), (r'Addera: \(27+32=59\)',)],
     r'\(F=59\)', r'<p>Hur mycket är 1,8 gånger 15? Är du klar då?</p>', {'rättSvar': 59}),
    ('ma1', '2.684', lambda t: t if '<td>−6</td>' in t else t.replace('<td>1</td><td>4</td><td>10</td>', '<td>−6</td><td>−1</td><td>9</td>'),
     [(r'Tabellen har kolumnen \(x=0\)', r'\[m=-1\]'),
      (r'Från \(x=-2\) till \(x=0\) ökar \(y\) med 5', r'\[k=\dfrac{-1-(-6)}{0-(-2)}=\dfrac52=2{,}5\]'),
      (r'Kontroll med \(x=4\)', r'\[2{,}5\cdot4-1=9\]')],
     r'\(y=2{,}5x-1\)', None, {'rättSvar': '2.5*x-1'}),
    ('ma1', '2.686', lambda t: t.replace('4x-1', '5x-2').replace('<td>−1</td><td>3</td><td>?</td><td>11</td>', '<td>−2</td><td>3</td><td>?</td><td>13</td>'),
     [(r'Sätt in \(x=2\)', r'\(y=5\cdot 2-2=8\).'),
      (r'Alla kolumner stämmer med \(y=5x-2\)', 'Varje kolumn visar ett talpar som hör till funktionen.',
       '<table class="data"><tbody><tr><th scope="row">x</th><td>0</td><td>1</td><td>2</td><td>3</td></tr><tr><th scope="row">y</th><td>−2</td><td>3</td><td>8</td><td>13</td></tr></tbody></table>')],
     '8.', r'<p>Vad är \(5\cdot2-2\)? Hur mycket ökar \(y\) för varje steg?</p>', {'rättSvar': 8}),
    ('ma1', '4.72', r'<p>En låda har innermåtten 90 cm × 120 cm × 80 cm. Hur lång är den längsta raka stav som ryms i lådan?</p>',
     [(r'Diagonalen i botten: \(d^2=90^2+120^2\)', r'\[\begin{aligned}&d^2=8\,100+14\,400=22\,500\\&d=150\end{aligned}\]'),
      ('Bottendiagonalen och höjden är kateter', 'Den längsta staven går från ett bottenhörn till det motsatta takhörnet.'),
      (r'Pythagoras sats igen: \(D^2=150^2+80^2\)', r'\[\begin{aligned}&D^2=22\,500+6\,400=28\,900\\&D=170\end{aligned}\]')],
     '170 cm', r'<p>Hur lång är diagonalen i lådans botten? Vad händer när höjden 80 cm läggs till som katet?</p>', {'rättSvar': 170}),
    ('ma1', '7.402', r'<p>Ett recept för 4 portioner kräver 320 g pasta. Hur mycket pasta behövs för 7 portioner?</p>',
     [('Pasta per portion', r'\[\frac{320}{4}=80\text{ g}\]'), ('Multiplicera med 7 portioner', r'\[7\cdot80=560\text{ g}\]')],
     '560 g pasta.', None, {'rättSvar': 560}),
    ('ma1', '0.970', r'<p>Betong blandas av cement, sand och grus i förhållandet 1 : 3 : 4. Hur många kilogram sand finns i 120 kg torr betongblandning?</p>',
     [('Förhållandet 1:3:4 har 8 delar', r'\[1+3+4=8\]'), ('En del av 120 kg', r'\[120\div8=15\,\text{kg}\]'), ('Sanden är 3 delar', r'\[3\cdot15=45\,\text{kg}\]')],
     '45 kg', None, {'rättSvar': 45}),
    ('ma1', '4.409', r'<p>En vajer går från marken till toppen av en 24 m hög mast. Vajerns markfäste ligger 7,0 m från mastens fot.</p><p>Hur lång är vajern?</p>',
     [('Vajern är hypotenusan', 'Masten står lodrätt, så den bildar en rät vinkel med marken.'), (r'Pythagoras sats: \(L^2=24^2+7^2\)', r'\[L^2=576+49=625\]'),
      ('Längden är den positiva roten', r'\[L=\sqrt{625}=25\]')],
     '25 m', r'<p>Vad är \(24^2+7^2\)? Vilken sida är vajern?</p>', {'rättSvar': 25}),
    ('ma1', '4.213', r'<p>Du står 12 m från en husvägg. Från dina ögon ser du takfoten under vinkeln 35° mot det vågräta. Hur högt över dina ögon ligger takfoten?</p>',
     [(r'Avståndet till väggen ligger intill 35° och höjden mitt emot: \(\tan35^\circ=\frac{h}{12}\)', r'\[h=12\tan35^\circ\approx8{,}4\]')],
     'Cirka 8,4 m', None, {'rättSvar': 8.402490458516}),
    # ---------------------------------------------------------------- Fysik
    ('fy1', '7.261', r'<p>I en ångkokare kokas potatis. Under tillagningen kondenserar 0,25 kg ånga med temperaturen 100 °C mot potatisen. Hur mycket energi avger ångan när den kondenserar?</p>',
     [(r'Förångning: \(E=l_{\text{å}} m\)', r'\[E=2\,260\cdot0{,}25=565\ \mathrm{kJ}\]')], '565 kJ.', None, {'rättSvar': 565, 'tolerans': 5.65}),
    ('fy2', '2.520', r'<p>När elongationen är 0,150 m är accelerationen −6,00 m/s². Bestäm frekvensen.</p>',
     [(r'Harmonisk svängning: \(a=-\omega^2x\)', r'\[\omega^2=\frac{6{,}00}{0{,}150}=40{,}0\quad\Rightarrow\quad\omega\approx6{,}32\ \mathrm{rad/s}\]'),
      (r'Frekvensen: \(f=\frac{\omega}{2\pi}\)', r'\[f=\frac{6{,}32}{2\pi}\approx1{,}01\ \mathrm{Hz}\]')], '1,01 Hz', None, {'rättSvar': 1.0065842420897, 'tolerans': 0.0151}),
    ('fy2', '6.62', r'<p>Ett rymdskepp har egenlängden 150 m och passerar jorden med farten 0,8c.</p><p>Vilken längd mäts från jorden?</p>',
     [('150 m är skeppets längd i vila', 'Jorden mäter längden hos ett skepp som passerar med 0,8c.'),
      (r'Längdkontraktion: \(L=L_0\sqrt{1-\dfrac{v^2}{c^2}}\)', r'\[\begin{aligned}L&=150\sqrt{1-0{,}8^2}\\&=150\cdot0{,}6=90\ \mathrm m\end{aligned}\]')],
     'Från jorden mäts längden till 90 m.', r'<p>I vilket system är skeppet 150 m långt? Blir det längre eller kortare när det rör sig?</p>', {'rättSvar': 90}),
]


def fig3(t):
    """3.1527: figuren för y = 3 − x². Samma parabel med skala 1/2 i x-led och 1/4 i y-led. Rektangeln stod i största läget."""
    if '3-x^2' in t:
        return t
    t = t.replace('12-x^2', '3-x^2').replace('12 − x²', '3 − x²')
    # x-axeln: −4 … 4 blir −2 … 2, bara heltalen får streck, tal och rutlinje
    nya = {'−4': '−2', '−2': '−1', '2': '1', '4': '2'}
    for x, tal in (('46.0', '−4'), ('80.5', '−3'), ('115.0', '−2'), ('149.5', '−1'), ('218.5', '1'), ('253.0', '2'), ('287.5', '3'), ('322.0', '4')):
        rx = re.compile(r'(<text x="' + re.escape(x) + r'" y="261\.9"[^>]*>)' + tal + '</text>')
        assert len(rx.findall(t)) == 1, x
        if tal in nya:
            t = rx.sub(lambda m: m[1] + nya[tal] + '</text>', t)
        else:
            t = rx.sub('', t)
            t, n = re.subn(r'<line x1="' + re.escape(x) + r'" y1="[\d.]+" x2="' + re.escape(x) + r'" y2="[\d.]+"[^>]*/>', '', t)
            assert n == 2, (x, n)
    # y-axeln: 4 → 1, 8 → 2
    for y, ty, tal, ny in (('211.6', '216.1', '2', None), ('179.3', '183.8', '4', '1'), ('147.1', '151.6', '6', None), ('114.8', '119.3', '8', '2'), ('82.5', '87.0', '10', None)):
        rx = re.compile(r'(<text x="176\.0" y="' + re.escape(ty) + r'"[^>]*>)' + tal + '</text>')
        assert len(rx.findall(t)) == 1, y
        if ny:
            t = rx.sub(lambda m: m[1] + ny + '</text>', t)
        else:
            t = rx.sub('', t)
            t, n = re.subn(r'<line x1="[\d.]+" y1="' + re.escape(y) + r'" x2="[\d.]+" y2="' + re.escape(y) + r'"[^>]*/>', '', t)
            assert n == 2, (y, n)
    alt = 'points="115.0,243.9 253.0,243.9 253.0,114.8 115.0,114.8"'
    assert t.count(alt) == 1
    # hörnet ligger på parabeln men inte där arean är störst
    return t.replace(alt, 'points="87.4,243.9 280.6,243.9 280.6,176.8 87.4,176.8"')


def main(skriv):
    banker = {}
    for kurs, uid, text, steg, svar, ledtrad, falt in ANDRA:
        k = banker.setdefault(kurs, Kortbyte(kurs))
        q = k.kopia(uid)
        assert not q.get('spelDelar'), uid
        q['t'] = text(q['t']) if callable(text) else text
        q['s'] = facit(steg, svar)
        if ledtrad:
            q['ledtrad'] = ledtrad
        for nyckel, varde in falt.items():
            assert nyckel in q, (uid, nyckel)
            q[nyckel] = varde
        k.byt(q)
    for kurs, k in banker.items():
        print(kurs, end=': ')
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
