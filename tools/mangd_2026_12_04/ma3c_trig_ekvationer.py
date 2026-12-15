"""Ma3c, Trigonometriska ekvationer. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade nästan bara ”Lös sin x = exakt värde i 0° ≤ x < 360°”. Här: den andra lösningen när den första är
given (enhetscirkel och cosinusgraf), antalet lösningar i två varv ur en graf, ventilen på ett cykelhjul, två
lösningar ur ett givet referensvärde, ett steg före ett exakt värde, i vilka kvadranter lösningarna ligger (flerval)
och en ekvation i ett begränsat intervall.
"""
import math

from .figurer import BLA, INK, ROD, graf, kant, linje, svg, text
from .hjalp import Alt, Grad, M, Mangd, Num, P, S, U, cosd, nara, sind

BANK, KAP, KURS, OMR = 'uppgiftermato1.js', 4, ['1c'], 'trig_ekvationer'
F = 'Lösa trigonometriska ekvationer'
SIN_SYM = 'Symmetri i enhetscirkeln: \\(\\sin(180^\\circ-v)=\\sin v\\)'
COS_SYM = 'Symmetri i enhetscirkeln: \\(\\cos(360^\\circ-v)=\\cos v\\)'

nara(sind(53.1), 0.8, 5e-4)
nara(sind(180 - 53.1), 0.8, 5e-4)
nara(cosd(72.5), 0.3, 1e-3)
nara(cosd(360 - 72.5), 0.3, 1e-3)
nara(35 - 30 * cosd(90), 35)
nara(35 - 30 * cosd(270), 35)
for v in (216.9, 323.1):
    nara(sind(v), -0.6, 5e-4)
for v in (225, 315):
    nara(2 * sind(v), -math.sqrt(2))
nara(sind(150), 0.5)

# antal lösningar till sin x = 0,5 för 0 <= x < 720
LOSN = [30, 150, 390, 510]
for v in LOSN:
    nara(sind(v), 0.5)
# Inga fler: sin x = 0,5 har exakt två lösningar per varv.
assert sum(1 for k in range(0, 720) if abs(sind(k) - 0.5) < 1e-9) == 4

CX, CY, R = 210, 125, 92


# ------------------------------------------------------------------ figurer
def axlar(namn=True):
    ut = (linje((CX - 120, CY), (CX + 120, CY), INK, 1.4) + linje((CX, CY + 112), (CX, CY - 112), INK, 1.4)
          + f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{BLA}" stroke-width="2.2"/>')
    if namn:
        ut += (text(CX + 122, CY - 6, 'x', 14, 'end', INK) + text(CX + 8, CY - 104, 'y', 14, 'start', INK)
               + text(CX + R + 4, CY + 16, '1', 13, 'start', INK) + text(CX - 6, CY - R - 4, '1', 13, 'end', INK))
    return ut


def pkt(v, namn, farg=INK, fylld=True, dx=8, dy=-8, anchor='start'):
    x, y = CX + R * cosd(v), CY - R * sind(v)
    f = farg if fylld else '#fff'
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{f}" stroke="{farg}" stroke-width="2"/>'
            + (text(x + dx, y + dy, namn, 14, anchor, farg, True) if namn else ''))


def strale(v, farg=INK):
    return linje((CX, CY), (CX + R * cosd(v), CY - R * sind(v)), farg, 1.6)


def bage(v, r=30, etikett=None, farg=ROD):
    x1, y1 = CX + r, CY
    x2, y2 = CX + r * cosd(v), CY - r * sind(v)
    stor = 1 if v > 180 else 0
    ut = f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 {stor} 0 {x2:.1f} {y2:.1f}" fill="none" stroke="{farg}" stroke-width="1.6"/>'
    if etikett:
        m = v / 2
        ut += text(CX + (r + 22) * cosd(m), CY - (r + 22) * sind(m) + 5, etikett, 13, 'middle', farg, True)
    return ut


def hlinje(y, etikett):
    yp = CY - R * y
    return linje((30, yp), (CX + 130, yp), ROD, 1.4, '6 4') + text(30, yp - 6, etikett, 13, 'start', ROD, True)


def fig_andra_sin():
    inre = axlar() + hlinje(0.8, 'y = 0,8') + strale(53.1) + bage(53.1, 30, '53,1°') + pkt(53.1, 'P') + pkt(126.9, 'Q', INK, False, -8, -8, 'end')
    return svg(420, 250, 'Enhetscirkeln med linjen y = 0,8. Den skär cirkeln i P, vid vinkeln 53,1 grader, och i Q i andra kvadranten.', inre)


def fig_andra_cos():
    def extra(X, Y):
        return (f'<circle cx="{X(72.5):.1f}" cy="{Y(0.3):.1f}" r="4.5" fill="{INK}"/>' + text(X(72.5) + 6, Y(0.3) - 10, '72,5°', 13, 'start', INK, True)
                + f'<circle cx="{X(287.5):.1f}" cy="{Y(0.3):.1f}" r="4.5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                + text(X(287.5) + 4, Y(0.3) + 22, '?', 15, 'start', ROD, True))
    return graf(420, 230, 0, 370, -1.2, 1.2, [(cosd, BLA)], [(90, '90°'), (180, '180°'), (270, '270°'), (360, '360°')],
                [(-1, '−1'), (1, '1')], hlinjer=[(0.3, ROD, 'y = 0,3')], marg=(36, 26, 22, 34),
                etikett='Grafen till y = cos x för x från 0 till 360 grader och linjen y = 0,3. Den första skärningspunkten är vid 72,5 grader.', extra=extra)


def _fig_tva_varv():
    return graf(420, 210, 0, 740, -1.2, 1.2, [(sind, BLA)], [(180, '180°'), (360, '360°'), (540, '540°'), (720, '720°')],
                [(-1, '−1'), (1, '1')], hlinjer=[(0.5, ROD, 'y = 0,5')], marg=(36, 26, 22, 34),
                etikett='Grafen till y = sin x för x från 0 till 720 grader och linjen y = 0,5.')


def fig_tva_varv():
    # Vit kant: kurvan eller linjen går genom etiketterna (kvalitetsrapporten 2026-12-15).
    return kant(_fig_tva_varv(), ['180°', '360°', '540°', '720°'])


def fig_hjul():
    hx, hy, rh, rv = 210, 110, 80, 68
    v = 130
    vx, vy = hx + rv * sind(v), hy + rv * cosd(v)
    inre = (linje((40, hy + rh + 2), (380, hy + rh + 2), '#5b7a3a', 3)
            + f'<circle cx="{hx}" cy="{hy}" r="{rh}" fill="none" stroke="{INK}" stroke-width="5"/>'
            + f'<circle cx="{hx}" cy="{hy}" r="{rv}" fill="none" stroke="#b8c4cf" stroke-width="1.2" stroke-dasharray="4 4"/>'
            + f'<circle cx="{hx}" cy="{hy}" r="5" fill="{INK}"/>' + linje((hx, hy), (hx, hy + rv), INK, 1.2, '4 3')
            + linje((hx, hy), (vx, vy), ROD, 1.8) + f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="6" fill="{ROD}"/>'
            + text(vx - 10, vy - 4, 'ventil', 13, 'end', ROD, True)
            + f'<path d="M{hx} {hy + 26} A26 26 0 0 0 {hx + 26 * sind(v):.1f} {hy + 26 * cosd(v):.1f}" fill="none" stroke="{ROD}" stroke-width="1.6"/>'
            + text(hx + 34, hy + 34, 'v', 15, 'start', ROD, True) + text(hx - 10, hy - 8, 'nav', 13, 'end', INK, True)
            + text(320, 22, 'h(v) = 35 − 30 cos v', 14, 'middle', BLA, True))
    return svg(420, 205, 'Ett cykelhjul på marken. Ventilen sitter en bit in från däcket, och vinkeln v räknas från lägsta läget.', inre)


def fig_minus06():
    inre = axlar() + hlinje(-0.6, 'y = −0,6') + pkt(216.9, 'P', INK, True, -8, 18, 'end') + pkt(323.1, 'Q', INK, True, 8, 18)
    return svg(420, 250, 'Enhetscirkeln med linjen y = −0,6. Den skär cirkeln i P i tredje kvadranten och i Q i fjärde kvadranten.', inre)


def fig_roten():
    inre = axlar() + hlinje(-math.sqrt(2) / 2, 'y = −√2/2') + pkt(225, '', INK) + pkt(315, '', INK)
    return svg(420, 250, 'Enhetscirkeln med linjen y = minus roten ur två delat med två, som skär cirkeln i två punkter under x-axeln.', inre)


def fig_kvadranter():
    inre = (axlar() + text(CX + 52, CY - 44, 'första', 13, 'middle', INK, True) + text(CX - 52, CY - 44, 'andra', 13, 'middle', INK, True)
            + text(CX - 52, CY + 52, 'tredje', 13, 'middle', INK, True) + text(CX + 52, CY + 52, 'fjärde', 13, 'middle', INK, True))
    return svg(420, 250, 'Enhetscirkeln med de fyra kvadranterna utskrivna: första uppe till höger, andra uppe till vänster, tredje nere till vänster och fjärde nere till höger.', inre)


def fig_intervall():
    def extra(X, Y):
        return (f'<rect x="{X(90):.1f}" y="{Y(1.2):.1f}" width="{X(270) - X(90):.1f}" height="{Y(-1.2) - Y(1.2):.1f}" fill="#f6e3a6" fill-opacity="0.35"/>'
                + text((X(90) + X(270)) / 2, Y(-1.2) + 14 - 30, 'intervallet', 12, 'middle', '#8a6a1a', True))
    return graf(420, 230, 0, 370, -1.2, 1.2, [(sind, BLA)], [(90, '90°'), (180, '180°'), (270, '270°'), (360, '360°')],
                [(-1, '−1'), (1, '1')], hlinjer=[(0.5, ROD, 'y = 0,5')], marg=(36, 26, 22, 34),
                etikett='Grafen till y = sin x och linjen y = 0,5. Intervallet från 90 till 270 grader är markerat.', extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('den andra sinuslösningen ur enhetscirkeln', F,
      '<p>Ekvationen \\(\\sin x=0{,}8\\) har lösningen \\(x\\approx53{,}1^\\circ\\) i intervallet \\(0^\\circ\\le x&lt;360^\\circ\\).</p>{FIG}'
      '<p>Bestäm den andra lösningen i intervallet.</p>',
      Grad(126.9, tol=0.05),
      [S('Linjen \\(y=0{,}8\\) skär enhetscirkeln i två punkter', P('Sinusvärdet är y-koordinaten. P och Q ligger symmetriskt kring y-axeln.')),
       S(SIN_SYM, M('x=180^\\circ-53{,}1^\\circ=126{,}9^\\circ'))],
      'Den andra lösningen är \\(x\\approx126{,}9^\\circ\\).', 'Var finns den andra punkten på enhetscirkeln med samma y-koordinat?', 1,
      fig_andra_sin(), raknare=False, formaga=('begrepp', 'procedur')),
    U('den andra cosinuslösningen ur en graf', F,
      '<p>Figuren visar grafen till \\(y=\\cos x\\) och linjen \\(y=0{,}3\\). Den första skärningspunkten är \\(x\\approx72{,}5^\\circ\\).</p>{FIG}'
      '<p>Bestäm den andra lösningen till \\(\\cos x=0{,}3\\) i intervallet \\(0^\\circ\\le x&lt;360^\\circ\\).</p>',
      Grad(287.5, tol=0.05),
      [S('Cosinusgrafen är symmetrisk kring \\(x=180^\\circ\\)', P('Den andra skärningspunkten ligger lika långt från 360° som den första ligger från 0°.')),
       S(COS_SYM, M('x=360^\\circ-72{,}5^\\circ=287{,}5^\\circ'))],
      'Den andra lösningen är \\(x\\approx287{,}5^\\circ\\).', 'Grafen är symmetrisk. Hur långt från 360° ligger den andra skärningspunkten?', 1,
      fig_andra_cos(), raknare=False, formaga=('begrepp', 'procedur')),
    U('antalet lösningar under två varv', F,
      '<p>Figuren visar grafen till \\(y=\\sin x\\) och linjen \\(y=0{,}5\\) för \\(0^\\circ\\le x&lt;720^\\circ\\).</p>{FIG}'
      '<p>Hur många lösningar har ekvationen \\(\\sin x=0{,}5\\) i intervallet \\(0^\\circ\\le x&lt;720^\\circ\\)?</p>',
      Num(4),
      [S('Lösningarna är skärningspunkterna mellan \\(y=\\sin x\\) och \\(y=0{,}5\\)', P('Under ett varv, från 0° till 360°, skär linjen grafen två gånger.')),
       S('Sinus har perioden \\(360^\\circ\\): \\(\\sin(x+360^\\circ)=\\sin x\\)', P('Under nästa varv upprepas samma två skärningar.'),
         M('2+2=4'), P('Lösningarna är \\(30^\\circ\\), \\(150^\\circ\\), \\(390^\\circ\\) och \\(510^\\circ\\).'))],
      'Ekvationen har 4 lösningar.', 'Räkna skärningspunkterna i figuren. Hur många blir det per varv?', 1,
      fig_tva_varv(), raknare=False, formaga=('begrepp',)),
    U('ventilen på ett cykelhjul', F,
      '<p>Ventilen på ett cykelhjul befinner sig \\(h(v)=35-30\\cos v\\) cm över marken, där \\(v\\) är hur många grader hjulet har '
      'vridit sig från det läge där ventilen är längst ner. Navet sitter 35 cm över marken.</p>{FIG}'
      '<p>För vilka vinklar \\(v\\) i intervallet \\(0^\\circ\\le v&lt;360^\\circ\\) är ventilen lika högt som navet?</p>',
      Mangd([Grad(90), Grad(270)], ['v', 'v']),
      [S('Ställ upp ekvationen \\(h(v)=35\\)', M('35-30\\cos v=35'), M('\\cos v=0')),
       S('Cosinus är x-koordinaten på enhetscirkeln: \\(\\cos v=0\\) på y-axeln', M('v=90^\\circ\\ \\text{eller}\\ v=270^\\circ')),
       S('Tolkning', P('Ventilen är lika högt som navet efter ett kvarts varv och efter tre kvarts varv.'))],
      'Ventilen är lika högt som navet när \\(v=90^\\circ\\) och \\(v=270^\\circ\\).', 'Sätt \\(h(v)=35\\). Vad måste \\(\\cos v\\) vara då?', 2,
      fig_hjul(), raknare=False, formaga=('procedur', 'modellering')),
    U('två lösningar ur ett givet referensvärde', F,
      '<p>Det gäller att \\(\\sin36{,}9^\\circ\\approx0{,}6\\).</p>{FIG}'
      '<p>Använd det för att lösa \\(\\sin x=-0{,}6\\) i intervallet \\(0^\\circ\\le x&lt;360^\\circ\\).</p>',
      Mangd([Grad(216.9, tol=0.05), Grad(323.1, tol=0.05)], ['x', 'x']),
      [S('Negativt sinusvärde: punkterna ligger under x-axeln', P('Linjen \\(y=-0{,}6\\) skär enhetscirkeln i tredje och fjärde kvadranten.')),
       S('Tredje kvadranten: \\(\\sin(180^\\circ+v)=-\\sin v\\)', M('x=180^\\circ+36{,}9^\\circ=216{,}9^\\circ')),
       S('Fjärde kvadranten: \\(\\sin(360^\\circ-v)=-\\sin v\\)', M('x=360^\\circ-36{,}9^\\circ=323{,}1^\\circ'))],
      'Lösningarna är \\(x\\approx216{,}9^\\circ\\) och \\(x\\approx323{,}1^\\circ\\).', 'I vilka kvadranter är sinus negativt? Utgå från vinkeln 36,9°.', 2,
      fig_minus06(), raknare=False, formaga=('procedur', 'begrepp')),
    U('ett steg före ett exakt värde', F,
      '<p>Lös ekvationen \\(2\\sin x=-\\sqrt2\\) i intervallet \\(0^\\circ\\le x&lt;360^\\circ\\).</p>{FIG}',
      Mangd([Grad(225), Grad(315)], ['x', 'x']),
      [S('Dela båda leden med 2', M('\\sin x=-\\frac{\\sqrt2}{2}')),
       S('Exakt värde: \\(\\sin45^\\circ=\\dfrac{\\sqrt2}{2}\\)', P('Sinus är negativt, så lösningarna ligger i tredje och fjärde kvadranten.')),
       S('Symmetri i enhetscirkeln: \\(\\sin(180^\\circ+45^\\circ)=\\sin(360^\\circ-45^\\circ)=-\\sin45^\\circ\\)',
         M('x=180^\\circ+45^\\circ=225^\\circ'), M('x=360^\\circ-45^\\circ=315^\\circ'))],
      'Lösningarna är \\(x=225^\\circ\\) och \\(x=315^\\circ\\).', 'Lös först ut \\(\\sin x\\). Vilken vinkel i första kvadranten har sinusvärdet \\(\\frac{\\sqrt2}{2}\\)?', 2,
      fig_roten(), raknare=False, formaga=('procedur',)),
    U('i vilka kvadranter lösningarna ligger', F,
      '<p>Ekvationen \\(\\cos x=-0{,}7\\) har två lösningar i intervallet \\(0^\\circ\\le x&lt;360^\\circ\\).</p>{FIG}'
      '<p>I vilka kvadranter ligger lösningarna?</p>',
      Alt([('I andra och tredje kvadranten', True, 'Där är x-koordinaten på enhetscirkeln negativ.'),
           ('I första och andra kvadranten', False, 'Det gäller för \\(\\sin x\\) positivt. Här är det cosinus som är negativt.'),
           ('I tredje och fjärde kvadranten', False, 'Där är sinus negativt, inte cosinus.'),
           ('I första och fjärde kvadranten', False, 'Där är cosinus positivt.')]),
      [S('Cosinus är x-koordinaten på enhetscirkeln: \\(\\cos x=-0{,}7\\)', P('Punkterna ligger på den lodräta linjen \\(x=-0{,}7\\), till vänster om y-axeln.')),
       S('Två skärningar till vänster om y-axeln', P('Den ena ligger ovanför x-axeln (andra kvadranten) och den andra under (tredje kvadranten).'))],
      'Lösningarna ligger i andra och tredje kvadranten.', 'Vilken koordinat på enhetscirkeln är \\(\\cos x\\)? Var är den negativ?', 1,
      fig_kvadranter(), raknare=False, formaga=('begrepp',)),
    U('en ekvation i ett begränsat intervall', F,
      '<p>Lös ekvationen \\(\\sin x=\\dfrac12\\) i intervallet \\(90^\\circ\\le x\\le270^\\circ\\).</p>{FIG}',
      Grad(150),
      [S('Exakt värde: \\(\\sin30^\\circ=\\dfrac12\\)', P('I ett helt varv är lösningarna \\(30^\\circ\\) och \\(180^\\circ-30^\\circ=150^\\circ\\).')),
       S('Välj lösningarna i intervallet', P('\\(30^\\circ\\) ligger utanför intervallet, men \\(150^\\circ\\) ligger innanför.'), M('x=150^\\circ'))],
      'Lösningen är \\(x=150^\\circ\\).', 'Bestäm först båda lösningarna i ett helt varv. Vilken av dem ligger i intervallet?', 2,
      fig_intervall(), raknare=False, formaga=('procedur', 'begrepp')),
]
