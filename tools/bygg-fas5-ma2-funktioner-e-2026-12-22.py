r"""Kvalitetslyft fas 5, Ma2c: funktionsskrivsatt_rep, femte delen 2.422–2.431 (10 uppgifter, 2026-12-22).

2.423 hade löpande stycken utan rubriker. Övriga hade rubriker, men matematiken stod som vanlig text (”f(0) = 2”,
”x = −3”) med ”vågräta”, ”lodräta” och ”Alltså”, och 2.426 hade ⇒. Delkortsledtrådarna sa till exempel ”x = 0
motsvarar y-axeln”. Nu har varje facit steg med rubriker för uppgiften och formler i matematikläge, och delkorten
har nya ledtrådar. Graferna är avlästa i figurerna: i 2.423 är grafen en parabel genom \((0,2)\), \((1,-1)\),
\((2,-1)\) och \((3,2)\), i 2.425 en bruten linje genom \((-4,1)\), \((-2,4)\), \((0,2)\), \((2,5)\) och \((4,3)\),
i 2.427 linjen \(x+2\), i 2.429 \(|x-1|+1\), i 2.430 linjen \(3x-1\) och i 2.431 en kurva genom \((0,1)\) och
\((2,3)\). Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-funktioner-e-2026-12-22.py [--skriv]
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


def u_2_422(g):
    return en(
        [li(r'Funktionsvärdet när \(x=5\) skrivs \(f(5)\)', p(r'Talet inuti parentesen är \(x\)-värdet, och det som '
                                                               'står efter likhetstecknet är funktionsvärdet.')),
         li(r'Kontroll med formeln: \(3\cdot5+2=17\)', mt(r'f(5)=17'))],
        r'\(f(5)=17\)', ledtrad=r'Skriv \(x\)-värdet 5 inuti parentesen och funktionsvärdet efter likhetstecknet.')


def u_2_423(g):
    a = [li(r'\(x=0\) ligger på \(y\)-axeln', p(r'Grafen skär \(y\)-axeln i \((0,2)\).'), mt(r'f(0)=2'))]
    b = [li(r'Den inre funktionen först: \(f(0)=2\)', mt(r'f(f(0))=f(2)')),
         li(r'Gå från \(x=2\) till grafen', p(r'Grafen går genom \((2,-1)\).'), mt(r'f(2)=-1'))]
    return dict(delf(g, (a, r'\(2\)'), (b, r'\(-1\)')),
                ledtrad=p(r'Läs av \(f(0)\) först. Använd sedan svaret som det nya talet inuti \(f\).'))


def u_2_424(g):
    return en(
        [li(r'Kvadrera: \(x\to x^2\)', p(r'Det inmatade talet kallas \(x\).')),
         li(r'Addera 5: \(x^2\to x^2+5\)', p(r'Kontroll: talet 3 ger \(3^2+5=14\).'))],
        r'\(f(x)=x^2+5\)', ledtrad=r'Kalla det inmatade talet \(x\). Kvadrera först och lägg sedan till 5.')


def u_2_425(g):
    a = [li(r'\(x=0\) ligger på \(y\)-axeln', p(r'Grafen skär \(y\)-axeln i \((0,2)\).'), mt(r'f(0)=2'))]
    b = [li(r'Gå från \(x=2\) till grafen', p(r'Den högra toppen ligger i \((2,5)\).'), mt(r'f(2)=5'))]
    c = [li(r'Dra linjen \(y=5\)', p(r'Den når grafen bara i toppen \((2,5)\). Den vänstra toppen ligger på höjden 4.')),
         li(r'Svaret är \(x\)-koordinaten', mt(r'x=2'))]
    return delf(g, (a, r'\(f(0)=2\)', r'Var ligger \(x=0\) i koordinatsystemet?'),
                (b, r'\(f(2)=5\)', r'Gå från \(x=2\) på \(x\)-axeln till grafen och läs av höjden.'),
                (c, r'\(x=2\)', r'Börja vid 5 på \(y\)-axeln och leta längs hela grafen efter punkter med den höjden.'))


def u_2_426(g):
    a = [li(r'Sätt in \(x=2\)', mt(r'f(2)=-4\cdot2+9'), mt(r'=-8+9=1'))]
    b = [li(r'Sätt in \(x=-1\): minus gånger minus blir plus', mt(r'f(-1)=-4\cdot(-1)+9'), mt(r'=4+9=13'))]
    c = [li(r'Sätt \(-4x+9=5\)', p('Subtrahera 9 från båda leden.'), mt(r'-4x=-4')),
         li(r'Dela med \(-4\)', mt(r'x=1'), p(r'Kontroll: \(f(1)=-4+9=5\).'))]
    return delf(g, (a, r'\(f(2)=1\)', r'Byt \(x\) mot 2 i \(-4x+9\).'),
                (b, r'\(f(-1)=13\)', r'Byt \(x\) mot \((-1)\). Vad blir produkten av två negativa tal?'),
                (c, r'\(x=1\)', r'Här är funktionsvärdet känt. Sätt \(-4x+9=5\) och lös ekvationen.'))


def u_2_427(g):
    a = [li(r'Gå från \(x=2\) till linjen', p(r'Linjen går genom \((2,4)\).'), mt(r'f(2)=4'))]
    b = [li(r'Gå från \(x=-3\) till linjen', p(r'Linjen går genom \((-3,-1)\), under \(x\)-axeln.'), mt(r'f(-3)=-1'))]
    c = [li(r'Dra linjen \(y=5\)', p(r'Den skär grafen i \((3,5)\).')),
         li(r'Svaret är \(x\)-koordinaten', mt(r'x=3'))]
    return delf(g, (a, r'\(f(2)=4\)', r'Gå från \(x=2\) på \(x\)-axeln till linjen och läs av höjden.'),
                (b, r'\(f(-3)=-1\)', r'Leta upp \(-3\) på \(x\)-axeln och gå till linjen. Höjden kan vara negativ.'),
                (c, r'\(x=3\)', r'Här är funktionsvärdet känt. Börja vid 5 på \(y\)-axeln och läs av \(x\).'))


def u_2_428(g):
    a = [li(r'Leta upp \(x=3\) i tabellen', p(r'Under 3 står funktionsvärdet \(-1\).'), mt(r'f(3)=-1'))]
    b = [li(r'Leta upp funktionsvärdet 4', p(r'Värdet 4 står under \(x=0\).'), mt(r'f(0)=4'))]
    c = [li(r'Indata 5 inuti parentesen, utdata 6 efter likhetstecknet', mt(r'f(5)=6'))]
    return delf(g, (a, r'\(f(3)=-1\)', r'Leta upp 3 bland \(x\)-värdena och läs av funktionsvärdet under.'),
                (b, r'\(x=0\)', r'Leta den här gången upp 4 bland funktionsvärdena och läs av \(x\).'),
                (c, r'\(f(5)=6\)', r'Talet inuti parentesen är \(x\). Funktionsvärdet står efter likhetstecknet.'))


def u_2_429(g):
    a = [li(r'Gå från \(x=1\) till grafen', p(r'Grafens spets ligger i \((1,1)\).'), mt(r'f(1)=1'))]
    b = [li(r'Dra linjen \(y=3\)', p(r'Den skär den vänstra grenen vid \(x=-1\) och den högra vid \(x=3\).')),
         li(r'Symmetri kring \(x=1\)', p(r'Båda ligger 2 steg från spetsen.'))]
    return delf(g, (a, r'\(f(1)=1\)', r'Leta upp punkten på grafen där \(x=1\).'),
                (b, r'\(x=-1\) och \(x=3\)', r'Samma funktionsvärde kan finnas på båda sidor om spetsen.'))


def u_2_430(g):
    a = [li(r'Gå från \(x=1\) till linjen', p(r'Linjen går genom \((1,2)\).'), mt(r'f(1)=2'),
            p(r'Kontroll med formeln: \(3\cdot1-1=2\).'))]
    b = [li(r'\(x=4\) ligger utanför figuren, så använd formeln', mt(r'f(4)=3\cdot4-1'), mt(r'=12-1=11'))]
    return delf(g, (a, r'\(f(1)=2\)', r'Gå från \(x=1\) på \(x\)-axeln till linjen och läs av höjden.'),
                (b, r'\(f(4)=11\)', r'Punkten syns inte i figuren. Använd formeln \(f(x)=3x-1\).'))


def u_2_431(g):
    a = [li(r'\(x=0\) ligger på \(y\)-axeln', p(r'Kurvan skär \(y\)-axeln i \((0,1)\).'), mt(r'f(0)=1'))]
    b = [li(r'Gå från \(x=2\) till kurvan', p(r'Kurvan går genom \((2,3)\).'), mt(r'f(2)=3'))]
    return delf(g, (a, r'\(f(0)=1\)', r'Var ligger \(x=0\) i koordinatsystemet?'),
                (b, r'\(f(2)=3\)', r'Gå från \(x=2\) till kurvan och sedan rakt åt sidan mot \(y\)-axeln.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
