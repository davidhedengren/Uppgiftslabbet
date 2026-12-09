"""Påfyllnad Ma3c trig_ekvationer (9 december 2026), omgång 34 i den löpande Ma3c-påfyllnaden.

Området hade 64 kort (22/23/14/5/0). De flesta ekvationer med exakta värden i 0° ≤ x < 360° fanns redan. Här läggs 32
handskrivna kort till: nivå 1 har 10, nivå 2 har 10, nivå 3 har 7 och nivå 4 har 5. Nytt är bland annat:

- tangensekvationer och sin x = k·cos x;
- andra intervall (0°–180°, 90°–270°, 0°–90°, 0°–540°, 0°–720° och −180°–180°);
- cos x = cos v och vinkeln i enhetscirkeln;
- ekvationer med två faktorer och med sin²x;
- sammanhang: flaggstång, lastkaj, dörr, hamn, vindkraftverk, pariserhjul, robotarm och tidvatten.

Tre kort är mängdträning med deluppgifter, där varje del har en enda lösning i intervallet. Inga svar upprepar ett
befintligt svar i området. Stilguiden och facitmallen följs.

  Lösa trigonometriska ekvationer 24    Trigonometriska ekvationer i sammanhang 8

Kurs 1c. Alla svar räknas om här. Logg: agent/MA3_TRIG_EKVATIONER_2026-12-09.md.

  python tools/bygg-ma3-trig-ekvationer-2026-12-09.py [--skriv]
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
TR = _mod('tr1207', 'bygg-ma3-trig-ekvationer-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD, tt, Plot  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 trig_ekvationer 2026-12-09'
OMR = 'trig_ekvationer'
KAP = 4
K1C = ['1c']
FL, FS = TR.FL, TR.FS
INT, VINT, SIN, COS, DEC = TR.INT, TR.VINT, TR.SIN, TR.COS, TR.DEC
TAN = r'Tangens upprepar sig efter ett halvt varv: \(\tan(x+180^\circ)=\tan x\)'
S, C, AS, AC = TR.S, TR.C, TR.AS, TR.AC
AT = lambda y: math.degrees(math.atan(y))  # noqa: E731
r1 = TR.r1


def cosgraf(xmax, niva, label):
    P = Plot(0, xmax, -1.3, 1.3, W=460, H=230).axlar(xt=range(90, xmax + 1, 90), yt=(-1, -0.5, 0.5, 1), siffror=False)
    P.streck(0, niva, xmax, niva, ROD, 2, '7 5')
    P.kurva(C)
    for v in range(90, xmax + 1, 90):
        P.ut.append(tt(P.X(v), P.Y(0) + 17, str(v), 12, halo=True))
    for v in (-1, -0.5, 0.5, 1):
        P.ut.append(tt(P.X(0) - 7, P.Y(v) + 4.5, H.tal(v), 12, 'end', halo=True))
    P.text(xmax - 8, -1.12, 'y = cos x', BLA, 13, 'end')
    P.text(xmax * 0.42, niva + 0.12, f'y = {H.tal(niva)}', ROD, 13, 'middle')
    return P.svg(label)


def sinusgraf(niva, label):
    """Som TR.sinusgraf, men etiketten för linjen står där kurvan inte är i vägen."""
    P = Plot(0, 360, -1.3, 1.3, W=440, H=230).axlar(xt=range(30, 361, 30), yt=(-1, -0.5, 0.5, 1), siffror=False)
    P.streck(0, niva, 360, niva, ROD, 2, '7 5')
    P.kurva(S)
    for v in range(30, 361, 30):
        P.ut.append(tt(P.X(v), P.Y(0) + 17, str(v), 12, halo=True))
    for v in (-1, -0.5, 0.5, 1):
        P.ut.append(tt(P.X(0) - 7, P.Y(v) + 4.5, H.tal(v), 12, 'end', halo=True))
    P.text(352, -1.2, 'y = sin x', BLA, 13, 'end')
    P.text(270, niva + 0.14, f'y = {H.tal(niva)}', ROD, 13, 'middle')
    return P.svg(label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        kw.setdefault('fmt', 'grader')
        heltal = lambda v: isinstance(v, (int, float)) and v == int(v)  # noqa: E731
        if kw.get('alt') is None:
            vals = ratt if isinstance(ratt, list) else [ratt]
            kw.setdefault('tol', 0 if all(heltal(v) for v in vals) else 0.05)
        q = O.kort(OMR, KAP, K1C, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    def DU(fam, intro, delar, led, formaga=('procedur',), mr=False, kg=None, tol=0):
        q = H.bygg('x', KAP, OMR, fam, intro, delar, formaga, mr, False, led, {}, kurs=K1C)
        q.pop('id')
        n = len(delar)
        q.update(svarFormat=['grader'] * n, tolerans=[tol] * n, tillagd=TILLAGD,
                 arbetsinsats=2 if max(d['tn'] for d in delar) <= 2 else 3)
        if all(d['poang'][1] == 0 and d['poang'][2] == 0 for d in delar):
            q['niva'] = 'E'
        if kg:
            q['kgInstruktion'] = kg
            for d in q['spelDelar']:
                d['kgInstruktion'] = kg
        U.append(q)
        return q

    def D(fraga, steg, svar, led, ratt, tn):
        return H.del_(fraga, steg, svar, led, ratt, 'E' if tn <= 2 else 'C', tn, (1, 0, 0) if tn <= 2 else (0, 1, 0), fmt='grader')

    # ================================================================== nivå 1
    I180 = r'\(0^\circ\le x\le180^\circ\)'
    DU(FL, p(r'Lös ekvationerna för ' + I180 + '.'),
       [D(r'\(\cos x=\dfrac12\)',
          [li(r'Exakt värde: \(\cos60^\circ=\frac12\)', p(r'Mellan \(0^\circ\) och \(180^\circ\) finns bara en vinkel med ett visst cosinusvärde.'))],
          r'\(x=60^\circ\)', 'Vilken vinkel i triangeln med vinklarna 30°, 60° och 90° har cosinusvärdet 1/2?', 60, 1),
        D(r'\(\cos x=-\dfrac{\sqrt2}{2}\)',
          [li(r'Exakt värde: \(\cos45^\circ=\frac{\sqrt2}{2}\)', p('Cosinus är x-koordinaten i enhetscirkeln. Ett negativt värde ger en vinkel i andra kvadranten.')),
           li(r'Spegla i \(y\)-axeln: \(\cos(180^\circ-v)=-\cos v\)', mt(r'x=180^\circ-45^\circ=135^\circ'))],
          r'\(x=135^\circ\)', 'För vilken spetsig vinkel är cosinusvärdet √2/2? Var hamnar vinkeln när cosinus är negativt?', 135, 1),
        D(r'\(2\cos x=-\sqrt3\)',
          [li(r'Dela med 2', mt(r'\cos x=-\frac{\sqrt3}{2}')),
           li(r'Spegla \(\cos30^\circ=\frac{\sqrt3}{2}\) i \(y\)-axeln: \(\cos(180^\circ-v)=-\cos v\)', mt(r'x=180^\circ-30^\circ=150^\circ'))],
          r'\(x=150^\circ\)', 'Dela först med 2. Vilken spetsig vinkel har cosinusvärdet √3/2?', 150, 2)],
       'I intervallet 0° till 180° har varje cosinusvärde bara en vinkel.')

    K(FL, 1, p(r'Vilka vinklar \(x\) i intervallet ' + INT + r' uppfyller ekvationen \(\cos x=-\dfrac{\sqrt2}{2}\)?'),
      [li(r'Exakt värde: \(\cos45^\circ=\frac{\sqrt2}{2}\)', p('Cosinusvärdet är negativt, så vinklarna ligger i andra och tredje kvadranten.')),
       li(r'Andra kvadranten: \(\cos(180^\circ-v)=-\cos v\)', mt(r'x=180^\circ-45^\circ=135^\circ')),
       li(COS, mt(r'x=360^\circ-135^\circ=225^\circ'))],
      r'\(x=135^\circ\) och \(x=225^\circ\)', 'Börja med vinkeln där cos v = √2/2. I vilka kvadranter är cosinus negativt?', [135, 225],
      mangd='x')

    K(FL, 1, p(r'Lös ekvationen \(\cos x=1\) för \(0^\circ\le x\lt720^\circ\).'),
      [li(r'Enhetscirkeln: \(\cos x=1\) i punkten \((1,\,0)\)', p(r'Det gäller för \(x=0^\circ\) under det första varvet.')),
       li(r'Cosinus upprepar sig efter ett varv: \(\cos(x+360^\circ)=\cos x\)', mt(r'x=0^\circ+360^\circ=360^\circ')),
       li(r'\(720^\circ\) ingår inte i intervallet', p('Därför finns två lösningar.'))],
      r'\(x=0^\circ\) och \(x=360^\circ\)', 'Var i enhetscirkeln är x-koordinaten 1? Intervallet är två varv.', [0, 360], mangd='x')

    assert r1(C(60)) == 0.5 and r1(C(300)) == 0.5 and r1(C(420)) == 0.5
    K(FL, 1, p(r'Figuren visar grafen till \(y=\cos x\) och linjen \(y=0{,}5\) för \(0^\circ\le x\le540^\circ\).')
      + cosgraf(540, 0.5, 'Grafen till y = cos x för x från 0 till 540 grader och den streckade linjen y = 0,5')
      + p(r'Hur många lösningar har ekvationen \(\cos x=0{,}5\) i intervallet \(0^\circ\le x\le540^\circ\)?'),
      [li(r'Lösningarna är skärningarna mellan kurvan och linjen \(y=0{,}5\)', p('Kurvan skär linjen tre gånger.')),
       li(r'Exakt: \(\cos60^\circ=0{,}5\)', mt(r'x=60^\circ,\quad x=300^\circ,\quad x=60^\circ+360^\circ=420^\circ'))],
      '3', 'Räkna hur många gånger kurvan skär den streckade linjen.', 3, fmt='numeriskt', formaga=('begrepp',))

    K(FS, 1, p(r'En flaggstång är 8 m hög. När solen står på höjden \(v\) över horisonten är skuggan \(\dfrac{8}{\tan v}\) meter lång.')
      + p('Vid vilken solhöjd är skuggan lika lång som flaggstången?'),
      [li(r'Skuggan är 8 m: \(\frac{8}{\tan v}=8\)', mt(r'\tan v=1')),
       li(r'Exakt värde: \(\tan45^\circ=1\)', p('Solhöjden ligger mellan 0° och 90°, så det finns bara en lösning.'))],
      r'\(v=45^\circ\)', 'Sätt uttrycket lika med 8. Vilken vinkel har tangensvärdet 1?', 45, formaga=('procedur', 'modellering'))

    K(FS, 1, p(r'Rampen till en lastkaj är 4 m lång. Rampens höjd är \(4\sin v\) meter, där \(v\) är vinkeln mellan rampen och marken.')
      + p('Vid vilken vinkel når rampen upp till 1,2 m?'),
      [li(r'Sätt \(4\sin v=1{,}2\)', mt(r'\sin v=0{,}3')),
       li(r'Räknaren: \(v=\sin^{-1}0{,}3\)', mt(r'v\approx17{,}5^\circ')),
       li('Vinkeln mellan en ramp och marken är spetsig', p(r'Den andra lösningen, \(180^\circ-17{,}5^\circ\), gäller inte här.'))],
      r'\(v\approx17{,}5^\circ\)', 'Sätt höjden lika med 1,2 och lös ut sin v.', r1(AS(0.3)), mr=True, kg=DEC, formaga=('procedur', 'modellering'))

    r7 = r'\(\cos x=0{,}5\)'
    K(FL, 1, p(r'Vilken ekvation har lösningarna \(x=60^\circ\) och \(x=300^\circ\) i intervallet ' + INT + '?'),
      [li(r'Exakt värde: \(\cos60^\circ=0{,}5\)', p(r'\(300^\circ=360^\circ-60^\circ\) ger samma x-koordinat i enhetscirkeln.')),
       li(COS, mt(r'\cos300^\circ=\cos60^\circ=0{,}5'))],
      r7, 'Ligger de två vinklarna på samma höjd eller på samma x-koordinat i enhetscirkeln?', r7, fmt='text', formaga=('begrepp',),
      alt=[(r'\(\sin x=0{,}5\)', r'\(\sin x=0{,}5\) har lösningarna \(30^\circ\) och \(150^\circ\).'),
           (r'\(\cos x=-0{,}5\)', r'\(\cos x=-0{,}5\) har lösningarna \(120^\circ\) och \(240^\circ\).'),
           (r7, None),
           (r'\(\sin x=\dfrac{\sqrt3}{2}\)', r'\(\sin x=\frac{\sqrt3}{2}\) har lösningarna \(60^\circ\) och \(120^\circ\).')])

    r8 = r'\(180^\circ\lt x\lt270^\circ\)'
    K(FL, 1, p(r'För vinkeln \(x\) gäller att \(\sin x\lt0\) och \(\cos x\lt0\).') + p(r'I vilket intervall ligger \(x\)?'),
      [li(r'Enhetscirkeln: \(\sin x\) är y-koordinaten och \(\cos x\) är x-koordinaten', p('Båda koordinaterna är negativa.')),
       li('Båda negativa i tredje kvadranten', p(r'Tredje kvadranten är vinklarna mellan \(180^\circ\) och \(270^\circ\).'))],
      r8, 'Rita enhetscirkeln. Var är både x- och y-koordinaten negativa?', r8, fmt='text', formaga=('begrepp',),
      alt=[(r'\(0^\circ\lt x\lt90^\circ\)', 'I första kvadranten är både sinus och cosinus positiva.'),
           (r'\(90^\circ\lt x\lt180^\circ\)', 'I andra kvadranten är sinus positivt och cosinus negativt.'),
           (r8, None),
           (r'\(270^\circ\lt x\lt360^\circ\)', 'I fjärde kvadranten är sinus negativt men cosinus positivt.')])

    K(FL, 1, p(r'Figuren visar enhetscirkeln och vinkeln \(40^\circ\). Den streckade linjen går genom punkten på cirkeln, parallellt med '
               r'\(x\)-axeln.')
      + O.enhetscirkel([40], S(40), 'Enhetscirkeln med vinkeln 40 grader och en streckad linje parallell med x-axeln genom punkten')
      + p(r'Bestäm en annan vinkel \(x\) i intervallet ' + INT + r' där \(\sin x=\sin40^\circ\).'),
      [li(SIN, p('Den streckade linjen skär cirkeln i en punkt till i andra kvadranten.')),
       li(r'Den andra vinkeln är \(180^\circ-40^\circ\)', mt(r'x=140^\circ'))],
      r'\(x=140^\circ\)', 'Var skär den streckade linjen cirkeln en gång till? Vilken vinkel hör till den punkten?', 140,
      formaga=('begrepp',))

    K(FS, 1, p(r'En dörr är 0,9 m bred. När dörren är öppen vinkeln \(v\) är ytterkanten \(0{,}9\sin v\) meter från väggen, där '
               r'\(0^\circ\le v\le90^\circ\).') + p('Vid vilken vinkel är ytterkanten 0,5 m från väggen?'),
      [li(r'Sätt \(0{,}9\sin v=0{,}5\)', mt(r'\sin v=\frac{0{,}5}{0{,}9}\approx0{,}556')),
       li(r'Räknaren: \(v=\sin^{-1}\frac{0{,}5}{0{,}9}\)', mt(r'v\approx33{,}7^\circ'))],
      r'\(v\approx33{,}7^\circ\)', 'Dela 0,5 med 0,9 och använd sin⁻¹ på räknaren.', r1(AS(0.5 / 0.9)), mr=True, kg=DEC,
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 2
    I90_270 = r'\(90^\circ\le x\le270^\circ\)'
    DU(FL, p(r'Lös ekvationerna för ' + I90_270 + '.'),
       [D(r'\(\sin x=\dfrac12\)',
          [li(r'Exakt värde: \(\sin30^\circ=\frac12\)', p(r'\(30^\circ\) ligger inte i intervallet.')),
           li(SIN, mt(r'x=180^\circ-30^\circ=150^\circ'))],
          r'\(x=150^\circ\)', 'Vilken vinkel med sinusvärdet 1/2 ligger mellan 90° och 270°?', 150, 1),
        D(r'\(\sin x=-\dfrac{\sqrt3}{2}\)',
          [li(r'Exakt värde: \(\sin60^\circ=\frac{\sqrt3}{2}\)', p('Sinus är negativt under x-axeln. I intervallet betyder det tredje kvadranten.')),
           li(r'Tredje kvadranten: \(\sin(180^\circ+v)=-\sin v\)', mt(r'x=180^\circ+60^\circ=240^\circ'))],
          r'\(x=240^\circ\)', 'Börja med vinkeln där sin v = √3/2. Var i intervallet är sinus negativt?', 240, 2),
        D(r'\(2\sin x+1=0\)',
          [li('Subtrahera 1 och dela med 2', mt(r'\sin x=-\frac12')),
           li(r'Tredje kvadranten: \(\sin(180^\circ+v)=-\sin v\)', mt(r'x=180^\circ+30^\circ=210^\circ'))],
          r'\(x=210^\circ\)', 'Lös först ut sin x. Var i intervallet är sinus negativt?', 210, 2)],
       'I intervallet 90° till 270° har varje sinusvärde bara en vinkel.')

    I90 = r'\(0^\circ\le x\le90^\circ\)'
    DU(FL, p(r'Lös ekvationerna för ' + I90 + '.'),
       [D(r'\(\sin x=0{,}4\)',
          [li(r'Räknaren: \(x=\sin^{-1}0{,}4\)', mt(r'x\approx23{,}6^\circ'))],
          r'\(x\approx23{,}6^\circ\)', 'Använd sin⁻¹ på räknaren.', r1(AS(0.4)), 1),
        D(r'\(\cos x=0{,}15\)',
          [li(r'Räknaren: \(x=\cos^{-1}0{,}15\)', mt(r'x\approx81{,}4^\circ'))],
          r'\(x\approx81{,}4^\circ\)', 'Använd cos⁻¹ på räknaren.', r1(AC(0.15)), 1),
        D(r'\(3\tan x=4\)',
          [li('Dela med 3', mt(r'\tan x=\frac43')),
           li(r'Räknaren: \(x=\tan^{-1}\frac43\)', mt(r'x\approx53{,}1^\circ'))],
          r'\(x\approx53{,}1^\circ\)', 'Lös först ut tan x och använd sedan tan⁻¹.', r1(AT(4 / 3)), 2)],
       'Mellan 0° och 90° ger räknaren den enda lösningen direkt.', mr=True, kg=DEC, tol=0.05)

    K(FL, 2, p(r'Ekvationen \(\tan x=-1\) har två lösningar i intervallet ' + INT + '.') + p('Vilka är lösningarna?'),
      [li(r'Exakt värde: \(\tan45^\circ=1\)', p('Tangens är negativt i andra och fjärde kvadranten.')),
       li(r'Andra kvadranten: \(\tan(180^\circ-v)=-\tan v\)', mt(r'x=180^\circ-45^\circ=135^\circ')),
       li(TAN, mt(r'x=135^\circ+180^\circ=315^\circ'))],
      r'\(x=135^\circ\) och \(x=315^\circ\)', 'Vilken spetsig vinkel har tangensvärdet 1? Tangens upprepar sig efter 180°.', [135, 315],
      mangd='x')

    K(FL, 2, p(r'Lös ekvationen \(\cos x=0{,}4\) för ' + INT + '.'),
      [li(r'Räknaren: \(x=\cos^{-1}0{,}4\)', mt(r'x\approx66{,}4^\circ')),
       li(COS, mt(r'x\approx360^\circ-66{,}4^\circ=293{,}6^\circ'))],
      r'\(x\approx66{,}4^\circ\) och \(x\approx293{,}6^\circ\)', 'Räknaren ger en lösning. Var i enhetscirkeln finns samma x-koordinat?',
      [r1(AC(0.4)), r1(360 - AC(0.4))], mangd='x', mr=True, kg=DEC)

    K(FL, 2, p(r'Lös ekvationen \(\sin x=-0{,}2\) för ' + INT + '.'),
      [li(r'Räknaren: \(\sin^{-1}(-0{,}2)\approx-11{,}5^\circ\)', p(r'Vinkeln \(-11{,}5^\circ\) ligger inte i intervallet. Den spetsiga vinkeln med \(\sin v=0{,}2\) är \(11{,}5^\circ\).')),
       li(r'Tredje kvadranten: \(\sin(180^\circ+v)=-\sin v\)', mt(r'x\approx180^\circ+11{,}5^\circ=191{,}5^\circ')),
       li(r'Fjärde kvadranten: \(\sin(360^\circ-v)=-\sin v\)', mt(r'x\approx360^\circ-11{,}5^\circ=348{,}5^\circ'))],
      r'\(x\approx191{,}5^\circ\) och \(x\approx348{,}5^\circ\)', 'Sinus är negativt under x-axeln. Utgå från vinkeln där sin v = 0,2.',
      [r1(180 + AS(0.2)), r1(360 - AS(0.2))], mangd='x', mr=True, kg=DEC)

    K(FL, 2, p(r'Figuren visar grafen till \(y=\sin x\) och linjen \(y=0{,}85\).')
      + sinusgraf(0.85, 'Grafen till y = sin x för x från 0 till 360 grader och den streckade linjen y = 0,85')
      + p(r'Lös ekvationen \(\sin x=0{,}85\) för ' + INT + '.'),
      [li(r'Räknaren: \(x=\sin^{-1}0{,}85\)', mt(r'x\approx58{,}2^\circ')),
       li(SIN, mt(r'x\approx180^\circ-58{,}2^\circ=121{,}8^\circ')),
       li(r'Kontroll: kurvan skär linjen \(y=0{,}85\) två gånger', p('Kurvan skär linjen två gånger, på var sin sida om toppen vid 90°.'))],
      r'\(x\approx58{,}2^\circ\) och \(x\approx121{,}8^\circ\)', 'Räknaren ger den första skärningen. Var ligger den andra i figuren?',
      [r1(AS(0.85)), r1(180 - AS(0.85))], mangd='x', mr=True, kg=DEC)

    K(FS, 2, p(r'En markering på ett kugghjul är \(y(v)=4+1{,}5\cos v\) cm ovanför bordet, där \(v\) är hjulets vridningsvinkel och '
               + VINT + '.') + p('För vilka vinklar är markeringen 5 cm ovanför bordet?'),
      [li(r'Sätt \(y(v)=5\)', al(r'4+1{,}5\cos v=5', r'\cos v=\frac{1}{1{,}5}=\frac23')),
       li(r'Räknaren: \(v=\cos^{-1}\frac23\)', mt(r'v\approx48{,}2^\circ')),
       li(COS, mt(r'v\approx360^\circ-48{,}2^\circ=311{,}8^\circ'))],
      r'\(v\approx48{,}2^\circ\) och \(v\approx311{,}8^\circ\)', 'Sätt y(v) = 5 och lös ut cos v. Var i enhetscirkeln finns samma x-koordinat?',
      [r1(AC(2 / 3)), r1(360 - AC(2 / 3))], mangd='v', mr=True, kg=DEC, formaga=('procedur', 'modellering'))

    K(FS, 2, p(r'Spetsen på ett blad i ett vindkraftverk är \(h(v)=80+40\sin v\) meter över marken, där \(v\) är bladets '
               r'vridningsvinkel och ' + VINT + '.') + p('För vilka vinklar är spetsen 110 m över marken?'),
      [li(r'Sätt \(h(v)=110\)', al(r'80+40\sin v=110', r'\sin v=0{,}75')),
       li(r'Räknaren: \(v=\sin^{-1}0{,}75\)', mt(r'v\approx48{,}6^\circ')),
       li(SIN, mt(r'v\approx180^\circ-48{,}6^\circ=131{,}4^\circ'))],
      r'\(v\approx48{,}6^\circ\) och \(v\approx131{,}4^\circ\)', 'Sätt h(v) = 110 och lös ut sin v. Det finns två vinklar.',
      [r1(AS(0.75)), r1(180 - AS(0.75))], mangd='v', mr=True, kg=DEC, formaga=('procedur', 'modellering'))

    r19 = 'Adam'
    K(FL, 2, p(r'Adam och Lisa löser ekvationen \(\cos x=-0{,}6\) för ' + INT + r'. Adam svarar \(x\approx126{,}9^\circ\) och '
               r'\(x\approx233{,}1^\circ\). Lisa svarar \(x\approx126{,}9^\circ\) och \(x\approx53{,}1^\circ\).') + p('Vem har rätt?'),
      [li(r'Räknaren: \(\cos^{-1}(-0{,}6)\approx126{,}9^\circ\)', p('Båda har med den lösningen.')),
       li(COS, mt(r'x\approx360^\circ-126{,}9^\circ=233{,}1^\circ')),
       li(r'Lisas vinkel \(53{,}1^\circ\) ger \(\cos53{,}1^\circ\approx0{,}6\)', p('Det är fel tecken, så Adam har rätt.'))],
      'Adam har rätt.', 'Kontrollera Lisas andra vinkel. Är cosinus positivt eller negativt där?', r19, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[('Lisa', r'\(\cos53{,}1^\circ\approx0{,}6\), inte \(-0{,}6\). Vinkeln ligger i första kvadranten där cosinus är positivt.'),
           ('Båda', r'Lisas lösning \(53{,}1^\circ\) uppfyller inte ekvationen, eftersom cosinus är positivt där.'),
           (r19, None),
           ('Ingen av dem', r'Adams vinklar ger båda \(\cos x\approx-0{,}6\). De ligger i andra och tredje kvadranten.')])

    K(FL, 2, p(r'Lös ekvationen \(\cos x=\cos70^\circ\) för ' + INT + '.'),
      [li(r'En lösning är \(x=70^\circ\)', p('Vinkeln ger själv samma cosinusvärde.')),
       li(COS, mt(r'x=360^\circ-70^\circ=290^\circ'))],
      r'\(x=70^\circ\) och \(x=290^\circ\)', 'Vilken annan vinkel har samma x-koordinat i enhetscirkeln som 70°?', [70, 290], mangd='x',
      formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 3
    K(FL, 3, p(r'Lös ekvationen \(2\cos x-1=0\) för \(0^\circ\le x\lt720^\circ\).'),
      [li('Addera 1 och dela med 2', mt(r'\cos x=\frac12')),
       li(r'Första varvet: \(\cos60^\circ=\frac12\) och \(\cos(360^\circ-v)=\cos v\)',
          mt(r'x=60^\circ\quad\text{och}\quad x=360^\circ-60^\circ=300^\circ')),
       li(r'Andra varvet: \(\cos(x+360^\circ)=\cos x\)', mt(r'x=60^\circ+360^\circ=420^\circ\quad\text{och}\quad x=300^\circ+360^\circ=660^\circ'))],
      r'\(x=60^\circ\), \(x=300^\circ\), \(x=420^\circ\) och \(x=660^\circ\)', 'Lös först ut cos x. Intervallet är två varv.',
      [60, 300, 420, 660], mangd='x', formaga=('procedur', 'begrepp'))

    K(FL, 3, p(r'Lös ekvationen \(\tan x=2\) för ' + INT + '.'),
      [li(r'Räknaren: \(x=\tan^{-1}2\)', mt(r'x\approx63{,}4^\circ')),
       li(TAN, mt(r'x\approx63{,}4^\circ+180^\circ=243{,}4^\circ'))],
      r'\(x\approx63{,}4^\circ\) och \(x\approx243{,}4^\circ\)', 'Räknaren ger en lösning. Hur ofta upprepar sig tangens?',
      [r1(AT(2)), r1(AT(2) + 180)], mangd='x', mr=True, kg=DEC)

    K(FL, 3, p(r'Lös ekvationen \(5\sin x+2=0\) för ' + INT + '.'),
      [li('Subtrahera 2 och dela med 5', mt(r'\sin x=-\frac25=-0{,}4')),
       li(r'Spetsig vinkel med \(\sin v=0{,}4\)', mt(r'v=\sin^{-1}0{,}4\approx23{,}6^\circ')),
       li(r'Tredje och fjärde kvadranten: \(\sin(180^\circ+v)=\sin(360^\circ-v)=-\sin v\)',
          mt(r'x\approx180^\circ+23{,}6^\circ=203{,}6^\circ\quad\text{och}\quad x\approx360^\circ-23{,}6^\circ=336{,}4^\circ'))],
      r'\(x\approx203{,}6^\circ\) och \(x\approx336{,}4^\circ\)', 'Lös först ut sin x. Sinus är negativt under x-axeln.',
      [r1(180 + AS(0.4)), r1(360 - AS(0.4))], mangd='x', mr=True, kg=DEC)

    K(FL, 3, p(r'Lös ekvationen \(\cos x=\dfrac12\) för \(-180^\circ\lt x\le180^\circ\).'),
      [li(r'Exakt värde: \(\cos60^\circ=\frac12\)', p(r'\(x=60^\circ\) ligger i intervallet.')),
       li(r'Cosinus är symmetrisk kring x-axeln: \(\cos(-v)=\cos v\)', mt(r'x=-60^\circ')),
       li(r'\(300^\circ\) ligger utanför intervallet', p(r'Vinkeln \(300^\circ\) är samma punkt i enhetscirkeln som \(-60^\circ\).'))],
      r'\(x=-60^\circ\) och \(x=60^\circ\)', 'Negativa vinklar räknas medurs från positiva x-axeln.', [-60, 60], mangd='x',
      formaga=('begrepp', 'procedur'))

    K(FS, 3, p(r'Figuren visar ett pariserhjul. En gondol är \(h(v)=20-16\cos v\) meter över marken, där \(v\) är hur många grader '
               r'hjulet har vridit sig sedan gondolen var längst ned och ' + VINT + '.')
      + TR.hjul() + p('För vilka vinklar är gondolen 30 m över marken?'),
      [li(r'Sätt \(h(v)=30\)', al(r'20-16\cos v=30', r'\cos v=-\frac{10}{16}=-0{,}625')),
       li(r'Räknaren: \(v=\cos^{-1}(-0{,}625)\)', mt(r'v\approx128{,}7^\circ')),
       li(COS, mt(r'v\approx360^\circ-128{,}7^\circ=231{,}3^\circ'))],
      r'\(v\approx128{,}7^\circ\) och \(v\approx231{,}3^\circ\)', 'Sätt h(v) = 30 och lös ut cos v. Tänk på tecknet.',
      [r1(AC(-0.625)), r1(360 - AC(-0.625))], mangd='v', mr=True, kg=DEC, formaga=('procedur', 'modellering'))

    K(FL, 3, p(r'Lös ekvationen \(\sin x=0{,}5\cos x\) för ' + INT + '.'),
      [li(r'Dela med \(\cos x\) och använd \(\tan x=\frac{\sin x}{\cos x}\)', mt(r'\tan x=0{,}5')
          + p(r'Det går att dela, eftersom \(\cos x=0\) ger \(\sin x=\pm1\), som inte uppfyller ekvationen.')),
       li(r'Räknaren: \(x=\tan^{-1}0{,}5\)', mt(r'x\approx26{,}6^\circ')),
       li(TAN, mt(r'x\approx26{,}6^\circ+180^\circ=206{,}6^\circ'))],
      r'\(x\approx26{,}6^\circ\) och \(x\approx206{,}6^\circ\)', 'Dela båda leden med cos x. Vilken trigonometrisk funktion får du då?',
      [r1(AT(0.5)), r1(AT(0.5) + 180)], mangd='x', mr=True, kg=DEC, formaga=('procedur', 'problemlösning'))

    r27 = r'\(a=-1\)'
    K(FL, 3, p(r'Ekvationen \(\cos x=a\) har exakt en lösning i intervallet ' + INT + r', och \(a\lt0\).') + p(r'Vilket värde har \(a\)?'),
      [li(r'Enhetscirkeln: lösningarna till \(\cos x=a\) är där den vertikala linjen \(x=a\) skär cirkeln', p('Linjen skär cirkeln i två punkter, utom när den nuddar cirkeln.')),
       li(r'Linjen nuddar cirkeln där \(a=-1\) eller \(a=1\)', p(r'Med \(a\lt0\) återstår \(a=-1\), som ger den enda lösningen \(x=180^\circ\).'))],
      r27, 'Tänk på enhetscirkeln. När ger en x-koordinat bara en punkt på cirkeln?', r27, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[(r'\(a=-0{,}5\)', r'\(\cos x=-0{,}5\) har två lösningar, \(120^\circ\) och \(240^\circ\).'),
           (r'\(a=-2\)', r'\(\cos x\) är aldrig mindre än \(-1\), så ekvationen saknar lösning.'),
           (r27, None),
           (r'\(a=-\dfrac{\sqrt2}{2}\)', r'Den ger två lösningar, \(135^\circ\) och \(225^\circ\).')])

    # ================================================================== nivå 4
    K(FL, 4, p(r'Ange alla lösningar till ekvationen \(\sin x\,(2\sin x-1)=0\) i intervallet ' + INT + '.'),
      [li('Nollproduktmetoden: en av faktorerna är 0', mt(r'\sin x=0\quad\text{eller}\quad2\sin x-1=0')),
       li(r'\(\sin x=0\) på x-axeln i enhetscirkeln', mt(r'x=0^\circ\quad\text{och}\quad x=180^\circ')),
       li(r'\(\sin x=\frac12\) och ' + r'\(\sin(180^\circ-v)=\sin v\)', mt(r'x=30^\circ\quad\text{och}\quad x=150^\circ'))],
      r'\(x=0^\circ\), \(x=30^\circ\), \(x=150^\circ\) och \(x=180^\circ\)', 'En produkt är 0 när någon av faktorerna är 0.',
      [0, 30, 150, 180], mangd='x', formaga=('procedur', 'problemlösning'))

    K(FL, 4, p(r'Lös ekvationen \(2\sin^2x=1\) för ' + INT + '.'),
      [li(r'Lös ut \(\sin^2x\) och dra roten ur', al(r'\sin^2x=\frac12', r'\sin x=\pm\frac{1}{\sqrt2}=\pm\frac{\sqrt2}{2}')),
       li(r'\(\sin x=\frac{\sqrt2}{2}\): \(\sin(180^\circ-v)=\sin v\)', mt(r'x=45^\circ\quad\text{och}\quad x=135^\circ')),
       li(r'\(\sin x=-\frac{\sqrt2}{2}\): \(\sin(180^\circ+v)=\sin(360^\circ-v)=-\sin v\)', mt(r'x=225^\circ\quad\text{och}\quad x=315^\circ'))],
      r'\(x=45^\circ\), \(x=135^\circ\), \(x=225^\circ\) och \(x=315^\circ\)',
      'Lös ut sin² x. Glöm inte att roten ur ger både ett positivt och ett negativt värde.', [45, 135, 225, 315], mangd='x',
      formaga=('procedur', 'problemlösning'))

    P = Plot(0, 12, 2, 8, W=420, H=240)
    P.axlar(range(0, 13, 2), range(2, 9), 't (h)', 'D (m)')
    P.streck(0, 6, 12, 6, ROD, 2, '7 5')
    P.kurva(lambda t: 5 + 2 * S(30 * t), 0, 12, BLA)
    P.text(11.8, 6.25, 'D = 6', ROD, 13, 'end')
    K(FS, 4, p(r'Vattendjupet i en hamn är \(D(t)=5+2\sin(30^\circ\cdot t)\) meter, där \(t\) är tiden i timmar efter midnatt och '
               r'\(0\le t\lt12\). Figuren visar grafen till \(D\).')
      + P.svg('Vattendjupet svänger mellan 3 och 7 m. En streckad linje visar djupet 6 m.')
      + p('Vid vilka tidpunkter är vattendjupet 6 m?'),
      [li(r'Sätt \(D(t)=6\)', al(r'5+2\sin(30^\circ\cdot t)=6', r'\sin(30^\circ\cdot t)=\frac12')),
       li(r'Vinkeln \(30^\circ\cdot t\) ligger mellan \(0^\circ\) och \(360^\circ\): \(\sin(180^\circ-v)=\sin v\)',
          mt(r'30^\circ\cdot t=30^\circ\quad\text{eller}\quad30^\circ\cdot t=150^\circ')),
       li(r'Dela med \(30^\circ\)', mt(r't=1\quad\text{eller}\quad t=5'))],
      r'\(t=1\) och \(t=5\), alltså klockan 01.00 och klockan 05.00.', 'Lös först ut sinusvärdet. Vilka vinklar 30°·t ger det värdet?', [1, 5], mangd='t', fmt='numeriskt',
      tol=0, enhet='h', kg='Ange t i timmar.', formaga=('modellering', 'problemlösning'))

    K(FL, 4, p(r'Ekvationen \(\sin x=k\), där \(k\gt0\), har två lösningar i intervallet ' + INT + r'. Den ena lösningen är '
               r'\(100^\circ\) större än den andra.') + p('Bestäm den minsta lösningen.'),
      [li(SIN, p(r'Med \(k\gt0\) är lösningarna \(v\) och \(180^\circ-v\).')),
       li(r'Skillnaden är \(100^\circ\)', al(r'(180^\circ-v)-v=100^\circ', r'2v=80^\circ', r'v=40^\circ')),
       li(r'Kontroll: \(\sin40^\circ=\sin140^\circ\)', p(r'Skillnaden är \(140^\circ-40^\circ=100^\circ\).'))],
      r'\(x=40^\circ\)', 'Om den ena lösningen är v, vilken är då den andra när sinus är positivt?', 40, formaga=('problemlösning', 'begrepp'))

    K(FS, 4, p(r'En robotarm är 60 cm lång och vrids runt en led. Armens spets är \(60\sin v\) cm ovanför leden och \(60\cos v\) cm '
               r'till höger om leden, där ' + VINT + '.')
      + p('Vid vilken vinkel är spetsen lika långt ovanför leden som till vänster om leden?'),
      [li(r'Ovanför: \(\sin v\gt0\). Till vänster: \(\cos v\lt0\). Lika långt: \(60\sin v=-60\cos v\)', mt(r'\tan v=\frac{\sin v}{\cos v}=-1')),
       li(r'\(\tan v=-1\) ger \(v=135^\circ\) eller \(v=315^\circ\)', p(r'Tangens upprepar sig efter \(180^\circ\).')),
       li(r'Bara \(135^\circ\) ger \(\sin v\gt0\) och \(\cos v\lt0\)', p(r'Vid \(315^\circ\) är spetsen nedanför och till höger om leden.'))],
      r'\(v=135^\circ\)', 'Till vänster betyder att 60 cos v är negativt. Skriv ett villkor med sin v och cos v.', 135,
      formaga=('modellering', 'problemlösning'))

    # ---------------------------------------------------------------- kontroller
    assert abs(C(135) + math.sqrt(2) / 2) < 1e-12 and abs(C(225) + math.sqrt(2) / 2) < 1e-12
    assert abs(math.tan(math.radians(135)) + 1) < 1e-9 and abs(math.tan(math.radians(315)) + 1) < 1e-9
    assert all(abs(2 * C(x) - 1) < 1e-9 for x in (60, 300, 420, 660)) and abs(C(-60) - 0.5) < 1e-12
    assert all(abs(S(x) * (2 * S(x) - 1)) < 1e-9 for x in (0, 30, 150, 180)) and all(abs(2 * S(x) ** 2 - 1) < 1e-9 for x in (45, 135, 225, 315))
    assert all(abs(5 + 2 * S(30 * t) - 6) < 1e-9 for t in (1, 5)) and abs(S(40) - S(140)) < 1e-12
    assert 60 * S(135) > 0 and abs(60 * S(135) + 60 * C(135)) < 1e-9
    assert abs(2 * C(150) + math.sqrt(3)) < 1e-9 and abs(2 * S(210) + 1) < 1e-9 and abs(S(240) + math.sqrt(3) / 2) < 1e-9
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FL, FS} <= fam, fam
    gamla = {json.dumps(q['rättSvar']) for q in bank if q.get('omr') == OMR and q.get('svarstyp') != 'alternativ'}
    nya = [O.rutnat(q) for q in O.numrera(bank, KAP, bygg())]
    for q in nya:
        if q['svarstyp'] != 'alternativ':
            assert json.dumps(q['rättSvar']) not in gamla, (q['id'], q['rättSvar'])
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:34], q.get('tolerans'))
    svar = [json.dumps(q['rättSvar']) for q in nya if q['svarstyp'] != 'alternativ']
    assert len(svar) == len(set(svar)), 'dubblettsvar bland de nya'
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
