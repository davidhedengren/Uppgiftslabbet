"""Påfyllnad Ma2 potensfunktioner (9 december 2026), omgång 14 i den löpande Ma2-påfyllnaden.

Området (Ma2a) hade 37 kort och inga kort på nivå 4. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10,
nivå 3: 5, nivå 4: 3, nivå 5: 2): funktionsvärden med heltals-, bråk- och negativa exponenter, ekvationer som x^4 = 81
och 3x^0,5 = 21, a ur en graf, vilken funktion som inte är en potensfunktion, punkter på grafen, fritt fall, skalning
av area och volym (kvadrat, kub, pizza, klot, modellbil, staty), exponenten ur en skalfaktor, modellen ur en tabell
eller två punkter, pendel, fisk och f(32) ur f(2) och f(8). Alla svar räknas om här.
Logg: agent/MA2_POTENSFUNKTIONER_2026-12-09.md.

  python tools/bygg-ma2-potensfunktioner-2026-12-09.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, BLA, ORA  # noqa: E402

G = Omgang('potensfunktioner', 2, ['2a'], 'ma2 potensfunktioner 2026-12-09')
K = G.K
T, S = 'Tolka och använda potensfunktioner', 'Skalning med potensfunktioner'
POT = r'Potensfunktion: \(y=C\cdot x^a\)'


def nara(a, b, tol=1e-9):
    assert abs(a - b) < tol, (a, b)
    if abs(a - b) < 1e-9:  # exakt värde: skriv det givna talet, som heltal om det går
        return int(b) if b == int(b) else b
    return a


def bygg():
    # ================================================================== nivå 1
    K(T, 1, p(r'För funktionen \(f\) gäller att \(f(x)=4x^3\). Bestäm \(f(2)\).'),
      [li(r'Sätt in \(x=2\) i \(f(x)=4x^3\)', mt(r'f(2)=4\cdot2^3')),
       li(r'Beräkna potensen först: \(2^3=8\)', mt(r'f(2)=4\cdot8=32'))],
      r'\(f(2)=32\)', r'Sätt in \(x=2\). Vilket räknesätt ska göras först, potensen eller multiplikationen?', nara(4 * 2 ** 3, 32))

    K(T, 1, p(r'En potensfunktion är \(y=0{,}2x^2\). Bestäm \(y\) när \(x=10\).'),
      [li(r'Sätt in \(x=10\) i \(y=0{,}2x^2\)', mt(r'y=0{,}2\cdot10^2')),
       li(r'\(10^2=100\)', mt(r'y=0{,}2\cdot100=20'))],
      r'\(y=20\)', r'Kvadrera 10 först och multiplicera sedan med \(0{,}2\).', nara(0.2 * 10 ** 2, 20))

    K(T, 1, p(r'För funktionen \(f\) gäller att \(f(x)=10x^{-1}\). Bestäm \(f(4)\).'),
      [li(r'Negativ exponent: \(x^{-1}=\frac1x\)', mt(r'f(x)=\frac{10}{x}')),
       li(r'Sätt in \(x=4\)', mt(r'f(4)=\frac{10}{4}=2{,}5'))],
      r'\(f(4)=2{,}5\)', r'Skriv \(x^{-1}\) som ett bråk. Vad betyder en negativ exponent?', nara(10 * 4 ** -1, 2.5))

    K(T, 1, p(r'För funktionen \(f\) gäller att \(f(x)=3x^{0{,}5}\). Bestäm \(f(16)\).'),
      [li(r'Exponenten \(0{,}5\) betyder kvadratrot: \(x^{0{,}5}=\sqrt x\)', mt(r'16^{0{,}5}=\sqrt{16}=4')),
       li('Multiplicera med 3', mt(r'f(16)=3\cdot4=12'))],
      r'\(f(16)=12\)', r'Vad betyder exponenten \(0{,}5\)? Skriv \(16^{0{,}5}\) med ett rottecken.', nara(3 * 16 ** 0.5, 12))

    r = r'\(y=2\cdot3^x\)'
    K(T, 1, p('Vilken av funktionerna är <em>inte</em> en potensfunktion?'),
      [li(POT, p(r'Basen är variabeln \(x\) och exponenten \(a\) är ett fast tal.')),
       li(r'I \(y=2\cdot3^x\) står \(x\) i exponenten', p('Det är en exponentialfunktion, inte en potensfunktion.'))],
      r, r'En potensfunktion har formen \(y=C\cdot x^a\). I vilken av funktionerna står \(x\) i exponenten?', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(y=5x^{-1}\)', r'Det är en potensfunktion med \(C=5\) och exponenten \(a=-1\).'),
           (r'\(y=4\sqrt x\)', r'\(\sqrt x=x^{0{,}5}\), så det är en potensfunktion med \(a=0{,}5\).'),
           (r, None),
           (r'\(y=0{,}5x^3\)', r'Det är en potensfunktion med \(C=0{,}5\) och \(a=3\).')])

    assert 3 ** 4 == 81
    K(T, 1, p(r'Lös ekvationen \(2x^4=162\), där \(x\gt0\).'),
      [li('Dela båda leden med 2', mt(r'x^4=81')),
       li(r'Fjärderoten ur båda leden: \(x=\sqrt[4]{81}\)', mt(r'x=3\quad\text{eftersom }3^4=81'))],
      r'\(x=3\)', r'Få \(x^4\) ensamt först. Vilket positivt tal blir 81 när det upphöjs till 4?', 3)

    Pl = Plot(-1.7, 3.2, -3.5, 13, W=340, H=340).axlar(xt=range(1, 4), yt=range(-2, 13, 2))
    Pl.kurva(lambda x: 0.75 * x ** 3, -1.6, 2.58, BLA, 2.5).punkt(2, 6, '(2, 6)', -8, -8, ORA, 'end')
    fig = Pl.svg('Grafen till en potensfunktion av tredje graden med en utsatt punkt på kurvan')
    K(T, 1, p(r'Figuren visar grafen till \(y=ax^3\). Bestäm \(a\).') + fig,
      [li('Läs av en punkt på grafen', p(r'Grafen går genom \((2,\,6)\).')),
       li(r'Sätt in \(x=2\) och \(y=6\) i \(y=ax^3\)', al(r'6=a\cdot2^3', r'6=8a', r'a=\frac68=0{,}75'))],
      r'\(a=0{,}75\)', r'Välj en punkt på grafen där du kan läsa av både \(x\) och \(y\). Sätt in den i \(y=ax^3\).', nara(6 / 8, 0.75))

    K(S, 1, p(r'En kvadrat har sidan \(s\) och arean \(A=s^2\). Sidan görs fem gånger så lång. Hur många gånger större blir arean?'),
      [li(r'Sätt in \(5s\) i stället för \(s\)', mt(r'A_{\text{ny}}=(5s)^2=25s^2')),
       li('Jämför med den gamla arean', mt(r'\frac{25s^2}{s^2}=25'))],
      r'Arean blir 25 gånger större.', r'Sätt in \(5s\) i \(A=s^2\). Glöm inte att kvadrera även femman.', 25)

    K(S, 1, p(r'För funktionen \(f\) gäller att \(f(x)=2x^4\). Hur många gånger större blir funktionsvärdet när \(x\) fördubblas?'),
      [li(r'Sätt in \(2x\) i stället för \(x\)', mt(r'f(2x)=2\cdot(2x)^4=2\cdot16x^4')),
       li(r'Jämför med \(f(x)=2x^4\)', mt(r'\frac{2\cdot16x^4}{2x^4}=16'))],
      r'Funktionsvärdet blir 16 gånger större.', r'Faktorn 2 framför påverkar inte jämförelsen. Vad blir \(2^4\)?', 2 ** 4)

    r = r'\((2,\,16)\)'
    K(T, 1, p(r'Vilken av punkterna ligger på grafen till \(y=2x^3\)?'),
      [li(r'Sätt in \(x=2\) i \(y=2x^3\)', mt(r'y=2\cdot2^3=2\cdot8=16')),
       li('Jämför', p(r'Punkten \((2,\,16)\) ligger på grafen.'))],
      r, r'Sätt in punktens \(x\)-värde i \(y=2x^3\) och se om du får punktens \(y\)-värde.', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\((2,\,12)\)', r'Här har \(2^3\) räknats som \(2\cdot3\). Rätt är \(2\cdot2^3=2\cdot8=16\).'),
           (r'\((2,\,64)\)', r'\(64=(2\cdot2)^3\). Bara \(x\) ska upphöjas till 3, inte faktorn 2.'),
           (r'\((3,\,18)\)', r'\(2\cdot3^3=2\cdot27=54\), inte 18.'),
           (r, None)])

    K(T, 1, p(r'En sten faller fritt. Efter \(t\) sekunder har den fallit sträckan \(s=4{,}9t^2\) meter. '
              r'Hur långt har stenen fallit efter 3 s?'),
      [li(r'Sätt in \(t=3\) i \(s=4{,}9t^2\)', mt(r's=4{,}9\cdot3^2=4{,}9\cdot9')),
       li('Beräkna', mt(r's=44{,}1\text{ m}'))],
      r'Stenen har fallit 44,1 m.', r'Sätt in \(t=3\). Kvadrera tiden innan du multiplicerar med \(4{,}9\).', nara(4.9 * 9, 44.1, 1e-9),
      mr=True, enhet='m')

    K(T, 1, p(r'För funktionen \(f\) gäller att \(f(x)=64x^{-2}\). Bestäm \(f(8)\).'),
      [li(r'Negativ exponent: \(x^{-2}=\frac1{x^2}\)', mt(r'f(x)=\frac{64}{x^2}')),
       li(r'Sätt in \(x=8\)', mt(r'f(8)=\frac{64}{8^2}=\frac{64}{64}=1'))],
      r'\(f(8)=1\)', r'Skriv \(x^{-2}\) som ett bråk med \(x^2\) i nämnaren och sätt in \(x=8\).', nara(64 * 8 ** -2, 1))

    # ================================================================== nivå 2
    K(S, 2, p(r'En kub har kanten \(x\) och volymen \(V=x^3\). Kanten halveras. Hur många gånger så stor blir volymen?'),
      [li(r'Sätt in \(0{,}5x\) i stället för \(x\)', mt(r'V_{\text{ny}}=(0{,}5x)^3=0{,}125x^3')),
       li('Jämför med den gamla volymen', mt(r'\frac{0{,}125x^3}{x^3}=0{,}125=\frac18'))],
      r'Volymen blir \(0{,}125=\frac18\) så stor.', r'Halverad kant betyder kanten \(0{,}5x\). Vad blir \(0{,}5^3\)?', nara(0.5 ** 3, 0.125))

    assert [2 * x ** 3 for x in (1, 2, 3)] == [2, 16, 54]
    q = K(T, 2, p(r'Tabellen visar värden för en potensfunktion \(y=ax^n\). Bestäm \(a\) och \(n\).')
          + tabell([r'\(x\)', '1', '2', '3'], [[r'\(y\)', '2', '16', '54']]),
          [li(r'\(x=1\) ger \(a\) direkt, eftersom \(1^n=1\)', mt(r'y=a\cdot1^n=a=2')),
           li(r'Använd \(x=2\): \(16=2\cdot2^n\)', al(r'2^n=8', r'n=3')),
           li(r'Kontroll med \(x=3\)', mt(r'2\cdot3^3=2\cdot27=54'))],
          r'\(a=2,\ n=3\)', r'Vad är \(y\) när \(x=1\)? Använd sedan \(x=2\) för att hitta exponenten.', [2, 3])
    ordnad(q, [2, 3], ['a', 'n'])

    assert 3 * 49 ** 0.5 == 21
    K(T, 2, p(r'Lös ekvationen \(3x^{0{,}5}=21\).'),
      [li('Dela båda leden med 3', mt(r'x^{0{,}5}=7')),
       li(r'\(x^{0{,}5}=\sqrt x\): kvadrera båda leden', mt(r'\sqrt x=7\quad\Rightarrow\quad x=7^2=49'))],
      r'\(x=49\)', r'Få \(x^{0{,}5}\) ensamt. Vad ska du göra med båda leden för att bli av med en kvadratrot?', 49)

    K(T, 2, p(r'För funktionen \(f\) gäller att \(f(x)=1{,}8x^{2{,}5}\). Bestäm \(f(4)\).'),
      [li(r'Sätt in \(x=4\) i \(f(x)=1{,}8x^{2{,}5}\)', mt(r'f(4)=1{,}8\cdot4^{2{,}5}')),
       li(r'\(4^{2{,}5}=4^2\cdot\sqrt4=16\cdot2=32\)', mt(r'f(4)=1{,}8\cdot32=57{,}6'))],
      r'\(f(4)=57{,}6\)', r'Beräkna \(4^{2{,}5}\) först, med räknaren eller som \(4^2\cdot4^{0{,}5}\).', nara(1.8 * 4 ** 2.5, 57.6, 1e-9), mr=True)

    K(S, 2, p(r'En pizzeria säljer runda pizzor med diametern 30 cm och 40 cm. Pizzorna är lika tjocka. '
              r'Hur många gånger mer pizza är den stora än den lilla?'),
      [li(r'Arean är en potensfunktion av diametern: \(A=C\cdot d^2\)', p(r'För en cirkel är \(A=\frac{\pi}{4}d^2\), så exponenten är 2.')),
       li(r'Diametern multipliceras med \(\frac{40}{30}=\frac43\)', mt(r'\left(\frac43\right)^2=\frac{16}{9}\approx1{,}78'))],
      r'Den stora pizzan är \(\frac{16}{9}\approx1{,}78\) gånger så stor.', r'Mängden pizza beror på arean. Med vilken faktor ändras diametern, och hur påverkar det arean?',
      16 / 9, mr=True, formaga=('problemlösning',))

    K(T, 2, p(r'Lös ekvationen \(x^3=50\).'),
      [li(r'Tredjeroten ur båda leden: \(x=\sqrt[3]{50}\)', mt(r'x=50^{1/3}')),
       li('Beräkna med räknaren', mt(r'x\approx3{,}684')),
       li('Kontroll', mt(r'3{,}684^3\approx50{,}0'))],
      r'\(x\approx3{,}684\)', r'Vilken rot tar bort en tredje potens? Svaret ligger mellan 3 och 4 eftersom \(3^3=27\) och \(4^3=64\).',
      nara(50 ** (1 / 3), 3.684, 0.001), mr=True)

    K(S, 2, p(r'För en potensfunktion \(y=ax^n\) gäller att \(y\) blir en fjärdedel så stort när \(x\) fördubblas. Bestäm \(n\).'),
      [li(r'Fördubblat \(x\) multiplicerar \(y\) med \(2^n\)', mt(r'\frac{a(2x)^n}{ax^n}=2^n')),
       li(r'\(2^n=\frac14\)', mt(r'\frac14=\frac1{2^2}=2^{-2}\quad\Rightarrow\quad n=-2'))],
      r'\(n=-2\)', r'Med vilken faktor multipliceras \(y\) när \(x\) fördubblas? Skriv \(\frac14\) som en potens av 2.', -2,
      formaga=('begrepp',))

    q = K(T, 2, p(r'En potensfunktion \(y=ax^n\) går genom punkterna \((1,\,4)\) och \((2,\,32)\). Bestäm \(a\) och \(n\).'),
          [li(r'Punkten \((1,\,4)\) ger \(a\), eftersom \(1^n=1\)', mt(r'4=a\cdot1^n\quad\Rightarrow\quad a=4')),
           li(r'Sätt in \((2,\,32)\) i \(y=4x^n\)', al(r'32=4\cdot2^n', r'2^n=8', r'n=3'))],
          r'\(a=4,\ n=3\)', r'Vad blir \(1^n\)? Använd den första punkten till \(a\) och den andra till exponenten.', [4, 3])
    ordnad(q, [4, 3], ['a', 'n'])

    r = r'\(y\) minskar när \(x\) ökar.'
    K(T, 2, p(r'Vilket påstående stämmer för funktionen \(y=5x^{-1}\) när \(x\gt0\)?'),
      [li(r'Skriv om: \(5x^{-1}=\frac5x\)', p(r'När \(x\) blir större blir nämnaren större.')),
       li('Några värden', mt(r'x=1:\ y=5,\qquad x=5:\ y=1,\qquad x=10:\ y=0{,}5')),
       li('Slutsats', p(r'\(y\) minskar när \(x\) ökar, men blir aldrig noll.'))],
      r, r'Skriv \(5x^{-1}\) som ett bråk och pröva några värden på \(x\).', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y\) ökar när \(x\) ökar.', r'Exponenten är negativ, så \(x\) hamnar i nämnaren. Då minskar \(y\).'),
           (r'Grafen är en rät linje.', r'\(y=\frac5x\) är inte linjär. När \(x\) ökar från 1 till 5 minskar \(y\) med 4, men från 5 till 10 minskar \(y\) bara med \(0{,}5\).'),
           (r, None),
           (r'\(y=0\) för något \(x\).', r'\(\frac5x\) kan aldrig bli 0, eftersom täljaren är 5.')])

    K(S, 2, p(r'Volymen av ett klot är \(V=\frac{4\pi}{3}r^3\). Radien ökar med 20 %. Med hur många procent ökar volymen?'),
      [li(r'Ny radie: \(1{,}2r\). Volymen är proportionell mot \(r^3\)', mt(r'\frac{V_{\text{ny}}}{V}=1{,}2^3=1{,}728')),
       li('Förändringsfaktorn som procent', p(r'Faktorn \(1{,}728\) betyder en ökning med \(72{,}8\) %.'))],
      r'Volymen ökar med \(72{,}8\) %.', r'Konstanten \(\frac{4\pi}{3}\) påverkar inte jämförelsen. Vilken förändringsfaktor har radien?',
      nara((1.2 ** 3 - 1) * 100, 72.8, 1e-9), mr=True, enhet='%')

    # ================================================================== nivå 3
    q = K(T, 3, p(r'En potensfunktion \(y=ax^n\) går genom punkterna \((2,\,10)\) och \((6,\,90)\). Bestäm \(a\) och \(n\).'),
          [li(r'Dividera ekvationerna så att \(a\) försvinner', al(r'\frac{90}{10}=\frac{a\cdot6^n}{a\cdot2^n}', r'9=3^n', r'n=2')),
           li(r'Sätt in \((2,\,10)\) i \(y=ax^2\)', mt(r'10=a\cdot4\quad\Rightarrow\quad a=2{,}5')),
           li(r'Kontroll med \((6,\,90)\)', mt(r'2{,}5\cdot36=90'))],
          r'\(a=2{,}5,\ n=2\)', r'Skriv en ekvation för varje punkt och dividera dem med varandra. Vad blir \(\frac{6^n}{2^n}\)?', [2.5, 2])
    ordnad(q, [2.5, 2], ['a', 'n'])

    K(S, 3, p(r'En leksaksbil är en modell av en riktig bil i skala 1:10 och är gjord av samma material. '
              r'Den riktiga bilen väger 1200 kg. Hur mycket skulle modellen väga?'),
      [li(r'Massan är proportionell mot volymen: \(m=C\cdot L^3\)', p(r'Alla längder blir en tiondel.')),
       li(r'Massan multipliceras med \(\left(\frac1{10}\right)^3\)', mt(r'1200\cdot\frac1{1000}=1{,}2\text{ kg}'))],
      r'Modellen skulle väga 1,2 kg.', r'Massan beror på volymen. Hur ändras en volym när alla längder blir en tiondel?', 1.2,
      enhet='kg', formaga=('problemlösning', 'modellering'))

    K(T, 3, p(r'En modell är \(y=2{,}4x^{0{,}6}\), där \(x\gt0\). Lös ekvationen \(y=12\).'),
      [li('Få potensen ensam', al(r'2{,}4x^{0{,}6}=12', r'x^{0{,}6}=5')),
       li(r'Upphöj båda leden till \(\frac1{0{,}6}\)', mt(r'x=5^{1/0{,}6}=5^{5/3}\approx14{,}62')),
       li('Kontroll', mt(r'2{,}4\cdot14{,}62^{0{,}6}\approx12{,}0'))],
      r'\(x\approx14{,}62\)', r'Dela först med \(2{,}4\). Vilken exponent tar bort exponenten \(0{,}6\)?',
      nara(5 ** (1 / 0.6), 14.62, 0.01), mr=True)

    K(S, 3, p(r'För en potensfunktion gäller \(y=ax^{2{,}5}\). Med hur många procent ökar \(y\) när \(x\) ökar med 20 %?'),
      [li(r'\(x\) multipliceras med \(1{,}2\), så \(y\) multipliceras med \(1{,}2^{2{,}5}\)', mt(r'1{,}2^{2{,}5}\approx1{,}577')),
       li('Förändringsfaktorn som procent', p(r'Faktorn \(1{,}577\) betyder en ökning med \(57{,}7\) %.'))],
      r'\(y\) ökar med \(57{,}7\) %.', r'Skriv ökningen av \(x\) som en förändringsfaktor. Upphöj den till exponenten.',
      nara((1.2 ** 2.5 - 1) * 100, 57.7, 0.05), mr=True, enhet='%')

    K(T, 3, p(r'Två modeller är \(f(x)=4x^{0{,}5}\) och \(g(x)=x^2\), där \(x\gt0\). För vilket \(x\) ger modellerna samma värde?'),
      [li(r'Sätt modellerna lika och dela med \(x^{0{,}5}\)', al(r'4x^{0{,}5}=x^2', r'4=x^{1{,}5}')),
       li(r'Upphöj båda leden till \(\frac1{1{,}5}\)', mt(r'x=4^{1/1{,}5}=4^{2/3}\approx2{,}52')),
       li('Kontroll', mt(r'4\cdot2{,}52^{0{,}5}\approx6{,}35,\qquad2{,}52^2\approx6{,}35'))],
      r'\(x\approx2{,}52\)', r'Sätt \(4x^{0{,}5}=x^2\). Potenslagarna ger \(\frac{x^2}{x^{0{,}5}}=x^{1{,}5}\).',
      nara(4 ** (2 / 3), 2.52, 0.001), mr=True, formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 4
    K(S, 4, p(r'Tiden \(T\) sekunder för en pendelsvängning kan beskrivas med \(T=2{,}0\cdot L^{0{,}5}\), där \(L\) är pendelns längd i meter. '
              r'Hur många gånger längre måste pendeln bli för att svängningstiden ska öka med 50 %?'),
      [li(r'Om \(L\) multipliceras med \(k\) multipliceras \(T\) med \(k^{0{,}5}\)', mt(r'\frac{2{,}0\cdot(kL)^{0{,}5}}{2{,}0\cdot L^{0{,}5}}=k^{0{,}5}')),
       li(r'\(T\) ska multipliceras med \(1{,}5\)', al(r'k^{0{,}5}=1{,}5', r'k=1{,}5^2=2{,}25'))],
      r'Pendeln måste bli \(2{,}25\) gånger så lång.', r'Kalla faktorn för längden \(k\). Med vilken faktor ändras då \(T\)? Ökning med 50 % ger faktorn \(1{,}5\).',
      nara(1.5 ** 2, 2.25), formaga=('problemlösning', 'modellering'))

    q = K(T, 4, p(r'En potensfunktion \(y=ax^n\) går genom punkterna \((4,\,10)\) och \((9,\,15)\). Bestäm \(a\) och \(n\).'),
          [li(r'Dividera ekvationerna så att \(a\) försvinner', al(r'\frac{15}{10}=\frac{a\cdot9^n}{a\cdot4^n}', r'1{,}5=\left(\frac94\right)^n')),
           li(r'\(\frac94=1{,}5^2\)', al(r'1{,}5=\left(1{,}5^2\right)^n=1{,}5^{2n}', r'2n=1', r'n=0{,}5')),
           li(r'Sätt in \((4,\,10)\) i \(y=ax^{0{,}5}\)', mt(r'10=a\cdot\sqrt4=2a\quad\Rightarrow\quad a=5')),
           li(r'Kontroll med \((9,\,15)\)', mt(r'5\cdot\sqrt9=15'))],
          r'\(a=5,\ n=0{,}5\)', r'Dividera ekvationerna. Hur hänger \(\frac94\) och \(\frac{15}{10}\) ihop?', [5, 0.5],
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [5, 0.5], ['a', 'n'])

    K(T, 4, p(r'Massan \(m\) hos en fisk av en viss art kan beskrivas med \(m=C\cdot L^3\), där \(L\) är fiskens längd. '
              r'En fisk som är 30 cm lång väger 400 g. Hur mycket väger en fisk av samma art som är 45 cm lång?'),
      [li(r'Längden multipliceras med \(\frac{45}{30}=1{,}5\)', p(r'Då multipliceras massan med \(1{,}5^3\).')),
       li(r'\(1{,}5^3=3{,}375\)', mt(r'm=400\cdot3{,}375=1350\text{ g}'))],
      r'Fisken väger 1350 g.', r'Du behöver inte bestämma \(C\). Med vilken faktor ändras längden, och vad händer då med \(L^3\)?',
      nara(400 * 1.5 ** 3, 1350), mr=True, enhet='g', formaga=('problemlösning', 'modellering'))

    # ================================================================== nivå 5
    K(T, 5, p(r'För en potensfunktion \(f(x)=ax^n\) gäller att \(f(2)=6\) och \(f(8)=48\). Bestäm \(f(32)\).'),
      [li(r'Dividera så att \(a\) försvinner: \(\frac{f(8)}{f(2)}=4^n\)', al(r'4^n=\frac{48}{6}=8', r'2^{2n}=2^3', r'n=1{,}5')),
       li(r'Från \(x=8\) till \(x=32\) multipliceras \(x\) också med 4', mt(r'\frac{f(32)}{f(8)}=4^n=8')),
       li('Beräkna', mt(r'f(32)=48\cdot8=384'))],
      r'\(f(32)=384\)', r'Jämför \(x\)-värdena 2, 8 och 32. Med vilken faktor ändras \(f\) när \(x\) multipliceras med 4?',
      nara(48 * 4 ** 1.5, 384), formaga=('problemlösning', 'resonemang'))

    q = K(S, 5, p(r'En staty är 2,0 m hög och väger 640 kg. Det går åt 4,0 liter färg för att måla den. '
                  r'En kopia i samma material och med samma form görs 0,50 m hög. Hur mycket väger kopian, och hur mycket färg går det åt?'),
          [li(r'Alla längder multipliceras med \(\frac{0{,}50}{2{,}0}=\frac14\)', p('Massan följer volymen och färgen följer arean.')),
           li(r'Massan: \(m=C\cdot L^3\)', mt(r'640\cdot\left(\frac14\right)^3=\frac{640}{64}=10\text{ kg}')),
           li(r'Färgen: \(A=C\cdot L^2\)', mt(r'4{,}0\cdot\left(\frac14\right)^2=\frac{4{,}0}{16}=0{,}25\text{ liter}'))],
          r'Kopian väger 10 kg, och det går åt 0,25 liter färg.', r'Vilken storhet beror på volymen och vilken på arean? Med vilken faktor ändras längderna?',
          [10, 0.25], formaga=('problemlösning', 'modellering'))
    ordnad(q, [10, 0.25], ['massan', 'färgen'])
    q['svarEnhet'] = ['kg', 'liter']
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
