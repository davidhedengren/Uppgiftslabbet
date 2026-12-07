"""Ma4, de Moivres formel. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade mest ”Beräkna \\((1+i)^8\\) med de Moivres formel”. Här: en potens i polär form, ett tal som läses av i
en figur, nästa potens när z, z² och z³ är utritade, en punkt i ett ritprogram som vrids och förstoras, i vilken
kvadrant en potens hamnar (flerval), ett vanligt fel med absolutbeloppet (flerval), vad som händer när
absolutbeloppet är mindre än 1 (flerval), \\(i^{50}\\), en potens med radianer och ett tal som bestäms ur sin kub.
"""
import cmath
import math

from .figurer import BLA, INK, ROD, text
from .hjalp import Alt, Flera, Grad, M, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402
from .ma4_komplexa_ortslinjer import plan, prick

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 5, ['2c'], 'de_moivre'
IDPREFIX = 4  # området ligger i kapitel 5 men har id:n 4.x
DM = 'Potenser av komplexa tal med de Moivres formel'
PLAN = 'Potenser i polär form och i talplanet'
DEMOIVRE = 'De Moivres formel: \\(\\big(r(\\cos v+i\\sin v)\\big)^n=r^n(\\cos nv+i\\sin nv)\\)'
KG_EX = 'Svara exakt på formen a + bi. Skriv sqrt(3) för √3.'
GRAD = math.pi / 180


def polar(r, v):
    return r * cmath.exp(1j * v * GRAD)


# ------------------------------------------------------------------ kontroller
nara(abs(polar(3, 25) ** 2 - polar(9, 50)), 0)
nara(abs((math.sqrt(2) * cmath.exp(1j * math.pi / 8)) ** 4 - 4j), 0)
nara(abs(1j ** 50 + 1), 0)
assert 180 < 5 * 50 < 270  # tredje kvadranten
nara(abs(polar(2, 40) ** 3 - (-4 + 4 * math.sqrt(3) * 1j)), 0)
nara(abs((2 * cmath.exp(1j * math.pi / 6)) ** 4 - (-8 + 8 * math.sqrt(3) * 1j)), 0)
Z = 1 + 1j
nara(abs(Z ** 2 - 2j), 0)
nara(abs(Z ** 3 - (-2 + 2j)), 0)
nara(abs(Z ** 4 + 4), 0)
nara(abs(polar(2, 20) ** 6 - (-32 + 32 * math.sqrt(3) * 1j)), 0)
nara(abs(polar(8, 120) - polar(2, 40) ** 3), 0)
assert [v for v in (40, 160, 280) if 0 < v < 90] == [40]
assert [abs(polar(0.9, 30) ** n) for n in (1, 10, 40)] == sorted([abs(polar(0.9, 30) ** n) for n in (1, 10, 40)], reverse=True)


# ------------------------------------------------------------------ figurer
def bage(X, Y, r, v0, v1, farg=ROD):
    pkt = ' '.join(f'{X(r * math.cos(t)):.1f},{Y(r * math.sin(t)):.1f}' for t in [v0 + (v1 - v0) * k / 30 for k in range(31)])
    return f'<polyline points="{pkt}" fill="none" stroke="{farg}" stroke-width="2"/>'


def strale(X, Y, x, y, farg=BLA, streck=None):
    d = f' stroke-dasharray="{streck}"' if streck else ''
    return f'<line x1="{X(0):.1f}" y1="{Y(0):.1f}" x2="{X(x):.1f}" y2="{Y(y):.1f}" stroke="{farg}" stroke-width="2.4"{d}/>'


def fig_polar():
    v = math.pi / 6
    x, y = 2 * math.cos(v), 2 * math.sin(v)

    def extra(X, Y):
        return (strale(X, Y, x, y) + bage(X, Y, 0.7, 0, v)
                + text(X(0.78), Y(0.1) - 2, 'π/6', 14, 'start', ROD, True)
                + text(X(x / 2) - 6, Y(y / 2) - 8, '2', 15, 'end', BLA, True)
                + prick(X, Y, x, y, 'z', 8, -8, BLA))
    return plan(-1, 3, -1, 2, extra, 'Talet z i det komplexa talplanet. Sträckan från origo till z har längden 2, och vinkeln '
                'från den positiva reella axeln till sträckan är π/6, markerad med en båge.',
                yt=[(1, 'i'), (2, '2i')], w=300)


def fig_potenser():
    def extra(X, Y):
        s = ''.join(strale(X, Y, a, b, '#9fb6d3', '5 4') for a, b in ((1, 1), (0, 2), (-2, 2)))
        return (s + prick(X, Y, 1, 1, 'z', 9, -6, BLA) + prick(X, Y, 0, 2, 'z²', 9, -8, BLA)
                + prick(X, Y, -2, 2, 'z³', -9, -8, BLA, 'end'))
    return plan(-3, 3, -1, 3, extra, 'Det komplexa talplanet med rutnät. Punkterna z = 1 + i, z² = 2i och z³ = −2 + 2i är '
                'markerade, och streckade sträckor går från origo till var och en.',
                yt=[(1, 'i'), (2, '2i'), (3, '3i')], w=320)


def fig_spiral():
    pkt = [(polar(1, 0), 'start', 0, 18, 'middle'), (polar(2, 20), '1 tryck', 10, 14, 'start'),
           (polar(4, 40), '2 tryck', 10, 4, 'start')]

    def extra(X, Y):
        s = ''
        for z, namn, dx, dy, a in pkt:
            s += strale(X, Y, z.real, z.imag, '#9fb6d3', '5 4') + prick(X, Y, z.real, z.imag, namn, dx, dy, BLA, a)
        return s
    return plan(-1, 5, -1, 4, extra, 'Det komplexa talplanet. Punkten ligger först i 1 på den reella axeln (start). Efter ett tryck '
                'ligger den på avståndet 2 från origo med vinkeln 20°, och efter två tryck på avståndet 4 med vinkeln 40°.',
                xt=[(-1, '−1'), (2, '2'), (3, '3'), (4, '4')], yt=[(1, 'i'), (2, '2i'), (3, '3i'), (4, '4i')], w=320)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('kvadrat i polär form', PLAN,
      '<p>Talet är \\(z=3(\\cos25^\\circ+i\\sin25^\\circ)\\).</p><p>Skriv \\(z^2\\) på formen \\(r(\\cos v+i\\sin v)\\).</p>',
      Flera([Num(9), Grad(50)], ['r', 'v']),
      [S(DEMOIVRE, P('Med \\(n=2\\) kvadreras absolutbeloppet och argumentet fördubblas.')),
       S('Sätt in \\(r=3\\), \\(v=25^\\circ\\) och \\(n=2\\)',
         M('z^2=3^2\\big(\\cos(2\\cdot25^\\circ)+i\\sin(2\\cdot25^\\circ)\\big)'), M('=9(\\cos50^\\circ+i\\sin50^\\circ)'))],
      '\\(z^2=9(\\cos50^\\circ+i\\sin50^\\circ)\\), alltså \\(r=9\\) och \\(v=50^\\circ\\).',
      'Vad händer med absolutbeloppet och med argumentet när talet kvadreras?', 1,
      None, raknare=False, formaga=('procedur',), kg='Ange v i grader.'),
    U('potens med radianer', DM,
      '<p>Beräkna \\(\\left(\\sqrt2\\left(\\cos\\frac\\pi8+i\\sin\\frac\\pi8\\right)\\right)^4\\) och skriv svaret på formen \\(a+bi\\).</p>',
      Expr('4*i'),
      [S(DEMOIVRE, M('\\left(\\sqrt2\\right)^4\\left(\\cos\\frac{4\\pi}8+i\\sin\\frac{4\\pi}8\\right)')),
       S('Förenkla absolutbeloppet och argumentet', M('\\left(\\sqrt2\\right)^4=\\left(\\left(\\sqrt2\\right)^2\\right)^2=2^2=4'), M('\\frac{4\\pi}8=\\frac\\pi2')),
       S('Skriv på formen \\(a+bi\\)', M('4\\left(\\cos\\frac\\pi2+i\\sin\\frac\\pi2\\right)=4(0+1\\cdot i)=4i'))],
      'Potensen är \\(4i\\).', 'Upphöj absolutbeloppet till 4 och multiplicera argumentet med 4.', 1,
      None, raknare=False, formaga=('procedur',), kg='Skriv i för den imaginära enheten.'),
    U('i upphöjt till 50', DM,
      '<p>Beräkna \\(i^{50}\\).</p>',
      Num(-1),
      [S('Skriv \\(i\\) i polär form', P('\\(i\\) ligger på avståndet 1 från origo, rakt upp på den imaginära axeln.'),
         M('i=1\\cdot\\left(\\cos\\frac\\pi2+i\\sin\\frac\\pi2\\right)')),
       S(DEMOIVRE, M('i^{50}=1^{50}\\left(\\cos\\frac{50\\pi}2+i\\sin\\frac{50\\pi}2\\right)'), M('=\\cos25\\pi+i\\sin25\\pi')),
       S('Dra bort hela varv, \\(2\\pi\\) åt gången', M('25\\pi=12\\cdot2\\pi+\\pi'), M('\\cos\\pi+i\\sin\\pi=-1+0\\cdot i=-1')),
       S('Kontroll med \\(i^4=1\\)', M('i^{50}=\\left(i^4\\right)^{12}\\cdot i^2=1\\cdot(-1)=-1'))],
      '\\(i^{50}=-1\\).', 'Skriv \\(i\\) i polär form. Vilket argument har \\(i\\)?', 2,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('kvadranten för en potens', PLAN,
      '<p>I vilken kvadrant i det komplexa talplanet ligger \\((\\cos50^\\circ+i\\sin50^\\circ)^5\\)?</p>',
      Alt([('Första kvadranten', False, 'Talet \\(\\cos50^\\circ+i\\sin50^\\circ\\) ligger i första kvadranten, men potensen har argumentet \\(5\\cdot50^\\circ=250^\\circ\\).'),
           ('Andra kvadranten', False, 'Andra kvadranten har argument mellan \\(90^\\circ\\) och \\(180^\\circ\\), men \\(250^\\circ\\) är större än \\(180^\\circ\\).'),
           ('Tredje kvadranten', True, 'Argumentet \\(250^\\circ\\) ligger mellan \\(180^\\circ\\) och \\(270^\\circ\\).'),
           ('Fjärde kvadranten', False, 'Fjärde kvadranten har argument mellan \\(270^\\circ\\) och \\(360^\\circ\\), men \\(250^\\circ\\) är mindre än \\(270^\\circ\\).')]),
      [S(DEMOIVRE, M('(\\cos50^\\circ+i\\sin50^\\circ)^5=\\cos250^\\circ+i\\sin250^\\circ'),
         P('Absolutbeloppet är \\(1^5=1\\), så bara argumentet ändras.')),
       S('Placera argumentet \\(250^\\circ\\)', M('180^\\circ&lt;250^\\circ&lt;270^\\circ'),
         P('Talet ligger i tredje kvadranten. Där är både realdelen och imaginärdelen negativa.'))],
      'Potensen ligger i tredje kvadranten.', 'Vilket argument får potensen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('fel med absolutbeloppet', DM,
      '<p>Lisa beräknar \\(\\big(2(\\cos40^\\circ+i\\sin40^\\circ)\\big)^3\\) och får \\(6(\\cos120^\\circ+i\\sin120^\\circ)\\).</p>'
      '<p>Vad har hon gjort fel?</p>',
      Alt([('Hon har multiplicerat absolutbeloppet med 3 i stället för att upphöja det till 3.', True,
            'Absolutbeloppet ska upphöjas: \\(2^3=8\\), inte \\(2\\cdot3=6\\).'),
           ('Argumentet ska upphöjas till 3 i stället för att multipliceras med 3.', False,
            'Argumentet multipliceras med exponenten. \\(3\\cdot40^\\circ=120^\\circ\\) är rätt.'),
           ('Argumentet ska vara \\(40^\\circ+3=43^\\circ\\).', False,
            'Exponenten läggs inte till argumentet. Den multipliceras med argumentet.'),
           ('Inget, svaret är rätt.', False, 'Absolutbeloppet blir \\(2^3=8\\), så svaret ska börja med 8.')]),
      [S(DEMOIVRE, P('Absolutbeloppet upphöjs till \\(n\\) och argumentet multipliceras med \\(n\\).')),
       S('Räkna rätt med \\(r=2\\), \\(v=40^\\circ\\) och \\(n=3\\)', M('2^3\\big(\\cos(3\\cdot40^\\circ)+i\\sin(3\\cdot40^\\circ)\\big)'), M('=8(\\cos120^\\circ+i\\sin120^\\circ)')),
       S('Jämför med Lisas svar', P('Argumentet \\(120^\\circ\\) stämmer, men Lisa har räknat \\(2\\cdot3=6\\) i stället för \\(2^3=8\\).'))],
      'Lisa har multiplicerat absolutbeloppet med 3. Rätt svar är \\(8(\\cos120^\\circ+i\\sin120^\\circ)\\).',
      'Vad ska hända med talet 2 när hela talet upphöjs till 3?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('potens av ett tal i en figur', PLAN,
      '<p>Figuren visar talet \\(z\\) i det komplexa talplanet.</p>{FIG}<p>Beräkna \\(z^4\\) och skriv svaret på formen \\(a+bi\\).</p>',
      Expr('-8+8*sqrt(3)*i'),
      [S('Läs av i figuren', P('Avståndet till origo är 2 och vinkeln mot den positiva reella axeln är \\(\\frac\\pi6\\).'),
         M('z=2\\left(\\cos\\frac\\pi6+i\\sin\\frac\\pi6\\right)')),
       S(DEMOIVRE, M('z^4=2^4\\left(\\cos\\frac{4\\pi}6+i\\sin\\frac{4\\pi}6\\right)'), M('=16\\left(\\cos\\frac{2\\pi}3+i\\sin\\frac{2\\pi}3\\right)')),
       S('Exakta värden för \\(\\frac{2\\pi}3\\)', M('\\cos\\frac{2\\pi}3=-\\frac12,\\qquad \\sin\\frac{2\\pi}3=\\frac{\\sqrt3}2')),
       S('Multiplicera in 16', M('z^4=16\\left(-\\frac12+\\frac{\\sqrt3}2\\,i\\right)=-8+8\\sqrt3\\,i'),
         P('Kontroll: argumentet \\(\\frac{2\\pi}3\\) ligger i andra kvadranten, där realdelen är negativ och imaginärdelen positiv.'))],
      '\\(z^4=-8+8\\sqrt3\\,i\\).', 'Skriv först \\(z\\) i polär form med hjälp av figuren.', 2,
      fig_polar(), raknare=False, formaga=('procedur', 'begrepp'), kg=KG_EX),
    U('nästa potens i figuren', PLAN,
      '<p>Figuren visar talen \\(z\\), \\(z^2\\) och \\(z^3\\) i det komplexa talplanet.</p>{FIG}'
      '<p>Var ligger \\(z^4\\)? Skriv svaret på formen \\(a+bi\\).</p>',
      Expr('-4'),
      [S('Läs av \\(z\\) och skriv det i polär form', M('z=1+i,\\qquad |z|=\\sqrt{1^2+1^2}=\\sqrt2'), M('\\arg z=45^\\circ')),
       S(DEMOIVRE, M('z^4=\\left(\\sqrt2\\right)^4\\big(\\cos(4\\cdot45^\\circ)+i\\sin(4\\cdot45^\\circ)\\big)'), M('=4(\\cos180^\\circ+i\\sin180^\\circ)')),
       S('Skriv på formen \\(a+bi\\)', M('z^4=4(-1+0\\cdot i)=-4')),
       S('Kontroll med figuren', P('Varje ny potens vrids \\(45^\\circ\\) moturs och blir \\(\\sqrt2\\) gånger längre. \\(z^3\\) har '
                                  'argumentet \\(135^\\circ\\) och längden \\(2\\sqrt2\\), så \\(z^4\\) får argumentet \\(180^\\circ\\) och längden 4.'))],
      '\\(z^4=-4\\).', 'Vilket absolutbelopp och argument har \\(z\\)?', 2,
      fig_potenser(), raknare=False, formaga=('begrepp', 'procedur'), kg='Skriv i för den imaginära enheten.'),
    U('punkt i ett ritprogram', DM,
      '<p>I ett ritprogram ligger en punkt först i talet 1. Varje gång Nora trycker på en knapp multipliceras punktens läge '
      'med \\(w=2(\\cos20^\\circ+i\\sin20^\\circ)\\). Figuren visar punkten efter ett och två tryck.</p>{FIG}'
      '<p>Var ligger punkten efter sex tryck? Skriv svaret på formen \\(a+bi\\).</p>',
      Expr('-32+32*sqrt(3)*i'),
      [S('Läget efter sex tryck', P('Startläget 1 multipliceras med \\(w\\) sex gånger.'), M('1\\cdot w^6=w^6')),
       S(DEMOIVRE, M('w^6=2^6\\big(\\cos(6\\cdot20^\\circ)+i\\sin(6\\cdot20^\\circ)\\big)'), M('=64(\\cos120^\\circ+i\\sin120^\\circ)')),
       S('Exakta värden för \\(120^\\circ\\)', M('\\cos120^\\circ=-\\frac12,\\qquad \\sin120^\\circ=\\frac{\\sqrt3}2')),
       S('Multiplicera in 64', M('w^6=64\\left(-\\frac12+\\frac{\\sqrt3}2\\,i\\right)=-32+32\\sqrt3\\,i'))],
      'Efter sex tryck ligger punkten i \\(-32+32\\sqrt3\\,i\\).',
      'Varje tryck dubblar avståndet till origo och vrider punkten \\(20^\\circ\\). Vilken potens av \\(w\\) söks?', 2,
      fig_spiral(), raknare=False, formaga=('modellering', 'procedur'), kg=KG_EX),
    U('talet bestäms ur sin kub', DM,
      '<p>Talet \\(z\\) har ett argument mellan \\(0^\\circ\\) och \\(90^\\circ\\), och</p>'
      '<p>\\[z^3=8(\\cos120^\\circ+i\\sin120^\\circ).\\]</p><p>Bestäm \\(|z|\\) och \\(\\arg z\\).</p>',
      Flera([Num(2), Grad(40)], ['|z|', 'arg z']),
      [S('Ansätt \\(z=r(\\cos v+i\\sin v)\\) och använd ' + DEMOIVRE[0].lower() + DEMOIVRE[1:], M('z^3=r^3(\\cos3v+i\\sin3v)')),
       S('Jämför absolutbeloppen', M('r^3=8\\ \\Rightarrow\\ r=2')),
       S('Jämför argumenten, som får skilja sig med hela varv', M('3v=120^\\circ+n\\cdot360^\\circ'),
         M('v=40^\\circ+n\\cdot120^\\circ')),
       S('Välj argumentet mellan \\(0^\\circ\\) och \\(90^\\circ\\)', P('\\(n=0\\) ger \\(40^\\circ\\), \\(n=1\\) ger \\(160^\\circ\\) och \\(n=2\\) ger \\(280^\\circ\\). Bara \\(40^\\circ\\) ligger i intervallet.')),
       S('Kontroll', M('\\big(2(\\cos40^\\circ+i\\sin40^\\circ)\\big)^3'), M('=2^3(\\cos120^\\circ+i\\sin120^\\circ)'), M('=8(\\cos120^\\circ+i\\sin120^\\circ)'))],
      '\\(|z|=2\\) och \\(\\arg z=40^\\circ\\).', 'Vilket tal upphöjt till 3 ger 8? Vilken vinkel gånger 3 ger \\(120^\\circ\\)?', 2,
      None, raknare=False, formaga=('procedur', 'begrepp'), kg='Ange argumentet i grader.'),
    U('absolutbelopp mindre än 1', PLAN,
      '<p>Talet är \\(z=0{,}9(\\cos30^\\circ+i\\sin30^\\circ)\\).</p>'
      '<p>Hur ligger punkterna \\(z, z^2, z^3, \\ldots\\) i det komplexa talplanet när exponenten växer?</p>',
      Alt([('De går runt origo och kommer allt närmare origo.', True,
            'Varje ny potens vrids \\(30^\\circ\\) och har absolutbeloppet \\(0{,}9^n\\), som minskar mot 0.'),
           ('De ligger på en cirkel med radien 0,9.', False,
            'Absolutbeloppet för \\(z^n\\) är \\(0{,}9^n\\), inte 0,9. Det minskar för varje potens.'),
           ('De går runt origo och kommer allt längre från origo.', False,
            'Ett tal mindre än 1 blir mindre när det upphöjs, till exempel \\(0{,}9^2=0{,}81\\).'),
           ('De ligger på en rät linje genom origo.', False,
            'Argumentet ökar med \\(30^\\circ\\) för varje potens, så punkterna hamnar åt olika håll från origo.')]),
      [S(DEMOIVRE, M('z^n=0{,}9^n(\\cos(n\\cdot30^\\circ)+i\\sin(n\\cdot30^\\circ))')),
       S('Argumentet ökar med \\(30^\\circ\\) per potens', P('Punkterna vrids moturs runt origo, ett varv på 12 potenser.')),
       S('Absolutbeloppet \\(0{,}9^n\\) minskar', M('0{,}9^1=0{,}9,\\quad 0{,}9^2=0{,}81,\\quad 0{,}9^{10}\\approx0{,}35'),
         P('Punkterna bildar en spiral in mot origo.'))],
      'Punkterna går runt origo i en spiral och kommer allt närmare origo.',
      'Vad händer med \\(0{,}9^n\\) när \\(n\\) växer?', 1,
      None, raknare=True, formaga=('begrepp',)),
]
