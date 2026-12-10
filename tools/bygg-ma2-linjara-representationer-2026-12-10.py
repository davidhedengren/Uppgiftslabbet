r"""Påfyllnad Ma2 linjära representationer (10 december 2026), omgång 32 i den löpande Ma2-påfyllnaden.

Området hade 52 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2) som växlar
mellan tabell, text, formel och graf: formler ur tabeller med lika och olika steg, saknade tabellvärden, modeller ur text
(parkering, ljus, hantverkare, frys, flygplan, sjönivå, bensin, hyrbil, tryckeri), tolkning av k i en formel, avläsning och
ekvationer ur grafer, linjer som fortsätter utanför figuren, två tunnor, två sparplaner, två linjers skärningspunkt och två
fordon som möts. Inga svar upprepar ett annat kort i området. Logg: agent/MA2_LINJARA_REPRESENTATIONER_2026-12-10.md.

  python tools/bygg-ma2-linjara-representationer-2026-12-10.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, p, li, BLA, ORA, ROD  # noqa: E402

_spec = importlib.util.spec_from_file_location('bl', Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py')
_bl = importlib.util.module_from_spec(_spec)
_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr, r_, linje = _bl.gr, _bl.r_, _bl.linje

G = Omgang('linjara_representationer', 1, K2ABC, 'ma2 linjära representationer 2026-12-10')
K = G.K
TF, VX, RG = 'Från tabell till formel', 'Växla mellan text, graf och formel', 'Räta linjer i grafer'
KF = r'Riktningskoefficienten: \(k=\dfrac{\Delta y}{\Delta x}=\dfrac{y_2-y_1}{x_2-x_1}\)'
RL = r'Räta linjens ekvation: \(y=kx+m\)'
MM = r'Räta linjens ekvation \(y=kx+m\), där \(m\) är \(y\)-värdet när \(x=0\)'
LM = r'Linjär modell: \(y=kx+m\), där \(k\) är ändringen per enhet och \(m\) är startvärdet'
SKP = r'Lika stora värden: sätt uttrycken lika, \(k_1x+m_1=k_2x+m_2\)'
TAB = r'I en linjär tabell ändras \(y\) lika mycket för varje lika stort steg i \(x\): \(k=\dfrac{\Delta y}{\Delta x}\)'


def UT(*a, svar, **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='uttryck')
    return q


def bygg():
    # ================================================================== nivå 1
    UT(TF, 1, p('Tabellen visar ett linjärt samband.')
       + tabell([r'\(x\)', '0', '1', '2', '3'], [[r'\(y\)', '2', '6', '10', '14']])
       + p(r'Skriv sambandet på formen \(y=kx+m\).'),
       [li(TAB, mt(r'k=\frac{6-2}{1-0}=4')),
        li(MM, p(r'När \(x=0\) är \(y=2\), så \(m=2\).'))],
       r'\(y=4x+2\)', 'Hur mycket ökar y för varje steg i x? Vilket y-värde hör till x = 0?', svar='y=4x+2')

    UT(TF, 1, p('Tabellen visar ett linjärt samband.')
       + tabell([r'\(x\)', '0', '2', '4', '6'], [[r'\(y\)', '10', '9', '8', '7']])
       + p(r'Skriv sambandet på formen \(y=kx+m\).'),
       [li(TAB, p(r'När \(x\) ökar med 2 minskar \(y\) med 1.') + mt(r'k=\frac{-1}{2}=-0{,}5')),
        li(MM, p(r'När \(x=0\) är \(y=10\), så \(m=10\).'))],
       r'\(y=-0{,}5x+10\)', 'Stegen i x är 2, inte 1. Hur mycket ändras y för varje steg på 1?', svar='y=-0.5x+10')

    UT(TF, 1, p(r'Tabellen visar parkeringsavgiften \(K\) kr för \(x\) timmar.')
       + tabell([r'\(x\) (timmar)', '0', '1', '2', '3'], [[r'\(K\) (kr)', '30', '45', '60', '75']])
       + p(r'Skriv en formel för \(K\).'),
       [li(TAB, mt(r'k=\frac{45-30}{1}=15') + p('Varje timme kostar 15 kr.')),
        li(LM, p(r'Startavgiften är 30 kr, så \(m=30\).') + mt(r'K=15x+30'))],
       r'\(K=15x+30\)', 'Vad kostar varje extra timme? Vad betalar man redan vid 0 timmar?', svar='K=15x+30',
       formaga=('modellering', 'procedur'))

    UT(VX, 1, p(r'Ett ljus är 25 cm långt. Det brinner ner 1,5 cm varje timme. Skriv ljusets längd \(L\) cm som en funktion av tiden \(t\) timmar.'),
       [li(LM, p(r'Ljuset blir kortare, så \(k=-1{,}5\). Från början är det 25 cm, så \(m=25\).')),
        li('Formeln', mt(r'L=25-1{,}5t'))],
       r'\(L=25-1{,}5t\)', 'Ljuset blir kortare. Vilket tecken ska talet 1,5 ha?', svar='L=25-1.5t', formaga=('modellering',))

    r = 'Bilen gör av med 0,6 liter bensin per mil.'
    K(VX, 1, p(r'Mängden bensin i en bils tank efter \(x\) mil är \(y=45-0{,}6x\) liter. Vad betyder talet 0,6?'),
      [li(LM, p(r'Här är \(k=-0{,}6\) och \(m=45\).')),
       li(r'Tolka \(k\)', p('För varje mil minskar bensinen med 0,6 liter. Talet 45 är bensinen i tanken från början.'))],
      r, 'Talet 0,6 står framför x. Vad händer med y när x ökar med 1?', r, fmt='text', formaga=('begrepp', 'modellering'),
      alt=[('Tanken rymmer 0,6 liter.', 'Tanken innehåller 45 liter från början, så det kan inte vara hela tanken.'),
           (r, None),
           ('Bilen har kört 0,6 mil.', 'Antalet mil är x. Talet 0,6 multipliceras med x.'),
           ('Bensinen tar slut efter 0,6 mil.', r'Bensinen tar slut när \(y=0\), det vill säga efter 75 mil.')])

    K(VX, 1, p(r'En frys slås på. Under de första 15 minuterna är temperaturen \(T=20-3t\) °C, där \(t\) är tiden i minuter. Vilken temperatur har frysen efter 2 minuter?'),
      [li(r'Sätt in \(t=2\) i formeln \(T=20-3t\)', mt(r'T=20-3\cdot2=14'))],
      'Temperaturen är 14 °C.', 'Sätt in t = 2 i formeln.', 14, enhet='°C')

    f = linje(-2, 6)
    K(RG, 1, p('Figuren visar en rät linje.')
      + gr([(f, BLA, -2.5, 4)], -3, 4, -2, 12, r_(-3, 4, 1), r_(-2, 12, 2), 'En fallande rät linje genom (0, 6) och (3, 0)')
      + p(r'Läs av vilket \(y\)-värde linjen har när \(x=-2\).'),
      [li(r'Gå från \(x=-2\) på \(x\)-axeln upp till linjen och läs av \(y\)', p(r'Linjen går genom \((-2,\ 10)\).')),
       li(r'Kontroll med linjens ekvation \(y=-2x+6\)', mt(r'y=-2\cdot(-2)+6=10'))],
      r'\(y=10\)', 'Leta upp punkten på linjen rakt ovanför x = −2 och läs av dess y-värde.', 10)

    f = linje(3, -2)
    UT(RG, 1, p('Figuren visar en rät linje.')
       + gr([(f, BLA, -1, 3)], -1, 3, -5, 7, r_(-1, 3, 1), r_(-5, 7, 1), 'En rät linje genom (0, −2) och (2, 4)',
            punkter=[(0, -2, '', 0, 0, 'start'), (2, 4, '', 0, 0, 'start')], H=320)
       + p(r'Vilken ekvation har den räta linjen i figuren? Skriv den på formen \(y=kx+m\).'),
       [li(MM, p(r'Linjen skär \(y\)-axeln i \((0,\ -2)\), så \(m=-2\).')),
        li(KF, p(r'Linjen går genom \((0,\ -2)\) och \((2,\ 4)\).') + mt(r'k=\frac{4-(-2)}{2-0}=3'))],
       r'\(y=3x-2\)', 'Var skär linjen y-axeln? Hur många steg uppåt går den för varje steg åt höger?', svar='y=3x-2')

    f = linje(-1, 3)
    r = r'\(y=-x+3\)'
    K(RG, 1, p('Figuren visar en rät linje.')
      + gr([(f, BLA, -1, 4)], -1, 4, -2, 5, r_(-1, 4, 1), r_(-2, 5, 1), 'En fallande rät linje genom (0, 3) och (3, 0)')
      + p('Vilken ekvation har linjen?'),
      [li(MM, p(r'Linjen skär \(y\)-axeln i \((0,\ 3)\), så \(m=3\).')),
       li(KF, p(r'Linjen går ett steg nedåt för varje steg åt höger, så \(k=-1\).'))],
      r, 'Lutar linjen uppåt eller nedåt? Var skär den y-axeln?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y=x+3\)', 'Den linjen stiger. Linjen i figuren lutar nedåt, så k är negativt.'),
           (r, None),
           (r'\(y=3x-1\)', r'Här har \(k\) och \(m\) fel värden. Linjen skär \(y\)-axeln i 3, inte i \(-1\).'),
           (r'\(y=-3x+3\)', r'Med \(k=-3\) skulle linjen gå tre steg nedåt för varje steg åt höger.')])

    K(TF, 1, p('Tabellen visar ett linjärt samband, men ett värde saknas.')
      + tabell([r'\(x\)', '0', '1', '2', '3'], [[r'\(y\)', '−3', '?', '9', '15']])
      + p(r'Vilket \(y\)-värde saknas?'),
      [li(TAB, p(r'Från \(x=2\) till \(x=3\) ökar \(y\) med \(15-9=6\).')),
       li(r'Lägg till 6 från \(x=0\)', mt(r'y=-3+6=3') + p(r'Kontroll: \(3+6=9\).'))],
      r'\(y=3\)', 'Hur mycket ökar y för varje steg i x? Börja från x = 0.', 3)

    UT(VX, 1, p(r'En hantverkare tar 450 kr för resan och 380 kr per timme. Skriv kostnaden \(K\) kr som en funktion av antalet timmar \(x\).'),
       [li(LM, p(r'Kostnaden per timme är \(k=380\). Resan kostar alltid 450 kr, så \(m=450\).') + mt(r'K=380x+450'))],
       r'\(K=380x+450\)', 'Vilket belopp beror på antalet timmar, och vilket betalar man en gång?', svar='K=380x+450',
       formaga=('modellering',))

    f = linje(-15, 60)
    K(RG, 1, p(r'En cyklist cyklar mot ett mål. Grafen visar hur många km hon har kvar efter \(x\) timmar.')
      + gr([(f, BLA, 0, 4)], 0, 5, 0, 70, r_(0, 5, 1), r_(0, 70, 10), 'Sträckan kvar minskar från 60 km till 0 km på 4 timmar',
           xl='tid (h)', yl='kvar (km)', ml=52)
      + p('Hur många km cyklar hon varje timme?'),
      [li(r'Läs av två punkter', p(r'Grafen går genom \((0,\ 60)\) och \((4,\ 0)\).')),
       li(KF, mt(r'k=\frac{0-60}{4-0}=-15') + p('Sträckan som är kvar minskar med 15 km varje timme.'))],
      'Hon cyklar 15 km varje timme.', 'Hur många km cyklar hon totalt, och på hur lång tid?', 15, enhet='km',
      formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 2
    UT(TF, 2, p('Tabellen visar ett linjärt samband.')
       + tabell([r'\(x\)', '2', '4', '6', '10'], [[r'\(y\)', '1', '6', '11', '21']])
       + p(r'Bestäm sambandet på formen \(y=kx+m\).'),
       [li(KF, mt(r'k=\frac{6-1}{4-2}=\frac52=2{,}5')),
        li(r'Sätt in punkten \((2,\ 1)\) i \(y=kx+m\) och lös ut \(m\)', mt(r'1=2{,}5\cdot2+m\quad\Rightarrow\quad m=-4')),
        li('Kontroll med den sista kolumnen', mt(r'2{,}5\cdot10-4=21'))],
       r'\(y=2{,}5x-4\)', 'Tabellen börjar inte på x = 0. Räkna ut k först och sätt sedan in en punkt.', svar='y=2.5x-4')

    UT(TF, 2, p('Tabellen visar ett linjärt samband.')
       + tabell([r'\(x\)', '−2', '1', '4', '7'], [[r'\(y\)', '7', '−2', '−11', '−20']])
       + p(r'Bestäm sambandet på formen \(y=kx+m\).'),
       [li(KF, mt(r'k=\frac{-2-7}{1-(-2)}=\frac{-9}{3}=-3')),
        li(r'Sätt in punkten \((1,\ -2)\) i \(y=kx+m\)', mt(r'-2=-3\cdot1+m\quad\Rightarrow\quad m=1')),
        li('Kontroll', mt(r'-3\cdot7+1=-20'))],
       r'\(y=-3x+1\)', 'Stegen i x är 3. Hur mycket ändras y per steg på 1?', svar='y=-3x+1')

    K(VX, 2, p(r'Ett flygplan är på höjden 9 600 m och sjunker 400 m per minut. Efter hur många minuter är planet på höjden 2 000 m?'),
      [li(LM, mt(r'h=9\,600-400t')),
       li(r'Sätt \(h=2\,000\) och lös ekvationen', mt(r'9\,600-400t=2\,000\quad\Rightarrow\quad 400t=7\,600\quad\Rightarrow\quad t=19'))],
      'Efter 19 minuter.', 'Skriv först en formel för höjden efter t minuter.', 19, enhet='min', formaga=('modellering', 'procedur'))

    K(VX, 2, p(r'Efter ett kraftigt regn är vattennivån i en sjö \(y\) cm över den normala nivån, där \(y=42-1{,}5x\) och \(x\) är antalet dagar efter regnet. Efter hur många dagar är sjön tillbaka på normal nivå?'),
      [li(r'Normal nivå betyder \(y=0\)', mt(r'42-1{,}5x=0')),
       li('Lös ekvationen', mt(r'1{,}5x=42\quad\Rightarrow\quad x=28'))],
      'Efter 28 dagar.', 'Vilket värde har y när sjön är på normal nivå?', 28, enhet='dagar', formaga=('modellering', 'begrepp'))

    f = lambda x: 2 * x / 3 + 1  # noqa: E731
    UT(RG, 2, p('Figuren visar en rät linje.')
       + gr([(f, BLA, -1.5, 6)], -2, 6, -1, 5, r_(-2, 6, 1), r_(-1, 5, 1), 'En rät linje genom (0, 1), (3, 3) och (6, 5)',
            punkter=[(0, 1, '', 0, 0, 'start'), (3, 3, '', 0, 0, 'start'), (6, 5, '', 0, 0, 'start')])
       + p(r'Linjen går inte genom ett rutkryss för varje heltal \(x\). Bestäm linjens ekvation.'),
       [li(MM, p(r'Linjen skär \(y\)-axeln i \((0,\ 1)\), så \(m=1\).')),
        li(KF, p(r'Linjen går genom rutkrysset \((3,\ 3)\).') + mt(r'k=\frac{3-1}{3-0}=\frac23'))],
       r'\(y=\dfrac23x+1\)', 'Var skär linjen y-axeln? Följ linjen åt höger till nästa ställe där den går exakt genom ett rutkryss.',
       svar='y=2x/3+1')

    f = linje(5, 10)
    UT(RG, 2, p(r'Grafen visar höjden \(y\) cm för en växt \(x\) veckor efter att den planterades.')
       + gr([(f, BLA, 0, 6)], 0, 6, 0, 40, r_(0, 6, 1), r_(0, 40, 5), 'Växtens höjd ökar från 10 cm till 40 cm på 6 veckor',
            xl='veckor', yl='höjd (cm)', ml=48)
       + p(r'Skriv sambandet på formen \(y=kx+m\).'),
       [li(MM, p(r'Vid planteringen är växten 10 cm, så \(m=10\).')),
        li(KF, p(r'Grafen går genom \((0,\ 10)\) och \((6,\ 40)\).') + mt(r'k=\frac{40-10}{6-0}=5'))],
       r'\(y=5x+10\)', 'Hur hög var växten när den planterades? Hur mycket växer den per vecka?', svar='y=5x+10',
       formaga=('modellering', 'procedur'))

    K(TF, 2, p('Tabellen visar ett linjärt samband.')
      + tabell([r'\(x\)', '0', '5', '10', '15'], [[r'\(y\)', '3', '5', '7', '9']])
      + p(r'Bestäm \(y\) när \(x=50\).'),
      [li(TAB, mt(r'k=\frac{5-3}{5-0}=0{,}4')),
       li(RL, p(r'När \(x=0\) är \(y=3\), så \(m=3\).') + mt(r'y=0{,}4x+3')),
       li(r'Sätt in \(x=50\)', mt(r'y=0{,}4\cdot50+3=23'))],
      r'\(y=23\)', 'Bestäm först en formel. Att fortsätta tabellen tar lång tid.', 23)

    r = r'\(y\): 3, 1, −1'
    K(VX, 2, p(r'Vilka \(y\)-värden får funktionen \(y=-2x+3\) när \(x=0\), \(x=1\) och \(x=2\)?'),
      [li(RL, p(r'Här är \(k=-2\) och \(m=3\).')),
       li('Sätt in värdena', mt(r'-2\cdot0+3=3,\qquad -2\cdot1+3=1,\qquad -2\cdot2+3=-1'))],
      r, 'Börja med x = 0. Hur ändras y för varje steg i x?', r, fmt='text', formaga=('procedur', 'begrepp'),
      alt=[(r'\(y\): 3, 5, 7', r'Här ökar \(y\) med 2. Med \(k=-2\) ska \(y\) minska med 2 för varje steg.'),
           (r, None),
           (r'\(y\): −2, 1, 4', r'Här har \(k\) och \(m\) bytt plats: raden börjar på \(-2\) och ökar med 3.'),
           (r'\(y\): 1, −1, −3', r'Det är värdena för \(x=1,\ 2,\ 3\). När \(x=0\) är \(y=3\).')])

    K(TF, 2, p('Tabellen visar hur mycket bensin det finns kvar i en bils tank efter olika körsträckor.')
      + tabell(['sträcka (mil)', '0', '10', '20', '30'], [['bensin (liter)', '48', '42', '36', '30']])
      + p('Hur långt kan bilen köra innan tanken är tom, om förbrukningen är densamma?'),
      [li(TAB, mt(r'k=\frac{42-48}{10}=-0{,}6') + p('Bilen gör av med 0,6 liter per mil.')),
       li(LM, mt(r'y=48-0{,}6x')),
       li(r'Tanken är tom när \(y=0\)', mt(r'48-0{,}6x=0\quad\Rightarrow\quad x=\frac{48}{0{,}6}=80'))],
      'Bilen kan köra 80 mil.', 'Hur många liter går det åt per mil? Hur många liter fanns från början?', 80, enhet='mil',
      formaga=('modellering', 'procedur'))

    f = linje(-0.5, 4)
    r = r'\(x<4\)'
    K(RG, 2, p(r'Figuren visar linjen \(y=-0{,}5x+4\).')
      + gr([(f, BLA, 0, 8)], 0, 8, 0, 5, r_(0, 8, 1), r_(0, 5, 1), 'En fallande rät linje genom (0, 4) och (8, 0)')
      + p(r'För vilka \(x\) är \(y>2\)?'),
      [li(r'Linjen har \(y=2\) där \(-0{,}5x+4=2\)', mt(r'-0{,}5x=-2\quad\Rightarrow\quad x=4') + p(r'Grafen går genom \((4,\ 2)\).')),
       li('Linjen är fallande', p(r'Till vänster om \(x=4\) ligger linjen ovanför \(y=2\).'))],
      r, 'Var har linjen y = 2? Ligger linjen högre till vänster eller till höger om den punkten?', r, fmt='text',
      formaga=('begrepp', 'procedur'),
      alt=[(r'\(x>4\)', r'Till höger om \(x=4\) är \(y\) mindre än 2, eftersom linjen faller.'),
           (r, None),
           (r'\(x<2\)', r'Talet 2 är ett \(y\)-värde. Linjen har \(y=2\) när \(x=4\).'),
           (r'\(x>2\)', r'Talet 2 är ett \(y\)-värde, och linjen är fallande.')])

    # ================================================================== nivå 3
    K(VX, 3, p(r'Abonnemang A kostar \(K=0{,}8x+120\) kr för \(x\) minuters samtal. Tabellen visar kostnaden för abonnemang B.')
      + tabell(['minuter', '0', '100', '200'], [['kostnad B (kr)', '50', '200', '350']])
      + p('Vid hur många minuter kostar abonnemangen lika mycket?'),
      [li(TAB + '. Bestäm formeln för B', mt(r'k=\frac{200-50}{100}=1{,}5,\qquad K=1{,}5x+50')),
       li(SKP, mt(r'0{,}8x+120=1{,}5x+50\quad\Rightarrow\quad 70=0{,}7x\quad\Rightarrow\quad x=100')),
       li('Kontroll', mt(r'0{,}8\cdot100+120=200,\qquad 1{,}5\cdot100+50=200'))],
      'Vid 100 minuter.', 'Skriv en formel för B ur tabellen. Sätt sedan formlerna lika.', 100, enhet='min',
      formaga=('modellering', 'procedur'))

    fa, fb = linje(-2, 30), linje(1, 3)
    K(RG, 3, p('Graferna visar hur många liter vatten det finns i två tunnor de första 6 minuterna. Tunna A töms och tunna B fylls. Mängderna ändras på samma sätt efteråt.')
      + gr([(fa, BLA, 0, 6), (fb, ROD, 0, 6)], 0, 7, 0, 32, r_(0, 7, 1), r_(0, 32, 2), 'Tunna A minskar från 30 till 18 liter och tunna B ökar från 3 till 9 liter på 6 minuter',
           texter=[(2.5, 28.5, 'A', BLA), (2.5, 8.5, 'B', ROD)], xl='min', yl='liter', ml=46, H=440)
      + p('Efter hur många minuter innehåller tunnorna lika mycket vatten?'),
      [li(LM + '. Läs av start och ändring', p('Tunna A: 30 liter från början och 2 liter mindre per minut. Tunna B: 3 liter från början och 1 liter mer per minut.')
          + mt(r'A=30-2x,\qquad B=3+x')),
       li(SKP, mt(r'30-2x=3+x\quad\Rightarrow\quad 27=3x\quad\Rightarrow\quad x=9')),
       li('Kontroll', mt(r'30-2\cdot9=12,\qquad 3+9=12'))],
      'Efter 9 minuter.', 'Graferna skär inte varandra i figuren. Skriv en formel för varje tunna.', 9, enhet='min',
      formaga=('modellering', 'problemlösning'))

    q = K(TF, 3, p('Tabellen visar en linjär funktion. Två värden saknas.')
          + tabell([r'\(x\)', '1', '4', r'\(a\)', '10'], [[r'\(y\)', '5', '14', '20', r'\(b\)']])
          + p(r'Bestäm \(a\) och \(b\).'),
          [li(KF, mt(r'k=\frac{14-5}{4-1}=3')),
           li(RL, mt(r'5=3\cdot1+m\quad\Rightarrow\quad m=2,\qquad y=3x+2')),
           li(r'Bestäm \(a\) ur \(y=20\)', mt(r'3a+2=20\quad\Rightarrow\quad a=6')),
           li(r'Bestäm \(b\) ur \(x=10\)', mt(r'b=3\cdot10+2=32'))],
          r'\(a=6\) och \(b=32\)', 'Använd de två hela kolumnerna för att bestämma formeln.', [6, 32])
    ordnad(q, [6, 32], ['a', 'b'])

    K(VX, 3, p('En hyrbil kostar 600 kr per dygn och 2,50 kr per körd km. Under en helg hyrde Sara bilen i 2 dygn och betalade 1 525 kr. Hur många km körde hon?'),
      [li(LM, p(r'Två dygn kostar \(2\cdot600=1\,200\) kr.') + mt(r'K=2{,}5x+1\,200')),
       li(r'Sätt \(K=1\,525\)', mt(r'2{,}5x+1\,200=1\,525\quad\Rightarrow\quad 2{,}5x=325\quad\Rightarrow\quad x=130'))],
      'Sara körde 130 km.', 'Vad kostar de två dygnen? Hur mycket av beloppet är kostnaden för kilometrarna?', 130, enhet='km',
      formaga=('modellering', 'procedur'))

    f = linje(0.5, 2)
    K(RG, 3, p('Figuren visar en rät linje som fortsätter åt båda hållen.')
      + gr([(f, BLA, -2, 5)], -2, 5, 0, 5, r_(-2, 5, 1), r_(0, 5, 1), 'En stigande rät linje genom (−2, 1), (0, 2) och (4, 4)',
           punkter=[(-2, 1, '', 0, 0, 'start'), (4, 4, '', 0, 0, 'start')])
      + p('Bestäm linjens nollställe.'),
      [li(KF, p(r'Linjen går genom \((-2,\ 1)\) och \((4,\ 4)\).') + mt(r'k=\frac{4-1}{4-(-2)}=\frac36=0{,}5')),
       li(MM, p(r'Linjen skär \(y\)-axeln i \((0,\ 2)\).') + mt(r'y=0{,}5x+2')),
       li(r'Nollstället: sätt \(y=0\)', mt(r'0{,}5x+2=0\quad\Rightarrow\quad x=-4'))],
      r'Nollstället är \(x=-4\).', 'Nollstället ligger utanför figuren. Bestäm linjens ekvation först.', -4,
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 4
    q = K(TF, 4, p(r'Ett tryckeri trycker namn på tröjor. Priset är en fast avgift plus ett lika stort belopp per tröja. Tabellen visar några beställningar.')
          + tabell(['antal tröjor', '10', '25', '40'], [['pris (kr)', '1 150', '2 125', '3 100']])
          + p('Hur stor är den fasta avgiften, och vad kostar 100 tröjor?'),
          [li(KF, mt(r'k=\frac{2\,125-1\,150}{25-10}=\frac{975}{15}=65') + p('Varje tröja kostar 65 kr.')),
           li(r'Den fasta avgiften är \(m\) i \(y=kx+m\)', mt(r'1\,150=65\cdot10+m\quad\Rightarrow\quad m=500')),
           li('Kontroll med den tredje beställningen', mt(r'65\cdot40+500=3\,100')),
           li(r'Sätt in \(x=100\)', mt(r'y=65\cdot100+500=7\,000'))],
          'Den fasta avgiften är 500 kr, och 100 tröjor kostar 7 000 kr.', 'Hur mycket dyrare blir 15 extra tröjor? Räkna sedan bakåt till 0 tröjor.',
          [500, 7000], mr=True, formaga=('modellering', 'problemlösning'))
    ordnad(q, [500, 7000], ['fast avgift (kr)', 'pris för 100 tröjor (kr)'])

    f = linje(150, 400)
    K(VX, 4, p(r'Lisa och Omar sparar pengar. Grafen visar hur mycket Lisa har sparat efter \(x\) månader. Omar har sparat \(S=850+75x\) kr efter \(x\) månader.')
      + gr([(f, BLA, 0, 10)], 0, 10, 0, 2000, r_(0, 10, 1), r_(0, 2000, 200), 'Lisas sparande ökar från 400 kr till 1 000 kr på 4 månader',
           xl='månader', yl='kr', ml=56, H=320)
      + p('Efter hur många månader har de sparat lika mycket?'),
      [li(LM + '. Läs av Lisas graf', p(r'Lisa börjar med 400 kr och har 1 000 kr efter 4 månader.')
          + mt(r'k=\frac{1\,000-400}{4}=150,\qquad L=150x+400')),
       li(SKP, mt(r'150x+400=75x+850\quad\Rightarrow\quad 75x=450\quad\Rightarrow\quad x=6')),
       li('Kontroll', mt(r'150\cdot6+400=1\,300,\qquad 850+75\cdot6=1\,300'))],
      'Efter 6 månader.', 'Skriv en formel för Lisas sparande ur grafen och sätt den lika med Omars.', 6, enhet='månader',
      formaga=('modellering', 'problemlösning'))

    f1, f2 = linje(1, 1), linje(-2, 6)
    q = K(RG, 4, p('Figuren visar två räta linjer.')
          + gr([(f1, BLA, -1, 4), (f2, ROD, -0.5, 3.5)], -1, 4, -1, 7, r_(-1, 4, 1), r_(-1, 7, 1), 'Två räta linjer, en stigande genom (0, 1) och (2, 3) och en fallande genom (0, 6) och (2, 2)',
               texter=[(3.6, 4.0, '1', BLA), (1.2, 4.6, '2', ROD)], H=320)
          + p('Bestäm skärningspunktens koordinater exakt.'),
          [li(RL + '. Läs av linjerna', p(r'Linje 1 går genom \((0,\ 1)\) och \((2,\ 3)\). Linje 2 går genom \((0,\ 6)\) och \((2,\ 2)\).')
              + mt(r'y=x+1,\qquad y=-2x+6')),
           li(SKP, mt(r'x+1=-2x+6\quad\Rightarrow\quad 3x=5\quad\Rightarrow\quad x=\frac53')),
           li(r'Sätt in \(x\) i \(y=x+1\)', mt(r'y=\frac53+1=\frac83'))],
          r'Skärningspunkten är \(\left(\dfrac53,\ \dfrac83\right)\).', 'Skärningspunkten ligger inte i ett rutkryss. Bestäm båda linjernas ekvationer.',
          [round(5 / 3, 6), round(8 / 3, 6)], formaga=('procedur', 'problemlösning'))
    ordnad(q, [round(5 / 3, 6), round(8 / 3, 6)], ['x', 'y'], tol=0.01)

    # ================================================================== nivå 5
    K(TF, 5, p(r'Tabellen visar en linjär funktion \(f\).')
      + tabell([r'\(x\)', '1', '3', '7'], [[r'\(f(x)\)', r'\(a\)', '11', r'\(2a+1\)']])
      + p(r'Bestäm \(a\).'),
      [li(KF + ' är lika för alla par av punkter', mt(r'\frac{11-a}{3-1}=\frac{(2a+1)-11}{7-3}')),
       li('Lös ekvationen', mt(r'\frac{11-a}{2}=\frac{2a-10}{4}\quad\Rightarrow\quad 22-2a=2a-10\quad\Rightarrow\quad a=8')),
       li('Kontroll', p(r'Tabellen blir 8, 11, 17. Lutningarna är \(\frac{3}{2}\) och \(\frac{6}{4}\), och de är lika.'))],
      r'\(a=8\)', 'Lutningen mellan första och andra punkten är lika stor som mellan andra och tredje.', 8,
      formaga=('problemlösning', 'resonemang'))

    f = linje(60, 0)
    q = K(VX, 5, p(r'En bil kör från Jönköping mot Linköping. Grafen visar hur långt från Jönköping bilen är efter \(t\) timmar. Samtidigt kör en buss från Linköping mot Jönköping. Bussens avstånd från Jönköping är \(s=120-40t\) km.')
          + gr([(f, BLA, 0, 2)], 0, 2.5, 0, 140, r_(0, 2.5, 0.5), r_(0, 140, 20), 'Bilens avstånd från Jönköping ökar från 0 km till 120 km på 2 timmar',
               xl='tid (h)', yl='km', ml=50)
          + p('När möts bilen och bussen, och hur långt från Jönköping är de då?'),
          [li(LM + '. Läs av bilens graf', p(r'Bilen kör 120 km på 2 timmar, det vill säga 60 km per timme.') + mt(r's=60t')),
           li(r'De möts när de har samma avstånd från Jönköping: \(60t=120-40t\)', mt(r'100t=120\quad\Rightarrow\quad t=1{,}2')),
           li(r'Avståndet från Jönköping', mt(r's=60\cdot1{,}2=72'))],
          'De möts efter 1,2 timmar, 72 km från Jönköping.', 'Skriv en formel för bilens avstånd ur grafen. Sätt den lika med bussens.',
          [1.2, 72], formaga=('modellering', 'problemlösning'))
    ordnad(q, [1.2, 72], ['tid (h)', 'avstånd från Jönköping (km)'])


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
