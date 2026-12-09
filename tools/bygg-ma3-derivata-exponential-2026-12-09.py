"""Påfyllnad Ma3c derivata_exponential (9 december 2026), omgång 33 i den löpande Ma3c-påfyllnaden.

Området hade 62 kort (19/24/14/2/3). Här läggs 32 handskrivna kort till: nivå 1 har 10, nivå 2 har 10, nivå 3 har 7
och nivå 4 har 5. Korten tar upp sambandet f′(x) = k·f(x):

- derivatans värde ur funktionsvärdet och tvärtom (tavla, skog, radioaktivt ämne, bakterier, läkemedel, dryck);
- k ur funktionsuttrycket, ur en tabell och ur en tangent i en figur;
- tecknet på k och hur grafen planar ut;
- Ce^(kx) bestämd ur villkor, fördubblingstid och tid till en viss nivå;
- mängdträning med deluppgifter (1, 9, 10 och 17 i listan).

Inga svar upprepar ett befintligt talsvar i området. Stilguiden (agent/SPRAKOMSKRIVNING_INSTRUKTION.md) och
facitmallen (agent/FACITMALL.md) följs: ”Figuren visar …”, ”I tabellen visas …”, specifika rubriker med formel.

  Derivatan är proportionell mot funktionsvärdet 22    Proportionalitet i grafer och tabeller 10

Kurs 1b och 1c. Alla svar räknas om här. Logg: agent/MA3_DERIVATA_EXPONENTIAL_2026-12-09.md.

  python tools/bygg-ma3-derivata-exponential-2026-12-09.py [--skriv]
"""
import collections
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
from a_uppgifter_hjalp import mt, al, p, li, ORA, BLA, GRON  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 derivata_exponential 2026-12-09'
OMR = 'derivata_exponential'
KAP = 2
KURS = ['1b', '1c']
FP, FG = 'Derivatan är proportionell mot funktionsvärdet', 'Proportionalitet i grafer och tabeller'
FPRIM = r'f^{\prime}'


def tabell(rader):
    """rader: [(rubrik, [värden])]. Första raden blir tabellhuvud."""
    c = 'text-align:center'
    (h0, hv), *resten = rader
    huvud = f'<th scope="col" style="{c}">{h0}</th>' + ''.join(f'<th scope="col" style="{c}">{x}</th>' for x in hv)
    kropp = ''.join('<tr>' + f'<td style="{c};white-space:nowrap">{r}</td>'
                    + ''.join(f'<td style="{c};white-space:nowrap">{v}</td>' for v in vs) + '</tr>' for r, vs in resten)
    return (f'<table class="data" style="width:100%;max-width:460px"><thead><tr>{huvud}</tr></thead>'
            f'<tbody>{kropp}</tbody></table>')


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, KAP, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    def DU(fam, intro, delar, led, formaga=('procedur',)):
        """Mängdträning med deluppgifter (spelDelning: deluppgifter), stigande svårighet."""
        q = H.bygg('x', KAP, OMR, fam, intro, delar, formaga, False, False, led, {}, kurs=KURS)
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
    DU(FP, p(r'Beräkna derivatans värde \(f^{\prime}(x)\) i den punkt som beskrivs.'),
       [D(r'\(f^{\prime}(x)=0{,}4\cdot f(x)\) och \(f(x)=15\)',
          [li(r'Sätt in \(f(x)=15\) i \(f^{\prime}(x)=0{,}4\cdot f(x)\)', mt(r'f^{\prime}(x)=0{,}4\cdot15=6'))],
          r'\(f^{\prime}(x)=6\)', 'Derivatan är 0,4 gånger funktionsvärdet.', 6, 1),
        D(r'\(f^{\prime}(x)=-0{,}3\cdot f(x)\) och \(f(x)=40\)',
          [li(r'Sätt in \(f(x)=40\) i \(f^{\prime}(x)=-0{,}3\cdot f(x)\)', mt(r'f^{\prime}(x)=-0{,}3\cdot40=-12')),
           li('Derivatan är negativ', p('Funktionen avtar i den punkten.'))],
          r'\(f^{\prime}(x)=-12\)', 'Multiplicera funktionsvärdet med −0,3. Tänk på tecknet.', -12, 1),
        D(r'\(f^{\prime}(x)=1{,}5\cdot f(x)\) och \(f(x)=0{,}8\)',
          [li(r'Sätt in \(f(x)=0{,}8\) i \(f^{\prime}(x)=1{,}5\cdot f(x)\)', mt(r'f^{\prime}(x)=1{,}5\cdot0{,}8=1{,}2'))],
          r'\(f^{\prime}(x)=1{,}2\)', 'Multiplicera 1,5 med 0,8. Svaret blir större än 0,8.', 1.2, 1)],
       'Derivatan är konstanten framför f(x) gånger funktionsvärdet.')

    K(FP, 1, p(r'Värdet av en tavla ökar så att \(V^{\prime}(t)=0{,}06\cdot V(t)\), där \(V(t)\) är värdet i kronor och \(t\) är '
               r'tiden i år. Just nu är tavlan värd 25 000 kr.') + p('Hur snabbt ökar värdet just nu?'),
      [li(r'Sätt in \(V=25\,000\) i \(V^{\prime}(t)=0{,}06\cdot V(t)\)', mt(r'V^{\prime}(t)=0{,}06\cdot25\,000=1500')),
       li('Derivatan anger kronor per år', p('Värdet ökar just nu med 1500 kr per år.'))],
      '1500 kr per år', 'Derivatan är 6 % av värdet just då.', 1500, enhet='kr/år', formaga=('procedur', 'begrepp'))

    P = H.Plot(-1, 3.5, 0, 12, 340, 300, 40, 18, 18, 40)
    P.axlar(range(-1, 4), range(0, 13, 2), 'x', 'y')
    xp = math.log(10) / 0.9
    P.kurva(lambda x: 0.5 * math.exp(0.9 * x), -1, 3.38, BLA)
    P.streck(0, 5, xp, 5)
    P.punkt(xp, 5, 'P', dx=-18, dy=-8)
    P.text(2.9, 11.2, 'y = f(x)', BLA, 14, 'end', True)
    K(FG, 1, p(r'Figuren visar grafen till en funktion \(f\) som uppfyller \(f^{\prime}(x)=0{,}9\cdot f(x)\).')
      + P.svg('En växande exponentialkurva. Punkten P på kurvan ligger där y = 5, och en streckad linje går från P till y-axeln')
      + p(r'Bestäm lutningen för tangenten i punkten \(P\).'),
      [li(r'Avläsning: \(P\) har \(y\)-koordinaten 5', p(r'Den streckade linjen går från \(P\) till 5 på \(y\)-axeln, så \(f(x)=5\) i \(P\).')),
       li(r'Lutningen är \(f^{\prime}(x)=0{,}9\cdot f(x)\)', mt(r'f^{\prime}(x)=0{,}9\cdot5=4{,}5'))],
      r'4,5', 'Du behöver inte veta x-koordinaten. Läs av y-koordinaten för P.', 4.5, formaga=('procedur', 'begrepp'))

    r5 = r'\(f(x)=4e^{-x}\)'
    K(FP, 1, p('För vilken av funktionerna är derivatan proportionell mot funktionsvärdet?'),
      [li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\)', mt(r'f(x)=4e^{-x}\ \Rightarrow\ f^{\prime}(x)=-4e^{-x}=-1\cdot f(x)')),
       li(r'Kvoten \(\frac{f^{\prime}(x)}{f(x)}\) är konstant bara för exponentialfunktionen',
          p(r'För de andra funktionerna ändras kvoten med \(x\).'))],
      r5, 'Derivera varje funktion. Är derivatan ett tal gånger hela funktionen?', r5, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f(x)=3x^2\)', r'\(f^{\prime}(x)=6x\). Kvoten \(\frac{6x}{3x^2}=\frac2x\) är inte konstant.'),
           (r'\(f(x)=x+4\)', r'\(f^{\prime}(x)=1\) är konstant, men funktionsvärdet ändras. Kvoten är inte konstant.'),
           (r5, None),
           (r'\(f(x)=e^x+1\)', r'\(f^{\prime}(x)=e^x\), men \(f(x)=e^x+1\). Kvoten \(\frac{e^x}{e^x+1}\) ändras med \(x\).')])

    K(FG, 1, p(r'I tabellen visas några värden för en funktion \(f\) och dess derivata. Funktionen uppfyller '
               r'\(f^{\prime}(x)=k\cdot f(x)\).')
      + tabell([(r'\(x\)', ['0', '1', '2']), (r'\(f(x)\)', ['50', '40,94', '33,52']), (r'\(f^{\prime}(x)\)', ['−10', '−8,19', '−6,70'])])
      + p(r'Bestäm \(k\).'),
      [li(r'Kvoten \(k=\frac{f^{\prime}(x)}{f(x)}\) i första kolumnen', mt(r'k=\frac{-10}{50}=-0{,}2')),
       li('Samma kvot i de andra kolumnerna', mt(r'\frac{-8{,}19}{40{,}94}\approx-0{,}2\qquad\frac{-6{,}70}{33{,}52}\approx-0{,}2'))],
      r'\(k=-0{,}2\)', 'Dela derivatans värde med funktionsvärdet i samma kolumn.', -0.2, formaga=('procedur', 'begrepp'))

    P = H.Plot(0, 6, 0, 7, 340, 260, 40, 18, 18, 40)
    P.axlar(range(0, 7), range(0, 8), 'x', 'y')
    P.kurva(lambda x: 6 * math.exp(-0.5 * x), 0, 6, BLA)
    P.text(1.3, 5.6, 'y = f(x)', BLA, 14, 'start', True)
    r7 = r'\(k=-0{,}5\)'
    K(FG, 1, p(r'Figuren visar grafen till en positiv funktion \(f\) som uppfyller \(f^{\prime}(x)=k\cdot f(x)\).')
      + P.svg('En avtagande kurva som börjar i (0, 6) och planar ut mot x-axeln')
      + p(r'Vilket värde kan \(k\) ha?'),
      [li(r'\(f(x)\gt0\) i \(f^{\prime}(x)=k\cdot f(x)\): tecknet på \(k\) avgör tecknet på derivatan',
          p('Grafen avtar överallt, så derivatan är negativ.')),
       li(r'\(f^{\prime}(x)\lt0\) kräver \(k\lt0\)', p(r'Av alternativen är bara \(k=-0{,}5\) negativt.'))],
      r7, 'Är grafen växande eller avtagande? Vilket tecken har då derivatan?', r7, fmt='text', formaga=('begrepp',),
      alt=[(r'\(k=0{,}5\)', 'Med ett positivt k blir derivatan positiv och funktionen växande. Grafen avtar.'),
           (r'\(k=0\)', 'Med k = 0 blir derivatan 0 överallt, och grafen blir en horisontell linje.'),
           (r7, None),
           (r'\(k=2\)', 'Ett positivt k ger en växande funktion som blir allt brantare.')])

    K(FP, 1, p(r'För funktionen \(f\) gäller att \(f(x)=e^x\). Bestäm lutningen för tangenten i den punkt på grafen där '
               r'\(y=3{,}5\).'),
      [li(r'Derivatan av \(e^x\) är \(e^x\)', mt(r'f^{\prime}(x)=e^x=f(x)')),
       li(r'Lutningen är lika med \(y\)-koordinaten', mt(r'f^{\prime}(x)=f(x)=3{,}5'))],
      r'3,5', 'Vad är derivatan av e^x? Jämför med funktionen själv.', 3.5, formaga=('begrepp', 'procedur'))

    DU(FP, p(r'Derivatan kan skrivas \(f^{\prime}(x)=k\cdot f(x)\). Bestäm \(k\).'),
       [D(r'\(f(x)=3e^{2x}\)',
          [li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\)', mt(r'f^{\prime}(x)=3\cdot2e^{2x}=2\cdot3e^{2x}=2f(x)'))],
          r'\(k=2\)', 'Derivera och se vilket tal som står framför 3e^(2x).', 2, 1),
        D(r'\(f(x)=-5e^{-0{,}4x}\)',
          [li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\)', mt(r'f^{\prime}(x)=-5\cdot(-0{,}4)e^{-0{,}4x}=-0{,}4\cdot\left(-5e^{-0{,}4x}\right)')),
           li(r'Det är \(-0{,}4\) gånger \(f(x)\)', mt(r'f^{\prime}(x)=-0{,}4f(x)'))],
          r'\(k=-0{,}4\)', 'Konstanten −5 följer med när du deriverar. Det är talet i exponenten som blir k.', -0.4, 1),
        D(r'\(f(x)=e^{x/4}\)',
          [li(r'Skriv exponenten som \(\frac x4=0{,}25x\)', mt(r'f(x)=e^{0{,}25x}')),
           li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\)', mt(r'f^{\prime}(x)=0{,}25e^{0{,}25x}=0{,}25f(x)'))],
          r'\(k=0{,}25\)', 'Skriv x/4 som ett tal gånger x.', 0.25, 2)],
       'För f(x) = Ce^(kx) är derivatan k gånger funktionen.')

    P = H.Plot(-1, 3.5, 0, 10, 340, 280, 40, 18, 18, 40)
    P.axlar(range(-1, 4), range(0, 11, 2), 'x', 'y')
    xb = math.log(4) / 0.5
    P.kurva(lambda x: 2 * math.exp(0.5 * x), -1, 3.5, BLA)
    P.streck(0, 8, xb, 8)
    P.punkt(0, 2, 'A', dx=8, dy=-8)
    P.punkt(xb, 8, 'B', dx=-18, dy=-8)
    P.text(0.3, 9.2, 'y = f(x)', BLA, 14, 'start', True)
    DU(FG, p(r'Figuren visar grafen till en funktion \(f\) som uppfyller \(f^{\prime}(x)=0{,}5\cdot f(x)\).')
       + P.svg('En växande exponentialkurva. Punkten A ligger på y-axeln där y = 2. Punkten B ligger där y = 8, och en '
               'streckad linje går från B till y-axeln'),
       [D(r'Bestäm lutningen för tangenten i \(A\).',
          [li(r'Avläsning: \(A\) har \(y\)-koordinaten 2', mt(r'f^{\prime}=0{,}5\cdot f=0{,}5\cdot2=1'))],
          '1', 'Läs av y-koordinaten för A och använd sambandet.', 1, 1),
        D(r'Bestäm lutningen för tangenten i \(B\).',
          [li(r'Avläsning: \(B\) har \(y\)-koordinaten 8', mt(r'f^{\prime}=0{,}5\cdot f=0{,}5\cdot8=4')),
           li('Fyra gånger så högt ger fyra gånger så brant', p('Lutningen är proportionell mot funktionsvärdet.'))],
          '4', 'Läs av y-koordinaten för B. Du behöver inte x-koordinaten.', 4, 1)],
       'Lutningen är 0,5 gånger punktens y-koordinat.', formaga=('procedur', 'begrepp'))

    r11 = 'Grafen avtar och planar ut mot x-axeln.'
    K(FP, 1, p(r'En positiv funktion \(f\) uppfyller \(f^{\prime}(x)=-0{,}6\cdot f(x)\).') + p('Vilket påstående om grafen stämmer?'),
      [li(r'Tecknet: \(f^{\prime}(x)=-0{,}6\cdot f(x)\lt0\) när \(f(x)\gt0\)', p('Grafen avtar överallt.')),
       li(r'Lutningens storlek är \(0{,}6\cdot f(x)\)',
          p('När funktionsvärdet minskar blir lutningen allt mindre brant. Grafen planar ut mot x-axeln.'))],
      r11, 'Vilket tecken har derivatan? Vad händer med derivatan när f(x) blir mindre?', r11, fmt='text', formaga=('begrepp',),
      alt=[('Grafen är växande.', 'Derivatan är −0,6 gånger ett positivt tal och därför negativ. Grafen avtar.'),
           ('Grafen avtar och blir allt brantare.', 'När f(x) minskar blir också lutningen mindre brant. Grafen planar ut.'),
           (r11, None),
           ('Grafen avtar med konstant lutning.', 'Lutningen −0,6·f(x) ändras när f(x) ändras. Grafen är ingen rät linje.')])

    # ================================================================== nivå 2
    K(FP, 2, p(r'Virkesmängden i en skog växer så att \(V^{\prime}(t)=0{,}03\cdot V(t)\), där \(V(t)\) är mängden i m³ och '
               r'\(t\) är tiden i år. Just nu växer skogen med 450 m³ per år.') + p('Hur stor är virkesmängden just nu?'),
      [li(r'Sätt in \(V^{\prime}(t)=450\) i \(V^{\prime}(t)=0{,}03\cdot V(t)\)', mt(r'450=0{,}03\cdot V')),
       li(r'Lös ut \(V\)', mt(r'V=\frac{450}{0{,}03}=15\,000'))],
      '15 000 m³', 'Tillväxten 450 m³ per år är 3 % av virkesmängden.', 15000, enhet='m³')

    K(FP, 2, p(r'Funktionerna \(f\) och \(g\) uppfyller \(f^{\prime}(x)=0{,}4\cdot f(x)\) och \(g^{\prime}(x)=0{,}1\cdot g(x)\). '
               r'Där \(x=a\) har båda funktionerna värdet 40.')
      + p(r'Hur mycket större är lutningen för grafen till \(f\) än för grafen till \(g\) där \(x=a\)?'),
      [li(r'Lutningen för \(f\): \(f^{\prime}(a)=0{,}4\cdot f(a)\)', mt(r'0{,}4\cdot40=16')),
       li(r'Lutningen för \(g\): \(g^{\prime}(a)=0{,}1\cdot g(a)\)', mt(r'0{,}1\cdot40=4')),
       li('Skillnaden mellan lutningarna', mt('16-4=12'))],
      '12', 'Beräkna de två lutningarna var för sig och subtrahera.', 12)

    P = H.Plot(-4, 5, 0, 9, 380, 290, 40, 18, 18, 40)
    P.axlar(range(-4, 6), range(0, 10), 'x', 'y')
    P.kurva(lambda x: 4 * math.exp(0.2 * (x - 2)), -4, 5, BLA)
    P.kurva(lambda x: 0.8 * (x + 3), -3.4, 4.6, ORA, 2.2)
    P.punkt(2, 4, 'P', dx=-6, dy=-12)
    P.punkt(-3, 0, '', color=ORA)
    P.text(-3.9, 2.6, 'y = f(x)', BLA, 14, 'start', True)
    K(FG, 2, p(r'Figuren visar grafen till en funktion \(f\) som uppfyller \(f^{\prime}(x)=k\cdot f(x)\), och tangenten i punkten '
               r'\(P(2,\,4)\). Tangenten skär \(x\)-axeln där \(x=-3\).')
      + P.svg('En växande kurva genom P(2, 4) och en rät tangent som rör kurvan i P och skär x-axeln i x = −3')
      + p(r'Bestäm \(k\).'),
      [li(r'Tangentens lutning: \(\frac{\Delta y}{\Delta x}\) mellan \((-3,\,0)\) och \(P(2,\,4)\)', mt(r'\frac{4-0}{2-(-3)}=\frac45=0{,}8')),
       li(r'Sambandet \(f^{\prime}(2)=k\cdot f(2)\)', mt(r'0{,}8=k\cdot4\quad\Rightarrow\quad k=0{,}2'))],
      r'\(k=0{,}2\)', 'Tangentens lutning är derivatans värde i P. Hur stor är lutningen?', 0.2, formaga=('procedur', 'begrepp'))

    K(FP, 2, p(r'Ett radioaktivt ämne sönderfaller så att \(M^{\prime}(t)=k\cdot M(t)\), där \(M(t)\) är massan i gram och \(t\) är '
               r'tiden i år. När det finns 80 g kvar minskar massan med 12 g per år.')
      + p('Med hur många gram per år minskar massan när det finns 50 g kvar?'),
      [li(r'Bestäm \(k\) ur \(M^{\prime}(t)=k\cdot M(t)\)', mt(r'-12=k\cdot80\quad\Rightarrow\quad k=-0{,}15')),
       li(r'Sätt in \(M=50\)', mt(r'M^{\prime}(t)=-0{,}15\cdot50=-7{,}5')),
       li('Minustecknet betyder att massan minskar', p('Massan minskar med 7,5 g per år.'))],
      '7,5 g per år', 'Bestäm först k. Massan minskar, så derivatan är negativ.', 7.5, enhet='g/år')

    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac{6}{e^{0{,}8x}}\).')
      + p(r'Bestäm konstanten \(k\) i sambandet \(f^{\prime}(x)=k\cdot f(x)\).'),
      [li(r'Potenslagen \(\frac1{e^{a}}=e^{-a}\)', mt(r'f(x)=6e^{-0{,}8x}')),
       li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\)', mt(r'f^{\prime}(x)=6\cdot(-0{,}8)e^{-0{,}8x}=-0{,}8f(x)'))],
      r'\(k=-0{,}8\)', 'Skriv om funktionen så att e står i täljaren.', -0.8)

    K(FG, 2, p(r'I tabellen visas några värden för en exponentialfunktion \(f\). Det gäller också att \(f^{\prime}(0)\approx2{,}08\).')
      + tabell([(r'\(x\)', ['0', '1', '2', '3']), (r'\(f(x)\)', ['3', '6', '12', '24'])])
      + p(r'Bestäm \(f^{\prime}(2)\).'),
      [li(r'Derivatan är proportionell mot funktionsvärdet: \(f^{\prime}(x)=k\cdot f(x)\)', mt(r'k=\frac{f^{\prime}(0)}{f(0)}\approx\frac{2{,}08}{3}')),
       li(r'Sätt in \(f(2)=12\)', mt(r'f^{\prime}(2)=k\cdot12\approx\frac{2{,}08}{3}\cdot12=2{,}08\cdot4\approx8{,}32')),
       li('Fyra gånger så stort funktionsvärde ger fyra gånger så stor derivata', p(r'\(f(2)=4f(0)\), så \(f^{\prime}(2)=4f^{\prime}(0)\).'))],
      r'\(f^{\prime}(2)\approx8{,}32\)', 'Hur många gånger större är f(2) än f(0)? Samma sak gäller för derivatan.', 8.32, tol=0.01)

    DU(FP, p(r'Funktionen \(f\) uppfyller \(f^{\prime}(x)=k\cdot f(x)\). Det gäller att \(f(2)=50\) och \(f^{\prime}(2)=-15\).'),
       [D(r'Bestäm \(k\).',
          [li(r'Sätt in \(x=2\) i \(f^{\prime}(x)=k\cdot f(x)\)', mt(r'-15=k\cdot50\quad\Rightarrow\quad k=-0{,}3'))],
          r'\(k=-0{,}3\)', 'Dela derivatans värde med funktionsvärdet.', -0.3, 1),
        D(r'Bestäm \(f^{\prime}(x)\) i den punkt där \(f(x)=12\).',
          [li(r'Sätt in \(k=-0{,}3\) och \(f(x)=12\) i \(f^{\prime}(x)=k\cdot f(x)\)', mt(r'f^{\prime}(x)=-0{,}3\cdot12=-3{,}6'))],
          r'\(f^{\prime}(x)=-3{,}6\)', 'Derivatan är k gånger funktionsvärdet.', -3.6, 2,
          kortfraga=r'Det gäller att \(k=-0{,}3\). Bestäm \(f^{\prime}(x)\) i den punkt där \(f(x)=12\).'),
        D(r'Bestäm \(f(x)\) i den punkt där tangenten har lutningen \(-6\).',
          [li(r'Sätt \(f^{\prime}(x)=-6\) i \(f^{\prime}(x)=-0{,}3\cdot f(x)\)', mt(r'-6=-0{,}3\cdot f(x)')),
           li(r'Lös ut \(f(x)\)', mt(r'f(x)=\frac{-6}{-0{,}3}=20'))],
          r'\(f(x)=20\)', 'Tangentens lutning är derivatans värde. Lös ut f(x).', 20, 2,
          kortfraga=r'Det gäller att \(k=-0{,}3\). Bestäm \(f(x)\) i den punkt där tangenten har lutningen \(-6\).')],
       'Sambandet f′(x) = k·f(x) gäller i varje punkt. Bestäm k först.')

    P = H.Plot(0, 6, 0, 12, 340, 300, 40, 18, 18, 40)
    P.axlar(range(0, 7), range(0, 13, 2), 'x', 'y')
    P.kurva(lambda x: 12 * math.exp(-0.5 * x), 0, 6, BLA)
    P.text(1.2, 10.4, 'y = f(x)', BLA, 14, 'start', True)
    K(FG, 2, p(r'Figuren visar grafen till \(f(x)=12e^{-0{,}5x}\).')
      + P.svg('En avtagande kurva som börjar i (0, 12) och planar ut mot x-axeln')
      + p(r'I vilken punkt på grafen har tangenten lutningen \(-2\)? Ange punktens \(y\)-koordinat.'),
      [li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\)', mt(r'f^{\prime}(x)=-0{,}5\cdot12e^{-0{,}5x}=-0{,}5\cdot f(x)')),
       li(r'Sätt \(f^{\prime}(x)=-2\)', mt(r'-2=-0{,}5\cdot f(x)\quad\Rightarrow\quad f(x)=4')),
       li(r'Kontroll i figuren: \(y=4\) strax efter \(x=2\)', p('Tangenten där sjunker två enheter för varje steg åt höger.'))],
      r'\(y=4\)', 'Skriv derivatan som ett tal gånger f(x). Då behöver du inte bestämma x.', 4)

    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=e^{kx}\). I den punkt på grafen där \(y=5\) har tangenten lutningen \(1{,}5\).')
      + p(r'Bestäm \(k\).'),
      [li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}=k\cdot f(x)\)', mt(r'f^{\prime}(x)=k\cdot f(x)')),
       li(r'Sätt in \(f(x)=5\) och \(f^{\prime}(x)=1{,}5\)', mt(r'1{,}5=k\cdot5\quad\Rightarrow\quad k=0{,}3'))],
      r'\(k=0{,}3\)', 'Lutningen är k gånger y-koordinaten.', 0.3)

    r20 = 'Ökningstakten är hela tiden 2 % av antalet djur per år.'
    K(FP, 2, p(r'Antalet djur \(P(t)\) i en population uppfyller \(P^{\prime}(t)=0{,}02\cdot P(t)\), där \(t\) är tiden i år.')
      + p('Vilket påstående stämmer?'),
      [li(r'Derivatan \(P^{\prime}(t)\) är ökningstakten i djur per år', p('Den är 0,02 = 2 % av antalet djur just då.')),
       li(r'Ökningstakten växer med populationen eftersom \(P^{\prime}(t)\) är proportionell mot \(P(t)\)',
          p('Ju fler djur, desto snabbare ökar antalet.'))],
      r20, 'Läs sambandet i ord: derivatan är 0,02 gånger antalet djur.', r20, fmt='text', formaga=('begrepp',),
      alt=[('Populationen ökar med 0,02 djur per år.', 'Ökningen per år är 0,02 gånger antalet djur, inte 0,02 djur.'),
           ('Ökningen är lika stor varje år.', 'Ökningstakten växer när populationen växer, eftersom den är proportionell mot antalet.'),
           (r20, None),
           ('Populationen fördubblas varje år.', 'Här är ökningstakten bara 2 % av antalet per år. En fördubbling tar mycket längre tid.')])

    # ================================================================== nivå 3
    K(FP, 3, p(r'För funktionen \(f\) gäller att \(f(x)=Ce^{kx}\). Grafen skär \(y\)-axeln där \(y=10\), och där har tangenten '
               r'lutningen \(-4\).') + p(r'Bestäm \(f(5)\).'),
      [li(r'Skärningen med \(y\)-axeln: \(f(0)=C\)', mt('C=10')),
       li(r'Sambandet \(f^{\prime}(0)=k\cdot f(0)\)', mt(r'-4=k\cdot10\quad\Rightarrow\quad k=-0{,}4')),
       li(r'Sätt in \(x=5\) i \(f(x)=10e^{-0{,}4x}\)', mt(r'f(5)=10e^{-2}\approx1{,}35'))],
      r'\(f(5)\approx1{,}35\)', 'Vad är f(0) för Ce^(kx)? Använd sedan lutningen där för att bestämma k.', 10 * math.exp(-2),
      tol=0.005, mr=True, formaga=('procedur', 'problemlösning'))

    K(FP, 3, p(r'En bakteriekultur växer så att \(N^{\prime}(t)=k\cdot N(t)\), där \(N(t)\) är antalet bakterier och \(t\) är tiden i '
               r'timmar. När det finns 4000 bakterier ökar antalet med 600 per timme.')
      + p('Hur lång tid tar det för antalet bakterier att fördubblas?'),
      [li(r'Bestäm \(k\) ur \(N^{\prime}(t)=k\cdot N(t)\)', mt(r'600=k\cdot4000\quad\Rightarrow\quad k=0{,}15')),
       li(r'Sambandet \(N^{\prime}=0{,}15N\) ger \(N(t)=N_0e^{0{,}15t}\)', p(r'\(N_0\) är antalet från början.')),
       li(r'Fördubbling: \(N_0e^{0{,}15t}=2N_0\)', al(r'e^{0{,}15t}=2', r'0{,}15t=\ln2', r't=\frac{\ln2}{0{,}15}\approx4{,}6'))],
      'Det tar 4,6 timmar.', 'Bestäm k. Vilken funktion N(t) har derivatan k·N(t)?', math.log(2) / 0.15, tol=0.03, enhet='h', mr=True,
      formaga=('problemlösning', 'procedur'))

    P = H.Plot(-1, 5, 0, 14, 340, 300, 40, 18, 18, 40)
    P.axlar(range(-1, 6), range(0, 15, 2), 'x', 'y')
    P.kurva(lambda x: 3 * math.exp(math.log(4) / 4 * x), -1, 4.8, BLA)
    P.punkt(0, 3, 'A', dx=8, dy=-8)
    P.punkt(4, 12, 'B', dx=-18, dy=-8)
    P.streck(0, 12, 4, 12)
    P.streck(4, 0, 4, 12)
    P.text(0.4, 13.0, 'y = f(x)', BLA, 14, 'start', True)
    K(FG, 3, p(r'Figuren visar grafen till \(f(x)=Ce^{kx}\). Grafen går genom punkterna \(A(0,\,3)\) och \(B(4,\,12)\).')
      + P.svg('En växande exponentialkurva genom A(0, 3) och B(4, 12)')
      + p(r'Bestäm tangentens lutning i \(B\).'),
      [li(r'Sätt in \(A\): \(f(0)=C\)', mt('C=3')),
       li(r'Sätt in \(B\): \(3e^{4k}=12\)', al(r'e^{4k}=4', r'4k=\ln4', r'k=\frac{\ln4}{4}\approx0{,}347')),
       li(r'Sambandet \(f^{\prime}(x)=k\cdot f(x)\) i \(B\)', mt(r'f^{\prime}(4)=\frac{\ln4}{4}\cdot12=3\ln4\approx4{,}16'))],
      r'\(3\ln4\approx4{,}16\)', 'Bestäm C och k med hjälp av de två punkterna. Lutningen i B är k gånger 12.', 3 * math.log(4),
      tol=0.01, mr=True, formaga=('procedur', 'problemlösning'))

    K(FP, 3, p(r'En funktion uppfyller \(f^{\prime}(x)=0{,}5\cdot f(x)\), och grafen går genom punkten \(P(4,\,6)\).')
      + p(r'I vilken punkt skär tangenten i \(P\) \(y\)-axeln? Ange \(y\)-koordinaten.'),
      [li(r'Lutningen i \(P\): \(f^{\prime}(4)=0{,}5\cdot f(4)\)', mt(r'f^{\prime}(4)=0{,}5\cdot6=3')),
       li(r'Tangenten \(y=3x+m\) går genom \(P(4,\,6)\)', al(r'6=3\cdot4+m', r'm=-6'))],
      r'\(y=-6\)', 'Bestäm tangentens lutning i P. Skriv sedan tangentens ekvation y = kx + m.', -6, formaga=('procedur', 'problemlösning'))

    r25 = r'\(f(x)=e^{3x}+e^{3x+1}\)'
    K(FP, 3, p(r'För vilken av funktionerna gäller att \(f^{\prime}(x)=3\cdot f(x)\) för alla \(x\)?'),
      [li(r'Potenslagen \(e^{3x+1}=e\cdot e^{3x}\)', mt(r'f(x)=e^{3x}+e\cdot e^{3x}=(1+e)e^{3x}')),
       li(r'Derivatan av \(Ce^{3x}\) är \(3Ce^{3x}\)', mt(r'f^{\prime}(x)=3(1+e)e^{3x}=3f(x)'))],
      r25, 'Derivera varje funktion och jämför med 3 gånger funktionen. Skriv om e^(3x+1) med en potenslag.', r25, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[(r'\(f(x)=e^{3x}+3\)', r'\(f^{\prime}(x)=3e^{3x}\), men \(3f(x)=3e^{3x}+9\).'),
           (r'\(f(x)=3e^{x}\)', r'\(f^{\prime}(x)=3e^{x}=f(x)\). Derivatan är lika med funktionen, inte tre gånger den.'),
           (r25, None),
           (r'\(f(x)=x^3\)', r'\(f^{\prime}(x)=3x^2\), men \(3f(x)=3x^3\).')])

    K(FP, 3, p(r'För funktionen \(f\) gäller att \(f(x)=12\cdot b^x\), där \(b\gt0\), och att \(f^{\prime}(x)=0{,}25\cdot f(x)\).')
      + p(r'Bestäm \(b\).'),
      [li(r'Sambandet \(f^{\prime}(x)=0{,}25\cdot f(x)\) med \(f(0)=12\) ger \(f(x)=12e^{0{,}25x}\)',
          p(r'Funktionen \(Ce^{0{,}25x}\) har derivatan \(0{,}25\cdot Ce^{0{,}25x}\).')),
       li(r'Potenslagen \(e^{0{,}25x}=\left(e^{0{,}25}\right)^x\)', mt(r'12\cdot b^x=12\cdot\left(e^{0{,}25}\right)^x\quad\Rightarrow\quad b=e^{0{,}25}\approx1{,}28'))],
      r'\(b=e^{0{,}25}\approx1{,}28\)', 'Skriv funktionen som 12e^(kx). Vilket tal b ger samma sak som e^(0,25x)?', math.exp(0.25),
      tol=0.005, mr=True, formaga=('procedur', 'problemlösning'))

    K(FG, 3, p(r'Ett glas varm dryck svalnar i ett rum. I tabellen visas skillnaden \(D\) mellan dryckens och rummets temperatur '
               r'och hur snabbt skillnaden ändras, \(D^{\prime}\), vid tre tidpunkter. Det gäller att \(D^{\prime}(t)=k\cdot D(t)\).')
      + tabell([(r'\(t\) (min)', ['0', '10', '20']), (r'\(D\) (°C)', ['60', '40,2', '27,0']),
                (r'\(D^{\prime}\) (°C/min)', ['−2,40', '−1,61', '−1,08'])])
      + p('Hur snabbt minskar skillnaden när den är 15 °C?'),
      [li(r'Bestäm \(k=\frac{D^{\prime}}{D}\) ur tabellen', mt(r'k=\frac{-2{,}40}{60}=-0{,}04')),
       li(r'Sätt in \(D=15\) i \(D^{\prime}(t)=-0{,}04\cdot D(t)\)', mt(r'D^{\prime}=-0{,}04\cdot15=-0{,}6')),
       li('Minustecknet betyder att skillnaden minskar', p('Skillnaden minskar med 0,6 °C per minut.'))],
      '0,6 °C per minut', 'Bestäm k ur en kolumn i tabellen. Använd sedan sambandet med D = 15.', 0.6, enhet='°C/min',
      formaga=('procedur', 'begrepp'))

    # ================================================================== nivå 4
    K(FP, 4, p(r'Grafen till \(f(x)=Ce^{kx}\) går genom punkten \((1,\,6)\), och där har grafen lutningen 3.') + p(r'Bestäm \(C\).'),
      [li(r'Sambandet \(f^{\prime}(1)=k\cdot f(1)\)', mt(r'3=k\cdot6\quad\Rightarrow\quad k=0{,}5')),
       li(r'Sätt in punkten \((1,\,6)\) i \(f(x)=Ce^{0{,}5x}\)', al(r'6=Ce^{0{,}5}', r'C=\frac{6}{e^{0{,}5}}\approx3{,}64'))],
      r'\(C=6e^{-0{,}5}\approx3{,}64\)', 'Lutningen är k gånger funktionsvärdet. Bestäm k först.', 6 * math.exp(-0.5), tol=0.005, mr=True,
      formaga=('procedur', 'problemlösning'))

    K(FP, 4, p(r'För funktionen \(f(x)=Ce^{kx}\) är tangentens lutning 2 där \(x=1\) och 18 där \(x=5\).') + p(r'Bestäm \(f(3)\).'),
      [li(r'Derivatan \(f^{\prime}(x)=kCe^{kx}\): dela de två lutningarna', mt(r'\frac{f^{\prime}(5)}{f^{\prime}(1)}=e^{4k}=\frac{18}{2}=9')),
       li(r'Lös ut \(k\)', al(r'4k=\ln9', r'k=\frac{\ln9}{4}=\frac{\ln3}{2}\approx0{,}549')),
       li(r'Lutningen där \(x=3\): \(f^{\prime}(3)=f^{\prime}(1)\cdot e^{2k}\)', mt(r'f^{\prime}(3)=2\cdot e^{\ln3}=2\cdot3=6')),
       li(r'Sambandet \(f(3)=\frac{f^{\prime}(3)}{k}\)', mt(r'f(3)=\frac{6}{\frac{\ln3}{2}}=\frac{12}{\ln3}\approx10{,}9'))],
      r'\(f(3)=\frac{12}{\ln3}\approx10{,}9\)', 'Dela den ena lutningen med den andra. Då försvinner C.', 12 / math.log(3), tol=0.02,
      mr=True, formaga=('problemlösning', 'procedur'))

    K(FP, 4, p(r'En patient får en dos på 200 mg av ett läkemedel. Mängden läkemedel i kroppen minskar så att '
               r'\(L^{\prime}(t)=-0{,}2\cdot L(t)\), där \(L(t)\) är mängden i mg och \(t\) är tiden i timmar efter dosen. '
               r'Patienten ska få en ny dos när mängden har sjunkit till 50 mg.')
      + p('Efter hur lång tid ska patienten få den nya dosen?'),
      [li(r'Sambandet \(L^{\prime}=-0{,}2L\) och \(L(0)=200\) ger \(L(t)=200e^{-0{,}2t}\)',
          p(r'Funktionen \(Ce^{kt}\) har derivatan \(k\cdot Ce^{kt}\).')),
       li(r'Sätt \(L(t)=50\)', al(r'200e^{-0{,}2t}=50', r'e^{-0{,}2t}=0{,}25', r'-0{,}2t=\ln0{,}25', r't=\frac{\ln0{,}25}{-0{,}2}\approx6{,}9'))],
      'Efter 6,9 timmar.', 'Vilken funktion L(t) har derivatan −0,2·L(t) och värdet 200 när t = 0?', math.log(4) / 0.2, tol=0.03,
      enhet='h', mr=True, formaga=('problemlösning', 'procedur'))

    P = H.Plot(-3, 4, 0, 10, 360, 290, 40, 18, 18, 40)
    P.axlar(range(-3, 5), range(0, 11, 2), 'x', 'y')
    P.kurva(lambda x: 2 * math.exp(0.4 * x), -3, 4, BLA)
    P.kurva(lambda x: 0.8 * (x + 2.5), -2.5, 2.5, ORA, 2.2)
    P.punkt(0, 2, 'P', dx=8, dy=14)
    P.punkt(-2.5, 0, '', color=ORA)
    P.text(1.6, 8.4, 'y = f(x)', BLA, 14, 'start', True)
    K(FG, 4, p(r'Figuren visar grafen till en funktion \(f\) som uppfyller \(f^{\prime}(x)=k\cdot f(x)\), och tangenten i punkten '
               r'\(P(0,\,2)\). Tangenten skär \(x\)-axeln där \(x=-2{,}5\).')
      + P.svg('En växande kurva genom P(0, 2) och en rät tangent som rör kurvan i P och skär x-axeln i x = −2,5')
      + p(r'I vilken punkt på grafen har tangenten lutningen 5? Ange punktens \(y\)-koordinat.'),
      [li(r'Tangentens lutning i \(P\): \(\frac{\Delta y}{\Delta x}\)', mt(r'\frac{2-0}{0-(-2{,}5)}=0{,}8')),
       li(r'Sambandet \(f^{\prime}(0)=k\cdot f(0)\)', mt(r'0{,}8=k\cdot2\quad\Rightarrow\quad k=0{,}4')),
       li(r'Sätt \(f^{\prime}(x)=5\) i \(f^{\prime}(x)=0{,}4\cdot f(x)\)', mt(r'5=0{,}4\cdot f(x)\quad\Rightarrow\quad f(x)=12{,}5'))],
      r'\(y=12{,}5\)', 'Bestäm k med hjälp av tangenten i P. Lös sedan ut f(x) när lutningen är 5.', 12.5,
      formaga=('problemlösning', 'procedur'))

    K(FP, 4, p(r'Funktionen \(f\) uppfyller \(f^{\prime}(x)=k\cdot f(x)\). Det gäller att \(f(0)=4\) och \(f(3)=32\).')
      + p(r'Bestäm \(f^{\prime}(3)\).'),
      [li(r'Sambandet \(f^{\prime}=k\cdot f\) och \(f(0)=4\) ger \(f(x)=4e^{kx}\)', p(r'Funktionen \(Ce^{kx}\) har derivatan \(k\cdot Ce^{kx}\).')),
       li(r'Sätt in \(f(3)=32\)', al(r'4e^{3k}=32', r'e^{3k}=8', r'k=\frac{\ln8}{3}=\ln2\approx0{,}693')),
       li(r'Sambandet \(f^{\prime}(3)=k\cdot f(3)\)', mt(r'f^{\prime}(3)=\ln2\cdot32\approx22{,}2'))],
      r'\(f^{\prime}(3)=32\ln2\approx22{,}2\)', 'Bestäm k med de två funktionsvärdena. Derivatan i x = 3 är k gånger f(3).',
      32 * math.log(2), tol=0.02, mr=True, formaga=('problemlösning', 'procedur'))

    # ---------------------------------------------------------------- kontroller
    assert abs(50 * math.exp(-0.2) - 40.94) < 0.005 and abs(-10 * math.exp(-0.2) + 8.19) < 0.005
    assert abs(50 * math.exp(-0.4) - 33.52) < 0.005 and abs(-10 * math.exp(-0.4) + 6.70) < 0.005
    assert abs(60 * math.exp(-0.4) - 40.2) < 0.05 and abs(60 * math.exp(-0.8) - 27.0) < 0.05
    assert abs(2.4 * math.exp(-0.4) - 1.61) < 0.005 and abs(2.4 * math.exp(-0.8) - 1.08) < 0.005
    assert abs(3 * math.log(2) - 2.08) < 0.005 and abs(0.5 * math.exp(0.9 * xp) - 5) < 1e-9
    assert abs(4 * math.exp(0.2 * 0) - 4) < 1e-12 and abs(0.8 - 0.2 * 4) < 1e-12
    assert abs(2 * math.exp(0.4 * 0) * 0.4 - 0.8) < 1e-12 and abs(12 * math.exp(-0.5 * 2 * math.log(3)) - 4) < 1e-9
    k = math.log(3) / 2
    C = 2 / (k * math.exp(k))
    assert abs(k * C * math.exp(5 * k) - 18) < 1e-9 and abs(C * math.exp(3 * k) - 12 / math.log(3)) < 1e-9
    assert abs(4 * math.exp(3 * math.log(2)) - 32) < 1e-9
    assert abs(200 * math.exp(-0.2 * math.log(4) / 0.2) - 50) < 1e-9
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FP, FG} <= fam, fam
    gamla = {json.dumps(q['rättSvar']) for q in bank if q.get('omr') == OMR and q.get('svarstyp') != 'alternativ'}
    nya = [O.rutnat(q) for q in O.numrera(bank, KAP, bygg())]
    for q in nya:
        if q['svarstyp'] != 'alternativ':
            assert json.dumps(q['rättSvar']) not in gamla, (q['id'], q['rättSvar'])
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:12], q['svarstyp'], str(q['rättSvar'])[:30])
    svar = [json.dumps(q['rättSvar']) for q in nya if q['svarstyp'] != 'alternativ']
    assert len(svar) == len(set(svar)), 'dubblettsvar bland de nya'
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
