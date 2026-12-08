"""Fy1, De fyra fundamentala krafterna (fyra_krafterna), andra omgången. Tio uppgifter, fem på nivå 1 och fem på nivå 2
(2026-12-07). Första omgången är `fy1_fyra_krafterna.py` (9.755–9.764).

Området hade 27 kort på nivå 1–2, nästan alla flerval av typen ”Vilken kraft ligger bakom …?”. Här finns nya sammanhang
(geckon på fönstret, jorden och månen med Newtons tredje lag, kol-14-datering, astronauterna i ISS),
en atom med två pilar, ett udda-fall-ut-kort, gravitationen mellan två personer räknad med Newtons gravitationslag och
frågor om vilka krafter som kan stöta bort och vilka partiklar som påverkas av den starka kraften.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'fyra_krafterna'
VARDESIFFROR = 2
FAM = 'De fyra fundamentala krafterna'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
ORANGE = '#d9822b'
GRAV = 'Newtons gravitationslag: \\(F=G\\cdot\\dfrac{m_1m_2}{r^2}\\)'


def pil(p, q, farg=INK, w=2.2, spets=9):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def dubbelpil(p, q, farg=INK, w=2, spets=8):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    return pil((mx, my), q, farg, w, spets) + pil((mx, my), p, farg, w, spets)


def siffra(x, y, s):
    return (f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
            + text(x, y + 5, s, 13, fill=INK, bold=True))


# ------------------------------------------------------------------ figurer
def fig_gecko():
    ut = (f'<rect x="150" y="14" width="200" height="212" fill="#e8f2fb" stroke="{GRA}" stroke-width="2"/>'
          + linje((250, 14), (250, 226), GRA, 2) + linje((150, 120), (350, 120), GRA, 2)
          + text(360, 40, 'glasruta', 12, 'start', GRA, True))
    # geckon klättrar uppåt på glaset
    g = '#5f9e4a'
    ut += (f'<ellipse cx="200" cy="120" rx="16" ry="44" fill="{g}" stroke="{INK}" stroke-width="1.4"/>'
           + f'<ellipse cx="200" cy="66" rx="12" ry="15" fill="{g}" stroke="{INK}" stroke-width="1.4"/>'
           + f'<circle cx="194" cy="62" r="2.4" fill="{INK}"/><circle cx="206" cy="62" r="2.4" fill="{INK}"/>'
           + f'<path d="M200 162 Q 206 200 186 214 Q 176 220 182 208" fill="none" stroke="{g}" stroke-width="7" stroke-linecap="round"/>')
    for sx, y0, y1 in ((-1, 92, 78), (1, 92, 78), (-1, 146, 160), (1, 146, 160)):
        x0 = 200 + sx * 13
        x1 = 200 + sx * 36
        ut += linje((x0, y0), (x1, y1), g, 6)
        for d in (-6, 0, 6):
            ut += f'<circle cx="{x1 + sx * 5:.1f}" cy="{y1 + d:.1f}" r="3.2" fill="{g}" stroke="{INK}" stroke-width="1"/>'
    ut += (linje((246, 162), (300, 186), GRA, 1) + text(304, 190, 'tårna', 12, 'start', GRA, True))
    return svg(420, 240, 'En gecko klättrar uppför en lodrät glasruta. Den håller sig fast med tårna.', ut)


def fig_atom():
    cx, cy = 292, 120
    ut = f'<circle cx="{cx}" cy="{cy}" r="88" fill="none" stroke="{GRA}" stroke-width="1.4" stroke-dasharray="5 4"/>'
    for dx, dy, f in ((-6, -6, ROD), (6, 6, ROD), (6, -6, '#9aa5b1'), (-6, 6, '#9aa5b1')):
        ut += f'<circle cx="{cx + dx}" cy="{cy + dy}" r="6" fill="{f}" stroke="{INK}" stroke-width="1"/>'
    # förstoring av kärnan
    ut += (f'<circle cx="{cx}" cy="{cy}" r="17" fill="none" stroke="{GRA}" stroke-width="1"/>'
           + linje((cx - 12, cy - 12), (110, 52), GRA, 1, '3 3') + linje((cx - 12, cy + 12), (110, 188), GRA, 1, '3 3')
           + f'<circle cx="110" cy="120" r="68" fill="#fbfcfe" stroke="{GRA}" stroke-width="1.4"/>'
           + text(110, 210, 'kärnan förstorad', 11, 'middle', GRA, True)
           + f'<circle cx="70" cy="120" r="17" fill="{ROD}" stroke="{INK}" stroke-width="1.4"/>'
           + f'<circle cx="150" cy="120" r="17" fill="#9aa5b1" stroke="{INK}" stroke-width="1.4"/>'
           + dubbelpil((89, 120), (131, 120), INK, 1.8, 8) + siffra(110, 94, '1'))
    ex, ey = 350, 58
    ut += (f'<circle cx="{ex}" cy="{ey}" r="7" fill="{BLA}" stroke="{INK}" stroke-width="1.2"/>'
           + text(361, 46, 'elektron', 12, 'start', BLA, True)
           + pil((ex - 5, ey + 5), (cx + 15, cy - 12), INK, 1.8, 8) + siffra(338, 100, '2')
           + f'<circle cx="34" cy="232" r="6" fill="{ROD}" stroke="{INK}" stroke-width="1"/>' + text(46, 237, 'proton', 12, 'start', INK)
           + f'<circle cx="114" cy="232" r="6" fill="#9aa5b1" stroke="{INK}" stroke-width="1"/>' + text(126, 237, 'neutron', 12, 'start', INK)
           + text(406, 237, 'inte skalenlig', 11, 'end', GRA))
    return svg(420, 250, 'En heliumatom, inte skalenlig. Till vänster är kärnan förstorad, och pil 1 visar kraften mellan en proton '
               'och en neutron i kärnan. Pil 2 visar kraften från kärnan på elektronen.', ut)


def fig_jord_mane():
    ut = (f'<circle cx="90" cy="120" r="56" fill="#6fa8dc" stroke="{INK}" stroke-width="1.6"/>'
          + f'<path d="M62 92 q18 -10 30 4 q6 16 -12 22 q-14 4 -18 -12 Z" fill="#7cb342"/>'
          + text(90, 198, 'jorden', 13, fill=INK, bold=True)
          + f'<circle cx="350" cy="120" r="16" fill="#cfd4da" stroke="{INK}" stroke-width="1.4"/>'
          + text(350, 160, 'månen', 13, fill=INK, bold=True)
          + pil((334, 120), (262, 120), ROD, 2.6, 11) + text(298, 108, '2,0 · 10²⁰ N', 13, 'middle', ROD, True)
          + linje((146, 120), (334, 120), GRA, 1, '4 5'))
    return svg(420, 215, 'Jorden drar i månen med kraften 2,0 gånger 10 upphöjt till 20 newton. Figuren är inte skalenlig.', ut)


def person(x, farg):
    return (f'<circle cx="{x}" cy="58" r="13" fill="#fff" stroke="{farg}" stroke-width="2.4"/>'
            + linje((x, 71), (x, 132), farg, 3) + linje((x, 88), (x - 22, 112), farg, 3) + linje((x, 88), (x + 22, 112), farg, 3)
            + linje((x, 132), (x - 16, 176), farg, 3) + linje((x, 132), (x + 16, 176), farg, 3))


def fig_personer():
    ut = (person(130, BLA) + person(290, ROD) + linje((60, 178), (360, 178), GRA, 1.6)
          + text(130, 24, '70 kg', 14, 'middle', BLA, True) + text(290, 24, '60 kg', 14, 'middle', ROD, True)
          + linje((130, 192), (130, 212), GRA, 1) + linje((290, 192), (290, 212), GRA, 1)
          + dubbelpil((132, 204), (288, 204), INK, 1.6, 8) + text(210, 226, '1,0 m', 13, 'middle', INK, True))
    return svg(420, 238, 'Två personer med massorna 70 kg och 60 kg står 1,0 m från varandra.', ut)


def fig_iss():
    ut = (f'<path d="M0 250 Q210 150 420 250 Z" fill="#6fa8dc" stroke="{INK}" stroke-width="1.6"/>'
          + text(210, 232, 'jorden', 13, fill='#fff', bold=True)
          + f'<path d="M10 140 Q210 20 410 140" fill="none" stroke="{GRA}" stroke-width="1.4" stroke-dasharray="6 5"/>'
          + f'<rect x="190" y="72" width="40" height="12" rx="3" fill="#cfd4da" stroke="{INK}" stroke-width="1.2"/>'
          + f'<rect x="168" y="64" width="18" height="28" fill="#2f5d8a" stroke="{INK}" stroke-width="1"/>'
          + f'<rect x="234" y="64" width="18" height="28" fill="#2f5d8a" stroke="{INK}" stroke-width="1"/>'
          + text(210, 54, 'ISS', 13, fill=INK, bold=True)
          + linje((300, 93), (300, 208), GRA, 1) + linje((292, 93), (308, 93), GRA, 1) + linje((292, 208), (308, 208), GRA, 1)
          + text(306, 155, '400 km', 12, 'start', GRA, True))
    return svg(420, 250, 'Rymdstationen ISS i bana runt jorden ungefär 400 km över jordytan. Figuren är inte skalenlig.', ut)


# ------------------------------------------------------------------ uppgifter
m1, m2, r = 70, 60, 1.0
G = 6.674e-11
F_PERS = G * m1 * m2 / r ** 2

C14 = '\\[{}^{14}_{\\ 6}\\mathrm C\\rightarrow{}^{14}_{\\ 7}\\mathrm N+{}^{\\ \\ 0}_{-1}\\mathrm e+\\bar\\nu\\]'

UPPG = [
    U('geckon på glasrutan', FAM,
      '<p>En gecko kan springa uppför en blank glasruta. Längst ut på tårna har den miljontals mycket tunna hårstrån som kommer '
      'väldigt nära molekylerna i glaset.</p>{FIG}<p>Vilken av de fyra fundamentala krafterna håller kvar geckon på glaset?</p>',
      Alt([('Gravitationen', False, 'Gravitationen drar geckon nedåt, mot jorden. Det är den kraften som geckon måste hålla emot.'),
           ('Den elektromagnetiska kraften', True, 'Hårstråna kommer så nära glaset att elektronerna i hårstrån och glas drar i varandra.'),
           ('Den starka kraften', False, 'Den starka kraften når bara inne i atomkärnor, ungefär \\(10^{-15}\\) m.'),
           ('Den svaga kraften', False, 'Den svaga kraften märks vid betasönderfall, inte mellan molekyler.')]),
      [S('Kraften verkar mellan molekyler', P('Hårstråna kommer bara några nanometer från glaset. På så korta avstånd drar '
                                              'elektroner och kärnor i de två ytorna i varandra.')),
       S('Krafter mellan atomer och molekyler är elektromagnetiska', P('Den starka och den svaga kraften når inte utanför atomkärnan, och '
                                                                       'gravitationen mellan geckon och glaset är försumbar. Kvar blir den elektromagnetiska kraften. '
                                                                       'Varje hårstrå ger en liten kraft, men tillsammans räcker de för att bära geckon.'))],
      'Den elektromagnetiska kraften håller kvar geckon.', 'Kraften verkar mellan molekylerna i hårstråna och i glaset. Vilken kraft verkar mellan atomer?', 1,
      fig_gecko(), raknare=False, formaga=('begrepp',)),
    U('pilarna i en heliumatom', FAM,
      '<p>Figuren visar en heliumatom. Pil 1 visar kraften som håller ihop två partiklar i kärnan. Pil 2 visar kraften '
      'som håller kvar elektronen.</p>{FIG}<p>Vilka krafter visar pilarna?</p>',
      Alt([('Pil 1: den elektromagnetiska kraften. Pil 2: den starka kraften', False, 'Det är tvärtom. Elektronen påverkas inte av den starka kraften.'),
           ('Pil 1: den starka kraften. Pil 2: den elektromagnetiska kraften', True, 'Kärnan hålls ihop av den starka kraften, och elektronen dras mot den positiva kärnan.'),
           ('Båda pilarna: den elektromagnetiska kraften', False, 'Neutronen har ingen laddning, så den elektriska kraften kan inte hålla ihop proton och neutron.'),
           ('Båda pilarna: gravitationen', False, 'Gravitationen mellan så små massor är försumbar jämfört med de andra krafterna.')]),
      [S('Pil 1: inne i kärnan', P('Pil 1 går mellan en proton och en neutron. Neutronen saknar laddning, och protonerna stöter '
                                    'dessutom bort varandra elektriskt. Det som håller ihop kärnan är den starka kraften.')),
       S('Pil 2: mellan kärnan och elektronen', P('Kärnan är positivt laddad och elektronen negativt laddad. Den elektromagnetiska '
                                                   'kraften drar elektronen mot kärnan.'))],
      'Pil 1 visar den starka kraften och pil 2 den elektromagnetiska kraften.', 'Vilka partiklar sitter pil 1 mellan? Har de laddning?', 1,
      fig_atom(), raknare=False, formaga=('begrepp',)),
    U('månens dragningskraft på jorden', FAM,
      '<p>Jorden drar månen mot sig med gravitationskraften \\(2{,}0\\cdot10^{20}\\) N.</p>{FIG}'
      '<p>Hur stor kraft drar månen jorden med?</p>',
      Num(2.0e20, 'N', 2.0e18),
      [givet('Jordens kraft på månen: \\(2{,}0\\cdot10^{20}\\) N. Sökt: månens kraft på jorden.'),
       S('Newtons tredje lag: \\(F_{\\text{månen på jorden}}=F_{\\text{jorden på månen}}\\)',
         P('Gravitationen verkar alltid parvis. Krafterna är lika stora och motsatt riktade. Det syns också i gravitationslagen, '
           'där båda massorna står i täljaren.')),
       S('Varför märks det mest på månen?', P('Samma kraft ger månen en mycket större acceleration, eftersom månens massa är ungefär '
                                              '80 gånger mindre än jordens. Månens drag i jorden syns ändå, till exempel i tidvattnet.'))],
      'Månen drar jorden med kraften \\(2{,}0\\cdot10^{20}\\) N, lika stor som jordens kraft på månen.',
      'Tänk på Newtons tredje lag. Vem drar i vem?', 1,
      fig_jord_mane(), raknare=False, formaga=('begrepp',)),
    U('vilket fall som inte är elektromagnetiskt', FAM,
      '<p>Fyra vardagliga krafter:</p><ul><li>friktionen när du bromsar på cykeln</li><li>normalkraften från en stol du sitter på</li>'
      '<li>kraften som får en sten att falla</li><li>kraften som håller en magnet på kylskåpet</li></ul>'
      '<p>Tre av dem beror på den elektromagnetiska kraften. Vilken gör det inte?</p>',
      Alt([('Friktionen när du bromsar', False, 'Friktion uppstår mellan atomerna i två ytor, alltså elektromagnetiskt.'),
           ('Normalkraften från stolen', False, 'Stolens atomer stöter bort dina atomer elektromagnetiskt. Därför sjunker du inte igenom.'),
           ('Kraften som får stenen att falla', True, 'Stenen faller på grund av gravitationen från jorden.'),
           ('Kraften från magneten', False, 'Magnetiska krafter är en del av den elektromagnetiska kraften.')]),
      [S('Krafter mellan ytor och föremål som rör vid varandra', P('Friktion och normalkraft uppstår där två ytor möts. Atomerna i ytorna '
                                                                  'påverkar varandra med elektriska krafter, alltså den elektromagnetiska kraften.')),
       S('Magnetism hör också dit', P('Elektriska och magnetiska krafter är två sidor av samma kraft, den elektromagnetiska.')),
       S('Den som skiljer sig', P('Stenen faller utan att något rör vid den. Det är jordens gravitation som drar den nedåt.'))],
      'Kraften som får stenen att falla, gravitationen.', 'Vilken av krafterna verkar utan att något rör vid föremålet och utan laddning eller magnet?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('de två krafter vi märker i vardagen', FAM,
      '<p>Av de fyra fundamentala krafterna är det bara två som du märker direkt i vardagen, till exempel när du går, '
      'lyfter något eller tänder en lampa. Vilka två?</p>',
      Alt([('Gravitationen och den elektromagnetiska kraften', True, 'Båda har obegränsad räckvidd och märks mellan vanliga föremål.'),
           ('Den starka och den svaga kraften', False, 'De når bara inne i atomkärnor och märks inte direkt i vardagen.'),
           ('Gravitationen och den starka kraften', False, 'Den starka kraften når bara ungefär \\(10^{-15}\\) m.'),
           ('Den elektromagnetiska och den svaga kraften', False, 'Den svaga kraften har ännu kortare räckvidd än den starka.')]),
      [S('Räckvidden avgör', P('Den starka kraften når ungefär \\(10^{-15}\\) m och den svaga ännu kortare. De verkar bara inne i atomkärnor.')),
       S('Två krafter med obegränsad räckvidd', P('Gravitationen märks när du faller eller lyfter något. Den elektromagnetiska kraften ligger '
                                                   'bakom bland annat friktion, normalkraft, magneter och el.'))],
      'Gravitationen och den elektromagnetiska kraften.', 'Vilka krafter når längre än en atomkärna?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('kraften som både drar och stöter bort', FAM,
      '<p>Vilken av de fyra fundamentala krafterna kan både dra föremål mot varandra och stöta bort dem från varandra, '
      'beroende på vilka föremål det är?</p>',
      Alt([('Gravitationen', False, 'Gravitationen drar alltid. Det finns ingen negativ massa som skulle kunna stöta bort.'),
           ('Den elektromagnetiska kraften', True, 'Lika laddningar stöter bort varandra och olika laddningar drar i varandra.'),
           ('Den svaga kraften', False, 'Den svaga kraften märks som omvandlingar av partiklar, inte som dragning eller frånstötning mellan föremål.'),
           ('Ingen av dem, alla fyra drar alltid', False, 'Två protoner stöter bort varandra. Det visar att minst en kraft kan stöta bort.')]),
      [S('Laddning finns med två tecken', P('Det finns positiv och negativ laddning. Två lika laddningar stöter bort varandra, '
                                            'till exempel två protoner. En positiv och en negativ laddning drar i varandra, till exempel '
                                            'kärnan och en elektron. Samma sak gäller nordpoler och sydpoler hos magneter.')),
       S('Gravitationen drar alltid', P('Massa har bara ett tecken. Därför drar gravitationen alltid föremål mot varandra, och bidragen '
                                        'från alla massor läggs ihop. Det är därför gravitationen styr planeter och galaxer.'))],
      'Den elektromagnetiska kraften.', 'Vilka krafter har något som finns med två olika tecken?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('kol-14 i ett gammalt träföremål', FAM,
      '<p>Åldern på gamla träföremål kan bestämmas med hjälp av kol-14. Kol-14 sönderfaller så här:</p>' + C14
      + '<p>Vilken av de fyra fundamentala krafterna orsakar sönderfallet?</p>',
      Alt([('Den starka kraften', False, 'Den starka kraften håller ihop kärnan men kan inte göra om en neutron till en proton.'),
           ('Den elektromagnetiska kraften', False, 'Den elektromagnetiska kraften ändrar inte vilken sorts partikel det är.'),
           ('Den svaga kraften', True, 'Vid betasönderfall blir en neutron en proton. Det är den svaga kraften som gör sådana omvandlingar.'),
           ('Gravitationen', False, 'Gravitationen är alldeles för svag för att påverka en atomkärna märkbart.')]),
      [S('Vad händer i kärnan?', P('Atomnumret ökar från 6 till 7 medan masstalet är 14 före och efter. En neutron har alltså blivit en '
                                    'proton, och en elektron och en antineutrino skickas ut. Det är betaminussönderfall.')),
       S('Omvandlingar mellan partiklar sköts av den svaga kraften', P('Den svaga kraften kan ändra en kvark i neutronen så att neutronen '
                                                                       'blir en proton. Det klarar ingen av de andra krafterna.'))],
      'Den svaga kraften.', 'Jämför atomnummer och masstal före och efter. Vilken partikel i kärnan har omvandlats?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('gravitationen mellan två personer', FAM,
      '<p>Två personer står en meter från varandra.</p>{FIG}<p>Hur stor är gravitationskraften mellan dem?</p>',
      Num(F_PERS, 'N', F_PERS * 0.01),
      [givet('\\(m_1=70\\) kg, \\(m_2=60\\) kg, \\(r=1{,}0\\) m, \\(G=6{,}67\\cdot10^{-11}\\ \\mathrm{N\\,m^2/kg^2}\\). '
             'Sökt: gravitationskraften \\(F\\).'),
       S(GRAV, P('Personerna räknas som punktmassor på avståndet 1,0 m.'),
         M('F=6{,}67\\cdot10^{-11}\\cdot\\dfrac{70\\cdot60}{1{,}0^2}\\ \\mathrm N'), M('F\\approx2{,}8\\cdot10^{-7}\\ \\mathrm N')),
       S('Jämför med tyngdkraften', P('Tyngdkraften på personen som väger 70 kg är ungefär 690 N, alltså ungefär två miljarder gånger '
                                       'större. Därför märker du inte att du dras mot andra människor.'))],
      'Gravitationskraften är ungefär \\(2{,}8\\cdot10^{-7}\\) N.', 'Använd Newtons gravitationslag. G slår du upp i formelsamlingen.', 2,
      fig_personer(), formaga=('procedur', 'begrepp')),
    U('vilket par som inte känner den starka kraften', FAM,
      '<p>Den starka kraften verkar mellan vissa partiklar. Vilket av paren påverkar inte varandra med den starka kraften?</p>',
      Alt([('En proton och en proton', False, 'Två protoner i en kärna dras ihop av den starka kraften, trots att de stöter bort varandra elektriskt.'),
           ('En proton och en neutron', False, 'Protoner och neutroner hålls ihop av den starka kraften i alla kärnor.'),
           ('En neutron och en neutron', False, 'Den starka kraften beror inte på laddning, så även två neutroner påverkas.'),
           ('En elektron och en proton', True, 'Elektronen består inte av kvarkar och påverkas inte av den starka kraften.')]),
      [S('Den starka kraften verkar mellan kvarkar', P('Protoner och neutroner består av kvarkar. Den starka kraften håller ihop kvarkarna, '
                                                       'och en del av den når ut till närmaste granne i kärnan. Därför verkar den mellan '
                                                       'alla par av protoner och neutroner.')),
       S('Elektronen är en lepton', P('Elektronen är en elementarpartikel utan kvarkar. Den påverkas av den elektromagnetiska och den svaga '
                                       'kraften och av gravitationen, men inte av den starka kraften. Därför hålls elektronerna kvar elektriskt och kan '
                                       'befinna sig långt utanför kärnan.'))],
      'En elektron och en proton.', 'Vilka partiklar består av kvarkar?', 2,
      None, raknare=False, formaga=('begrepp',)),
    U('astronauterna i ISS', FAM,
      '<p>Rymdstationen ISS går i bana runt jorden ungefär 400 km över jordytan. Astronauterna svävar fritt inne i stationen.</p>{FIG}'
      '<p>Vilket påstående stämmer?</p>',
      Alt([('Det finns ingen gravitation så långt från jorden', False, 'Jordens gravitation har obegränsad räckvidd. På 400 km höjd är den bara något svagare.'),
           ('Gravitationen verkar, men både stationen och astronauterna faller fritt runt jorden', True,
            'Allt i stationen faller med samma acceleration, så ingenting trycker mot golvet.'),
           ('Luften i stationen bär upp astronauterna', False, 'Luften är för tunn för att bära en människa. Astronauterna svävar även i en rymddräkt.'),
           ('Månens gravitation tar ut jordens', False, 'Månen är mycket längre bort och drar mycket svagare än jorden på den höjden.')]),
      [S('Gravitationen är nästan lika stark', P('Avståndet till jordens medelpunkt ökar från ungefär 6 370 km till 6 770 km. Kraften avtar som '
                                                  '\\(1/r^2\\), så den blir \\((6\\,370/6\\,770)^2\\approx0{,}89\\) av den vid jordytan, '
                                                  'ungefär 90 %.')),
       S('Alla faller tillsammans', P('Stationen rör sig så snabbt i sidled att den hela tiden faller runt jorden i stället för mot den. '
                                     'Astronauterna faller med samma acceleration som stationen. Därför trycker de inte mot golvet och svävar.'))],
      'Gravitationen verkar, men både stationen och astronauterna faller fritt runt jorden.',
      'Hur långt når gravitationen? Vad händer om både du och golvet faller lika fort?', 2,
      fig_iss(), raknare=False, formaga=('begrepp', 'resonemang')),
]
