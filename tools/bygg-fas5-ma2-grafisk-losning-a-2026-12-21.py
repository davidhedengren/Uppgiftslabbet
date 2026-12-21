r"""Kvalitetslyft fas 5, Ma2c: grafisk lösning av ekvationssystem, första delen 1.28–1.342 (20 uppgifter, 2026-12-21).

Facit var korta stycken (”Läs av punktens x-värde och y-värde på axlarna”), ⇒-kedjor och samma GeoGebra-stycke i
uppgifter som inte tillåter GeoGebra. Nu är facit steglistor där rubriken säger vilken punkt som läses av och hur,
och en kontroll sätter in punkten i båda linjernas ekvationer, avlästa i figuren. Uppgifter med a) och b) har ett
facit per del. 1.217 har fått ett sammanhang (två mobilabonnemang), och i 1.342 står avrundningen i
kgInstruktion. Linjerna i figurerna är kontrollerade mot facit. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-grafisk-losning-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'grafisk_losning_ekvationssystem'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def xy(x, y):
    return rf'\(x={x}\) och \(y={y}\)'


def kontroll(rubrik, l1, y1, l2, y2):
    """Sätt in den avlästa punkten i båda linjernas ekvationer."""
    return li(rubrik, p(rf'Linjen \({l1}\):'), mt(y1), p(rf'Linjen \({l2}\):'), mt(y2))


def u_1_28(g):
    ut = delf(
        g,
        ([li(r'Linjerna korsar varandra i rutkrysset \((4,4)\)',
             p(r'Gå från skärningspunkten rakt ner till \(x\)-axeln: \(x=4\). Gå rakt åt vänster till '
               r'\(y\)-axeln: \(y=4\).')),
          kontroll(r'Kontroll: den stigande linjen är \(y=0{,}5x+2\) och den fallande \(y=-x+8\)',
                   r'y=0{,}5x+2', r'y=0{,}5\cdot4+2=4', r'y=-x+8', r'y=-4+8=4')],
         xy(4, 4)),
        ([li(r'Punkten \((4,4)\) ligger på båda linjerna',
             p(r'Varje punkt på en linje är en lösning till linjens ekvation. Skärningspunkten är den enda punkt '
               r'som ligger på båda linjerna.'))],
         r'Talparet \(x=4\), \(y=4\) uppfyller båda ekvationerna samtidigt. Det är det enda talpar som gör det.'))
    ut['ledtrad'] = p(r'Lösningen är den punkt som ligger på båda linjerna.')
    return ut


def u_1_62(g):
    return en(
        [li(r'Båda linjerna har riktningskoefficienten \(k=2\)',
            p(r'Linjerna stiger lika mycket, men de skär \(y\)-axeln i olika punkter: \((0,5)\) och \((0,-3)\). '
              r'De är alltså parallella.')),
         li(r'Kontroll med algebra: sätt \(2x+5=2x-3\)', *rader(r'2x+5=2x-3', r'5=-3'),
            p(r'Likheten stämmer aldrig, vilket \(x\) som helst. Det finns ingen gemensam punkt.'))],
        r'Alva har fel. Linjerna är parallella, så de skär aldrig varandra. Systemet saknar lösning, hur mycket '
        r'Alva än zoomar.',
        r'Jämför linjernas riktningskoefficienter. Vad säger de om linjerna kan skära varandra?')


def u_1_107(g):
    ut = delf(
        g,
        ([li(r'\(L_1\) och \(L_2\) korsar varandra i punkten \((2,3)\)',
             p(r'Rakt ner från skärningspunkten till \(x\)-axeln: \(x=2\). Rakt åt vänster till \(y\)-axeln: '
               r'\(y=3\).')),
          kontroll(r'Kontroll med ekvationerna \(y=x+1\) och \(y=-2x+7\), avlästa i figuren',
                   r'y=x+1', r'y=2+1=3', r'y=-2x+7', r'y=-2\cdot2+7=3')],
         xy(2, 3)),
        ([li(r'Skärningspunkten är den enda punkt som finns på båda linjerna',
             p(r'Punkterna på \(L_1\) uppfyller den ena ekvationen och punkterna på \(L_2\) den andra. Bara '
               r'\((2,3)\) finns på båda, så bara den uppfyller båda ekvationerna samtidigt.'))],
         r'Skärningspunkten ligger på båda linjerna och uppfyller därför båda ekvationerna.'))
    ut['ledtrad'] = p(r'Lösningen till ekvationssystemet är den punkt som ligger på båda linjerna.')
    return ut


def u_1_118(g):
    return en(
        [li(r'Den första modellen går genom \((0,10)\) och \((12,40)\): \(k=\frac{\Delta y}{\Delta x}\)',
            *rader(r'k=\frac{40-10}{12-0}=\frac{30}{12}=2{,}5', r'f(x)=2{,}5x+10'),
            p(r'Punkten \((0,10)\) ligger på \(y\)-axeln, så \(m=10\).')),
         li(r'Den andra modellen \(g(x)=-1{,}5x+m\) går genom \((12,40)\)',
            *rader(r'40=-1{,}5\cdot12+m', r'40=-18+m', r'm=58', r'g(x)=-1{,}5x+58')),
         li(r'\(f\) växer och \(g\) minskar, så \(f\) ligger över \(g\) efter skärningspunkten',
            p(r'Före \(x=12\) ligger \(f\) under, till exempel \(f(0)=10\) och \(g(0)=58\). Efter \(x=12\) '
              r'ligger \(f\) över, till exempel:'),
            *rader(r'f(20)=2{,}5\cdot20+10=60', r'g(20)=-1{,}5\cdot20+58=28')),
         li(r'Kontroll i GeoGebra: Skärning(f, g)',
            p(r'Skriv in \(f(x)=2.5x+10\) och \(g(x)=-1.5x+58\). Skärningspunkten blir \((12,40)\).'))],
        r'\(f(x)=2{,}5x+10\) och \(g(x)=-1{,}5x+58\). Den första modellen ligger över den andra för '
        r'\(x\gt12\).',
        r'Båda modellerna går genom \((12,40)\). Den första går också genom \((0,10)\), som ger både \(m\) och '
        r'riktningskoefficienten.',
        t=r'<p>Två linjära modeller skär varandra i punkten \((12,40)\). Den ena modellen går även genom '
          r'\((0,10)\). Den andra har riktningskoefficienten \(-1{,}5\).</p><p>Bestäm båda modellerna och avgör '
          r'för vilka \(x\gt0\) den första modellen ligger över den andra.</p>')


def u_1_129(g):
    return en(
        [li(r'Linjerna \(L_1\) och \(L_2\) skär varandra i \((2,2)\)',
            p(r'Rakt ner till \(x\)-axeln: \(x=2\). Rakt åt vänster till \(y\)-axeln: \(y=2\).')),
         li(r'Båda systemen har \(y=-x+4\). Skillnaden är var den andra linjen skär \(y\)-axeln',
            p(r'Den stigande linjen skär \(y\)-axeln i \((0,1)\), alltså \(m=1\). Den går två steg åt höger för '
              r'varje steg uppåt, så \(k=0{,}5\) och linjen är \(y=0{,}5x+1\).')),
         li(r'Kontroll: sätt in \((2,2)\) i den andra ekvationen i A och i B',
            p(r'A: \(y=0{,}5x+2\)'), mt(r'0{,}5\cdot2+2=3\ne2'),
            p(r'B: \(y=0{,}5x+1\)'), mt(r'0{,}5\cdot2+1=2'),
            p(r'Punkten ligger bara på linjerna i system B.'))],
        r'Lösningen är \(x=2\) och \(y=2\). System B passar grafen.',
        r'Läs av skärningspunkten. Jämför sedan var linjerna i A och B skär \(y\)-axeln med figuren.',
        t=g['t'].replace(r'avgör sedan vilket system som passar grafen bäst', r'avgör sedan vilket system som '
                                                                              r'passar grafen'))


def u_1_206(g):
    return en(
        [li(r'Linjerna \(L_1\) och \(L_2\) korsar varandra i punkten \(P\)',
            p(r'Från \(P\) rakt ner till \(x\)-axeln: \(x=1\). Från \(P\) rakt åt vänster till \(y\)-axeln: '
              r'\(y=2\).')),
         kontroll(r'Kontroll: den fallande linjen är \(y=-x+3\) och den stigande \(y=x+1\)',
                  r'y=-x+3', r'y=-1+3=2', r'y=x+1', r'y=1+1=2')],
        xy(1, 2),
        r'Lösningen är koordinaterna för punkten \(P\), där linjerna korsar varandra.')


def u_1_217(g):
    return en(
        [li(r'Abonnemangen kostar lika mycket när \(A(x)=B(x)\)',
            *rader(r'75+2{,}8x=120+1{,}6x', r'1{,}2x=45', r'x=37{,}5')),
         li(r'Kostnaden vid \(37{,}5\) GB', *rader(r'A(37{,}5)=75+2{,}8\cdot37{,}5=180', r'B(37{,}5)=120+1{,}6\cdot37{,}5=180')),
         li(r'Efter skärningspunkten ökar A med \(2{,}8\) kr per GB och B bara med \(1{,}6\) kr',
            p(r'A ligger därför över B när \(x\gt37{,}5\). Till exempel vid 50 GB:'),
            *rader(r'A(50)=75+2{,}8\cdot50=215', r'B(50)=120+1{,}6\cdot50=200')),
         li(r'I GeoGebra: Skärning(A, B)',
            p(r'Skriv in \(A(x)=75+2.8x\) och \(B(x)=120+1.6x\). Skärningspunkten blir \((37{,}5;\ 180)\).'))],
        r'Abonnemangen kostar lika mycket, 180 kr, vid \(37{,}5\) GB. Vid mer surf är B billigast.',
        r'Rita båda funktionerna och leta upp skärningspunkten. Jämför sedan hur mycket varje abonnemang ökar '
        r'per gigabyte.',
        t=r'<p>Två mobilabonnemang kostar \(A(x)=75+2{,}8x\) kronor och \(B(x)=120+1{,}6x\) kronor i månaden, där '
          r'\(x\) är antalet gigabyte (GB) surf.</p><p>Bestäm hur mycket man ska surfa för att abonnemangen ska '
          r'kosta lika mycket. Vilket abonnemang är billigast om man surfar mer än så?</p>')


def u_1_224(g):
    return en(
        [li(r'\(L_1\) och \(L_2\) möts i punkten \(P\)',
            p(r'Läs av \(P\) på axlarna: \(x=2\) och \(y=3\).')),
         kontroll(r'Kontroll: linjerna är \(y=-x+5\) och \(y=x+1\)',
                  r'y=-x+5', r'y=-2+5=3', r'y=x+1', r'y=2+1=3')],
        xy(2, 3),
        r'Läs av koordinaterna för punkten där de två linjerna skär varandra.')


def u_1_225(g):
    return en(
        [li(r'Skärningspunkten ligger på \(f\): sätt \(f(x)=82\)',
            *rader(r'3{,}2x+18=82', r'3{,}2x=64', r'x=20')),
         li(r'Punkten \((20,82)\) ligger också på \(g\)', *rader(r'20k+54=82', r'20k=28', r'k=1{,}4')),
         li(r'Kontroll: båda modellerna ger 82 när \(x=20\)',
            *rader(r'f(20)=3{,}2\cdot20+18=82', r'g(20)=1{,}4\cdot20+54=82'))],
        r'\(k=1{,}4\)',
        r'Skärningspunkten ligger på \(f\). Använd \(y=82\) för att bestämma \(x\), och sätt sedan in punkten i '
        r'\(g\).')


def u_1_226(g):
    return en(
        [li(r'Linjerna skär varandra till vänster om \(y\)-axeln, i \((-2,1)\)',
            p(r'Rakt ner till \(x\)-axeln: \(x=-2\). Rakt åt höger till \(y\)-axeln: \(y=1\).')),
         kontroll(r'Kontroll: linjerna är \(y=0{,}5x+2\) och \(y=-x-1\)',
                  r'y=0{,}5x+2', r'y=0{,}5\cdot(-2)+2=1', r'y=-x-1', r'y=-(-2)-1=1')],
        xy(-2, 1),
        r'Lösningen är koordinaterna för linjernas skärningspunkt. Tänk på att \(x\) är negativt till vänster om '
        r'\(y\)-axeln.')


def u_1_227(g):
    ut = delf(
        g,
        ([li(r'I GeoGebra: rita båda linjerna och använd Skärning',
             p(r'Skärningspunkten blir \((6{,}5;\ 7{,}1)\).')),
          li(r'Kontroll med algebra: linjerna har samma \(y\) i skärningspunkten',
             *rader(r'1{,}4x-2=-0{,}6x+11', r'2x=13', r'x=6{,}5', r'y=1{,}4\cdot6{,}5-2=7{,}1'))],
         rf'{xy("6{,}5", "7{,}1")}'),
        ([li(r'Sätt in \(x=6\) i \(y=1{,}4x-2\)', mt(r'y=1{,}4\cdot6-2=6{,}4'),
             p(r'Punkten på den första linjen med \(x=6\) är \((6;\ 6{,}4)\), inte \((6,6)\).'))],
         r'När \(x=6\) är \(y=6{,}4\) på den första linjen. Punkten \((6,6)\) ligger alltså inte på linjen och kan '
         r'inte vara lösningen.'))
    ut['ledtrad'] = p(r'Använd GeoGebras skärningspunkt. För att pröva \((6,6)\) räcker det att sätta in punkten i '
                      r'en av ekvationerna.')
    return ut


def u_1_228(g):
    return en(
        [li(r'Båda linjerna stiger ett steg uppåt för varje två steg åt höger',
            p(r'De har samma riktningskoefficient, \(k=0{,}5\), och är alltså parallella.')),
         li(r'Linjerna skär \(y\)-axeln i olika punkter, \((0,4)\) och \((0,1)\)',
            p(r'Parallella linjer som inte sammanfaller möts aldrig. Ingen punkt ligger på båda linjerna.'))],
        r'Nej. Linjerna är parallella, så systemet har ingen lösning.',
        r'Jämför linjernas lutningar. Vad krävs för att det ska finnas en punkt som ligger på båda linjerna?')


def u_1_229(g):
    return en(
        [li(r'Dividera \(4x-2y=8\) med 2', mt(r'2x-y=4'),
            p(r'Det är samma ekvation som den andra. Båda ekvationerna beskriver linjen \(y=2x-4\).')),
         li(r'Linjerna ligger ovanpå varandra, så varje punkt på linjen är en lösning',
            p(r'Till exempel \((3,2)\):'), *rader(r'4\cdot3-2\cdot2=8', r'2\cdot3-2=4'))],
        r'Linjerna sammanfaller. Systemet har oändligt många lösningar: alla punkter på linjen \(y=2x-4\).',
        r'Dividera alla termer i den första ekvationen med 2 och jämför med den andra.')


def u_1_230(g):
    return en(
        [li(r'Linjerna har samma \(y\) i skärningspunkten', *rader(r'ax+1=-0{,}5x+7', r'(a+0{,}5)x=6')),
         li(r'Skärningspunktens \(x\)-koordinat', mt(r'x=\frac{6}{a+0{,}5}'),
            p(r'Om \(a=-0{,}5\) är linjerna parallella och skär inte varandra.')),
         li(r'Nämnaren \(a+0{,}5\) måste vara positiv',
            p(r'Är nämnaren negativ blir \(x\) negativt. Alltså måste \(a\gt-0{,}5\).')),
         li(r'Med positiv nämnare: \(\frac{6}{a+0{,}5}\gt8\)',
            *rader(r'6\gt8(a+0{,}5)', r'0{,}75\gt a+0{,}5', r'a\lt0{,}25')),
         li(r'Kontroll med gränsfallet \(a=0{,}25\)',
            p(r'Linjen \(y=-0{,}5x+7\) går genom \((8,3)\). Linjen \(y=0{,}25x+1\) går också genom \((8,3)\), '
              r'eftersom \(0{,}25\cdot8+1=3\). Med mindre \(a\) flyttas skärningspunkten åt höger.'))],
        r'\(-0{,}5\lt a\lt0{,}25\)',
        r'Bestäm skärningspunktens \(x\)-koordinat uttryckt i \(a\). Tänk på tecknet hos nämnaren när du löser '
        r'olikheten.')


def u_1_231(g):
    return en(
        [li(r'Punkten \(P\), där \(L_1\) och \(L_2\) korsar varandra, är \((4,3)\)',
            p(r'Från \(P\) rakt ner till \(x\)-axeln: \(x=4\). Rakt åt vänster till \(y\)-axeln: \(y=3\).')),
         kontroll(r'Kontroll: linjerna är \(y=0{,}5x+1\) och \(y=-x+7\)',
                  r'y=0{,}5x+1', r'y=0{,}5\cdot4+1=3', r'y=-x+7', r'y=-4+7=3')],
        xy(4, 3),
        r'Lösningen är koordinaterna för den markerade skärningspunkten \(P\).')


def u_1_303(g):
    return en(
        [li(r'Den lutande linjen korsar den vågräta linjen \(y=4\) där \(x=1\)',
            p(r'Alla punkter på den vågräta linjen har \(y=4\). Skärningspunkten är \((1,4)\).')),
         li(r'Kontroll: den lutande linjen är \(y=2x+2\)', mt(r'y=2\cdot1+2=4'))],
        xy(1, 4),
        r'Leta upp punkten där linjerna korsar varandra och läs av både \(x\) och \(y\).')


def u_1_304(g):
    return en(
        [li(r'Linjerna skär varandra under \(x\)-axeln, i \((3,-1)\)',
            p(r'Rakt upp till \(x\)-axeln: \(x=3\). Rakt åt vänster till \(y\)-axeln: \(y=-1\).')),
         kontroll(r'Kontroll: linjerna är \(y=x-4\) och \(y=-2x+5\)',
                  r'y=x-4', r'y=3-4=-1', r'y=-2x+5', r'y=-2\cdot3+5=-1')],
        xy(3, -1),
        r'Leta upp punkten där linjerna korsar varandra. Den ligger under \(x\)-axeln, så \(y\) är negativt.')


def u_1_305(g):
    return en(
        [li(r'Linjerna korsar varandra i \((2,2)\)',
            p(r'Rakt ner till \(x\)-axeln: \(x=2\). Rakt åt vänster till \(y\)-axeln: \(y=2\).')),
         kontroll(r'Kontroll: linjerna är \(y=x\) och \(y=-x+4\)',
                  r'y=x', r'y=2', r'y=-x+4', r'y=-2+4=2')],
        xy(2, 2),
        r'Leta upp punkten där linjerna korsar varandra och läs av både \(x\) och \(y\).')


def u_1_329(g):
    return en(
        [li(r'Den gemensamma punkten: sätt \(x+1=-2x+7\)', *rader(r'3x=6', r'x=2', r'y=2+1=3'),
            p(r'Punkten \((2,3)\) syns också i figuren.')),
         li(r'Vinkelräta linjer: \(k_1\cdot k_2=-1\)',
            p(r'Linjen \(y=x+1\) har \(k=1\):'), *rader(r'a\cdot1=-1', r'a=-1')),
         li(r'Linjen \(y=-x+b\) ska gå genom \((2,3)\)', *rader(r'3=-2+b', r'b=5')),
         li(r'Kontroll: \(y=-x+5\) går genom \((2,3)\)', mt(r'-2+5=3'))],
        r'\(a=-1\) och \(b=5\), alltså \(y=-x+5\).',
        r'Bestäm först den gemensamma punkten. Vad gäller för riktningskoefficienterna hos två vinkelräta '
        r'linjer?')


def u_1_342(g):
    return en(
        [li(r'Grafiskt: alla linjer \(y=ax-1\) går genom \((0,-1)\)',
            p(r'Linjen \(2x+3y=12\) skär axlarna i \((6,0)\) och \((0,4)\). Punkten \(P\) ligger i första '
              r'kvadranten när linjen \(y=ax-1\) träffar sträckan mellan dessa punkter.')),
         li(r'Gränsfallet är linjen genom \((0,-1)\) och \((6,0)\)',
            mt(r'a=\frac{0-(-1)}{6-0}=\frac16'),
            p(r'Brantare linjer, alltså större \(a\), träffar sträckan. Med en glidare för \(a\) syns att \(P\) '
              r'lämnar första kvadranten när \(a\) blir mindre än \(\frac16\).')),
         li(r'Algebraiskt: sätt in \(y=ax-1\) i \(2x+3y=12\)',
            *rader(r'2x+3(ax-1)=12', r'(2+3a)x=15', r'x=\frac{15}{2+3a}')),
         li(r'\(y\)-koordinaten för \(P\)', mt(r'y=a\cdot\frac{15}{2+3a}-1=\frac{12a-2}{2+3a}')),
         li(r'Båda koordinaterna ska vara positiva',
            p(r'\(x\gt0\) kräver \(2+3a\gt0\), alltså \(a\gt-\frac23\). Med positiv nämnare kräver \(y\gt0\) att '
              r'\(12a-2\gt0\), alltså \(a\gt\frac16\). Båda villkoren gäller när \(a\gt\frac16\).'))],
        r'\(a\gt\frac16\), alltså \(g=\frac16\approx0{,}167\).',
        r'Alla linjer \(y=ax-1\) går genom \((0,-1)\). Var skär linjen \(2x+3y=12\) \(x\)-axeln? Vilken lutning '
        r'behövs för att nå den punkten?',
        t=r'<p>Linjerna \(2x+3y=12\) och \(y=ax-1\) skär varandra i en punkt \(P\).</p><p>Undersök, till exempel '
          r'med en glidare för \(a\), för vilka \(a\) punkten \(P\) ligger i första kvadranten (\(x\gt0\) och '
          r'\(y\gt0\)). Visa också resultatet algebraiskt.</p><p>Villkoret blir \(a\gt g\) för ett visst tal '
          r'\(g\). Bestäm \(g\).</p>',
        kgInstruktion=r'Ange \(g\) exakt eller med tre decimaler.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
