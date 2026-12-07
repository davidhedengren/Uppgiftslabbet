"""Teckentabellskort 7 december 2026: Ma3 extrempunkter (mato1 kap 3), svarsformatet teckentabell.

Eleven fyller i teckentabellen i Kunskapsgymmet genom att trycka i rutorna: + / − / 0 för derivatan och ↗ / ↘ /
max / min / terrass för funktionen. På nivå 3 skriver eleven också x-värdena (derivatans nollställen) själv.

  nivå 1 (8): derivatan given (formel, graf eller ord), en rad eller båda raderna med enkel derivata
  nivå 2 (9): funktionen given, x-värdena står i tabellen, båda raderna, även terrasspunkter
  nivå 3 (7): funktionen given, eleven hittar x-värdena själv, grad 3–5 med dubbla och tredubbla nollställen

Kortformat (Uppgiftslabbet visar t och s; Kunskapsgymmet ritar tabellen ur fältet teckentabell):
  svarstyp "teckentabell", teckentabell {x, xFyll, xVarde, variabel, rader:[{etikett, typ, ratt, given}]},
  rättSvar = sammanfattning i text.
Alla tecken räknas ut här ur derivatan med exakta bråk. Logg: agent/TECKENTABELL_2026-12-07.md.

  python tools/bygg-teckentabell-2026-12-07.py [--skriv]
"""
import importlib.util
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import m, mt, al, p, li, Plot, BLA, ORA  # noqa: E402

TILLAGD = 'teckentabell 2026-12-07'
K3B = ['1b', '1c']
FT, FB, FTP = 'Teckenstudium', 'Bestämma extrempunkter', 'Terrasspunkter'
MINUS = '−'


def tal(v):
    """Exakt tal som text med decimalkomma och riktigt minustecken (för tabeller och rättSvar)."""
    v = Fr(v)
    s = str(v.numerator) if v.denominator == 1 else f'{float(v):.10g}'.replace('.', ',')
    return s.replace('-', MINUS)


def ltx(v):
    """Tal i LaTeX."""
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else f'{float(v):.10g}'.replace('.', '{,}')


def tecken(fp, xs):
    """Derivatans tecken i intervall och punkter, 2·len(xs)+1 värden."""
    ut = []
    test = testpunkter(xs)
    for i, x in enumerate(xs):
        ut.append('+' if fp(test[i]) > 0 else MINUS)
        assert fp(Fr(x)) == 0, x
        ut.append('0')
    ut.append('+' if fp(test[-1]) > 0 else MINUS)
    return ut


def forlopp(tk):
    ut = []
    for k, s in enumerate(tk):
        if k % 2 == 0:
            ut.append('↗' if s == '+' else '↘')
        else:
            v, h = tk[k - 1], tk[k + 1]
            ut.append('terrass' if v == h else ('max' if v == '+' else 'min'))
    return ut


def testpunkter(xs):
    xs = [Fr(x) for x in xs]
    ut = [xs[0] - 1]
    for a, b in zip(xs, xs[1:]):
        ut.append(a + 1 if b - a >= 2 else (a + b) / 2)
    return ut + [xs[-1] + 1]


def tabell_html(xs, rader):
    """rader: [(etikett i LaTeX, värden)]."""
    kol = [m('x')]
    for x in xs:
        kol += ['', m(ltx(x))]
    kol += ['']
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in kol)
    tr = ''.join('<tr><th scope="row" style="text-align:center;white-space:nowrap">' + m(e) + '</th>'
                 + ''.join(f'<td style="text-align:center;white-space:nowrap">{v}</td>' for v in vals) + '</tr>'
                 for e, vals in rader)
    return f'<table class="data" style="width:100%;max-width:380px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def sorter_text(xs, fl, fn):
    """Svarsmening om extrempunkterna."""
    delar = []
    for i, x in enumerate(xs):
        s = fl[2 * i + 1]
        namn = {'max': 'en maximipunkt', 'min': 'en minimipunkt', 'terrass': 'en terrasspunkt'}[s]
        delar.append(f'{namn} där \\(x={ltx(x)}\\)')
    if len(delar) == 1:
        return f'Grafen till \\({fn}\\) har {delar[0]}.'
    return f'Grafen till \\({fn}\\) har ' + ', '.join(delar[:-1]) + ' och ' + delar[-1] + '.'


def tk_text(xs, tk, d):
    """Svarsmening om derivatans tecken."""
    pos, neg = [], []
    gr = [None] + [Fr(x) for x in xs] + [None]
    for i in range(len(xs) + 1):
        a, b = gr[i], gr[i + 1]
        if a is None:
            iv = f'\\(x\\lt {ltx(b)}\\)'
        elif b is None:
            iv = f'\\(x\\gt {ltx(a)}\\)'
        else:
            iv = f'\\({ltx(a)}\\lt x\\lt {ltx(b)}\\)'
        (pos if tk[2 * i] == '+' else neg).append(iv)
    lista = lambda L: ' och '.join(L) if len(L) <= 2 else ', '.join(L[:-1]) + ' och ' + L[-1]
    ut = []
    if pos:
        ut.append(f'positiv för {lista(pos)}')
    if neg:
        ut.append(f'negativ för {lista(neg)}')
    return f'\\({d}\\) är ' + ' och '.join(ut) + ', och noll i ' + lista([f'\\(x={ltx(x)}\\)' for x in xs]) + '.'


def teckenkort(fam, tn, t, fp, xs, forst, led, rader='bada', xfyll=False, fn='f', fp_given=False, fp_tex=None,
               formaga=('procedur',), mr=False, figur=None):
    """forst: egna facitsteg (derivera, nollställen). rader: 'bada', 'fprim' eller 'f' (derivatans rad given)."""
    d, f = fn + "'(x)", fn + '(x)'
    tk = tecken(fp, xs)
    fl = forlopp(tk)
    test = testpunkter(xs)
    steg = list(forst)
    fp_tex = fp_tex or d
    if rader != 'f':
        rad = []
        for k, x0 in enumerate(test):
            v = fp(x0)
            rad.append(f"{fn}'({ltx(x0)})={ltx(v)}" + ('\\gt 0' if v > 0 else '\\lt 0') + f'\\quad\\Rightarrow\\quad{"+" if v > 0 else "-"}')
        steg.append(li(f'Sätt in ett x-värde i varje intervall i \\({fp_tex}\\)', al(*rad)))
    tab = [(d, tk)] + ([] if rader == 'fprim' else [(f, fl)])
    if rader == 'fprim':
        steg.append(li('Teckentabell för derivatan', tabell_html(xs, tab)))
        svar = tk_text(xs, tk, d)
    else:
        steg.append(li(f'Plus i \\({d}\\) betyder att \\({fn}\\) växer (↗), minus att den avtar (↘)',
                       p('Byte från + till − ger maximipunkt, byte från − till + ger minimipunkt och samma tecken på båda '
                         'sidor ger terrasspunkt.'), tabell_html(xs, tab)))
        svar = sorter_text(xs, fl, fn)
    q = O.kort('extrempunkter', 3, K3B, fam, tn, t, steg, svar, led, 0, mr=mr, formaga=formaga)
    q.update(tolerans=None, svarFormat='text')
    rad_tk = dict(etikett=d, typ='tecken', ratt=tk)
    rad_f = dict(etikett=f, typ='forlopp', ratt=fl)
    if rader == 'fprim':
        rr = [rad_tk]
    elif rader == 'f':
        rr = [dict(rad_tk, given=True), rad_f]
    else:
        rr = [rad_tk, rad_f]
    T = dict(x=[ltx(x) for x in xs], xFyll=xfyll, xVarde=[float(x) for x in xs], variabel='x', rader=rr)
    q['svarstyp'] = 'teckentabell'
    q['teckentabell'] = T
    q['rättSvar'] = 'x = ' + ', '.join(tal(x) for x in xs) + '; ' + '; '.join(
        f"{r['etikett'].replace(chr(39), '′')}: {' '.join(r['ratt'])}" for r in rr if not r.get('given'))
    q['tillagd'] = TILLAGD
    return q


def fgraf(fp, x0, x1, y0, y1, xt, yt, label):
    P = Plot(x0, x1, y0, y1, W=380, H=260)
    P.axlar(xt=xt, yt=yt, ylabel="y")
    P.kurva(lambda x: float(fp(Fr(x).limit_denominator(10 ** 6))), color=BLA)
    P.text(x1 - 0.9, y1 - 0.7, "y = f′(x)", color=BLA, size=14)
    return P.svg(label)


def bygg():
    U = []
    A = U.append
    D0 = r"Derivatan är noll där en faktor är noll: \(f'(x)=0\)"

    # ------------------------------------------------------------------ nivå 1
    fp = lambda x: (x + 1) * (x - 2)
    A(teckenkort(FT, 1, p(r"Derivatan till en funktion är \(f'(x)=(x+1)(x-2)\).") + p(r"Gör en teckentabell för \(f'(x)\)."),
                 fp, [-1, 2], [li(D0, al(r'x+1=0\quad\Rightarrow\quad x=-1', r'x-2=0\quad\Rightarrow\quad x=2'))],
                 'En produkt är noll när någon faktor är noll. Pröva sedan ett x-värde i varje intervall och se om produkten '
                 'blir positiv eller negativ.', rader='fprim', fp_tex="f'(x)=(x+1)(x-2)"))

    fp = lambda x: 6 - 2 * x
    A(teckenkort(FT, 1, p(r"Derivatan till en funktion är \(f'(x)=6-2x\).") + p(r"Gör en teckentabell för \(f'(x)\)."),
                 fp, [3], [li(r"Lös \(f'(x)=0\)", al('6-2x=0', '2x=6', 'x=3'))],
                 'Lös 6 − 2x = 0. Pröva sedan ett x-värde till vänster och ett till höger om nollstället.',
                 rader='fprim', fp_tex="f'(x)=6-2x"))

    fp = lambda x: -x * (x - 4)
    A(teckenkort(FT, 1, p(r"Derivatan till en funktion är \(f'(x)=-x(x-4)\).") + p(r"Gör en teckentabell för \(f'(x)\)."),
                 fp, [0, 4], [li(D0, al(r'-x=0\quad\Rightarrow\quad x=0', r'x-4=0\quad\Rightarrow\quad x=4'))],
                 'Faktorerna är −x och x − 4. Tänk på minustecknet framför x när du sätter in ett testvärde.',
                 rader='fprim', fp_tex="f'(x)=-x(x-4)"))

    fp = lambda x: -(x + 3) * (x - 1) / 2
    svg = fgraf(fp, -5, 3, -4, 3, range(-5, 4), range(-4, 4), 'Grafen till derivatan, en parabel som skär x-axeln i −3 och 1')
    A(teckenkort(FT, 1, p(r"Figuren visar grafen till derivatan \(y=f'(x)\) för en funktion \(f\).") + svg
                 + p(r"Gör en teckentabell för \(f'(x)\)."),
                 fp, [-3, 1], [li(r"Derivatans nollställen är där grafen skär x-axeln: \(f'(x)=0\)",
                                  p(r'Grafen skär x-axeln där \(x=-3\) och \(x=1\).'))],
                 'Där grafen ligger ovanför x-axeln är derivatan positiv och där den ligger under är derivatan negativ.',
                 rader='fprim', fp_tex="f'(x)"))
    # testvärdena läses av i grafen; sätt rubriken på avläsning i stället för insättning
    U[-1]['s'] = U[-1]['s'].replace("Sätt in ett x-värde i varje intervall i \\(f'(x)\\)",
                                    "Läs av grafens värde i varje intervall: \\(f'(x)\\gt 0\\) ovanför x-axeln")

    fp = lambda x: x - 1
    A(teckenkort(FT, 1, p(r"För en funktion \(f\) gäller att \(f'(x)\lt 0\) när \(x\lt 1\), att \(f'(1)=0\) och att "
                          r"\(f'(x)\gt 0\) när \(x\gt 1\).") + p(r'Gör en teckentabell som visar var \(f\) växer och var den avtar.'),
                 fp, [1], [li(r"Derivatans tecken är givna: \(f'(1)=0\)", p(r'Negativ derivata till vänster om 1, positiv till höger.'))],
                 'Negativ derivata betyder att funktionen avtar. Vad händer med grafen när den först går nedåt och sedan uppåt?',
                 rader='f'))

    fp = lambda x: (x + 2) * (x - 4)
    A(teckenkort(FB, 1, p(r"Derivatan till en funktion \(f\) är positiv när \(x\lt -2\), negativ när \(-2\lt x\lt 4\) och "
                          r"positiv när \(x\gt 4\). I \(x=-2\) och \(x=4\) är derivatan noll.")
                 + p(r'Gör en teckentabell som visar var \(f\) växer och avtar och vilka extrempunkter grafen har.'),
                 fp, [-2, 4], [li(r"Derivatans tecken är givna: \(f'(-2)=0\) och \(f'(4)=0\)",
                                  p('Derivatan är plus, minus och plus i de tre intervallen.'))],
                 'Gå från vänster till höger. Där grafen först stiger och sedan sjunker ligger en topp.', rader='f'))

    fp = lambda x: 2 * x - 8
    A(teckenkort(FB, 1, p(r"Funktionen \(f(x)=x^2-8x+3\) har derivatan \(f'(x)=2x-8\).")
                 + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
                 fp, [4], [li(r"Lös \(f'(x)=0\)", al('2x-8=0', 'x=4'))],
                 'Lös 2x − 8 = 0 och pröva ett x-värde på var sida om nollstället.', fp_tex="f'(x)=2x-8"))

    fp = lambda x: 3 - x
    svg = fgraf(fp, -1, 6, -4, 5, range(-1, 7), range(-4, 6, 2), 'Grafen till derivatan, en rät linje som skär x-axeln i 3')
    A(teckenkort(FB, 1, p(r"Figuren visar grafen till derivatan \(y=f'(x)\).") + svg
                 + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
                 fp, [3], [li(r"Derivatans nollställe är där linjen skär x-axeln: \(f'(x)=0\)",
                              p(r'Linjen skär x-axeln där \(x=3\).'))],
                 'Linjen ligger ovanför x-axeln till vänster om skärningen. Vad säger det om derivatans tecken där?'))
    U[-1]['s'] = U[-1]['s'].replace("Sätt in ett x-värde i varje intervall i \\(f'(x)\\)",
                                    "Läs av linjens värde på var sida om \\(x=3\\)")

    # ------------------------------------------------------------------ nivå 2
    def L2(fam, fn_tex, fp, xs, der, noll, led, fn='f', fp_tex=None, form=('procedur',)):
        t = p(f'Gör en teckentabell för \\({fn}\'(x)\\) och \\({fn}(x)\\) när \\({fn_tex}\\).')
        A(teckenkort(fam, 2, t, fp, xs, [li(r'Derivera term för term: \(D(x^n)=nx^{n-1}\)', mt(der)), noll], led, fn=fn,
                     fp_tex=fp_tex, formaga=form))

    L2(FB, 'f(x)=x^3-3x', lambda x: 3 * x * x - 3, [-1, 1], "f'(x)=3x^2-3",
       li(r"Lös \(f'(x)=0\)", al('3x^2-3=0', 'x^2=1', r'x=\pm1')),
       'Derivera och lös f′(x) = 0. Pröva sedan till exempel x = −2, x = 0 och x = 2 i derivatan.', fp_tex="f'(x)=3x^2-3")
    L2(FB, 'f(x)=-x^3+12x+5', lambda x: -3 * x * x + 12, [-2, 2], "f'(x)=-3x^2+12",
       li(r"Lös \(f'(x)=0\)", al('-3x^2+12=0', 'x^2=4', r'x=\pm2')),
       'Konstanten 5 försvinner när du deriverar. Tänk på minustecknet framför x² när du prövar x-värden.',
       fp_tex="f'(x)=-3x^2+12")
    L2(FB, 'f(x)=x^4-8x^2', lambda x: 4 * x ** 3 - 16 * x, [-2, 0, 2], "f'(x)=4x^3-16x",
       li(r"Bryt ut \(4x\) och lös \(f'(x)=0\)", al('4x(x^2-4)=0', r'x=0\quad\text{eller}\quad x^2=4', r'x=\pm2')),
       'Bryt ut 4x ur derivatan. Tabellen får fyra intervall, så pröva ett x-värde i vart och ett.', fp_tex="f'(x)=4x^3-16x")
    L2(FT, 'f(x)=2x^3-9x^2+12x', lambda x: 6 * x * x - 18 * x + 12, [1, 2], "f'(x)=6x^2-18x+12",
       li(r'Dela med 6 och lös med pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
          al('x^2-3x+2=0', r'x=1{,}5\pm\sqrt{2{,}25-2}=1{,}5\pm0{,}5', r'x_1=1,\quad x_2=2')),
       'Mellan 1 och 2 finns inget heltal, så pröva x = 1,5 där.', fp_tex="f'(x)=6x^2-18x+12")
    L2(FTP, 'f(x)=x^3-3x^2+3x', lambda x: 3 * x * x - 6 * x + 3, [1], "f'(x)=3x^2-6x+3",
       li(r'Kvadreringsregeln: \(3x^2-6x+3=3(x-1)^2\)', al('3(x-1)^2=0', 'x=1')),
       'Derivatan är en kvadrat gånger 3. Kan en kvadrat bli negativ?', fp_tex="f'(x)=3(x-1)^2")
    L2(FTP, 'f(x)=x^4-4x^3', lambda x: 4 * x ** 3 - 12 * x * x, [0, 3], "f'(x)=4x^3-12x^2",
       li(r"Bryt ut \(4x^2\) och lös \(f'(x)=0\)", al('4x^2(x-3)=0', r'x=0\quad\text{eller}\quad x=3')),
       'Faktorn x² är aldrig negativ. Byter derivatan tecken när x passerar 0?', fp_tex="f'(x)=4x^2(x-3)",
       form=('procedur', 'begrepp'))

    fp = lambda x: -x * (x - 2) * (x + 4)
    A(teckenkort(FT, 2, p(r"Derivatan till en funktion är \(f'(x)=-x(x-2)(x+4)\).")
                 + p(r"Gör en teckentabell för \(f'(x)\) och \(f(x)\)."),
                 fp, [-4, 0, 2], [li(D0, al(r'-x=0\quad\Rightarrow\quad x=0', r'x-2=0\quad\Rightarrow\quad x=2',
                                            r'x+4=0\quad\Rightarrow\quad x=-4'))],
                 'Skriv nollställena i storleksordning: −4, 0, 2. Räkna tecknet på alla tre faktorerna för varje testvärde.',
                 fp_tex="f'(x)=-x(x-2)(x+4)"))
    L2(FB, 'g(x)=x^3+3x^2-9x', lambda x: 3 * x * x + 6 * x - 9, [-3, 1], "g'(x)=3x^2+6x-9",
       li(r'Dela med 3 och lös med pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
          al('x^2+2x-3=0', r'x=-1\pm\sqrt{1+3}=-1\pm2', r'x_1=-3,\quad x_2=1')),
       'Dela derivatan med 3 innan du löser g′(x) = 0. Pröva sedan x = −4, x = 0 och x = 2.', fn='g',
       fp_tex="g'(x)=3x^2+6x-9")
    L2(FTP, 'h(x)=-x^4+4x^3', lambda x: -4 * x ** 3 + 12 * x * x, [0, 3], "h'(x)=-4x^3+12x^2",
       li(r"Bryt ut \(4x^2\) och lös \(h'(x)=0\)", al('4x^2(3-x)=0', r'x=0\quad\text{eller}\quad x=3')),
       'Skriv derivatan som 4x²(3 − x). Vilken av faktorerna kan byta tecken?', fn='h', fp_tex="h'(x)=4x^2(3-x)",
       form=('procedur', 'begrepp'))

    # ------------------------------------------------------------------ nivå 3: eleven hittar x-värdena själv
    def L3(fam, fn_tex, fp, xs, steg, led, fp_tex, form=('procedur',)):
        t = p(f"Gör en teckentabell för \\(f'(x)\\) och \\(f(x)\\) när \\({fn_tex}\\).")
        A(teckenkort(fam, 3, t, fp, xs, steg, led, xfyll=True, fp_tex=fp_tex, formaga=form))

    der = lambda d: li(r'Derivera term för term: \(D(x^n)=nx^{n-1}\)', mt(d))
    L3(FB, 'f(x)=x^3-6x^2+9x+1', lambda x: 3 * x * x - 12 * x + 9, [1, 3],
       [der("f'(x)=3x^2-12x+9"),
        li(r'Dela med 3 och lös med pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
           al('x^2-4x+3=0', r'x=2\pm\sqrt{4-3}=2\pm1', r'x_1=1,\quad x_2=3'))],
       'Derivatan har en gemensam faktor 3. Dela bort den innan du löser f′(x) = 0.', "f'(x)=3x^2-12x+9")
    L3(FB, 'f(x)=x^4-2x^2+3', lambda x: 4 * x ** 3 - 4 * x, [-1, 0, 1],
       [der("f'(x)=4x^3-4x"), li(r"Bryt ut \(4x\): \(4x(x^2-1)=0\)", al(r'x=0\quad\text{eller}\quad x^2=1', r'x=\pm1'))],
       'Derivatan har en faktor x i varje term. Bryt ut den så får du tre nollställen.', "f'(x)=4x^3-4x")
    L3(FT, 'f(x)=x^5-5x^4', lambda x: 5 * x ** 4 - 20 * x ** 3, [0, 4],
       [der("f'(x)=5x^4-20x^3"), li(r"Bryt ut \(5x^3\): \(5x^3(x-4)=0\)", al(r'x=0\quad\text{eller}\quad x=4'))],
       'Bryt ut 5x³. Faktorn x³ har udda exponent, så den är negativ när x är negativt.', "f'(x)=5x^3(x-4)",
       form=('procedur', 'begrepp'))
    L3(FTP, 'f(x)=3x^4-8x^3+6x^2', lambda x: 12 * x ** 3 - 24 * x * x + 12 * x, [0, 1],
       [der("f'(x)=12x^3-24x^2+12x"),
        li(r'Bryt ut \(12x\) och använd kvadreringsregeln: \(x^2-2x+1=(x-1)^2\)',
           al('12x(x^2-2x+1)=0', '12x(x-1)^2=0', r'x=0\quad\text{eller}\quad x=1'))],
       'Bryt ut 12x. Känner du igen det som blir kvar i parentesen?', "f'(x)=12x(x-1)^2", form=('procedur', 'begrepp'))
    L3(FB, 'f(x)=2x^3-3x^2-36x', lambda x: 6 * x * x - 6 * x - 36, [-2, 3],
       [der("f'(x)=6x^2-6x-36"),
        li(r'Dela med 6 och lös med pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
           al('x^2-x-6=0', r'x=0{,}5\pm\sqrt{0{,}25+6}=0{,}5\pm2{,}5', r'x_1=-2,\quad x_2=3'))],
       'Dela derivatan med 6 så att du kan använda pq-formeln.', "f'(x)=6x^2-6x-36")
    L3(FB, 'f(x)=-x^4+2x^2', lambda x: -4 * x ** 3 + 4 * x, [-1, 0, 1],
       [der("f'(x)=-4x^3+4x"), li(r"Bryt ut \(4x\): \(4x(1-x^2)=0\)", al(r'x=0\quad\text{eller}\quad x^2=1', r'x=\pm1'))],
       'Bryt ut 4x. Var noga med tecknet när du sätter in testvärden som x = −2 och x = 0,5.', "f'(x)=-4x^3+4x")
    L3(FT, 'f(x)=x^3-27x', lambda x: 3 * x * x - 27, [-3, 3],
       [der("f'(x)=3x^2-27"), li(r"Lös \(f'(x)=0\)", al('3x^2=27', 'x^2=9', r'x=\pm3'))],
       'Lös 3x² − 27 = 0. Glöm inte den negativa lösningen.', "f'(x)=3x^2-27")
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 3, bygg())]
    for q in nya:
        assert '#d7e0e7' not in json.dumps(q), q['id']
    print(json.dumps([[q['id'], q['traningsniva'], q['rättSvar']] for q in nya], ensure_ascii=False, indent=0))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
