r"""Kvalitetslyft fas 5, Ma2c: regressionsanalys med olika modeller, femte delen 2.1934–2.1965 (13 uppgifter, 2026-12-22).

Påfyllnaden 2.1934–2.1965 hade redan stegfacit med goda rubriker. Den rättas bara riktat:
- aligned-, ⇒- och quad-rader delas upp till en räkning per rad
- i 2.1954 och 2.1961 står modellen och \(R^2\) på var sin rad
- de allmänna rubrikerna ”Kontroll”, ”Tolkning” och ”Rimlighet” säger nu vad som prövas
- ledtrådarna har \(x=15\), \(C\) och \(R^2\) i matematikläge

2.1965 skrivs om helt:
- Symmetrilinjen kom förut från \(x=-\frac{b}{2a}\), som kursen inte använder. Nu kommer den från normalformen
  \(x^2-4{,}4x-7{,}2=0\) som \(x=-\frac{p}{2}\).
- Landningen löses med pq-formeln.

Alla svar är kontrollräknade och oförändrade:
- 2.1954 och 2.1961: regressionerna och \(R^2\)
- 2.1957: \(112{,}48\)
- 2.1960: \(4{,}96\)
- 2.1965: \(3{,}01\) m och \(5{,}67\) m

Kör: python3 tools/bygg-fas5-ma2-regression-modeller-e-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'regressionsanalys_olika_modeller'
DIV = '<div class="facit-matte">'
SPLIT = r'\]</div>' + DIV + r'\['


def rad_for_rad(s):
    """Dela aligned-block och ⇒ mellan likheter till en räkning per facit-matte-rad."""
    def al(m):
        rader = [r.lstrip('&') for r in m.group(1).split(r'\\')]
        return ''.join(DIV + r'\[' + r + r'\]</div>' for r in rader)
    s = re.sub(re.escape(DIV) + r'\\\[\\begin\{aligned\}(.*?)\\end\{aligned\}\\\]</div>', al, s)
    return s.replace(r'\quad\Rightarrow\quad', SPLIT)


def rattning(g, rubriker=(), byt=(), ledtrad=None):
    s = g['s']
    for gammal, ny in byt:
        assert s.count(gammal) == 1, (g['id'], gammal)
        s = s.replace(gammal, ny)
    s = rad_for_rad(s)
    for gammal, ny in rubriker:
        a = f'<p class="facit-rubrik">{gammal}</p>'
        assert s.count(a) == 1, (g['id'], gammal)
        s = s.replace(a, f'<p class="facit-rubrik">{ny}</p>')
    assert not re.search(r'aligned|\\q?quad|\\Rightarrow|facit-rubrik">(Kontroll|Tolkning|Rimlighet)<', s), g['id']
    ut = dict(s=s)
    if ledtrad is not None:
        ut['ledtrad'] = p(ledtrad)
    return ut


def u_2_1934(g):
    return rattning(g)


def u_2_1935(g):
    return rattning(g)


def u_2_1940(g):
    return rattning(g, byt=[(r'\frac{51{,}4}{70}\approx0{,}73,\qquad\frac{37{,}7}{51{,}4}\approx0{,}73',
                             r'\frac{51{,}4}{70}\approx0{,}73' + SPLIT + r'\frac{37{,}7}{51{,}4}\approx0{,}73')])


def u_2_1950(g):
    return rattning(g)


def u_2_1951(g):
    return rattning(g, byt=[('Saldot multipliceras med 1,1 varje år. 1,1 = 1 + 0,10.',
                             r'Saldot multipliceras med 1,1 varje år, och \(1{,}1=1+0{,}10\).')])


def u_2_1954(g):
    return rattning(
        g,
        byt=[(r'y=13{,}77x+7{,}90,\quad R^2', r'y=13{,}77x+7{,}90\\&R^2'),
             (r'y=14{,}91\cdot1{,}417^x,\quad R^2', r'y=14{,}91\cdot1{,}417^x\\&R^2'),
             (r'\frac{21}{15}=1{,}4,\quad\frac{30}{21}\approx1{,}43,\quad\frac{85}{61}\approx1{,}39',
              r'\frac{21}{15}=1{,}4' + SPLIT + r'\frac{30}{21}\approx1{,}43' + SPLIT + r'\frac{85}{61}\approx1{,}39')],
        rubriker=[('Kontroll med kvoterna', r'Kvoterna är nästan lika: cirka \(1{,}4\)')],
        ledtrad=r'Jämför förklaringsgraden \(R^2\) för modellerna.')


def u_2_1955(g):
    return rattning(g, rubriker=[(r'Kontroll: \(x=2\) och \(x=40\)', r'Pröva \(x=2\) och \(x=40\)')])


def u_2_1957(g):
    return rattning(g, rubriker=[('Tolkning', r'Nästan lika i mätintervallet, långt ifrån vid \(x=15\)')],
                    ledtrad=r'Räkna ut båda modellernas värden för \(x=15\).')


def u_2_1958(g):
    return rattning(g, rubriker=[('Kontroll', r'Pröva \(y=5x^3\) i punkten \((2,\ 40)\)')],
                    ledtrad=r'Börja med punkten där \(x=1\). Vad blir \(1\) upphöjt till något tal?')


def u_2_1960(g):
    return rattning(g, ledtrad=r'Vilket värde ska \(1{,}15^x\) ha för att antalet ska bli dubbelt så stort?')


def u_2_1961(g):
    return rattning(
        g,
        byt=[(r'y=3{,}2 x+1{,}433,\quad R^2', r'y=3{,}2 x+1{,}433\\&R^2'),
             (r'y=3{,}135\cdot1{,}4412^x,\quad R^2', r'y=3{,}135\cdot1{,}4412^x\\&R^2')],
        rubriker=[('Rimlighet', r'\(x=8\) ligger tre timmar efter mätningarna')],
        ledtrad=r'Jämför \(R^2\) för båda modellerna. Använd sedan den bästa modellen.')


def u_2_1962(g):
    return rattning(g, rubriker=[('Kontroll', r'Pröva \(32\cdot1{,}5^5\)')],
                    ledtrad=r'Dividera det ena uttrycket med det andra, så försvinner \(C\).')


def u_2_1965(g):
    return enkel(
        [li(r'Sätt in punkterna \((0;\ 1{,}8)\), \((2;\ 3{,}0)\) och \((4;\ 2{,}2)\)',
            mt(r'c=1{,}8'), mt(r'4a+2b+1{,}8=3{,}0'), mt(r'4a+2b=1{,}2'), mt(r'16a+4b+1{,}8=2{,}2'), mt(r'16a+4b=0{,}4')),
         li(r'Dra bort \(2(4a+2b)=2{,}4\) från \(16a+4b=0{,}4\)',
            mt(r'8a=-2'), mt(r'a=-0{,}25'), mt(r'2b=1{,}2-4\cdot(-0{,}25)=2{,}2'), mt(r'b=1{,}1')),
         li(r'Landning när \(y=0\): dela med \(-0{,}25\) för normalform',
            mt(r'-0{,}25x^2+1{,}1x+1{,}8=0'), mt(r'x^2-4{,}4x-7{,}2=0'),
            p(r'Här är \(p=-4{,}4\) och \(q=-7{,}2\). Normalformen har samma nollställen och samma symmetrilinje som '
              r'kurvan.')),
         li(r'Största höjden på symmetrilinjen \(x=-\frac{p}{2}=2{,}2\)',
            mt(r'y=-0{,}25\cdot2{,}2^2+1{,}1\cdot2{,}2+1{,}8'), mt(r'y=-1{,}21+2{,}42+1{,}8'), mt(r'y=3{,}01')),
         li(r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
            mt(r'x=2{,}2\pm\sqrt{2{,}2^2+7{,}2}'), mt(r'x=2{,}2\pm\sqrt{12{,}04}'),
            mt(r'x\approx5{,}67'), p('eller'), mt(r'x\approx-1{,}27')),
         li(r'Bara den positiva roten gäller', p('Den negativa roten ligger bakom kastaren.'))],
        'Den största höjden är 3,01 m, och bollen landar 5,67 m bort.',
        ledtrad=r'Punkten där \(x=0\) ger \(c\) direkt. Sätt sedan in de två andra punkterna.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
