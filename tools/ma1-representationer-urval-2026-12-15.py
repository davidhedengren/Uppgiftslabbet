"""Ma1, området ”Koordinatsystem, formel, värdetabell och graf” (representationer), 2026-12-15.

Användaren: ”i ma1 i området funktion formel värdetabell och graf är det just nu många uppgifter som handlar om
räta linjens ekvation … jämför med dessa uppgifter [lärobokens 3115–3123], och gör liknande. Ändra de befintliga,
eller flytta dem till rätt område.” och ”jag vill ha många på nivå 1-2. eleverna har mycket svårt för detta”.

1. FLYTT: uppgifter där eleven själv måste bestämma linjens formel (lutning och m-värde ur tabell, graf, två punkter
   eller villkor, parallella linjer, okänt k) flyttas till Bestämma en linjär funktion, Linjära funktioner eller
   Räta linjens ekvation (1b/1c). Id, nivå och innehåll behålls. Inget omrTidigare/familjTidigare sätts, eftersom
   Kunskapsgymmet då skulle lyfta elevens värde i området till det nya området (historiken räknas om ändå).
2. NYA: 32 uppgifter på träningsnivå 1–2 i lärobokens stil (2.765–2.796), för 1a, 1b och 1c.
3. STRECKADE LINJER: användaren 2026-12-15: ”kan du byta ut de streckade linjerna mot linjer i en annan färg
   istället?” Alla grafer i området ritas heldragna. Där den andra linjen redan har en egen färg tas bara strecket bort
   (Ma1a 2.671 …, blå mot röd). I 6.10–6.82 är den streckade linjen mörkblå mot en ljusblå, så den blir röd (med sin
   etikett). 2.705 talar om den heldragna och den streckade grafen; den texten blir den röda och den blå.

Kör med --skriv för att spara. Idempotent."""
import json
import sys
from fractions import Fraction
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROT / 'tools'))
import bankobjekt as BO  # noqa: E402

FIL = ROT / 'uppgifterma1.js'

# ------------------------------------------------------------------------------------------------ flytt
TAB, VIL, PUN = 'Linjär funktion från tabell', 'Linjär funktion från villkor', 'Linjär funktion från två punkter'
GOF = 'Linjära funktioner i graf och formel'
BLF, LF, RLE = 'bestamma_linjar_funktion', 'linjara_funktioner', 'rata_linjens_ekvation'
FLYTT = {
    # Ma1a: formel ur värdetabell utan alternativ
    '2.665': (BLF, TAB), '2.673': (BLF, TAB), '2.678': (BLF, TAB), '2.684': (BLF, TAB), '2.687': (BLF, TAB),
    '2.737': (BLF, TAB), '2.742': (BLF, TAB), '2.748': (BLF, TAB), '2.756': (BLF, TAB), '2.757': (BLF, TAB),
    '2.760': (BLF, TAB), '2.762': (BLF, TAB), '2.753': (BLF, TAB), '2.549': (BLF, TAB),
    # Ma1a: okänd konstant eller linje ur villkor
    '2.708': (BLF, VIL), '2.744': (BLF, VIL), '2.743': (BLF, VIL), '2.751': (BLF, VIL), '2.758': (BLF, VIL),
    '2.755': (BLF, VIL), '2.763': (BLF, VIL), '2.70': (BLF, VIL),
    # Ma1a: linje genom två punkter
    '2.761': (BLF, PUN), '2.746': (BLF, PUN),
    # Ma1a: formel ur graf, parallell linje, förflyttad graf
    '2.733': (LF, GOF), '2.754': (LF, GOF), '2.764': (LF, GOF), '2.759': (LF, GOF),
    # Ma1b/1c
    '2.336': (BLF, TAB), '2.66': (BLF, TAB), '2.68': (BLF, TAB), '2.240': (BLF, TAB), '2.338': (BLF, TAB),
    '2.444': (BLF, TAB), '2.332': (BLF, VIL), '2.333': (BLF, VIL),
    '2.17': (RLE, 'Bestämma räta linjens ekvation'), '2.447': (RLE, 'Linje genom punkt med givet k-värde'),
}

# ------------------------------------------------------------------------------------------------ html
MELLAN = '<br><span aria-hidden="true" style="display:block;height:7px"></span>'


def p(x):
    return '<p>' + x + '</p>'


def mt(x):
    return '<div class="facit-matte">\\[' + x + '\\]</div>'


def li(rubrik, *delar):
    return '<li><p class="facit-rubrik">' + rubrik + '</p>' + ''.join(delar) + '</li>'


def facit(steg, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steg)
            + '</ol><p class="facit-svar"><strong>Svar:</strong> ' + svar + '</p></div>')


def facit_delar(delar):
    """delar: [(etikett, steg, svar)] -> huvudfacit med a), b) …"""
    ut = '<div class="facit-v2 facit-stegvis">'
    for et, steg, svar in delar:
        ut += ('<div class="facit-del"><span class="facit-mark">' + et + ')</span><div class="facit-arbete">'
               '<ol class="facit-steglista" role="list">' + ''.join(steg) + '</ol><p class="facit-svar">'
               '<strong>Svar:</strong> ' + svar + '</p></div></div>')
    return ut + '</div>'


def tal(v):
    if isinstance(v, str):
        return v
    v = Fraction(v).limit_denominator(1000)
    s = str(v.numerator) if v.denominator == 1 else f'{float(v):g}'.replace('.', ',')
    return s.replace('-', '−')


def tabell(xs, ys, rad=('x', 'y')):
    r = lambda namn, v: ('<tr><th scope="row">' + namn + '</th>' + ''.join('<td>' + tal(z) + '</td>' for z in v)
                         + '</tr>')
    return '<table class="data"><tbody>' + r(rad[0], xs) + r(rad[1], ys) + '</tbody></table>'


# ------------------------------------------------------------------------------------------------ svg
GRID, AX, RED, BLUE, GREEN = '#9b9faa', '#193447', '#b2371a', '#1f5f8b', '#2f7d32'


def graf(kurvor, x0, x1, y0, y1, aria, xsteg=1, ysteg=1, xlab=1, ylab=1, xnamn='x', ynamn='y', ruta=20,
         punkter=(), etiketter=()):
    """Koordinatsystem i samma stil som områdets övriga figurer. kurvor: [(f, färg, streckad)].
    xsteg/ysteg = värde per ruta, xlab/ylab = etikett var n:te ruta."""
    nx, ny = round((x1 - x0) / xsteg), round((y1 - y0) / ysteg)
    lang_x = len(xnamn) > 1
    L, T = 56, 30
    W = max(L + nx * ruta + (34 if lang_x else 44), L + 10 + 8 * len(ynamn) + 20)
    H = T + ny * ruta + (58 if lang_x else 40)
    X = lambda x: L + (x - x0) / xsteg * ruta
    Y = lambda y: T + (y1 - y) / ysteg * ruta
    g = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" viewBox="0 0 {W} {H}" '
         f'style="height:auto;max-width:100%" role="img" aria-label="{aria}">',
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="white" rx="8"/>',
         '<g font-family="Arial, sans-serif" font-size="14">']
    d = ''.join(f'M{X(x0 + i * xsteg):g} {T}v{ny * ruta}' for i in range(nx + 1))
    d += ''.join(f'M{L} {Y(y0 + j * ysteg):g}h{nx * ruta}' for j in range(ny + 1))
    g.append(f'<path d="{d}" fill="none" stroke="{GRID}" stroke-width="1.2" />')
    ax_y = Y(0) if y0 <= 0 <= y1 else Y(y0)
    ax_x = X(0) if x0 <= 0 <= x1 else X(x0)
    hx = L + nx * ruta + (6 if lang_x else 14)
    g.append(f'<path d="M{L} {ax_y:g}H{hx} M{ax_x:g} {T + ny * ruta}V{T - 15}" fill="none" '
             f'stroke="{AX}" stroke-width="1.8" />')
    g.append(f'<path fill="{AX}" d="M{hx + 1} {ax_y:g}l-9 -4v8Z M{ax_x:g} {T - 17}l-4 9h8Z"/>')
    nederst = T + ny * ruta + 20
    if lang_x:
        g.append(f'<text x="{(L + X(x1)) / 2:g}" y="{nederst + 20}" text-anchor="middle" fill="{AX}">{xnamn}</text>')
    else:
        g.append(f'<text x="{hx + 8}" y="{ax_y + 5:g}" text-anchor="start" fill="{AX}" font-style="italic">{xnamn}</text>')
    yst = '' if len(ynamn) > 1 else ' font-style="italic"'
    g.append(f'<text x="{ax_x + 10:g}" y="{T - 14}" text-anchor="start" fill="{AX}"{yst}>{ynamn}</text>')
    for i in range(0, nx + 1, xlab):
        v = x0 + i * xsteg
        g.append(f'<text x="{X(v):g}" y="{nederst}" text-anchor="middle" fill="{AX}">{tal(v)}</text>')
    for j in range(0, ny + 1, ylab):
        v = y0 + j * ysteg
        g.append(f'<text x="{L - 8}" y="{Y(v) + 5:g}" text-anchor="end" fill="{AX}">{tal(v)}</text>')
    for f, farg, streck in kurvor:
        pts, segs = [], []
        for k in range(401):
            x = x0 + (x1 - x0) * k / 400
            y = f(x)
            if y0 - 1e-9 <= y <= y1 + 1e-9:
                pts.append(f'{X(x):.1f} {Y(y):.1f}')
            elif pts:
                segs.append(pts); pts = []
        if pts:
            segs.append(pts)
        dd = ''.join('M' + 'L'.join(s) for s in segs)
        sd = ' stroke-dasharray="9 6"' if streck else ''
        g.append(f'<path d="{dd}" fill="none" stroke="{farg}" stroke-width="2.9"{sd} />')
    for (px, py, farg) in punkter:
        g.append(f'<circle cx="{X(px):g}" cy="{Y(py):g}" r="4.5" fill="{farg}" />')
    for (tx, ty, text, farg) in etiketter:
        g.append(f'<text x="{X(tx):g}" y="{Y(ty):g}" text-anchor="middle" fill="{farg}" font-weight="bold">{text}</text>')
    g.append('</g></svg>')
    return '<span class="fig">' + ''.join(g) + '</span>'


# ------------------------------------------------------------------------------------------------ uppgifter
BAS = {'kap': 2, 'omr': 'representationer', 'kurs': ['1a', '1b', '1c'], 'niva': 'E', 'miniräknare': False,
       'geogebra': False, 'spel': True, 'självrättning': True}
NYA = []


def ny(id_, familj, niva, poang, formaga, t, ledtrad, s, **svar):
    u = dict(id=id_, **BAS)
    u.update(familj=familj, traningsniva=niva, poang=poang, formaga=formaga, arbetsinsats=int(poang[0]), t=t,
             ledtrad=ledtrad, s=s)
    u.update(svar)
    NYA.append(u)


def num(v):
    return dict(svarstyp='numeriskt', rättSvar=v, tolerans=1e-09, svarFormat='numeriskt')


def flera(vals, etik):
    return dict(svarstyp='flera_delar', rättSvar=list(vals), tolerans=[1e-09] * len(vals), svarEtiketter=etik,
                svarsstruktur='ordnad', svarFormat=['numeriskt'] * len(vals))


def utt(v):
    return dict(svarstyp='uttryck', rättSvar=v, tolerans=None, svarFormat='uttryck')


def alt(ratt, fel):
    """fel: [(text, kommentar)]; det rätta alternativet läggs på plats enligt ordningen i listan."""
    lst = [dict(txt=t, ratt=False, kommentar=k) for t, k in fel]
    pos = sum(map(ord, ratt)) % (len(fel) + 1)
    lst.insert(pos, dict(txt=ratt, ratt=True))
    return dict(svarstyp='alternativ', rättSvar=None, tolerans=None, alternativ=lst, visaAlternativ=True)


def delkort(intro, delar):
    """delar: [(etikett, fråga, steg, svar, ledtrad, niva)] -> spelDelar med samma inledning."""
    return dict(spelDelning='deluppgifter', spelIntro=intro, spelDelar=[
        dict(etikett=et, t=intro + p(fr), s=facit(steg, sv), ledtrad=ld, traningsniva=nv, niva='E', poang='1/0/0',
             arbetsinsats=1, miniräknare=False, geogebra=False) for et, fr, steg, sv, ld, nv in delar])


FV, GV, OF, TF, GF, SK, TGT = ('Från formel till värdetabell', 'Från graf till värdetabell', 'Från ord till formel',
                              'Från tabell till formel', 'Växla mellan graf och formel', 'Grafer och skärningspunkter',
                              'Växla mellan text, graf och tabell')

# ---------- Från formel till värdetabell
ny('2.765', FV, 1, '1/0/0', ['procedur'],
   p(r'Äpplen kostar 25 kr per kilogram. Priset \(y\) kr för \(x\) kg äpplen ges av formeln \(y=25x\).')
   + p('Vad kostar 3 kg äpplen?'),
   p(r'Byt ut \(x\) mot antalet kilogram.'),
   facit([li(r'Sätt in \(x=3\) i formeln \(y=25x\)', mt(r'y=25\cdot3=75'))], '3 kg äpplen kostar 75 kr.'),
   **num(75), svarEnhet='kr')
ny('2.766', FV, 1, '1/0/0', ['procedur'],
   p(r'En funktion beskrivs med formeln \(y=2x-7\).') + p(r'Beräkna \(y\) då \(x=-3\).'),
   p(r'Byt ut \(x\) mot \(-3\). Sätt gärna en parentes runt talet.'),
   facit([li(r'Sätt in \(x=-3\) i formeln \(y=2x-7\)', mt(r'y=2\cdot(-3)-7=-6-7=-13'))], r'\(y=-13\).'),
   **num(-13))
ny('2.767', FV, 1, '1/0/0', ['procedur'],
   p(r'Fyll i värdetabellen för funktionen \(y=x+4\).') + tabell([-2, 0, 3], ['?', '?', '?']),
   p(r'Lägg till 4 till varje värde på \(x\).'),
   facit([li(r'Sätt in varje \(x\) i formeln \(y=x+4\)', mt(r'-2+4=2,\qquad 0+4=4,\qquad 3+4=7')),
          li('Den ifyllda värdetabellen', tabell([-2, 0, 3], [2, 4, 7]))], 'Från vänster blir talen 2, 4 och 7.'),
   **flera([2, 4, 7], ['y när x = −2', 'y när x = 0', 'y när x = 3']))
ny('2.768', FV, 1, '1/0/0', ['procedur'],
   p(r'En påse innehåller 9 kakor. När \(x\) kakor har ätits finns \(y=9-x\) kakor kvar.')
   + p('Hur många kakor har ätits när påsen är tom?'),
   p(r'Påsen är tom när \(y=0\).'),
   facit([li(r'Påsen är tom: sätt \(y=0\) i formeln \(y=9-x\)', mt(r'0=9-x')),
          li(r'Vilket tal ska dras från 9 för att det ska bli 0?', mt(r'x=9'))], '9 kakor har ätits.'),
   **num(9))
ny('2.769', FV, 2, '1/0/0', ['procedur'],
   p(r'En elektriker tar 350 kr för att komma och 500 kr per timme. Kostnaden \(y\) kr för ett jobb som tar '
     r'\(x\) timmar är \(y=350+500x\).') + p('Ett jobb kostade 2 350 kr. Hur många timmar tog det?'),
   p(r'Sätt \(y=2350\) i formeln och lös ekvationen.'),
   facit([li(r'Sätt in \(y=2350\) i formeln \(y=350+500x\)', mt(r'2350=350+500x')),
          li('Dra bort startavgiften 350 kr från båda leden', mt(r'2000=500x')),
          li('Dela båda leden med 500', mt(r'x=4'))], 'Jobbet tog 4 timmar.'),
   **num(4), svarEnhet='h')
ny('2.770', FV, 2, '2/0/0', ['procedur'],
   p(r'Funktionen \(y=6x-2\) beskrivs också i värdetabellen.') + p('Vilka tal saknas?')
   + tabell([0, 1, '?', 5], ['?', 4, 16, '?']),
   p(r'Där \(x\) saknas sätter du in \(y\)-värdet i formeln och löser ekvationen.'),
   facit([li(r'Sätt in \(x=0\) och \(x=5\) i formeln \(y=6x-2\)', mt(r'6\cdot0-2=-2,\qquad 6\cdot5-2=28')),
          li(r'Sätt \(y=16\) och lös ekvationen', mt(r'6x-2=16\ \Rightarrow\ 6x=18\ \Rightarrow\ x=3')),
          li('Den ifyllda värdetabellen', tabell([0, 1, 3, 5], [-2, 4, 16, 28]))],
         'Från vänster blir talen −2, 3 och 28.'),
   **flera([-2, 3, 28], ['y när x = 0', 'x när y = 16', 'y när x = 5']))
ny('2.771', FV, 2, '2/0/0', ['procedur'],
   p(r'En funktion beskrivs med formeln \(y=1{,}5x+2\).') + p('Vilka tal saknas i värdetabellen?')
   + tabell([2, 6, '?'], ['?', '?', 14]),
   p(r'Räkna \(1{,}5\cdot x\) först och lägg sedan till 2.'),
   facit([li(r'Sätt in \(x=2\) och \(x=6\) i formeln \(y=1{,}5x+2\)',
             mt(r'1{,}5\cdot2+2=5,\qquad 1{,}5\cdot6+2=11')),
          li(r'Sätt \(y=14\) och lös ekvationen', mt(r'1{,}5x+2=14\ \Rightarrow\ 1{,}5x=12\ \Rightarrow\ x=8')),
          li('Den ifyllda värdetabellen', tabell([2, 6, 8], [5, 11, 14]))], 'Från vänster blir talen 5, 11 och 8.'),
   **flera([5, 11, 8], ['y när x = 2', 'y när x = 6', 'x när y = 14']))
ny('2.772', FV, 1, '1/0/0', ['begrepp'],
   p(r'Vilken av punkterna ligger på grafen till \(y=x+3\)?'),
   p(r'Sätt in punktens \(x\)-värde i formeln. Får du punktens \(y\)-värde?'),
   facit([li(r'En punkt \((x,y)\) ligger på grafen om formeln \(y=x+3\) ger rätt \(y\)', p(r'Pröva \((2,5)\): \(2+3=5\). Det stämmer.')),
          li('Kontrollera de andra punkterna', p(r'\((5,2)\): \(5+3=8\ne2\). \((3,0)\): \(3+3=6\ne0\). '
                                                 r'\((1,3)\): \(1+3=4\ne3\).'))], r'\((2,5)\).'),
   **alt(r'\((2,5)\)', [(r'\((5,2)\)', 'Här har x och y bytt plats. För x = 5 ger formeln y = 8.'),
                        (r'\((3,0)\)', 'För x = 3 ger formeln y = 6, inte 0.'),
                        (r'\((1,3)\)', 'För x = 1 ger formeln y = 4, inte 3.')]))

# ---------- Från graf till värdetabell
F773 = graf([(lambda x: 2 * x + 2, RED, False)], 0, 7, 0, 16, 'Rät linje genom (0, 2) och (6, 14). Tid i minuter på x-axeln, vatten i liter på y-axeln.',
            ysteg=2, xnamn='Tid (min)', ynamn='Vatten (liter)')
ny('2.773', GV, 1, '1/0/0', ['begrepp'],
   p('Grafen visar hur mycket vatten som finns i en hink medan den fylls.') + F773
   + p('Hur mycket vatten finns i hinken efter 4 minuter?'),
   p('Gå från 4 på den vågräta axeln rakt upp till grafen och sedan åt vänster.'),
   facit([li('Läs av grafen där tiden är 4 minuter', p('Rakt ovanför 4 på den vågräta axeln ligger grafen vid 10 på den lodräta axeln.'))],
         'Efter 4 minuter finns 10 liter i hinken.'), **num(10), svarEnhet='liter')
F774 = graf([(lambda x: 6 - x, RED, False)], -1, 7, -1, 7, 'Rät linje genom (0, 6) och (6, 0).')
ny('2.774', GV, 1, '1/0/0', ['begrepp'],
   p(r'För vilket värde på \(x\) är \(y=2\)? Läs av i grafen.') + F774,
   p(r'Leta upp 2 på \(y\)-axeln och gå vågrätt till grafen.'),
   facit([li(r'Gå från \(y=2\) vågrätt till grafen', p(r'Grafen går genom punkten \((4,2)\). Gå rakt ned till \(x\)-axeln.'))],
         r'\(x=4\).'), **num(4))
F775 = graf([(lambda x: 2 * x - 4, RED, False)], -2, 5, -6, 6, 'Rät linje genom (0, −4) och (2, 0).')
ny('2.775', GV, 1, '1/0/0', ['begrepp'],
   p('Läs av i grafen.') + F775 + p(r'a) Vilket värde har \(y\) när \(x=0\)?') + p(r'b) Vilket värde har \(x\) när \(y=0\)?'),
   p(r'Där \(x=0\) skär grafen \(y\)-axeln. Där \(y=0\) skär den \(x\)-axeln.'),
   facit_delar([('a', [li(r'\(x=0\) där grafen skär \(y\)-axeln', p(r'Grafen skär \(y\)-axeln vid \(-4\).'))], r'\(y=-4\).'),
                ('b', [li(r'\(y=0\) där grafen skär \(x\)-axeln', p(r'Grafen skär \(x\)-axeln vid 2.'))], r'\(x=2\).')]),
   **flera([-4, 2], ['a', 'b']),
   **delkort(p('Läs av i grafen.') + F775, [
       ('a', r'Vilket värde har \(y\) när \(x=0\)?', [li(r'\(x=0\) där grafen skär \(y\)-axeln', p(r'Grafen skär \(y\)-axeln vid \(-4\).'))],
        r'\(y=-4\).', p(r'Var på grafen är \(x=0\)?'), 1),
       ('b', r'Vilket värde har \(x\) när \(y=0\)?', [li(r'\(y=0\) där grafen skär \(x\)-axeln', p(r'Grafen skär \(x\)-axeln vid 2.'))],
        r'\(x=2\).', p(r'Var på grafen är \(y=0\)?'), 1)]))
F776 = graf([(lambda x: -2 * x + 1, RED, False)], -2, 4, -6, 6, 'Rät linje genom (0, 1) och (1, −1).')
ny('2.776', GV, 2, '2/0/0', ['begrepp'],
   p('Grafen och värdetabellen beskriver samma funktion. Vilka tal saknas i värdetabellen?') + F776
   + tabell([-1, 0, '?', 2], ['?', '?', -1, '?']),
   p(r'Leta upp varje känt tal på rätt axel och läs av det andra talet i samma punkt på grafen.'),
   facit([li(r'Läs av \(y\) för \(x=-1\), \(x=0\) och \(x=2\)', p(r'Grafen går genom \((-1,3)\), \((0,1)\) och \((2,-3)\).')),
          li(r'Läs av \(x\) för \(y=-1\)', p(r'Grafen går genom \((1,-1)\).')),
          li('Den ifyllda värdetabellen', tabell([-1, 0, 1, 2], [3, 1, -1, -3]))],
         'Från vänster blir talen 3, 1, 1 och −3.'),
   **flera([3, 1, 1, -3], ['y när x = −1', 'y när x = 0', 'x när y = −1', 'y när x = 2']))
F777 = graf([(lambda x: x * x - 1, RED, False)], -3, 3, -2, 8, 'Grafen till y = x² − 1, en böjd kurva med lägsta punkt (0, −1) som går genom (−2, 3) och (2, 3).')
INT777 = p(r'Grafen visar funktionen \(y=x^2-1\). Grafen är inte en rät linje, men du läser av den på samma sätt.') + F777
FA777 = [li(r'Gå från \(x=2\) rakt upp till grafen', p(r'Grafen går genom \((2,3)\).')),
         li(r'Kontrollera med formeln \(y=x^2-1\)', mt(r'2^2-1=3'))]
FB777 = [li(r'Läs av \(y\) när \(x=2\)', p(r'Grafen går genom \((2,3)\), så \(y=3\).')),
         li(r'Gå från \(y=3\) vågrätt åt vänster till grafen', p(r'Grafen går också genom \((-2,3)\).')),
         li(r'Kontrollera med formeln \(y=x^2-1\)', mt(r'(-2)^2-1=3'))]
FR777 = r'För vilket annat värde på \(x\) än \(x=2\) har \(y\) samma värde?'
ny('2.777', GV, 2, '2/0/0', ['begrepp'],
   INT777 + p(r'a) Vilket värde har \(y\) när \(x=2\)?') + p('b) ' + FR777),
   p(r'Leta upp talet på rätt axel och gå till grafen. I b) går du vågrätt till grafens andra sida.'),
   facit_delar([('a', FA777, r'\(y=3\).'), ('b', FB777, r'\(x=-2\).')]),
   **flera([3, -2], ['a', 'b']),
   **delkort(INT777, [
       ('a', r'Vilket värde har \(y\) när \(x=2\)?', FA777, r'\(y=3\).', p(r'Leta upp 2 på \(x\)-axeln.'), 1),
       ('b', FR777, FB777, r'\(x=-2\).', p(r'Läs först av \(y\) vid \(x=2\). Gå sedan vågrätt till grafens andra sida.'), 2)]))
F778 = graf([(lambda x: 50 + 10 * x, RED, False)], 0, 10, 0, 160, 'Rät linje genom (0, 50) och (10, 150). Sträcka i km på x-axeln, pris i kr på y-axeln.',
            ysteg=10, ylab=2, xnamn='Sträcka (km)', ynamn='Pris (kr)')
INT778 = p('Grafen visar priset för en taxiresa.') + F778
ny('2.778', GV, 2, '2/0/0', ['begrepp'],
   INT778 + p('a) Hur mycket kostar resan innan bilen har kört något?') + p('b) Hur långt kan du åka för 120 kr?'),
   p('Startavgiften är priset när sträckan är 0 km.'),
   facit_delar([('a', [li('Läs av priset när sträckan är 0 km', p('Grafen börjar vid 50 kr på den lodräta axeln.'))], 'Resan kostar 50 kr från start.'),
                ('b', [li('Gå från 120 kr vågrätt till grafen', p('Grafen når 120 kr rakt ovanför 7 km.'))], 'Du kan åka 7 km.')]),
   **flera([50, 7], ['a', 'b']),
   **delkort(INT778, [
       ('a', 'Hur mycket kostar resan innan bilen har kört något?',
        [li('Läs av priset när sträckan är 0 km', p('Grafen börjar vid 50 kr på den lodräta axeln.'))], 'Resan kostar 50 kr från start.',
        p('Vilken sträcka har bilen kört i början?'), 1),
       ('b', 'Hur långt kan du åka för 120 kr?',
        [li('Gå från 120 kr vågrätt till grafen', p('Grafen når 120 kr rakt ovanför 7 km.'))], 'Du kan åka 7 km.',
        p('Leta upp 120 på den lodräta axeln.'), 2)]))
NYA[-1]['spelDelar'][0].update(svarEnhet='kr')
NYA[-1]['spelDelar'][1].update(svarEnhet='km')

# ---------- Från ord till formel
ny('2.779', OF, 1, '1/0/0', ['begrepp'],
   p(r'En funktion beskrivs med orden ”\(y\) är fyra gånger \(x\)”.') + p('Beskriv funktionen med en formel.'),
   p('”Fyra gånger” betyder att du multiplicerar med 4.'),
   facit([li(r'”Fyra gånger \(x\)” skrivs som en multiplikation', mt(r'y=4\cdot x=4x'))], r'\(y=4x\).'), **utt('4*x'))
ny('2.780', OF, 1, '1/0/0', ['begrepp'],
   p(r'En funktion beskrivs med orden ”\(y\) är sju mindre än \(x\)”.') + p('Beskriv funktionen med en formel.'),
   p(r'Sju mindre än ett tal: börja med talet och dra bort 7.'),
   facit([li(r'”Sju mindre än \(x\)” betyder att 7 dras bort från \(x\)', mt(r'y=x-7'))], r'\(y=x-7\).'), **utt('x-7'))
ny('2.781', OF, 1, '1/0/0', ['modellering'],
   p(r'En biobiljett kostar 110 kr. Beskriv kostnaden \(y\) kr för \(x\) biljetter med en formel.'),
   p(r'Vad kostar 2 biljetter? Och 3? Gör likadant med \(x\) biljetter.'),
   facit([li('Kostnaden är priset per biljett gånger antalet biljetter', mt(r'y=110\cdot x=110x'))], r'\(y=110x\).'),
   **utt('110*x'))
ny('2.782', OF, 2, '1/0/0', ['modellering'],
   p(r'Leon har 500 kr. Varje vecka sparar han 75 kr till. Beskriv med en formel hur mycket pengar \(y\) kr han har '
     r'efter \(x\) veckor.'),
   p('Hur mycket har han från början? Hur mycket mer får han för varje vecka?'),
   facit([li('Startbeloppet är 500 kr', p(r'Det finns redan innan någon vecka har gått, alltså även när \(x=0\).')),
          li(r'75 kr för varje vecka ger \(75x\) kr efter \(x\) veckor', mt(r'y=500+75x'))], r'\(y=500+75x\).'),
   **utt('500+75*x'))
ny('2.783', OF, 2, '1/0/0', ['modellering'],
   p(r'En duschtank rymmer 60 liter vatten. När duschen är på rinner 8 liter ut per minut. Beskriv med en formel hur '
     r'mycket vatten \(y\) liter som finns kvar efter \(x\) minuter.'),
   p(r'Vattnet minskar. Ska \(8x\) läggas till eller dras bort från 60?'),
   facit([li('Från början finns 60 liter', p('Varje minut försvinner 8 liter.')),
          li(r'Efter \(x\) minuter har \(8x\) liter runnit ut', mt(r'y=60-8x'))], r'\(y=60-8x\).'),
   **utt('60-8*x'))

# ---------- Från tabell till formel (välj bland alternativ)
ny('2.784', TF, 1, '1/0/0', ['begrepp'],
   p('Vilken funktion hör till värdetabellen?') + tabell([0, 1, 2, 3], [0, 5, 10, 15]),
   p(r'Pröva formlerna med talparen. Börja med \(x=1\).'),
   facit([li('Pröva med talparen i tabellen', p(r'\(y=5x\) ger \(5\cdot0=0\), \(5\cdot1=5\), \(5\cdot2=10\) och \(5\cdot3=15\).')),
          li('Kontrollera de andra formlerna', p(r'\(y=x+5\) ger 5 när \(x=0\). \(y=5\) ger 5 för alla \(x\). \(y=x+4\) ger 4 när \(x=0\).'))],
         r'\(y=5x\).'),
   **alt(r'\(y=5x\)', [(r'\(y=x+5\)', 'För x = 0 ger formeln y = 5. Tabellen visar 0.'),
                       (r'\(y=5\)', 'Formeln ger y = 5 för alla x, men tabellen visar olika värden.'),
                       (r'\(y=x+4\)', 'För x = 0 ger formeln y = 4. Tabellen visar 0.')]))
ny('2.785', TF, 1, '1/0/0', ['begrepp'],
   p('Vilken funktion hör till värdetabellen?') + tabell([0, 1, 2], [10, 9, 8]),
   p(r'Ökar eller minskar \(y\) när \(x\) ökar? Pröva sedan med talparen.'),
   facit([li('Pröva med talparen i tabellen', p(r'\(y=10-x\) ger \(10-0=10\), \(10-1=9\) och \(10-2=8\).')),
          li('Kontrollera de andra formlerna', p(r'\(y=x+10\) ger 11 när \(x=1\). \(y=10x\) ger 0 när \(x=0\). \(y=9-x\) ger 9 när \(x=0\).'))],
         r'\(y=10-x\).'),
   **alt(r'\(y=10-x\)', [(r'\(y=x+10\)', 'För x = 1 ger formeln y = 11. Tabellen visar 9.'),
                         (r'\(y=10x\)', 'För x = 0 ger formeln y = 0. Tabellen visar 10.'),
                         (r'\(y=9-x\)', 'För x = 0 ger formeln y = 9. Tabellen visar 10.')]))
ny('2.786', TF, 2, '1/0/0', ['begrepp'],
   p('Värdetabellen hör till en av funktionerna. Vilken?') + tabell([1, 2, 4], [1, 3, 7]),
   p('Pröva varje formel med alla tre talparen. Flera formler kan passa det första talparet.'),
   facit([li(r'Pröva \(y=2x-1\) med talparen', p(r'\(2\cdot1-1=1\), \(2\cdot2-1=3\) och \(2\cdot4-1=7\). Alla stämmer.')),
          li('Kontrollera de andra formlerna', p(r'\(y=x\) ger 2 när \(x=2\). \(y=3x-2\) ger 4 när \(x=2\). \(y=x+2\) ger 3 när \(x=1\).'))],
         r'\(y=2x-1\).'),
   **alt(r'\(y=2x-1\)', [(r'\(y=x\)', 'Formeln stämmer för x = 1, men för x = 2 ger den y = 2. Tabellen visar 3.'),
                         (r'\(y=3x-2\)', 'Formeln stämmer för x = 1, men för x = 2 ger den y = 4. Tabellen visar 3.'),
                         (r'\(y=x+2\)', 'För x = 1 ger formeln y = 3. Tabellen visar 1.')]))
ny('2.787', TF, 2, '1/0/0', ['begrepp'],
   p(r'I ett glasskafé kostar \(x\) glassar \(y\) kr. Priserna står i värdetabellen. Vilken formel passar?')
   + tabell([1, 2, 3], [18, 32, 46], ('Antal glassar, x', 'Pris (kr), y')),
   p('Pröva varje formel med alla tre talparen.'),
   facit([li(r'Pröva \(y=14x+4\) med talparen', p(r'\(14\cdot1+4=18\), \(14\cdot2+4=32\) och \(14\cdot3+4=46\). Alla stämmer.')),
          li('Kontrollera de andra formlerna', p(r'\(y=18x\) ger 36 när \(x=2\). \(y=16x+2\) ger 34 när \(x=2\). \(y=x+17\) ger 19 när \(x=2\).'))],
         r'\(y=14x+4\).'),
   **alt(r'\(y=14x+4\)', [(r'\(y=18x\)', 'Formeln stämmer för en glass, men för två glassar ger den 36 kr. Tabellen visar 32 kr.'),
                          (r'\(y=16x+2\)', 'Formeln stämmer för en glass, men för två glassar ger den 34 kr. Tabellen visar 32 kr.'),
                          (r'\(y=x+17\)', 'Formeln stämmer för en glass, men för två glassar ger den 19 kr. Tabellen visar 32 kr.')]))

# ---------- Växla mellan graf och formel (välj bland alternativ)
F788 = graf([(lambda x: 2 * x, RED, False)], -3, 3, -6, 6, 'Rät linje genom origo och (2, 4).')
ny('2.788', GF, 1, '1/0/0', ['begrepp'],
   p('Vilken formel hör till grafen?') + F788,
   p(r'Läs av en punkt på grafen, till exempel där \(x=1\) eller \(x=2\). Vilken formel ger samma \(y\)?'),
   facit([li('Läs av två punkter på grafen', p(r'Grafen går genom \((0,0)\) och \((2,4)\).')),
          li(r'Pröva \(y=2x\)', p(r'\(2\cdot0=0\) och \(2\cdot2=4\). Båda stämmer.'))], r'\(y=2x\).'),
   **alt(r'\(y=2x\)', [(r'\(y=x+2\)', 'För x = 0 ger formeln y = 2, men grafen går genom origo.'),
                       (r'\(y=2\)', 'Formeln ger en vågrät linje där y alltid är 2.'),
                       (r'\(y=\frac{x}{2}\)', 'För x = 2 ger formeln y = 1. Grafen visar 4.')]))
F789 = graf([(lambda x: 4 - 2 * x, RED, False)], -2, 4, -4, 8, 'Rät linje genom (0, 4) och (2, 0).')
ny('2.789', GF, 2, '1/0/0', ['begrepp'],
   p('Grafen hör till en av funktionerna. Vilken?') + F789,
   p('Läs av var grafen skär axlarna. Pröva sedan formlerna med de två punkterna.'),
   facit([li('Läs av två punkter på grafen', p(r'Grafen går genom \((0,4)\) och \((2,0)\).')),
          li(r'Pröva \(y=4-2x\)', p(r'\(4-2\cdot0=4\) och \(4-2\cdot2=0\). Båda stämmer.'))], r'\(y=4-2x\).'),
   **alt(r'\(y=4-2x\)', [(r'\(y=2x+4\)', 'Formeln stämmer för x = 0, men för x = 2 ger den y = 8. Grafen visar 0.'),
                         (r'\(y=4-x\)', 'Formeln stämmer för x = 0, men för x = 2 ger den y = 2. Grafen visar 0.'),
                         (r'\(y=2-4x\)', 'För x = 0 ger formeln y = 2. Grafen visar 4.')]))
F790 = graf([(lambda x: x - 2, RED, False), (lambda x: 2 - x, BLUE, False), (lambda x: 2 * x, GREEN, False)], -3, 4, -5, 6,
            'Tre räta linjer. A är röd och går genom (0, −2) och (2, 0). B är blå och går genom (0, 2) och (2, 0). C är grön och går genom origo och (2, 4).',
            etiketter=[(3.6, 2.4, 'A', RED), (3.5, -3.0, 'B', BLUE), (1.9, 5.5, 'C', GREEN)])
ny('2.790', GF, 2, '1/0/0', ['begrepp'],
   p(r'Figuren visar tre grafer. Vilken av dem hör till funktionen \(y=x-2\)?') + F790,
   p(r'Var ska grafen till \(y=x-2\) skära \(y\)-axeln? Ökar eller minskar den?'),
   facit([li(r'Sätt in \(x=0\) i formeln \(y=x-2\)', p(r'\(y=-2\). Grafen skär \(y\)-axeln vid \(-2\).')),
          li('Jämför med figuren', p(r'Bara graf A går genom \((0,-2)\). Den går också genom \((2,0)\), och \(2-2=0\).'))],
         'Graf A.'),
   **alt('Graf A', [('Graf B', 'Graf B skär y-axeln vid 2 och hör till y = 2 − x.'),
                    ('Graf C', 'Graf C går genom origo och hör till y = 2x.')]))

# ---------- Grafer och skärningspunkter
ny('2.791', SK, 1, '1/0/0', ['procedur'],
   p(r'Grafen till \(y=3x+6\) skär \(y\)-axeln. Vilket värde har \(y\) i skärningspunkten?'),
   p(r'På \(y\)-axeln är \(x=0\).'),
   facit([li(r'På \(y\)-axeln är \(x=0\): sätt in i formeln \(y=3x+6\)', mt(r'y=3\cdot0+6=6'))], r'Grafen skär \(y\)-axeln där \(y=6\).'),
   **num(6))
ny('2.792', SK, 2, '1/0/0', ['procedur'],
   p(r'Grafen till \(y=2x-8\) skär \(x\)-axeln. Vilket värde har \(x\) i skärningspunkten?'),
   p(r'På \(x\)-axeln är \(y=0\). Sätt in det och lös ekvationen.'),
   facit([li(r'På \(x\)-axeln är \(y=0\): sätt in i formeln \(y=2x-8\)', mt(r'0=2x-8')),
          li('Lös ekvationen', mt(r'2x=8\ \Rightarrow\ x=4'))], r'Grafen skär \(x\)-axeln där \(x=4\).'), **num(4))
F793 = graf([(lambda x: 12 - x, RED, False), (lambda x: 8 - 0.5 * x, BLUE, False)], 0, 14, 0, 14,
            'Två räta linjer. Det röda ljuset börjar på 12 cm och når 0 efter 12 timmar. Det blå ljuset börjar på 8 cm och når 0 efter 16 timmar. Linjerna möts i (8, 4).',
            xnamn='Tid (h)', ynamn='Längd (cm)', xlab=2, ylab=2,
            etiketter=[(2.2, 11.4, 'Ljus A', RED), (2.2, 5.2, 'Ljus B', BLUE)])
ny('2.793', SK, 2, '1/0/0', ['begrepp'],
   p('Två ljus tänds samtidigt. Graferna visar hur långa ljusen är medan de brinner.') + F793
   + p('Efter hur många timmar är ljusen lika långa?'),
   p('Ljusen är lika långa där graferna skär varandra. Läs av tiden på den vågräta axeln.'),
   facit([li('Lika långa ljus: där graferna skär varandra', p(r'Graferna möts i punkten \((8,4)\).')),
          li('Läs av tiden i skärningspunkten', p('Skärningspunkten ligger rakt ovanför 8 timmar. Då är båda ljusen 4 cm.'))],
         'Efter 8 timmar.'), **num(8), svarEnhet='h')
ny('2.794', SK, 2, '2/0/0', ['procedur'],
   p(r'Graferna till \(y=x+4\) och \(y=3x\) skär varandra.') + p(r'Gör en värdetabell för båda funktionerna med '
     r'\(x=0\), 1, 2 och 3. Använd tabellen för att hitta skärningspunkten.'),
   p(r'Skärningspunkten är där båda funktionerna har samma \(y\) för samma \(x\).'),
   facit([li('Värdetabell för båda funktionerna',
             '<table class="data"><tbody><tr><th scope="row">x</th><td>0</td><td>1</td><td>2</td><td>3</td></tr>'
             '<tr><th scope="row">\\(x+4\\)</th><td>4</td><td>5</td><td>6</td><td>7</td></tr>'
             '<tr><th scope="row">\\(3x\\)</th><td>0</td><td>3</td><td>6</td><td>9</td></tr></tbody></table>'),
          li('Leta efter samma y-värde i samma kolumn', p(r'När \(x=2\) ger båda formlerna \(y=6\).'))], r'\((2,6)\).'),
   svarstyp='punkt', rättSvar='(2,6)', tolerans=None, svarFormat='punkt')

# ---------- Växla mellan text, graf och tabell
ny('2.795', TGT, 1, '1/0/0', ['procedur'],
   p('En kanna rymmer 1,5 liter. Värdetabellen visar hur många liter vatten som går åt för att fylla olika många '
     'kannor. Vilket tal saknas?') + tabell([1, 2, 3, 4], [1.5, 3, '?', 6], ('Antal kannor', 'Vatten (liter)')),
   p('Varje kanna till ger 1,5 liter mer.'),
   facit([li(r'Vattnet är 1,5 liter gånger antalet kannor', mt(r'1{,}5\cdot3=4{,}5'))], '4,5 liter.'),
   **num(4.5), svarEnhet='liter')
INT796 = p('Mia cyklar med farten 15 km/h hela tiden.')
D796 = [('a', r'Beskriv sträckan \(y\) km efter \(x\) timmar med en formel.',
         [li('Varje timme cyklar Mia 15 km', mt(r'y=15\cdot x=15x'))], r'\(y=15x\).', p('Hur långt cyklar hon på 1 timme? På 2 timmar?'), 1),
        ('b', 'Hur långt har Mia cyklat efter 3 timmar?',
         [li(r'Sträckan efter \(x\) timmar är \(y=15x\). Sätt in \(x=3\)', mt(r'y=15\cdot3=45'))], 'Mia har cyklat 45 km.', p('Sätt in tiden i formeln.'), 1),
        ('c', 'Hur lång tid tar det för Mia att cykla 60 km?',
         [li(r'Sträckan efter \(x\) timmar är \(y=15x\). Sätt in \(y=60\)', mt(r'60=15x')), li('Dela båda leden med 15', mt(r'x=4'))],
         'Det tar 4 timmar.', p(r'Nu är sträckan känd. Sätt in den som \(y\) och lös ekvationen.'), 2)]
ny('2.796', TGT, 2, '3/0/0', ['modellering'],
   INT796 + ''.join(p(f'{et}) {fr}') for et, fr, *_ in D796), p('Läs varje del för sig. Farten säger hur många km hon cyklar varje timme.'),
   facit_delar([(et, st, sv) for et, fr, st, sv, *_ in D796]),
   svarstyp='flera_delar', rättSvar=['15*x', 45, 4], tolerans=[None, 1e-09, 1e-09], svarEtiketter=['a', 'b', 'c'],
   svarsstruktur='ordnad', svarFormat=['uttryck', 'numeriskt', 'numeriskt'], **delkort(INT796, D796))
NYA[-1]['spelDelar'][0].update(svarstyp='uttryck', rättSvar='15*x', svarFormat='uttryck')
NYA[-1]['spelDelar'][1].update(svarEnhet='km')
NYA[-1]['spelDelar'][2].update(svarEnhet='h')


# ------------------------------------------------------------------------------------------------ streckade linjer
import re  # noqa: E402

TEXT_2705 = [('den heldragna grafens \\(y\\)-värde 3 större än den streckade grafens',
              'den röda grafens \\(y\\)-värde 3 större än den blå grafens'),
             ('har den heldragna grafen värdet 8 och den streckade värdet 5',
              'har den röda grafen värdet 8 och den blå värdet 5')]


def heldragen(u):
    """Ny version av u utan streckade linjer, eller None om inget ändras."""
    v = json.loads(json.dumps(u, ensure_ascii=False))
    sex = str(u['id']).startswith('6.')

    def fixa(html):
        if not html or 'stroke-dasharray' not in html:
            return html
        if sex:
            html = html.replace('#315f91', '#b2371a')
        html = re.sub(r' stroke-dasharray="[^"]*"', '', html)
        return html

    for k in ('t', 's', 'spelIntro'):
        if k in v:
            v[k] = fixa(v[k])
    for d in v.get('spelDelar') or []:
        for k in ('t', 's', 'fraga'):
            if k in d:
                d[k] = fixa(d[k])
    if u['id'] == '2.705':
        for a, b in TEXT_2705:
            for k in ('t', 's'):
                v[k] = v[k].replace(a, b)
    return None if v == u else v


# ------------------------------------------------------------------------------------------------ kör
def kontroll(Q):
    """Räkna om alla svar oberoende av facittexten."""
    assert Q['2.765']['rättSvar'] == 25 * 3 and Q['2.766']['rättSvar'] == 2 * -3 - 7
    assert Q['2.767']['rättSvar'] == [x + 4 for x in (-2, 0, 3)]
    assert Q['2.769']['rättSvar'] == (2350 - 350) / 500
    assert Q['2.770']['rättSvar'] == [6 * 0 - 2, (16 + 2) / 6, 6 * 5 - 2]
    assert Q['2.771']['rättSvar'] == [1.5 * 2 + 2, 1.5 * 6 + 2, (14 - 2) / 1.5]
    assert Q['2.776']['rättSvar'] == [-2 * -1 + 1, 1, (1 - -1) / 2, -2 * 2 + 1]
    assert Q['2.777']['rättSvar'] == [2 ** 2 - 1, -2] and (-2) ** 2 - 1 == 2 ** 2 - 1
    assert Q['2.778']['rättSvar'] == [50, (120 - 50) / 10]
    assert Q['2.792']['rättSvar'] == 8 / 2 and Q['2.793']['rättSvar'] == 8 and 12 - 8 == 8 - 0.5 * 8
    assert 2 + 4 == 3 * 2 and Q['2.796']['rättSvar'][1:] == [45, 4]
    for (x, y) in [(1, 18), (2, 32), (3, 46)]:
        assert 14 * x + 4 == y
    for u in NYA:
        if u.get('alternativ'):
            assert sum(a['ratt'] for a in u['alternativ']) == 1, u['id']
        for d in u.get('spelDelar') or []:
            assert d['t'].startswith(u['spelIntro']), u['id']
        assert '<p></p>' not in u['t'] + u['s']


def main():
    skriv = '--skriv' in sys.argv
    src, bank = BO.las(FIL)
    crlf = '\r\n' in src
    src = src.replace('\r\n', '\n')
    Q = {u['id']: u for u in bank}
    andrade = {}
    for id_, (omr, fam) in FLYTT.items():
        u = Q[id_]
        assert u['omr'] in ('representationer', omr), id_
        if u['omr'] == omr and u['familj'] == fam:
            continue
        v = dict(u)
        v['omr'], v['familj'] = omr, fam
        andrade[id_] = v
    streck = 0
    for u in bank:
        if u.get('omr') == 'representationer' or u['id'] in FLYTT:
            v = heldragen(andrade.get(u['id'], u))
            if v is not None:
                andrade[u['id']] = v
                streck += 1
    src = BO.ersatt(src, andrade) if andrade else src
    nya = [u for u in NYA if u['id'] not in Q]
    assert len({u['id'] for u in NYA}) == len(NYA)
    if nya:
        slut = src.rindex('\n]')
        src = src[:slut] + ''.join(',\n' + BO._dump(u) for u in nya) + src[slut:]
    bank2 = json.loads(src[src.index('['):src.rindex(']') + 1])
    Q2 = {u['id']: u for u in bank2}
    kontroll(Q2)
    print(f'flyttade/ändrade: {len(andrade)} (heldragna linjer: {streck}), nya: {len(nya)}')
    assert 'streckad' not in json.dumps([Q2[i] for i in Q2 if Q2[i].get('omr') == 'representationer'], ensure_ascii=False)
    if skriv:
        BO.skriv(FIL, src.replace('\n', '\r\n') if crlf else src)


if __name__ == '__main__':
    main()
