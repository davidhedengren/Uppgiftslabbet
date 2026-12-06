"""Ma4, trigonometriska identiteter. Tio uppgifter på träningsnivå 1–2 (2026-12-06).

Området hade mest ”Förenkla …” och ”sin v är givet, bestäm cos v”. Här: vilket uttryck som är lika med
\\(\\cos^2x\\) (flerval), ett påstående om sinus och cosinus som ska prövas, skärningspunkternas y-värde för
\\(y=\\sin^2x\\) och \\(y=\\cos^2x\\) (graf), hur högt en stege når när \\(\\cos v\\) är given (figur), en punkt på
enhetscirkeln i andra kvadranten (figur), konjugatregeln \\((1-\\cos x)(1+\\cos x)\\), \\(\\tan x\\cdot\\cos x\\),
summan av två kvadrater, en flaggstångs skugga ur solhöjdens sinusvärde (figur) och \\(\\sin^2x\\) när kvadranten
är okänd.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, mitt_etikett, ratvinkel, svg, text, vinkelbage
from .hjalp import Alt, M, Num, P, S, U, cosd, nara, sind
from .ma3c_trig_ekvationer import axlar, bage, hlinje, pkt, strale
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 1, ['2c'], 'trig_identiteter'
FAM = 'Trigonometriska ettan och identiteter'
ETTAN = 'Trigonometriska ettan: \\(\\sin^2x+\\cos^2x=1\\)'
TAN = 'Tangens: \\(\\tan x=\\dfrac{\\sin x}{\\cos x}\\)'

# ------------------------------------------------------------------ kontroller
for x in (0, 30, 90, 137):
    nara(1 - sind(x) ** 2, cosd(x) ** 2)
assert abs((sind(0) ** 2 - 1) - cosd(0) ** 2) > 1 and abs((1 - sind(30)) - cosd(30) ** 2) > 0.2
assert abs((1 - sind(30)) ** 2 - cosd(30) ** 2) > 0.2
nara(0.5 ** 2 + 0.8 ** 2, 0.89)
for x in (45, 135):
    nara(sind(x) ** 2, cosd(x) ** 2)
    nara(sind(x) ** 2, 0.5)
assert 7 ** 2 + 24 ** 2 == 25 ** 2
V_STEGE = math.degrees(math.acos(7 / 25))
nara(2.5 * sind(V_STEGE), 2.4)
nara(math.sqrt(2.5 ** 2 - (2.5 * 7 / 25) ** 2), 2.4)
nara(math.sqrt(1 - 0.28 ** 2), 0.96)
V_P = 180 - math.degrees(math.asin(0.28))
nara(cosd(V_P), -0.96)
for x in (20, 110, 250):
    nara((1 - cosd(x)) * (1 + cosd(x)), sind(x) ** 2)
    nara(math.tan(math.radians(x)) * cosd(x), sind(x))
    nara((sind(x) + cosd(x)) ** 2 + (sind(x) - cosd(x)) ** 2, 2)
V_SOL = math.degrees(math.asin(0.8))
nara(6 / math.tan(math.radians(V_SOL)), 4.5)
nara(1 - 0.4 ** 2, 0.84)
for x in (math.degrees(math.acos(-0.4)), 360 - math.degrees(math.acos(-0.4))):
    nara(sind(x) ** 2, 0.84)


# ------------------------------------------------------------------ figurer
def fig_kvadrater():
    def extra(X, Y):
        return (text(X(90), Y(1.1), 'y = sin²x', 14, 'middle', BLA, True)
                + text(X(186), Y(1.1), 'y = cos²x', 14, 'end', ROD, True))
    return graf(400, 220, 0, 190, 0, 1.2, [(lambda x: sind(x) ** 2 if x <= 180 else None, BLA),
                                          (lambda x: cosd(x) ** 2 if x <= 180 else None, ROD)],
                [(45, '45°'), (90, '90°'), (135, '135°'), (180, '180°')], [(1, '1')],
                punkter=[(45, 0.5, True, INK), (135, 0.5, True, INK)],
                etikett='Graferna till y = sin²x och y = cos²x för x från 0° till 180°. Båda kurvorna går mellan 0 och 1. '
                        'De skär varandra i två punkter, vid x = 45° och x = 135°.', extra=extra)


def fig_stege():
    k = 70
    fot = (150, 196)
    vagg = fot[0] + 0.7 * k
    topp = (vagg, fot[1] - 2.4 * k)
    inre = (f'<rect x="{vagg:.1f}" y="18" width="30" height="{fot[1] - 18:.1f}" fill="#e7ecf2" stroke="{INK}" stroke-width="1.2"/>'
            + linje((50, fot[1]), (310, fot[1]), INK, 2) + linje(fot, topp, BLA, 4)
            + ratvinkel((vagg, fot[1]), 180, 90) + vinkelbage(fot, 26, 0, V_STEGE, 'v', 42, ROD)
            + mitt_etikett(fot, topp, '2,5 m', 1, 14, BLA)
            + linje((vagg + 50, fot[1]), (vagg + 50, topp[1]), INK, 1.4) + linje((vagg + 44, topp[1]), (vagg + 56, topp[1]), INK, 1.4)
            + linje((vagg + 44, fot[1]), (vagg + 56, fot[1]), INK, 1.4) + text(vagg + 62, (fot[1] + topp[1]) / 2 + 5, 'h', 16, 'start', INK, True))
    return svg(340, 220, 'En stege som är 2,5 meter lång står lutad mot en vägg. Vinkeln v mellan stegen och marken är markerad. '
               'Höjden h där stegen når väggen är okänd.', inre)


def fig_flagga():
    k = 22
    mark = 196
    stang = (130, mark)
    topp = (130, mark - 6 * k)
    slut = (130 + 4.5 * k, mark)
    dx, dy = topp[0] - slut[0], topp[1] - slut[1]
    sol = (topp[0] + 0.25 * dx, topp[1] + 0.25 * dy)  # solen ligger på strålens förlängning
    inre = (linje((30, mark), (330, mark), INK, 2) + linje(stang, topp, INK, 4)
            + f'<circle cx="{sol[0]:.1f}" cy="{sol[1]:.1f}" r="12" fill="#f6c343" stroke="#d99a00" stroke-width="1.5"/>'
            + linje((sol[0] + 0.1 * (slut[0] - sol[0]), sol[1] + 0.1 * (slut[1] - sol[1])), slut, '#d99a00', 1.8, '7 5')
            + linje(stang, slut, '#8a96a3', 6) + vinkelbage(slut, 30, 180 - V_SOL, 180, 'v', 46, ROD)
            + text(122, (mark + topp[1]) / 2 + 5, '6 m', 15, 'end', INK, True)
            + text((stang[0] + slut[0]) / 2, mark + 20, 'skugga', 14, 'middle', '#4a5b6a', True))
    return svg(360, 225, 'En flaggstång som är 6 meter hög och dess skugga på marken. En solstråle går från solen förbi '
               'stångens topp till skuggans ände och bildar vinkeln v med marken.', inre)


def fig_enhetscirkel():
    inre = (axlar() + hlinje(0.28, 'y = 0,28') + strale(V_P) + bage(V_P, 24, 'v')
            + pkt(V_P, 'P', ROD, True, -8, -10, 'end'))
    return svg(420, 250, 'Enhetscirkeln med linjen y = 0,28. Punkten P ligger på cirkeln och linjen i andra kvadranten. '
               'Vinkeln v går från positiva x-axeln till sträckan från origo till P.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('flerval: vilket uttryck är lika med cos²x', FAM,
      '<p>Vilket uttryck är lika med \\(\\cos^2x\\) för alla \\(x\\)?</p>',
      Alt([('\\(1-\\sin^2x\\)', True, 'Ur \\(\\sin^2x+\\cos^2x=1\\) får man \\(\\cos^2x=1-\\sin^2x\\).'),
           ('\\(\\sin^2x-1\\)', False, 'Tecknen är omvända. För \\(x=0^\\circ\\) blir uttrycket \\(-1\\), men \\(\\cos^20^\\circ=1\\).'),
           ('\\(1-\\sin x\\)', False, 'Sinus är inte kvadrerad. För \\(x=30^\\circ\\) blir det 0,5, men \\(\\cos^230^\\circ=0{,}75\\).'),
           ('\\((1-\\sin x)^2\\)', False, 'Det är inte samma sak som \\(1-\\sin^2x\\). För \\(x=30^\\circ\\) blir det 0,25, men \\(\\cos^230^\\circ=0{,}75\\).')]),
      [S(ETTAN, P('Sambandet gäller för alla vinklar \\(x\\).')),
       S('Flytta \\(\\sin^2x\\) till högerledet', M('\\cos^2x=1-\\sin^2x')),
       S('Kontroll med \\(x=30^\\circ\\)', M('1-\\sin^230^\\circ=1-\\left(\\tfrac12\\right)^2=\\tfrac34'),
         M('\\cos^230^\\circ=\\left(\\tfrac{\\sqrt3}2\\right)^2=\\tfrac34\\ \\checkmark'))],
      '\\(\\cos^2x=1-\\sin^2x\\).',
      'Vilket samband gäller alltid mellan \\(\\sin^2x\\) och \\(\\cos^2x\\)?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('pröva ett påstående: sin v = 0,5 och cos v = 0,8', FAM,
      '<p>Ella påstår att det finns en vinkel \\(v\\) där \\(\\sin v=0{,}5\\) och \\(\\cos v=0{,}8\\). Kan det stämma? Motivera.</p>',
      Alt([('Nej, \\(\\sin^2v+\\cos^2v\\) blir inte 1.', True, '\\(0{,}5^2+0{,}8^2=0{,}25+0{,}64=0{,}89\\), men summan ska vara 1 för alla vinklar.'),
           ('Ja, båda värdena ligger mellan −1 och 1.', False, 'Det är nödvändigt men räcker inte. Värdena måste också uppfylla trigonometriska ettan.'),
           ('Ja, om \\(v\\) är en spetsig vinkel.', False, 'Trigonometriska ettan gäller för alla vinklar, även spetsiga, och här blir summan 0,89.'),
           ('Nej, sinus och cosinus kan aldrig vara positiva samtidigt.', False, 'I första kvadranten är både sinus och cosinus positiva.')]),
      [S(ETTAN, P('Om Ella har rätt måste \\(0{,}5^2+0{,}8^2\\) bli 1.')),
       S('Räkna ut summan av kvadraterna', M('0{,}5^2+0{,}8^2=0{,}25+0{,}64=0{,}89')),
       S('Summan är inte 1', P('Därför finns ingen sådan vinkel. Med \\(\\sin v=0{,}5\\) måste '
                               '\\(\\cos v=\\pm\\sqrt{0{,}75}\\approx\\pm0{,}87\\).'))],
      'Nej, det kan inte stämma eftersom \\(0{,}5^2+0{,}8^2=0{,}89\\ne1\\).',
      'Vad blir \\(\\sin^2v+\\cos^2v\\) med Ellas värden?', 1,
      None, raknare=False, formaga=('resonemang', 'begrepp')),
    U('skärningspunkter mellan y = sin²x och y = cos²x, graf', FAM,
      '<p>Figuren visar graferna till \\(y=\\sin^2x\\) och \\(y=\\cos^2x\\). De skär varandra i två punkter.</p>{FIG}'
      '<p>Bestäm skärningspunkternas \\(y\\)-koordinat exakt.</p>',
      Expr('1/2'),
      [S('I en skärningspunkt är \\(y\\)-värdena lika', M('\\sin^2x=\\cos^2x')),
       S(ETTAN, P('Två lika stora tal har summan 1.'), M('\\sin^2x+\\sin^2x=1\\ \\Rightarrow\\ 2\\sin^2x=1'),
         M('\\sin^2x=\\frac12')),
       S('Jämför med figuren', P('Skärningspunkterna ligger mitt emellan 0 och 1, vid \\(x=45^\\circ\\) och \\(x=135^\\circ\\). '
                                 'Där är \\(\\sin^245^\\circ=\\left(\\tfrac{\\sqrt2}2\\right)^2=\\tfrac12\\).'))],
      'Skärningspunkterna har \\(y=\\frac12\\).',
      'Vad blir \\(\\sin^2x+\\cos^2x\\) när de två termerna är lika stora?', 2,
      fig_kvadrater(), raknare=False, formaga=('resonemang', 'begrepp')),
    U('stege mot vägg: höjden när cos v är given, figur', FAM,
      '<p>En 2,5 m lång stege står lutad mot en vägg. Vinkeln \\(v\\) mellan stegen och marken uppfyller '
      '\\(\\cos v=\\frac{7}{25}\\).</p>{FIG}<p>Hur högt upp på väggen når stegen?</p>',
      Num(2.4, 'm'),
      [S('Givet och sökt', P('Stegen är hypotenusa, 2,5 m. Höjden \\(h\\) är kateten mittemot \\(v\\), så \\(h=2{,}5\\sin v\\).')),
       S(ETTAN + ' ger \\(\\sin v\\)', M('\\sin^2v=1-\\left(\\frac7{25}\\right)^2=1-\\frac{49}{625}=\\frac{576}{625}'),
         M('\\sin v=\\frac{24}{25}'), P('\\(\\sin v\\) är positiv eftersom \\(v\\) är en spetsig vinkel.')),
       S('Höjden: \\(h=2{,}5\\sin v\\)', M('h=2{,}5\\cdot\\frac{24}{25}=2{,}4\\ \\text{m}')),
       S('Kontroll med Pythagoras sats', P('Stegens fot står \\(2{,}5\\cdot\\frac7{25}=0{,}7\\) m från väggen.'),
         M('\\sqrt{2{,}5^2-0{,}7^2}=\\sqrt{5{,}76}=2{,}4\\ \\checkmark'))],
      'Stegen når 2,4 m upp på väggen.',
      'Höjden är \\(2{,}5\\sin v\\). Hur får du \\(\\sin v\\) när du vet \\(\\cos v\\)?', 2,
      fig_stege(), raknare=True, formaga=('procedur', 'modellering')),
    U('punkt på enhetscirkeln i andra kvadranten, figur', FAM,
      '<p>Punkten P ligger på enhetscirkeln i andra kvadranten och har \\(y\\)-koordinaten 0,28.</p>{FIG}'
      '<p>Bestäm \\(\\cos v\\).</p>',
      Num(-0.96),
      [S('På enhetscirkeln är P = \\((\\cos v,\\ \\sin v)\\)', P('Alltså är \\(\\sin v=0{,}28\\), och \\(\\cos v\\) är P:s \\(x\\)-koordinat.')),
       S(ETTAN, M('\\cos^2v=1-0{,}28^2=1-0{,}0784=0{,}9216'), M('\\cos v=\\pm\\sqrt{0{,}9216}=\\pm0{,}96')),
       S('Välj tecken efter kvadranten', P('P ligger till vänster om \\(y\\)-axeln, så \\(x\\)-koordinaten är negativ.'),
         M('\\cos v=-0{,}96'))],
      '\\(\\cos v=-0{,}96\\).',
      'Vilken koordinat för P är \\(\\cos v\\)? Är den positiv eller negativ?', 2,
      fig_enhetscirkel(), raknare=True, formaga=('procedur', 'begrepp')),
    U('konjugatregeln: (1 − cos x)(1 + cos x)', FAM,
      '<p>Förenkla \\((1-\\cos x)(1+\\cos x)\\).</p>',
      Expr('sin(x)^2'),
      [S('Konjugatregeln: \\((a-b)(a+b)=a^2-b^2\\)', M('(1-\\cos x)(1+\\cos x)=1^2-\\cos^2x'), M('=1-\\cos^2x')),
       S(ETTAN, M('1-\\cos^2x=\\sin^2x')),
       S('Kontroll med \\(x=60^\\circ\\)', M('(1-0{,}5)(1+0{,}5)=0{,}75'),
         M('\\sin^260^\\circ=\\left(\\tfrac{\\sqrt3}2\\right)^2=0{,}75\\ \\checkmark'))],
      '\\((1-\\cos x)(1+\\cos x)=\\sin^2x\\).',
      'Multiplicera ihop parenteserna. Vilken räkneregel passar? Vad är \\(1-\\cos^2x\\)?', 2,
      None, raknare=False, formaga=('procedur',)),
    U('tan x · cos x', FAM,
      '<p>Förenkla \\(\\tan x\\cdot\\cos x\\), där \\(\\cos x\\ne0\\).</p>',
      Expr('sin(x)'),
      [S(TAN, P('Skriv tangens med sinus och cosinus.')),
       S('Förkorta med \\(\\cos x\\)', M('\\tan x\\cdot\\cos x=\\frac{\\sin x}{\\cos x}\\cdot\\cos x=\\sin x')),
       S('Kontroll med \\(x=45^\\circ\\)', M('\\tan45^\\circ\\cdot\\cos45^\\circ=1\\cdot\\tfrac{\\sqrt2}2=\\sin45^\\circ\\ \\checkmark'))],
      '\\(\\tan x\\cdot\\cos x=\\sin x\\).',
      'Skriv \\(\\tan x\\) som en kvot av sinus och cosinus.', 1,
      None, raknare=False, formaga=('procedur',)),
    U('summan av två kvadrater: (sin x + cos x)² + (sin x − cos x)²', FAM,
      '<p>Förenkla \\((\\sin x+\\cos x)^2+(\\sin x-\\cos x)^2\\).</p>',
      Num(2),
      [S('Kvadreringsreglerna: \\((a\\pm b)^2=a^2\\pm2ab+b^2\\)',
         M('(\\sin x+\\cos x)^2'), M('=\\sin^2x+2\\sin x\\cos x+\\cos^2x'),
         M('(\\sin x-\\cos x)^2'), M('=\\sin^2x-2\\sin x\\cos x+\\cos^2x')),
       S('Addera: termerna \\(\\pm2\\sin x\\cos x\\) tar ut varandra', M('2\\sin^2x+2\\cos^2x=2(\\sin^2x+\\cos^2x)')),
       S(ETTAN, M('2\\cdot1=2')),
       S('Kontroll med \\(x=0^\\circ\\)', M('(0+1)^2+(0-1)^2=1+1=2\\ \\checkmark'))],
      'Uttrycket är lika med 2 för alla \\(x\\).',
      'Utveckla båda kvadraterna. Vilka termer tar ut varandra?', 2,
      None, raknare=False, formaga=('procedur',)),
    U('flaggstångens skugga ur solhöjdens sinusvärde, figur', FAM,
      '<p>En flaggstång är 6 m hög. Solstrålarna bildar vinkeln \\(v\\) med marken, där '
      '\\(\\sin v=0{,}8\\).</p>{FIG}<p>Hur lång är stångens skugga?</p>',
      Num(4.5, 'm'),
      [S('Givet och sökt', P('Stången (6 m) är kateten mittemot \\(v\\), och skuggan \\(s\\) är kateten intill \\(v\\).'),
         M('\\tan v=\\frac{6}{s}\\ \\Rightarrow\\ s=\\frac{6}{\\tan v}')),
       S(ETTAN + ' ger \\(\\cos v\\)', M('\\cos^2v=1-0{,}8^2=0{,}36'), M('\\cos v=0{,}6'),
         P('\\(\\cos v\\) är positiv eftersom \\(v\\) är spetsig.')),
       S(TAN, M('\\tan v=\\frac{0{,}8}{0{,}6}=\\frac43')),
       S('Skuggans längd', M('s=\\frac{6}{4/3}=6\\cdot\\frac34=4{,}5\\ \\text{m}'))],
      'Skuggan är 4,5 m lång.',
      'Skuggan och stången är kateter i en rätvinklig triangel. Vilka av \\(\\sin v\\), \\(\\cos v\\) och \\(\\tan v\\) behöver du?', 2,
      fig_flagga(), raknare=False, formaga=('procedur', 'modellering')),
    U('sin²x när cos x = −0,4 och kvadranten är okänd', FAM,
      '<p>Noah vet att \\(\\cos x=-0{,}4\\), men inte i vilken kvadrant \\(x\\) ligger. Kan han ändå bestämma '
      '\\(\\sin^2x\\)? Bestäm i så fall värdet.</p>',
      Num(0.84),
      [S(ETTAN, M('\\sin^2x=1-\\cos^2x=1-(-0{,}4)^2')),
       S('Räkna ut', M('1-0{,}16=0{,}84')),
       S('Kvadranten spelar ingen roll', P('\\(\\sin x\\) kan vara \\(\\sqrt{0{,}84}\\) eller \\(-\\sqrt{0{,}84}\\) beroende på kvadranten, '
                                           'men kvadraten blir 0,84 i båda fallen.'))],
      'Ja. \\(\\sin^2x=0{,}84\\) oavsett kvadrant.',
      'Behöver du veta tecknet på \\(\\sin x\\) för att bestämma \\(\\sin^2x\\)?', 1,
      None, raknare=False, formaga=('begrepp', 'procedur')),
]
