"""Påfyllnad Ma3c trig_ekvationer (7 december 2026), omgång 8 i den löpande Ma3c-påfyllnaden.

Området hade 22 kort på nivå 1–2 och bara ett kort på nivå 4. Många var samma ekvation (sin x = 1/2 finns i 4.31,
4.426 och 4.477), och det fanns nästan inga sammanhang. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11,
nivå 3: 5, nivå 4: 4) i det gamla delmomentet och ett nytt delmoment med sammanhang: ramp, stege, robotarm,
solpanel, pariserhjul, klocka, karusell och boj. Allt i grader och i intervallet 0° ≤ x < 360° som i Ma3c.

  Lösa trigonometriska ekvationer 20    Trigonometriska ekvationer i sammanhang 12

Alla svar räknas om här. Logg: agent/MA3_TRIG_EKVATIONER_2026-12-07.md.

  python tools/bygg-ma3-trig-ekvationer-2026-12-07.py [--skriv]
"""
import importlib.util
import math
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
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD, GRA, INK, tt, linje, polygon, cirkel, Plot  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 trig_ekvationer 2026-12-07'
OMR = 'trig_ekvationer'
K1C = ['1c']
FL, FS = 'Lösa trigonometriska ekvationer', 'Trigonometriska ekvationer i sammanhang'
INT = r'\(0^\circ\le x\lt360^\circ\)'
VINT = r'\(0^\circ\le v\lt360^\circ\)'
SIN = r'Enhetscirkeln: \(\sin v\) är y-koordinaten, och \(\sin(180^\circ-v)=\sin v\)'
COS = r'Enhetscirkeln: \(\cos v\) är x-koordinaten, och \(\cos(360^\circ-v)=\cos v\)'
DEC = 'Svara med en decimal.'
S, C, AS, AC = (lambda v: math.sin(math.radians(v))), (lambda v: math.cos(math.radians(v))), \
    (lambda y: math.degrees(math.asin(y))), (lambda x: math.degrees(math.acos(x)))


def r1(v):
    return round(v + 1e-9, 1)


def sinusgraf(niva, label, los=()):
    P = Plot(0, 360, -1.3, 1.3, W=440, H=230).axlar(xt=range(30, 361, 30), yt=(-1, -0.5, 0.5, 1), siffror=False)
    P.streck(0, niva, 360, niva, ROD, 2, '7 5')
    P.kurva(S)
    for v in range(30, 361, 30):
        P.ut.append(tt(P.X(v), P.Y(0) + 17, str(v), 12, halo=True))
    for v in (-1, -0.5, 0.5, 1):
        P.ut.append(tt(P.X(0) - 7, P.Y(v) + 4.5, H.tal(v), 12, 'end', halo=True))
    P.text(352, 1.12, 'y = sin x', BLA, 13, 'end')
    P.text(8, niva - 0.22, f'y = {H.tal(niva)}', ROD, 13, 'start')
    for v in los:
        P.punkt(v, niva)
    return P.svg(label)


def ramp():
    W, Hh = 340, 170
    A, B, Cc = (40, 140), (290, 140), (290, 50)
    b = polygon([A, B, Cc], '#edf4f8', INK, 2)
    b += linje(278, 140, 278, 128, INK, 1.4) + linje(278, 128, 290, 128, INK, 1.4)
    b += O.vinkelbage(A[0], A[1], 46, 0, math.degrees(math.atan2(90, 250)))
    b += tt(92, 133, 'v', 15, italic=True)
    b += tt(160, 84, '6 m', 15)
    b += tt(300, 100, 'höjd', 14, 'start', GRA)
    return H.svg(W, Hh, b, 'En ramp som är 6 m lång och lutar vinkeln v mot marken. Rampens höjd är markerad vid den övre änden.')


def stege():
    W, Hh = 300, 230
    b = linje(220, 20, 220, 200, INK, 4) + linje(30, 200, 260, 200, INK, 3)
    b += linje(110, 200, 220, 30, ORA, 5)
    b += O.vinkelbage(110, 200, 34, 0, math.degrees(math.atan2(170, 110)))
    b += tt(150, 190, 'v', 15, italic=True)
    b += tt(150, 105, '5 m', 15, 'end')
    b += linje(110, 214, 220, 214, GRA, 1.4) + linje(110, 208, 110, 220, GRA, 1.4) + linje(220, 208, 220, 220, GRA, 1.4)
    b += tt(165, 228, 'avstånd till väggen', 13, fill=GRA)
    b += tt(232, 40, 'vägg', 13, 'start', GRA)
    return H.svg(W, Hh + 6, b, 'En 5 m lång stege lutar mot en vägg och bildar vinkeln v med marken. Avståndet från stegens fot till väggen är markerat.')


def hjul():
    W, Hh = 300, 250
    cx, cy, r = 150, 120, 90
    v = 130
    gx, gy = cx + r * math.sin(math.radians(v)), cy + r * math.cos(math.radians(v))
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLA}" stroke-width="2.4"/>'
    b += linje(20, 232, 280, 232, INK, 3) + tt(270, 226, 'marken', 13, 'end', GRA)
    b += linje(cx, cy, cx, cy + r, GRA, 1.6, '5 4') + linje(cx, cy, gx, gy, INK, 2)
    b += O.ringbit(cx, cy, 28, 270, 270 + v, INK, 1.6, None, 40)
    b += tt(cx + 30, cy + 12, 'v', 15, 'start', italic=True)
    b += cirkel(cx, cy, 4, INK) + cirkel(gx, gy, 7, ORA) + cirkel(cx, cy + r, 4, GRA)
    b += tt(gx + 12, gy + 5, 'gondol', 13, 'start', ORA)
    b += linje(cx - 112, cy, cx - 112, 232, GRA, 1.4) + tt(cx - 118, (cy + 232) / 2, '20 m', 13, 'end', GRA)
    b += linje(cx - 118, cy, cx - 106, cy, GRA, 1.4) + linje(cx - 118, 232, cx - 106, 232, GRA, 1.4)
    b += tt((cx + gx) / 2 - 6, (cy + gy) / 2 - 8, '16 m', 13, 'end', GRA)
    return H.svg(W, Hh, b, 'Ett pariserhjul med radien 16 m och centrum 20 m över marken. Vinkeln v räknas från det lägsta läget.')


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        kw.setdefault('fmt', 'grader')
        if kw.get('mangd') is None and kw.get('alt') is None and kw['fmt'] == 'grader' and isinstance(ratt, (int, float)) and ratt != int(ratt):
            kw.setdefault('tol', 0.05)
        if kw.get('mangd') and any(x != int(x) for x in ratt):
            kw.setdefault('tol', 0.05)
        kw.setdefault('tol', 0)
        q = O.kort(OMR, 4, K1C, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    assert r1(S(210)) == -0.5 and r1(S(330)) == -0.5
    K(FL, 1, p(r'Figuren visar grafen till \(y=\sin x\) och linjen \(y=-0{,}5\).')
      + sinusgraf(-0.5, 'Grafen till y = sin x för x från 0 till 360 grader och den streckade linjen y = −0,5')
      + p(r'Lös ekvationen \(\sin x=-0{,}5\) för ' + INT + ' med hjälp av figuren.'),
      [li(r'Lösningarna är x-koordinaterna där kurvan skär linjen \(y=-0{,}5\)',
          sinusgraf(-0.5, 'Skärningspunkterna mellan y = sin x och y = −0,5 vid x = 210 och x = 330', (210, 330))),
       li('Läs av skärningspunkterna', mt(r'x=210^\circ\quad\text{och}\quad x=330^\circ')),
       li(r'Kontroll med enhetscirkeln: \(\sin30^\circ=0{,}5\)', p(r'Minustecknet ger tredje och fjärde kvadranten: \(180^\circ+30^\circ\) och \(360^\circ-30^\circ\).'))],
      r'\(x=210^\circ\) och \(x=330^\circ\)', 'Leta upp var kurvan och den streckade linjen möts. Varje ruta är 30°.', [210, 330],
      mangd='x', formaga=('procedur', 'begrepp'))

    K(FL, 1, p(r'Lös ekvationen \(\sin x=1\) för ' + INT + '.'),
      [li(SIN, p(r'Punkten på enhetscirkeln ska ha y-koordinaten 1.')),
       li(r'Bara den översta punkten \((0,\,1)\) har y-koordinaten 1', mt(r'x=90^\circ'))],
      r'\(x=90^\circ\)', 'Vilken punkt på enhetscirkeln ligger högst upp?', 90)

    K(FL, 1, p(r'Bestäm alla vinklar \(x\), där ' + INT + r', för vilka \(\sin x=0\).'),
      [li(SIN, p(r'Punkterna ska ligga på x-axeln.')),
       li(r'Enhetscirkeln skär x-axeln i \((1,\,0)\) och \((-1,\,0)\)', mt(r'x=0^\circ\quad\text{och}\quad x=180^\circ')),
       li(r'\(360^\circ\) räknas inte', p('Intervallet slutar strax före 360°, och 360° är samma punkt som 0°.'))],
      r'\(x=0^\circ\) och \(x=180^\circ\)', 'Var på enhetscirkeln är y-koordinaten noll?', [0, 180], mangd='x')

    K(FL, 1, p(r'Hur många lösningar har ekvationen \(\sin x=0{,}3\) för ' + INT + '?'),
      [li(SIN, p(r'Linjen \(y=0{,}3\) skär enhetscirkeln i två punkter, en i första och en i andra kvadranten.')),
       li(r'Två vinklar: \(v\) och \(180^\circ-v\)', mt(r'x\approx17{,}5^\circ\quad\text{och}\quad x\approx162{,}5^\circ'))],
      'Ekvationen har två lösningar.', 'Rita linjen y = 0,3 i enhetscirkeln. Hur många gånger skär den cirkeln?', 2,
      fmt='numeriskt', formaga=('begrepp',))

    K(FL, 1, p(r'Hur många lösningar har ekvationen \(\sin x=2\)?'),
      [li(r'Värdemängd: \(-1\le\sin x\le1\)', p('Sinus är y-koordinaten för en punkt på enhetscirkeln, och den ligger alltid mellan −1 och 1.')),
       li(r'\(2\gt1\)', p('Det finns ingen vinkel där sinus är 2.'))],
      'Ekvationen har ingen lösning.', 'Vilka värden kan sin x anta?', 0, fmt='numeriskt', formaga=('begrepp',))

    K(FL, 1, p(r'För vilken vinkel \(x\) i intervallet ' + INT + r' är \(\cos x=-1\)?'),
      [li(COS, p(r'Punkten ska ha x-koordinaten \(-1\).')),
       li(r'Bara punkten \((-1,\,0)\) längst till vänster', mt(r'x=180^\circ'))],
      r'\(x=180^\circ\)', 'Vilken punkt på enhetscirkeln ligger längst till vänster?', 180)

    r7 = r'\(\sin x=0{,}5\)'
    K(FL, 1, p(r'Vilken ekvation har lösningarna \(x=30^\circ\) och \(x=150^\circ\) för ' + INT + '?'),
      [li(r'\(\sin30^\circ=0{,}5\)', p(r'Och \(\sin150^\circ=\sin(180^\circ-30^\circ)=0{,}5\).')),
       li('Pröva de andra ekvationerna', p(r'\(\cos x=0{,}5\) ger 60° och 300°, \(\sin x=-0{,}5\) ger 210° och 330° och \(\cos x=-0{,}5\) ger 120° och 240°.'))],
      r7, 'Sätt in 30° och 150° i de olika ekvationerna.', r7, fmt='text', formaga=('begrepp',),
      alt=[(r'\(\cos x=0{,}5\)', r'Den har lösningarna \(60^\circ\) och \(300^\circ\).'), (r7, None),
           (r'\(\sin x=-0{,}5\)', r'Sinus är positiv i andra kvadranten, så \(150^\circ\) passar inte.'),
           (r'\(\cos x=-0{,}5\)', r'\(\cos30^\circ\) är positiv, så \(30^\circ\) passar inte.')])

    assert r1(6 * S(30)) == 3
    K(FS, 1, p(r'En ramp är 6 m lång. Rampens höjd är \(6\sin v\) meter, där \(v\) är vinkeln mellan rampen och marken.') + ramp()
      + p(r'Vid vilken vinkel \(v\) är höjden 3 m?'),
      [li(r'Ställ upp ekvationen \(6\sin v=3\)', mt(r'\sin v=0{,}5')),
       li(r'\(\sin30^\circ=0{,}5\)', p(r'En ramp lutar mindre än \(90^\circ\), så bara \(v=30^\circ\) är möjlig.'))],
      r'\(v=30^\circ\)', 'Sätt höjden 6 sin v lika med 3 och dela båda leden med 6. Vilken spetsig vinkel har sinusvärdet 0,5?', 30, formaga=('procedur', 'modellering'))

    K(FS, 1, p(r'En 5 m lång stege lutar mot en vägg. Avståndet från stegens fot till väggen är \(5\cos v\) meter, där \(v\) är vinkeln mellan stegen och marken.')
      + stege() + p(r'Vid vilken vinkel \(v\) står foten 2,5 m från väggen?'),
      [li(r'Ställ upp ekvationen \(5\cos v=2{,}5\)', mt(r'\cos v=0{,}5')),
       li(r'\(\cos60^\circ=0{,}5\)', p(r'Vinkeln mot marken är mindre än \(90^\circ\), så \(v=60^\circ\).'))],
      r'\(v=60^\circ\)', 'Dela med 5. Vilken spetsig vinkel har cosinusvärdet 0,5?', 60, formaga=('procedur', 'modellering'))

    K(FS, 1, p(r'En robotarm är 40 cm lång och vrids runt en led. Armens spets är \(40\sin v\) cm ovanför leden, där \(v\) är vridningsvinkeln.')
      + p(r'För vilka vinklar ' + VINT + ' är spetsen 20 cm ovanför leden?'),
      [li(r'Ställ upp ekvationen \(40\sin v=20\)', mt(r'\sin v=0{,}5')),
       li(SIN, mt(r'v=30^\circ\quad\text{och}\quad v=180^\circ-30^\circ=150^\circ'))],
      r'\(v=30^\circ\) och \(v=150^\circ\)', 'Armen kan peka snett uppåt åt höger eller åt vänster. Båda ger samma höjd.', [30, 150],
      mangd='v', formaga=('procedur', 'modellering'))

    v4 = AS(0.8)
    assert r1(v4) == 53.1
    K(FS, 1, p(r'En solpanel ger effekten \(P(v)=300\sin v\) watt, där \(v\) är solens höjd över horisonten i grader.')
      + p('Vid vilken solhöjd ger panelen 240 W?'),
      [li(r'Ställ upp ekvationen \(300\sin v=240\)', mt(r'\sin v=0{,}8')),
       li(r'Räknaren: \(v=\sin^{-1}0{,}8\)', mt(r'v\approx53{,}1^\circ')),
       li(r'Solhöjden ligger mellan \(0^\circ\) och \(90^\circ\)', p(r'Vinkeln \(180^\circ-53{,}1^\circ\) är ingen solhöjd.'))],
      r'\(v\approx53{,}1^\circ\)', 'Dela med 300 och använd sin⁻¹ på räknaren.', r1(v4), mr=True, kg=DEC,
      formaga=('procedur', 'modellering'))

    K(FS, 1, p(r'En gondol i ett pariserhjul är \(h(v)=20-16\cos v\) meter över marken, där \(v\) är hur många grader hjulet har vridit sig sedan gondolen var längst ner.')
      + p(r'För vilken vinkel ' + VINT + ' är gondolen högst upp?'),
      [li(r'\(h(v)\) är störst när \(\cos v\) är minst', p(r'Termen \(-16\cos v\) blir störst när \(\cos v=-1\).')),
       li(r'\(\cos v=-1\) ger \(v=180^\circ\)', mt(r'h(180^\circ)=20-16\cdot(-1)=36\text{ m}'))],
      r'\(v=180^\circ\)', 'När är 20 − 16 cos v som störst? Vilket är det minsta värdet cos v kan ha?', 180,
      formaga=('begrepp', 'modellering'))

    # ================================================================== nivå 2
    v = AS(0.8)
    assert r1(180 + v) == 233.1 and r1(360 - v) == 306.9
    K(FL, 2, p(r'Ekvationen \(\sin x=-0{,}8\) har lösningen \(x\approx233{,}1^\circ\).') + p(r'Bestäm den andra lösningen för ' + INT + '.'),
      [li(r'Referensvinkeln: \(233{,}1^\circ-180^\circ=53{,}1^\circ\)', p(r'Negativ sinus ger tredje och fjärde kvadranten.')),
       li(r'Fjärde kvadranten: \(360^\circ-53{,}1^\circ\)', mt(r'x\approx306{,}9^\circ'))],
      r'\(x\approx306{,}9^\circ\)', 'Hur långt efter 180° ligger 233,1°? Den andra lösningen ligger lika långt före 360°.', 306.9, kg=DEC)

    K(FL, 2, p(r'Lös ekvationen \(3\sin x=-3\) för ' + INT + '.'),
      [li(r'Dela båda leden med 3', mt(r'\sin x=-1')),
       li(r'Bara den nedersta punkten \((0,\,-1)\) på enhetscirkeln', mt(r'x=270^\circ'))],
      r'\(x=270^\circ\)', 'Dela med 3. Vilken punkt på enhetscirkeln har y-koordinaten −1?', 270)

    v = AS(0.45)
    assert r1(v) == 26.7 and r1(180 - v) == 153.3
    K(FL, 2, p(r'Lös ekvationen \(\sin x=0{,}45\) för ' + INT + '.'),
      [li(r'Räknaren: \(x=\sin^{-1}0{,}45\)', mt(r'x\approx26{,}7^\circ')),
       li(SIN, mt(r'x\approx180^\circ-26{,}7^\circ=153{,}3^\circ'))],
      r'\(x\approx26{,}7^\circ\) och \(x\approx153{,}3^\circ\)', 'Räknaren ger en lösning. Var finns den andra punkten med samma y-koordinat?',
      [r1(v), r1(180 - v)], mangd='x', mr=True, kg=DEC)

    v = AC(-0.25)
    assert r1(v) == 104.5 and r1(360 - v) == 255.5
    K(FL, 2, p(r'Lös ekvationen \(\cos x=-0{,}25\) för ' + INT + '.'),
      [li(r'Räknaren: \(x=\cos^{-1}(-0{,}25)\)', mt(r'x\approx104{,}5^\circ')),
       li(COS, mt(r'x\approx360^\circ-104{,}5^\circ=255{,}5^\circ'))],
      r'\(x\approx104{,}5^\circ\) och \(x\approx255{,}5^\circ\)', 'Räknaren ger en lösning i andra kvadranten. Spegla i x-axeln.',
      [r1(v), r1(360 - v)], mangd='x', mr=True, kg=DEC)

    assert abs(C(30) - math.sqrt(3) / 2) < 1e-12
    K(FL, 2, p(r'Lös ekvationen \(2\cos x=\sqrt3\) för ' + INT + '.'),
      [li(r'Dela båda leden med 2', mt(r'\cos x=\frac{\sqrt3}{2}')),
       li(r'Exakt värde: \(\cos30^\circ=\frac{\sqrt3}{2}\)', mt(r'x=30^\circ')),
       li(COS, mt(r'x=360^\circ-30^\circ=330^\circ'))],
      r'\(x=30^\circ\) och \(x=330^\circ\)', 'Lös ut cos x. Vilken vinkel i tabellen över exakta värden har cosinusvärdet √3/2?', [30, 330],
      mangd='x')

    r12 = r'Lösningen \(x=150^\circ\) saknas.'
    K(FL, 2, p(r'Elsa löser ekvationen \(\sin x=0{,}5\) för ' + INT + r' och svarar \(x=30^\circ\).') + p('Vad är fel med svaret?'),
      [li(SIN, p(r'Två punkter på enhetscirkeln har y-koordinaten 0,5.')),
       li(r'Den andra lösningen: \(180^\circ-30^\circ\)', mt(r'x=150^\circ'))],
      r12, 'Rita linjen y = 0,5 i enhetscirkeln. Hur många skärningspunkter finns?', r12, fmt='text', formaga=('resonemang', 'begrepp'),
      alt=[(r'Lösningen \(x=330^\circ\) saknas.', r'\(\sin330^\circ=-0{,}5\), inte 0,5.'),
           (r'Lösningen \(x=210^\circ\) saknas.', r'\(\sin210^\circ=-0{,}5\), inte 0,5.'),
           (r12, None),
           ('Inget, svaret är fullständigt.', r'Sinus är positiv i både första och andra kvadranten, så det finns två lösningar.')])

    assert abs(S(160) - S(20)) < 1e-12
    K(FL, 2, p(r'Lös ekvationen \(\sin x=\sin20^\circ\) för ' + INT + '.'),
      [li(r'En lösning syns direkt', mt(r'x=20^\circ')),
       li(SIN, mt(r'x=180^\circ-20^\circ=160^\circ'))],
      r'\(x=20^\circ\) och \(x=160^\circ\)', 'Du behöver inte räkna ut sin 20°. Vilken annan vinkel har samma sinusvärde?', [20, 160],
      mangd='x', formaga=('begrepp', 'procedur'))

    K(FS, 2, p(r'Minutvisaren på en klocka är 10 cm lång. Spetsen är \(10\cos v\) cm ovanför klockans mittpunkt, där \(v\) är hur många grader visaren har vridit sig från läget klockan 12.')
      + p(r'För vilka vinklar ' + VINT + ' är spetsen 5 cm under mittpunkten?'),
      [li(r'Under mittpunkten betyder höjden \(-5\) cm', mt(r'10\cos v=-5\quad\Rightarrow\quad\cos v=-0{,}5')),
       li(r'\(\cos60^\circ=0{,}5\), och negativ cosinus ger andra och tredje kvadranten', mt(r'v=180^\circ-60^\circ=120^\circ\quad\text{och}\quad v=180^\circ+60^\circ=240^\circ')),
       li('Vad vinklarna betyder', p('Visaren vrider sig 6° per minut, så det är 20 och 40 minuter över hel timme.'))],
      r'\(v=120^\circ\) och \(v=240^\circ\)', 'Under mittpunkten betyder ett negativt värde. Vilka vinklar har cos v = −0,5?', [120, 240],
      mangd='v', formaga=('procedur', 'modellering'))

    v = AC(0.7)
    assert r1(v) == 45.6 and r1(360 - v) == 314.4
    K(FS, 2, p(r'En häst i en karusell åker runt i en cirkel med radien 6 m. Hästen är \(6\cos v\) meter öster om karusellens mittpunkt, där \(v\) är vridningsvinkeln.')
      + p(r'För vilka vinklar ' + VINT + ' är hästen 4,2 m öster om mittpunkten?'),
      [li(r'Ställ upp ekvationen \(6\cos v=4{,}2\)', mt(r'\cos v=0{,}7')),
       li(r'Räknaren: \(v=\cos^{-1}0{,}7\)', mt(r'v\approx45{,}6^\circ')),
       li(COS, mt(r'v\approx360^\circ-45{,}6^\circ=314{,}4^\circ'))],
      r'\(v\approx45{,}6^\circ\) och \(v\approx314{,}4^\circ\)', 'Hästen passerar samma avstånd österut två gånger per varv.',
      [r1(v), r1(360 - v)], mangd='v', mr=True, kg=DEC, formaga=('procedur', 'modellering'))

    v = AC(-0.75)
    assert r1(v) == 138.6 and r1(360 - v) == 221.4 and abs(25 - 20 * C(v) - 40) < 1e-9
    K(FS, 2, p(r'En gondol i ett annat pariserhjul är \(h(v)=25-20\cos v\) meter över marken, där \(v\) är hur många grader hjulet har vridit sig sedan gondolen var längst ner.')
      + p(r'För vilka vinklar ' + VINT + ' är gondolen 40 m över marken?'),
      [li(r'Ställ upp ekvationen \(25-20\cos v=40\)', al(r'-20\cos v=15', r'\cos v=-0{,}75')),
       li(r'Räknaren: \(v=\cos^{-1}(-0{,}75)\)', mt(r'v\approx138{,}6^\circ')),
       li(COS, mt(r'v\approx360^\circ-138{,}6^\circ=221{,}4^\circ'))],
      r'\(v\approx138{,}6^\circ\) och \(v\approx221{,}4^\circ\)', 'Lös ut cos v. Var noga med tecknet när du delar med −20.',
      [r1(v), r1(360 - v)], mangd='v', mr=True, kg=DEC, formaga=('procedur', 'modellering'))

    v = AS(0.75)
    assert r1(180 + v) == 228.6 and r1(360 - v) == 311.4
    K(FS, 2, p(r'En boj guppar i vågorna. Bojen är \(0{,}8\sin v\) meter ovanför vattnets medelnivå, där \(v\) är en vinkel som växer med tiden.')
      + p(r'För vilka vinklar ' + VINT + ' är bojen 0,6 m under medelnivån?'),
      [li(r'Under medelnivån ger ett negativt värde', mt(r'0{,}8\sin v=-0{,}6\quad\Rightarrow\quad\sin v=-0{,}75')),
       li(r'Referensvinkeln: \(\sin^{-1}0{,}75\approx48{,}6^\circ\)', p('Negativ sinus ger tredje och fjärde kvadranten.')),
       li('Tredje och fjärde kvadranten', mt(r'v\approx180^\circ+48{,}6^\circ=228{,}6^\circ\quad\text{och}\quad v\approx360^\circ-48{,}6^\circ=311{,}4^\circ'))],
      r'\(v\approx228{,}6^\circ\) och \(v\approx311{,}4^\circ\)', 'Räknaren ger en negativ vinkel för sin⁻¹(−0,75). Använd i stället referensvinkeln.',
      [r1(180 + v), r1(360 - v)], mangd='v', mr=True, kg=DEC, formaga=('procedur', 'modellering'))

    # ================================================================== nivå 3
    v = AC(-0.4)
    assert r1(v) == 113.6 and r1(360 - v) == 246.4
    K(FL, 3, p(r'Lös ekvationen \(5\cos x+3=1\) för ' + INT + '.'),
      [li(r'Lös ut \(\cos x\)', al(r'5\cos x=-2', r'\cos x=-0{,}4')),
       li(r'Räknaren: \(x=\cos^{-1}(-0{,}4)\)', mt(r'x\approx113{,}6^\circ')),
       li(COS, mt(r'x\approx360^\circ-113{,}6^\circ=246{,}4^\circ'))],
      r'\(x\approx113{,}6^\circ\) och \(x\approx246{,}4^\circ\)', 'Lös först ut cos x som en vanlig ekvation.',
      [r1(v), r1(360 - v)], mangd='x', mr=True, kg=DEC)

    assert all(abs(S(x) - 0.5) < 1e-12 for x in (30, 150, 390, 510))
    K(FL, 3, p(r'Lös ekvationen \(\sin x=0{,}5\) för \(0^\circ\le x\lt720^\circ\).'),
      [li(r'Första varvet: \(\sin30^\circ=0{,}5\)', mt(r'x=30^\circ\quad\text{och}\quad x=150^\circ')),
       li(r'Sinus upprepar sig efter ett varv: \(\sin(x+360^\circ)=\sin x\)', mt(r'x=30^\circ+360^\circ=390^\circ\quad\text{och}\quad x=150^\circ+360^\circ=510^\circ'))],
      r'\(x=30^\circ\), \(x=150^\circ\), \(x=390^\circ\) och \(x=510^\circ\)', 'Intervallet är två varv. Vad händer efter 360°?',
      [30, 150, 390, 510], mangd='x', formaga=('procedur', 'begrepp'))

    assert abs(S(60) - C(30)) < 1e-12 and abs(S(120) - C(30)) < 1e-12
    K(FL, 3, p(r'Lös ekvationen \(\sin x=\cos30^\circ\) för ' + INT + '.'),
      [li(r'Exakt värde: \(\cos30^\circ=\frac{\sqrt3}{2}\)', mt(r'\sin x=\frac{\sqrt3}{2}')),
       li(r'\(\sin60^\circ=\frac{\sqrt3}{2}\)', mt(r'x=60^\circ')),
       li(SIN, mt(r'x=180^\circ-60^\circ=120^\circ'))],
      r'\(x=60^\circ\) och \(x=120^\circ\)', 'Skriv högerledet som ett exakt värde först.', [60, 120], mangd='x',
      formaga=('procedur', 'begrepp'))

    assert abs(20 - 16 * C(120) - 28) < 1e-9 and abs(20 - 16 * C(240) - 28) < 1e-9
    K(FS, 3, p(r'Gondolen i pariserhjulet i figuren är \(h(v)=20-16\cos v\) meter över marken, där \(v\) är hur många grader hjulet har vridit sig sedan gondolen var längst ner.')
      + hjul() + p('Hur många grader av varje varv är gondolen högre än 28 m över marken?'),
      [li(r'Gränsen: \(20-16\cos v=28\)', al(r'-16\cos v=8', r'\cos v=-0{,}5')),
       li(r'\(\cos v=-0{,}5\) ger \(v=120^\circ\) och \(v=240^\circ\)', p(r'Mellan dessa vinklar är \(\cos v\lt-0{,}5\), och då är gondolen högre än 28 m.')),
       li('Del av varvet', mt(r'240^\circ-120^\circ=120^\circ'))],
      r'Gondolen är högre än 28 m under \(120^\circ\) av varje varv.', 'Bestäm först de två vinklar där gondolen är exakt 28 m upp.', 120,
      formaga=('problemlösning', 'modellering'))

    v = AS(0.25)
    assert r1(v) == 14.5
    K(FS, 3, p(r'Rampen i figuren är 6 m lång och har höjden \(6\sin v\) meter. Höjden får vara högst 1,5 m.') + ramp()
      + p(r'Hur stor får vinkeln \(v\) mellan rampen och marken vara högst?'),
      [li(r'Gränsen: \(6\sin v=1{,}5\)', mt(r'\sin v=0{,}25')),
       li(r'Räknaren: \(v=\sin^{-1}0{,}25\)', mt(r'v\approx14{,}5^\circ')),
       li(r'Sinus växer från \(0^\circ\) till \(90^\circ\)', p(r'En mindre vinkel ger en lägre höjd, så vinkeln får vara högst \(14{,}5^\circ\).'))],
      r'Vinkeln får vara högst \(14{,}5^\circ\).', 'Bestäm vinkeln där höjden är exakt 1,5 m.', r1(v), mr=True, kg=DEC,
      formaga=('problemlösning', 'modellering'))

    # ================================================================== nivå 4
    assert all(abs(S(x) * (2 * C(x) - 1)) < 1e-12 for x in (0, 60, 180, 300))
    K(FL, 4, p(r'Lös ekvationen \(\sin x\,(2\cos x-1)=0\) för ' + INT + '.'),
      [li(r'Nollproduktmetoden: \(a\cdot b=0\) om \(a=0\) eller \(b=0\)', mt(r'\sin x=0\quad\text{eller}\quad2\cos x-1=0')),
       li(r'\(\sin x=0\)', mt(r'x=0^\circ\quad\text{och}\quad x=180^\circ')),
       li(r'\(\cos x=0{,}5\)', mt(r'x=60^\circ\quad\text{och}\quad x=360^\circ-60^\circ=300^\circ'))],
      r'\(x=0^\circ\), \(x=60^\circ\), \(x=180^\circ\) och \(x=300^\circ\)', 'En produkt är noll när någon av faktorerna är noll.',
      [0, 60, 180, 300], mangd='x', formaga=('procedur', 'problemlösning'))

    d = AS(0.8) - AS(0.5)
    assert r1(d) == 23.1
    K(FS, 4, p(r'Solpanelen ger effekten \(P(v)=300\sin v\) watt, där \(v\) är solens höjd över horisonten i grader. På morgonen stiger solen.')
      + p('Hur många grader stiger solen från att panelen ger 150 W tills den ger 240 W?'),
      [li(r'150 W: \(300\sin v=150\)', mt(r'\sin v=0{,}5\quad\Rightarrow\quad v=30^\circ')),
       li(r'240 W: \(300\sin v=240\)', mt(r'\sin v=0{,}8\quad\Rightarrow\quad v\approx53{,}13^\circ')),
       li('Skillnaden mellan solhöjderna', mt(r'53{,}13^\circ-30^\circ\approx23{,}1^\circ'))],
      r'Solen stiger \(23{,}1^\circ\).', 'Bestäm solhöjden för båda effekterna och jämför.', r1(d), mr=True, kg=DEC,
      formaga=('problemlösning', 'modellering'))

    assert abs(6 * S(150) - 3) < 1e-12 and abs(6 * S(30) - 3) < 1e-12
    q31 = K(FL, 4, p(r'Ekvationen \(a\sin x=3\) har lösningen \(x=150^\circ\).') + p(r'Bestäm konstanten \(a\) och den andra lösningen för ' + INT + '.'),
            [li(r'Sätt in \(x=150^\circ\): \(\sin150^\circ=0{,}5\)', mt(r'a\cdot0{,}5=3\quad\Rightarrow\quad a=6')),
             li(r'\(6\sin x=3\) ger \(\sin x=0{,}5\)', mt(r'x=30^\circ\quad\text{och}\quad x=150^\circ')),
             li(r'Den lösning som inte var given', mt(r'x=30^\circ'))],
            r'\(a=6\) och den andra lösningen är \(x=30^\circ\).', 'Vad är sin 150°? Sätt in det och bestäm a.', [6, 30],
            formaga=('problemlösning', 'procedur'))
    PF.ordnad(q31, [6, 30], ['a', 'x'])

    assert abs(math.tan(math.radians(225)) - 1) < 1e-12 and S(225) < 0
    K(FL, 4, p(r'För vinkeln \(x\) gäller att \(\tan x=1\) och \(\sin x\lt0\), där ' + INT + '.') + p(r'Bestäm \(x\).'),
      [li(r'Tangens: \(\tan x=\frac{\sin x}{\cos x}=1\)', p(r'Sinus och cosinus är lika, så \(x=45^\circ\) eller \(x=45^\circ+180^\circ=225^\circ\).')),
       li(r'Villkoret \(\sin x\lt0\)', p(r'\(\sin45^\circ\gt0\) men \(\sin225^\circ\lt0\).')),
       li('Bara en vinkel uppfyller båda villkoren', mt(r'x=225^\circ'))],
      r'\(x=225^\circ\)', 'När är sin x och cos x lika? Vilken av de vinklarna har negativ sinus?', 225,
      formaga=('problemlösning', 'begrepp'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 4, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:30], q.get('tolerans'), q.get('svarFormat'))
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
