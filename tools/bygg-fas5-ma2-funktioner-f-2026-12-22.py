r"""Kvalitetslyft fas 5, Ma2c: funktionsskrivsatt_rep, sjätte delen 2.432–2.439 och 2.530–2.593 (15 uppgifter,
2026-12-22). Området klart.

Rubrikerna var mallfraser som återkom i många kort (”Sätt in x-värdet i funktionsuttrycket”, ”Sätt
funktionsuttrycket lika med 9”, ”Punkten \((x,\,f(x))\) ligger på grafen”). Matematiken stod som vanlig text
(”x = 6”, ”f(−1) = 1”) med ”vågrät”, ”lodrät” och ⇒, och 2.436 saknade ledtrådar i delkorten. Nu har varje facit
egna rubriker för uppgiften, formler i matematikläge och en kontroll där den hjälper. Graferna är avlästa i
figurerna: i 2.434 är kurvan genom \((-1,1)\), \((0,2)\) och \((1,3)\), i 2.437 är grafen \(x^2\) och i 2.439
linjen \(1-2x\). 2.550 och 2.592 är lika uppgifter. De har olika metoder: 2.550 löses baklänges genom
talmaskinen, 2.592 med en ekvation. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-funktioner-f-2026-12-22.py [--skriv]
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


def u_2_432(g):
    a = [li(r'I \(f(6)=14\) är 6 det \(x\) som sätts in', p(r'Funktionsvärdet 14 är det som kommer ut.'),
            p(r'När \(x=6\) är funktionsvärdet 14.'))]
    b = [li(r'\(x\)-koordinat 6 och \(y\)-koordinat 14', p(r'På grafen till \(y=f(x)\) är \(y\) funktionsvärdet.'),
            mt(r'(6,14)'))]
    return delf(g, (a, r'När \(x=6\) är funktionsvärdet 14.', r'I \(f(6)=14\) är 6 talet som sätts in och 14 '
                                                                 'funktionsvärdet.'),
                (b, r'\((6,14)\)', r'På grafen är talet som sätts in \(x\)-koordinat och funktionsvärdet \(y\)-koordinat.'))


def u_2_433(g):
    a = [li(r'Sätt in \(x=-2\): minus gånger minus blir plus', mt(r'f(-2)=5-3\cdot(-2)'), mt(r'=5+6=11'))]
    b = [li(r'Sätt in \(x=4\): multiplicera först', mt(r'f(4)=5-3\cdot4'), mt(r'=5-12=-7'))]
    c = [li(r'Sätt \(5-3x=2\)', p('Subtrahera 5 från båda leden.'), mt(r'-3x=-3')),
         li(r'Dela med \(-3\)', mt(r'x=1'), p(r'Kontroll: \(f(1)=5-3=2\).'))]
    return delf(g, (a, r'\(f(-2)=11\)', r'Skriv \((-2)\) med parentes. Vilket tecken får \(-3\cdot(-2)\)?'),
                (b, r'\(f(4)=-7\)', r'Räkna ut \(3\cdot4\) innan du subtraherar från 5.'),
                (c, r'\(x=1\)', r'Här är funktionsvärdet känt. Sätt \(5-3x=2\) och lös ekvationen.'))


def u_2_434(g):
    a = [li(r'Gå från \(x=-1\) till kurvan', p(r'Kurvan går genom \((-1,1)\).'), mt(r'f(-1)=1'))]
    b = [li(r'Gå från \(x=1\) till kurvan', p(r'Kurvan går genom \((1,3)\).'), mt(r'f(1)=3'))]
    c = [li(r'Dra linjen \(y=2\)', p(r'Kurvan stiger hela tiden och skär linjen bara i \((0,2)\).')),
         li(r'Svaret är \(x\)-koordinaten', mt(r'x=0'))]
    return delf(g, (a, r'\(f(-1)=1\)', r'Leta upp \(-1\) på \(x\)-axeln och gå till kurvan.'),
                (b, r'\(f(1)=3\)', r'Gå från \(x=1\) till kurvan och läs av höjden.'),
                (c, r'\(x=0\)', r'Här är funktionsvärdet känt. Börja vid 2 på \(y\)-axeln och läs av \(x\).'))


def u_2_435(g):
    return en(
        [li(r'En funktion: varje temperatur ska ge exakt ett motstånd', p('Temperaturen är indata och motståndet utdata.')),
         li(r'Varje temperatur har ett motstånd: \(5\to120\), \(10\to115\), \(15\to110\), \(20\to105\)',
            p('Ingen temperatur står två gånger, så motståndet är en funktion av temperaturen.'))],
        'Ja')


def u_2_436(g):
    a = [li(r'Leta upp \(x=2\) i tabellen', p(r'Under 2 står \(-3\).'), mt(r'f(2)=-3'))]
    b = [li(r'Leta upp funktionsvärdet 1', p(r'Värdet 1 står under \(x=0\).'), mt(r'f(0)=1'))]
    c = [li(r'\(f(-3)=6\) ger punkten \((-3,6)\)', p(r'Talet inuti parentesen är \(x\)-koordinaten och funktionsvärdet '
                                                       r'är \(y\)-koordinaten.'))]
    return delf(g, (a, r'\(-3\)', r'Leta upp 2 bland \(x\)-värdena och läs av funktionsvärdet under.'),
                (b, r'\(x=0\)', r'Leta den här gången upp 1 bland funktionsvärdena och läs av \(x\).'),
                (c, r'\((-3,6)\)', r'Talet inuti parentesen blir \(x\)-koordinat och funktionsvärdet \(y\)-koordinat.'))


def u_2_437(g):
    a = [li(r'Gå från \(x=-2\) till parabeln', p(r'Parabeln går genom \((-2,4)\).'), mt(r'f(-2)=4'))]
    b = [li(r'Parabelns lägsta punkt är origo', p(r'Grafen går genom \((0,0)\).'), mt(r'f(0)=0'))]
    c = [li(r'Dra linjen \(y=4\)', p(r'Den skär parabeln i \((-2,4)\) och \((2,4)\).'), mt(r'x=-2'), mt(r'x=2')),
         li(r'Symmetri kring \(y\)-axeln', p(r'\(2\) och \(-2\) ligger lika långt från \(y\)-axeln.'))]
    return delf(g, (a, r'\(f(-2)=4\)', r'Leta upp \(-2\) på \(x\)-axeln och gå till parabeln.'),
                (b, r'\(f(0)=0\)', r'Var skär parabeln \(y\)-axeln?'),
                (c, r'\(x=-2\) och \(x=2\)', r'Leta efter höjden 4 på båda sidor om \(y\)-axeln.'))


def u_2_438(g):
    return en(
        [li(r'Antalet biljetter står inuti parentesen: \(n=4\)', p('Priset 360 kr är funktionsvärdet.')),
         li(r'Skriv \(P(4)\) lika med priset', mt(r'P(4)=360'))],
        r'\(P(4)=360\)',
        ledtrad=r'Sätt antalet biljetter inuti parentesen i \(P(n)\) och priset efter likhetstecknet.')


def u_2_439(g):
    a = [li(r'\(x=0\) ligger på \(y\)-axeln', p(r'Linjen skär \(y\)-axeln i \((0,1)\).'), mt(r'f(0)=1'))]
    b = [li(r'Dra linjen \(y=3\)', p(r'Den skär grafen i \((-1,3)\).')),
         li(r'Svaret är \(x\)-koordinaten', mt(r'x=-1'))]
    return delf(g, (a, r'\(f(0)=1\)', r'Var ligger alla punkter med \(x=0\)?'),
                (b, r'\(x=-1\)', r'Börja vid 3 på \(y\)-axeln, gå till linjen och läs av \(x\).'))


def u_2_530(g):
    return en(
        [li(r'Byt \(x\) mot \((-2)\) i \(3x+4\)', mt(r'f(-2)=3\cdot(-2)+4')),
         li(r'\(3\cdot(-2)=-6\)', mt(r'f(-2)=-6+4=-2'))],
        r'\(-2\)')


def u_2_550(g):
    return en(
        [li(r'Funktionen \(2x+1\) dubblar och lägger till 1', p('Gå baklänges från 7: dra bort 1 och halvera.')),
         li(r'Baklänges: \(7-1=6\) och \(\frac{6}{2}=3\)', mt(r'x=3')),
         li(r'Kontroll: \(f(3)=2\cdot3+1=7\)', p('Lösningen stämmer.'))],
        r'\(x=3\)', ledtrad=r'Vilket tal ska dubbleras och få 1 adderat för att bli 7? Du kan också lösa \(2x+1=7\).')


def u_2_589(g):
    return en(
        [li(r'Byt \(x\) mot 2 i \(3x+4\)', mt(r'f(2)=3\cdot2+4')),
         li('Multiplicera först, addera sedan', mt(r'f(2)=6+4=10'))],
        '10', ledtrad=r'Byt \(x\) mot 2 i hela uttrycket \(3x+4\).')


def u_2_590(g):
    return en(
        [li(r'I \(f(4)=9\) är 4 talet inuti parentesen', p(r'Det är \(x\)-värdet.')),
         li(r'9 står efter likhetstecknet', p(r'Det är funktionsvärdet. Punkten \((4,9)\) ligger på grafen.'))],
        r'När \(x=4\) är funktionsvärdet 9.')


def u_2_591(g):
    return en(
        [li(r'Leta upp \(x=3\) i tabellen', p('Under 3 står funktionsvärdet 8.')),
         li(r'Skriv som funktionsvärde', mt(r'f(3)=8'))],
        r'\(f(3)=8\)', ledtrad=r'Leta upp \(x=3\) i den övre raden och läs av talet under.')


def u_2_592(g):
    return en(
        [li(r'Ekvationen \(2x+1=9\)', p('Subtrahera 1 från båda leden.'), mt(r'2x=8')),
         li('Dela med 2', mt(r'x=4'), p(r'Kontroll: \(f(4)=2\cdot4+1=9\).'))],
        r'\(x=4\)', ledtrad=r'Sätt \(2x+1\) lika med 9 och lös ekvationen.')


def u_2_593(g):
    return en(
        [li(r'Den inre funktionen först: \(g(2)=2\cdot2\)', mt(r'g(2)=4')),
         li(r'Sätt in 4 i \(f(x)=x+3\)', mt(r'f(g(2))=f(4)'), mt(r'=4+3=7'))],
        '7', ledtrad=r'Räkna ut \(g(2)\) först. Sätt sedan in resultatet i \(f\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
