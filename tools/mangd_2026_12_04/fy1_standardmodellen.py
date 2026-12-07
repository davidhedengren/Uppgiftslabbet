"""Fy1, Standardmodellen (standardmodellen). Tio uppgifter, fyra på träningsnivå 1 och sex på nivå 2 (2026-12-07).

Området hade 25 kort på nivå 1–2. Läraren vill inte ha fler nivå 3-kort här (2026-10-25), så alla nya kort är på nivå 1–2.
Nytt är protonens antipartikel, annihilation av elektron och positron (figur), en oladdad lepton, fotonens grupp, antalet
uppkvarkar i en heliumkärna (figur), vilken kombination som kan vara en meson, antalet leptoner bland sex partiklar
(figur), kvarkarna i en baryon med laddningen −e, laddningen hos en negativ pion och antalet kvarkar och leptoner i en
väteatom (figur). Kvarkarnas laddningar står bara i facit, eftersom eleverna slår upp dem i formelsamlingen.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Antal, M, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'standardmodellen'
VARDESIFFROR = 2
ELEM = 'Elementarpartiklar och kvarkar'
LADD = 'Kvarkarnas laddning'
GRA = '#4a5b6a'
LJ = '#7d8b97'


def pil(p, q, farg=INK, w=2.2, spets=9):
    import math
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def kula(x, y, r, farg, tecken='', size=14):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{farg}" stroke="#fff" stroke-width="1.5"/>' + (
        text(x, y + size / 3, tecken, size, fill='#fff', bold=True) if tecken else '')


# ------------------------------------------------------------------ figurer
def fig_annihilation():
    ut = (kula(70, 80, 16, BLA, 'e⁻', 13) + pil((90, 80), (160, 80), BLA, 2.4)
          + kula(350, 80, 16, ROD, 'e⁺', 13) + pil((330, 80), (260, 80), ROD, 2.4)
          + text(210, 88, '?', 22, fill=GRA, bold=True)
          + text(70, 125, 'elektron', 13, fill=INK, bold=True) + text(350, 125, 'positron', 13, fill=INK, bold=True))
    return svg(420, 145, 'En elektron från vänster och en positron från höger rör sig mot varandra. Vad som bildas när de möts är markerat med ett frågetecken.', ut)


def fig_helium():
    ut = (kula(190, 70, 22, ROD, 'p') + kula(232, 70, 22, LJ, 'n') + kula(190, 112, 22, LJ, 'n') + kula(232, 112, 22, ROD, 'p')
          + kula(40, 175, 9, ROD) + text(56, 180, 'proton', 13, 'start', INK, True)
          + kula(170, 175, 9, LJ) + text(186, 180, 'neutron', 13, 'start', INK, True))
    return svg(420, 200, 'En heliumkärna med två protoner och två neutroner.', ut)


def fig_sex():
    namn = ['elektron', 'uppkvark', 'myon', 'foton', 'neutrino', 'proton']
    ut = ''
    for i, n in enumerate(namn):
        x, y = 20 + (i % 3) * 130, 20 + (i // 3) * 70
        ut += (f'<rect x="{x}" y="{y}" width="115" height="50" rx="8" fill="#eef4fc" stroke="{BLA}" stroke-width="1.4"/>'
               + text(x + 57.5, y + 30, n, 14, fill=INK, bold=True))
    return svg(420, 165, 'Sex kort med partiklarna elektron, uppkvark, myon, foton, neutrino och proton.', ut)


def fig_vate():
    ut = (f'<circle cx="210" cy="100" r="70" fill="none" stroke="{LJ}" stroke-width="1.4" stroke-dasharray="5 4"/>'
          + kula(210, 100, 18, ROD, '+', 16) + kula(280, 100, 8, BLA)
          + linje((210, 120), (150, 185), GRA, 1) + text(150, 200, 'proton', 13, fill=INK, bold=True)
          + linje((284, 107), (320, 160), GRA, 1) + text(330, 175, 'elektron', 13, fill=INK, bold=True))
    return svg(420, 215, 'En förenklad väteatom med en proton i mitten och en elektron runt den.', ut)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('protonens antipartikel', ELEM,
      '<p>Varje partikel har en antipartikel. Vilken partikel är antipartikel till protonen?</p>',
      Alt([('Elektronen', False, 'Elektronen har motsatt laddning men mycket mindre massa. Den är inte protonens antipartikel.'),
           ('Antiprotonen', True, 'Antiprotonen har samma massa som protonen men motsatt laddning, −e.'),
           ('Neutronen', False, 'Neutronen är oladdad och har en egen antipartikel, antineutronen.'),
           ('Positronen', False, 'Positronen är elektronens antipartikel.')]),
      [S('En antipartikel har samma massa men motsatt laddning', P('Partikel och antipartikel är lika tunga. Laddningen har motsatt tecken.')),
       S('Protonens antipartikel', P('Protonen har laddningen +e. Antipartikeln är antiprotonen, med samma massa och laddningen −e.'))],
      'Antiprotonen är protonens antipartikel.', 'Vad har en partikel och dess antipartikel gemensamt, och vad skiljer dem åt?', 1,
      None, formaga=('begrepp',)),
    U('när en elektron möter en positron', ELEM,
      '<p>En elektron och en positron rör sig mot varandra och möts.</p>{FIG}<p>Vad händer när de möts?</p>',
      Alt([('De studsar mot varandra som två bollar', False, 'Partikel och antipartikel förintar varandra när de möts.'),
           ('De bildar en neutron', False, 'En neutron består av kvarkar. Den kan inte bildas av en elektron och en positron.'),
           ('De förintar varandra och bildar fotoner', True, 'Massan omvandlas till energi i form av gammafotoner.'),
           ('De bildar en väteatom', False, 'En väteatom består av en proton och en elektron, inte av en positron och en elektron.')]),
      [S('Positronen är elektronens antipartikel', P('När en partikel möter sin antipartikel förintar de varandra. Det kallas annihilation.')),
       S('Massan blir strålning', P('Massan omvandlas till energi, oftast två gammafotoner som går åt motsatta håll. Laddningen bevaras: \\(-e+e=0\\).'))],
      'De förintar varandra och bildar fotoner.', 'Vad händer när en partikel möter sin antipartikel?', 1,
      fig_annihilation(), formaga=('begrepp',)),
    U('en lepton utan laddning', ELEM,
      '<p>Vilken av partiklarna är en lepton utan elektrisk laddning?</p>',
      Alt([('Positronen', False, 'Positronen är en lepton men har laddningen +e.'),
           ('Neutronen', False, 'Neutronen är oladdad men består av kvarkar. Den är ingen lepton.'),
           ('Myonen', False, 'Myonen är en lepton men har laddningen −e, precis som elektronen.'),
           ('Neutrinon', True, 'Neutrinon är en lepton och är oladdad.')]),
      [S('Vilka partiklar är leptoner?', P('Leptonerna är elektronen, myonen, tauonen och deras neutriner, samt deras antipartiklar. De består inte av kvarkar.')),
       S('Vilken lepton är oladdad?', P('Elektronen och myonen har laddningen −e och positronen +e. Neutrinerna är oladdade.'))],
      'Neutrinon är en oladdad lepton.', 'Vilka av partiklarna är leptoner? Vilken av dem har ingen laddning?', 1,
      None, formaga=('begrepp',)),
    U('fotonens grupp i standardmodellen', ELEM,
      '<p>Standardmodellen delar in elementarpartiklarna i kvarkar, leptoner och kraftförmedlande partiklar. Till vilken grupp hör fotonen?</p>',
      Alt([('Kraftförmedlande partiklar', True, 'Fotonen förmedlar den elektromagnetiska kraften.'),
           ('Kvarkar', False, 'Kvarkarna bygger upp protoner och neutroner. Fotonen är ingen kvark.'),
           ('Leptoner', False, 'Leptonerna är elektronen, myonen, tauonen och neutrinerna. Fotonen hör inte dit.'),
           ('Fotonen är ingen partikel', False, 'Ljus består av fotoner, och fotonen är en elementarpartikel i standardmodellen.')]),
      [S('Krafter förmedlas av partiklar', P('I standardmodellen förmedlas varje kraft av egna partiklar: gluoner för den starka kraften, W- och Z-partiklar för den svaga.')),
       S('Fotonen förmedlar den elektromagnetiska kraften', P('Därför hör fotonen till de kraftförmedlande partiklarna.'))],
      'Fotonen hör till de kraftförmedlande partiklarna.', 'Vilken kraft har med ljus och fotoner att göra?', 1,
      None, formaga=('begrepp',)),
    U('uppkvarkar i en heliumkärna', ELEM,
      '<p>En heliumkärna består av två protoner och två neutroner.</p>{FIG}<p>Hur många uppkvarkar finns det i kärnan?</p>',
      Antal(6),
      [givet('2 protoner och 2 neutroner. Sökt: antalet uppkvarkar.'),
       S('Kvarkarna i protonen och neutronen', P('En proton består av två uppkvarkar och en nedkvark (uud). En neutron består av en uppkvark och två nedkvarkar (udd).')),
       S('Räkna uppkvarkarna', M('2\\cdot2+2\\cdot1=6'))],
      'Det finns 6 uppkvarkar i heliumkärnan.', 'Hur många uppkvarkar finns det i en proton och i en neutron?', 2,
      fig_helium(), formaga=('begrepp', 'procedur')),
    U('vilken kombination som kan vara en meson', ELEM,
      '<p>En meson består av en kvark och en antikvark. Vilken av kombinationerna kan vara en meson?</p>',
      Alt([('u, u, d', False, 'Tre kvarkar bildar en baryon, här en proton.'),
           ('u och anti-d', True, 'En kvark och en antikvark. Det är en positiv pion.'),
           ('u och d', False, 'Två kvarkar utan antikvark är inte en meson.'),
           ('elektron och positron', False, 'Elektronen och positronen är leptoner, inte kvarkar.')]),
      [S('Mesoner och baryoner', P('En baryon består av tre kvarkar. En meson består av en kvark och en antikvark.')),
       S('Pröva alternativen', P('Bara u och anti-d är en kvark tillsammans med en antikvark. Den mesonen kallas positiv pion.'))],
      'u och anti-d kan vara en meson.', 'Vilket alternativ har exakt en kvark och en antikvark?', 2,
      None, formaga=('begrepp',)),
    U('antalet leptoner bland sex partiklar', ELEM,
      '<p>Figuren visar sex partiklar.</p>{FIG}<p>Hur många av partiklarna är leptoner?</p>',
      Antal(3),
      [S('Leptonerna är elementarpartiklar utan kvarkar', P('Leptonerna är elektronen, myonen, tauonen och deras neutriner.')),
       S('Gå igenom korten', P('Elektronen, myonen och neutrinon är leptoner. Uppkvarken är en kvark, fotonen en kraftförmedlande partikel '
                               'och protonen är sammansatt av kvarkar.'), M('3\\ \\text{leptoner}'))],
      'Det är 3 leptoner: elektronen, myonen och neutrinon.', 'Vilka partiklar räknas som leptoner? Vilka är kvarkar, kraftförmedlare eller sammansatta?', 2,
      fig_sex(), formaga=('begrepp',)),
    U('kvarkarna i en baryon med laddningen −e', LADD,
      '<p>En baryon består av tre kvarkar, och alla är uppkvarkar eller nedkvarkar. Baryonen har laddningen −e. Vilka kvarkar består den av?</p>',
      Alt([('uud', False, 'uud är protonen, med laddningen +e.'),
           ('udd', False, 'udd är neutronen, som är oladdad.'),
           ('ddd', True, 'Tre nedkvarkar ger laddningen −e.'),
           ('uuu', False, 'Tre uppkvarkar ger laddningen +2e.')]),
      [S('Kvarkarnas laddningar', P('Uppkvarken har laddningen \\(+\\tfrac{2}{3}e\\) och nedkvarken \\(-\\tfrac{1}{3}e\\).')),
       S('Pröva kombinationerna', M('\\text{ddd}:\\ 3\\cdot\\left(-\\tfrac{1}{3}e\\right)=-e'),
         P('uud ger \\(+e\\), udd ger \\(0\\) och uuu ger \\(+2e\\). Bara ddd ger \\(-e\\).'))],
      'Baryonen består av tre nedkvarkar, ddd.', 'Slå upp kvarkarnas laddningar. Vilken kombination av tre kvarkar ger −e?', 2,
      None, formaga=('begrepp', 'procedur')),
    U('laddningen hos en negativ pion', LADD,
      '<p>En negativ pion består av en nedkvark och en anti-uppkvark. Vilken laddning har pionen?</p>',
      Antal(-1, 'e'),
      [givet('Kvarkarna d och anti-u. Sökt: pionens laddning.'),
       S('Antikvarken har motsatt laddning', P('Uppkvarken har laddningen \\(+\\tfrac{2}{3}e\\), så anti-uppkvarken har \\(-\\tfrac{2}{3}e\\). '
                                                'Nedkvarken har \\(-\\tfrac{1}{3}e\\).')),
       S('Lägg ihop laddningarna', M('-\\tfrac{1}{3}e-\\tfrac{2}{3}e=-e'))],
      'Pionen har laddningen −1 e, lika stor som elektronens.', 'Vilket tecken har en antikvarks laddning jämfört med kvarkens?', 2,
      None, formaga=('procedur',)),
    U('kvarkar och leptoner i en väteatom', ELEM,
      '<p>En vanlig väteatom består av en proton och en elektron.</p>{FIG}<p>Hur många kvarkar och leptoner finns det tillsammans i atomen?</p>',
      Antal(4),
      [S('Protonen är sammansatt', P('Protonen består av tre kvarkar, två uppkvarkar och en nedkvark.')),
       S('Elektronen är en lepton', P('Elektronen är en elementarpartikel och hör till leptonerna.'), M('3+1=4'))],
      'Det finns 4 kvarkar och leptoner, tre kvarkar och en elektron.', 'Vilken av partiklarna i atomen är sammansatt, och av hur många kvarkar?', 2,
      fig_vate(), formaga=('begrepp',)),
]
