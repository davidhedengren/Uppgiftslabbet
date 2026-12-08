"""Påfyllnad Ma3c/Ma3b rationella ekvationer (8 december 2026), omgång 24 i den löpande Ma3c-påfyllnaden.

Området hade 58 kort men bara sex på nivå 1, och flera nivå 1–2-kort var samma sak med nya tal (”En modell ges av
K(x) = 20/(x + 2). Bestäm K(2).”, 1.509, 1.557, 1.558). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11,
nivå 3: 5, nivå 4: 4): enkla ekvationer, bråk som är noll, var ett uttryck inte är definierat, pröva lösningar,
läsa av i graf, restid, bussresa, medelkostnad, en ekvation som saknar lösning, korsmultiplikation, båtfart mot
strömmen, saftblandning, två skrivare, medelfart fram och tillbaka, ett tal och dess inverterade värde, en lösning som
måste förkastas, parametrar som ger ingen eller exakt en lösning och två rör som fyller en pool.

  Lösa rationella ekvationer 18    Rationella uttryck i problemlösning 14

Kurs 1b och 1c. Inga kort kräver räknare. Alla svar räknas om här.
Logg: agent/MA3_RATIONELLA_EKVATIONER_2026-12-08.md.

  python tools/bygg-ma3-rationella-ekvationer-2026-12-08.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))


def _mod(namn, fil):
    s = importlib.util.spec_from_file_location(namn, HERE / fil)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


O = _mod('omg1', 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, tt, ORA, BLA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 rationella_ekvationer 2026-12-08'
OMR = 'rationella_ekvationer'
KURS = ['1b', '1c']
FL, FP = 'Lösa rationella ekvationer', 'Rationella uttryck i problemlösning'
NOLL = r'Ett bråk är 0 när täljaren är 0: \(\frac{a}{b}=0\Leftrightarrow a=0\) och \(b\neq0\)'
MULT = r'Multiplicera båda leden med nämnaren: \(\frac{a}{b}=c\Leftrightarrow a=bc\) där \(b\neq0\)'
PQ = r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def fig(s):
    return f'<span class="fig">{s}</span>'


def graf(x0, x1, y0, y1, kurvor, label, pkt=(), xn=None, yn=None, texter=(), W=360, H_=300):
    xs, ys = list(range(int(x0), int(x1) + 1)), list(range(int(y0), int(y1) + 1))
    P = H.Plot(x0, x1, y0, y1, W=W, H=H_).axlar(xt=xs, yt=ys, siffror=False, rut=True)
    for f, col, dash in kurvor:
        P.kurva(f, color=col, dash=dash)
    ax, ay = P.Y(0), P.X(0)
    for v in (xs if xn is None else xn):
        if v != 0:
            P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in (ys if yn is None else yn):
        if v != 0:
            P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for (x, y, s, col, anc) in texter:
        P.ut.append(tt(P.X(x), P.Y(y), s, 14, anc, col, bold=True, halo=True))
    for (x, y) in pkt:
        P.punkt(x, y)
    return fig(P.svg(label))


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 1, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    K(FL, 1, p(r'Lös ekvationen \(\dfrac{6}{x}=3\).'),
      [li(r'Multiplicera båda leden med \(x\), där \(x\neq0\)', mt(r'6=3x')),
       li('Dela med 3', mt(r'x=2'))],
      r'\(x=2\)', r'Vilket tal ska 6 delas med för att det ska bli 3?', 2)

    K(FL, 1, p(r'Lös ekvationen \(\dfrac{10}{x-3}=5\).'),
      [li(MULT, mt(r'10=5(x-3)')),
       li('Lös den linjära ekvationen', al(r'10&=5x-15', r'5x&=25', r'x&=5')),
       li('Kontroll', mt(r'\frac{10}{5-3}=\frac{10}{2}=5'))],
      r'\(x=5\)', r'Vilket tal ska \(x-3\) vara för att 10 delat med det ska bli 5?', 5)

    K(FL, 1, p(r'Lös ekvationen \(\dfrac{x}{x+3}=0\).'),
      [li(NOLL, mt(r'x=0')),
       li('Nämnaren är inte 0', mt(r'0+3=3\neq0'))],
      r'\(x=0\)', 'När är ett bråk lika med 0? Titta på täljaren.', 0)

    K(FL, 1, p(r'Lös ekvationen \(\dfrac{x-4}{x+1}=0\).'),
      [li(NOLL, al(r'x-4&=0', r'x&=4')),
       li('Nämnaren är inte 0', mt(r'4+1=5\neq0'))],
      r'\(x=4\)', r'Ett bråk är 0 när täljaren är 0. När är \(x-4=0\)?', 4)

    K(FL, 1, p(r'Ett uttryck är \(\dfrac{x+2}{x-5}\).') + p(r'Ange för vilket \(x\) uttrycket inte är definierat.'),
      [li(r'Uttrycket är inte definierat när nämnaren är 0: \(x-5=0\)', mt(r'x=5')),
       li('Täljaren spelar ingen roll här', p(r'Med \(x=5\) blir det division med 0, oavsett vad täljaren är.'))],
      r'\(x=5\)', 'Man kan inte dela med 0. När blir nämnaren 0?', 5, formaga=('begrepp',))

    K(FL, 1, p(r'Figuren visar graferna till \(y=\dfrac{6}{x-1}\) och \(y=3\).')
      + graf(-2, 6, -4, 7, [(lambda x: 6 / (x - 1) if abs(x - 1) > 1e-9 else 1e9, BLA, None), (lambda x: 3, ORA, None)],
             'Grafen till y = 6 delat med (x minus 1), som består av två grenar, och den räta linjen y = 3. De skär varandra '
             'i punkten (3, 3)', pkt=[(3, 3)], xn=range(-2, 7), yn=range(-4, 8, 2),
             texter=[(5.6, 3.6, 'y = 3', ORA, 'end')])
      + p(r'Använd figuren och lös ekvationen \(\dfrac{6}{x-1}=3\).'),
      [li('Lösningen är skärningspunktens \\(x\\)-koordinat', p('Graferna skär varandra i punkten (3, 3).')),
       li(r'Kontroll: sätt in \(x=3\)', mt(r'\frac{6}{3-1}=\frac{6}{2}=3'))],
      r'\(x=3\)', r'Var skär graferna varandra? Läs av \(x\)-koordinaten.', 3, formaga=('begrepp',))

    r7 = r'\(x=2\)'
    K(FL, 1, p(r'Vilket av talen är en lösning till ekvationen \(\dfrac{x+6}{x}=4\)?'),
      [li('Pröva genom att sätta in', mt(r'\frac{2+6}{2}=\frac{8}{2}=4')),
       li(r'Lös för att kontrollera: \(x+6=4x\)', mt(r'6=3x\quad\Rightarrow\quad x=2'))],
      r'\(x=2\)', 'Sätt in talen ett i taget. Vilket ger vänsterledet 4?', r7,
      alt=[(r'\(x=1\)', r'\(\frac{1+6}{1}=7\), inte 4.'),
           (r'\(x=6\)', r'\(\frac{6+6}{6}=2\), inte 4.'),
           (r7, None),
           (r'\(x=-2\)', r'\(\frac{-2+6}{-2}=-2\), inte 4.')],
      formaga=('begrepp',))

    K(FP, 1, p(r'En bil kör 120 km. Med medelfarten \(v\) km/h tar resan \(t=\dfrac{120}{v}\) timmar.')
      + p('Vilken medelfart ger restiden 1,5 timmar?'),
      [li(r'Sätt \(\frac{120}{v}=1{,}5\)', mt(r'120=1{,}5v')),
       li(r'Dela med \(1{,}5\)', mt(r'v=\frac{120}{1{,}5}=80'))],
      '80 km/h', r'Lös ekvationen \(\frac{120}{v}=1{,}5\). Hur långt kör bilen på en timme?', 80, enhet='km/h')

    K(FP, 1, p('En klass hyr en buss för 3 600 kr och delar lika på kostnaden. Var och en betalar 150 kr.')
      + p('Hur många elever är med?'),
      [li(r'Kostnaden per elev är \(\frac{3600}{x}\) kr för \(x\) elever', mt(r'\frac{3600}{x}=150')),
       li(r'Multiplicera med \(x\) och dela med 150', mt(r'x=\frac{3600}{150}=24'))],
      '24 elever', 'Hur många gånger ryms 150 kr i 3 600 kr?', 24)

    K(FP, 1, p('Johan målar ett staket på 6 timmar.') + p('Hur stor del av staketet målar han på en timme?'),
      [li(r'Hela staketet är 1, fördelat på 6 timmar: \(\frac{1}{6}\) per timme', mt(r'\frac{1}{6}')),
       li('Kontroll', mt(r'6\cdot\frac{1}{6}=1'))],
      r'\(\frac{1}{6}\) av staketet', 'Hela staketet delas upp på sex lika långa timmar.', 1 / 6, tol=0.004,
      kg='Svara med ett bråk eller ett decimaltal.', formaga=('begrepp',))

    K(FP, 1, p(r'Ett tryckeri trycker tröjor. När \(x\) tröjor trycks är medelkostnaden per tröja '
               r'\(M(x)=\dfrac{300+40x}{x}\) kr.') + p(r'Bestäm \(M(10)\).'),
      [li(r'Sätt in \(x=10\)', mt(r'M(10)=\frac{300+40\cdot10}{10}=\frac{700}{10}')),
       li('Dela 700 med 10', mt(r'M(10)=70'))],
      r'\(M(10)=70\)', r'Beräkna täljaren först: \(300+40\cdot10\). Dela sedan med 10.', 70)

    K(FP, 1, p(r'Ett uttryck är \(\dfrac{1}{x^2-9}\).') + p(r'Ange för vilka \(x\) uttrycket inte är definierat.'),
      [li(r'Uttrycket är inte definierat när nämnaren är 0: \(x^2-9=0\)', mt(r'x^2=9')),
       li('Två lösningar', mt(r'x=3\qquad\text{eller}\qquad x=-3'))],
      r'\(x=3\) och \(x=-3\)', r'För vilka \(x\) blir \(x^2=9\)? Glöm inte det negativa talet.', [3, -3], mangd='x',
      formaga=('begrepp',))

    # ================================================================== nivå 2
    assert (7 + 2) * (7 + 1) == (7 + 5) * (7 - 1)
    K(FL, 2, p(r'Lös ekvationen \(\dfrac{x+2}{x-1}=\dfrac{x+5}{x+1}\).'),
      [li(r'Korsmultiplicera: \(\frac{a}{b}=\frac{c}{d}\Leftrightarrow ad=bc\)', mt(r'(x+2)(x+1)=(x+5)(x-1)')),
       li('Multiplicera ut båda produkterna', mt(r'x^2+3x+2=x^2+4x-5')),
       li(r'\(x^2\) tar ut varandra', al(r'3x+2&=4x-5', r'x&=7')),
       li('Kontroll', mt(r'\frac{9}{6}=\frac{3}{2}\qquad\frac{12}{8}=\frac{3}{2}'))],
      r'\(x=7\)', r'Korsmultiplicera och multiplicera ut. Vad händer med \(x^2\)-termerna?', 7)

    K(FL, 2, p(r'Lös ekvationen \(\dfrac{1}{x}+\dfrac{1}{2x}=\dfrac{1}{4}\).'),
      [li(r'Minsta gemensamma nämnare är \(4x\)', mt(r'4x\cdot\frac{1}{x}+4x\cdot\frac{1}{2x}=4x\cdot\frac{1}{4}')),
       li('Förkorta varje term', mt(r'4+2=x')),
       li('Svar och kontroll', mt(r'x=6:\quad\frac{1}{6}+\frac{1}{12}=\frac{3}{12}=\frac{1}{4}'))],
      r'\(x=6\)', r'Multiplicera varje term med \(4x\). Vad blir kvar av varje bråk?', 6)

    K(FL, 2, p(r'Lös ekvationen \(x+\dfrac{6}{x}=5\).'),
      [li(r'Multiplicera alla termer med \(x\), där \(x\neq0\)', mt(r'x^2+6=5x')),
       li('Skriv på normalform', mt(r'x^2-5x+6=0')),
       li(PQ, mt(r'x=\frac{5}{2}\pm\sqrt{\frac{25}{4}-6}=\frac{5}{2}\pm\frac{1}{2}')),
       li('Två lösningar', mt(r'x=3\qquad\text{eller}\qquad x=2'))],
      r'\(x=2\) eller \(x=3\)', r'Multiplicera alla termer med \(x\). Glöm inte termen \(x\) i vänsterledet.', [2, 3], mangd='x')

    r11 = 'Ekvationen saknar lösning.'
    K(FL, 2, p(r'Lös ekvationen \(\dfrac{x^2-4}{x+2}=-4\).'),
      [li('Uttrycket är inte definierat för x = −2', p(r'Nämnaren \(x+2\) är 0 när \(x=-2\).')),
       li(r'Konjugatregeln: \(x^2-4=(x+2)(x-2)\)', mt(r'\frac{(x+2)(x-2)}{x+2}=x-2\qquad x\neq-2')),
       li(r'Lös \(x-2=-4\)', mt(r'x=-2')),
       li(r'\(x=-2\) gör nämnaren 0', p('Den enda kandidaten fungerar inte, så ekvationen saknar lösning.'))],
      r11, r'Förenkla bråket med konjugatregeln. Får svaret göra nämnaren \(x+2\) till 0?', r11,
      alt=[(r'\(x=-2\)', r'Med \(x=-2\) blir nämnaren 0, så \(x=-2\) kan inte vara en lösning.'),
           (r'\(x=2\)', r'Med \(x=2\) blir vänsterledet \(\frac{0}{4}=0\), inte \(-4\).'),
           (r11, None),
           (r'\(x=0\)', r'Med \(x=0\) blir vänsterledet \(\frac{-4}{2}=-2\), inte \(-4\).')])

    r12 = r'\(3x=5(x-2)\)'
    K(FL, 2, p(r'Båda leden i ekvationen \(\dfrac{3}{x-2}=\dfrac{5}{x}\) multipliceras med \(x(x-2)\).')
      + p('Vilken ekvation får man?'),
      [li(r'Vänsterledet: \(x(x-2)\cdot\frac{3}{x-2}\)', mt(r'3x')),
       li(r'Högerledet: \(x(x-2)\cdot\frac{5}{x}\)', mt(r'5(x-2)'))],
      r12, r'Vilken faktor blir kvar när \(x-2\) förkortas bort i vänsterledet, och när \(x\) förkortas bort i högerledet?', r12,
      alt=[(r'\(3(x-2)=5x\)', r'Faktorerna har bytt plats. I vänsterledet förkortas \(x-2\) bort och \(x\) blir kvar.'),
           (r'\(3=5\)', 'Bara den nämnare som finns i bråket förkortas bort. Den andra faktorn blir kvar.'),
           (r12, None),
           (r'\(3x=5x-2\)', r'Parentesen fattas: \(5\) ska multipliceras med hela \(x-2\).')],
      formaga=('begrepp',))

    K(FL, 2, p(r'Lös ekvationen \(\dfrac{3}{x+1}=x-1\).'),
      [li(r'Multiplicera båda leden med \(x+1\), där \(x\neq-1\)', mt(r'3=(x-1)(x+1)')),
       li(r'Konjugatregeln: \((x-1)(x+1)=x^2-1\)', al(r'x^2-1&=3', r'x^2&=4')),
       li('Två lösningar', mt(r'x=2\qquad\text{eller}\qquad x=-2')),
       li(r'Ingen av dem är \(-1\)', p('Båda lösningarna fungerar.'))],
      r'\(x=2\) eller \(x=-2\)', r'Multiplicera båda leden med \(x+1\). Känner du igen produkten \((x-1)(x+1)\)?', [2, -2],
      mangd='x')

    K(FL, 2, p(r'Figuren visar graferna till \(y=\dfrac{4}{x+1}\) och \(y=x+1\).')
      + graf(-6, 4, -6, 6, [(lambda x: 4 / (x + 1) if abs(x + 1) > 1e-9 else 1e9, BLA, None), (lambda x: x + 1, ORA, None)],
             'Grafen till y = 4 delat med (x plus 1) med två grenar och den räta linjen y = x + 1. De skär varandra i '
             'punkterna (1, 2) och (−3, −2)', pkt=[(1, 2), (-3, -2)], xn=range(-6, 5, 2), yn=range(-6, 7, 2),
             texter=[(3.6, 5.2, 'y = x + 1', ORA, 'end')])
      + p(r'Lös ekvationen \(\dfrac{4}{x+1}=x+1\) med hjälp av figuren.'),
      [li('Lösningarna är skärningspunkternas \\(x\\)-koordinater', p('Graferna skär varandra i (1, 2) och (−3, −2).')),
       li(r'Kontroll med algebra: \((x+1)^2=4\)', mt(r'x+1=\pm2\quad\Rightarrow\quad x=1\ \text{eller}\ x=-3'))],
      r'\(x=1\) eller \(x=-3\)', r'Graferna skär varandra på två ställen. Läs av båda \(x\)-koordinaterna.', [1, -3], mangd='x',
      formaga=('begrepp',))

    K(FP, 2, p(r'I 2 dl saft blandas \(x\) dl vatten. Andelen saft i blandningen är då \(\dfrac{2}{2+x}\).')
      + p('Hur mycket vatten ska blandas i för att andelen saft ska bli 0,25?'),
      [li(r'Sätt \(\frac{2}{2+x}=0{,}25\)', mt(r'2=0{,}25(2+x)')),
       li('Multiplicera med 4', al(r'8&=2+x', r'x&=6'))],
      '6 dl vatten', r'Andelen 0,25 är en fjärdedel. Hur stor ska hela blandningen \(2+x\) vara?', 6)

    K(FP, 2, p(r'En båt har farten \(v\) km/h i stilla vatten. Den kör 30 km mot strömmen i en älv där vattnet flyter '
               r'med 2 km/h. Resan tar 3 timmar.') + p(r'Bestäm \(v\).'),
      [li(r'Mot strömmen är farten \(v-2\) km/h', mt(r'\text{tid}=\frac{\text{sträcka}}{\text{fart}}:\quad\frac{30}{v-2}=3')),
       li(r'Multiplicera med \(v-2\)', al(r'30&=3(v-2)', r'10&=v-2', r'v&=12'))],
      '12 km/h', r'Vilken fart har båten mot strömmen? Skriv tiden som sträckan delad med farten.', 12, enhet='km/h')

    assert abs(1 / 30 + 1 / 20 - 1 / 12) < 1e-12
    K(FP, 2, p('Två skrivare skriver ut samma häfte. Den ena skrivaren klarar det ensam på 30 minuter. Tillsammans klarar '
               'de det på 12 minuter.') + p('Hur lång tid tar det för den andra skrivaren ensam?'),
      [li(r'Del av häftet per minut: \(\frac{1}{30}+\frac{1}{x}=\frac{1}{12}\)', p(r'\(x\) minuter är den andra skrivarens tid.')),
       li(r'Lös ut \(\frac{1}{x}\)', mt(r'\frac{1}{x}=\frac{1}{12}-\frac{1}{30}=\frac{5}{60}-\frac{2}{60}=\frac{3}{60}=\frac{1}{20}')),
       li(r'Den andra skrivaren gör \(\frac{1}{20}\) av häftet per minut', mt(r'x=20'))],
      '20 minuter', 'Hur stor del av häftet skriver varje skrivare ut på en minut?', 20, enhet='min')

    K(FP, 2, p(r'Ett företag tillverkar lampor. När \(x\) lampor tillverkas är medelkostnaden per lampa '
               r'\(M(x)=\dfrac{2000+30x}{x}\) kr.') + p('Hur många lampor ska tillverkas för att medelkostnaden ska bli 50 kr?'),
      [li(r'Sätt \(M(x)=50\) och multiplicera med \(x\)', mt(r'2000+30x=50x')),
       li(r'Samla \(x\)-termerna', al(r'2000&=20x', r'x&=100'))],
      '100 lampor', r'Sätt \(\frac{2000+30x}{x}=50\) och multiplicera båda leden med \(x\).', 100)

    # ================================================================== nivå 3
    K(FL, 3, p(r'Lös ekvationen \(\dfrac{1}{x-2}+\dfrac{3}{x+2}=\dfrac{12}{x^2-4}\).'),
      [li(r'Konjugatregeln: \(x^2-4=(x-2)(x+2)\)', p(r'Det är den minsta gemensamma nämnaren. Uttrycken är inte definierade för \(x=\pm2\).')),
       li(r'Multiplicera alla termer med \((x-2)(x+2)\)', mt(r'(x+2)+3(x-2)=12')),
       li('Lös den linjära ekvationen', al(r'4x-4&=12', r'x&=4')),
       li(r'\(x=4\) gör ingen nämnare 0', mt(r'\frac{1}{2}+\frac{3}{6}=1=\frac{12}{12}'))],
      r'\(x=4\)', r'Faktorisera \(x^2-4\). Då ser du vilken gemensam nämnare du ska multiplicera med.', 4,
      formaga=('problemlösning',))

    K(FL, 3, p(r'Lös ekvationen \(\dfrac{x}{x-2}-\dfrac{1}{x}=\dfrac{2}{x(x-2)}\).'),
      [li(r'Multiplicera alla termer med \(x(x-2)\), där \(x\neq0\) och \(x\neq2\)', mt(r'x^2-(x-2)=2')),
       li('Ta bort parentesen och samla termerna', al(r'x^2-x+2&=2', r'x^2-x&=0', r'x(x-1)&=0')),
       li('Två kandidater', mt(r'x=0\qquad\text{eller}\qquad x=1')),
       li(r'\(x=0\) gör nämnaren 0', p(r'Den kandidaten förkastas, så den enda lösningen är \(x=1\).'))],
      r'\(x=1\)', r'Multiplicera med \(x(x-2)\). Kontrollera sedan varje kandidat mot nämnarna.', 1,
      formaga=('problemlösning',))

    K(FP, 3, p('En kanna innehåller 12 dl saftblandning, varav 3 dl är ren saft. Man häller i mer ren saft.')
      + p('Hur mycket ren saft ska hällas i för att andelen ren saft ska bli 40 %?'),
      [li(r'Med \(x\) dl ren saft till blir andelen \(\frac{3+x}{12+x}\)', mt(r'\frac{3+x}{12+x}=0{,}4')),
       li(r'Multiplicera med \(12+x\)', al(r'3+x&=0{,}4(12+x)', r'3+x&=4{,}8+0{,}4x', r'0{,}6x&=1{,}8', r'x&=3')),
       li('Kontroll', mt(r'\frac{6}{15}=0{,}4'))],
      '3 dl ren saft', 'Både mängden ren saft och hela mängden ökar när du häller i saft.', 3, formaga=('problemlösning',))

    assert 120 / (60 / 40 + 60 / 60) == 48
    K(FP, 3, p('Ola kör 60 km till sin mormor med medelfarten 40 km/h. Han vill att medelfarten för hela resan, dit och '
               'hem, ska bli 48 km/h.') + p('Vilken medelfart måste han hålla på hemvägen?'),
      [li(r'Medelfart: \(\frac{\text{hela sträckan}}{\text{hela tiden}}\)', mt(r'\frac{120}{\frac{60}{40}+\frac{60}{v}}=48')),
       li('Hela tiden', mt(r'\frac{120}{48}=2{,}5\ \text{h}')),
       li('Tid för hemvägen', mt(r'2{,}5-\frac{60}{40}=2{,}5-1{,}5=1\ \text{h}')),
       li('Fart hem', mt(r'v=\frac{60}{1}=60'))],
      '60 km/h', 'Hur lång tid får hela resan ta? Hur mycket av den tiden har redan gått åt dit?', 60, enhet='km/h',
      formaga=('problemlösning',))

    K(FP, 3, p('Summan av ett tal och talets inverterade värde är 2,5.') + p('Vilket kan talet vara?'),
      [li(r'Kalla talet \(x\)', mt(r'x+\frac{1}{x}=2{,}5')),
       li(r'Multiplicera med \(x\) och skriv på normalform', mt(r'x^2-2{,}5x+1=0')),
       li(PQ, mt(r'x=1{,}25\pm\sqrt{1{,}5625-1}=1{,}25\pm0{,}75')),
       li('Två möjliga tal', mt(r'x=2\qquad\text{eller}\qquad x=0{,}5'))],
      r'Talet är 2 eller 0,5.', r'Det inverterade värdet till \(x\) är \(\frac{1}{x}\). Ställ upp en ekvation och multiplicera med \(x\).',
      [2, 0.5], mangd='talet', formaga=('problemlösning',))

    # ================================================================== nivå 4
    K(FL, 4, p(r'Ekvationen \(\dfrac{x+a}{x-4}=3\) har en konstant \(a\).')
      + p(r'För vilket värde på \(a\) saknar ekvationen lösning?'),
      [li(r'Multiplicera med \(x-4\), där \(x\neq4\)', al(r'x+a&=3x-12', r'2x&=a+12', r'x&=\frac{a+12}{2}')),
       li('Det enda som kan gå fel är att kandidaten blir 4', p(r'Då blir nämnaren 0 och lösningen förkastas.')),
       li(r'Sätt \(\frac{a+12}{2}=4\)', mt(r'a+12=8\quad\Rightarrow\quad a=-4'))],
      r'\(a=-4\)', r'Lös ut \(x\) uttryckt i \(a\). När blir lösningen ett värde som inte är tillåtet?', -4,
      formaga=('problemlösning', 'resonemang'))

    K(FL, 4, p(r'Lös ekvationen \(\dfrac{x+4}{x-1}-\dfrac{2}{x+1}=\dfrac{10}{x^2-1}\).'),
      [li(r'Gemensam nämnare \(x^2-1=(x-1)(x+1)\)', p(r'Uttrycken är inte definierade för \(x=\pm1\).'),
          mt(r'(x+4)(x+1)-2(x-1)=10')),
       li('Multiplicera ut och samla', al(r'x^2+5x+4-2x+2&=10', r'x^2+3x-4&=0')),
       li(PQ, mt(r'x=-\frac{3}{2}\pm\sqrt{\frac{9}{4}+4}=-\frac{3}{2}\pm\frac{5}{2}')),
       li('Pröva kandidaterna', p(r'\(x=1\) gör nämnaren 0 och förkastas. \(x=-4\) fungerar.'))],
      r'\(x=-4\)', r'Multiplicera alla termer med \(x^2-1\). En av lösningarna till andragradsekvationen måste förkastas.', -4,
      formaga=('problemlösning',))

    assert abs(1 / 6 + 1 / 12 - 1 / 4) < 1e-12
    K(FP, 4, p('Två rör fyller en pool. Det större röret fyller poolen ensamt på 6 timmar kortare tid än det mindre röret. '
               'Tillsammans fyller de poolen på 4 timmar.') + p('Hur lång tid tar det för det större röret ensamt?'),
      [li(r'Det större röret tar \(x\) h och det mindre \(x+6\) h', mt(r'\frac{1}{x}+\frac{1}{x+6}=\frac{1}{4}')),
       li(r'Multiplicera med \(4x(x+6)\)', al(r'4(x+6)+4x&=x(x+6)', r'x^2-2x-24&=0')),
       li(PQ, mt(r'x=1\pm\sqrt{1+24}=1\pm5')),
       li('Bara positiv tid', p(r'\(x=-4\) förkastas, så det större röret tar 6 timmar.'))],
      '6 timmar', r'Hur stor del av poolen fyller varje rör på en timme? Kalla det större rörets tid \(x\).', 6, enhet='h',
      formaga=('problemlösning',))

    K(FP, 4, p(r'Ekvationen \(\dfrac{k}{x}=x-2\) har en konstant \(k\).')
      + p(r'Bestäm alla värden på \(k\) som gör att ekvationen har exakt en lösning.'),
      [li(r'Multiplicera med \(x\), där \(x\neq0\)', mt(r'k=x^2-2x\quad\Leftrightarrow\quad x^2-2x-k=0')),
       li(PQ, mt(r'x=1\pm\sqrt{1+k}')),
       li(r'Fall 1: dubbelrot när \(1+k=0\)', p(r'\(k=-1\) ger bara \(x=1\), som inte är 0. Det är en lösning.')),
       li(r'Fall 2: en av rötterna är \(x=0\)', p(r'\(x=0\) i \(x^2-2x-k=0\) ger \(k=0\). Då är rötterna 0 och 2. '
                                              r'\(x=0\) förkastas, så bara \(x=2\) blir kvar.')),
       li('Övriga k', p(r'För \(k\gt-1\) och \(k\neq0\) finns två rötter som båda fungerar. För \(k\lt-1\) finns ingen lösning.'))],
      r'\(k=-1\) eller \(k=0\)', r'Andragradsekvationen kan ha en dubbelrot, men den kan också ha roten \(x=0\), som inte är tillåten.',
      [-1, 0], mangd='k', formaga=('problemlösning', 'resonemang'))

    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
