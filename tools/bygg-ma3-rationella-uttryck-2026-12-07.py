"""Påfyllnad Ma3c rationella_uttryck (7 december 2026), omgång 6 i den löpande Ma3c-påfyllnaden.

Området hade 22 kort på nivå 1–2, nästan bara ”För vilka x är uttrycket inte definierat?”, och tolv mängdträningskort
på nivå 3 (1.1046–1.1055, står kvar). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5,
nivå 4: 4): värden och ekvationer med rationella uttryck i sammanhang (pumpar, medelkostnad, koncentration,
parallellkopplade resistorer, linsformeln, bassäng, cykeltur), definitionsmängd med graf och flerval och resonemang
om förkortade uttryck.

  Definitionsmängd för rationella uttryck 16    Räkna med rationella uttryck 16

Alla svar räknas om här. Logg: agent/MA3_RATIONELLA_UTTRYCK_2026-12-07.md.

  python tools/bygg-ma3-rationella-uttryck-2026-12-07.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
spec2 = importlib.util.spec_from_file_location('pf', HERE / 'bygg-ma3-polynomfunktioner-2026-12-07.py')
PF = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(PF)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, GRA, INK, tt, Plot  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 rationella_uttryck 2026-12-07'
OMR = 'rationella_uttryck'
K3 = ['1b', '1c']
FD, FR = 'Definitionsmängd för rationella uttryck', 'Räkna med rationella uttryck'
NOLL = r'Nämnaren får inte vara noll: \(\text{nämnare}\ne0\)'
INTE = r'Ange för vilka \(x\) uttrycket inte är definierat.'


def hyperbel(f, x0, x1, y0, y1, a, xt, yt, label):
    """Graf till f med lodrät streckad linje vid x = a, där f inte är definierad."""
    P = Plot(x0, x1, y0, y1, W=360, H=280).axlar(xt=xt, yt=yt, siffror=False)
    P.streck(a, y0, a, y1, GRA, 1.6, '6 5')
    eps = 0.02
    for (u, v) in ((x0, a - eps), (a + eps, x1)):
        pts = []
        n = 400
        for i in range(n + 1):
            x = u + (v - u) * i / n
            y = f(x)
            if y0 - 1 <= y <= y1 + 1:
                pts.append(f'{P.X(x):.1f},{P.Y(max(min(y, y1), y0)):.1f}')
        P.ut.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLA}" stroke-width="2.6"/>')
    ax, ay = P.Y(0), P.X(0)
    for v in xt:
        if v != 0:
            P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in yt:
        if v != 0:
            P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    return P.svg(label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        q = O.kort(OMR, 1, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    K(FR, 1, p(r'För funktionen \(R\) gäller att \(R(x)=\dfrac{x+3}{x-1}\).') + p(r'Beräkna \(R(3)\).'),
      [li(r'Sätt in \(x=3\): \(R(3)=\frac{3+3}{3-1}\)', mt(r'R(3)=\frac{6}{2}=3')),
       li('Täljare och nämnare räknas var för sig', p('Räkna ut täljaren och nämnaren först och dividera sedan.'))],
      r'\(R(3)=3\)', 'Ersätt x med 3 i både täljaren och nämnaren.', 3)

    K(FD, 1, p(r'Uttrycket är \[\frac{2x+5}{x+4}\]') + p(INTE),
      [li(NOLL, mt(r'x+4=0\quad\Rightarrow\quad x=-4')),
       li('Täljaren spelar ingen roll', p('Det är bara nämnaren som avgör var uttrycket inte är definierat.'))],
      r'Uttrycket är inte definierat för \(x=-4\).', 'När blir nämnaren noll?', -4)

    r3 = r'\(\dfrac{1}{x^2+1}\)'
    K(FD, 1, p(r'Vilket av uttrycken är definierat för alla reella tal \(x\)?'),
      [li(NOLL, p(r'Uttrycket är definierat för alla x bara om nämnaren aldrig blir noll.')),
       li(r'\(x^2+1\ge1\) för alla x', p(r'\(x^2\) är aldrig negativt, så \(x^2+1\) är minst 1.'))],
      r3, 'Kan nämnaren bli noll för något x?', r3, formaga=('begrepp',),
      alt=[(r'\(\dfrac{1}{x}\)', 'Nämnaren är noll när x = 0.'), (r3, None),
           (r'\(\dfrac{x}{x-2}\)', 'Nämnaren är noll när x = 2.'), (r'\(\dfrac{3}{x^2-1}\)', 'Nämnaren är noll när x = 1 och x = −1.')])

    K(FR, 1, p(r'För vilket \(x\) är uttrycket \(\dfrac{x-2}{x+5}\) lika med noll?'),
      [li(r'Ett bråk är noll när täljaren är noll: \(\frac{a}{b}=0\) om \(a=0\) och \(b\ne0\)', mt(r'x-2=0\quad\Rightarrow\quad x=2')),
       li('Kontroll av nämnaren', p(r'För \(x=2\) är nämnaren \(2+5=7\ne0\).'))],
      r'\(x=2\)', 'När är ett bråk lika med noll? Titta på täljaren.', 2)

    K(FD, 1, p(r'Uttrycket är \[\frac{5}{2x-6}\]') + p(INTE),
      [li(NOLL, mt(r'2x-6=0')),
       li('Addera 6 och dela med 2', mt(r'2x=6\quad\Rightarrow\quad x=3'))],
      r'Uttrycket är inte definierat för \(x=3\).', 'Sätt nämnaren lika med noll och lös ekvationen.', 3)

    K(FR, 1, p(r'Några kompisar delar lika på 3 pizzor. Om de är \(x\) personer får var och en \(\dfrac{3}{x}\) pizza.')
      + p('Hur stor del av en pizza får var och en om de är fyra?'),
      [li(r'Sätt in \(x=4\): \(\frac{3}{4}\)', mt(r'\frac{3}{4}=0{,}75')),
       li('Tre pizzor på fyra personer', p('Var och en får tre fjärdedelar av en pizza.'))],
      'Varje person får 0,75 pizza.', 'Hur många personer delar? Sätt in det i uttrycket.', 0.75)

    K(FD, 1, p(r'Uttrycket är \[\frac{x+1}{x(x-7)}\]') + p(INTE),
      [li(NOLL + ', och en produkt är noll när någon faktor är noll', mt(r'x(x-7)=0')),
       li('Nollproduktmetoden', mt(r'x=0\quad\text{eller}\quad x=7'))],
      r'Uttrycket är inte definierat för \(x=0\) och \(x=7\).', 'Nämnaren är en produkt. När är en produkt lika med noll?', [0, 7], mangd='x')

    K(FR, 1, p(r'För funktionen \(R\) gäller att \(R(x)=\dfrac{x^2}{x+3}\).') + p(r'Beräkna \(R(-2)\).'),
      [li(r'Sätt in \(x=-2\): \(R(-2)=\frac{(-2)^2}{-2+3}\)', mt(r'R(-2)=\frac{4}{1}=4')),
       li(r'\((-2)^2=4\)', p('Ett negativt tal i kvadrat blir positivt.'))],
      r'\(R(-2)=4\)', 'Var noga med parentesen när du kvadrerar −2.', 4)

    K(FD, 1, p(r'Figuren visar grafen till \(f(x)=\dfrac{2}{x-1}\).')
      + hyperbel(lambda x: 2 / (x - 1), -3, 5, -5, 5, 1, [-2, -1, 1, 2, 3, 4], [-4, -2, 2, 4],
                 'Grafen till f(x) = 2/(x − 1) med två grenar och en streckad linje vid x = 1')
      + p(r'För vilket \(x\) är \(f\) inte definierad?'),
      [li(NOLL, mt(r'x-1=0\quad\Rightarrow\quad x=1')),
       li(r'Avbrottet i grafen vid \(x=1\)', p(r'Grafen har två delar som aldrig når den streckade linjen \(x=1\). Där saknar funktionen värde.'))],
      r'\(f\) är inte definierad för \(x=1\).', 'Var har grafen ett avbrott? Kontrollera med nämnaren.', 1)

    r10 = 'Nämnaren blir 0.'
    K(FD, 1, p(r'Varför är uttrycket \(\dfrac{x+2}{x-2}\) inte definierat för \(x=2\)?'),
      [li(r'Sätt in \(x=2\): \(\frac{2+2}{2-2}=\frac{4}{0}\)', p('Det går inte att dividera med noll.')),
       li(NOLL, p('Därför är x = 2 inte med i definitionsmängden.'))],
      r10, 'Sätt in x = 2 i täljaren och nämnaren.', r10, formaga=('begrepp',),
      alt=[('Täljaren blir 0.', 'Täljaren blir 4. En täljare som är 0 gör bara bråket lika med 0.'), (r10, None),
           ('Uttrycket blir negativt.', 'Negativa värden är tillåtna. Problemet är division med noll.'),
           ('Uttrycket kan förkortas.', 'Täljaren och nämnaren har ingen gemensam faktor.')])

    K(FR, 1, p(r'En pool fylls med vatten. Med \(n\) lika stora pumpar tar det \(\dfrac{30}{n}\) timmar.') + p('Hur lång tid tar det med 3 pumpar?'),
      [li(r'Sätt in \(n=3\): \(\frac{30}{3}\)', mt(r'\frac{30}{3}=10')),
       li('Fler pumpar ger kortare tid', p('Med en pump tar det 30 timmar. Tre pumpar fyller poolen på 10 timmar.'))],
      'Det tar 10 timmar.', 'Ersätt n med antalet pumpar.', 10, enhet='h')

    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac{7}{x+2{,}5}\).') + p(r'Vilket värde på \(x\) ingår inte i definitionsmängden?'),
      [li(NOLL, mt(r'x+2{,}5=0')),
       li(r'Lös ut \(x\)', mt(r'x=-2{,}5'))],
      r'\(x=-2{,}5\) ingår inte.', 'För vilket x blir nämnaren noll?', -2.5)

    # ================================================================== nivå 2
    K(FD, 2, p(r'Uttrycket är \[\frac{x^2-4}{x^2+3x}\]') + p(INTE),
      [li(NOLL + '. Bryt ut x', mt(r'x^2+3x=x(x+3)=0')),
       li('Nollproduktmetoden', mt(r'x=0\quad\text{eller}\quad x=-3')),
       li('Täljaren påverkar inte', p(r'Att täljaren är noll för \(x=\pm2\) betyder bara att uttrycket är noll där.'))],
      r'Uttrycket är inte definierat för \(x=0\) och \(x=-3\).', 'Bryt ut x ur nämnaren. Täljaren påverkar inte definitionsmängden.', [-3, 0], mangd='x')

    K(FR, 2, p(r'För funktionen \(R\) gäller att \(R(x)=\dfrac{x+5}{x-1}\).') + p(r'Lös ekvationen \(R(x)=3\).'),
      [li(r'Multiplicera båda leden med \(x-1\), där \(x\ne1\)', mt(r'x+5=3(x-1)')),
       li(r'Samla \(x\) i högerledet', al(r'x+5=3x-3', r'8=2x\quad\Rightarrow\quad x=4')),
       li(r'Pröva \(x=4\) i \(R(x)\)', p(r'\(R(4)=\frac{9}{3}=3\). Det stämmer.'))],
      r'\(x=4\)', 'Multiplicera båda leden med nämnaren.', 4)

    r15 = 'x² + 4 kan aldrig bli 0, så uttrycket är definierat för alla x.'
    K(FD, 2, p(r'Omar påstår att uttrycket \(\dfrac{2}{x^2+4}\) inte är definierat för \(x=2\) och \(x=-2\).') + p('Vilken kommentar är rätt?'),
      [li(r'Sätt in \(x=\pm2\) i nämnaren: \((\pm2)^2+4=8\)', p('Nämnaren är 8, inte 0.')),
       li(r'\(x^2+4\ge4\) för alla x', p('Nämnaren blir aldrig noll. Omar har tänkt som om nämnaren vore x² − 4.'))],
      r15, 'Sätt in x = 2 i nämnaren. Blir den noll?', r15, formaga=('begrepp', 'resonemang'),
      alt=[('Omar har rätt.', 'För x = 2 är nämnaren 4 + 4 = 8, inte 0.'), (r15, None),
           ('Uttrycket är bara inte definierat för x = 2.', 'Nämnaren är 8 för både x = 2 och x = −2.'),
           ('Uttrycket är inte definierat för x = 0.', 'För x = 0 är nämnaren 4.')])

    K(FR, 2, p(r'Ett företag har fasta kostnader på 2 000 kr och tillverkningskostnaden 15 kr per produkt. Medelkostnaden per produkt är \(M(x)=\dfrac{2\,000+15x}{x}\) kronor, där \(x\) är antalet produkter.')
      + p('Hur stor är medelkostnaden när 100 produkter tillverkas?'),
      [li(r'Sätt in \(x=100\): \(M(100)=\frac{2\,000+15\cdot100}{100}\)', mt(r'M(100)=\frac{3\,500}{100}=35')),
       li('Vad medelkostnaden betyder', p('De fasta kostnaderna delas på alla produkter. Varje produkt kostar i genomsnitt 35 kr.'))],
      'Medelkostnaden är 35 kr per produkt.', 'Ersätt x med 100 och räkna ut täljaren först.', 35, enhet='kr')

    K(FD, 2, p(r'Uttrycket \(\dfrac{3}{x^2-a}\) är inte definierat för \(x=4\).') + p(r'Bestäm \(a\).'),
      [li(NOLL + r' när \(x=4\)', mt(r'4^2-a=0')),
       li(r'Lös ut \(a\)', mt(r'a=16'))],
      r'\(a=16\)', 'Nämnaren ska vara noll när x = 4.', 16)

    K(FD, 2, p(r'Uttrycket är \[\frac{x+1}{x^2+2x-8}\]') + p(INTE),
      [li(NOLL, mt(r'x^2+2x-8=0')),
       li(r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)', al(r'x=-1\pm\sqrt{1+8}=-1\pm3', r'x=2\quad\text{eller}\quad x=-4'))],
      r'Uttrycket är inte definierat för \(x=-4\) och \(x=2\).', 'Sätt nämnaren lika med noll och lös andragradsekvationen.', [-4, 2], mangd='x')

    K(FR, 2, p(r'Halten av ett läkemedel i blodet \(t\) timmar efter en injektion är \(c(t)=\dfrac{50t}{t^2+25}\) mg/l.') + p('Hur hög är halten efter 5 timmar?'),
      [li(r'Sätt in \(t=5\): \(c(5)=\frac{50\cdot5}{5^2+25}\)', mt(r'c(5)=\frac{250}{50}=5')),
       li(r'Enheten för \(c(t)\) är mg/l', p('Efter 5 timmar är halten 5 mg/l.'))],
      'Halten är 5 mg/l.', 'Ersätt t med 5 i både täljaren och nämnaren.', 5, enhet='mg/l')

    K(FD, 2, p(r'För hur många värden på \(x\) är uttrycket \(\dfrac{x-1}{x^3-4x}\) inte definierat?'),
      [li(NOLL + '. Bryt ut x', mt(r'x^3-4x=x(x^2-4)=x(x-2)(x+2)')),
       li('Nollproduktmetoden', mt(r'x=0,\quad x=2,\quad x=-2'))],
      'Uttrycket är inte definierat för tre värden på x.', 'Faktorisera nämnaren helt. Hur många faktorer kan bli noll?', 3)

    r21 = r'\(\dfrac{x}{x^2-4}\)'
    K(FD, 2, p(r'Vilket av uttrycken är inte definierat för \(x=-2\)?'),
      [li(NOLL + r'. Sätt in \(x=-2\) i varje nämnare', p(r'\(x-2=-4\), 3, \(x^2-4=0\) och \(x^2+4=8\).')),
       li(r'Bara \(x^2-4\) blir noll', mt(r'(-2)^2-4=0'))],
      r21, 'Sätt in x = −2 i nämnarna.', r21, formaga=('begrepp',),
      alt=[(r'\(\dfrac{1}{x-2}\)', 'För x = −2 är nämnaren −4.'), (r'\(\dfrac{x+2}{3}\)', 'Nämnaren är 3. Att täljaren blir 0 gör bara uttrycket lika med 0.'),
           (r21, None), (r'\(\dfrac{2}{x^2+4}\)', 'För x = −2 är nämnaren 8.')])

    K(FR, 2, p(r'Två resistorer på \(R_1\) och \(R_2\) ohm är parallellkopplade. Den totala resistansen är \(R=\dfrac{R_1R_2}{R_1+R_2}\).')
      + p(r'Beräkna \(R\) när \(R_1=6\) och \(R_2=3\).'),
      [li(r'Sätt in: \(R=\frac{6\cdot3}{6+3}\)', mt(r'R=\frac{18}{9}=2')),
       li('Mindre än den minsta resistorn', p('Den totala resistansen är mindre än den minsta resistorn, som det ska vara vid parallellkoppling.'))],
      'Den totala resistansen är 2 ohm.', 'Räkna ut täljaren och nämnaren var för sig.', 2, enhet='ohm')

    K(FR, 2, p(r'För funktionen \(R\) gäller att \(R(x)=\dfrac{1}{x}+\dfrac{1}{x+1}\).') + p(r'Beräkna \(R(1)\).'),
      [li(r'Sätt in \(x=1\): \(R(1)=\frac{1}{1}+\frac{1}{2}\)', mt(r'R(1)=1+0{,}5=1{,}5')),
       li('Skriv med gemensam nämnare 2', mt(r'\frac{2}{2}+\frac{1}{2}=\frac{3}{2}'))],
      r'\(R(1)=1{,}5\)', 'Räkna ut de två bråken var för sig och addera.', 1.5)

    # ================================================================== nivå 3
    K(FD, 3, p(r'Uttrycket \(\dfrac{x-2}{x^2+bx+9}\), där \(b\gt0\), är inte definierat för exakt ett värde på \(x\).') + p(r'Bestäm \(b\).'),
      [li(r'pq-formeln: \(x=-\frac{b}{2}\pm\sqrt{\frac{b^2}{4}-9}\)', p('Nämnaren ska ha exakt ett nollställe, så rotuttrycket måste vara noll.')),
       li(r'Rotuttrycket är noll: \(\frac{b^2}{4}=9\)', al(r'b^2=36', r'b=6\quad(b\gt0)')),
       li(r'Pröva \(b=6\)', p(r'\(x^2+6x+9=(x+3)^2\) är noll bara för \(x=-3\).'))],
      r'\(b=6\)', 'När har en andragradsekvation exakt en lösning?', 6, formaga=('problemlösning', 'begrepp'))

    K(FR, 3, p(r'I en tank finns 40 liter vatten med 2 kg salt. Man häller i \(x\) liter rent vatten. Salthalten blir då \(c(x)=\dfrac{2}{40+x}\) kg per liter.')
      + p('Hur mycket vatten ska hällas i för att salthalten ska bli 0,025 kg per liter?'),
      [li(r'Ställ upp ekvationen \(\frac{2}{40+x}=0{,}025\)', mt(r'2=0{,}025(40+x)')),
       li(r'Byt plats på nämnaren och \(0{,}025\)', al(r'40+x=\frac{2}{0{,}025}=80', r'x=40')),
       li(r'Pröva \(x=40\)', p(r'\(\frac{2}{80}=0{,}025\). Det stämmer.'))],
      'Man ska hälla i 40 liter.', 'Multiplicera båda leden med nämnaren 40 + x.', 40, enhet='liter', formaga=('modellering', 'procedur'))

    K(FD, 3, p(r'Uttrycket \(\dfrac{x^2-9}{x-3}\) kan förenklas till \(x+3\).') + p(r'För vilket \(x\) har uttrycken olika värden?'),
      [li(r'Konjugatregeln: \(x^2-9=(x+3)(x-3)\)',mt(r'\frac{(x+3)(x-3)}{x-3}=x+3\quad\text{om}\quad x\ne3')),
       li(r'För \(x=3\)', p(r'Det ursprungliga uttrycket är inte definierat, men \(x+3=6\). Uttrycken skiljer sig bara där.'))],
      r'\(x=3\)', 'Förkortningen går bara att göra när faktorn man stryker inte är noll.', 3, formaga=('begrepp', 'resonemang'))

    K(FR, 3, p(r'Lös ekvationen \(\dfrac{x-1}{x+1}=x-1\).'),
      [li(r'Multiplicera båda leden med \(x+1\), där \(x\ne-1\)', mt(r'x-1=(x-1)(x+1)')),
       li('Samla allt i ett led och bryt ut', al(r'(x-1)(x+1)-(x-1)=0', r'(x-1)(x+1-1)=0', r'x(x-1)=0')),
       li('Nollproduktmetoden', p(r'\(x=0\) eller \(x=1\). Båda är tillåtna eftersom \(x\ne-1\).'))],
      r'\(x=0\) eller \(x=1\)', 'Dividera inte med x − 1, för då försvinner en lösning. Bryt ut i stället.', [0, 1], mangd='x',
      formaga=('procedur', 'problemlösning'))

    K(FR, 3, p(r'För en lins gäller \(\dfrac{1}{f}=\dfrac{1}{a}+\dfrac{1}{b}\), där \(f\) är brännvidden, \(a\) avståndet till föremålet och \(b\) avståndet till bilden.')
      + p(r'En lins har brännvidden 10 cm och föremålet står 30 cm från linsen. Hur långt från linsen hamnar bilden?'),
      [li(r'Lös ut \(\frac{1}{b}=\frac{1}{f}-\frac{1}{a}\)', mt(r'\frac{1}{b}=\frac{1}{10}-\frac{1}{30}')),
       li('Gemensam nämnare 30', mt(r'\frac{1}{b}=\frac{3}{30}-\frac{1}{30}=\frac{2}{30}=\frac{1}{15}')),
       li(r'Vänd båda bråken: \(b=15\)', p('Om ett bråk med täljaren 1 är lika med en femtondel, är nämnaren 15.'))],
      'Bilden hamnar 15 cm från linsen.', 'Lös ut 1/b och skriv bråken med gemensam nämnare.', 15, enhet='cm', formaga=('procedur', 'modellering'))

    # ================================================================== nivå 4
    q29 = K(FR, 4, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac{ax+b}{x-2}\). Man vet att \(f(0)=-1\) och \(f(4)=7\).') + p(r'Bestäm \(a\) och \(b\).'),
            [li(r'Sätt in \(x=0\): \(f(0)=\frac{b}{-2}=-1\)', mt(r'b=2')),
             li(r'Sätt in \(x=4\): \(f(4)=\frac{4a+2}{2}=7\)', al(r'4a+2=14', r'a=3')),
             li('Pröva båda villkoren', p(r'\(f(x)=\frac{3x+2}{x-2}\) ger \(f(0)=-1\) och \(f(4)=\frac{14}{2}=7\).'))],
            r'\(a=3\) och \(b=2\).', 'Börja med f(0). Då försvinner a.', [3, 2], formaga=('problemlösning', 'procedur'))
    PF.ordnad(q29, [3, 2], ['a', 'b'])

    K(FR, 4, p(r'Två rör fyller en bassäng. Det första röret fyller den ensamt på 6 timmar. Båda rören tillsammans fyller den på 4 timmar.')
      + p('Hur lång tid tar det för det andra röret ensamt?'),
      [li(r'Andel per timme: \(\frac{1}{6}+\frac{1}{x}=\frac{1}{4}\)', p(r'\(x\) är tiden i timmar för det andra röret.')),
       li(r'Lös ut \(\frac{1}{x}\) med gemensam nämnare 12', al(r'\frac{1}{x}=\frac{1}{4}-\frac{1}{6}=\frac{3}{12}-\frac{2}{12}=\frac{1}{12}', r'x=12'))],
      'Det andra röret behöver 12 timmar.', 'Hur stor del av bassängen fyller varje rör på en timme?', 12, enhet='h', formaga=('modellering', 'problemlösning'))

    q31 = K(FD, 4, p(r'Uttrycket \(\dfrac{x+1}{x^2-2x+k}\) är inte definierat för exakt ett värde på \(x\).') + p(r'Bestäm \(k\) och detta värde på \(x\).'),
            [li(r'pq-formeln: \(x=1\pm\sqrt{1-k}\)', p('Nämnaren har exakt ett nollställe när rotuttrycket är noll.')),
             li(r'\(1-k=0\)', mt(r'k=1\quad\Rightarrow\quad x^2-2x+1=(x-1)^2')),
             li(r'Nämnaren \((x-1)^2\) är noll för ett enda \(x\)', p(r'\((x-1)^2=0\) ger \(x=1\).'))],
            r'\(k=1\) och \(x=1\).', 'När har nämnaren exakt ett nollställe? Använd pq-formeln.', [1, 1], formaga=('problemlösning', 'begrepp'))
    PF.ordnad(q31, [1, 1], ['k', 'x'])

    K(FR, 4, p(r'Ella cyklar 10 km till träningen med farten \(v\) km/h och hem igen med farten \(v+5\) km/h. Hela cyklingen tar 1 timme och 40 minuter.')
      + p('Bestäm farten till träningen.'),
      [li(r'Tid är sträcka delat med fart: \(t=\frac{s}{v}\)', mt(r'\frac{10}{v}+\frac{10}{v+5}=\frac{5}{3}')),
       li(r'Multiplicera med \(3v(v+5)\)', al(r'30(v+5)+30v=5v(v+5)', r'5v^2-35v-150=0', r'v^2-7v-30=0')),
       li(r'pq-formeln med \(p=-7\) och \(q=-30\). Farten kan inte vara negativ', al(r'v=3{,}5\pm\sqrt{12{,}25+30}=3{,}5\pm6{,}5', r'v=10\quad(v=-3\text{ förkastas})'))],
      'Farten till träningen är 10 km/h.', '1 timme och 40 minuter är 5/3 timme. Skriv tiden för varje sträcka med t = s/v.', 10, enhet='km/h',
      formaga=('modellering', 'problemlösning'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:30], q.get('svarEnhet'))
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
