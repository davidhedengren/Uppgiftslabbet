"""Ma4, komplexa tal som vektorer. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade redan figurer med avstånd, mittpunkter, parallellogram och multiplikation med i. Här: vad multiplikation
med −1 gör (flerval), en vridning 90° medurs (figur), en segelbåt som ska kompensera för strömmen, vilka tal som har
samma avstånd till origo som 3 + 4i (flerval), skillnaden z − w i en figur, punkten halvvägs till z, det fjärde hörnet
i en kvadrat med ett hörn i origo (figur), en spelpjäs vars drag står i en tabell, tal med realdelen 3 och
absolutbeloppet 5 och vilket tal som pekar åt samma håll som 2 + i (flerval).
"""
from .figurer import BLA, INK, ROD, linje
from .fy2_langdkontraktion import pil
from .hjalp import Alt, M, Mangd, P, S, U
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402
from .ma4_komplexa_ortslinjer import plan, prick

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 5, ['2c'], 'komplexa_vektorer'
IDPREFIX = 4  # området ligger i kapitel 5 men har id:n 4.x
PV = 'Komplexa tal som punkter och vektorer'
RV = 'Räkna med komplexa tal som vektorer'
ABS = 'Absolutbelopp: \\(|a+bi|=\\sqrt{a^2+b^2}\\)'
ADD = 'Addition av vektorer: \\((a+bi)+(c+di)=(a+c)+(b+d)i\\)'
KG = 'Skriv svaret på formen a + bi.'

# ------------------------------------------------------------------ kontroller
assert -1 * (2 + 3j) == -2 - 3j
assert -1j * (3 + 1j) == 1 - 3j
assert (5 + 2j) - (2 - 1j) == 3 + 3j
assert [abs(z) == 5 for z in (5j, -4 + 3j, 1 + 7j, 3 + 3j)] == [True, True, False, False]
assert (4 + 1j) - (1 + 3j) == 3 - 2j
assert (2 + 4j) / 2 == 1 + 2j
Z = 3 + 1j
assert Z + 1j * Z == 2 + 4j and abs(Z) == abs(1j * Z)
DRAG = [3 + 2j, -1 + 4j, -2 - 3j]
assert (1 + 1j) + sum(DRAG) == 1 + 4j
assert [z for z in (3 + 4j, 3 - 4j) if z.real == 3 and abs(z) == 5] == [3 + 4j, 3 - 4j]
assert [(z / (2 + 1j)).imag == 0 and (z / (2 + 1j)).real > 0 for z in (4 + 2j, -2 - 1j, 1 + 2j, 2 + 2j)] == [True, False, False, False]


# ------------------------------------------------------------------ figurer
def vektor(X, Y, a, b, farg=BLA):
    return pil((X(0), Y(0)), (X(a), Y(b)), farg, 2.6)


def fig_vrid():
    return plan(-2, 5, -4, 3, lambda X, Y: vektor(X, Y, 3, 1) + prick(X, Y, 3, 1, 'z', 8, -8, BLA),
                'Det komplexa talplanet med rutnät. En blå pil går från origo till talet z = 3 + i.', w=300)


def fig_skillnad():
    def extra(X, Y):
        return (vektor(X, Y, 4, 1) + vektor(X, Y, 1, 3, ROD)
                + prick(X, Y, 4, 1, 'z', 8, -8, BLA) + prick(X, Y, 1, 3, 'w', 8, -8, ROD))
    return plan(-1, 5, -1, 4, extra, 'Det komplexa talplanet med rutnät. En blå pil går från origo till z = 4 + i och en röd pil '
                'från origo till w = 1 + 3i.', w=320)


def fig_kvadrat():
    def extra(X, Y):
        return (linje((X(0), Y(0)), (X(3), Y(1)), BLA, 3) + linje((X(0), Y(0)), (X(-1), Y(3)), BLA, 3)
                + prick(X, Y, 0, 0, '', 0, 0, INK) + prick(X, Y, 3, 1, 'z', 8, 14, BLA)
                + prick(X, Y, -1, 3, 'iz', -8, -6, BLA, 'end'))
    return plan(-3, 4, -1, 5, extra, 'Det komplexa talplanet med rutnät. Två sidor av en kvadrat är ritade: från origo till z = 3 + i '
                'och från origo till iz = −1 + 3i. Det fjärde hörnet är inte utritat.',
                yt=[(-1, '−i'), (3, '3i'), (4, '4i'), (5, '5i')], w=300)


TAB = ('<table class="data" style="width:100%;max-width:260px;text-align:center"><thead><tr><th scope="col">Drag</th>'
       '<th scope="col">Förflyttning</th></tr></thead><tbody>'
       + ''.join(f'<tr><td>{n}</td><td>\\({z}\\)</td></tr>' for n, z in ((1, '3+2i'), (2, '-1+4i'), (3, '-2-3i')))
       + '</tbody></table>')

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('multiplikation med −1 i talplanet', PV,
      '<p>Vad händer med en punkt i det komplexa talplanet när talet multipliceras med \\(-1\\)?</p>',
      Alt([('Punkten vrids \\(180^\\circ\\) kring origo.', True,
            '\\(-(a+bi)=-a-bi\\). Både realdelen och imaginärdelen byter tecken, och pilen pekar åt motsatt håll.'),
           ('Punkten speglas i den reella axeln.', False,
            'Spegling i den reella axeln ger \\(a-bi\\). Där byter bara imaginärdelen tecken.'),
           ('Punkten speglas i den imaginära axeln.', False,
            'Spegling i den imaginära axeln ger \\(-a+bi\\). Där byter bara realdelen tecken.'),
           ('Punkten flyttas ett steg åt vänster.', False,
            'Ett steg åt vänster är att addera \\(-1\\), inte att multiplicera med \\(-1\\).')]),
      [S('Multiplicera ett allmänt tal med \\(-1\\)', M('-1\\cdot(a+bi)=-a-bi')),
       S('Tolka i talplanet', P('Punkten \\((a,\\ b)\\) hamnar i \\((-a,\\ -b)\\), lika långt från origo men på motsatt sida.'),
         P('Det är en vridning \\(180^\\circ\\) kring origo. Till exempel blir \\(2+3i\\) talet \\(-2-3i\\).'))],
      'Multiplikation med \\(-1\\) vrider punkten \\(180^\\circ\\) kring origo.', 'Vad händer med realdelen och imaginärdelen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('vridning 90° medurs', RV,
      '<p>Figuren visar talet \\(z=3+i\\).</p>{FIG}<p>Pilen till \\(z\\) vrids \\(90^\\circ\\) medurs kring origo. Vilket tal pekar den på då?</p>',
      Expr('1-3i'),
      [S('Vridning \\(90^\\circ\\) moturs är multiplikation med \\(i\\), och medurs är multiplikation med \\(-i\\)',
         M('w=-i\\cdot z=-i(3+i)')),
       S('Multiplicera in och använd \\(i^2=-1\\)', M('-i(3+i)=-3i-i^2=-3i+1=1-3i')),
       S('Kontroll', P('\\(z\\) ligger i första kvadranten, och efter en kvarts varv medurs hamnar pilen i fjärde kvadranten. '
                       'Längden är densamma: \\(|1-3i|=\\sqrt{10}=|3+i|\\).'))],
      'Pilen pekar på \\(1-3i\\).', 'Vilket tal multiplicerar man med för att vrida \\(90^\\circ\\) moturs? Och medurs?', 2,
      fig_vrid(), raknare=False, formaga=('begrepp', 'procedur'), kg=KG),
    U('segelbåt i ström', RV,
      '<p>Lova seglar från hamnen, som ligger i origo, till en ö som ligger i \\(5+2i\\) (enhet: km). Under turen flyttar strömmen '
      'båten \\(2-i\\).</p><p>Vilken förflyttning måste båten göra själv för att komma till ön?</p>',
      Expr('3+3i'),
      [S(ADD, P('Båtens egen förflyttning \\(z\\) och strömmens förflyttning läggs efter varandra och ska sluta i ön.'),
         M('z+(2-i)=5+2i')),
       S('Lös ut \\(z\\)', M('z=(5+2i)-(2-i)=3+3i')),
       S('Kontroll', M('(3+3i)+(2-i)=5+2i'))],
      'Båten måste själv förflytta sig \\(3+3i\\) km.', 'Båtens förflyttning plus strömmens förflyttning ska ge ön.', 1,
      None, raknare=False, formaga=('modellering', 'procedur'), kg=KG),
    U('samma avstånd till origo som 3 + 4i', PV,
      '<p>Vilka av talen ligger lika långt från origo som \\(3+4i\\)?</p>',
      Alt([('\\(5i\\)', True, '\\(|5i|=5\\), samma som \\(|3+4i|=5\\).'),
           ('\\(-4+3i\\)', True, '\\(|-4+3i|=\\sqrt{16+9}=5\\).'),
           ('\\(1+7i\\)', False, '\\(|1+7i|=\\sqrt{1+49}=\\sqrt{50}\\approx7{,}1\\). Summan \\(1+7=3+4\\) säger inget om avståndet.'),
           ('\\(3+3i\\)', False, '\\(|3+3i|=\\sqrt{18}\\approx4{,}2\\).')]),
      [S(ABS, M('|3+4i|=\\sqrt{3^2+4^2}=\\sqrt{25}=5')),
       S('Beräkna absolutbeloppet för varje alternativ', M('|5i|=5,\\qquad |-4+3i|=\\sqrt{16+9}=5'),
         M('|1+7i|=\\sqrt{50},\\qquad |3+3i|=\\sqrt{18}')),
       S('Slutsats', P('\\(5i\\) och \\(-4+3i\\) ligger på cirkeln med radien 5 kring origo, precis som \\(3+4i\\).'))],
      '\\(5i\\) och \\(-4+3i\\).', 'Avståndet till origo är absolutbeloppet.', 1,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U('skillnaden z − w i en figur', RV,
      '<p>Figuren visar talen \\(z\\) och \\(w\\) som pilar i det komplexa talplanet.</p>{FIG}<p>Bestäm \\(z-w\\).</p>',
      Expr('3-2i'),
      [S('Läs av talen i figuren', M('z=4+i,\\qquad w=1+3i')),
       S('Subtraktion av vektorer: \\((a+bi)-(c+di)=(a-c)+(b-d)i\\)', M('z-w=(4-1)+(1-3)i=3-2i')),
       S('Tolkning', P('\\(z-w\\) är pilen från spetsen av \\(w\\) till spetsen av \\(z\\): 3 steg åt höger och 2 steg nedåt.'))],
      '\\(z-w=3-2i\\).', 'Läs av \\(z\\) och \\(w\\). Subtrahera realdelarna för sig och imaginärdelarna för sig.', 2,
      fig_skillnad(), raknare=False, formaga=('procedur', 'begrepp'), kg=KG),
    U('halvvägs till z', RV,
      '<p>Talet är \\(z=2+4i\\).</p><p>Vilket tal ligger mitt på sträckan från origo till \\(z\\)?</p>',
      Expr('1+2i'),
      [S('Halva vektorn: multiplicera med \\(\\frac12\\)', P('En pil som är hälften så lång och pekar åt samma håll är \\(\\frac12z\\).')),
       S('Beräkna', M('\\frac12(2+4i)=1+2i')),
       S('Kontroll', M('|1+2i|=\\sqrt5,\\qquad |2+4i|=\\sqrt{20}=2\\sqrt5'))],
      'Mittpunkten är \\(1+2i\\).', 'Vad blir pilen om den görs hälften så lång?', 1,
      None, raknare=False, formaga=('begrepp',), kg=KG),
    U('fjärde hörnet i en kvadrat', RV,
      '<p>En kvadrat har ett hörn i origo och två hörn i \\(z=3+i\\) och \\(iz\\).</p>{FIG}<p>Bestäm det fjärde hörnet.</p>',
      Expr('2+4i'),
      [S('Bestäm \\(iz\\), som är \\(z\\) vridet \\(90^\\circ\\) moturs', M('iz=i(3+i)=3i+i^2=-1+3i')),
       S(ADD, P('Det fjärde hörnet nås genom att gå längs \\(z\\) och sedan längs \\(iz\\).'), M('z+iz=(3+i)+(-1+3i)=2+4i')),
       S('Kontroll', P('Sidorna \\(z\\) och \\(iz\\) är lika långa, \\(\\sqrt{10}\\), och vinkelräta, så figuren är en kvadrat.'))],
      'Det fjärde hörnet är \\(2+4i\\).', 'Lägg pilarna till \\(z\\) och \\(iz\\) efter varandra.', 2,
      fig_kvadrat(), raknare=False, formaga=('procedur', 'begrepp'), kg=KG),
    U('spelpjäsens drag i en tabell', RV,
      '<p>En spelpjäs står i \\(1+i\\) i det komplexa talplanet. Tabellen visar hur den flyttas i tre drag.</p>' + TAB
      + '<p>Var står pjäsen efter de tre dragen?</p>',
      Expr('1+4i'),
      [S(ADD, P('Förflyttningarna läggs till startpunkten, en i taget eller alla på en gång.')),
       S('Summera dragen', M('(3+2i)+(-1+4i)+(-2-3i)'), M('=(3-1-2)+(2+4-3)i=0+3i=3i')),
       S('Lägg till startpunkten', M('(1+i)+3i=1+4i'))],
      'Pjäsen står i \\(1+4i\\).', 'Addera alla realdelar för sig och alla imaginärdelar för sig.', 1,
      None, raknare=False, formaga=('procedur', 'modellering'), kg=KG),
    U('realdel 3 och absolutbelopp 5', PV,
      '<p>Talet \\(z\\) har realdelen 3 och ligger på avståndet 5 från origo.</p><p>Vilka tal kan \\(z\\) vara?</p>',
      Mangd([Expr('3+4i'), Expr('3-4i')], ['z', 'z']),
      [S('Skriv \\(z=3+bi\\)', P('Realdelen är 3, och imaginärdelen \\(b\\) söks.')),
       S(ABS, M('\\sqrt{3^2+b^2}=5')),
       S('Kvadrera och lös ut \\(b\\)', M('9+b^2=25'), M('b^2=16\\ \\Rightarrow\\ b=\\pm4')),
       S('Tolkning', P('Den lodräta linjen \\(\\text{Re}\\,z=3\\) skär cirkeln med radien 5 i två punkter, en ovanför och en under den reella axeln.'))],
      '\\(z=3+4i\\) eller \\(z=3-4i\\).', 'Skriv \\(z=3+bi\\) och ställ upp absolutbeloppet.', 2,
      None, raknare=False, formaga=('procedur', 'begrepp'), kg=KG),
    U('pekar åt samma håll som 2 + i', PV,
      '<p>Vilket tal har en pil som pekar åt samma håll som pilen till \\(2+i\\)?</p>',
      Alt([('\\(4+2i\\)', True, '\\(4+2i=2(2+i)\\). Pilen är dubbelt så lång och pekar åt samma håll.'),
           ('\\(-2-i\\)', False, '\\(-2-i=-(2+i)\\). Pilen pekar åt motsatt håll.'),
           ('\\(1+2i\\)', False, 'Realdel och imaginärdel har bytt plats, så pilen lutar brantare.'),
           ('\\(2+2i\\)', False, '\\(2+2i\\) är inte ett positivt tal gånger \\(2+i\\). Pilen lutar brantare.')]),
      [S('Samma riktning: ett positivt reellt tal gånger \\(2+i\\)', M('t(2+i)=2t+ti,\\qquad t&gt;0'),
         P('Imaginärdelen ska alltså vara hälften av realdelen, och båda ska vara positiva.')),
       S('Pröva alternativen', M('4+2i=2(2+i)'), P('För \\(-2-i\\) är \\(t=-1\\), och för \\(1+2i\\) och \\(2+2i\\) finns inget \\(t\\).'))],
      '\\(4+2i\\) pekar åt samma håll som \\(2+i\\).', 'Vilka tal får man när \\(2+i\\) multipliceras med ett positivt tal?', 1,
      None, raknare=False, formaga=('begrepp',)),
]
