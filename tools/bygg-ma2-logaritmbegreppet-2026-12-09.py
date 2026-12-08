"""Påfyllnad Ma2 logaritmbegreppet (9 december 2026), omgång 12 i den löpande Ma2-påfyllnaden.

Området hade 42 kort (Ma2b och Ma2c). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3,
nivå 5: 2): lg av tiopotenser, lg 1, x ur lg x, 10^x = a, 10 upphöjt till lg a, vad lg 50 = x betyder, pH, mellan vilka
heltal lg 350 ligger, närmevärden med räknare, lg 0,25 + lg 0,04, ljudnivå i decibel, jordskalv, antal siffror i 2^40 och
5^100, lg a − lg b, pH som sjunker, ekvationer med lg i båda termerna och en ekvation som blir en andragradsekvation i 10^x.
Alla svar räknas om här. Logg: agent/MA2_LOGARITMBEGREPPET_2026-12-09.md.

  python tools/bygg-ma2-logaritmbegreppet-2026-12-09.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2BC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402

G = Omgang('logaritmbegreppet', 2, K2BC, 'ma2 logaritmbegreppet 2026-12-09')
K = G.K
V, I = 'Bestämma logaritmvärden', 'Logaritm som invers till exponentialfunktion'
DEF = r'Definitionen: \(\lg a=x\) betyder att \(10^x=a\)'
TIO = r'\(\lg 10^n=n\)'
LAG = r'Logaritmlagen \(\lg a+\lg b=\lg(ab)\)'
lg = math.log10


def nara(a, b, tol=1e-9):
    assert abs(a - b) < tol, (a, b)
    return a


def bygg():
    # ================================================================== nivå 1
    K(V, 1, p(r'Bestäm \(\lg 100\,000\,000\).'),
      [li(r'Skriv talet som en tiopotens', mt(r'100\,000\,000=10^8')),
       li(TIO, mt(r'\lg10^8=8'))],
      r'\(\lg100\,000\,000=8\)', r'Räkna nollorna. Vilken tiopotens är \(100\,000\,000\)?', 8)

    K(V, 1, p(r'Bestäm \(\lg 0{,}000\,01\).'),
      [li(r'Skriv talet som en tiopotens', mt(r'0{,}000\,01=\frac{1}{100\,000}=10^{-5}')),
       li(TIO, mt(r'\lg10^{-5}=-5'))],
      r'\(\lg0{,}000\,01=-5\)', r'Hur många steg flyttas decimaltecknet från 1 till \(0{,}000\,01\)? Skriv talet som \(10\) upphöjt till ett negativt tal.', -5)

    K(V, 1, p(r'Bestäm \(\lg 1\).'),
      [li(DEF, p(r'Vi söker det tal \(x\) som gör att \(10^x=1\).')),
       li(r'\(10^0=1\)', mt(r'\lg1=0'))],
      r'\(\lg1=0\)', r'Vad ska 10 upphöjas till för att det ska bli 1?', 0)

    K(I, 1, p(r'Bestäm \(x\) om \(\lg x=5\).'),
      [li(DEF, mt(r'\lg x=5\quad\Leftrightarrow\quad x=10^5')),
       li('Skriv ut tiopotensen', mt(r'x=100\,000'))],
      r'\(x=100\,000\)', r'Skriv om \(\lg x=5\) till en tiopotens. Vilket tal är \(10^5\)?', 100000)

    K(I, 1, p(r'Bestäm \(x\) om \(\lg x=-1\).'),
      [li(DEF, mt(r'\lg x=-1\quad\Leftrightarrow\quad x=10^{-1}')),
       li('Skriv som decimaltal', mt(r'x=\frac1{10}=0{,}1'))],
      r'\(x=0{,}1\)', r'Skriv om till en tiopotens. Vad betyder en negativ exponent?', 0.1)

    K(I, 1, p(r'Lös ekvationen \(10^x=1\,000\,000\,000\).'),
      [li(r'Skriv högerledet som en tiopotens', mt(r'1\,000\,000\,000=10^9')),
       li(r'Lika baser ger lika exponenter: \(10^a=10^b\Rightarrow a=b\)', mt(r'10^x=10^9\quad\Rightarrow\quad x=9'))],
      r'\(x=9\)', r'Hur många nollor har talet? Skriv det som en tiopotens.', 9)

    K(V, 1, p(r'Bestäm \(\lg 10^{-2{,}5}\).'),
      [li(TIO, p(r'Logaritmen av en tiopotens är exponenten.')),
       li(r'Här är \(n=-2{,}5\)', mt(r'\lg10^{-2{,}5}=-2{,}5'))],
      r'\(\lg10^{-2{,}5}=-2{,}5\)', r'Vad ska 10 upphöjas till för att det ska bli \(10^{-2{,}5}\)?', -2.5)

    r = r'\(10^x=50\)'
    K(I, 1, p(r'Vilken likhet betyder samma sak som \(\lg 50=x\)?'),
      [li(DEF, p(r'Med \(a=50\) blir det \(10^x=50\).')),
       li('Tolka', p(r'\(x\) är den exponent som 10 ska upphöjas till för att det ska bli 50.'))],
      r, r'\(\lg 50\) är en exponent. Vilket tal ska upphöjas till den, och vad ska det bli?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(x^{10}=50\)', r'Det är 10 som är basen i tiologaritmen, inte exponenten.'),
           (r'\(50^x=10\)', r'Då har basen och resultatet bytt plats. Basen ska vara 10.'),
           (r, None),
           (r'\(10^{50}=x\)', r'Det betyder att \(\lg x=50\). I \(\lg 50=x\) är det 50 som ska bli resultatet av \(10^x\).')])

    r = r'\(\lg 1=0\)'
    K(V, 1, p('Vilket påstående stämmer?'),
      [li(r'\(10^0=1\)', p(r'Därför är \(\lg1=0\).')),
       li('Kontrollera de andra', p(r'\(\lg10=1\), \(\lg100=2\) och \(\lg0\) är inte definierat, eftersom \(10^x\) aldrig blir 0.'))],
      r, r'Vad ska 10 upphöjas till för att det ska bli 1? Pröva varje påstående med definitionen.', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(\lg 0=1\)', r'\(10^1=10\), inte 0. \(\lg0\) är inte definierat, eftersom \(10^x\) aldrig blir 0.'),
           (r'\(\lg 10=10\)', r'\(10^1=10\), så \(\lg10=1\).'),
           (r, None),
           (r'\(\lg 100=20\)', r'\(10^2=100\), så \(\lg100=2\).')])

    K(I, 1, p(r'Bestäm \(10^{\lg 0{,}4}\).'),
      [li(r'\(\lg 0{,}4\) är exponenten som ger 0,4', mt(r'10^{\lg0{,}4}=0{,}4')),
       li(r'\(10^x\) och \(\lg x\) tar ut varandra', p('Det gäller för alla positiva tal, även decimaltal.'))],
      r'\(10^{\lg0{,}4}=0{,}4\)', r'\(\lg0{,}4\) är det tal som 10 ska upphöjas till för att det ska bli 0,4. Vad blir då \(10^{\lg0{,}4}\)?', 0.4)

    K(V, 1, p(r'Surheten i en lösning anges med \(\mathrm{pH}=-\lg[\mathrm H^+]\), där \([\mathrm H^+]\) är koncentrationen av '
              r'vätejoner i mol/dm³. I en tvållösning är \([\mathrm H^+]=1{,}0\cdot10^{-11}\) mol/dm³. Bestäm pH.'),
      [li(r'Sätt in i \(\mathrm{pH}=-\lg[\mathrm H^+]\)', mt(r'\mathrm{pH}=-\lg10^{-11}')),
       li(TIO, mt(r'\mathrm{pH}=-(-11)=11'))],
      'pH är 11.', r'Vad är \(\lg10^{-11}\)? Glöm inte minustecknet framför \(\lg\) i formeln.', 11, formaga=('procedur', 'modellering'))

    K(I, 1, p(r'Lös ekvationen \(10^x=10\).'),
      [li(r'\(10=10^1\)', mt(r'10^x=10^1')),
       li(r'Lika baser ger lika exponenter: \(10^a=10^b\Rightarrow a=b\)', mt(r'x=1'))],
      r'\(x=1\)', r'Skriv 10 som en tiopotens. Vilken exponent har den?', 1)

    # ================================================================== nivå 2
    assert 2 < lg(350) < 3
    q = K(V, 2, p(r'Mellan vilka två heltal som följer på varandra ligger \(\lg 350\)?'),
          [li(r'350 ligger mellan två tiopotenser', mt(r'100\lt350\lt1000\quad\Leftrightarrow\quad10^2\lt350\lt10^3')),
           li(r'\(\lg\) är växande', mt(r'2\lt\lg350\lt3'))],
          r'\(\lg350\) ligger mellan 2 och 3.', r'Mellan vilka tiopotenser ligger 350? Vad är \(\lg\) av dem?', [2, 3], formaga=('begrepp',))
    ordnad(q, [2, 3], ['det mindre heltalet', 'det större heltalet'])

    K(V, 2, p(r'Bestäm \(\lg 2000\).'),
      [li('Beräkna med räknaren', mt(r'\lg2000\approx3{,}301')),
       li(r'Rimlighet: \(1000\lt2000\lt10\,000\)', p(r'Därför ska \(\lg2000\) ligga mellan 3 och 4.'))],
      r'\(\lg2000\approx3{,}301\)', r'Använd räknarens log-knapp. Mellan vilka heltal bör svaret ligga?', lg(2000), mr=True)

    K(I, 2, p(r'Lös ekvationen \(10^x=40\).'),
      [li(DEF, mt(r'10^x=40\quad\Leftrightarrow\quad x=\lg40')),
       li('Beräkna med räknaren', mt(r'x\approx1{,}602')),
       li(r'Kontroll: \(10^{1{,}602}\approx40\)', p(r'Det stämmer också att \(x\) ligger mellan 1 och 2, eftersom \(10\lt40\lt100\).'))],
      r'\(x=\lg40\approx1{,}602\)', r'40 är ingen jämn tiopotens. Skriv lösningen med \(\lg\) och beräkna den med räknaren.', lg(40), mr=True)

    K(I, 2, p(r'Lös ekvationen \(\lg x=1{,}2\).'),
      [li(DEF, mt(r'\lg x=1{,}2\quad\Leftrightarrow\quad x=10^{1{,}2}')),
       li('Beräkna med räknaren', mt(r'x\approx15{,}85')),
       li('Rimlighet', p(r'Exponenten ligger mellan 1 och 2, så \(x\) ska ligga mellan 10 och 100.'))],
      r'\(x=10^{1{,}2}\approx15{,}85\)', r'Skriv om till en tiopotens och beräkna den med räknaren.', 10 ** 1.2, mr=True)

    nara(lg(0.25) + lg(0.04), -2)
    K(V, 2, p(r'Beräkna \(\lg 0{,}25+\lg 0{,}04\).'),
      [li(LAG, mt(r'\lg0{,}25+\lg0{,}04=\lg(0{,}25\cdot0{,}04)')),
       li('Multiplicera', mt(r'0{,}25\cdot0{,}04=0{,}01=10^{-2}')),
       li(TIO, mt(r'\lg10^{-2}=-2'))],
      r'\(\lg0{,}25+\lg0{,}04=-2\)', r'Slå ihop till en logaritm med \(\lg a+\lg b=\lg(ab)\). Vad blir \(0{,}25\cdot0{,}04\)?', -2,
      formaga=('procedur',))

    K(I, 2, p(r'Lös ekvationen \(10^{2x}=1000\).'),
      [li(r'Skriv 1000 som en tiopotens', mt(r'10^{2x}=10^3')),
       li(r'Lika baser ger lika exponenter: \(10^a=10^b\Rightarrow a=b\)', mt(r'2x=3\quad\Rightarrow\quad x=1{,}5'))],
      r'\(x=1{,}5\)', r'Skriv 1000 som en tiopotens. Då måste exponenterna vara lika.', 1.5)

    K(I, 2, p(r'Ljudnivån i decibel är \(L=10\cdot\lg\dfrac{I}{I_0}\), där \(I\) är ljudintensiteten och \(I_0\) en fast '
              'referensintensitet. Ljudnivån ökar med 40 dB. Hur många gånger större har ljudintensiteten blivit?'),
      [li(r'Ökningen i \(L\) beror på kvoten mellan intensiteterna', mt(r'10\cdot\lg\frac{I_2}{I_1}=40')),
       li(r'Dividera med 10', mt(r'\lg\frac{I_2}{I_1}=4')),
       li(DEF, mt(r'\frac{I_2}{I_1}=10^4=10\,000'))],
      'Ljudintensiteten har blivit 10 000 gånger större.', r'Varje 10 dB motsvarar en faktor 10 i intensitet. Hur många sådana steg är 40 dB?',
      10000, formaga=('modellering', 'procedur'))

    r = r'\(-1{,}3\)'
    assert -2 < lg(0.05) < -1 and abs(lg(0.05) + 1.3) < 0.01
    K(V, 2, p(r'Vilket tal ligger närmast \(\lg 0{,}05\)?'),
      [li(r'0,05 ligger mellan två tiopotenser', mt(r'0{,}01\lt0{,}05\lt0{,}1\quad\Leftrightarrow\quad10^{-2}\lt0{,}05\lt10^{-1}')),
       li(r'Därför ligger \(\lg0{,}05\) mellan \(-2\) och \(-1\)', p(r'Bara \(-1{,}3\) ligger där. Med räknaren är \(\lg0{,}05\approx-1{,}301\).'))],
      r'\(\lg0{,}05\approx-1{,}3\)', r'Mellan vilka tiopotenser ligger 0,05? Mellan vilka heltal ligger då \(\lg0{,}05\)?', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(-0{,}05\)', r'\(10^{-0{,}05}\approx0{,}89\), som ligger nära 1. Men 0,05 är mycket mindre än 1.'),
           (r'\(1{,}3\)', r'Ett positivt värde ger ett tal större än 1. 0,05 är mindre än 1, så logaritmen är negativ.'),
           (r, None),
           (r'\(-5\)', r'\(10^{-5}=0{,}000\,01\), som är mycket mindre än 0,05.')])

    K(I, 2, p(r'Lös ekvationen \(\lg(2x)=3\).'),
      [li(DEF, mt(r'\lg(2x)=3\quad\Leftrightarrow\quad2x=10^3=1000')),
       li(r'Lös ut \(x\)', mt(r'x=500'))],
      r'\(x=500\)', r'Skriv om till en tiopotens först. Vad är \(2x\) då?', 500)

    K(V, 2, p(r'Bestäm \(\lg\left(0{,}01^3\right)\).'),
      [li(r'Skriv 0,01 som en tiopotens', mt(r'0{,}01^3=\left(10^{-2}\right)^3=10^{-6}')),
       li(TIO, mt(r'\lg10^{-6}=-6'))],
      r'\(\lg\left(0{,}01^3\right)=-6\)', r'Skriv 0,01 som \(10\) upphöjt till något. Använd sedan potenslagen \(\left(a^m\right)^n=a^{mn}\).', -6)

    # ================================================================== nivå 3
    L3 = 70 + 10 * lg(3)
    K(I, 3, p(r'Ljudnivån i decibel är \(L=10\cdot\lg\dfrac{I}{I_0}\). En maskin ger ljudnivån 70 dB. När flera likadana maskiner är '
              'igång adderas deras intensiteter. Vilken ljudnivå ger tre likadana maskiner?'),
      [li(r'Tre maskiner ger tre gånger så stor intensitet', mt(r'L_3=10\cdot\lg\frac{3I}{I_0}')),
       li(LAG, mt(r'L_3=10\cdot\left(\lg3+\lg\frac{I}{I_0}\right)=10\cdot\lg3+70')),
       li('Beräkna med räknaren', mt(r'L_3\approx4{,}77+70=74{,}77'))],
      'Tre maskiner ger cirka 74,8 dB.', r'Intensiteten blir tre gånger så stor. Hur mycket ökar \(10\cdot\lg\) av något när det multipliceras med 3?',
      L3, enhet='dB', mr=True, formaga=('modellering', 'problemlösning'))

    assert len(str(2 ** 40)) == 13
    K(V, 3, p(r'Använd att \(\lg 2\approx0{,}301\). Hur många siffror har talet \(2^{40}\) när det skrivs ut i vanlig form?'),
      [li(r'Logaritmlagen \(\lg a^n=n\cdot\lg a\)', mt(r'\lg2^{40}=40\cdot\lg2\approx40\cdot0{,}301=12{,}04')),
       li(r'Talet ligger mellan \(10^{12}\) och \(10^{13}\)', mt(r'2^{40}\approx10^{12{,}04}')),
       li('Antal siffror', p(r'\(10^{12}\) har 13 siffror, och alla tal mellan \(10^{12}\) och \(10^{13}\) har 13 siffror.'))],
      r'\(2^{40}\) har 13 siffror.', r'Beräkna \(\lg2^{40}\). Hur många siffror har ett tal mellan \(10^{12}\) och \(10^{13}\)?', 13,
      mr=True, formaga=('problemlösning', 'begrepp'))

    los = [x for x in (12, -12) if x > 0 and abs(lg(x * x - 44) - 2) < 1e-12]
    assert los == [12]
    K(I, 3, p(r'Lös ekvationen \(\lg\left(x^2-44\right)=2\), där \(x\gt0\).'),
      [li(DEF, mt(r'x^2-44=10^2=100')),
       li(r'Lös \(x^2=144\)', mt(r'x=\pm12')),
       li(r'Villkoret \(x\gt0\)', p(r'Bara \(x=12\) gäller. Kontroll: \(\lg(144-44)=\lg100=2\).'))],
      r'\(x=12\)', r'Skriv om till en tiopotens. Vad måste \(x^2-44\) vara?', 12, formaga=('procedur',))

    r = r'\(a=100b\)'
    K(V, 3, p(r'För två positiva tal gäller \(\lg a=2{,}4\) och \(\lg b=0{,}4\). Vilket påstående stämmer?'),
      [li(r'Logaritmlagen \(\lg a-\lg b=\lg\frac ab\)', mt(r'\lg\frac ab=2{,}4-0{,}4=2')),
       li(DEF, mt(r'\frac ab=10^2=100\quad\Rightarrow\quad a=100b'))],
      r, r'Beräkna \(\lg a-\lg b\). Vad säger det om kvoten \(\frac ab\)?', r, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[(r'\(a=6b\)', r'Logaritmerna har kvoten 6, men det är skillnaden mellan logaritmerna som bestämmer kvoten mellan talen.'),
           (r'\(a=b+2\)', r'Skillnaden 2 gäller logaritmerna. Då är \(a\) 100 gånger så stort som \(b\).'),
           (r, None),
           (r'\(a=2b\)', r'\(\lg\frac ab=2\) betyder \(\frac ab=10^2\), inte 2.')])

    K(I, 3, p(r'pH-värdet i en sjö sjunker från 6,5 till 5,0 under några år. Hur många gånger större har vätejonkoncentrationen '
              r'\([\mathrm H^+]\) blivit? Använd \(\mathrm{pH}=-\lg[\mathrm H^+]\).'),
      [li(r'\([\mathrm H^+]=10^{-\mathrm{pH}}\)', mt(r'[\mathrm H^+]_{\text{före}}=10^{-6{,}5},\qquad[\mathrm H^+]_{\text{efter}}=10^{-5{,}0}')),
       li('Kvoten', mt(r'\frac{10^{-5{,}0}}{10^{-6{,}5}}=10^{1{,}5}')),
       li('Beräkna med räknaren', mt(r'10^{1{,}5}\approx31{,}6'))],
      'Koncentrationen har blivit cirka 32 gånger större.', r'Skriv båda koncentrationerna som tiopotenser. Använd \(\frac{10^a}{10^b}=10^{a-b}\).',
      10 ** 1.5, mr=True, formaga=('modellering', 'procedur'))

    # ================================================================== nivå 4
    assert sorted([20, -5]) == [-5, 20] and all(x * x - 15 * x - 100 == 0 for x in (20, -5))
    K(I, 4, p(r'Lös ekvationen \(\lg x+\lg(x-15)=2\).'),
      [li(LAG, mt(r'\lg\big(x(x-15)\big)=2')),
       li(DEF, mt(r'x(x-15)=100\quad\Rightarrow\quad x^2-15x-100=0')),
       li(r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)', al(r'x=7{,}5\pm\sqrt{56{,}25+100}=7{,}5\pm12{,}5', r'x_1=-5,\qquad x_2=20')),
       li('Pröva i ursprungsekvationen', p(r'\(x=-5\) ger \(\lg(-5)\), som inte är definierat. \(x=20\) ger \(\lg20+\lg5=\lg100=2\).'))],
      r'\(x=20\)', r'Slå ihop vänsterledet till en logaritm och skriv om till en tiopotens. Pröva sedan lösningarna.', 20,
      formaga=('procedur', 'problemlösning'))

    v = 3 * 0.301 + 2 * 0.477
    assert abs(v - 1.857) < 1e-9 and abs(lg(72) - v) < 0.001
    K(V, 4, p(r'Använd att \(\lg 2\approx0{,}301\) och \(\lg 3\approx0{,}477\). Bestäm \(\lg 72\).'),
      [li(r'Dela upp i faktorer: \(72=2^3\cdot3^2\)', mt(r'\lg72=\lg\left(2^3\cdot3^2\right)')),
       li(r'Logaritmlagarna \(\lg(ab)=\lg a+\lg b\) och \(\lg a^n=n\lg a\)', mt(r'\lg72=3\lg2+2\lg3')),
       li('Sätt in', mt(r'\lg72\approx3\cdot0{,}301+2\cdot0{,}477=0{,}903+0{,}954=1{,}857'))],
      r'\(\lg72\approx1{,}857\)', r'Skriv 72 som en produkt av tvåor och treor. Använd sedan logaritmlagarna.', 1.857, tol=0.001,
      formaga=('procedur', 'problemlösning'))

    assert 85 + 10 * lg(31) < 100 < 85 + 10 * lg(32)
    K(I, 4, p(r'Ljudnivån i decibel är \(L=10\cdot\lg\dfrac{I}{I_0}\). En maskin ger 85 dB. När flera likadana maskiner är igång adderas '
              'deras intensiteter. Hur många maskiner behövs för att ljudnivån ska bli minst 100 dB?'),
      [li(r'\(n\) maskiner ger \(n\) gånger så stor intensitet', mt(r'L_n=85+10\cdot\lg n')),
       li(r'Lös \(85+10\cdot\lg n=100\)', al(r'10\cdot\lg n=15', r'\lg n=1{,}5\quad\Rightarrow\quad n=10^{1{,}5}\approx31{,}6')),
       li('Antalet måste vara ett heltal', p(r'31 maskiner ger \(85+10\lg31\approx99{,}9\) dB, och 32 maskiner ger cirka 100,05 dB.'))],
      '32 maskiner behövs.', r'Hur mycket ökar ljudnivån när intensiteten blir \(n\) gånger så stor? Lös ut \(n\) och avrunda uppåt.', 32,
      mr=True, formaga=('modellering', 'problemlösning'))

    # ================================================================== nivå 5
    for x in (0, 1):
        assert 10 ** (2 * x) - 11 * 10 ** x + 10 == 0
    K(I, 5, p(r'Lös ekvationen \(10^{2x}-11\cdot10^x+10=0\).'),
      [li(r'Inför \(t=10^x\), så att \(10^{2x}=t^2\)', mt(r't^2-11t+10=0')),
       li(r'pq-formeln: \(t=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)', al(r't=5{,}5\pm\sqrt{30{,}25-10}=5{,}5\pm4{,}5', r't_1=1,\qquad t_2=10')),
       li(r'Tillbaka till \(x\)', mt(r'10^x=1\Rightarrow x=0,\qquad10^x=10\Rightarrow x=1'))],
      r'\(x=0\) och \(x=1\).', r'Se \(10^{2x}\) som \(\left(10^x\right)^2\). Inför en ny obekant för \(10^x\).', [0, 1], mangd='x',
      formaga=('problemlösning', 'procedur'))

    assert len(str(5 ** 100)) == 70
    K(V, 5, p(r'Använd att \(\lg 2\approx0{,}30103\). Hur många siffror har talet \(5^{100}\) när det skrivs ut i vanlig form?'),
      [li(r'Skriv \(\lg5\) med \(\lg2\): \(5=\frac{10}2\)', mt(r'\lg5=\lg10-\lg2\approx1-0{,}30103=0{,}69897')),
       li(r'Logaritmlagen \(\lg a^n=n\cdot\lg a\)', mt(r'\lg5^{100}=100\cdot\lg5\approx69{,}897')),
       li(r'Talet ligger mellan \(10^{69}\) och \(10^{70}\)', p(r'Alla tal mellan \(10^{69}\) och \(10^{70}\) har 70 siffror.'))],
      r'\(5^{100}\) har 70 siffror.', r'Skriv 5 som \(\frac{10}{2}\) för att få \(\lg5\). Hur många siffror har ett tal mellan \(10^{n}\) och \(10^{n+1}\)?',
      70, mr=True, formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
