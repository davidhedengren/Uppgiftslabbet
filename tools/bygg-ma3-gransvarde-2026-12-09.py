"""Påfyllnad Ma3c gransvarde (9 december 2026), omgång 32 i den löpande Ma3c-påfyllnaden.

Området hade 62 kort (13/30/12/4/3), och många var av typen (x² − a²)/(x − a). Här läggs 32 handskrivna kort till:
nivå 1 har 12, nivå 2 har 10, nivå 3 har 6 och nivå 4 har 4. Korten tar upp:

- direkt insättning, med fällan när nämnaren inte blir 0;
- gränsvärde och funktionsvärde vid ett hål i grafen;
- ensidiga gränsvärden i formel och graf;
- värdetabell;
- faktorisering i täljare och nämnare;
- h-gränsvärden;
- x → ∞ med rötter och e^x;
- modeller (kaffe, fallskärm, medelkostnad, inlärning, bakterier);
- parametrar ur villkor.

Inga svar upprepar ett befintligt talsvar i området.

  Beräkna gränsvärden 17    Gränsvärden när x växer obegränsat och i modeller 10    Gränsvärden med parameter 5

Kurs 1b och 1c. Alla svar räknas om här. Logg: agent/MA3_GRANSVARDE_2026-12-09.md.

  python tools/bygg-ma3-gransvarde-2026-12-09.py [--skriv]
"""
import importlib.util
import json
import math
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
from a_uppgifter_hjalp import mt, al, p, li, ORA, BLA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 gransvarde 2026-12-09'
OMR = 'gransvarde'
KURS = ['1b', '1c']
FB, FO, FP = 'Beräkna gränsvärden', 'Gränsvärden när x växer obegränsat och i modeller', 'Gränsvärden med parameter'
KGB = 'Svara i bråkform eller decimalform.'


def ordnad(q, ratt, etiketter):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt), tolerans=[1e-9] * len(ratt),
             svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    return q


def ring(P, x, y, color=BLA):
    P.ut.append(f'<circle cx="{P.X(x):.1f}" cy="{P.Y(y):.1f}" r="5" fill="#ffffff" stroke="{color}" stroke-width="2.2"/>')


def tabell(xs, ys):
    c = 'text-align:center'
    huvud = ''.join(f'<th scope="col" style="{c}">{x}</th>' for x in xs)
    rad = ''.join(f'<td style="{c};white-space:nowrap">{y}</td>' for y in ys)
    return (f'<table class="data" style="width:100%;max-width:460px"><thead><tr><th scope="col" style="{c}">\\(x\\)</th>{huvud}</tr>'
            f'</thead><tbody><tr><td style="{c};white-space:nowrap">\\(f(x)\\)</td>{rad}</tr></tbody></table>')


def lim(f, a, h=1e-6):
    return (f(a - h) + f(a + h)) / 2


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 1, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    def DU(fam, intro, delar, led, formaga=('procedur',), kurs=None):
        """Mängdträning med deluppgifter (spelDelning: deluppgifter), stigande svårighet a → c."""
        q = H.bygg('x', 1, OMR, fam, intro, delar, formaga, False, False, led, {}, kurs=kurs or KURS)
        q.pop('id')
        hog = max(d['tn'] for d in delar)
        if all(d['poang'][1] == 0 and d['poang'][2] == 0 for d in delar):
            q['niva'] = 'E'
        q.update(arbetsinsats=2 if hog <= 2 else 3, tillagd=TILLAGD)
        U.append(q)
        return q

    def D(fraga, steg, svar, led, ratt, tn, **kw):
        return H.del_(fraga, steg, svar, led, ratt, 'E' if tn <= 2 else 'C', tn, (1, 0, 0) if tn <= 2 else (0, 1, 0), **kw)

    # ================================================================== nivå 1
    DU(FB, p('Beräkna gränsvärdena.'),
       [D(r'\(\displaystyle\lim_{x\to3}\,(2x^2-5)\)',
          [li(r'Polynomet är definierat för alla \(x\): sätt in \(x=3\)', mt(r'2\cdot3^2-5=18-5=13'))],
          '13', 'Polynom kan du sätta in direkt.', 13, 1),
        D(r'\(\displaystyle\lim_{x\to-1}\,(x^3+2x)\)',
          [li(r'Polynomet är definierat för alla \(x\): sätt in \(x=-1\)', mt(r'(-1)^3+2\cdot(-1)=-1-2=-3'))],
          '−3', 'Sätt in x = −1. Var noga med tecknen i (−1)³.', -3, 1),
        D(r'\(\displaystyle\lim_{x\to0}\frac{x-4}{x+2}\)',
          [li(r'Nämnaren där \(x=0\) är \(0+2=2\ne0\)', p('Uttrycket är definierat i punkten, så du kan sätta in direkt.')),
           li(r'Sätt in \(x=0\)', mt(r'\frac{0-4}{0+2}=-2'))],
          '−2', 'Blir nämnaren 0 när x = 0? Om inte kan du sätta in direkt.', -2, 1)],
       'Sätt in x-värdet direkt när uttrycket är definierat där.')

    K(FO, 1, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\left(\frac{12}{x}-8\right)\).'),
      [li(r'När \(x\) växer obegränsat går \(\frac{12}{x}\to0\)', p('Tolv delat med ett allt större tal blir allt mindre.')),
       li('Termen 12/x försvinner och −8 blir kvar', mt(r'\lim_{x\to\infty}\left(\frac{12}{x}-8\right)=0-8=-8'))],
      r'\(-8\)', 'Vad händer med 12/x när x blir mycket stort?', -8)

    r3 = r'\(\displaystyle\lim_{x\to\infty}\frac{5}{x}\)'
    K(FB, 1, p('Vilket av gränsvärdena är lika med 0?'),
      [li(r'\(\frac5x\to0\) när \(x\to\infty\)', p('Fem delat med ett allt större tal närmar sig 0.')),
       li('De andra gränsvärdena', al(r'\lim_{x\to0}(x+5)=5', r'\lim_{x\to\infty}\left(5+\tfrac1x\right)=5', r'\lim_{x\to5}\tfrac x5=1'))],
      r3, 'Bestäm varje gränsvärde för sig. Sätt in direkt eller tänk på vad som händer när x blir mycket stort.', r3, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(\displaystyle\lim_{x\to0}\,(x+5)\)', r'Sätt in \(x=0\): \(0+5=5\), inte 0.'),
           (r3, None),
           (r'\(\displaystyle\lim_{x\to\infty}\left(5+\frac1x\right)\)', r'\(\frac1x\to0\), men 5 står kvar. Gränsvärdet är 5.'),
           (r'\(\displaystyle\lim_{x\to5}\frac{x}{5}\)', r'Sätt in \(x=5\): \(\frac55=1\), inte 0.')])

    P = H.Plot(-3, 2, -7, 1, 320, 300, 40, 18, 18, 40)
    P.axlar(range(-3, 3), range(-7, 2), 'x', 'y')
    P.kurva(lambda x: x - 4, -3, 2, BLA)
    ring(P, -1, -5)
    P.punkt(-1, -2, '', color=BLA)
    P.text(0.2, -6.4, 'y = f(x)', BLA, 14, 'start', True)
    DU(FB, p(r'Figuren visar grafen till funktionen \(f\). Den ofyllda ringen hör inte till grafen, men den fyllda punkten gör det.')
       + P.svg('En rät linje genom (0, −4) med lutningen 1. I x = −1 finns ett hål i (−1, −5), och den fyllda punkten (−1, −2) hör till grafen'),
       [D(r'Ange \(f(-1)\).',
          [li(r'Funktionsvärdet \(f(-1)\) är den fyllda punkten där \(x=-1\)', p(r'Den ligger i \((-1,\,-2)\), så \(f(-1)=-2\).'))],
          r'\(f(-1)=-2\)', 'Vilken punkt hör till grafen där x = −1, ringen eller den fyllda punkten?', -2, 1),
        D(r'Bestäm \(\displaystyle\lim_{x\to-1}f(x)\).',
          [li(r'\(\lim_{x\to-1}f(x)\) är det \(y\)-värde grafen närmar sig när \(x\to-1\)',
              p(r'Från båda hållen närmar sig linjen ringen i \((-1,\,-5)\). Den fyllda punkten påverkar inte gränsvärdet.'))],
          r'\(\displaystyle\lim_{x\to-1}f(x)=-5\)', 'Följ linjen mot x = −1 från båda hållen. Vart är grafen på väg?', -5, 1)],
       'Gränsvärdet handlar om vad grafen närmar sig, inte om vilket värde funktionen har just i punkten.', formaga=('begrepp',))

    K(FB, 1, p(r'I tabellen visas värden på funktionen \(f\) för några \(x\) nära 1.')
      + tabell(['0,9', '0,99', '0,999', '1,001', '1,01', '1,1'], ['8,13', '8,910', '8,991', '9,009', '9,090', '9,93'])
      + p(r'Bestäm med hjälp av tabellen \(\displaystyle\lim_{x\to1}f(x)\).'),
      [li(r'Läs av \(f(x)\) när \(x\) kommer allt närmare 1 från vänster', p('8,13 → 8,910 → 8,991: värdena närmar sig 9 underifrån.')),
       li(r'Och från höger', p(r'9,93 → 9,090 → 9,009: värdena närmar sig 9 ovanifrån. Därför är \(\lim_{x\to1}f(x)=9\).'))],
      r'\(\displaystyle\lim_{x\to1}f(x)=9\)', 'Titta på kolumnerna närmast 1, från vänster och från höger. Vilket tal närmar de sig?', 9,
      formaga=('begrepp',))

    K(FO, 1, p(r'Enligt en modell är temperaturen hos en kopp kaffe som svalnar \(T(t)=21+70e^{-0{,}05t}\) °C, där \(t\) är tiden '
               r'i minuter.') + p(r'Beräkna \(\displaystyle\lim_{t\to\infty}T(t)\) och tolka svaret.'),
      [li(r'\(e^{-0{,}05t}\to0\) när \(t\to\infty\)', p(r'Exponenten blir allt mer negativ, och \(e\) upphöjt till ett stort negativt tal är nära 0.')),
       li('Termen med e försvinner och 21 blir kvar', mt(r'\lim_{t\to\infty}T(t)=21+70\cdot0=21')),
       li('Gränsvärdet 21 °C är rummets temperatur', p('Kaffet svalnar mot rumstemperaturen men blir aldrig kallare än den.'))],
      r'21 °C', r'Vad händer med \(e^{-0{,}05t}\) när t blir mycket stort?', 21, enhet='°C', formaga=('begrepp', 'procedur'))

    DU(FB, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-4\) för \(x\lt3\) och \(f(x)=x+1\) för \(x\ge3\).'),
       [D(r'Bestäm vänstergränsvärdet \(\displaystyle\lim_{x\to3^-}f(x)\).',
          [li(r'Från vänster är \(x\lt3\), så \(f(x)=x^2-4\) gäller', mt(r'\lim_{x\to3^-}(x^2-4)=3^2-4=5'))],
          '5', 'Vänster betyder x mindre än 3. Vilken formel gäller där?', 5, 1),
        D(r'Bestäm högergränsvärdet \(\displaystyle\lim_{x\to3^+}f(x)\).',
          [li(r'Från höger är \(x\gt3\), så \(f(x)=x+1\) gäller', mt(r'\lim_{x\to3^+}(x+1)=3+1=4'))],
          '4', 'Höger betyder x större än 3. Vilken formel gäller där?', 4, 1)],
       'Välj formel efter vilken sida du närmar dig 3 från.')

    r8 = r'Det ger \(\frac00\), som inte är ett tal'
    K(FB, 1, p(r'Varför kan man inte bestämma \(\displaystyle\lim_{x\to2}\frac{x^2-4}{x-2}\) genom att sätta in \(x=2\) direkt?'),
      [li(r'Sätt in \(x=2\)', mt(r'\frac{2^2-4}{2-2}=\frac00')),
       li(r'\(\frac00\) säger ingenting om gränsvärdet', p('Man förkortar i stället först och sätter in efteråt.'))],
      r8 + '.', 'Sätt in x = 2 i både täljaren och nämnaren. Vad får du?', r8, fmt='text', formaga=('begrepp',),
      alt=[('Täljaren blir negativ', r'Täljaren blir \(2^2-4=0\), inte negativ.'),
           ('Gränsvärdet finns inte', r'Gränsvärdet finns. Efter förkortning blir det \(2+2=4\).'),
           (r8, None),
           (r'Uttrycket är inte definierat för \(x\gt2\)', r'Uttrycket är definierat för alla \(x\ne2\).')])

    K(FO, 1, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\frac{2-11x}{x}\).'),
      [li('Dela upp bråket term för term', mt(r'\frac{2-11x}{x}=\frac2x-11')),
       li(r'\(\frac2x\to0\) när \(x\to\infty\)', mt(r'\lim_{x\to\infty}\left(\frac2x-11\right)=-11'))],
      r'\(-11\)', 'Dela varje term i täljaren med x.', -11)

    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to-3}\frac{x^2-1}{x+1}\).'),
      [li(r'Nämnaren där \(x=-3\): \(-3+1=-2\ne0\)', p('Uttrycket är definierat i punkten, så man kan sätta in direkt.')),
       li(r'Sätt in \(x=-3\) i täljare och nämnare', mt(r'\frac{(-3)^2-1}{-3+1}=\frac{8}{-2}=-4'))],
      r'\(-4\)', 'Kontrollera först om nämnaren blir 0 när x = −3. Behöver du förkorta?', -4)

    P = H.Plot(0, 30, 0, 60, 380, 280, 46, 18, 18, 40)
    P.axlar(range(0, 31, 5), range(0, 61, 10), 't', 'v')
    P.streck(0, 55, 30, 55)
    P.kurva(lambda t: 55 * (1 - math.exp(-0.2 * t)), 0, 30, ORA)
    K(FO, 1, p(r'Enligt en modell är farten hos en fallskärmshoppare \(v(t)=55\left(1-e^{-0{,}2t}\right)\) m/s, där \(t\) är tiden '
               r'i sekunder efter hoppet. Skärmen har ännu inte vecklats ut. Figuren visar grafen till \(v\).')
      + P.svg('Farten ökar snabbt från 0 och planar sedan ut mot en streckad nivå strax under 60 m/s')
      + p(r'Beräkna \(\displaystyle\lim_{t\to\infty}v(t)\).'),
      [li(r'\(e^{-0{,}2t}\to0\) när \(t\to\infty\)', mt(r'\lim_{t\to\infty}55\left(1-e^{-0{,}2t}\right)=55\cdot(1-0)=55')),
       li('Farten planar ut vid 55 m/s', p('Det är den streckade nivån i figuren. Luftmotståndet hindrar farten från att öka mer.'))],
      '55 m/s', r'Vad händer med \(e^{-0{,}2t}\) när t blir mycket stort?', 55, enhet='m/s', formaga=('begrepp', 'procedur'))

    K(FP, 1, p(r'Bestäm \(a\) så att \(\displaystyle\lim_{x\to2}\,(ax+3)=0\).'),
      [li(r'Polynomet är kontinuerligt: sätt in \(x=2\)', mt(r'\lim_{x\to2}(ax+3)=2a+3')),
       li('Lös ekvationen \\(2a+3=0\\)', al('2a=-3', r'a=-1{,}5'))],
      r'\(a=-1{,}5\)', 'Sätt in x = 2 och sätt uttrycket lika med 0.', -1.5, kg=KGB)

    # ================================================================== nivå 2
    K(FB, 2, p(r'Bestäm \(\displaystyle\lim_{x\to-4}\frac{x^2+x-12}{x+4}\).'),
      [li(r'Insättning ger \(\frac00\). Faktorisera täljaren: nollställena är \(-4\) och \(3\)', mt(r'x^2+x-12=(x+4)(x-3)')),
       li(r'Förkorta med \(x+4\) och sätt in \(x=-4\)', mt(r'\lim_{x\to-4}(x-3)=-4-3=-7'))],
      r'\(-7\)', 'Täljaren blir 0 när x = −4, så x + 4 är en faktor i den.', -7)

    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to0}\frac{4x^2-9x}{x}\).'),
      [li(r'Bryt ut \(x\) i täljaren: \(4x^2-9x=x(4x-9)\)', mt(r'\frac{x(4x-9)}{x}=4x-9\quad(x\ne0)')),
       li(r'Sätt in \(x=0\)', mt(r'\lim_{x\to0}(4x-9)=-9'))],
      r'\(-9\)', 'Båda termerna i täljaren innehåller x. Bryt ut x och förkorta.', -9)

    fakt = li(r'Faktorisera täljaren: nollställena är \(1\) och \(-3\)', mt(r'x^2+2x-3=(x-1)(x+3)'))
    DU(FB, p('Beräkna gränsvärdena.'),
       [D(r'\(\displaystyle\lim_{x\to1}\frac{x^2+2x-3}{x-1}\)',
          [fakt, li(r'Förkorta med \(x-1\) och sätt in \(x=1\)', mt(r'\lim_{x\to1}(x+3)=1+3=4'))],
          '4', 'Insättning ger 0/0. Täljaren blir 0 när x = 1, så x − 1 är en faktor.', 4, 2),
        D(r'\(\displaystyle\lim_{x\to-3}\frac{x^2+2x-3}{x+3}\)',
          [fakt, li(r'Förkorta med \(x+3\) och sätt in \(x=-3\)', mt(r'\lim_{x\to-3}(x-1)=-3-1=-4'))],
          '−4', 'Täljaren blir 0 när x = −3. Faktorisera den och förkorta med x + 3.', -4, 2)],
       'Faktorisera täljaren en gång och förkorta med olika faktorer.')

    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to2}\frac{3x-6}{x^2-4}\).'),
      [li(r'Faktorisera: \(3x-6=3(x-2)\) och konjugatregeln \(x^2-4=(x+2)(x-2)\)', mt(r'\frac{3(x-2)}{(x+2)(x-2)}=\frac{3}{x+2}\quad(x\ne2)')),
       li(r'Sätt in \(x=2\)', mt(r'\frac{3}{2+2}=\frac34'))],
      r'\(\frac34\)', 'Faktorisera både täljaren och nämnaren. Vilken faktor finns i båda?', 0.75, kg=KGB)

    K(FO, 2, p(r'Vilket värde närmar sig \(\dfrac{10x+1}{4x-3}\) när \(x\) växer obegränsat?'),
      [li(r'Dela täljare och nämnare med \(x\)', mt(r'\frac{10x+1}{4x-3}=\frac{10+\frac1x}{4-\frac3x}')),
       li(r'\(\frac1x\to0\) och \(\frac3x\to0\)', mt(r'\lim_{x\to\infty}\frac{10+\frac1x}{4-\frac3x}=\frac{10}{4}=2{,}5'))],
      r'\(2{,}5\)', 'Dela varje term med x. Vilka termer går mot 0?', 2.5, kg=KGB)

    K(FO, 2, p(r'Ett företag har fasta kostnader på 3000 kr och tillverkar muggar för 35 kr styck. Medelkostnaden per mugg är '
               r'\(K(x)=\dfrac{3000+35x}{x}\) kronor, där \(x\) är antalet tillverkade muggar.')
      + p(r'Beräkna \(\displaystyle\lim_{x\to\infty}K(x)\).'),
      [li(r'Dela upp bråket i två termer', mt(r'K(x)=\frac{3000}{x}+\frac{35x}{x}=\frac{3000}{x}+35')),
       li(r'\(\frac{3000}{x}\to0\) när \(x\to\infty\)', mt(r'\lim_{x\to\infty}K(x)=35')),
       li('De fasta kostnaderna sprids ut på allt fler muggar', p('Medelkostnaden närmar sig tillverkningskostnaden 35 kr per mugg.'))],
      '35 kr', 'Dela upp bråket i två termer. Vad händer med de fasta kostnaderna per mugg?', 35, enhet='kr',
      formaga=('begrepp', 'procedur'))

    K(FO, 2, p(r'Emma tränar på att skriva maskin. Enligt en modell skriver hon \(A(t)=\dfrac{90t}{t+3}\) procent av orden rätt, '
               r'där \(t\) är antalet timmar hon har tränat.')
      + p(r'Bestäm \(\displaystyle\lim_{t\to\infty}A(t)\) och tolka svaret.'),
      [li(r'Dela täljare och nämnare med \(t\)', mt(r'A(t)=\frac{90}{1+\frac3t}')),
       li(r'\(\frac3t\to0\) när \(t\to\infty\)', mt(r'\lim_{t\to\infty}A(t)=\frac{90}{1}=90')),
       li('Andelen rätt planar ut vid 90 %', p('Emma närmar sig 90 % rätt men når enligt modellen aldrig riktigt dit, hur länge hon än tränar.'))],
      '90 %', 'Dela med t i både täljaren och nämnaren.', 90, enhet='%', formaga=('begrepp', 'procedur'))

    K(FP, 2, p(r'Bestäm \(k\) så att gränsvärdet \(\displaystyle\lim_{x\to3}\frac{x^2+kx+6}{x-3}\) blir ändligt.'),
      [li(r'Nämnaren blir 0 där \(x=3\). Då måste täljaren också bli 0', al('9+3k+6=0', '3k=-15', 'k=-5')),
       li(r'Kontroll: med \(k=-5\) går täljaren att faktorisera och förkorta', mt(r'\frac{x^2-5x+6}{x-3}=\frac{(x-2)(x-3)}{x-3}=x-2\to1'))],
      r'\(k=-5\)', 'Om nämnaren går mot 0 måste täljaren också göra det. Sätt in x = 3 i täljaren.', -5,
      formaga=('procedur', 'begrepp'))

    r29 = 'Nej, gränsvärdena från vänster och höger är olika'
    K(FB, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x+1\) för \(x\lt2\) och \(f(x)=x^2\) för \(x\ge2\).')
      + p(r'Finns \(\displaystyle\lim_{x\to2}f(x)\)?'),
      [li(r'Vänstergränsvärdet: \(\lim_{x\to2^-}(x+1)\)', mt('2+1=3')),
       li(r'Högergränsvärdet: \(\lim_{x\to2^+}x^2\)', mt('2^2=4')),
       li('Olika värden från de två sidorna', p(r'Därför finns inte \(\lim_{x\to2}f(x)\).'))],
      r29 + '.', 'Bestäm vad f(x) närmar sig från vänster och från höger var för sig.', r29, fmt='text', formaga=('begrepp',),
      alt=[('Ja, gränsvärdet är 3', r'Från höger gäller \(x^2\), som närmar sig 4.'),
           (r29, None),
           ('Ja, gränsvärdet är 4', r'Från vänster gäller \(x+1\), som närmar sig 3.'),
           ('Ja, gränsvärdet är 3,5', 'Gränsvärdet är inget medelvärde. Det finns bara om båda sidor ger samma tal.')])

    P = H.Plot(-2, 3, -5, 3, 320, 320, 40, 18, 18, 40)
    P.axlar(range(-2, 4), range(-5, 4), 'x', 'y')
    P.kurva(lambda x: x + 1, -2, 0.999, BLA)
    P.kurva(lambda x: -2 * x + 1, 1, 3, BLA)
    ring(P, 1, 2)
    P.punkt(1, -1, '', color=BLA)
    P.text(-1.9, 2.4, 'y = f(x)', BLA, 14, 'start', True)
    DU(FB, p(r'Figuren visar grafen till funktionen \(f\). Den ofyllda ringen hör inte till grafen, men den fyllda punkten gör det.')
       + P.svg('Till vänster om x = 1 en stigande rät linje som slutar i en ofylld ring i (1, 2). Från den fyllda punkten (1, −1) går en '
               'fallande rät linje åt höger'),
       [D(r'Bestäm \(\displaystyle\lim_{x\to1^-}f(x)\) med hjälp av grafen.',
          [li(r'Från vänster följer grafen den stigande linjen mot ringen \((1,\,2)\)', mt(r'\lim_{x\to1^-}f(x)=2'))],
          r'\(\displaystyle\lim_{x\to1^-}f(x)=2\)', 'Följ grafen mot x = 1 från vänster. Vilket y-värde närmar du dig?', 2, 2),
        D(r'Bestäm \(\displaystyle\lim_{x\to1^+}f(x)\) med hjälp av grafen.',
          [li(r'Från höger följer grafen den fallande linjen mot punkten \((1,\,-1)\)', mt(r'\lim_{x\to1^+}f(x)=-1')),
           li(r'Olika värden från vänster och höger, så \(\lim_{x\to1}f(x)\) finns inte', p('Grafen gör ett hopp där x = 1.'))],
          r'\(\displaystyle\lim_{x\to1^+}f(x)=-1\)', 'Följ grafen mot x = 1 från höger. Vilket y-värde närmar du dig?', -1, 2)],
       'Följ grafen mot x = 1 från vänster respektive höger.', formaga=('begrepp',))

    # ================================================================== nivå 3
    K(FB, 3, p(r'Bestäm \(\displaystyle\lim_{x\to1}\frac{x^3-x^2}{x^2+x-2}\).'),
      [li(r'Insättning ger \(\frac00\). Bryt ut \(x^2\) i täljaren och faktorisera nämnaren',
          mt(r'\frac{x^2(x-1)}{(x-1)(x+2)}=\frac{x^2}{x+2}\quad(x\ne1)')),
       li(r'Sätt in \(x=1\)', mt(r'\frac{1^2}{1+2}=\frac13'))],
      r'\(\frac13\)', 'Både täljaren och nämnaren blir 0 när x = 1. Leta efter faktorn x − 1 i båda.', 1 / 3, kg=KGB)

    K(FB, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-7x\).') + p(r'Bestäm \(\displaystyle\lim_{h\to0}\frac{f(2+h)-f(2)}{h}\).'),
      [li(r'Beräkna \(f(2+h)\) och \(f(2)\)', al(r'f(2+h)=(2+h)^2-7(2+h)', r'=4+4h+h^2-14-7h', r'=h^2-3h-10', r'f(2)=4-14=-10')),
       li(r'Konstanterna tar ut varandra. Förkorta med \(h\)', mt(r'\frac{h^2-3h-10-(-10)}{h}=\frac{h^2-3h}{h}=h-3')),
       li(r'Låt \(h\to0\)', mt(r'\lim_{h\to0}(h-3)=-3'))],
      r'\(-3\)', 'Utveckla f(2 + h), subtrahera f(2) och förkorta med h.', -3)

    K(FO, 3, p(r'Bestäm \(\displaystyle\lim_{x\to\infty}\frac{\sqrt{4x^2+5}}{3x}\).'),
      [li(r'Skriv \(3x=3\sqrt{x^2}\) för \(x\gt0\) och dela under roten', mt(r'\frac{\sqrt{4x^2+5}}{3\sqrt{x^2}}=\frac{\sqrt{4+\frac{5}{x^2}}}{3}')),
       li(r'\(\frac{5}{x^2}\to0\) när \(x\to\infty\)', mt(r'\lim_{x\to\infty}\frac{\sqrt{4+\frac5{x^2}}}{3}=\frac{\sqrt4}{3}=\frac23'))],
      r'\(\frac23\)', 'Bryt ut x² under roten. Då blir roten nära 2x för stora x.', 2 / 3, kg=KGB)

    K(FP, 3, p(r'Bestäm \(a\) så att \(\displaystyle\lim_{x\to\infty}\frac{ax^2+1}{4x^2-x}=5\).'),
      [li(r'Dela täljare och nämnare med \(x^2\)', mt(r'\frac{a+\frac1{x^2}}{4-\frac1x}\to\frac a4')),
       li(r'Gränsvärdet ska vara 5: \(\frac a4=5\)', mt('a=20'))],
      r'\(a=20\)', 'Bestäm gränsvärdet uttryckt i a först. Dela med den högsta potensen av x.', 20)

    K(FB, 3, p(r'Beräkna \(\displaystyle\lim_{x\to16}\frac{\sqrt x-4}{x-16}\).'),
      [li(r'Konjugatregeln: \(x-16=(\sqrt x-4)(\sqrt x+4)\)', mt(r'\frac{\sqrt x-4}{(\sqrt x-4)(\sqrt x+4)}=\frac1{\sqrt x+4}\quad(x\ne16)')),
       li(r'Sätt in \(x=16\)', mt(r'\frac1{\sqrt{16}+4}=\frac18'))],
      r'\(\frac18\)', 'Skriv x − 16 som en skillnad mellan två kvadrater, med √x som den ena basen.', 0.125, kg=KGB)

    K(FP, 3, p(r'Bestäm \(k\) så att \(\displaystyle\lim_{x\to\infty}\frac{kx+3}{2x-1}=\lim_{x\to1}\frac{x^2+6x-7}{x-1}\).'),
      [li(r'Högerledet: faktorisera \(x^2+6x-7=(x-1)(x+7)\)', mt(r'\lim_{x\to1}(x+7)=8')),
       li(r'Vänsterledet: dela med \(x\)', mt(r'\lim_{x\to\infty}\frac{k+\frac3x}{2-\frac1x}=\frac k2')),
       li(r'Sätt \(\frac k2=8\)', mt('k=16'))],
      r'\(k=16\)', 'Bestäm de två gränsvärdena var för sig. Det vänstra beror på k.', 16, formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 4
    K(FP, 4, p(r'Gränsvärdet \(\displaystyle\lim_{x\to2}\frac{x^3+ax-4}{x-2}\) är ändligt.')
      + p(r'Bestäm \(a\) och gränsvärdet.'),
      [li(r'Täljaren måste bli 0 där \(x=2\)', al('8+2a-4=0', 'a=-2')),
       li(r'Polynomdivision: \(x^3-2x-4\) delat med \(x-2\)', mt(r'x^3-2x-4=(x-2)(x^2+2x+2)')),
       li(r'Förkorta och sätt in \(x=2\)', mt(r'\lim_{x\to2}(x^2+2x+2)=4+4+2=10'))],
      r'\(a=-2\) och gränsvärdet är 10', 'Nämnaren går mot 0. Vad måste då gälla för täljaren när x = 2?', [-2, 10],
      formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [-2, 10], ['a', 'gränsvärdet'])

    K(FO, 4, p(r'Enligt en modell är antalet bakterier i en odling \(N(t)=\dfrac{a}{1+9e^{-0{,}4t}}\), där \(t\) är tiden i timmar. '
               r'Från början finns det 300 bakterier.') + p(r'Beräkna \(\displaystyle\lim_{t\to\infty}N(t)\).'),
      [li(r'Startvärdet: \(N(0)=\frac{a}{1+9}=300\)', mt('a=3000')),
       li(r'\(e^{-0{,}4t}\to0\) när \(t\to\infty\)', mt(r'\lim_{t\to\infty}\frac{3000}{1+9e^{-0{,}4t}}=\frac{3000}{1}=3000')),
       li('Antalet bakterier planar ut vid 3000', p('Odlingen kan enligt modellen som mest innehålla 3000 bakterier.'))],
      '3000 bakterier', 'Bestäm först a med hjälp av startvärdet. Vad händer sedan med nämnaren när t blir mycket stort?', 3000,
      formaga=('problemlösning', 'procedur'))

    K(FB, 4, p(r'Beräkna \(\displaystyle\lim_{x\to0}\frac{(3+x)^3-27}{x}\).'),
      [li(r'Utveckla \((3+x)^3=(3+x)^2(3+x)\)', mt(r'(9+6x+x^2)(3+x)=27+27x+9x^2+x^3')),
       li(r'Förenkla och förkorta med \(x\)', mt(r'\frac{27x+9x^2+x^3}{x}=27+9x+x^2\quad(x\ne0)')),
       li(r'Sätt in \(x=0\)', mt(r'\lim_{x\to0}(27+9x+x^2)=27'))],
      r'27', 'Utveckla (3 + x)³ steg för steg. Konstanttermen 27 tar ut −27.', 27, formaga=('procedur', 'problemlösning'))

    K(FO, 4, p(r'Bestäm \(\displaystyle\lim_{x\to\infty}\frac{7e^{x}+4}{2e^{x}+e^{-x}}\).'),
      [li(r'Dela täljare och nämnare med \(e^x\)', mt(r'\frac{7+4e^{-x}}{2+e^{-2x}}')),
       li(r'\(e^{-x}\to0\) och \(e^{-2x}\to0\) när \(x\to\infty\)', mt(r'\lim_{x\to\infty}\frac{7+4e^{-x}}{2+e^{-2x}}=\frac72=3{,}5'))],
      r'\(3{,}5\)', 'Dela med den term som växer snabbast. Vilka termer går då mot 0?', 3.5, kg=KGB,
      formaga=('problemlösning', 'procedur'))

    # ---------------------------------------------------------------- kontroller
    big = 1e7
    assert [2 * 9 - 5, -1 - 2, -4 / 2] == [13, -3, -2] and abs(12 / big - 8 + 8) < 1e-5
    assert abs(lim(lambda x: x - 4, -1) + 5) < 1e-9 and abs(lim(lambda x: 3 * (x * x + x + 1), 1) - 9) < 1e-9
    assert [round(3 * (x * x + x + 1), 3) for x in (0.9, 0.99, 0.999, 1.001, 1.01, 1.1)] == [8.13, 8.91, 8.991, 9.009, 9.09, 9.93]
    assert abs(21 + 70 * math.exp(-0.05 * 1e4) - 21) < 1e-9 and (2 - 11 * big) / big + 11 < 1e-5 and (9 - 1) / (-3 + 1) == -4
    assert abs(55 * (1 - math.exp(-0.2 * 1e3)) - 55) < 1e-9 and 2 * -1.5 + 3 == 0
    assert abs(lim(lambda x: (x * x + x - 12) / (x + 4), -4) + 7) < 1e-6 and abs(lim(lambda x: (4 * x * x - 9 * x) / x, 0) + 9) < 1e-6
    g = lambda x: x * x + 2 * x - 3  # noqa: E731
    assert abs(lim(lambda x: g(x) / (x - 1), 1) - 4) < 1e-6 and abs(lim(lambda x: g(x) / (x + 3), -3) + 4) < 1e-6
    assert abs(lim(lambda x: (3 * x - 6) / (x * x - 4), 2) - 0.75) < 1e-6
    assert abs((10 * big + 1) / (4 * big - 3) - 2.5) < 1e-6 and abs((3000 + 35 * big) / big - 35) < 1e-3
    assert abs(90 * big / (big + 3) - 90) < 1e-4 and 9 + 3 * -5 + 6 == 0 and abs(lim(lambda x: (x * x - 5 * x + 6) / (x - 3), 3) - 1) < 1e-6
    assert abs(lim(lambda x: (x ** 3 - x * x) / (x * x + x - 2), 1) - 1 / 3) < 1e-6
    f = lambda x: x * x - 7 * x  # noqa: E731
    assert abs((f(2 + 1e-7) - f(2)) / 1e-7 + 3) < 1e-5
    assert abs(math.sqrt(4 * big ** 2 + 5) / (3 * big) - 2 / 3) < 1e-9 and abs((20 * big ** 2 + 1) / (4 * big ** 2 - big) - 5) < 1e-5
    assert abs(lim(lambda x: (math.sqrt(x) - 4) / (x - 16), 16) - 0.125) < 1e-6
    assert abs(lim(lambda x: (x * x + 6 * x - 7) / (x - 1), 1) - 8) < 1e-6 and abs((16 * big + 3) / (2 * big - 1) - 8) < 1e-5
    assert 8 + 2 * -2 - 4 == 0 and abs(lim(lambda x: (x ** 3 - 2 * x - 4) / (x - 2), 2) - 10) < 1e-5
    assert 3000 / (1 + 9) == 300 and abs(lim(lambda x: ((3 + x) ** 3 - 27) / x, 0) - 27) < 1e-5
    x = 30.0
    assert abs((7 * math.exp(x) + 4) / (2 * math.exp(x) + math.exp(-x)) - 3.5) < 1e-9
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FB, FO, FP} <= fam, fam
    gamla = {json.dumps(q['rättSvar']) for q in bank if q.get('omr') == OMR and q.get('svarstyp') != 'alternativ'}
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        if q['svarstyp'] != 'alternativ':
            assert json.dumps(q['rättSvar']) not in gamla, (q['id'], q['rättSvar'])
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:12], q['svarstyp'], str(q['rättSvar'])[:30])
    svar = [json.dumps(q['rättSvar']) for q in nya if q['svarstyp'] != 'alternativ']
    assert len(svar) == len(set(svar)), 'dubblettsvar bland de nya'
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
