"""Påfyllnad Ma3c enhetscirkeln (8 december 2026), omgång 29 i den löpande Ma3c-påfyllnaden.

Området hade 66 kort men bara 5 på nivå 1, och nivå 2 var till stor del ”Bestäm exakt cos … och sin …” med samma figur.
Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): vad koordinaterna betyder, avläsning
i figur, kvadranter, sin och cos för 0°, 180° och 270°, referensvinklar, symmetrier, ekvationer som sin v = 1/2 och
2cos v + 1 = 0, pariserhjul, triangel och regelbunden sexhörning i enhetscirkeln, tangens och
sin v = √3·cos v.

Kurs 1c. Alla svar räknas om här.
Logg: agent/MA3_ENHETSCIRKELN_2026-12-08.md.

  python tools/bygg-ma3-enhetscirkeln-2026-12-08.py [--skriv]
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
from a_uppgifter_hjalp import mt, al, p, li, ORA, BLA, INK  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 enhetscirkeln 2026-12-08'
OMR = 'enhetscirkeln'
KURS = ['1c']
FS, FK = 'Symmetri och exakta värden i enhetscirkeln', 'Koordinater och vinklar i enhetscirkeln'
KO = r'Enhetscirkeln: \(P=(\cos v,\,\sin v)\)'
ROT = 'Skriv roten med sqrt, till exempel -sqrt(2)/2.'
D = math.radians


def utr(q, svar, kg=ROT):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='uttryck', kgInstruktion=kg)
    return q


def ordnad(q, ratt, etiketter, tol=1e-9):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt), tolerans=[tol] * len(ratt),
             svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    return q


def ec(v, etikett='P', koord=None, triangel=False, sexhorning=False, vtext=None, label='Enhetscirkeln'):
    """Enhetscirkel med punkten P i vinkeln v (grader) och vinkelbåge från positiva x-axeln."""
    cx, cy, r = 170, 150, 110
    X = lambda a: cx + r * math.cos(D(a))  # noqa: E731
    Y = lambda a: cy - r * math.sin(D(a))  # noqa: E731
    b = [O.linje(30, cy, 320, cy, INK, 1.4), O.linje(cx, 20, cx, 280, INK, 1.4),
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLA}" stroke-width="2"/>']
    if sexhorning:
        pts = ' '.join(f'{X(60 * k):.1f},{Y(60 * k):.1f}' for k in range(6))
        b.append(f'<polygon points="{pts}" fill="{ORA}" fill-opacity="0.18" stroke="{ORA}" stroke-width="2"/>')
        for k in range(6):
            b.append(O.cirkel(X(60 * k), Y(60 * k), 4, ORA))
    if triangel:
        b.append(f'<polygon points="{cx},{cy} {X(0):.1f},{Y(0):.1f} {X(v):.1f},{Y(v):.1f}" fill="{ORA}" fill-opacity="0.2" stroke="{ORA}" stroke-width="2"/>')
        b.append(O.tt(X(0) + 6, cy - 8, 'A', 14, 'start', INK, True, True))
        b.append(O.tt(cx - 6, cy + 18, 'O', 14, 'end', INK, True, True))
    if not sexhorning:
        b.append(O.linje(cx, cy, X(v), Y(v), ORA, 2.2))
        b.append(O.vinkelbage(cx, cy, 26, 0, v, ORA))
        b.append(O.tt(cx + 44 * math.cos(D(v / 2)) + (6 if v < 90 else 0), cy - 44 * math.sin(D(v / 2)) + 5,
                      vtext or f'{v:g}°', 14, 'middle', ORA, True, True))
        b.append(O.cirkel(X(v), Y(v), 5, ORA))
        ux, uy = math.cos(D(v)), math.sin(D(v))
        anchor = 'start' if ux >= 0 else 'end'
        b.append(O.tt(X(v) + 10 * (1 if ux >= 0 else -1), Y(v) - 8 * (1 if uy >= 0 else -1) + (0 if uy >= 0 else 10),
                      etikett + (f' = {koord}' if koord else ''), 14, anchor, INK, True, True))
    b += [O.tt(326, cy + 5, 'x', 14, 'start', italic=True), O.tt(cx + 8, 22, 'y', 14, 'start', italic=True),
          O.tt(cx + r + 6, cy + 18, '1', 13, 'start')]
    return O.svg(340, 300, ''.join(b), label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 4, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    r1 = r'\(\cos v\)'
    K(FK, 1, p(r'Punkten \(P\) på enhetscirkeln motsvarar vinkeln \(v\).') + p(r'Vad är punktens \(x\)-koordinat?'),
      [li(KO, p(r'\(x\)-koordinaten är \(\cos v\) och \(y\)-koordinaten är \(\sin v\).'))],
      r1, 'Cosinus hör till den första koordinaten och sinus till den andra.', r1, fmt='text', formaga=('begrepp',),
      alt=[(r'\(\sin v\)', r'\(\sin v\) är \(y\)-koordinaten, som är den andra koordinaten.'),
           (r1, None),
           (r'\(\tan v\)', r'\(\tan v\) är kvoten \(\frac{\sin v}{\cos v}\), inte en koordinat.'),
           (r'\(v\)', 'Vinkeln är inte en koordinat. Punkten ligger på cirkeln med radien 1.')])

    K(FK, 1, p(r'Figuren visar punkten \(P\) på enhetscirkeln. Vinkeln från positiva \(x\)-axeln är \(v\).')
      + ec(53.13, koord='(0,6; 0,8)', vtext='v', label='Enhetscirkeln med punkten P = (0,6; 0,8) och vinkeln v från positiva x-axeln')
      + p(r'Bestäm \(\cos v\).'),
      [li(KO, mt(r'\cos v=x=0{,}6'))],
      r'\(\cos v=0{,}6\)', r'Vilken av koordinaterna är \(\cos v\)?', 0.6, tol=0, formaga=('begrepp',))

    K(FK, 1, p(r'I vilken kvadrant ligger vinkeln \(200^\circ\)?'),
      [li(r'Kvadranterna: \(0^\circ\)–\(90^\circ\), \(90^\circ\)–\(180^\circ\), \(180^\circ\)–\(270^\circ\), \(270^\circ\)–\(360^\circ\)',
          p(r'\(200^\circ\) ligger mellan \(180^\circ\) och \(270^\circ\), så den ligger i tredje kvadranten.'))],
      'Tredje kvadranten.', r'Mellan vilka multipler av \(90^\circ\) ligger \(200^\circ\)?', 3, tol=0, formaga=('begrepp',),
      kg='Svara med kvadrantens nummer.')

    K(FS, 1, p(r'För vinkeln \(v\) gäller att \(\sin v\gt0\) och \(\cos v\lt0\).') + p(r'I vilken kvadrant ligger \(v\)?'),
      [li(KO, p(r'\(y\gt0\) betyder ovanför \(x\)-axeln och \(x\lt0\) betyder till vänster om \(y\)-axeln.')),
       li('Kvadranten', p('Uppe till vänster är andra kvadranten.'))],
      'Andra kvadranten.', r'\(\sin v\) är \(y\)-koordinaten och \(\cos v\) är \(x\)-koordinaten. Var på cirkeln är \(y\) positiv och \(x\) negativ?', 2,
      tol=0, formaga=('begrepp',), kg='Svara med kvadrantens nummer.')

    K(FK, 1, p(r'Bestäm \(\cos 0^\circ\).'),
      [li(r'Vinkeln \(0^\circ\) ger punkten \((1,\,0)\)', mt(r'\cos0^\circ=x=1'))],
      r'\(\cos0^\circ=1\)', r'Var på enhetscirkeln hamnar man när vinkeln är \(0^\circ\)?', 1, tol=0)

    K(FK, 1, p(r'Bestäm \(\sin 270^\circ\).'),
      [li(r'Vinkeln \(270^\circ\) ger punkten \((0,\,-1)\)', mt(r'\sin270^\circ=y=-1'))],
      r'\(\sin270^\circ=-1\)', r'Tre kvarts varv från \((1,\,0)\). Var hamnar punkten?', -1, tol=0)

    K(FS, 1, p(r'Det gäller att \(\sin160^\circ=\sin v\) för en vinkel \(v\) mellan \(0^\circ\) och \(90^\circ\).') + p(r'Bestäm \(v\).'),
      [li(r'Symmetri i \(y\)-axeln: \(\sin(180^\circ-v)=\sin v\)', mt(r'v=180^\circ-160^\circ=20^\circ'))],
      r'\(v=20^\circ\)', r'Punkterna för \(v\) och \(180^\circ-v\) ligger på samma höjd.', 20, tol=0, enhet='°')

    K(FS, 1, p(r'Det gäller att \(\cos300^\circ=\cos v\) för en vinkel \(v\) mellan \(0^\circ\) och \(90^\circ\).') + p(r'Bestäm \(v\).'),
      [li(r'Symmetri i \(x\)-axeln: \(\cos(360^\circ-v)=\cos v\)', mt(r'v=360^\circ-300^\circ=60^\circ'))],
      r'\(v=60^\circ\)', r'Punkterna för \(v\) och \(360^\circ-v\) är speglingar i \(x\)-axeln.', 60, tol=0, enhet='°')

    r9 = r'\(\sin v\)'
    K(FS, 1, p(r'Vad är \(\sin(180^\circ-v)\) lika med?'),
      [li(r'Symmetri i \(y\)-axeln', p(r'Punkterna för \(v\) och \(180^\circ-v\) har samma \(y\)-koordinat.')),
       li('Slutsats', mt(r'\sin(180^\circ-v)=\sin v'))],
      r9, r'Rita \(v\) och \(180^\circ-v\) i enhetscirkeln. Vilken koordinat är lika?', r9, fmt='text', formaga=('begrepp',),
      alt=[(r'\(-\sin v\)', r'Punkterna ligger på samma höjd, så \(y\)-koordinaten byter inte tecken.'),
           (r'\(\cos v\)', r'Det gäller \(\sin(90^\circ-v)\), inte \(\sin(180^\circ-v)\).'),
           (r9, None),
           (r'\(-\cos v\)', r'Det gäller \(\cos(180^\circ-v)\), inte sinus.')])

    r10 = 'Mittemot varandra, speglade i origo'
    K(FS, 1, p(r'Var ligger punkterna för vinklarna \(v\) och \(180^\circ+v\) på enhetscirkeln i förhållande till varandra?'),
      [li(r'Ett halvt varv: \(v\to180^\circ+v\)', p(r'\(180^\circ\) är ett halvt varv. Punkten hamnar mittemot, och båda koordinaterna byter tecken.')),
       li('Koordinaterna', mt(r'(\cos(180^\circ+v),\,\sin(180^\circ+v))=(-\cos v,\,-\sin v)'))],
      r10, r'Hur långt är \(180^\circ\) på enhetscirkeln?', r10, fmt='text', formaga=('begrepp',),
      alt=[('Speglade i y-axeln', r'Spegling i \(y\)-axeln ger vinkeln \(180^\circ-v\).'),
           ('Speglade i x-axeln', r'Spegling i \(x\)-axeln ger vinkeln \(360^\circ-v\).'),
           ('På samma ställe', r'Samma punkt får man efter ett helt varv, \(360^\circ\).'),
           (r10, None)])

    K(FK, 1, p(r'Vilken vinkel \(v\), där \(0^\circ\le v\lt360^\circ\), motsvarar punkten \((-1,\,0)\) på enhetscirkeln?'),
      [li(r'Punkten \((-1,\,0)\) ligger på negativa \(x\)-axeln', p(r'Ett halvt varv från \((1,\,0)\).')),
       li('Vinkeln', mt(r'v=180^\circ'))],
      r'\(v=180^\circ\)', r'Hur långt runt cirkeln måste man gå från \((1,\,0)\)?', 180, tol=0, enhet='°')

    K(FS, 1, p(r'Bestäm \(\tan45^\circ\).'),
      [li(r'Vinkeln \(45^\circ\) ger punkten \(\left(\frac{\sqrt2}{2},\,\frac{\sqrt2}{2}\right)\)', p('Koordinaterna är lika.')),
       li(r'Tangens: \(\tan v=\dfrac{\sin v}{\cos v}\)', mt(r'\tan45^\circ=\frac{\sqrt2/2}{\sqrt2/2}=1'))],
      r'\(\tan45^\circ=1\)', r'\(\tan v=\frac{\sin v}{\cos v}\). Vad gäller för koordinaterna när \(v=45^\circ\)?', 1, tol=0)

    # ================================================================== nivå 2
    K(FK, 2, p(r'Bestäm \(\sin240^\circ\) exakt.'),
      [li(r'Referensvinkel: \(240^\circ-180^\circ=60^\circ\)', mt(r'\sin60^\circ=\frac{\sqrt3}{2}')),
       li(r'Tredje kvadranten: \(y\lt0\)', mt(r'\sin240^\circ=-\frac{\sqrt3}{2}'))],
      r'\(\sin240^\circ=-\frac{\sqrt3}{2}\)', r'Hur långt efter \(180^\circ\) ligger \(240^\circ\)? Vilket tecken har \(y\) där?', None)
    utr(U[-1], '-sqrt(3)/2')

    K(FS, 2, p(r'Lös ekvationen \(\sin v=\dfrac12\) för \(0^\circ\le v\lt360^\circ\).'),
      [li(r'En lösning: \(\sin30^\circ=\frac12\)', mt(r'v_1=30^\circ')),
       li(r'Symmetri i \(y\)-axeln: \(\sin(180^\circ-v)=\sin v\)', mt(r'v_2=180^\circ-30^\circ=150^\circ'))],
      r'\(v=30^\circ\) eller \(v=150^\circ\)', r'Två punkter på enhetscirkeln har \(y\)-koordinaten \(\frac12\).', [30, 150])
    ordnad(U[-1], [30, 150], ['minsta vinkeln', 'största vinkeln'])

    K(FS, 2, p(r'Lös ekvationen \(\cos v=-\dfrac{\sqrt2}{2}\) för \(0^\circ\le v\lt360^\circ\).'),
      [li(r'Referensvinkel: \(\cos45^\circ=\frac{\sqrt2}{2}\)', p(r'\(x\lt0\) i andra och tredje kvadranten.')),
       li('Vinklarna', al(r'v_1&=180^\circ-45^\circ=135^\circ', r'v_2&=180^\circ+45^\circ=225^\circ'))],
      r'\(v=135^\circ\) eller \(v=225^\circ\)', r'I vilka kvadranter är \(x\)-koordinaten negativ?', [135, 225])
    ordnad(U[-1], [135, 225], ['minsta vinkeln', 'största vinkeln'])

    K(FK, 2, p(r'Punkten \(P\) ligger på enhetscirkeln i fjärde kvadranten och har \(x\)-koordinaten 0,6.') + p(r'Bestäm \(P\):s \(y\)-koordinat.'),
      [li(r'Enhetscirkelns ekvation: \(x^2+y^2=1\)', mt(r'y^2=1-0{,}36=0{,}64')),
       li(r'Fjärde kvadranten: \(y\lt0\)', mt(r'y=-0{,}8'))],
      r'\(y=-0{,}8\)', r'Använd \(x^2+y^2=1\). Vilket tecken har \(y\) i fjärde kvadranten?', -0.8, tol=0)

    K(FK, 2, p(r'Punkten \(P=(-0{,}6;\ 0{,}8)\) ligger på enhetscirkeln. Bestäm vinkeln \(v\), där \(0^\circ\le v\lt360^\circ\).'),
      [li(r'Andra kvadranten: \(x\lt0\), \(y\gt0\)', p(r'Referensvinkeln \(u\) uppfyller \(\sin u=0{,}8\).')),
       li('Räknaren', mt(r'u=\sin^{-1}0{,}8\approx53{,}13^\circ')),
       li(r'Vinkeln i andra kvadranten', mt(r'v=180^\circ-53{,}13^\circ\approx126{,}9^\circ'))],
      r'\(v\approx126{,}9^\circ\)', 'Räknaren ger en vinkel i första kvadranten. I vilken kvadrant ligger P?', 180 - math.degrees(math.asin(0.8)),
      tol=0.05, mr=True, enhet='°', kg='Svara med en decimal.')

    K(FS, 2, p(r'Det gäller att \(\sin25^\circ\approx0{,}42\).') + p(r'Bestäm med hjälp av enhetscirkeln a) \(\sin155^\circ\) b) \(\sin205^\circ\)'),
      [li(r'a) Symmetri i \(y\)-axeln: \(155^\circ=180^\circ-25^\circ\)', mt(r'\sin155^\circ=\sin25^\circ\approx0{,}42')),
       li(r'b) Ett halvt varv: \(205^\circ=180^\circ+25^\circ\)', mt(r'\sin205^\circ=-\sin25^\circ\approx-0{,}42'))],
      r'a) \(0{,}42\) b) \(-0{,}42\)', r'Skriv vinklarna som \(180^\circ-25^\circ\) och \(180^\circ+25^\circ\).', [0.42, -0.42])
    ordnad(U[-1], [0.42, -0.42], ['a', 'b'], tol=0.005)

    r19 = r'\(320^\circ\)'
    K(FS, 2, p(r'Vilken vinkel \(v\), där \(0^\circ\lt v\lt360^\circ\) och \(v\ne40^\circ\), har samma cosinusvärde som \(40^\circ\)?'),
      [li(r'Symmetri i \(x\)-axeln: \(\cos(360^\circ-v)=\cos v\)', mt(r'360^\circ-40^\circ=320^\circ'))],
      r19, r'Vilken punkt har samma \(x\)-koordinat som punkten för \(40^\circ\)?', r19, fmt='text',
      alt=[(r'\(140^\circ\)', r'\(140^\circ\) har samma sinusvärde, men \(\cos140^\circ\lt0\).'),
           (r'\(220^\circ\)', r'\(220^\circ\) ligger mittemot \(40^\circ\), så cosinus byter tecken.'),
           (r19, None),
           (r'\(50^\circ\)', r'\(\cos50^\circ=\sin40^\circ\), inte \(\cos40^\circ\).')])

    K(FS, 2, p(r'Bestäm \(\tan135^\circ\).'),
      [li(r'Punkten för \(135^\circ\)', mt(r'\left(-\frac{\sqrt2}{2},\,\frac{\sqrt2}{2}\right)')),
       li(r'Tangens: \(\tan v=\dfrac{\sin v}{\cos v}\)', mt(r'\tan135^\circ=\frac{\sqrt2/2}{-\sqrt2/2}=-1'))],
      r'\(\tan135^\circ=-1\)', r'Bestäm koordinaterna för \(135^\circ\) och dela \(y\) med \(x\).', -1, tol=0)

    K(FK, 2, p('Ett pariserhjul har radien 10 m. En gondol startar i samma höjd som hjulets mittpunkt och snurrar 120° moturs.')
      + p('Hur högt över mittpunkten är gondolen då?'),
      [li(r'Höjden över mittpunkten är \(10\sin v\)', p(r'Enhetscirkeln förstoras 10 gånger.')),
       li(r'Sätt in \(v=120^\circ\)', mt(r'10\sin120^\circ=10\cdot\frac{\sqrt3}{2}=5\sqrt3\approx8{,}66'))],
      'Gondolen är cirka 8,7 m över mittpunkten.', r'På enhetscirkeln är höjden \(\sin v\). Här är radien 10 m.', 5 * math.sqrt(3), tol=0.05, mr=True,
      enhet='m', formaga=('modellering', 'procedur'))

    K(FS, 2, p(r'Bestäm \(\cos120^\circ-\sin330^\circ\) exakt.'),
      [li(r'\(120^\circ=180^\circ-60^\circ\), andra kvadranten: \(x\lt0\)', mt(r'\cos120^\circ=-\frac12')),
       li(r'\(330^\circ=360^\circ-30^\circ\), fjärde kvadranten: \(y\lt0\)', mt(r'\sin330^\circ=-\frac12')),
       li('Skillnaden', mt(r'-\frac12-\left(-\frac12\right)=0'))],
      'Värdet är 0.', r'Bestäm varje värde för sig med referensvinklarna \(60^\circ\) och \(30^\circ\). Tänk på tecknen.', 0, tol=0,
      formaga=('begrepp', 'procedur'))

    K(FK, 2, p(r'Triangeln har hörn i origo \(O\), i \(A=(1,\,0)\) och i punkten \(P\) på enhetscirkeln där vinkeln är \(150^\circ\).')
      + ec(150, triangel=True, label='Enhetscirkeln med triangeln OAP, där A = (1, 0) och P ligger i vinkeln 150°')
      + p('Bestäm triangelns area.'),
      [li(r'Basen \(OA=1\). Höjden är \(P\):s \(y\)-koordinat', mt(r'h=\sin150^\circ=\frac12')),
       li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', mt(r'A=\frac{1\cdot\frac12}{2}=\frac14'))],
      'Arean är 0,25 areaenheter.', r'Välj \(OA\) som bas. Hur hög är triangeln?', 0.25, tol=0, formaga=('problemlösning', 'begrepp'))

    # ================================================================== nivå 3
    K(FS, 3, p(r'Vinkeln \(v\) ligger i andra kvadranten och \(\sin v=0{,}6\).') + p(r'Bestäm \(\tan v\).'),
      [li(r'Punkten ligger på enhetscirkeln: \(\cos^2v+\sin^2v=1\)', mt(r'\cos^2v=1-0{,}36=0{,}64')),
       li(r'Andra kvadranten: \(\cos v\lt0\)', mt(r'\cos v=-0{,}8')),
       li(r'Tangens: \(\tan v=\dfrac{\sin v}{\cos v}\)', mt(r'\tan v=\frac{0{,}6}{-0{,}8}=-0{,}75'))],
      r'\(\tan v=-0{,}75\)', r'Bestäm först \(\cos v\). Vilket tecken har den i andra kvadranten?', -0.75, tol=0,
      formaga=('procedur', 'problemlösning'))

    K(FS, 3, p(r'Lös ekvationen \(2\cos v+1=0\) för \(0^\circ\le v\lt360^\circ\).'),
      [li(r'Lös ut \(\cos v\)', mt(r'\cos v=-\frac12')),
       li(r'Referensvinkel: \(\cos60^\circ=\frac12\)', p(r'\(x\lt0\) i andra och tredje kvadranten.')),
       li('Vinklarna', al(r'v_1&=180^\circ-60^\circ=120^\circ', r'v_2&=180^\circ+60^\circ=240^\circ'))],
      r'\(v=120^\circ\) eller \(v=240^\circ\)', r'Lös först ut \(\cos v\). Var på enhetscirkeln är \(x=-\frac12\)?', [120, 240])
    ordnad(U[-1], [120, 240], ['minsta vinkeln', 'största vinkeln'])

    K(FS, 3, p(r'Det gäller att \(\cos v=0{,}8\) och \(\sin v\lt0\).') + p(r'Bestäm \(\sin(180^\circ+v)\).'),
      [li(r'Punkten ligger på enhetscirkeln: \(\cos^2v+\sin^2v=1\)', mt(r'\sin^2v=1-0{,}64=0{,}36')),
       li(r'\(\sin v\lt0\)', mt(r'\sin v=-0{,}6')),
       li(r'Ett halvt varv: \(\sin(180^\circ+v)=-\sin v\)', mt(r'\sin(180^\circ+v)=0{,}6'))],
      r'\(\sin(180^\circ+v)=0{,}6\)', r'Bestäm \(\sin v\) först. Vad händer med \(y\)-koordinaten efter ett halvt varv?', 0.6, tol=0,
      formaga=('procedur', 'resonemang'))

    K(FK, 3, p(r'Bestäm avståndet mellan punkterna för vinklarna \(30^\circ\) och \(150^\circ\) på enhetscirkeln.'),
      [li('Punkterna', al(r'P_1&=\left(\tfrac{\sqrt3}{2},\,\tfrac12\right)', r'P_2&=\left(-\tfrac{\sqrt3}{2},\,\tfrac12\right)')),
       li('Samma höjd, så avståndet är skillnaden i \\(x\\)', mt(r'\frac{\sqrt3}{2}-\left(-\frac{\sqrt3}{2}\right)=\sqrt3'))],
      r'Avståndet är \(\sqrt3\).', r'Skriv koordinaterna för båda punkterna. Vad har de gemensamt?', None, formaga=('problemlösning', 'procedur'))
    utr(U[-1], 'sqrt(3)', 'Skriv roten med sqrt, till exempel sqrt(2).')

    K(FS, 3, p(r'Lös ekvationen \(\sin v=\cos20^\circ\) för \(0^\circ\le v\le180^\circ\).'),
      [li(r'Komplementvinkel: \(\cos20^\circ=\sin70^\circ\)', mt(r'\sin v=\sin70^\circ')),
       li(r'Symmetri i \(y\)-axeln', al(r'v_1&=70^\circ', r'v_2&=180^\circ-70^\circ=110^\circ'))],
      r'\(v=70^\circ\) eller \(v=110^\circ\)', r'I en rätvinklig triangel är \(\cos20^\circ=\sin70^\circ\). Vilken annan vinkel har samma sinusvärde?', [70, 110],
      formaga=('problemlösning', 'begrepp'))
    ordnad(U[-1], [70, 110], ['minsta vinkeln', 'största vinkeln'])

    # ================================================================== nivå 4
    K(FS, 4, p(r'Vinkeln \(v\) ligger i tredje kvadranten och \(\tan v=2\).') + p(r'Bestäm \(\sin v\cdot\cos v\).'),
      [li(r'Tangens: \(\tan v=\dfrac{\sin v}{\cos v}=2\)', mt(r'\sin v=2\cos v')),
       li(r'Enhetscirkeln: \(\cos^2v+\sin^2v=1\)', mt(r'\cos^2v+4\cos^2v=1\quad\Rightarrow\quad\cos^2v=\frac15')),
       li(r'Produkten', mt(r'\sin v\cdot\cos v=2\cos^2v=\frac25')),
       li('Tecken', p(r'I tredje kvadranten är både \(\sin v\) och \(\cos v\) negativa, så produkten är positiv.'))],
      r'\(\sin v\cdot\cos v=0{,}4\)', r'Skriv \(\sin v=2\cos v\) och sätt in i \(\sin^2v+\cos^2v=1\).', 0.4, tol=0,
      formaga=('problemlösning', 'procedur'))

    K(FK, 4, p(r'Triangeln \(OAP\) har hörn i origo, i \(A=(1,\,0)\) och i en punkt \(P\) på enhetscirkeln med vinkeln \(v\).')
      + p(r'För hur många vinklar \(v\), där \(0^\circ\le v\lt360^\circ\), är triangelns area \(\dfrac14\)?'),
      [li(r'Basen \(OA=1\), höjden \(|\sin v|\)', mt(r'\text{Arean}=\frac{|\sin v|}{2}')),
       li('Sätt arean till 1/4', mt(r'|\sin v|=\frac12')),
       li('Lösningarna', p(r'\(\sin v=\frac12\) ger \(30^\circ\) och \(150^\circ\). \(\sin v=-\frac12\) ger \(210^\circ\) och \(330^\circ\).'))],
      'Fyra vinklar.', r'Höjden mot basen \(OA\) är avståndet från \(P\) till \(x\)-axeln. Kan \(P\) ligga under \(x\)-axeln?', 4, tol=0,
      formaga=('problemlösning', 'resonemang'))

    K(FK, 4, p(r'En regelbunden sexhörning har alla hörn på enhetscirkeln. Ett hörn ligger i \((1,\,0)\).')
      + ec(0, sexhorning=True, label='Enhetscirkeln med en regelbunden sexhörning vars hörn ligger på cirkeln, ett hörn i (1, 0)')
      + p('Bestäm sexhörningens area exakt.'),
      [li(r'Hörnen ligger i vinklarna \(0^\circ,\,60^\circ,\,\dots,\,300^\circ\)', p(r'Sexhörningen består av sex likadana trianglar med spetsen i origo.')),
       li(r'En triangel: basen 1 längs \(x\)-axeln och höjden \(\sin60^\circ\)', mt(r'\frac{1\cdot\sin60^\circ}{2}=\frac{\sqrt3}{4}')),
       li('Sex trianglar', mt(r'6\cdot\frac{\sqrt3}{4}=\frac{3\sqrt3}{2}\approx2{,}60'))],
      r'Arean är \(\frac{3\sqrt3}{2}\).', r'Dela sexhörningen i sex trianglar med ett hörn i origo. Hur hög är triangeln med hörnen i \(0^\circ\) och \(60^\circ\)?',
      None, formaga=('problemlösning', 'procedur'))
    utr(U[-1], '3sqrt(3)/2', 'Skriv roten med sqrt, till exempel 2sqrt(3)/3.')

    K(FS, 4, p(r'Lös ekvationen \(\sin v=\sqrt3\cos v\) för \(0^\circ\le v\lt360^\circ\).'),
      [li(r'\(\cos v=0\) ger \(\sin v=\pm1\), som inte uppfyller ekvationen', p(r'Därför kan båda leden delas med \(\cos v\).')),
       li(r'Tangens: \(\tan v=\dfrac{\sin v}{\cos v}\)', mt(r'\tan v=\sqrt3')),
       li(r'\(\tan60^\circ=\sqrt3\), och tangens har samma värde efter ett halvt varv', al(r'v_1&=60^\circ', r'v_2&=60^\circ+180^\circ=240^\circ'))],
      r'\(v=60^\circ\) eller \(v=240^\circ\)', r'Dela med \(\cos v\). Vilken vinkel har tangensvärdet \(\sqrt3\)?', [60, 240],
      formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [60, 240], ['minsta vinkeln', 'största vinkeln'])

    # kontroller
    s, c = lambda v: math.sin(D(v)), lambda v: math.cos(D(v))
    assert abs(c(53.13) - 0.6) < 1e-4 and abs(s(160) - s(20)) < 1e-12 and abs(c(300) - c(60)) < 1e-12 and abs(s(240) + 3 ** .5 / 2) < 1e-12
    assert all(abs(s(v) - .5) < 1e-12 for v in (30, 150)) and all(abs(c(v) + 2 ** .5 / 2) < 1e-12 for v in (135, 225))
    assert abs(math.tan(D(135)) + 1) < 1e-12 and abs(10 * s(120) - 8.660254) < 1e-6 and abs(s(150) / 2 - .25) < 1e-12
    assert all(abs(2 * c(v) + 1) < 1e-12 for v in (120, 240)) and all(abs(s(v) - c(20)) < 1e-12 for v in (70, 110))
    assert abs(math.hypot(c(30) - c(150), s(30) - s(150)) - 3 ** .5) < 1e-12
    v = 180 + math.degrees(math.atan(2)); assert abs(s(v) * c(v) - .4) < 1e-12  # noqa: E702
    assert sum(1 for v in range(360) if abs(abs(s(v)) / 2 - .25) < 1e-12) == 4
    assert abs(6 * s(60) / 2 - 3 * 3 ** .5 / 2) < 1e-12 and all(abs(s(v) - 3 ** .5 * c(v)) < 1e-12 for v in (60, 240))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FS, FK} <= fam, fam
    nya = [O.rutnat(q) for q in O.numrera(bank, 4, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
