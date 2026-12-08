"""Påfyllnad Ma2 jämföra exponential- och potensfunktioner (9 december 2026), omgång 10 i den löpande Ma2-påfyllnaden.

Området hade 41 kort (Ma2b och Ma2c). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3,
nivå 5: 2): känna igen potens- och exponentialfunktioner och -ekvationer (formel, sammanhang, egenskap), funktionsvärden,
kvoter och differenser, tabeller med följare och plantor, förändringsfaktor ur graf, n och k ur tabell eller två värden,
hur funktionsvärdet ändras när x ökar med ett steg, tredubblas eller ökar med 50 %, när en exponentialfunktion går om en
potensfunktion (appar, algoritmer, intäkter), olikheter med två skärningspunkter och varför procentökningen för en
potensfunktion avtar. Alla svar räknas om här. Logg: agent/MA2_JAMFORA_EXP_POT_2026-12-09.md.

  python tools/bygg-ma2-jamfora-exp-pot-2026-12-09.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2BC, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, ORA, BLA  # noqa: E402

G = Omgang('jamfora_exponential_potens', 2, K2BC, 'ma2 jamfora exp pot 2026-12-09')
K = G.K
J, C, GT = 'Jämföra tillväxt och funktionsvärden', 'Klassificera funktionstyp', 'Jämföra med grafer och tabeller'
POT = r'Potensfunktion: \(y=k\cdot x^n\), där \(x\) står i basen'
EXP = r'Exponentialfunktion: \(y=C\cdot a^x\), där \(x\) står i exponenten'


def forsta(villkor, fran, till=200):
    """Första heltalet från `fran` där villkoret gäller."""
    return next(x for x in range(fran, till) if villkor(x))


def intervall(q, svar):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0.01, svarFormat='intervall')
    return q


def bygg():
    # ================================================================== nivå 1
    r = r'\(g(x)=3x^4\)'
    K(C, 1, p('Vilken av funktionerna är en potensfunktion?'),
      [li(POT, p('Exponenten är ett fast tal och variabeln står i basen.')),
       li(r'\(g(x)=3x^4\) har formen \(k\cdot x^n\) med \(k=3\) och \(n=4\)',
          p(r'\(f\) och \(k\) har \(x\) i exponenten och är exponentialfunktioner. \(h\) har konstanttermen \(+3\).'))],
      r'\(g(x)=3x^4\) är en potensfunktion.', r'I en potensfunktion \(y=k\cdot x^n\) står \(x\) i basen. Vilken funktion har den formen?',
      r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f(x)=4\cdot3^x\)', r'Här står \(x\) i exponenten, så det är en exponentialfunktion.'),
           (r'\(h(x)=4x+3\)', r'Det är en linjär funktion med konstanttermen 3. En potensfunktion har formen \(k\cdot x^n\) utan något tillagt tal.'),
           (r, None),
           (r'\(k(x)=4\cdot0{,}5^x\)', r'Här står \(x\) i exponenten. Det är en avtagande exponentialfunktion.')])

    r = 'Potensfunktion'
    K(C, 1, p(r'En kvadrat har sidan \(s\) cm. Arean är \(A(s)\) cm². Vilken typ av funktion är \(A(s)\)?'),
      [li(r'Arean av en kvadrat: \(A(s)=s^2\)', p('Arean är sidan gånger sidan.')),
       li(r'Jämför med \(y=k\cdot x^n\)', p(r'\(A(s)=1\cdot s^2\) har \(k=1\) och \(n=2\). Variabeln står i basen, så det är en potensfunktion.'))],
      'Arean är en potensfunktion av sidan.', r'Skriv en formel för arean. Står \(s\) i basen eller i exponenten?', r, fmt='text',
      formaga=('begrepp',),
      alt=[('Linjär funktion', 'Om sidan fördubblas blir arean fyra gånger så stor, inte dubbelt så stor. Grafen är ingen rät linje.'),
           ('Exponentialfunktion', r'Variabeln står inte i exponenten. I \(A(s)=s^2\) står \(s\) i basen.'),
           (r, None),
           ('Ingen av dessa', r'\(A(s)=s^2\) har formen \(k\cdot x^n\) med \(k=1\) och \(n=2\), så den är en potensfunktion.')])

    r = 'Exponentialfunktion'
    K(C, 1, p('Mängden av ett läkemedel i blodet minskar med 20 % per timme. Vilken typ av funktion beskriver mängden som funktion av tiden?'),
      [li(r'Förändringsfaktor: \(1-0{,}20=0{,}8\)', p('Varje timme multipliceras mängden med 0,8.')),
       li(r'Samma faktor varje timme ger \(M(t)=M_0\cdot0{,}8^t\)', p('Tiden står i exponenten, så det är en exponentialfunktion.'))],
      'Mängden beskrivs av en exponentialfunktion.', 'Med vilken faktor multipliceras mängden varje timme? Är faktorn densamma hela tiden?',
      r, fmt='text', formaga=('begrepp', 'modellering'),
      alt=[('Potensfunktion', 'Mängden multipliceras med samma faktor 0,8 varje timme. Det kännetecknar en exponentialfunktion.'),
           ('Linjär funktion', 'Mängden minskar inte lika mycket varje timme, eftersom 20 % av en mindre mängd är mindre.'),
           (r, None),
           ('Andragradsfunktion', 'En andragradsfunktion har en graf som vänder. Här minskar mängden med samma faktor hela tiden.')])

    assert (4 * 3 ** 2, 4 * 2 ** 3) == (36, 32)
    q = K(J, 1, p(r'Funktionerna är \(f(x)=4x^2\) och \(g(x)=4\cdot2^x\). Beräkna \(f(3)\) och \(g(3)\).'),
          [li(r'Sätt in \(x=3\) i \(f(x)=4x^2\)', mt(r'f(3)=4\cdot3^2=4\cdot9=36')),
           li(r'Sätt in \(x=3\) i \(g(x)=4\cdot2^x\)', mt(r'g(3)=4\cdot2^3=4\cdot8=32')),
           li('Jämför', p(r'När \(x=3\) är potensfunktionen störst, eftersom \(36\gt32\).'))],
          r'\(f(3)=36\) och \(g(3)=32\).', r'I \(f\) kvadreras 3, och i \(g\) är 3 exponent. Beräkna potensen innan du multiplicerar med 4.',
          [36, 32])
    ordnad(q, [36, 32], [r'\(f(3)\)', r'\(g(3)\)'])

    assert 2 ** 10 / 10 ** 2 == 10.24
    K(J, 1, p(r'Funktionerna är \(f(x)=x^2\) och \(g(x)=2^x\). Hur många gånger större är \(g(10)\) än \(f(10)\)?'),
      [li(r'Beräkna \(f(10)=10^2\)', mt(r'f(10)=100')),
       li(r'Beräkna \(g(10)=2^{10}\)', mt(r'g(10)=1024')),
       li(r'Kvoten \(\frac{g(10)}{f(10)}\)', mt(r'\frac{1024}{100}=10{,}24'))],
      r'\(g(10)\) är 10,24 gånger större än \(f(10)\).', r'Beräkna \(2^{10}\) och \(10^2\). Dividera sedan det ena med det andra.', 10.24,
      mr=True)

    Tb = tabell([r'\(x\)', '1', '2', '3', '4'], [['Konto A', '10', '20', '40', '80'], ['Konto B', '5', '20', '45', '80']])
    assert [5 * 2 ** x for x in (1, 2, 3, 4)] == [10, 20, 40, 80] and [5 * x * x for x in (1, 2, 3, 4)] == [5, 20, 45, 80]
    r = 'Konto A'
    K(GT, 1, p(r'Tabellen visar antalet följare, i tusental, på två konton \(x\) veckor efter starten.') + Tb
      + p('Det ena kontot växer exponentiellt. Vilket?'),
      [li(r'Exponentiell tillväxt: samma kvot \(\frac{y(x+1)}{y(x)}\) i varje steg', p('Dividera varje värde med värdet veckan före.')),
       li('Kvoterna för konto A', mt(r'\frac{20}{10}=\frac{40}{20}=\frac{80}{40}=2')),
       li('Kvoterna för konto B', mt(r'\frac{20}{5}=4,\quad\frac{45}{20}=2{,}25,\quad\frac{80}{45}\approx1{,}8')),
       li('Slutsats', p(r'Konto A fördubblas varje vecka och växer exponentiellt. Konto B följer potensfunktionen \(5x^2\).'))],
      'Konto A växer exponentiellt.', 'Dividera varje värde med värdet veckan före. För vilket konto blir kvoten densamma hela tiden?', r,
      fmt='text', formaga=('begrepp',),
      alt=[('Konto B', r'Kvoterna för B är 4, 2,25 och cirka 1,8. De är inte lika, så B växer inte exponentiellt.'),
           ('Båda kontona', 'Bara konto A har samma kvot mellan alla värden. Kvoterna för B blir mindre och mindre.'),
           (r, None),
           ('Inget av kontona', r'Konto A fördubblas varje vecka: \(\frac{20}{10}=\frac{40}{20}=\frac{80}{40}=2\). Det är exponentiell tillväxt.')])

    assert (2 * 3 ** 2, 2 * 2 ** 3, 2 * 2 ** 2, 2 * 2 ** 2) == (18, 16, 8, 8)
    r = 'Planta A'
    K(J, 1, p(r'Höjden av två plantor är \(A(t)=2t^2\) cm och \(B(t)=2\cdot2^t\) cm, där \(t\) är antalet veckor. '
              'Vilken planta är högst efter 3 veckor?'),
      [li(r'Sätt in \(t=3\) i \(A(t)=2t^2\)', mt(r'A(3)=2\cdot9=18')),
       li(r'Sätt in \(t=3\) i \(B(t)=2\cdot2^t\)', mt(r'B(3)=2\cdot8=16')),
       li('Jämför', p(r'\(18\gt16\), så planta A är högst efter 3 veckor.'))],
      'Planta A är högst.', r'Sätt in \(t=3\) i båda formlerna. Beräkna potensen innan du multiplicerar med 2.', r, fmt='text',
      alt=[('Planta B', r'\(B(3)=2\cdot2^3=16\) cm, men \(A(3)=2\cdot3^2=18\) cm är mer.'),
           ('De är lika höga', 'Plantorna är lika höga efter 2 veckor, 8 cm, men inte efter 3 veckor.'),
           (r, None),
           ('Det går inte att avgöra', r'Sätt in \(t=3\) i båda formlerna och jämför värdena.')])

    r = r'\(x^5=32\)'
    K(C, 1, p('Vilken av ekvationerna är en potensekvation?'),
      [li(r'Potensekvation: \(x^n=a\), där basen \(x\) är okänd', p('Exponenten är ett känt tal.')),
       li(r'\(x^5=32\) har \(x\) i basen', p(r'De andra ekvationerna har \(x\) i exponenten. Lösningen är \(x=\sqrt[5]{32}=2\).'))],
      r'\(x^5=32\) är en potensekvation.', r'I en potensekvation är basen okänd. I vilken ekvation står \(x\) i basen?', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(5^x=125\)', r'Här står \(x\) i exponenten. Det är en exponentialekvation.'),
           (r'\(2\cdot3^x=18\)', r'Här står \(x\) i exponenten, så det är en exponentialekvation.'),
           (r, None),
           (r'\(10^x=1000\)', 'Det okända talet är exponenten, så det är en exponentialekvation.')])

    Tb = tabell([r'\(x\)', '1', '2', '3', '4', '5', '6'],
                [[r'\(f(x)=x^2\)'] + [str(x * x) for x in range(1, 7)], [r'\(g(x)=2^x\)'] + [str(2 ** x) for x in range(1, 7)]])
    assert [x for x in range(1, 7) if x * x > 2 ** x] == [3]
    K(GT, 1, p(r'Tabellen visar värden för \(f(x)=x^2\) och \(g(x)=2^x\).') + Tb
      + p(r'För vilket heltal \(x\) i tabellen är \(f(x)\gt g(x)\)?'),
      [li(r'Jämför \(f(x)\) och \(g(x)\) för varje \(x\)',
          p(r'\(x=1\): \(1\lt2\). \(x=2\): \(4=4\). \(x=3\): \(9\gt8\). \(x=4\): \(16=16\). \(x=5\) och \(x=6\): \(g(x)\) är störst.')),
       li(r'Bara för \(x=3\) är \(f(x)\) störst', mt(r'f(3)=9\gt g(3)=8'))],
      r'Det gäller bara för \(x=3\).', r'Jämför talen i de två raderna för varje \(x\). I vilken kolumn är talet för \(f(x)\) störst?', 3)

    assert 4 ** 3 - 3 ** 4 == -17
    K(J, 1, p(r'Funktionerna är \(f(x)=x^4\) och \(g(x)=4^x\). Beräkna \(g(3)-f(3)\).'),
      [li(r'Beräkna \(g(3)=4^3\)', mt(r'g(3)=4\cdot4\cdot4=64')),
       li(r'Beräkna \(f(3)=3^4\)', mt(r'f(3)=3\cdot3\cdot3\cdot3=81')),
       li('Differensen', mt(r'g(3)-f(3)=64-81=-17')),
       li('Tolka', p(r'Differensen är negativ, så \(f(3)\gt g(3)\).'))],
      r'\(g(3)-f(3)=-17\)', r'\(4^3\) och \(3^4\) är inte samma sak. Beräkna båda och subtrahera.', -17)

    r = r'\(h(x)=2\cdot0{,}5^x\)'
    K(C, 1, p('Vilken av funktionerna är en exponentialfunktion?'),
      [li(EXP, p(r'Basen \(a\) är ett fast positivt tal.')),
       li(r'\(h(x)=2\cdot0{,}5^x\) har \(C=2\) och \(a=0{,}5\)',
          p(r'Den är avtagande eftersom \(a\lt1\). De andra funktionerna har \(x\) i basen och är potensfunktioner.'))],
      r'\(h(x)=2\cdot0{,}5^x\) är en exponentialfunktion.', r'Leta efter funktionen där \(x\) står i exponenten och basen är ett fast tal.',
      r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f(x)=x^{0{,}5}\)', r'Exponenten 0,5 är fast och \(x\) står i basen. Det är en potensfunktion.'),
           (r'\(g(x)=0{,}5x^2\)', r'Här står \(x\) i basen och exponenten är 2. Det är en potensfunktion.'),
           (r, None),
           (r'\(k(x)=\frac{2}{x}\)', r'\(\frac2x=2x^{-1}\) är en potensfunktion med exponenten \(-1\).')])

    P = Plot(0, 2.4, 0, 14, W=360, H=320).axlar(xt=[0, 0.5, 1, 1.5, 2], yt=range(0, 15))
    P.kurva(lambda x: 2 * 2.5 ** x, 0, 2.12, BLA).punkt(0, 2).punkt(1, 5).punkt(2, 12.5)
    fig = P.svg('Grafen till en växande exponentialfunktion som går genom punkterna (0, 2), (1, 5) och (2, 12,5)')
    K(GT, 1, p(r'Figuren visar grafen till en exponentialfunktion \(y=C\cdot a^x\).') + fig + p(r'Bestäm förändringsfaktorn \(a\).'),
      [li(r'Läs av \(y\) när \(x=0\) och \(x=1\)', p(r'Grafen går genom \((0,\ 2)\) och \((1,\ 5)\).')),
       li(r'Förändringsfaktorn är kvoten \(a=\frac{y(1)}{y(0)}\)', mt(r'a=\frac52=2{,}5')),
       li(r'Kontroll med \(x=2\)', mt(r'2\cdot2{,}5^2=2\cdot6{,}25=12{,}5'))],
      'Förändringsfaktorn är 2,5.', r'Läs av \(y\) när \(x=0\) och när \(x=1\). Hur många gånger större blir \(y\)?', 2.5)

    # ================================================================== nivå 2
    K(C, 2, p(r'Funktionen \(f(x)=\dfrac{5}{x^2}\) är en potensfunktion. Skriv den på formen \(f(x)=k\cdot x^n\). Vilket värde har \(n\)?'),
      [li(r'Potenslagen \(\frac{1}{x^a}=x^{-a}\)', mt(r'\frac{5}{x^2}=5\cdot\frac{1}{x^2}=5x^{-2}')),
       li(r'Jämför med \(k\cdot x^n\)', p(r'\(k=5\) och \(n=-2\).'))],
      r'\(n=-2\)', r'Hur skriver man \(\frac{1}{x^2}\) som en potens av \(x\)?', -2, formaga=('begrepp', 'procedur'))

    assert 5 * 2 ** 4 / 5 == 16
    K(J, 2, p(r'Funktionen är \(g(x)=5\cdot2^x\). Hur många gånger större blir funktionsvärdet när \(x\) ökar med 4?'),
      [li(r'Varje gång \(x\) ökar med 1 multipliceras \(g(x)\) med 2', p('Förändringsfaktorn är 2.')),
       li(r'Fyra steg: \(2\cdot2\cdot2\cdot2=2^4\)', mt(r'2^4=16')),
       li(r'Kontroll med \(x=0\) och \(x=4\)', mt(r'\frac{g(4)}{g(0)}=\frac{5\cdot16}{5}=16'))],
      'Funktionsvärdet blir 16 gånger större.', r'Med vilken faktor multipliceras \(g(x)\) när \(x\) ökar med 1? Hur blir det efter fyra sådana steg?',
      16, formaga=('begrepp', 'procedur'))

    assert 6 ** 3 / 2 ** 3 == 27
    K(J, 2, p(r'Funktionen är \(f(x)=x^3\). Hur många gånger större blir funktionsvärdet när \(x\) tredubblas?'),
      [li(r'Byt \(x\) mot \(3x\)', mt(r'f(3x)=(3x)^3=3^3\cdot x^3=27x^3')),
       li(r'Jämför med \(f(x)=x^3\)', p(r'Funktionsvärdet blir 27 gånger större, oavsett vilket \(x\) man börjar med.')),
       li(r'Kontroll med \(x=2\) och \(x=6\)', mt(r'\frac{6^3}{2^3}=\frac{216}{8}=27'))],
      'Funktionsvärdet blir 27 gånger större.', r'Sätt in \(3x\) i stället för \(x\). Vad blir \((3x)^3\)?', 27, formaga=('begrepp', 'procedur'))

    assert forsta(lambda x: 2 ** x > x ** 4, 2) == 17 and 2 ** 16 == 16 ** 4
    Tb = tabell([r'\(x\)', '14', '15', '16', '17'],
                [[r'\(x^4\)', r'\(38\,416\)', r'\(50\,625\)', r'\(65\,536\)', r'\(83\,521\)'],
                 [r'\(2^x\)', r'\(16\,384\)', r'\(32\,768\)', r'\(65\,536\)', r'\(131\,072\)']])
    K(J, 2, p(r'Bestäm det minsta heltalet \(x\ge2\) där \(2^x\gt x^4\).'),
      [li(r'För små \(x\) är \(x^4\) störst', p(r'Till exempel är \(2^{10}=1024\) men \(10^4=10\,000\). Från \(x=2\) till \(x=15\) är \(x^4\gt2^x\).')),
       li(r'Tabell över \(x^4\) och \(2^x\) nära skiftet', Tb),
       li(r'\(x=16\) ger lika, \(x=17\) ger \(2^x\gt x^4\)', p(r'När \(x=16\) är båda \(65\,536\). Först när \(x=17\) är \(2^x\) störst.'))],
      r'\(x=17\)', r'Gör en tabell över \(x^4\) och \(2^x\) för större och större heltal. Var noga där värdena är nästan lika.', 17,
      mr=True, gg=True, formaga=('procedur', 'problemlösning'))

    P = Plot(0, 3.4, 0, 40, W=380, H=320).axlar(xt=[0, 0.5, 1, 1.5, 2, 2.5, 3], yt=range(0, 41, 5))
    P.kurva(lambda x: x ** 3, 0, 3.4, BLA).kurva(lambda x: 3 ** x, 0, 3.35, ORA)
    P.text(3.22, 22, 'y = x³', BLA, 14, 'start').text(1.25, 8, 'y = 3ˣ', ORA, 14, 'end')
    fig = P.svg('Graferna till y = x³ och y = 3 upphöjt till x för x mellan 0 och 3,4. De skär varandra två gånger nära x = 2,5 och x = 3.')
    assert 3 ** 3 == 27
    q = K(GT, 2, p(r'Figuren visar graferna till \(f(x)=x^3\) och \(g(x)=3^x\).') + fig
          + p('Graferna skär varandra i två punkter. I den ena är båda koordinaterna heltal. Bestäm den punkten.'),
          [li('Läs av i figuren', p(r'Den högra skärningspunkten ligger vid \(x=3\).')),
           li(r'Kontrollera att \(f(3)=g(3)\)', mt(r'f(3)=3^3=27\quad\text{och}\quad g(3)=3^3=27')),
           li('Svar', p(r'Punkten är \((3,\ 27)\). Den andra skärningspunkten har \(x\approx2{,}48\), som inte är ett heltal.'))],
          r'Punkten är \((3,\ 27)\).', r'Läs av var den högra skärningen ligger. Kontrollera genom att räkna ut \(f(x)\) och \(g(x)\) där.',
          [3, 27], formaga=('procedur', 'begrepp'))
    ordnad(q, [3, 27], [r'\(x\)', r'\(y\)'])

    Tb = tabell([r'\(x\)', '1', '2', '4', '8'], [[r'\(y\)', '3', '12', '48', '192']])
    assert [3 * x * x for x in (1, 2, 4, 8)] == [3, 12, 48, 192] and 0.75 * 4 ** 4 == 192
    r = r'\(y=3x^2\)'
    K(C, 2, p('Vilken formel passar tabellen?') + Tb,
      [li(r'\(x\) fördubblas i varje steg', p('x-värdena är 1, 2, 4 och 8. De ökar inte med 1 i taget.')),
       li(r'När \(x\) fördubblas blir \(y\) fyra gånger så stort', mt(r'\frac{12}{3}=\frac{48}{12}=\frac{192}{48}=4')),
       li(r'Potensfunktion: \((2x)^2=4x^2\)', p(r'Fyra gånger så stort när \(x\) fördubblas passar \(y=kx^2\). Med \(x=1\) blir \(k=3\).')),
       li(r'Kontroll: \(3\cdot8^2=192\)', mt(r'3\cdot64=192'))],
      r'\(y=3x^2\)', r'Observera att \(x\) inte ökar med 1 i taget utan fördubblas. Vad händer med \(y\) när \(x\) fördubblas?', r, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[(r'\(y=0{,}75\cdot4^x\)', r'Stämmer för \(x=1\) och \(x=2\), men när \(x=4\) blir det \(0{,}75\cdot4^4=192\), inte 48.'),
           (r'\(y=3\cdot2^x\)', r'Ger \(y=6\) när \(x=1\), men tabellen har 3.'),
           (r, None),
           (r'\(y=3x^4\)', r'Ger \(y=48\) när \(x=2\), men tabellen har 12.')])

    assert 1.2 ** 120 > 1000 * 120 ** 3 and 1.2 ** 100 < 1000 * 100 ** 3 and abs(1.01 ** 3 - 1.03) < 0.001
    r = r'\(g(x)\) blir till slut större än \(f(x)\)'
    K(J, 2, p(r'Funktionerna är \(f(x)=1000x^3\) och \(g(x)=1{,}2^x\) för \(x\gt0\). Vilket påstående stämmer?'),
      [li(r'Förändringsfaktorn för \(g(x)\) är alltid 1,2', p(r'\(g(x)\) ökar med 20 % varje gång \(x\) ökar med 1, hur stort \(x\) än är.')),
       li(r'Procentökningen för \(f(x)=1000x^3\) avtar', p(r'Från \(x=100\) till \(x=101\) ökar \(f(x)\) bara med cirka 3 %, eftersom \(\left(\frac{101}{100}\right)^3\approx1{,}03\).')),
       li(r'Jämför vid \(x=120\)', mt(r'f(120)\approx1{,}7\cdot10^9\quad\text{och}\quad g(120)\approx3{,}2\cdot10^9')),
       li('Slutsats', p(r'\(g(x)\) går om \(f(x)\) någonstans mellan \(x=100\) och \(x=120\) och är sedan alltid störst.'))],
      r, r'Med hur många procent ökar \(g(x)\) när \(x\) ökar med 1? Med hur många procent ökar \(f(x)\) när \(x\) går från 100 till 101?',
      r, fmt='text', mr=True, formaga=('resonemang', 'begrepp'),
      alt=[(r'\(f(x)\gt g(x)\) för alla \(x\gt0\)', 'En exponentialfunktion med bas större än 1 växer till slut ifatt varje potensfunktion, hur stor konstanten än är.'),
           ('Graferna skär aldrig varandra', r'Eftersom \(g(x)\) till slut går om \(f(x)\) måste graferna skära varandra.'),
           (r, None),
           (r'\(f(x)\) växer snabbast när \(x\) är stort', r'För stora \(x\) ökar \(g(x)\) med 20 % per steg, medan \(f(x)\) ökar med allt mindre procent.')])

    Tb = tabell([r'\(x\)', '1', '2', '3'], [[r'\(y\)', '2', '16', '54']])
    assert [2 * x ** 3 for x in (1, 2, 3)] == [2, 16, 54]
    q = K(GT, 2, p(r'Tabellen visar värden för en potensfunktion \(y=k\cdot x^n\).') + Tb + p(r'Bestäm \(k\) och \(n\).'),
          [li(r'Sätt in \(x=1\), där \(1^n=1\)', mt(r'y(1)=k\cdot1=k=2')),
           li(r'Sätt in \(x=2\)', al(r'2\cdot2^n=16', r'2^n=8\quad\Rightarrow\quad n=3')),
           li(r'Kontroll med \(x=3\)', mt(r'2\cdot3^3=2\cdot27=54'))],
          r'\(k=2\) och \(n=3\).', r'Vad blir \(1^n\), oavsett \(n\)? Börja med \(x=1\) för att hitta \(k\).', [2, 3])
    ordnad(q, [2, 3], [r'\(k\)', r'\(n\)'])

    r = r'\(y\) ändras med samma faktor varje gång \(x\) ökar med 1'
    K(C, 2, p(r'Vilket påstående gäller för alla exponentialfunktioner \(y=C\cdot a^x\)?'),
      [li(r'Öka \(x\) med 1', mt(r'C\cdot a^{x+1}=C\cdot a^x\cdot a')),
       li('Tolka', p(r'Funktionsvärdet multipliceras med \(a\) varje gång \(x\) ökar med 1, oavsett vilket \(x\) man börjar med.'))],
      r, r'Jämför \(C\cdot a^{x+1}\) med \(C\cdot a^x\). Vad skiljer dem åt?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y\) ändras med samma faktor varje gång \(x\) fördubblas', r'Det gäller potensfunktioner. Till exempel blir \(x^2\) fyra gånger så stort när \(x\) fördubblas.'),
           (r'\(y\) ändras med lika mycket varje gång \(x\) ökar med 1', 'Det gäller linjära funktioner. En exponentialfunktion ändras med samma faktor, inte med samma tillskott.'),
           (r, None),
           (r'\(y=0\) när \(x=0\)', r'När \(x=0\) är \(y=C\cdot a^0=C\). Det är potensfunktioner med positiv exponent som går genom origo.')])

    assert [t for t in range(1, 30) if 20 * t * t == 5 * 2 ** t] == [8]
    Tb = tabell([r'\(t\)', '6', '7', '8', '9'],
                [[r'\(A(t)\)'] + [str(20 * t * t) for t in (6, 7, 8, 9)], [r'\(B(t)\)'] + [str(5 * 2 ** t) for t in (6, 7, 8, 9)]])
    K(J, 2, p(r'Två företags intäkter är \(A(t)=20t^2\) och \(B(t)=5\cdot2^t\) tusen kronor, där \(t\) är antalet år efter starten. '
              'Efter hur många hela år ger modellerna samma intäkt?'),
      [li(r'Pröva heltal \(t\) i \(A(t)\) och \(B(t)\)', Tb),
       li(r'\(A(8)=B(8)\)', mt(r'20\cdot8^2=1280\quad\text{och}\quad5\cdot2^8=5\cdot256=1280')),
       li('Tolka', p('Efter 8 år ger båda modellerna intäkten 1 280 000 kr. Därefter är B störst.'))],
      'Efter 8 år.', r'Beräkna \(A(t)\) och \(B(t)\) för flera heltal \(t\), till exempel i en tabell. När är de lika?', 8, mr=True,
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 3
    assert forsta(lambda t: 50 * 1.5 ** t > 200 * t * t, 1) == 18
    Tb = tabell([r'\(t\)', '16', '17', '18'],
                [[r'\(P(t)\)', r'\(51\,200\)', r'\(57\,800\)', r'\(64\,800\)'],
                 [r'\(E(t)\)', r'\(\approx32\,842\)', r'\(\approx49\,263\)', r'\(\approx73\,895\)']])
    K(J, 3, p(r'Antalet användare av två appar beskrivs med \(P(t)=200t^2\) och \(E(t)=50\cdot1{,}5^t\), där \(t\) är antalet månader '
              r'efter starten. Från \(t=1\) har app P flest användare. Efter hur många hela månader har app E för första gången fler '
              'användare än app P?'),
      [li(r'Jämför \(P(t)\) och \(E(t)\) i en tabell', Tb),
       li(r'\(t=17\): \(P\) är fortfarande störst', mt(r'P(17)=57\,800\gt E(17)\approx49\,263')),
       li(r'\(t=18\): \(E\) är störst', mt(r'E(18)\approx73\,895\gt P(18)=64\,800')),
       li('Svar', p('Efter 18 månader har app E fler användare för första gången.'))],
      'Efter 18 månader.', r'Jämför \(P(t)\) och \(E(t)\) för olika heltal \(t\). Börja till exempel med \(t=10\) och öka.', 18, mr=True,
      gg=True, formaga=('problemlösning', 'modellering'))

    q = K(GT, 3, p(r'Bestäm för vilka \(x\) i intervallet \(0\le x\le20\) som \(2^x\lt x^4\).'),
          [li(r'Skärningspunkter där \(2^x=x^4\)',
              p(r'Graferna till \(y=2^x\) och \(y=x^4\) skär varandra när \(x\approx1{,}24\) och när \(x=16\). Kontroll: \(2^{16}=65\,536=16^4\).')),
           li(r'Testa \(x=10\) mellan skärningarna', mt(r'2^{10}=1024\lt10^4=10\,000')),
           li(r'Testa \(x=1\) och \(x=20\) utanför', p(r'\(2^1=2\gt1^4=1\) och \(2^{20}\approx1{,}05\cdot10^6\gt20^4=160\,000\).')),
           li('Svar', mt(r'1{,}24\lt x\lt16'))],
          r'\(1{,}24\lt x\lt16\)', r'Bestäm skärningspunkterna mellan \(y=2^x\) och \(y=x^4\) grafiskt. Leta efter en skärning även för stora \(x\).',
          '1,24<x<16', fmt='text', mr=True, gg=True, formaga=('procedur', 'problemlösning'),
          kg='Skriv svaret som en olikhet, till exempel 2&lt;x&lt;5. Ange gränser som inte är heltal med två decimaler.')
    intervall(q, '1,24<x<16')

    q = K(GT, 3, p(r'Potensfunktionen \(f(x)=k\cdot x^n\) har \(f(2)=12\) och \(f(4)=48\). Bestäm \(k\) och \(n\).'),
          [li(r'Dividera \(f(4)\) med \(f(2)\) så att \(k\) försvinner', al(r'\frac{k\cdot4^n}{k\cdot2^n}=\frac{48}{12}', r'2^n=4')),
           li(r'Lös \(2^n=4\)', mt(r'n=2')),
           li(r'Bestäm \(k\) ur \(f(2)=12\)', mt(r'k\cdot2^2=12\quad\Rightarrow\quad k=3')),
           li(r'Kontroll: \(f(4)=3\cdot4^2\)', mt(r'3\cdot16=48'))],
          r'\(k=3\) och \(n=2\).', r'Dividera \(f(4)\) med \(f(2)\) så att \(k\) försvinner. Vad blir \(\frac{4^n}{2^n}\)?', [3, 2],
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [3, 2], [r'\(k\)', r'\(n\)'])

    assert 1.5 ** 4 == 5.0625
    K(J, 3, p(r'Funktionen är \(f(x)=x^4\). Hur många gånger större blir funktionsvärdet när \(x\) ökar med 50 %?'),
      [li(r'50 % större \(x\) betyder \(1{,}5x\)', mt(r'f(1{,}5x)=(1{,}5x)^4=1{,}5^4\cdot x^4')),
       li(r'Beräkna \(1{,}5^4\)', mt(r'1{,}5^4=5{,}0625')),
       li('Tolka', p(r'Funktionsvärdet blir cirka 5,06 gånger större, oavsett vilket \(x\) man börjar med.'))],
      'Funktionsvärdet blir 5,0625 gånger större.', r'Skriv det nya \(x\)-värdet med en förändringsfaktor och sätt in det i \(f\).', 5.0625,
      mr=True, formaga=('begrepp', 'procedur'))

    assert abs(1.1 ** 3 - 1.331) < 1e-9
    r = r'Ali har fel: procentökningen för \(f(x)\) minskar när \(x\) växer, men \(g(x)\) ökar alltid med 20 %'
    K(J, 3, p(r'Ali jämför \(f(x)=x^3\) och \(g(x)=1{,}2^x\). Han skriver:')
      + p(r'”När \(x\) ökar från 10 till 11 ökar \(f(x)\) med cirka 33 % och \(g(x)\) med 20 %. Därför växer \(f(x)\) alltid snabbast.”')
      + p('Vilken bedömning stämmer?'),
      [li(r'Procentökningen för \(f(x)=x^3\) beror på \(x\)',
          mt(r'\left(\tfrac{11}{10}\right)^3\approx1{,}33,\qquad\left(\tfrac{101}{100}\right)^3\approx1{,}03')),
       li(r'Förändringsfaktorn för \(g(x)=1{,}2^x\) är alltid 1,2', p(r'\(g(x)\) ökar med 20 % i varje steg, oavsett \(x\).')),
       li('Slutsats', p(r'När \(x\) är tillräckligt stort ökar \(f(x)\) med mindre än 20 % per steg. Då växer \(g(x)\) snabbare och går till slut om. Ali har fel.'))],
      r, r'Räkna ut hur många procent \(x^3\) ökar när \(x\) går från 100 till 101. Ändras procenten för \(1{,}2^x\)?', r, fmt='text',
      mr=True, formaga=('resonemang',),
      alt=[('Ali har rätt, eftersom 33 % är mer än 20 %', r'Procentökningen för \(f(x)\) är inte fast. Den blir mindre när \(x\) växer.'),
           (r'Ali har fel, eftersom \(f(10)\) är mindre än \(g(10)\)', r'\(f(10)=1000\) och \(g(10)\approx6{,}2\), så \(f(10)\) är störst. Felet ligger i slutsatsen om större \(x\).'),
           (r, None),
           ('Ali har rätt, eftersom en potensfunktion med exponenten 3 alltid växer snabbast', 'En exponentialfunktion med bas större än 1 går till slut om varje potensfunktion.')])

    # ================================================================== nivå 4
    assert forsta(lambda n: 2 ** n > 1000 * n * n, 1) == 19
    Tb = tabell([r'\(n\)', '17', '18', '19'],
                [[r'\(A(n)\)', r'\(289\,000\)', r'\(324\,000\)', r'\(361\,000\)'],
                 [r'\(B(n)\)', r'\(131\,072\)', r'\(262\,144\)', r'\(524\,288\)']])
    K(J, 4, p(r'Två algoritmer behöver \(A(n)=1000n^2\) respektive \(B(n)=2^n\) räknesteg för att lösa ett problem av storlek \(n\). '
              r'Bestäm det minsta heltalet \(n\) där algoritm B behöver fler räknesteg än algoritm A.'),
      [li(r'För små \(n\) är \(1000n^2\) störst', p(r'Till exempel \(n=10\): \(A(10)=100\,000\) men \(B(10)=1024\).')),
       li(r'Tabell över \(A(n)\) och \(B(n)\) nära skiftet', Tb),
       li(r'\(n=19\) är första heltalet där \(B(n)\gt A(n)\)', mt(r'2^{19}=524\,288\gt1000\cdot19^2=361\,000')),
       li('Tolka', p('För problem av storlek 19 eller större behöver algoritm B fler räknesteg, och skillnaden växer snabbt.'))],
      r'\(n=19\)', r'Jämför \(1000n^2\) och \(2^n\) för större och större \(n\), till exempel i en tabell. Kontrollera heltalen nära skiftet.',
      19, mr=True, gg=True, formaga=('problemlösning', 'modellering'))

    assert 10 * 25 > 32 and 10 * 100 < 1024 and (11 / 10) ** 2 < 2
    q = K(GT, 4, p(r'Bestäm för vilka \(x\ge0\) som \(10x^2\gt2^x\).'),
          [li(r'Skärningspunkter där \(10x^2=2^x\)', p(r'Graferna till \(y=10x^2\) och \(y=2^x\) skär varandra när \(x\approx0{,}36\) och \(x\approx9{,}95\).')),
           li(r'Testa \(x=5\) mellan skärningarna', mt(r'10\cdot5^2=250\gt2^5=32')),
           li('Testa utanför', p(r'\(x=0\): \(0\lt1\). \(x=10\): \(1000\lt1024\).')),
           li('Fler skärningar finns inte',
              p(r'För \(x\gt10\) fördubblas \(2^x\) i varje steg, medan \(10x^2\) ökar med mindre än 25 %, eftersom \(\left(\frac{11}{10}\right)^2=1{,}21\). \(2^x\) förblir störst.')),
           li('Svar', mt(r'0{,}36\lt x\lt9{,}95'))],
          r'\(0{,}36\lt x\lt9{,}95\)', r'Rita \(y=10x^2\) och \(y=2^x\). Graferna skär varandra två gånger för \(x\ge0\), en gång nära origo och en gång längre bort.',
          '0,36<x<9,95', fmt='text', mr=True, gg=True, formaga=('procedur', 'problemlösning'),
          kg='Skriv svaret som en olikhet, till exempel 2&lt;x&lt;5. Ange gränserna med två decimaler.')
    intervall(q, '0,36<x<9,95')

    P = Plot(0, 2.6, 0, 30, W=380, H=320).axlar(xt=[0, 0.5, 1, 1.5, 2, 2.5], yt=range(0, 31, 4))
    P.kurva(lambda x: 4 * x * x, 0, 2.6, BLA).kurva(lambda x: 4 ** x, 0, 2.45, ORA)
    P.punkt(1, 4, '(1, 4)', -12, -10, anchor='end').punkt(2, 16, '(2, 16)', 10, 6)
    P.text(2.5, 21, 'f', BLA, 15, 'start').text(2.3, 25, 'g', ORA, 15, 'end')
    fig = P.svg('Graferna till en potensfunktion f och en exponentialfunktion g som båda går genom punkterna (1, 4) och (2, 16)')
    assert 4 * 1 ** 2 == 4 ** 1 == 4 and 4 * 2 ** 2 == 4 ** 2 == 16
    q = K(GT, 4, p(r'En potensfunktion \(f(x)=k\cdot x^n\) och en exponentialfunktion \(g(x)=C\cdot a^x\) går båda genom punkterna '
                   r'\((1,\ 4)\) och \((2,\ 16)\).') + fig + p(r'Beräkna \(f(4)\) och \(g(4)\).'),
          [li(r'Potensfunktionen: \(\frac{f(2)}{f(1)}=2^n\)', al(r'2^n=\frac{16}{4}=4\quad\Rightarrow\quad n=2', r'k=f(1)=4,\qquad f(x)=4x^2')),
           li(r'Exponentialfunktionen: \(\frac{g(2)}{g(1)}=a\)', al(r'a=\frac{16}{4}=4', r'C\cdot4=4\quad\Rightarrow\quad C=1,\qquad g(x)=4^x')),
           li(r'Beräkna \(f(4)\) och \(g(4)\)', mt(r'f(4)=4\cdot4^2=64,\qquad g(4)=4^4=256')),
           li('Tolka', p('Modellerna stämmer i två punkter men skiljer sig mycket längre bort.'))],
          r'\(f(4)=64\) och \(g(4)=256\).',
          r'Bestäm \(n\) med kvoten \(\frac{f(2)}{f(1)}\) och \(a\) med kvoten \(\frac{g(2)}{g(1)}\). Sätt sedan in \(x=1\) för att få \(k\) och \(C\).',
          [64, 256], formaga=('problemlösning', 'procedur'))
    ordnad(q, [64, 256], [r'\(f(4)\)', r'\(g(4)\)'])

    # ================================================================== nivå 5
    assert forsta(lambda x: 2 ** x > x ** 10, 2) == 59 and (60 / 59) ** 10 < 2
    Tb = tabell([r'\(x\)', '58', '59'],
                [[r'\(x^{10}\)', r'\(\approx4{,}31\cdot10^{17}\)', r'\(\approx5{,}11\cdot10^{17}\)'],
                 [r'\(2^x\)', r'\(\approx2{,}88\cdot10^{17}\)', r'\(\approx5{,}76\cdot10^{17}\)']])
    K(J, 5, p(r'Bestäm det minsta heltalet \(x\ge2\) där \(2^x\gt x^{10}\).'),
      [li(r'För små \(x\) är \(x^{10}\) mycket större', p(r'Till exempel är \(2^{30}\approx1{,}07\cdot10^9\) men \(30^{10}\approx5{,}9\cdot10^{14}\).')),
       li(r'Jämför \(x^{10}\) och \(2^x\) nära skiftet', Tb),
       li(r'\(x=59\) är första heltalet där \(2^x\gt x^{10}\)', p(r'För \(x=58\) är \(x^{10}\) fortfarande störst.')),
       li(r'\(2^x\) förblir störst efter \(x=59\)',
          p(r'\(2^x\) fördubblas i varje steg, men \(x^{10}\) ökar bara med faktorn \(\left(\frac{60}{59}\right)^{10}\approx1{,}18\).'))],
      r'\(x=59\)', r'Talen blir mycket stora. Jämför \(2^x\) och \(x^{10}\) med räknaren, till exempel för \(x=30\), \(40\), \(50\) och \(60\), och ringa sedan in skiftet.',
      59, mr=True, gg=True, formaga=('problemlösning', 'resonemang'))

    assert [n for n in range(1, 200) if 2 * n ** 3 > 1.5 ** n] == list(range(1, 26)) and (27 / 26) ** 3 < 1.5
    Tb = tabell([r'\(n\)', '24', '25', '26'],
                [[r'\(2n^3\)', r'\(27\,648\)', r'\(31\,250\)', r'\(35\,152\)'],
                 [r'\(1{,}5^n\)', r'\(\approx16\,834\)', r'\(\approx25\,251\)', r'\(\approx37\,877\)']])
    K(J, 5, p(r'Olikheten \(2n^3\gt1{,}5^n\) gäller för \(n=1\). Bestäm det största heltalet \(n\) för vilket olikheten gäller.'),
      [li(r'Jämför \(2n^3\) och \(1{,}5^n\) nära skiftet', Tb),
       li(r'\(n=25\) uppfyller olikheten, \(n=26\) gör det inte', mt(r'31\,250\gt25\,251\qquad\text{men}\qquad35\,152\lt37\,877')),
       li('Olikheten kan inte börja gälla igen',
          p(r'Från \(n=26\) ökar \(1{,}5^n\) med 50 % per steg, medan \(2n^3\) ökar med mindre, till exempel \(\left(\frac{27}{26}\right)^3\approx1{,}12\). Avståndet växer.')),
       li('Svar', p(r'Olikheten gäller för \(n=1,\,2,\,\ldots,\,25\). Det största heltalet är 25.'))],
      r'\(n=25\)', r'Undersök när \(1{,}5^n\) går om \(2n^3\). Visa också varför olikheten inte kan börja gälla igen för större \(n\).', 25,
      mr=True, gg=True, formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
