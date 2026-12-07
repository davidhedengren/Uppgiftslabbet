"""Teckentabeller omgång 2 (7 december 2026): fler kort och många där eleven fyller i hela tabellen.

Läraren: ”uppgifterna med teckentabell var trevliga. lägg till många såna, och även där man ska fylla i (klicka i) hela
tabellen”. Hela tabellen = eleven skriver x-värdena själv (xFyll) och fyller i både derivatans och funktionens rad.

Nytt jämfört med omgång 1 (tools/bygg-teckentabell-2026-12-07.py):
  * grafen till f (inte bara f′) given: eleven läser av extrempunkterna och fyller i hela tabellen;
  * växande/avtagande i ord: eleven fyller i derivatans tecken;
  * derivatan given och funktionens rad att fylla i (terrasspunkt);
  * x-värden som bråk (2/3) och som ln 2, ln 3; Kunskapsgymmet godtar bråk som ”2/3” (teckenXTal);
  * kort även i området derivatan_och_grafen.
Logg: agent/TECKENTABELL2_2026-12-07.md. Test: tools/teckentabell2-2026-12-07.test.js.

  python tools/bygg-teckentabell2-2026-12-07.py [--skriv]
"""
import importlib.util
import json
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))


def _last(namn, fil):
    spec = importlib.util.spec_from_file_location(namn, HERE / fil)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


O = _last('omg1', 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
T1 = _last('teck1', 'bygg-teckentabell-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import m, mt, al, p, li, Plot, BLA  # noqa: E402

TILLAGD = 'teckentabell 2 2026-12-07'
K3B = ['1b', '1c']
EX, DG = 'extrempunkter', 'derivatan_och_grafen'
FT, FB, FTP = 'Teckenstudium', 'Bestämma extrempunkter', 'Terrasspunkter'
GG, VA = 'Funktionens graf och derivatans graf', 'Växande och avtagande'
MINUS = '−'
DER = r'Derivera term för term: \(D(x^n)=nx^{n-1}\)'
PQ = r'Lös med pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


# ---------------------------------------------------------------- tal
def L(v):
    """Tal i LaTeX: heltal, decimaltal med högst två decimaler eller bråk."""
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    if v.denominator in (2, 4, 5, 10, 20, 25, 50, 100):
        return f'{float(v):g}'.replace('.', '{,}')
    s = '-' if v < 0 else ''
    return f'{s}\\frac{{{abs(v.numerator)}}}{{{v.denominator}}}'


def txt(v):
    """Tal som vanlig text (rättSvar)."""
    v = Fr(v)
    if v.denominator == 1:
        s = str(v.numerator)
    elif v.denominator in (2, 4, 5, 10, 20, 25, 50, 100):
        s = f'{float(v):g}'.replace('.', ',')
    else:
        s = f'{v.numerator}/{v.denominator}'
    return s.replace('-', MINUS)


def testpunkter(xs):
    """Ett x-värde i varje intervall: helst ett heltal, annars ett halvt tal, annars mittpunkten."""
    xs = [Fr(x) for x in xs]
    ut = [math.floor(xs[0]) - 1 if xs[0] == math.floor(xs[0]) else math.floor(xs[0])]
    for a, b in zip(xs, xs[1:]):
        k = math.floor(a) + 1
        if a < k < b:
            ut.append(Fr(k))
        elif a < Fr(2 * math.floor(a) + 1, 2) < b:
            ut.append(Fr(2 * math.floor(a) + 1, 2))
        elif a < Fr(2 * math.floor(a) + 3, 2) < b:
            ut.append(Fr(2 * math.floor(a) + 3, 2))
        else:
            ut.append((a + b) / 2)
    ut.append(math.floor(xs[-1]) + 1)
    return [Fr(t) for t in ut]


def tecken(fp, xv, test):
    ut = []
    for i, x in enumerate(xv):
        v = fp(test[i])
        assert v != 0
        ut.append('+' if v > 0 else MINUS)
        assert abs(float(fp(x))) < 1e-9, x
        ut.append('0')
    ut.append('+' if fp(test[-1]) > 0 else MINUS)
    for i in range(len(xv) - 1):  # testpunkterna ligger i rätt intervall
        assert float(xv[i]) < float(test[i + 1]) < float(xv[i + 1])
    assert float(test[0]) < float(xv[0]) <= float(xv[-1]) < float(test[-1])
    return ut


def tabell(xlab, rader, var='x'):
    kol = [m(var)]
    for x in xlab:
        kol += ['', m(x)]
    kol += ['']
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in kol)
    tr = ''.join('<tr><th scope="row" style="text-align:center;white-space:nowrap">' + m(e) + '</th>'
                 + ''.join(f'<td style="text-align:center;white-space:nowrap">{v}</td>' for v in vals) + '</tr>'
                 for e, vals in rader)
    return f'<table class="data" style="width:100%;max-width:380px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def extremtext(xlab, fl, fn):
    namn = {'max': 'en maximipunkt', 'min': 'en minimipunkt', 'terrass': 'en terrasspunkt'}
    d = [f'{namn[fl[2 * i + 1]]} där \\(x={x}\\)' for i, x in enumerate(xlab)]
    lista = d[0] if len(d) == 1 else ', '.join(d[:-1]) + ' och ' + d[-1]
    return f'Grafen till \\({fn}\\) har {lista}.'


def tecken_text(xlab, tk, d):
    gr = [None] + list(xlab) + [None]
    pos, neg = [], []
    for i in range(len(xlab) + 1):
        a, b = gr[i], gr[i + 1]
        iv = (f'\\(x\\lt {b}\\)' if a is None else f'\\(x\\gt {a}\\)' if b is None else f'\\({a}\\lt x\\lt {b}\\)')
        (pos if tk[2 * i] == '+' else neg).append(iv)
    lista = lambda X: ' och '.join(X) if len(X) <= 2 else ', '.join(X[:-1]) + ' och ' + X[-1]
    ut = ([f'positiv för {lista(pos)}'] if pos else []) + ([f'negativ för {lista(neg)}'] if neg else [])
    return f'\\({d}\\) är ' + ' och '.join(ut) + ', och noll i ' + lista([f'\\(x={x}\\)' for x in xlab]) + '.'


# ---------------------------------------------------------------- kort
def kort(omr, fam, tn, t, fp, xs, forst, led, rader='bada', xfyll=False, fn='f', fp_tex=None, form=('procedur',),
         xlab=None, xtxt=None, test=None, insatt=True, insatt_rubrik=None, mr=False):
    """rader: 'bada' (båda att fylla i), 'fprim' (bara derivatan), 'f' (derivatans rad given)."""
    d, f = fn + "'(x)", fn + '(x)'
    xv = [Fr(x) if not isinstance(x, float) else x for x in xs]
    xlab = xlab or [L(x) for x in xv]
    xtxt = xtxt or [txt(x) for x in xv]
    test = test or testpunkter(xv)
    tk = tecken(fp, xv, test)
    fl = T1.forlopp(tk)
    steg = list(forst)
    if insatt and rader != 'f':
        rad = []
        for x0 in test:
            v = fp(x0)
            if isinstance(v, float) and abs(v - round(v)) < 1e-12:
                v = Fr(round(v))
            vs = L(v) if isinstance(v, Fr) or isinstance(v, int) else f'\\approx {v:.2f}'.replace('.', '{,}')
            rel = ('=' + vs if not vs.startswith('\\approx') else vs) + ('\\gt 0' if v > 0 else '\\lt 0')
            rad.append(f"{fn}'({L(x0)}){rel}\\quad\\Rightarrow\\quad{'+' if v > 0 else '-'}")
        steg.append(li(insatt_rubrik or f'Sätt in ett x-värde i varje intervall i \\({fp_tex or d}\\)', al(*rad)))
    tab = [(d, tk)] + ([] if rader == 'fprim' else [(f, fl)])
    if rader == 'fprim':
        steg.append(li('Teckentabell för derivatan', tabell(xlab, tab)))
        svar = tecken_text(xlab, tk, d)
    else:
        steg.append(li(f'Plus i \\({d}\\) betyder att \\({fn}\\) växer (↗), minus att den avtar (↘)',
                       p('Byte från + till − ger maximipunkt, byte från − till + ger minimipunkt och samma tecken på båda '
                         'sidor ger terrasspunkt.'), tabell(xlab, tab)))
        svar = extremtext(xlab, fl, fn)
    q = O.kort(omr, 3, K3B, fam, tn, t, steg, svar, led, 0, mr=mr, formaga=form)
    q.update(tolerans=None, svarFormat='text')
    rad_tk = dict(etikett=d, typ='tecken', ratt=tk)
    rad_f = dict(etikett=f, typ='forlopp', ratt=fl)
    rr = [rad_tk] if rader == 'fprim' else ([dict(rad_tk, given=True), rad_f] if rader == 'f' else [rad_tk, rad_f])
    q['svarstyp'] = 'teckentabell'
    q['teckentabell'] = dict(x=xlab, xFyll=xfyll, xVarde=[float(x) for x in xv], variabel='x', rader=rr)
    q['rättSvar'] = 'x = ' + ', '.join(xtxt) + '; ' + '; '.join(
        f"{r['etikett'].replace(chr(39), '′')}: {' '.join(r['ratt'])}" for r in rr if not r.get('given'))
    q['tillagd'] = TILLAGD
    return q


def graf(fx, x0, x1, y0, y1, xt, yt, etikett, lx, ly, label):
    P = Plot(x0, x1, y0, y1, W=380, H=270)
    P.axlar(xt=xt, yt=yt, ylabel='y')
    P.kurva(lambda x: float(fx(Fr(x).limit_denominator(10 ** 6))), color=BLA)
    P.text(lx, ly, etikett, color=BLA, size=14)
    return P.svg(label)


def bygg():
    U = []
    A = U.append
    t2 = lambda fn, uttr: p(f"Gör en teckentabell för \\({fn}'(x)\\) och \\({fn}(x)\\) när \\({uttr}\\).")

    # ================================================================== nivå 1
    fp = lambda x: 2 * x + 6
    A(kort(EX, FT, 1, p(r"Funktionen \(g\) har derivatan \(g'(x)=2x+6\).") + p(r"Gör en teckentabell för \(g'(x)\)."),
           fp, [-3], [li(r"Lös \(g'(x)=0\)", al('2x+6=0', '2x=-6', 'x=-3'))],
           'Lös 2x + 6 = 0. Pröva sedan ett x-värde till vänster och ett till höger om nollstället.',
           rader='fprim', fn='g', fp_tex="g'(x)=2x+6"))

    fp = lambda x: x * (x + 5)
    A(kort(EX, FB, 1, p(r"Derivatan till funktionen \(f\) är \(f'(x)=x(x+5)\).") + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
           fp, [-5, 0], [li(r'Derivatan är noll där en faktor är noll: \(f^{\prime}(x)=0\)',
                             al(r'x=0\quad\text{eller}\quad x+5=0', r'x=0\quad\text{eller}\quad x=-5'))],
           'En produkt är noll när någon av faktorerna är noll. Skriv nollställena i storleksordning i tabellen.',
           fp_tex="f'(x)=x(x+5)"))

    fp = lambda x: 4 - x
    A(kort(EX, FB, 1, p(r"Funktionen \(h\) har derivatan \(h'(x)=4-x\).") + p(r"Gör en teckentabell för \(h'(x)\) och \(h(x)\)."),
           fp, [4], [li(r"Lös \(h'(x)=0\)", al('4-x=0', 'x=4'))],
           'Är derivatan positiv eller negativ när x = 0? Och när x = 5?', fn='h', fp_tex="h'(x)=4-x"))

    fp = lambda x: 2 - x
    A(kort(DG, VA, 1, p(r'Funktionen \(f\) är växande när \(x\le 2\) och avtagande när \(x\ge 2\).')
           + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
           fp, [2], [li(r'Växande funktion betyder \(f^{\prime}(x)\gt 0\), avtagande betyder \(f^{\prime}(x)\lt 0\)',
                        p(r'Till vänster om 2 är derivatan positiv och till höger negativ. I \(x=2\) vänder grafen, så där är '
                          r'\(f^{\prime}(2)=0\).'))],
           'När funktionen växer lutar tangenterna uppåt. Vad säger det om derivatans tecken?', insatt=False,
           form=('begrepp',)))

    fp = lambda x: x + 1
    A(kort(DG, VA, 1, p(r'Funktionen \(f\) är avtagande när \(x\le -1\) och växande när \(x\ge -1\).')
           + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
           fp, [-1], [li(r'Avtagande funktion betyder \(f^{\prime}(x)\lt 0\), växande betyder \(f^{\prime}(x)\gt 0\)',
                         p(r'Till vänster om \(-1\) är derivatan negativ och till höger positiv. I \(x=-1\) är \(f^{\prime}(-1)=0\).'))],
           'Grafen går först nedåt och sedan uppåt. Vilket tecken har derivatan på var sida, och vad finns i vändpunkten?',
           insatt=False, form=('begrepp',)))

    fp = lambda x: (x - 3) ** 2
    A(kort(EX, FTP, 1, p(r"Derivatan till funktionen \(f\) är \(f'(x)=(x-3)^2\). Derivatans rad i teckentabellen är ifylld.")
           + p(r'Fyll i raden för \(f(x)\).'),
           fp, [3], [li(r"Derivatans tecken: \((x-3)^2\) är en kvadrat",
                        p(r'En kvadrat är aldrig negativ, så \(f^{\prime}(x)\gt 0\) på båda sidor om \(x=3\) och \(f^{\prime}(3)=0\).'))],
           'Derivatan är positiv på båda sidor om x = 3. Vänder grafen där?', rader='f', insatt=False,
           form=('begrepp',)))

    fx = lambda x: 3 - (x - 1) ** 2
    svg = graf(fx, -2, 4, -3, 4, range(-2, 5), range(-3, 5), 'y = f(x)', 3.1, 3.4,
               'Grafen till f, en parabel med högsta punkten i (1, 3)')
    A(kort(DG, GG, 1, p(r'Figuren visar grafen till funktionen \(f\).') + svg + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
           lambda x: -2 * (x - 1), [1],
           [li('Läs av vändpunkten i grafen', p(r'Grafen har sin högsta punkt där \(x=1\). Där är tangenten horisontell, så '
                                                r'\(f^{\prime}(1)=0\).')),
            li(r'Stigande graf: \(f^{\prime}(x)\gt 0\), sjunkande graf: \(f^{\prime}(x)\lt 0\)',
               p(r'Grafen stiger till vänster om \(x=1\) och sjunker till höger.'))],
           'Var vänder grafen? Grafen stiger fram till vändpunkten. Vad betyder det för derivatans tecken där?',
           insatt=False, form=('begrepp',)))

    fx = lambda x: x ** 3 / 3 - x ** 2 / 2 - 2 * x + 1
    svg = graf(fx, -2.5, 3.5, -3, 3, [-2, -1, 0, 1, 2, 3], range(-3, 4), 'y = f(x)', 1.3, 2.6,
               'Grafen till f med en topp där x är −1 och en dal där x är 2')
    A(kort(DG, GG, 1, p(r'Figuren visar grafen till en funktion \(f\) med en topp och en dal.') + svg
           + p(r'Gör en teckentabell som visar var \(f\) växer och avtar och var grafen har sina extrempunkter.'),
           lambda x: (x + 1) * (x - 2), [-1, 2],
           [li('Läs av topp och dal i grafen', p(r'Toppen ligger där \(x=-1\) och dalen där \(x=2\). Där är tangenten '
                                                  r'horisontell, så derivatan är noll.')),
            li(r'Stigande graf: \(f^{\prime}(x)\gt 0\), sjunkande graf: \(f^{\prime}(x)\lt 0\)',
               p(r'Grafen stiger till vänster om \(-1\), sjunker mellan \(-1\) och 2 och stiger till höger om 2.'))],
           'Följ grafen från vänster till höger. Där den stiger är derivatan positiv och där den sjunker är den negativ.',
           insatt=False, form=('begrepp',)))

    # ================================================================== nivå 2
    A(kort(EX, FB, 2, t2('f', 'f(x)=x^2-6x+1'), lambda x: 2 * x - 6, [3],
           [li(DER, mt("f'(x)=2x-6")), li(r"Lös \(f'(x)=0\)", al('2x-6=0', 'x=3'))],
           'Derivera och lös f′(x) = 0. Det x-värdet skriver du själv i tabellen.', xfyll=True, fp_tex="f'(x)=2x-6"))
    A(kort(EX, FB, 2, t2('f', 'f(x)=5+4x-x^2'), lambda x: 4 - 2 * x, [2],
           [li(DER, mt("f'(x)=4-2x")), li(r"Lös \(f'(x)=0\)", al('4-2x=0', 'x=2'))],
           'Konstanten 5 försvinner när du deriverar. Lös sedan f′(x) = 0 och skriv x-värdet i tabellen.', xfyll=True,
           fp_tex="f'(x)=4-2x"))
    A(kort(EX, FB, 2, t2('f', 'f(x)=x^3-12x+1'), lambda x: 3 * x * x - 12, [-2, 2],
           [li(DER, mt("f'(x)=3x^2-12")), li(r"Lös \(f'(x)=0\)", al('3x^2=12', 'x^2=4', r'x=\pm2'))],
           'Lös 3x² − 12 = 0. Ekvationen har två lösningar.', fp_tex="f'(x)=3x^2-12"))
    A(kort(EX, FT, 2, t2('f', 'f(x)=x^3+6x^2'), lambda x: 3 * x * x + 12 * x, [-4, 0],
           [li(DER, mt("f'(x)=3x^2+12x")), li(r"Bryt ut \(3x\) och lös \(f'(x)=0\)",
                                              al('3x(x+4)=0', r'x=0\quad\text{eller}\quad x=-4'))],
           'Bryt ut 3x ur derivatan. Då ser du direkt var den är noll.', fp_tex="f'(x)=3x(x+4)"))
    A(kort(EX, FTP, 2, t2('f', 'f(x)=x^3+3x^2+3x-1'), lambda x: 3 * (x + 1) ** 2, [-1],
           [li(DER, mt("f'(x)=3x^2+6x+3")), li(r'Bryt ut 3 och använd kvadreringsregeln: \(x^2+2x+1=(x+1)^2\)',
                                               al('3(x+1)^2=0', 'x=-1'))],
           'Bryt ut 3 ur derivatan. Känner du igen det som står kvar i parentesen?', fp_tex="f'(x)=3(x+1)^2",
           form=('procedur', 'begrepp')))
    A(kort(EX, FB, 2, t2('f', 'f(x)=2x^3+3x^2-12x'), lambda x: 6 * x * x + 6 * x - 12, [-2, 1],
           [li(DER, mt("f'(x)=6x^2+6x-12")), li('Dela med 6 och ' + PQ[0].lower() + PQ[1:],
                                                al('x^2+x-2=0', r'x=-0{,}5\pm\sqrt{0{,}25+2}=-0{,}5\pm1{,}5', r'x_1=-2,\quad x_2=1'))],
           'Dela derivatan med 6 innan du använder pq-formeln.', fp_tex="f'(x)=6x^2+6x-12"))
    A(kort(EX, FB, 2, t2('g', 'g(x)=-2x^3+3x^2+12x'), lambda x: -6 * x * x + 6 * x + 12, [-1, 2],
           [li(DER, mt("g'(x)=-6x^2+6x+12")), li('Dela med −6 och ' + PQ[0].lower() + PQ[1:],
                                                 al('x^2-x-2=0', r'x=0{,}5\pm\sqrt{0{,}25+2}=0{,}5\pm1{,}5', r'x_1=-1,\quad x_2=2'))],
           'Dela derivatan med −6 så att x²-termen får koefficienten 1. Tänk på tecknet när du prövar x-värden.',
           fn='g', fp_tex="g'(x)=-6x^2+6x+12"))
    A(kort(EX, FT, 2, p(r"Derivatan till en funktion är \(f'(x)=x^2-x-6\).") + p(r"Gör en teckentabell för \(f'(x)\)."),
           lambda x: x * x - x - 6, [-2, 3],
           [li(r"Lös \(f'(x)=0\) med pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)",
               al('x^2-x-6=0', r'x=0{,}5\pm\sqrt{0{,}25+6}=0{,}5\pm2{,}5', r'x_1=-2,\quad x_2=3'))],
           'Lös f′(x) = 0 och skriv nollställena i storleksordning. Pröva sedan ett x-värde i varje intervall.',
           rader='fprim', xfyll=True, fp_tex="f'(x)=x^2-x-6"))
    A(kort(EX, FT, 2, p(r"Derivatan till en funktion är \(g'(x)=9-x^2\).") + p(r"Gör en teckentabell för \(g'(x)\)."),
           lambda x: 9 - x * x, [-3, 3], [li(r"Lös \(g'(x)=0\)", al('9-x^2=0', 'x^2=9', r'x=\pm3'))],
           'Glöm inte den negativa lösningen till x² = 9. Pröva sedan x = 0 i derivatan.', rader='fprim', xfyll=True,
           fn='g', fp_tex="g'(x)=9-x^2"))

    fp = lambda x: Fr(1, 2) * (x - 1) ** 2
    svg = T1.fgraf(fp, -2, 4, -1, 5, range(-2, 5), range(-1, 6), 'Grafen till derivatan, en parabel som nuddar x-axeln där x är 1')
    A(kort(DG, GG, 2, p(r"Figuren visar grafen till derivatan \(y=f'(x)\) för en funktion \(f\).") + svg
           + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
           fp, [1], [li(r"Derivatans nollställe är där grafen når x-axeln: \(f'(x)=0\)",
                        p(r'Grafen nuddar x-axeln där \(x=1\) men går inte under den.')),
                     li(r"Över x-axeln är \(f'(x)\gt 0\)", p(r'Grafen ligger ovanför x-axeln på båda sidor om \(x=1\).'))],
           'Grafen nuddar x-axeln men korsar den inte. Byter derivatan tecken i den punkten?', insatt=False,
           form=('begrepp',)))

    fx = lambda x: x ** 3 / 3 + x ** 2 / 2 - 2 * x - 1
    svg = graf(fx, -3.5, 2.5, -3, 3, range(-3, 3), range(-3, 4), 'y = f(x)', 0.9, 2.6,
               'Grafen till f med en topp där x är −2 och en dal där x är 1')
    A(kort(DG, GG, 2, p(r'Grafen till funktionen \(f\) syns i figuren.') + svg
           + p(r"Läs av extrempunkterna och gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
           lambda x: (x + 2) * (x - 1), [-2, 1],
           [li('Läs av topp och dal i grafen', p(r'Toppen ligger där \(x=-2\) och dalen där \(x=1\). Där är derivatan noll.')),
            li(r'Stigande graf: \(f^{\prime}(x)\gt 0\), sjunkande graf: \(f^{\prime}(x)\lt 0\)',
               p(r'Grafen stiger till vänster om \(-2\), sjunker mellan \(-2\) och 1 och stiger till höger om 1.'))],
           'Börja med att läsa av x-värdena för topp och dal. Det är dem du skriver i tabellens översta rad.',
           xfyll=True, insatt=False, form=('begrepp',)))

    fp = lambda x: -Fr(1, 2) * (x + 1) * (x - 3)
    svg = T1.fgraf(fp, -2, 4, -3, 3, range(-2, 5), range(-3, 4), 'Grafen till derivatan, en parabel som skär x-axeln där x är −1 och 3')
    A(kort(DG, GG, 2, p(r"Grafen visar derivatan \(f'\) till en funktion \(f\).") + svg
           + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
           fp, [-1, 3], [li(r"Derivatans nollställen är där grafen skär x-axeln: \(f'(x)=0\)",
                            p(r'Grafen skär x-axeln där \(x=-1\) och \(x=3\).')),
                         li(r"Över x-axeln är \(f'(x)\gt 0\), under är \(f'(x)\lt 0\)",
                            p(r'Grafen ligger under x-axeln utanför nollställena och över mellan dem.'))],
           'Det är derivatans graf. Läs av var den skär x-axeln och om den ligger över eller under axeln i varje intervall.',
           xfyll=True, insatt=False, form=('begrepp',)))

    ln2, ln3 = math.log(2), math.log(3)
    A(kort(EX, FB, 2, t2('f', 'f(x)=e^x-2x'), lambda x: math.exp(float(x)) - 2, [ln2],
           [li(r'Derivera: \(D(e^x)=e^x\)', mt("f'(x)=e^x-2")),
            li(r"Lös \(f'(x)=0\) med naturliga logaritmen", al('e^x-2=0', 'e^x=2', r'x=\ln2'))],
           'Lös eˣ = 2 med naturliga logaritmen. Pröva sedan x = 0 och x = 1 i derivatan.',
           xlab=[r'\ln2'], xtxt=['ln 2'], test=[Fr(0), Fr(1)], fp_tex="f'(x)=e^x-2", mr=True))
    A(kort(EX, FB, 2, t2('f', 'f(x)=3x-e^x'), lambda x: 3 - math.exp(float(x)), [ln3],
           [li(r'Derivera: \(D(e^x)=e^x\)', mt("f'(x)=3-e^x")),
            li(r"Lös \(f'(x)=0\) med naturliga logaritmen", al('3-e^x=0', 'e^x=3', r'x=\ln3'))],
           'Lös 3 − eˣ = 0. Eftersom e¹ ≈ 2,7 och e² ≈ 7,4 ligger ln 3 mellan 1 och 2. Pröva x = 0 och x = 2.',
           xlab=[r'\ln3'], xtxt=['ln 3'], test=[Fr(0), Fr(2)], fp_tex="f'(x)=3-e^x", mr=True))

    # ================================================================== nivå 3: hela tabellen
    def L3(omr, fam, fn_tex, fp, xs, steg, led, fp_tex, form=('procedur',), fn='f', **kw):
        A(kort(omr, fam, 3, t2(fn, fn_tex), fp, xs, steg, led, xfyll=True, fp_tex=fp_tex, form=form, fn=fn, **kw))

    der = lambda d: li(DER, mt(d))
    L3(EX, FB, 'f(x)=x^3-3x^2-9x+4', lambda x: 3 * x * x - 6 * x - 9, [-1, 3],
       [der("f'(x)=3x^2-6x-9"), li('Dela med 3 och ' + PQ[0].lower() + PQ[1:],
                                   al('x^2-2x-3=0', r'x=1\pm\sqrt{1+3}=1\pm2', r'x_1=-1,\quad x_2=3'))],
       'Dela derivatan med 3 innan du löser f′(x) = 0.', "f'(x)=3x^2-6x-9")
    L3(EX, FB, 'f(x)=x^4-4x^3+4x^2', lambda x: 4 * x ** 3 - 12 * x * x + 8 * x, [0, 1, 2],
       [der("f'(x)=4x^3-12x^2+8x"), li(r'Bryt ut \(4x\) och lös andragradsekvationen med pq-formeln',
                                       al('4x(x^2-3x+2)=0', r'x=0\quad\text{eller}\quad x=1{,}5\pm\sqrt{2{,}25-2}=1{,}5\pm0{,}5',
                                          r'x=0,\quad x=1,\quad x=2'))],
       'Bryt ut 4x. Andragradsuttrycket som blir kvar ger två nollställen till, så tabellen får tre x-värden.',
       "f'(x)=4x(x^2-3x+2)")
    L3(EX, FT, 'f(x)=x^3-x^2', lambda x: 3 * x * x - 2 * x, [0, Fr(2, 3)],
       [der("f'(x)=3x^2-2x"), li(r"Bryt ut \(x\) och lös \(f'(x)=0\)",
                                 al('x(3x-2)=0', r'x=0\quad\text{eller}\quad 3x-2=0', r'x=0\quad\text{eller}\quad x=\frac{2}{3}'))],
       'Bryt ut x. Det andra nollstället är ett bråk, och du kan skriva det som 2/3 i tabellen.', "f'(x)=x(3x-2)")
    L3(EX, FB, 'f(x)=2x^3+x^2-4x', lambda x: 6 * x * x + 2 * x - 4, [-1, Fr(2, 3)],
       [der("f'(x)=6x^2+2x-4"), li('Dela med 6 och ' + PQ[0].lower() + PQ[1:],
                                   al(r'x^2+\frac{1}{3}x-\frac{2}{3}=0', r'x=-\frac{1}{6}\pm\sqrt{\frac{1}{36}+\frac{24}{36}}=-\frac{1}{6}\pm\frac{5}{6}',
                                      r'x_1=-1,\quad x_2=\frac{4}{6}=\frac{2}{3}'))],
       'Dela derivatan med 6. Räkna med bråk i pq-formeln, så blir rötterna exakta.', "f'(x)=6x^2+2x-4")
    L3(EX, FTP, 'f(x)=3x^5-5x^3', lambda x: 15 * x ** 4 - 15 * x * x, [-1, 0, 1],
       [der("f'(x)=15x^4-15x^2"), li(r'Bryt ut \(15x^2\) och lös \(f^{\prime}(x)=0\)',
                                     al('15x^2(x^2-1)=0', r'x=0\quad\text{eller}\quad x^2=1', r'x=0,\quad x=\pm1'))],
       'Bryt ut 15x². Faktorn x² är aldrig negativ. Vad betyder det för tecknet på var sida om x = 0?',
       "f'(x)=15x^2(x^2-1)", form=('procedur', 'begrepp'))
    L3(EX, FB, 'f(x)=-x^4+4x^3-4x^2+1', lambda x: -4 * x ** 3 + 12 * x * x - 8 * x, [0, 1, 2],
       [der("f'(x)=-4x^3+12x^2-8x"), li(r'Bryt ut \(-4x\) och lös andragradsekvationen med pq-formeln',
                                        al('-4x(x^2-3x+2)=0', r'x=0\quad\text{eller}\quad x=1{,}5\pm0{,}5', r'x=0,\quad x=1,\quad x=2'))],
       'Bryt ut −4x så att parentesen får x² med koefficienten 1. Var noga med minustecknet när du prövar x-värden.',
       "f'(x)=-4x(x^2-3x+2)")
    L3(EX, FB, r'f(x)=\frac{x^3}{3}-x^2-3x', lambda x: x * x - 2 * x - 3, [-1, 3],
       [der("f'(x)=x^2-2x-3"), li(PQ, al(r'x=1\pm\sqrt{1+3}=1\pm2', r'x_1=-1,\quad x_2=3'))],
       'Derivatan av x³/3 är x². Lös sedan f′(x) = 0 med pq-formeln.', "f'(x)=x^2-2x-3")
    L3(EX, FB, 'f(x)=e^{2x}-4x', lambda x: 2 * math.exp(2 * float(x)) - 4, [ln2 / 2],
       [li(r'Derivera: \(D(e^{kx})=ke^{kx}\)', mt("f'(x)=2e^{2x}-4")),
        li(r"Lös \(f'(x)=0\) med naturliga logaritmen", al('2e^{2x}=4', 'e^{2x}=2', r'2x=\ln2', r'x=\frac{\ln2}{2}'))],
       'Lös 2e²ˣ = 4 genom att först dela med 2 och sedan ta ln av båda leden. Pröva x = 0 och x = 1.',
       "f'(x)=2e^{2x}-4", xlab=[r'\frac{\ln2}{2}'], xtxt=['ln 2/2'], test=[Fr(0), Fr(1)], mr=True)
    # e-uppgiften: eleven kan inte skriva ln i tabellen, så x-värdet står givet
    U[-1]['teckentabell']['xFyll'] = False

    fp = lambda x: Fr(1, 2) * x * (x - 2) * (x + 2)
    svg = graf(fp, -3, 3, -4, 4, range(-3, 4), range(-4, 5, 2), 'y = f′(x)', -2.0, 3.3,
               'Grafen till derivatan, en tredjegradskurva som skär x-axeln där x är −2, 0 och 2')
    A(kort(DG, GG, 3, p(r"Figuren visar grafen till \(y=f'(x)\). Derivatan har tre nollställen.") + svg
           + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
           fp, [-2, 0, 2], [li(r"Derivatans nollställen är där grafen skär x-axeln: \(f'(x)=0\)",
                               p(r'Grafen skär x-axeln där \(x=-2\), \(x=0\) och \(x=2\).')),
                            li(r"Över x-axeln är \(f'(x)\gt 0\), under är \(f'(x)\lt 0\)",
                               p(r'Grafen ligger under, över, under och över x-axeln i de fyra intervallen.'))],
           'Tänk på att det är derivatans graf. Där den skär x-axeln har f en vändpunkt, men vilken sort?',
           xfyll=True, insatt=False, form=('begrepp',)))

    fp = lambda x: Fr(1, 4) * x * x * (x - 3)
    svg = T1.fgraf(fp, -2, 4, -5, 4, range(-2, 5), range(-4, 5, 2),
                   'Grafen till derivatan, som nuddar x-axeln i origo och skär den där x är 3')
    A(kort(DG, GG, 3, p(r"Figuren visar grafen till \(y=f'(x)\). Använd grafen för att avgöra var \(f\) växer och var den avtar.") + svg
           + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
           fp, [0, 3], [li(r"Derivatans nollställen är där grafen når x-axeln: \(f'(x)=0\)",
                           p(r'Grafen nuddar x-axeln i \(x=0\) och skär den i \(x=3\).')),
                        li(r"Över x-axeln är \(f'(x)\gt 0\), under är \(f'(x)\lt 0\)",
                           p(r'Grafen ligger under x-axeln på båda sidor om 0 och över x-axeln till höger om 3.'))],
           'I origo nuddar grafen bara x-axeln. Byter derivatan tecken där?', xfyll=True, insatt=False,
           form=('begrepp',)))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 3, bygg())]
    for q in nya:
        assert '#d7e0e7' not in json.dumps(q), q['id']
    for q in nya:
        T = q['teckentabell']
        print(q['id'], q['omr'][:5], 'n', q['traningsniva'], 'HELA' if T['xFyll'] else '    ', q['rättSvar'])
    print(len(nya), 'kort,', sum(q['teckentabell']['xFyll'] for q in nya), 'med hela tabellen')
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
