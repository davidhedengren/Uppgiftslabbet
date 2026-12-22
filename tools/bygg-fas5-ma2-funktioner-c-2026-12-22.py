r"""Kvalitetslyft fas 5, Ma2c: funktionsskrivsatt_rep, tredje delen 2.394–2.407 (14 uppgifter, 2026-12-22).

Facit hade ⇒ i raderna (2.394, 2.395, 2.398, 2.400), löpande stycken utan rubriker (2.396, 2.399, 2.403, 2.405,
2.406, 2.407) eller rubriker med matematiken som vanlig text och ”vågräta”, ”lodrätt” och ”alltså” (2.395, 2.397,
2.402, 2.404). Delkorten i 2.407 hade inga ledtrådar. Nu har varje facit steg med rubriker för uppgiften och formler i
matematikläge. Graferna är avlästa i figurerna: \(4-x\) i 2.395, \(x+1\) i 2.397, \(|x|-1\) i 2.399, \(4-2x\) i
2.402 och \(|x-1|+1\) i 2.404. ”Dessutom” i 2.397 och 2.407 och ”alltså” i svaret till 2.403 är borta. 2.395 har
tre delar i huvudfacit men två delkort (c är en förklaring). Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-funktioner-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit, delad  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'funktionsskrivsatt_rep'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def byt(text, gammal, ny):
    assert text.count(gammal) == 1, gammal
    return text.replace(gammal, ny)


def u_2_394(g):
    return en(
        [li(r'Sätt \(3x-7=11\)', p('Addera 7 till båda leden.'), mt(r'3x=18')),
         li('Dela med 3', mt(r'x=6'), p(r'Kontroll: \(h(6)=18-7=11\).'))],
        r'\(x=6\)', ledtrad=r'Sätt \(3x-7=11\) och lös ekvationen.')


def u_2_395(g):
    a = [li(r'Grafen har höjden 2 vid \(x=2\)', p(r'Grafen går genom \((2,2)\), så \(f(2)=2\).')),
         li(r'Det som står inuti \(f\) ska vara 2', mt(r'x+1=2'), mt(r'x=1'))]
    b = [li(r'Grafen skär \(x\)-axeln vid \(x=4\)', p(r'Där är \(f(4)=0\).')),
         li(r'Det som står inuti \(f\) ska vara 4', mt(r'2x=4'), mt(r'x=2'))]
    c = [li('Läs av grafen med hela uttrycket inuti parentesen',
            p(r'Läs först vilket tal inuti \(f\) som ger det sökta funktionsvärdet. Sätt sedan \(x+1\) eller \(2x\) '
              r'lika med det talet och lös ut \(x\).'))]
    fa = facit(a, r'\(x=1\)')
    fb = facit(b, r'\(x=2\)')
    la = r'Vilket tal inuti \(f\) ger höjden 2? Hela uttrycket \(x+1\) ska vara lika med det talet.'
    lb = r'Var har grafen höjden 0? Hela uttrycket \(2x\) ska vara lika med det \(x\)-värdet.'
    return dict(s=delad([fa, fb, facit(c, r'Läs av vilket tal inuti \(f\) som ger funktionsvärdet och sätt uttrycket '
                                          r'lika med det.')]),
                ledtrad=f'<p><strong>a)</strong> {la}</p><p><strong>b)</strong> {lb}</p>',
                delar=[dict(s=fa, ledtrad=p(la)), dict(s=fb, ledtrad=p(lb))])


def u_2_396(g):
    return en(
        [li(r'Riktningskoefficienten: \(k=\frac{19-7}{6-2}\)', mt(r'k=\frac{12}{4}=3')),
         li(r'Bestäm \(m\) med \(f(2)=7\)', mt(r'3\cdot2+m=7'), mt(r'm=1'), p(r'Funktionen är \(f(x)=3x+1\).')),
         li(r'Beräkna \(f(10)\)', mt(r'f(10)=3\cdot10+1=31'))],
        r'\(f(10)=31\)',
        ledtrad=r'Bestäm \(k\) med hjälp av \(f(2)\) och \(f(6)\). Du kan också räkna med hur mycket \(f\) ökar per steg.')


def u_2_397(g):
    a = [li(r'Gå från \(x=2\) till linjen', p(r'Linjen går genom \((2,3)\).'), mt(r'f(2)=3'))]
    b = [li(r'Den inre funktionen först: \(f(2)=3\)', mt(r'g(3)=2\cdot3-3=3'))]
    c = [li(r'Vilket tal inuti \(f\) ger 4?', p(r'Linjen går genom \((3,4)\), så \(f(3)=4\).')),
         li(r'Då ska \(g(x)=3\)', mt(r'2x-3=3'), mt(r'2x=6'), mt(r'x=3'))]
    d = delf(g, (a, r'\(f(2)=3\)', r'Gå från \(x=2\) på \(x\)-axeln till linjen och läs av höjden.'),
             (b, r'\(g(f(2))=3\)', r'Sätt in värdet \(f(2)\) i \(g(x)=2x-3\).'),
             (c, r'\(x=3\)', r'Läs av vilket \(x\) som ger \(f(x)=4\). Hela \(g(x)\) ska vara lika med det talet.'))
    d['t'] = byt(g['t'], r'Dessutom är \(g(x)=2x-3\).', r'Funktionen \(g\) är \(g(x)=2x-3\).')
    return d


def u_2_398(g):
    return en(
        [li(r'Nollställen: sätt \(x^2-16=0\)', mt(r'x^2=16')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{16}\)', mt(r'x=\pm4'), p(r'Kontroll: \((-4)^2-16=0\).'))],
        r'\(x=-4\) eller \(x=4\)', ledtrad=r'Sätt \(h(x)=0\) och lös \(x^2=16\). Hur många tal har kvadraten 16?')


def u_2_399(g):
    return en(
        [li(r'Sätt \(u=f(x)\). Då ska \(f(u)=1\)', p(r'Grafen har höjden 1 vid \(x=-2\) och \(x=2\).'),
            mt(r'u=-2\ \text{eller}\ u=2')),
         li(r'Lös \(f(x)=-2\)', p(r'Grafens lägsta punkt är \((0,-1)\), så den når aldrig höjden \(-2\).')),
         li(r'Lös \(f(x)=2\)', p(r'Grafen har höjden 2 vid \(x=-3\) och \(x=3\).')),
         li(r'Kontroll: \(f(3)=2\) och \(f(2)=1\)', p('Lösningen stämmer.'))],
        r'\(x=-3\) eller \(x=3\)',
        ledtrad=r'Arbeta baklänges. Vilka tal \(u\) ger \(f(u)=1\)? Lös sedan \(f(x)=u\) för vart och ett.')


def u_2_400(g):
    return en(
        [li(r'Sätt \(5-2x=-9\)', p('Subtrahera 5 från båda leden.'), mt(r'-2x=-14')),
         li(r'Dela med \(-2\)', mt(r'x=7'), p(r'Kontroll: \(5-2\cdot7=-9\).'))],
        r'\(x=7\)', ledtrad=r'Sätt \(5-2x=-9\) och lös ekvationen. Var noga med tecknen.')


def u_2_401(g):
    a = [li(r'\(x=4\) ligger utanför figuren, så använd formeln', mt(r'f(4)=4^2+2'), mt(r'=16+2=18'))]
    b = [li(r'Sätt \(x^2+2=18\)', mt(r'x^2=16')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{16}\)', mt(r'x=\pm4'), p(r'Både 4 och \(-4\) har kvadraten 16.'))]
    return delf(g, (a, r'\(f(4)=18\)', r'Punkten med \(x=4\) syns inte i figuren. Använd formeln \(f(x)=x^2+2\).'),
                (b, r'\(x=-4\) och \(x=4\)', r'Sätt \(x^2+2=18\). Ett positivt och ett negativt tal kan ha samma kvadrat.'))


def u_2_402(g):
    a = [li(r'\(x=0\) ligger på \(y\)-axeln', p(r'Linjen skär \(y\)-axeln i \((0,4)\).'), mt(r'f(0)=4'))]
    b = [li(r'Gå från \(x=2\) till linjen', p(r'Linjen skär \(x\)-axeln i \((2,0)\), så höjden är 0.'), mt(r'f(2)=0'))]
    c = [li(r'Dra linjen \(y=6\)', p(r'Den skär grafen i \((-1,6)\).')),
         li(r'Svaret är \(x\)-koordinaten', mt(r'x=-1'), p('Ekvationen frågar efter \\(x\\), inte efter höjden.'))]
    return delf(g, (a, r'\(f(0)=4\)', r'Var ligger \(x=0\) i koordinatsystemet?'),
                (b, r'\(f(2)=0\)', r'Gå från \(x=2\) till linjen. Vilken höjd har en punkt på \(x\)-axeln?'),
                (c, r'\(x=-1\)', r'Börja vid 6 på \(y\)-axeln, gå till linjen och läs av \(x\).'))


def u_2_403(g):
    return en(
        [li(r'Paren med \(x=-1\) måste ha samma \(y\)', mt(r'a-1=2'), mt(r'a=3')),
         li(r'Sätt in \(a=3\) i de andra paren', mt(r'(a,5)=(3,5)'), mt(r'(3,a+3)=(3,6)')),
         li(r'\(x=3\) får två olika \(y\)', p(r'Med \(a=3\) ger \(x=3\) både \(y=5\) och \(y=6\). Andra värden på '
                                              r'\(a\) ger två olika \(y\) för \(x=-1\).'))],
        r'Det finns inget värde på \(a\) som gör att \(y\) kan beskrivas som en funktion av \(x\).',
        ledtrad=r'Två par med samma \(x\) måste ha samma \(y\). Vilket \(a\) krävs för \(x=-1\)? Kontrollera sedan '
                r'de andra paren.')


def u_2_404(g):
    a = [li(r'Gå från \(x=1\) till grafen', p(r'Grafens spets ligger i \((1,1)\).'), mt(r'f(1)=1'))]
    b = [li(r'Gå från \(x=4\) till den högra grenen', p(r'Grafen går genom \((4,4)\).'), mt(r'f(4)=4'))]
    c = [li(r'Dra linjen \(y=3\)', p(r'Den skär den vänstra grenen vid \(x=-1\) och den högra vid \(x=3\).')),
         li(r'Symmetri kring \(x=1\)', p(r'Både \(-1\) och 3 ligger 2 steg från spetsen.'))]
    return delf(g, (a, r'\(f(1)=1\)', r'Läs av höjden där \(x=1\).'),
                (b, r'\(f(4)=4\)', r'Gå från \(x=4\) till den högra grenen och läs av höjden.'),
                (c, r'\(x=-1\) och \(x=3\)', r'Grafen har två grenar. Leta efter höjden 3 på båda.'))


def u_2_405(g):
    return en(
        [li(r'En funktion: varje \(x\) ger exakt ett \(y\)', p(r'En formel som ger två värden för samma \(x\) är ingen '
                                                               r'funktion av \(x\).')),
         li(r'Exempel: \(x=y^2\) med \(x=4\)', mt(r'y^2=4'), mt(r'y=2\ \text{eller}\ y=-2'),
            p(r'Samma \(x\) ger två \(y\), så formeln beskriver inte \(y\) som en funktion av \(x\).'))],
        r'Till exempel \(x=y^2\), där \(x=4\) ger både \(y=2\) och \(y=-2\).',
        ledtrad=r'Leta efter en formel där samma \(x\) kan ge två olika \(y\). Tänk på kvadrater.')


def u_2_406(g):
    return en(
        [li(r'Varje första tal ska ha exakt ett värde: \(1\to4\), \(2\to4\), \(3\to7\), \(4\to9\)',
            p('Inget första tal står två gånger.')),
         li('Två tal får ge samma värde', p(r'Att både 1 och 2 ger 4 är tillåtet. Det som inte får hända är att ett '
                                             'tal ger två olika värden.'))],
        'Ja. Varje första tal har exakt ett värde.')


def u_2_407(g):
    a = [li(r'\(g(2)=3\), så \(f(g(2))=f(3)\)', mt(r'3a+b=11')),
         li(r'\(f(1)=a+b\), så \(g(f(1))=2(a+b)-1\)', mt(r'2(a+b)-1=9'), mt(r'a+b=5')),
         li('Subtrahera ekvationerna', mt(r'(3a+b)-(a+b)=11-5'), mt(r'2a=6'), mt(r'a=3'),
            p(r'Då är \(b=5-3=2\).'))]
    b = [li(r'Den inre funktionen först: \(g(5)=2\cdot5-1=9\)', mt(r'f(9)=3\cdot9+2'), mt(r'=29'))]
    d = delf(g, (a, r'\(a=3\) och \(b=2\)', r'Räkna ut \(g(2)\) först. Varje villkor ger en ekvation i \(a\) och \(b\).'),
             (b, '29', r'Räkna ut \(g(5)\) och sätt in resultatet i \(f(x)=3x+2\).'))
    d['t'] = byt(g['t'], r'Dessutom är \(f(g(2))=11\)', r'Det gäller att \(f(g(2))=11\)')
    d['delar'][0]['t'] = byt(g['spelDelar'][0]['t'], r'Dessutom är \(f(g(2))=11\)', r'Det gäller att \(f(g(2))=11\)')
    return d


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
