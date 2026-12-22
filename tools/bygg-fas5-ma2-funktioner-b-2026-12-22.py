r"""Kvalitetslyft fas 5, Ma2c: funktionsskrivsatt_rep, andra delen 2.210–2.393 (15 uppgifter, 2026-12-22).

2.210, 2.211, 2.212, 2.255, 2.383, 2.384 och 2.391 hade löpande stycken eller ⇒-kedjor utan rubriker, och
delkorten 2.210a och 2.255a hade bara en svarsrad. 2.385–2.393 hade rubriker, men matematiken stod som vanlig
text (”x = −2”, ”y = 3”), med ”vågräta”, ”alltså” och ⇒. Nu har varje facit steg med rubriker för uppgiften,
formler i matematikläge och en räkning per rad. Graferna är avlästa i figurerna: \(x^2-2\) i 2.210, \(|x|+1\) i
2.385, höjden \(H\) med toppen \((3,5)\) i 2.387 och \((x-1)^2+1\) i 2.393. 2.383 löses också med symmetrin
kring \(x=1\). ”Dessutom” i 2.389 och ”vad extra information” i 2.212 är omskrivna. Svaren är omräknade och
oförändrade.

Kör: python3 tools/bygg-fas5-ma2-funktioner-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'funktionsskrivsatt_rep'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_210(g):
    a = [li(r'Gå från \(x=1\) till grafen', p(r'Grafen går genom punkten \((1,-1)\).'), mt(r'f(1)=-1'),
            p(r'Kontroll med formeln: \(1^2-2=-1\).'))]
    b = [li(r'\(x=4\) ligger utanför figuren, så använd formeln', mt(r'f(4)=4^2-2'), mt(r'=16-2=14'))]
    c = [li(r'Sätt \(x^2-2=7\)', mt(r'x^2=9')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{9}\)', mt(r'x=\pm3'), p(r'Kontroll: \((\pm3)^2-2=7\).'))]
    return delf(g, (a, r'\(-1\)'), (b, '14'), (c, r'\(x=-3\) eller \(x=3\)'))


def u_2_211(g):
    return en(
        [li(r'Sätt \(f(x)=8\) och samla allt i ett led', mt(r'x^2-4x+3=8'), mt(r'x^2-4x-5=0')),
         li(r'Faktorisera: två tal med summan \(-4\) och produkten \(-5\)', mt(r'(x-5)(x+1)=0')),
         li('Nollproduktmetoden', mt(r'x=5'), mt(r'x=-1'), p(r'Kontroll: \(f(5)=25-20+3=8\).'))],
        r'\(x=5\) eller \(x=-1\)')


def u_2_212(g):
    return en(
        [li(r'Två punkter: \((2,6)\) och \((4,12)\)', p(r'Funktionen \(3x\) går genom båda punkterna. Frågan är om den '
                                                       'är den enda.')),
         li(r'Motexempel: \(f(x)=3x+(x-2)(x-4)\)', p(r'Den sista termen är 0 när \(x=2\) och när \(x=4\).'),
            mt(r'f(2)=6+0=6'), mt(r'f(4)=12+0=12'),
            p(r'Men \(f(3)=9+1\cdot(-1)=8\), medan \(3\cdot3=9\). Funktionerna är olika.')),
         li('Vad som gör slutsatsen säker', p(r'Om man vet att \(f\) är linjär bestämmer två punkter linjen. '
                                              r'Då är \(k=\frac{12-6}{4-2}=3\) och \(f(x)=3x\).'))],
        r'Påståendet är falskt, till exempel för \(f(x)=3x+(x-2)(x-4)\). Om man vet att \(f\) är linjär blir '
        r'slutsatsen säker.',
        ledtrad=r'Två punkter bestämmer en rät linje, men inte vilken funktion som helst. Kan du hitta en annan '
                r'funktion som går genom \((2,6)\) och \((4,12)\)?',
        t=r'<p>Ella påstår: ”Om \(f(2)=6\) och \(f(4)=12\), då måste \(f(x)=3x\).”</p><p>Avgör om påståendet är sant. '
          r'Om det är falskt, ge ett motexempel och förklara vilken information som skulle göra slutsatsen säker.</p>')


def u_2_255(g):
    a = [li(r'Sätt in \(x=7\)', mt(r'f(7)=3\cdot7-5'), mt(r'=21-5=16'))]
    b = [li(r'Sätt \(3x-5=31\)', p('Addera 5 till båda leden.'), mt(r'3x=36')),
         li('Dela med 3', mt(r'x=12'), p(r'Kontroll: \(3\cdot12-5=31\).'))]
    return delf(g, (a, '16'), (b, r'\(x=12\)'))


def u_2_383(g):
    return en(
        [li(r'Sätt in i \(f(t)=(t-1)^2+1\)', mt(r'f(2x-1)=(2x-2)^2+1'), mt(r'f(x+2)=(x+1)^2+1'),
            p('Ettorna tar ut varandra, så kvadraterna ska vara lika.'), mt(r'(2x-2)^2=(x+1)^2')),
         li('Fall 1: uttrycken är lika', mt(r'2x-2=x+1'), mt(r'x=3')),
         li('Fall 2: uttrycken är motsatta tal', mt(r'2x-2=-(x+1)'), mt(r'3x=1'), mt(r'x=\frac{1}{3}')),
         li(r'Grafen är symmetrisk kring \(x=1\)', p(r'Två \(x\)-värden ger samma höjd om de är lika eller ligger lika '
                                                    r'långt från 1 på var sin sida. I fall 2 är \(2x-1=-\frac{1}{3}\) och '
                                                    r'\(x+2=\frac{7}{3}\), och båda ligger \(\frac{4}{3}\) från 1.'))],
        r'\(x=3\) eller \(x=\frac{1}{3}\)')


def u_2_384(g):
    return en(
        [li(r'Ökning per steg: \(k=\frac{10-4}{3-1}\)', mt(r'k=\frac{6}{2}=3'),
            p(r'Funktionen ökar med 3 när \(x\) ökar med 1.')),
         li(r'Från \(x=3\) till \(x=5\) är två steg', mt(r'f(5)=10+2\cdot3=16')),
         li(r'Kontroll med \(f(x)=3x+1\)', mt(r'f(1)=4'), mt(r'f(5)=16'))],
        r'\(f(5)=16\)')


def u_2_385(g):
    a = [li(r'Dra linjen \(y=3\) i figuren', p(r'Linjen skär grafen vid \(x=-2\) och \(x=2\).')),
         li(r'Båda \(x\)-värdena ger \(f(a)=3\)', p(r'Grafen är symmetrisk kring \(y\)-axeln.'))]
    b = [li(r'Höjden 3 nås när det som står inuti \(f\) är \(-2\) eller \(2\)', mt(r'x+1=-2'), mt(r'x+1=2')),
         li('Subtrahera 1 i båda ekvationerna', mt(r'x=-3'), mt(r'x=1'))]
    return delf(g, (a, r'\(a=-2\) och \(a=2\)', r'Utgå från höjden 3 på \(y\)-axeln. Hur många punkter på grafen har den höjden?'),
                (b, r'\(x=-3\) och \(x=1\)', r'Använd svaren från a). Hela uttrycket \(x+1\) ska vara lika med något av dem.'))


def u_2_386(g):
    return en(
        [li(r'Nollställen: sätt \(x^2-9=0\)', mt(r'x^2=9')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{9}\)', mt(r'x=\pm3'), p(r'Kontroll: \(3^2-9=0\).'))],
        r'\(x=-3\) eller \(x=3\)')


def u_2_387(g):
    a = [li(r'\(H(3)=5\): tiden är 3 s och höjden 5 m', p(r'Grafen går genom punkten \((3,5)\).'),
            p('Tre sekunder efter start är föremålet 5 meter över marken.'))]
    b = [li(r'Dra linjen \(H=3\) i figuren', p('Linjen skär kurvan en gång på väg upp och en gång på väg ner.')),
         li('Läs av tiderna', mt(r't=1'), mt(r't=5'), p(r'Båda ligger 2 s från toppen vid \(t=3\).'))]
    return delf(g, (a, 'Föremålet är 5 m högt 3 s efter start.', r'Tiden står på \(t\)-axeln och höjden på \(H\)-axeln. Gå från \(t=3\) till kurvan.'),
                (b, r'\(t=1\) s och \(t=5\) s', r'Gå från höjden 3 på \(H\)-axeln. Kurvan har den höjden två gånger.'))


def u_2_388(g):
    return en(
        [li(r'Sätt in \(x=-2\): \((-2)^2=4\)', mt(r'g(-2)=2\cdot4+3\cdot(-2)-1')),
         li('Räkna ut termerna', mt(r'g(-2)=8-6-1=1'))],
        r'\(g(-2)=1\)')


def u_2_389(g):
    a = [li(r'Ökning 3 per steg ger \(k=3\)', mt(r'f(x)=3x+m')),
         li(r'Bestäm \(m\) med \(f(2)=7\)', mt(r'3\cdot2+m=7'), mt(r'm=1'))]
    b = [li(r'Skriv ut \(f(2x)\) och \(f(x)+15\)', mt(r'f(2x)=3\cdot2x+1=6x+1'), mt(r'f(x)+15=3x+16')),
         li('Lös ekvationen', mt(r'6x+1=3x+16'), mt(r'3x=15'), mt(r'x=5')),
         li(r'Kontroll: \(f(10)=31\) och \(f(5)+15=16+15=31\)', p('Lösningen stämmer.'))]
    return dict(delf(g, (a, r'\(f(x)=3x+1\)'), (b, r'\(x=5\)')),
                t=r'<p>En linjär funktion ökar med 3 varje gång \(x\) ökar med 1, och \(f(2)=7\).</p>'
                  r'<p>a) Bestäm ett funktionsuttryck.<br>b) Bestäm \(x\) så att \(f(2x)=f(x)+15\).</p>')


def u_2_390(g):
    a = [li(r'Sätt in \(x=-2\) med parentes', mt(r'g(-2)=2(-2)^2-(-2)+4')),
         li(r'\((-2)^2=4\) och \(-(-2)=2\)', mt(r'g(-2)=8+2+4=14'))]
    b = [li(r'Sätt in \(x=1\)', mt(r'g(1)=2\cdot1^2-1+4'), mt(r'=2-1+4=5')),
         li(r'Jämför: \(14\gt5\)', p(r'\(g(-2)\) är 9 större än \(g(1)\).'))]
    return delf(g, (a, r'\(g(-2)=14\)'), (b, r'\(g(1)=5\), så \(g(-2)\gt g(1)\)'))


def u_2_391(g):
    a = [li('En funktion: varje indata ger exakt ett utdata', p('Här är parkeringstiden indata och kostnaden utdata.')),
         li('Varje tid ger en bestämd kostnad', p('Till exempel kostar 1,5 timmar 30 + 20 = 50 kr, och ingen annan '
                                                  'kostnad är möjlig.'))]
    b = [li('Nu är kostnaden indata', p('Frågan är om en viss kostnad bestämmer en enda tid.')),
         li('Samma kostnad hör till många tider', p('Både 1 timme och 10 minuter och 1 timme och 50 minuter kostar '
                                                    '50 kr. Kostnaden 50 kr ger flera tider.'))]
    return delf(g, (a, 'Ja. Varje parkeringstid ger exakt en kostnad.'),
                (b, 'Nej. Samma kostnad hör till flera parkeringstider.'))


def u_2_392(g):
    return en(
        [li(r'Beräkna \(f(3)\)', mt(r'f(3)=3^2+2\cdot3=15')),
         li(r'Beräkna \(f(1)\)', mt(r'f(1)=1^2+2\cdot1=3')),
         li(r'Ta skillnaden \(f(3)-f(1)\)', mt(r'15-3=12'))],
        '12')


def u_2_393(g):
    a = [li(r'Gå från \(x=3\) till grafen', p(r'Grafen går genom punkten \((3,5)\).'), mt(r'f(3)=5'))]
    b = [li(r'Ekvationen blir \(f(x)=5\)', p(r'Dra linjen \(y=5\). Den skär parabeln vid \(x=-1\) och \(x=3\).')),
         li(r'Symmetri kring \(x=1\)', p(r'\(-1\) och 3 ligger båda 2 steg från symmetrilinjen.'))]
    c = [li(r'Höjden 5 nås när det som står inuti \(f\) är \(-1\) eller 3', mt(r'x+2=-1'), mt(r'x+2=3')),
         li('Subtrahera 2', mt(r'x=-3'), mt(r'x=1'))]
    return delf(g, (a, r'\(f(3)=5\)'), (b, r'\(x=-1\) och \(x=3\)'), (c, r'\(x=-3\) och \(x=1\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
