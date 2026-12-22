r"""Kvalitetslyft fas 5, Ma2c: grafisk lösning av ekvationssystem, andra delen 1.675–1.683 och 1.983–1.992
(19 uppgifter, 2026-12-21).

Facit var ett eller två stycken (”Linjerna skär varandra i punkten (200, 200).”) eller hade mallrubrikerna
”Lösningen är skärningspunkten mellan linjerna” och ”Kontrollera genom att sätta in värdena i båda ekvationerna”
med \quad-rader. Nu säger rubriken var linjerna korsar varandra, och kontrollen sätter in punkten i en linje per
rad. Uppgifter med tre linjer säger vilken skärningspunkt som inte hör till systemet. Ledtrådar skriver \(x\) och
\(y\) som matematik, och i 1.992 förklarar det felaktiga alternativet varför. Linjerna i figurerna är kontrollerade
mot facit. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-grafisk-losning-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'grafisk_losning_ekvationssystem'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def xy(x, y):
    return rf'\(x={x}\) och \(y={y}\)'


def kontroll(rubrik, l1, y1, l2, y2):
    """Sätt in punkten i båda linjernas ekvationer."""
    return li(rubrik, p(rf'Linjen \({l1}\):'), mt(y1), p(rf'Linjen \({l2}\):'), mt(y2))


def u_1_675(g):
    return en(
        [li(r'Linjerna A och B korsar varandra vid 200 minuter',
            p(r'Från skärningspunkten rakt ner till minutaxeln: 200 min. Rakt åt vänster till kronaxeln: 200 kr.')),
         li(r'Kontroll: båda abonnemangen kostar 200 kr för 200 minuter',
            p(r'A börjar på 150 kr och ökar med 50 kr på 200 minuter. B börjar på 50 kr och ökar med 150 kr på '
              r'200 minuter.'),
            *rader(r'150+50=200', r'50+150=200'))],
        r'Efter 200 minuter. Då kostar båda abonnemangen 200 kr.',
        r'Var korsar linjerna varandra? Läs av antalet minuter på den vågräta axeln.')


def u_1_676(g):
    return en(
        [li(r'\(L_2\) och \(L_3\) korsar varandra i \((4,1)\)',
            p(r'\(L_1\) skär \(L_2\) i en annan punkt, \((2,3)\). Den hör inte till systemet.')),
         kontroll(r'Kontroll: \(L_2\) är \(y=-x+5\) och \(L_3\) är \(y=0{,}5x-1\)',
                  r'y=-x+5', r'y=-4+5=1', r'y=0{,}5x-1', r'y=0{,}5\cdot4-1=1')],
        xy(4, 1),
        r'Leta bara efter punkten där \(L_2\) och \(L_3\) möts. Den andra skärningspunkten hör till \(L_1\).')


def u_1_677(g):
    return en(
        [li(r'Skärningspunkten ligger 5 rutor åt höger och 8 rutor uppåt från origo',
            p(r'Varje ruta är 0,5.'), *rader(r'x=5\cdot0{,}5=2{,}5', r'y=8\cdot0{,}5=4')),
         kontroll(r'Kontroll: linjerna är \(y=2x-1\) och \(y=-x+6{,}5\)',
                  r'y=2x-1', r'y=2\cdot2{,}5-1=4', r'y=-x+6{,}5', r'y=-2{,}5+6{,}5=4')],
        xy('2{,}5', 4),
        r'Räkna rutorna noggrant. Varje ruta är 0,5.')


def u_1_678(g):
    return en(
        [li(r'Graferna A och B korsar varandra efter 6 timmar',
            p(r'Från skärningspunkten rakt ner till tidsaxeln: 6 h. Rakt åt vänster till höjdaxeln: 8 cm.')),
         li(r'Kontroll: A börjar på 20 cm och minskar 2 cm/h, B börjar på 14 cm och minskar 1 cm/h',
            *rader(r'20-2\cdot6=8', r'14-1\cdot6=8'))],
        r'Efter 6 h. Då är båda ljusen 8 cm höga.',
        r'Skärningspunktens värde på tidsaxeln är tiden, och värdet på höjdaxeln är höjden.')


def u_1_679(g):
    return en(
        [li(r'Den branta linjen skär \(y\)-axeln i \((0,-2)\) och stiger 2 steg per steg åt höger',
            mt(r'y=2x-2')),
         li(r'Den andra linjen skär \(y\)-axeln i \((0,3)\) och sjunker 1 steg på 2 steg åt höger',
            mt(r'y=-0{,}5x+3')),
         li(r'Kontroll: skärningspunkten \((2,2)\) ligger på båda linjerna',
            *rader(r'2\cdot2-2=2', r'-0{,}5\cdot2+3=2'))],
        r'\(y=2x-2\) och \(y=-0{,}5x+3\)',
        r'Läs av var varje linje skär \(y\)-axeln och hur mycket den stiger eller sjunker för varje steg åt '
        r'höger.')


def u_1_680(g):
    return en(
        [li(r'Skriv \(x+y=2\) på formen \(y=kx+m\)', mt(r'y=-x+2')),
         li(r'Dela \(2x+2y=10\) med 2 och skriv om', *rader(r'x+y=5', r'y=-x+5')),
         li(r'Samma \(k=-1\) men olika \(m\): linjerna är parallella',
            p(r'De skär aldrig varandra, vilket också syns i figuren.'))],
        r'Ingen lösning.',
        r'Skriv båda ekvationerna på formen \(y=kx+m\) och jämför \(k\) och \(m\).')


def u_1_681(g):
    return en(
        [li(r'En lösning ska ligga på båda linjerna',
            p(r'Det räcker inte att punkten stämmer i den ena ekvationen.')),
         kontroll(r'Sätt in \(x=4\) i båda ekvationerna',
                  r'y=0{,}5x+1', r'y=0{,}5\cdot4+1=3', r'y=-x+7', r'y=-4+7=3'),
         li(r'Båda ekvationerna ger \(y=3\)', p(r'Punkten \((4,3)\) ligger på båda linjerna, så Hugos avläsning '
                                              r'stämmer.'))],
        r'Insättning av \(x=4\) ger \(y=3\) i båda ekvationerna.',
        r'En lösning till systemet ska uppfylla båda ekvationerna.')


def u_1_682(g):
    return en(
        [li(r'Ingen lösning betyder parallella linjer som inte sammanfaller',
            p(r'Den nya linjen ska ha samma \(k=2\) som \(y=2x-3\), men ett annat \(m\).')),
         li(r'\(y=2x+1\) har \(k=2\) och \(m=1\)',
            p(r'Den är parallell med \(y=2x-3\) och ligger 4 steg högre. Linjen \(y=2x-3\) själv ger samma linje '
              r'och oändligt många lösningar.'))],
        r'\(y=2x+1\)',
        r'Vilken linje har samma lutning men skär \(y\)-axeln på ett annat ställe?')


def u_1_683(g):
    return en(
        [li(r'Skärningspunkten ligger på \(y=-x+8\) där \(x=3\)', mt(r'y=-3+8=5'),
            p(r'Punkten är \((3,5)\), vilket också syns i figuren.')),
         li(r'Punkten \((3,5)\) ska ligga på \(y=kx+2\)', *rader(r'5=3k+2', r'3k=3', r'k=1')),
         li(r'Kontroll: \(y=x+2\) ger \(y=5\) när \(x=3\)', mt(r'3+2=5'))],
        r'\(k=1\)',
        r'Bestäm först \(y\) i skärningspunkten. Sätt sedan in punkten i \(y=kx+2\).')


def u_1_983(g):
    return en(
        [li(r'Linjerna korsar varandra i \((2,3)\)',
            p(r'Rakt ner till \(x\)-axeln: \(x=2\). Rakt åt vänster till \(y\)-axeln: \(y=3\).')),
         kontroll(r'Kontroll: sätt in \(x=2\) i båda ekvationerna',
                  r'y=x+1', r'y=2+1=3', r'y=-x+5', r'y=-2+5=3')],
        xy(2, 3),
        r'Lösningen är punkten där linjerna korsar varandra.')


def u_1_984(g):
    return en(
        [li(r'Skärningspunkten ligger till vänster om \(y\)-axeln, i \((-1,1)\)',
            p(r'Rakt ner till \(x\)-axeln: \(x=-1\). Rakt åt höger till \(y\)-axeln: \(y=1\).')),
         kontroll(r'Kontroll: sätt in \(x=-1\) i båda ekvationerna',
                  r'y=-2x-1', r'y=-2\cdot(-1)-1=1', r'y=x+2', r'y=-1+2=1')],
        xy(-1, 1),
        r'Läs av \(x\) och \(y\) för skärningspunkten. Till vänster om \(y\)-axeln är \(x\) negativt.')


def u_1_985(g):
    return en(
        [li(r'Skärningspunkten ligger under \(x\)-axeln, i \((2,-2)\)',
            p(r'Rakt upp till \(x\)-axeln: \(x=2\). Rakt åt vänster till \(y\)-axeln: \(y=-2\).')),
         kontroll(r'Kontroll: sätt in \(x=2\) i båda ekvationerna',
                  r'y=x-4', r'y=2-4=-2', r'y=-0{,}5x-1', r'y=-0{,}5\cdot2-1=-2')],
        xy(2, -2),
        r'Lösningen är punkten där linjerna möts. Under \(x\)-axeln är \(y\) negativt.')


def u_1_986(g):
    return en(
        [li(r'Alla punkter på den lodräta linjen har \(x=-2\)',
            p(r'Alla punkter på den vågräta linjen har \(y=3\).')),
         li(r'Skärningspunkten ligger på båda linjerna och har båda koordinaterna', mt(r'(-2,3)'))],
        xy(-2, 3),
        r'Den ena linjen har alltid \(x=-2\), den andra alltid \(y=3\).')


def u_1_987(g):
    return en(
        [li(r'Båda linjerna har \(k=1\) men olika \(m\), 3 och \(-1\)',
            p(r'Linjerna är parallella och skär aldrig varandra. Ingen punkt ligger på båda.')),
         li(r'Kontroll med algebra: \(x+3=x-1\)', mt(r'3=-1'), p(r'Likheten stämmer aldrig, vilket \(x\) som helst.'))],
        r'Ingen lösning.',
        r'Skär linjerna varandra någonstans? Jämför lutningarna.')


def u_1_988(g):
    return en(
        [li(r'Leta efter kolumnen där båda linjerna har samma \(y\)',
            p(r'När \(x=2\) har båda linjerna \(y=5\). Där korsar linjerna varandra.')),
         li(r'Kontroll med ekvationerna', *rader(r'2\cdot2+1=5', r'-2+7=5'))],
        xy(2, 5),
        r'Leta efter kolumnen där båda \(y\)-värdena är lika.')


def u_1_989(g):
    return en(
        [li(r'\(L_1\) och \(L_3\) korsar varandra i \((-3,2)\)',
            p(r'\(L_2\) skär de andra linjerna i andra punkter, till exempel \(L_1\) i \((-2,3)\). De punkterna hör '
              r'inte till systemet.')),
         kontroll(r'Kontroll: \(L_1\) är \(y=x+5\) och \(L_3\) är \(y=-2x-4\)',
                  r'y=x+5', r'y=-3+5=2', r'y=-2x-4', r'y=-2\cdot(-3)-4=2')],
        xy(-3, 2),
        r'Leta bara efter punkten där \(L_1\) och \(L_3\) möts.')


def u_1_990(g):
    return en(
        [li(r'Linjerna möts i \((2,1)\)',
            p(r'Rakt ner till \(x\)-axeln: \(x=2\). Rakt åt vänster till \(y\)-axeln: \(y=1\).')),
         kontroll(r'Kontroll: sätt in \(x=2\) i båda ekvationerna',
                  r'y=2x-3', r'y=2\cdot2-3=1', r'y=-x+3', r'y=-2+3=1')],
        xy(2, 1),
        r'Var korsar linjerna varandra? Läs av båda koordinaterna.')


def u_1_991(g):
    return en(
        [li(r'Punkten \((4,-1)\) ligger på båda linjerna',
            p(r'Därför uppfyller \(x=4\) och \(y=-1\) båda ekvationerna samtidigt. Det är systemets lösning.')),
         li(r'I \((4,-1)\) står \(x\) först och \(y\) sedan',
            p(r'\(x=-1\) och \(y=4\) vore en annan punkt, \((-1,4)\).'))],
        r'\(x=4\) och \(y=-1\) är systemets lösning.',
        r'Vad gäller för en punkt som ligger på båda linjerna?')


def u_1_992(g):
    alt = [dict(a, kommentar=r'3 · 2 − 2 = 4 och 2 + 2 = 4, så båda ekvationerna stämmer.')
           if a.get('kommentar') == 'Räkna igen.' else a for a in g['alternativ']]
    assert alt != g['alternativ']
    return en(
        [kontroll(r'Sätt in \(x=2\) i båda ekvationerna och jämför med \(y=4\)',
                  r'y=3x-2', r'y=3\cdot2-2=4', r'y=x+2', r'y=2+2=4'),
         li(r'Båda ekvationerna ger \(y=4\)',
            p(r'Punkten \((2,4)\) ligger på båda linjerna, så Leos avläsning stämmer.'))],
        r'Ja. Punkten \((2,4)\) uppfyller båda ekvationerna.',
        r'Sätt in \(x=2\) och \(y=4\) i båda ekvationerna.',
        alternativ=alt)


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
