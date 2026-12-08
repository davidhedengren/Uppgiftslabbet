"""Påfyllnad Ma3c derivata_potens (8 december 2026), omgång 28 i den löpande Ma3c-påfyllnaden.

Området hade 78 kort men bara 2 på nivå 1, och nivå 2 var till stor del ”Derivera …” med polynom som också tränas i
derivata_polynom. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): skriva rötter och
bråk som potenser, derivera x⁻², 8/x och kubikrot, avläsa tangentens lutning i en figur, välja funktion till en given
derivata, bestämma exponenten ur derivatan, sträcka med kvadratrot, x där derivatan är 0, x där lutningen är −4,
tangentens ekvation, punkt med given lutning, kostnad per enhet, parametrar, tangentens skärning med y-axeln,
f′(4) = f(4), låda med minsta area, maximum för a√x + bx, kortaste avstånd till y = 1/x och minimivärde med parameter.

  Negativa exponenter 13    Rötter och bråkexponenter 12    Potensderivata – samband och parametrar 7

Kurs 1b och 1c. Alla svar räknas om här.
Logg: agent/MA3_DERIVATA_POTENS_2026-12-08.md.

  python tools/bygg-ma3-derivata-potens-2026-12-08.py [--skriv]
"""
import importlib.util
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
from a_uppgifter_hjalp import mt, al, p, li, ORA, BLA, ROD  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 derivata_potens 2026-12-08'
OMR = 'derivata_potens'
KURS = ['1b', '1c']
FN, FR, FS = 'Negativa exponenter', 'Rötter och bråkexponenter', 'Potensderivata – samband och parametrar'
PR = r'Potensregeln: \(D(x^n)=nx^{n-1}\)'
UTR = 'Skriv derivatan, till exempel 3x^2-2/x^2.'


def utr(q, svar, kg=UTR):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='uttryck', kgInstruktion=kg)
    return q


def ordnad(q, ratt, etiketter):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt), tolerans=[1e-9] * len(ratt),
             svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    return q


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 2, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    r1 = r'\(x^{-3}\)'
    K(FN, 1, p(r'Vilken potens är lika med \(\dfrac{1}{x^3}\)?'),
      [li(r'Negativ exponent: \(x^{-n}=\dfrac{1}{x^n}\)', mt(r'\frac{1}{x^3}=x^{-3}'))],
      r1, 'Ett tal i nämnaren kan flyttas upp om exponenten byter tecken.', r1, fmt='text', formaga=('begrepp',),
      alt=[(r'\(x^{3}\)', r'\(x^3\) är inte en kvot. Den står i täljaren.'),
           (r'\(x^{1/3}\)', r'\(x^{1/3}\) är kubikroten ur \(x\), inte ett bråk.'),
           (r1, None),
           (r'\(-3x\)', r'Exponenten är inte en faktor. \(-3x\) är tre gånger \(-x\).')])

    r2 = r'\(x^{1/3}\)'
    K(FR, 1, p(r'Vilken potens är lika med \(\sqrt[3]{x}\)?'),
      [li(r'Rot som potens: \(\sqrt[n]{x}=x^{1/n}\)', mt(r'\sqrt[3]{x}=x^{1/3}'))],
      r2, r'Tänk på att \(\sqrt{x}=x^{1/2}\). Vad blir det för en tredjeroten?', r2, fmt='text', formaga=('begrepp',),
      alt=[(r'\(x^{3}\)', r'\(x^3\) är \(x\cdot x\cdot x\), inte en rot.'),
           (r'\(x^{-3}\)', r'\(x^{-3}\) är \(\frac{1}{x^3}\).'),
           (r'\(3x\)', r'Roten är ingen multiplikation med 3.'),
           (r2, None)])

    K(FN, 1, p(r'Derivera \(f(x)=x^{-2}\).'),
      [li(PR, mt(r'f^{\prime}(x)=-2x^{-2-1}=-2x^{-3}'))],
      r"\(f^{\prime}(x)=-2x^{-3}\)", r'Exponenten \(-2\) flyttas ner som faktor och minskar sedan med 1.', None, formaga=('procedur',))
    utr(U[-1], '-2x^(-3)')

    K(FR, 1, p(r'Bestäm \(f^{\prime}(4)\) då \(f(x)=4\sqrt{x}\).'),
      [li(r'Skriv roten som en potens: \(\sqrt{x}=x^{1/2}\)', mt(r'f(x)=4x^{1/2}')),
       li(PR, mt(r'f^{\prime}(x)=4\cdot\tfrac12x^{-1/2}=\frac{2}{\sqrt{x}}')),
       li(r'Sätt in \(x=4\)', mt(r'f^{\prime}(4)=\frac{2}{2}=1'))],
      r"\(f^{\prime}(4)=1\)", r'Skriv \(4\sqrt{x}\) som \(4x^{1/2}\) innan du deriverar.', 1, tol=0)

    K(FN, 1, p(r'Bestäm \(f^{\prime}(2)\) då \(f(x)=\dfrac{8}{x}\).'),
      [li(r'Skriv som potens: \(\dfrac{8}{x}=8x^{-1}\)', mt(r'f^{\prime}(x)=-8x^{-2}=-\frac{8}{x^2}')),
       li(r'Sätt in \(x=2\)', mt(r'f^{\prime}(2)=-\frac{8}{4}=-2'))],
      r"\(f^{\prime}(2)=-2\)", r'Skriv \(\frac{8}{x}\) som \(8x^{-1}\).', -2, tol=0)

    P = H.Plot(0, 6, 0, 6, 340, 300, 40, 18, 18, 40)
    P.axlar(range(0, 7), range(0, 7), 'x', 'y')
    P.kurva(lambda x: 4 / x, 0.68, 6, BLA)
    P.kurva(lambda x: -x + 4, 0, 4, ORA)
    P.punkt(2, 2, '(2, 2)', color=ROD, dx=10, dy=-4)
    P.text(0.9, 5.7, 'y = 4/x', BLA, 14, 'start', True)
    K(FN, 1, p(r'Figuren visar grafen till \(f(x)=\dfrac{4}{x}\) och tangenten i punkten \((2,\,2)\).')
      + P.svg('Grafen till f(x) = 4/x och en rät linje som tangerar grafen i punkten (2, 2). Linjen går genom (0, 4) och (4, 0)')
      + p('Bestäm tangentens lutning.'),
      [li(r'Lutningen är \(f^{\prime}(2)\). Skriv \(f(x)=4x^{-1}\)', mt(r'f^{\prime}(x)=-4x^{-2}=-\frac{4}{x^2}')),
       li(r'Sätt in \(x=2\)', mt(r'f^{\prime}(2)=-\frac{4}{4}=-1')),
       li('Kontroll i figuren', p(r'Tangenten går från \((0,\,4)\) till \((4,\,0)\). Den sjunker 4 när den går 4 åt höger.'))],
      'Tangentens lutning är −1.', r'Tangentens lutning är derivatan i \(x=2\). Du kan också läsa av två punkter på linjen.', -1, tol=0,
      formaga=('begrepp', 'procedur'))

    r7 = r'\(\frac13x^{-2/3}\)'
    K(FR, 1, p(r'Vilken är derivatan av \(f(x)=x^{1/3}\)?'),
      [li(PR, mt(r'f^{\prime}(x)=\tfrac13x^{\frac13-1}=\tfrac13x^{-2/3}'))],
      r7, r'Exponenten minskar med 1 när du deriverar. Vad blir \(\frac13-1\)?', r7, fmt='text',
      alt=[(r'\(\frac13x^{-1/3}\)', r'Exponenten ska minska med 1: \(\frac13-1=-\frac23\), inte \(-\frac13\).'),
           (r7, None),
           (r'\(x^{-2/3}\)', r'Den gamla exponenten \(\frac13\) ska också stå som faktor.'),
           (r'\(\frac34x^{4/3}\)', 'Här har exponenten ökat. Det är en primitiv funktion, inte derivatan.')])

    K(FR, 1, p(r'Ett föremål har efter \(t\) sekunder rört sig sträckan \(s(t)=6\sqrt{t}\) m.') + p(r'Bestäm \(s^{\prime}(1)\).'),
      [li(r'Skriv roten som en potens', mt(r's(t)=6t^{1/2}')),
       li(PR, mt(r's^{\prime}(t)=3t^{-1/2}=\frac{3}{\sqrt{t}}')),
       li(r'Sätt in \(t=1\)', mt(r's^{\prime}(1)=3'))],
      r"\(s^{\prime}(1)=3\) m/s", r'Skriv \(6\sqrt{t}\) som \(6t^{1/2}\). Derivatan är farten i m/s.', 3, tol=0, enhet='m/s')

    r9 = r'\(f(x)=\frac1x\)'
    K(FN, 1, p(r'Vilken funktion har derivatan \(f^{\prime}(x)=-\dfrac{1}{x^2}\)?'),
      [li(r'Derivera \(\frac1x=x^{-1}\)', mt(r'D(x^{-1})=-x^{-2}=-\frac{1}{x^2}'))],
      r9, 'Derivera alternativen och jämför.', r9, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f(x)=-\frac1x\)', r'Derivatan av \(-x^{-1}\) är \(x^{-2}\), som är positiv.'),
           (r'\(f(x)=\frac{1}{x^2}\)', r'Derivatan av \(x^{-2}\) är \(-2x^{-3}\).'),
           (r9, None),
           (r'\(f(x)=-x^{-2}\)', r'Derivatan av \(-x^{-2}\) är \(2x^{-3}\).')])

    K(FN, 1, p(r'Skriv \(\dfrac{5}{x^2}\) på formen \(ax^n\).') + p(r'Bestäm \(a\) och \(n\).'),
      [li(r'Negativ exponent: \(\dfrac{1}{x^2}=x^{-2}\)', mt(r'\frac{5}{x^2}=5\cdot x^{-2}'))],
      r'\(a=5\) och \(n=-2\)', r'Talet 5 är kvar som faktor. Vad blir exponenten när \(x^2\) flyttas upp ur nämnaren?', [5, -2],
      formaga=('begrepp',))
    ordnad(U[-1], [5, -2], ['a', 'n'])

    K(FN, 1, p(r'Bestäm \(f^{\prime}(1)\) då \(f(x)=x^{-3}\).'),
      [li(PR, mt(r'f^{\prime}(x)=-3x^{-4}')),
       li(r'Sätt in \(x=1\)', mt(r'f^{\prime}(1)=-3\cdot1=-3'))],
      r"\(f^{\prime}(1)=-3\)", r'Exponenten \(-3\) blir faktor. Vad är \(1^{-4}\)?', -3, tol=0)

    K(FS, 1, p(r'Derivatan av \(x^n\) är \(5x^4\).') + p(r'Bestäm \(n\).'),
      [li(PR, mt(r'D(x^n)=nx^{n-1}')),
       li('Jämför med \\(5x^4\\)', mt(r'n=5\quad\text{och}\quad n-1=4'))],
      r'\(n=5\)', 'Exponenten flyttas ner som faktor. Vilken var exponenten före deriveringen?', 5, tol=0, formaga=('begrepp',))

    # ================================================================== nivå 2
    K(FN, 2, p(r'Bestäm \(f^{\prime}(2)\) då \(f(x)=x^2+\dfrac{2}{x}\).'),
      [li(r'Skriv \(\frac2x=2x^{-1}\). ' + PR, mt(r'f^{\prime}(x)=2x-2x^{-2}=2x-\frac{2}{x^2}')),
       li(r'Sätt in \(x=2\)', mt(r'f^{\prime}(2)=4-\frac{2}{4}=3{,}5'))],
      r"\(f^{\prime}(2)=3{,}5\)", r'Derivera \(x^2\) och \(2x^{-1}\) var för sig.', 3.5, tol=0)

    K(FR, 2, p(r'För funktionen \(f\) gäller att \(f(x)=6\sqrt{x}-x\), där \(x\gt0\).') + p(r'För vilket \(x\) är \(f^{\prime}(x)=0\)?'),
      [li(PR, mt(r'f^{\prime}(x)=3x^{-1/2}-1=\frac{3}{\sqrt{x}}-1')),
       li(r'Lös \(f^{\prime}(x)=0\)', mt(r'\frac{3}{\sqrt{x}}=1\quad\Rightarrow\quad\sqrt{x}=3\quad\Rightarrow\quad x=9'))],
      r'\(x=9\)', r'Skriv \(6\sqrt{x}\) som \(6x^{1/2}\). Lös sedan ekvationen \(\frac{3}{\sqrt{x}}=1\).', 9, tol=0)

    K(FN, 2, p(r'Tangenten till \(y=\dfrac1x\) har lutningen \(-4\) i en punkt där \(x\gt0\).') + p(r'Bestäm \(x\).'),
      [li(r'Derivatan av \(x^{-1}\)', mt(r'y^{\prime}=-x^{-2}=-\frac{1}{x^2}')),
       li('Sätt lutningen till −4', mt(r'-\frac{1}{x^2}=-4\quad\Rightarrow\quad x^2=\frac14\quad\Rightarrow\quad x=\frac12'))],
      r'\(x=\frac12\)', r'Ställ upp ekvationen \(-\frac{1}{x^2}=-4\). Kom ihåg att \(x\gt0\).', 0.5, tol=0)

    K(FR, 2, p(r'Bestäm ekvationen för tangenten till \(y=\sqrt{x}\) i punkten där \(x=4\).'),
      [li(r'Punkten: \(y(4)=\sqrt4=2\)', mt(r'(4,\,2)')),
       li(PR, mt(r'y^{\prime}=\tfrac12x^{-1/2}=\frac{1}{2\sqrt{x}}\quad\Rightarrow\quad k=\frac{1}{2\cdot2}=\frac14')),
       li(r'Räta linjens ekvation \(y=kx+m\) genom \((4,\,2)\)', mt(r'2=\tfrac14\cdot4+m\quad\Rightarrow\quad m=1')),
       li('Tangenten', mt(r'y=\tfrac14x+1'))],
      r'\(y=\frac14x+1\)', r'Du behöver en punkt och en lutning. Lutningen är derivatan i \(x=4\).', None, formaga=('procedur', 'begrepp'))
    utr(U[-1], 'x/4+1', 'Skriv tangentens ekvation, till exempel y=2x-3.')

    K(FN, 2, p(r'Derivera \(f(x)=\dfrac{x^2+3}{x}\).'),
      [li('Dela varje term med \\(x\\)', mt(r'f(x)=\frac{x^2}{x}+\frac{3}{x}=x+3x^{-1}')),
       li(PR, mt(r'f^{\prime}(x)=1-3x^{-2}=1-\frac{3}{x^2}'))],
      r"\(f^{\prime}(x)=1-\frac{3}{x^2}\)", r'Skriv bråket som en summa av två termer innan du deriverar.', None)
    utr(U[-1], '1-3/x^2')

    K(FR, 2, p(r'Bestäm \(f^{\prime}(8)\) då \(f(x)=\sqrt[3]{x}\).'),
      [li(r'Skriv roten som en potens', mt(r'f(x)=x^{1/3}')),
       li(PR, mt(r'f^{\prime}(x)=\tfrac13x^{-2/3}=\frac{1}{3\sqrt[3]{x^2}}')),
       li(r'Sätt in \(x=8\): \(\sqrt[3]{64}=4\)', mt(r'f^{\prime}(8)=\frac{1}{3\cdot4}=\frac{1}{12}'))],
      r"\(f^{\prime}(8)=\frac{1}{12}\)", r'Skriv \(\sqrt[3]{x}=x^{1/3}\). Vad är \(8^{2/3}\)?', 1 / 12, tol=0.0005,
      kg='Svara i bråkform eller med minst tre decimaler.')

    K(FS, 2, p(r'Kostnaden per enhet är \(K(x)=\dfrac{2000}{x}+5x\) kr när ett företag tillverkar \(x\) enheter.')
      + p(r'Bestäm \(K^{\prime}(10)\).'),
      [li(r'Skriv \(\frac{2000}{x}=2000x^{-1}\). ' + PR, mt(r'K^{\prime}(x)=-2000x^{-2}+5=-\frac{2000}{x^2}+5')),
       li(r'Sätt in \(x=10\)', mt(r'K^{\prime}(10)=-\frac{2000}{100}+5=-15')),
       li('Tolkning', p(r'När tillverkningen ökar från 10 enheter minskar kostnaden per enhet med cirka 15 kr per extra enhet.'))],
      r"\(K^{\prime}(10)=-15\)", r'Derivera \(2000x^{-1}\) och \(5x\) var för sig.', -15, tol=0, formaga=('procedur', 'modellering'))

    r20 = 'Lutningen blir mindre men är alltid positiv.'
    K(FR, 2, p(r'Vad händer med lutningen hos tangenten till \(y=\sqrt{x}\) när \(x\) växer?'),
      [li(r'Derivatan: \(y^{\prime}=\dfrac{1}{2\sqrt{x}}\)', p(r'Nämnaren \(2\sqrt{x}\) är positiv och växer när \(x\) växer.')),
       li('Slutsats', p('Derivatan är alltid positiv men blir allt mindre. Grafen stiger allt långsammare.'))],
      r20, r'Skriv derivatan som \(\frac{1}{2\sqrt{x}}\). Vad händer med ett bråk när nämnaren växer?', r20, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[('Lutningen växer hela tiden.', r'Grafen stiger, men derivatan \(\frac{1}{2\sqrt{x}}\) blir mindre.'),
           (r20, None),
           ('Lutningen är hela tiden densamma.', r'Det gäller bara räta linjer. Här beror derivatan på \(x\).'),
           ('Lutningen blir negativ till slut.', r'\(\frac{1}{2\sqrt{x}}\) är alltid positiv för \(x\gt0\).')])

    K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax^{-1}\), där \(a\) är en konstant. Det gäller att \(f^{\prime}(2)=3\).') + p(r'Bestäm \(a\).'),
      [li(PR, mt(r'f^{\prime}(x)=-ax^{-2}=-\frac{a}{x^2}')),
       li(r'Villkoret \(f^{\prime}(2)=3\)', mt(r'-\frac{a}{4}=3\quad\Rightarrow\quad a=-12'))],
      r'\(a=-12\)', r'Derivera med \(a\) kvar. Sätt sedan in \(x=2\) och sätt det lika med 3.', -12, tol=0)

    K(FR, 2, p(r'Bestäm \(f^{\prime}(4)\) då \(f(x)=x\sqrt{x}\).'),
      [li(r'Skriv som en potens: \(x\cdot x^{1/2}=x^{3/2}\)', mt(r'f(x)=x^{3/2}')),
       li(PR, mt(r'f^{\prime}(x)=\tfrac32x^{1/2}=\tfrac32\sqrt{x}')),
       li(r'Sätt in \(x=4\)', mt(r'f^{\prime}(4)=\tfrac32\cdot2=3'))],
      r"\(f^{\prime}(4)=3\)", r'Potenser med samma bas multipliceras genom att exponenterna adderas.', 3, tol=0)

    K(FN, 2, p(r'Bestäm punkten på kurvan \(y=\dfrac4x\), där \(x\gt0\), där tangenten har lutningen \(-4\).'),
      [li(r'Derivatan av \(4x^{-1}\)', mt(r'y^{\prime}=-\frac{4}{x^2}')),
       li('Lutningen −4', mt(r'-\frac{4}{x^2}=-4\quad\Rightarrow\quad x^2=1\quad\Rightarrow\quad x=1')),
       li(r'\(y\)-koordinaten', mt(r'y=\frac41=4'))],
      r'\((1,\,4)\)', r'Lös \(y^{\prime}=-4\). Glöm inte att räkna ut \(y\)-koordinaten.', [1, 4], formaga=('procedur',))
    ordnad(U[-1], [1, 4], ['x', 'y'])

    # ================================================================== nivå 3
    K(FR, 3, p(r'Tangenten till \(y=\sqrt{x}\) i punkten där \(x=a\) skär \(y\)-axeln i \(y=3\).') + p(r'Bestäm \(a\).'),
      [li(r'Lutningen i \(x=a\): \(y^{\prime}=\dfrac{1}{2\sqrt{x}}\)', mt(r'k=\frac{1}{2\sqrt a}')),
       li(r'Tangenten genom \((a,\,\sqrt a)\)', mt(r'y=\frac{1}{2\sqrt a}(x-a)+\sqrt a')),
       li(r'Sätt \(x=0\)', mt(r'y=-\frac{a}{2\sqrt a}+\sqrt a=-\frac{\sqrt a}{2}+\sqrt a=\frac{\sqrt a}{2}')),
       li(r'Villkoret \(y=3\)', mt(r'\frac{\sqrt a}{2}=3\quad\Rightarrow\quad\sqrt a=6\quad\Rightarrow\quad a=36'))],
      r'\(a=36\)', r'Ställ upp tangentens ekvation i punkten \((a,\,\sqrt a)\) och sätt in \(x=0\).', 36, tol=0,
      formaga=('problemlösning', 'procedur'))

    K(FS, 3, p(r'Kostnaden per enhet är \(K(x)=\dfrac{3200}{x}+2x\) kr när \(x\) enheter tillverkas.') + p('Vilken är den lägsta kostnaden per enhet?'),
      [li(PR, mt(r'K^{\prime}(x)=-3200x^{-2}+2')),
       li(r'Lös \(K^{\prime}(x)=0\)', mt(r'2=\frac{3200}{x^2}\quad\Rightarrow\quad x^2=1600\quad\Rightarrow\quad x=40')),
       li(r'Minimum: \(K^{\prime}(x)\) byter tecken från − till +', p(r'\(K^{\prime}(20)=-6\) och \(K^{\prime}(80)=1{,}5\).')),
       li(r'Sätt in \(x=40\)', mt(r'K(40)=80+80=160'))],
      'Den lägsta kostnaden är 160 kr per enhet.', r'Skriv \(\frac{3200}{x}\) som en potens och lös \(K^{\prime}(x)=0\).', 160, tol=0, enhet='kr',
      formaga=('problemlösning', 'procedur'))

    K(FS, 3, p(r'För funktionen \(f(x)=x^n\), där \(n\) är ett positivt heltal, gäller att \(f^{\prime}(4)=f(4)\).') + p(r'Bestäm \(n\).'),
      [li(PR, mt(r'f^{\prime}(4)=n\cdot4^{n-1}')),
       li('Sätt lika', mt(r'n\cdot4^{n-1}=4^n=4\cdot4^{n-1}')),
       li(r'Dela med \(4^{n-1}\)', mt(r'n=4'))],
      r'\(n=4\)', r'Skriv \(4^n\) som \(4\cdot4^{n-1}\).', 4, tol=0, formaga=('problemlösning', 'resonemang'))

    K(FN, 3, p(r'Funktionerna är \(f(x)=4\sqrt{x}\) och \(g(x)=-\dfrac{16}{x}\), där \(x\gt0\).')
      + p(r'För vilket \(x\) har graferna tangenter med samma lutning?'),
      [li('Derivatorna', al(r'f^{\prime}(x)&=2x^{-1/2}=\frac{2}{\sqrt x}', r'g^{\prime}(x)&=16x^{-2}=\frac{16}{x^2}')),
       li(r'Sätt \(f^{\prime}(x)=g^{\prime}(x)\)', mt(r'\frac{2}{\sqrt x}=\frac{16}{x^2}\quad\Rightarrow\quad 2x^2=16\sqrt x\quad\Rightarrow\quad x^{3/2}=8')),
       li('Lös ut \\(x\\)', mt(r'x=8^{2/3}=4'))],
      r'\(x=4\)', r'Sätt derivatorna lika. Samla alla potenser av \(x\) på ena sidan.', 4, tol=0, formaga=('problemlösning', 'procedur'))

    K(FR, 3, p(r'Bestäm \(f^{\prime}(4)\) då \(f(x)=\dfrac{1}{\sqrt{x}}\).'),
      [li(r'Skriv som en potens', mt(r'f(x)=x^{-1/2}')),
       li(PR, mt(r'f^{\prime}(x)=-\tfrac12x^{-3/2}')),
       li(r'Sätt in \(x=4\): \(4^{3/2}=8\)', mt(r'f^{\prime}(4)=-\frac{1}{2\cdot8}=-\frac{1}{16}'))],
      r"\(f^{\prime}(4)=-\frac{1}{16}\)", r'Skriv \(\frac{1}{\sqrt x}\) som \(x^{-1/2}\). Vad är \(4^{3/2}\)?', -1 / 16, tol=0.00005,
      kg='Svara i bråkform eller med minst fyra decimaler.')

    # ================================================================== nivå 4
    K(FS, 4, p('En låda utan lock har kvadratisk botten och volymen 32 dm³. Plåten ska räcka till botten och fyra sidor.')
      + p('Hur liten kan lådans area bli?'),
      [li(r'Botten \(x\) dm i kvadrat, höjden \(h\) dm', mt(r'x^2h=32\quad\Rightarrow\quad h=\frac{32}{x^2}')),
       li('Area: botten och fyra sidor', mt(r'A(x)=x^2+4xh=x^2+\frac{128}{x}=x^2+128x^{-1}')),
       li(PR, mt(r'A^{\prime}(x)=2x-128x^{-2}=0\quad\Rightarrow\quad x^3=64\quad\Rightarrow\quad x=4')),
       li(r'Sätt in \(x=4\)', mt(r'A(4)=16+32=48'))],
      'Den minsta arean är 48 dm².', r'Skriv höjden med hjälp av \(x\) och volymen. Då beror arean bara på \(x\).', 48, tol=0, enhet='dm²',
      formaga=('problemlösning', 'modellering'))

    K(FR, 4, p(r'Funktionen \(f(x)=a\sqrt{x}+bx\) har sitt största värde 4 där \(x=4\).') + p(r'Bestäm \(a\) och \(b\).'),
      [li(PR, mt(r'f^{\prime}(x)=\frac{a}{2\sqrt x}+b')),
       li(r'Extrempunkt i \(x=4\): \(f^{\prime}(4)=0\)', mt(r'\frac a4+b=0\quad\Rightarrow\quad b=-\frac a4')),
       li(r'Värdet \(f(4)=4\)', mt(r'2a+4b=4\quad\Rightarrow\quad 2a-a=4\quad\Rightarrow\quad a=4')),
       li(r'Då är \(b=-1\)', p(r'\(f(x)=4\sqrt x-x\). Derivatan \(\frac{2}{\sqrt x}-1\) byter tecken från + till − i \(x=4\), så det är ett maximum.'))],
      r'\(a=4\) och \(b=-1\)', r'Två villkor ger två ekvationer: \(f^{\prime}(4)=0\) och \(f(4)=4\).', [4, -1], formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [4, -1], ['a', 'b'])

    K(FN, 4, p(r'Bestäm det kortaste avståndet från origo till en punkt på kurvan \(y=\dfrac1x\), där \(x\gt0\).'),
      [li(r'Avståndets kvadrat till \((x,\,\frac1x)\)', mt(r'D(x)=x^2+\frac{1}{x^2}=x^2+x^{-2}')),
       li(PR, mt(r'D^{\prime}(x)=2x-2x^{-3}=0\quad\Rightarrow\quad x^4=1\quad\Rightarrow\quad x=1')),
       li(r'Minsta avståndet', mt(r'\sqrt{D(1)}=\sqrt{1+1}=\sqrt2\approx1{,}41'))],
      r'Det kortaste avståndet är \(\sqrt2\approx1{,}41\).', r'Minimera avståndets kvadrat, så slipper du derivera en rot.', math.sqrt(2), tol=0.005, mr=True,
      formaga=('problemlösning', 'procedur'))

    K(FS, 4, p(r'Funktionen \(f(x)=x^2+\dfrac{k}{x}\), där \(x\gt0\), har en lokal minimipunkt där \(x=3\).') + p('Bestäm minimivärdet.'),
      [li(PR, mt(r'f^{\prime}(x)=2x-kx^{-2}=2x-\frac{k}{x^2}')),
       li(r'Extrempunkt: \(f^{\prime}(3)=0\)', mt(r'6-\frac k9=0\quad\Rightarrow\quad k=54')),
       li('Minimivärdet', mt(r'f(3)=9+\frac{54}{3}=27'))],
      'Minimivärdet är 27.', r'Bestäm först \(k\) med villkoret \(f^{\prime}(3)=0\).', 27, tol=0, formaga=('problemlösning', 'procedur'))

    # kontroller
    d = lambda f, x, h=1e-6: (f(x + h) - f(x - h)) / (2 * h)  # noqa: E731
    assert abs(d(lambda x: 4 * x ** .5, 4) - 1) < 1e-6 and abs(d(lambda x: 8 / x, 2) + 2) < 1e-6 and abs(d(lambda x: 4 / x, 2) + 1) < 1e-6
    assert abs(d(lambda x: x * x + 2 / x, 2) - 3.5) < 1e-6 and abs(d(lambda x: 6 * x ** .5 - x, 9)) < 1e-6
    assert abs(d(lambda x: 1 / x, .5) + 4) < 1e-5 and abs(d(lambda x: x ** (1 / 3), 8) - 1 / 12) < 1e-6
    assert abs(d(lambda x: 2000 / x + 5 * x, 10) + 15) < 1e-6 and abs(d(lambda x: -12 / x, 2) - 3) < 1e-6
    assert abs(d(lambda x: x ** 1.5, 4) - 3) < 1e-6 and abs(d(lambda x: 4 / x, 1) + 4) < 1e-6
    a = 36; assert abs(-a * d(lambda x: x ** .5, a) + a ** .5 - 3) < 1e-6  # noqa: E702
    assert min(3200 / x + 2 * x for x in range(1, 200)) == 160 and 4 * 4 ** 3 == 4 ** 4
    assert abs(d(lambda x: 4 * x ** .5, 4) - d(lambda x: -16 / x, 4)) < 1e-6 and abs(d(lambda x: x ** -.5, 4) + 1 / 16) < 1e-6
    assert min(x * x + 128 / x for x in range(1, 20)) == 48 and max(4 * (x / 100) ** .5 - x / 100 for x in range(1, 2000)) == 4
    assert abs(d(lambda x: x * x + 54 / x, 3)) < 1e-6 and 9 + 54 / 3 == 27
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FN, FR, FS} <= fam, fam
    nya = [O.rutnat(q) for q in O.numrera(bank, 2, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
