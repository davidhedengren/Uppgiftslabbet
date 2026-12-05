"""Ma4, De reella talen och imaginära tal. Elva uppgifter på träningsnivå 1–2 (2026-12-05).

Området bestod nästan bara av ”Beräkna \\(i^n\\)”. Här: ett nytt delmoment om talmängder, realdel och imaginärdel
(irrationellt tal, minsta talmängd med figur, skriva z ur Re och Im, x² = −36, vilket tal som är reellt, rent imaginärt
tal, två lika komplexa tal och påståendet att reella tal är komplexa) och tre nya slags potenser av i (potens av en
produkt, en potens som punkt i talplanet och negativ exponent).
"""
from .figurer import BLA, INK, ROD, svg, text
from .hjalp import Alt, Flera, M, Mangd, Num, P, S, U
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402
from .ma4_komplexa_ortslinjer import plan, prick

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 5, ['2c'], 'imaginara_tal'
IDPREFIX = 4  # området ligger i kapitel 5 men har id:n 4.x
TAL = 'Talmängder, realdel och imaginärdel'
POT = 'Imaginära tal och potenser av i'
KG_I = 'Skriv i för den imaginära enheten.'
FORM = 'Ett komplext tal skrivs \\(z=a+bi\\), där \\(a=\\operatorname{Re} z\\) och \\(b=\\operatorname{Im} z\\)'
I2 = 'Den imaginära enheten: \\(i^2=-1\\)'

# Kontroller av svaren.
assert (2j) ** 2 == -4 and 1j ** 3 == -1j
assert (-3j) ** 3 == 27j
assert 1j ** 15 == -1j or abs(1j ** 15 - (-1j)) < 1e-12
assert abs(1 / 1j - (-1j)) < 1e-12
for x in (6j, -6j):
    assert abs(x * x + 36) < 1e-12
assert (2 * 4 + 6j) == (8 + 3 * 2 * 1j)
assert abs(20 ** 0.5 - 2 * 5 ** 0.5) < 1e-12 and 0.36 ** 0.5 == 0.6


# ------------------------------------------------------------------ figurer
def fig_mangder():
    w, h = 340, 232
    lag = [('C', 'komplexa tal', 'i,  2 + 3i'), ('R', 'reella tal', '√2,  π'), ('Q', 'rationella tal', '½,  0,75'),
           ('Z', 'heltal', '−1,  −7'), ('N', 'naturliga tal', '')]
    farger = ['#f6f8fb', '#eef4fc', '#e3edf9', '#d6e5f6', '#c7dbf2']
    ut = ''
    for k, (bok, namn, ex) in enumerate(lag):
        x, y = 12 + 16 * k, 12 + 28 * k
        bw, bh = w - 2 * x, h - 12 - y - 10 * k
        ut += f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="12" fill="{farger[k]}" stroke="{BLA}" stroke-width="1.5"/>'
        ut += text(x + 10, y + 19, bok, 16, 'start', INK, True) + text(x + 26, y + 19, namn, 14, 'start')
        if ex:
            ut += text(x + bw - 10, y + 19, ex, 14, 'end', ROD)
    ut += text(w / 2, 12 + 28 * 4 + 44, '0,  1,  2,  3, …', 14, 'middle', ROD)
    return svg(w, h, 'Fem rektanglar inuti varandra. Ytterst C, komplexa tal, med exemplen i och 2 + 3i. Inuti den R, reella '
               'tal, med exemplen roten ur 2 och pi. Inuti den Q, rationella tal, med exemplen en halv och 0,75. Inuti den Z, '
               'heltal, med exemplen −1 och −7. Innerst N, naturliga tal, med exemplen 0, 1, 2, 3.', ut)


def fig_enhet():
    def extra(X, Y):
        return (prick(X, Y, 1, 0, 'A', 8, -9, BLA) + prick(X, Y, 0, 1, 'B', 9, -8, BLA)
                + prick(X, Y, -1, 0, 'C', -8, -9, BLA, 'end') + prick(X, Y, 0, -1, 'D', 9, 18, BLA)
                + prick(X, Y, 1, 1, 'E', 8, -8, ROD))
    return plan(-2, 2, -2, 2, extra, 'Fem punkter i det komplexa talplanet: A = 1, B = i, C = −1, D = −i och E = 1 + i.', w=300)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vilket tal som är irrationellt', TAL,
      '<p>Vilket av talen är irrationellt?</p>',
      Alt([('\\(\\sqrt{20}\\)', True, 'Talet 20 är ingen kvadrat, så \\(\\sqrt{20}\\) kan inte skrivas som ett bråk.'),
           ('\\(\\sqrt{0{,}36}\\)', False, '\\(\\sqrt{0{,}36}=0{,}6=\\frac35\\), som är ett bråk.'),
           ('\\(-\\dfrac{22}{7}\\)', False, 'Talet liknar \\(-\\pi\\), men det är ett bråk mellan två heltal och alltså rationellt.'),
           ('\\(1{,}333\\ldots\\) där 3:an upprepas', False, 'Ett periodiskt decimaltal är rationellt: \\(1{,}333\\ldots=\\frac43\\).')]),
      [S('Ett rationellt tal kan skrivas \\(\\frac ab\\), där \\(a\\) och \\(b\\) är heltal och \\(b\\neq0\\)',
         P('Ett irrationellt tal är ett reellt tal som inte kan skrivas så.')),
       S('Skriv om de tre rationella talen som bråk', M('\\sqrt{0{,}36}=0{,}6=\\frac35'), M('1{,}333\\ldots=\\frac43'),
         P('\\(-\\frac{22}{7}\\) är redan ett bråk.')),
       S('\\(\\sqrt{20}\\) går inte att skriva som bråk', M('\\sqrt{20}=\\sqrt{4\\cdot5}=2\\sqrt5'),
         P('Talet 5 är ingen kvadrat, så \\(\\sqrt5\\) och därmed \\(2\\sqrt5\\) är irrationella.'))],
      '\\(\\sqrt{20}\\) är irrationellt.', 'Vilka av talen kan skrivas som ett bråk mellan två heltal?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('minsta talmängd för −4, med figur', TAL,
      '<p>Figuren visar hur talmängderna ligger inuti varandra.</p>{FIG}<p>Vilken är den minsta talmängden som talet \\(-4\\) tillhör?</p>',
      Alt([('Heltalen, Z', True, '\\(-4\\) är ett heltal men inte ett naturligt tal.'),
           ('De naturliga talen, N', False, 'De naturliga talen är \\(0, 1, 2, \\ldots\\) och innehåller inga negativa tal.'),
           ('De rationella talen, Q', False, '\\(-4\\) tillhör Q, men Z ligger inuti Q och är en mindre mängd som också innehåller \\(-4\\).'),
           ('De komplexa talen, C', False, 'Alla reella tal tillhör C, men C är den största mängden i figuren.')]),
      [S('Talmängderna ligger i varandra: N ⊂ Z ⊂ Q ⊂ R ⊂ C', P('Varje mängd innehåller alla tal i mängderna innanför.')),
       S('Börja innerst och gå utåt', P('\\(-4\\) är negativt och hör därför inte till de naturliga talen \\(0, 1, 2, \\ldots\\)'),
         P('\\(-4\\) är ett heltal, så det hör till Z och därmed också till Q, R och C.'))],
      'Heltalen, Z.', 'Hör \\(-4\\) till de naturliga talen? Om inte, gå ett steg utåt i figuren.', 1,
      fig_mangder(), raknare=False, formaga=('begrepp',)),
    U('skriv z ur realdel och imaginärdel', TAL,
      '<p>Ett komplext tal \\(z\\) har realdelen \\(-2\\) och imaginärdelen \\(5\\).</p><p>Skriv \\(z\\) på formen \\(a+bi\\).</p>',
      Expr('-2+5*i'),
      [S(FORM, M('a=-2,\\quad b=5')),
       S('Sätt in realdelen och imaginärdelen', M('z=-2+5i'),
         P('Imaginärdelen är det reella talet 5 framför \\(i\\), inte \\(5i\\).'))],
      '\\(z=-2+5i\\).', 'Realdelen står ensam och imaginärdelen står framför \\(i\\).', 1,
      None, raknare=False, formaga=('begrepp',), kg=KG_I),
    U('x² + 36 = 0', TAL,
      '<p>Lös ekvationen \\(x^2+36=0\\).</p>',
      Mangd([Expr('6*i'), Expr('-6*i')], ['x', 'x']),
      [S('Flytta 36 till högerledet', M('x^2=-36')),
       S('Roten ur ett negativt tal: \\(\\sqrt{-a}=i\\sqrt a\\) när \\(a&gt;0\\)', M('x=\\pm\\sqrt{-36}=\\pm6i')),
       S('Kontroll med \\(i^2=-1\\)', M('(6i)^2=36i^2=-36'), M('(-6i)^2=36i^2=-36'))],
      '\\(x=6i\\) eller \\(x=-6i\\).', 'Vilka tal blir \\(-36\\) när de kvadreras?', 1,
      None, raknare=False, formaga=('procedur',), kg=KG_I + ' Skriv en lösning i varje fält.'),
    U('vilket tal som är reellt', TAL,
      '<p>Vilket av talen är reellt?</p>',
      Alt([('\\((2i)^2\\)', True, '\\((2i)^2=4i^2=-4\\), som är ett reellt tal.'),
           ('\\(i^3\\)', False, '\\(i^3=i^2\\cdot i=-i\\), som är rent imaginärt.'),
           ('\\(1+i\\)', False, 'Imaginärdelen är 1, inte 0.'),
           ('\\(\\sqrt{-1}\\)', False, '\\(\\sqrt{-1}=i\\), som inte är reellt.')]),
      [S('Ett komplext tal är reellt när imaginärdelen är 0', P('Räkna om varje tal till formen \\(a+bi\\).')),
       S(I2, M('(2i)^2=2^2\\cdot i^2=4\\cdot(-1)=-4'), M('i^3=i^2\\cdot i=-i')),
       S('Jämför imaginärdelarna', P('\\(-4=-4+0i\\) har imaginärdelen 0. Talen \\(-i\\), \\(1+i\\) och \\(\\sqrt{-1}=i\\) har imaginärdelar skilda från 0.'))],
      '\\((2i)^2=-4\\) är reellt.', 'Räkna ut varje tal med \\(i^2=-1\\).', 1,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U('a så att talet ligger på den imaginära axeln', TAL,
      '<p>Talet \\(z=(a-3)+4i\\), där \\(a\\) är ett reellt tal, ligger på den imaginära axeln i det komplexa talplanet.</p>'
      '<p>Bestäm \\(a\\).</p>',
      Num(3),
      [S('På den imaginära axeln är realdelen 0: \\(\\operatorname{Re} z=0\\)', M('a-3=0')),
       S('Lös ut \\(a\\)', M('a=3')),
       S('Kontroll', M('z=(3-3)+4i=4i'), P('Talet \\(4i\\) ligger på den imaginära axeln, fyra steg ovanför origo.'))],
      '\\(a=3\\).', 'Vilken realdel har alla tal på den imaginära axeln?', 2,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U('två lika komplexa tal', TAL,
      '<p>De komplexa talen \\(2x+6i\\) och \\(8+3yi\\) är lika. Talen \\(x\\) och \\(y\\) är reella.</p><p>Bestäm \\(x\\) och \\(y\\).</p>',
      Flera([Num(4), Num(2)], ['x', 'y']),
      [S('Två komplexa tal är lika när realdelarna är lika och imaginärdelarna är lika',
         M('\\text{Realdelar:}\\quad 2x=8'), M('\\text{Imaginärdelar:}\\quad 6=3y')),
       S('Lös de två ekvationerna', M('x=4,\\quad y=2')),
       S('Kontroll', M('2\\cdot4+6i=8+6i'), M('8+3\\cdot2\\,i=8+6i'))],
      '\\(x=4\\) och \\(y=2\\).', 'Jämför realdelarna för sig och imaginärdelarna för sig.', 2,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('är alla reella tal komplexa?', TAL,
      '<p>Ella säger: ”Alla reella tal är också komplexa tal.”</p><p>Har Ella rätt?</p>',
      Alt([('Ja. Ett reellt tal \\(a\\) kan skrivas \\(a+0i\\), ett komplext tal med imaginärdelen 0.', True,
            'De reella talen är de komplexa tal som ligger på den reella axeln.'),
           ('Nej. Ett komplext tal måste innehålla \\(i\\).', False, 'Imaginärdelen får vara 0. Till exempel är \\(5=5+0i\\).'),
           ('Ja, men bara de positiva reella talen.', False, 'Även \\(-3=-3+0i\\) är ett komplext tal.'),
           ('Nej. De komplexa talen är bara tal som \\(i\\), \\(2i\\) och \\(-7i\\).', False,
            'Tal som bara har imaginärdel kallas rent imaginära. De är en del av de komplexa talen, men inte alla.')]),
      [S(FORM, P('Både \\(a\\) och \\(b\\) får vara vilka reella tal som helst, också 0.')),
       S('Sätt \\(b=0\\)', M('a+0i=a'), P('Varje reellt tal \\(a\\) är alltså ett komplext tal med imaginärdelen 0. '
                                      'I talplanet ligger de reella talen på den reella axeln.'))],
      'Ja, Ella har rätt. Ett reellt tal \\(a\\) är det komplexa talet \\(a+0i\\).', 'Kan imaginärdelen i \\(a+bi\\) vara 0?', 1,
      None, raknare=False, formaga=('resonemang', 'begrepp')),
    U('potens av en produkt med i', POT,
      '<p>Förenkla \\((-3i)^3\\).</p>',
      Expr('27*i'),
      [S('Potens av en produkt: \\((ab)^n=a^nb^n\\)', M('(-3i)^3=(-3)^3\\cdot i^3=-27\\,i^3')),
       S('Tredje potensen av \\(i\\): \\(i^3=i^2\\cdot i=-i\\)', M('-27\\,i^3=-27\\cdot(-i)=27i'))],
      '\\((-3i)^3=27i\\).', 'Upphöj \\(-3\\) och \\(i\\) var för sig.', 2,
      None, raknare=False, formaga=('procedur',), kg=KG_I),
    U('i^15 som punkt i talplanet', POT,
      '<p>Vilken punkt i figuren motsvarar talet \\(i^{15}\\)?</p>{FIG}',
      Alt([('Punkten D', True, '\\(i^{15}=i^3=-i\\), som ligger en enhet under origo.'),
           ('Punkten B', False, 'B är \\(i=i^1\\). Exponenten 15 ger resten 3 vid division med 4, inte 1.'),
           ('Punkten C', False, 'C är \\(-1=i^2\\). Exponenten 15 ger resten 3 vid division med 4, inte 2.'),
           ('Punkten A', False, 'A är \\(1\\), som man får när exponenten är delbar med 4.')]),
      [S('Potenserna av \\(i\\) upprepas med perioden 4: \\(i^4=1\\)', M('15=4\\cdot3+3'),
         M('i^{15}=(i^4)^3\\cdot i^3=1\\cdot i^3')),
       S('Tredje potensen av \\(i\\) är \\(-i\\): \\(i^3=i^2\\cdot i=-i\\)', P('Talet \\(-i\\) ligger på den imaginära axeln, en enhet under origo. Det är punkten D.'))],
      'Punkten D, eftersom \\(i^{15}=-i\\).', 'Vilken rest får 15 vid division med 4?', 2,
      fig_enhet(), raknare=False, formaga=('procedur', 'begrepp')),
    U('i upphöjt till −1', POT,
      '<p>Förenkla \\(i^{-1}\\).</p>',
      Expr('-i'),
      [S('Negativ exponent: \\(a^{-1}=\\frac1a\\)', M('i^{-1}=\\frac1i')),
       S('Förläng med \\(i\\) så att nämnaren blir \\(i^2=-1\\)', M('\\frac1i=\\frac{i}{i\\cdot i}=\\frac{i}{i^2}=\\frac{i}{-1}=-i')),
       S('Kontroll: \\(i\\cdot i^{-1}\\) ska bli 1', M('i\\cdot(-i)=-i^2=-(-1)=1'))],
      '\\(i^{-1}=-i\\).', 'Skriv \\(i^{-1}\\) som ett bråk och förläng med \\(i\\).', 2,
      None, raknare=False, formaga=('procedur', 'begrepp'), kg=KG_I),
]
