"""Fy1, Sönderfall (sonderfall), tio uppgifter, sex på nivå 1 och fyra på nivå 2 (2026-12-08).

Området hade 45 kort på nivå 1–2, och nästan hälften frågade ”Vilket atomnummer får dotterkärnan?” med ett nytt
grundämne. Här finns i stället sönderfallsscheman (figur), ett betaspektrum (figur), en moderkärna som söks baklänges,
val av rätt reaktionsformel, positronens öde vid PET, laddningens bevarande vid beta-plus, en kärna med för få
neutroner och röntgenstrålningen efter elektroninfångning. Inga konstanter står i texten.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Flera, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'sonderfall'
VARDESIFFROR = 2
BM = 'Beta-minus-sönderfall'
BP = 'Beta-plus-sönderfall, elektroninfångning och gamma'
GRA = '#4a5b6a'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def pil(p, q, farg=INK, w=2.4, spets=11):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def nuklid(A, Z, X):
    return f'{{}}^{{{A}}}_{{{Z}}}\\mathrm{{{X}}}'


# ------------------------------------------------------------------ figurer
def schema(moder, dotter, nivaer, gammor, etikett):
    """Sönderfallsschema: moderkärnans nivå uppe till vänster, dotterkärnans nivåer till höger.
    nivaer = [(energi i MeV, text)], högsta först; gammor = [(från index, till index, namn)]."""
    topp, botten = 46, 230
    emax = nivaer[0][0]
    Y = lambda e: botten - (botten - 92) * e / emax  # noqa: E731
    ut = linje((30, topp), (150, topp), INK, 3) + text(90, topp - 12, moder, 15, 'middle', INK, True)
    for e, s in nivaer:
        ut += linje((180, Y(e)), (360, Y(e)), INK, 3) + text(366, Y(e) + 5, s, 14, 'start', GRA)
    ut += text(270, botten + 26, dotter, 15, 'middle', INK, True)
    ut += pil((130, topp + 3), (196, Y(nivaer[0][0]) - 4), ROD) + text(146, (topp + Y(nivaer[0][0])) / 2 + 6, 'β⁻', 16,
                                                                    'end', ROD, True)
    for i, (a, b, namn) in enumerate(gammor):
        x = 250 + 60 * i
        ut += pil((x, Y(nivaer[a][0]) + 3), (x, Y(nivaer[b][0]) - 3), BLA) + text(x + 8, (Y(nivaer[a][0]) + Y(nivaer[b][0])) / 2 + 5,
                                                                              namn, 15, 'start', BLA, True)
    return svg(450, 270, etikett, ut)


def fig_cesium():
    return schema('cesium-137', 'barium-137', [(0.662, '0,662 MeV'), (0, '0')], [(0, 1, 'γ')],
                  'Sönderfallsschema. Cesium-137 beta-minus-sönderfaller till en exciterad bariumkärna på nivån 0,662 MeV. '
                  'Bariumkärnan sänder sedan ut en gammafoton och hamnar på nivån 0.')


def fig_magnesium():
    return schema('natrium-24', 'magnesium-24', [(4.12, '4,12 MeV'), (1.37, '1,37 MeV'), (0, '0')],
                  [(0, 1, 'γ₁'), (1, 2, 'γ₂')],
                  'Sönderfallsschema. Natrium-24 beta-minus-sönderfaller till en magnesiumkärna på nivån 4,12 MeV. '
                  'Kärnan sänder ut gammafotonen γ₁ och hamnar på nivån 1,37 MeV, och sedan gammafotonen γ₂ och hamnar på nivån 0.')


Q_P32 = 1.71


def spektrum(E):
    if E <= 0 or E >= Q_P32:
        return 0.0 if 0 <= E <= Q_P32 + 0.05 else None
    m = 0.511
    return math.sqrt(E * E + 2 * E * m) * (E + m) * (Q_P32 - E) ** 2


SPMAX = max(spektrum(i / 1000 * Q_P32) for i in range(1, 1000))


def fig_spektrum():
    def extra(X, Y):
        streck = ''.join(linje((X(i / 10), Y(0)), (X(i / 10), Y(0) + 6), INK, 1.4) for i in range(1, 21) if i % 5)
        return (streck + text(X(2.0), Y(0) + 38, 'rörelseenergi (MeV)', 14, 'end')
                + text(X(0) + 8, Y(1.15) - 10, 'antal elektroner', 14, 'start'))
    return morkt(graf(420, 270, 0, 2.0, 0, 1.15, [(lambda E: (spektrum(E) / SPMAX if E <= Q_P32 + 0.001 else None), BLA)],
                      [(v, f'{v:.1f}'.replace('.', ',')) for v in (0.5, 1.0, 1.5, 2.0)], [],
                      punkter=[(Q_P32, 0, True, BLA)],
                      xnamn='', ynamn='', marg=(30, 30, 40, 50), extra=extra,
                      etikett='Antalet elektroner mot deras rörelseenergi när fosfor-32 beta-minus-sönderfaller. Kurvan börjar '
                              'vid 0, har sitt största värde vid ungefär 0,6 MeV och når noll vid 1,7 MeV.'))


def uppgifter():
    sr = nuklid(90, 38, 'Sr')
    return [
    U('moderkärnan till kväve-14', BM,
      '<p>Kväve-14 (atomnummer 7) bildas när en annan kärna beta-minus-sönderfaller.</p>'
      '<p>Vilken var moderkärnan?</p>',
      Alt([('kol-14', True, 'Atomnumret ökar med 1 vid beta-minus, så moderkärnan har atomnumret 6. Masstalet är detsamma.'),
           ('bor-14', False, 'Bor har atomnumret 5. Då skulle dotterkärnan få atomnumret 6.'),
           ('syre-14', False, 'Syre-14 blir kväve-14 vid beta-plus, inte beta-minus.'),
           ('kväve-15', False, 'Det är samma grundämne, och masstalet ändras inte vid betasönderfall.')]),
      [S('Vad som ändras vid beta-minus', P('En neutron blir en proton. Atomnumret ökar med 1 och masstalet är oförändrat.')),
       S('Räkna baklänges', P('Moderkärnan har atomnumret \\(7-1=6\\), alltså kol, och masstalet 14.'),
         M(f'{nuklid(14, 6, "C")}\\rightarrow{nuklid(14, 7, "N")}+e^-+\\bar\\nu'))],
      'Moderkärnan var kol-14.', 'Ökar eller minskar atomnumret vid beta-minus?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('gammafotonen från barium-137', BP,
      '<p>Figuren visar hur cesium-137 sönderfaller. Först bildas en exciterad bariumkärna, som sedan sänder ut en '
      'gammafoton.</p>{FIG}<p>Hur stor energi har gammafotonen?</p>',
      Num(0.662, 'MeV', 0.002),
      [S('Fotonen tar med sig skillnaden mellan nivåerna', P('Bariumkärnan går från nivån 0,662 MeV till nivån 0.')),
       S('Energin: \\(E_\\gamma=E_{\\text{före}}-E_{\\text{efter}}\\)', M('E_\\gamma=0{,}662\\ \\text{MeV}-0=0{,}662\\ \\text{MeV}'))],
      'Gammafotonen har energin 0,662 MeV.', 'Mellan vilka nivåer hoppar bariumkärnan?', 1,
      fig_cesium(), raknare=False, formaga=('procedur',)),
    U('rätt reaktionsformel för strontium-90', BM,
      '<p>Strontium-90 beta-minus-sönderfaller till yttrium-90.</p><p>Vilken reaktionsformel är rätt?</p>',
      Alt([(f'\\({sr}\\rightarrow{nuklid(90, 39, "Y")}+e^-+\\bar\\nu\\)', True,
            'Masstalet är 90 på båda sidor och laddningen 38 = 39 − 1.'),
           (f'\\({sr}\\rightarrow{nuklid(89, 39, "Y")}+e^-+\\bar\\nu\\)', False, 'Masstalet ändras inte vid beta-minus.'),
           (f'\\({sr}\\rightarrow{nuklid(90, 39, "Y")}+e^++\\nu\\)', False,
            'Laddningen stämmer inte: till höger blir den 39 + 1 = 40.'),
           (f'\\({sr}\\rightarrow{nuklid(90, 39, "Y")}+e^-\\)', False, 'Antineutrinon saknas.')]),
      [S('Masstal och laddning bevaras', P('Summan av masstalen och summan av laddningarna ska vara lika före och efter.')),
       S('Kontrollera', M(f'{sr}\\rightarrow{nuklid(90, 39, "Y")}+e^-+\\bar\\nu'),
         P('Masstal: \\(90=90+0\\). Laddning: \\(38=39+(-1)\\). Vid beta-minus följer också en antineutrino med.'))],
      'Rätt formel är Sr-90 → Y-90 + e⁻ + antineutrino.', 'Räkna masstal och laddning på båda sidor.', 1,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U('positronen vid en PET-undersökning', BP,
      '<p>Vid en PET-undersökning får patienten ett ämne med fluor-18, som beta-plus-sönderfaller i kroppen. Positronen '
      'hinner bara några millimeter innan något händer med den.</p><p>Vad händer med positronen?</p>',
      Alt([('Den möter en elektron, och båda förintas så att två gammafotoner bildas', True,
            'Det är gammafotonerna som kameran runt patienten registrerar.'),
           ('Den fångas in av en annan kärna i kroppen', False, 'Positronen är positiv och stöts bort av kärnorna.'),
           ('Den lämnar kroppen och träffar kameran', False, 'Positronen stoppas efter några millimeter i kroppen.'),
           ('Den blir en neutron', False, 'En positron kan inte bli en neutron. Det är protonen i kärnan som blev en neutron.')]),
      [S('Positronen är elektronens antipartikel', P('När en positron möter en elektron förintas båda.')),
       S('Energin blir strålning', P('Massan omvandlas till två gammafotoner som går åt motsatta håll. Kameran registrerar '
         'dem, och datorn räknar ut var i kroppen sönderfallet skedde.'))],
      'Positronen förintas tillsammans med en elektron, och två gammafotoner bildas.',
      'Vad händer när en partikel möter sin antipartikel?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('kol-10 har för få neutroner', BP,
      '<p>Kol har de stabila isotoperna kol-12 och kol-13. Kol-10 är radioaktiv.</p>'
      '<p>Hur sönderfaller kol-10 troligast?</p>',
      Alt([('Med beta-plus', True, 'Kol-10 har för få neutroner. Vid beta-plus blir en proton en neutron.'),
           ('Med beta-minus', False, 'Beta-minus gör en neutron till en proton. Då blir det ännu färre neutroner.'),
           ('Med gammastrålning', False, 'Gammastrålning ändrar inte antalet protoner och neutroner.'),
           ('Med alfasönderfall', False, 'Alfasönderfall är vanligt hos tunga kärnor, inte hos lätta kärnor som kol.')]),
      [S('Jämför med de stabila isotoperna', P('Kol har 6 protoner. Kol-12 har 6 neutroner och kol-13 har 7. Kol-10 har '
         'bara \\(10-6=4\\) neutroner.')),
       S('För få neutroner ger beta-plus', P('Kärnan blir stabilare om en proton blir en neutron, och det sker vid '
         'beta-plus-sönderfall (eller elektroninfångning).'))],
      'Kol-10 sönderfaller troligast med beta-plus.', 'Hur många neutroner har kol-10 jämfört med kol-12?', 1,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('laddningen vid beta-plus', BP,
      '<p>Vid beta-plus-sönderfall blir en proton i kärnan en neutron, och en positron skickas ut.</p>'
      '<p>Varför måste partikeln som skickas ut vara positivt laddad?</p>',
      Alt([('Laddningen är densamma före och efter sönderfallet', True,
            'Protonen har laddningen +1 och neutronen 0, så +1 måste följa med ut.'),
           ('Positiva partiklar stöts ut av kärnans protoner', False, 'Det förklarar inte varför partikeln måste vara positiv.'),
           ('Alla partiklar som lämnar kärnan är positiva', False, 'Vid beta-minus skickas en negativ elektron ut.'),
           ('Neutronen lämnar sin laddning till positronen', False, 'Neutronen har ingen laddning.')]),
      [S('Laddningen bevaras', P('Den totala laddningen är lika stor före och efter en kärnreaktion.')),
       S('Räkna laddningen', M('p\\rightarrow n+e^++\\nu'), P('Före: +1. Efter: \\(0+1+0=+1\\).'))],
      'Laddningen bevaras. Protonens laddning +1 följer med positronen ut.', 'Vilken laddning har protonen och neutronen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('varför elektronerna får olika energi', BM,
      '<p>Fosfor-32 beta-minus-sönderfaller, och varje sönderfall frigör lika mycket energi. Ändå får elektronerna olika '
      'rörelseenergi, som grafen visar.</p>{FIG}<p>Vad är förklaringen?</p>',
      Alt([('Energin delas mellan elektronen och en antineutrino', True,
            'Delningen blir olika i varje sönderfall. Antineutrinon syns inte i mätningen.'),
           ('Fosforkärnorna har olika massa', False, 'Alla fosfor-32-kärnor är likadana.'),
           ('Elektronerna bromsas olika mycket inne i kärnan', False, 'Det förklarar inte varför ingen elektron får mer än 1,7 MeV.'),
           ('En del av energin blir alltid gammastrålning', False,
            'Fosfor-32 sänder inte ut gammastrålning, och gammafotoner har bestämda energier.')]),
      [S('Den största energin', P('Ingen elektron får mer än ungefär 1,7 MeV. Det är den energi som frigörs vid sönderfallet.')),
       S('Energin delas', P('Vid beta-minus skickas både en elektron och en antineutrino ut. De delar på energin på olika sätt '
         'i varje sönderfall, så elektronernas energi varierar från 0 upp till 1,7 MeV. Det var så man förstod att '
         'neutrinon måste finnas.'))],
      'Energin delas mellan elektronen och en antineutrino.', 'Vilka partiklar skickas ut vid beta-minus?', 2,
      fig_spektrum(), raknare=False, formaga=('begrepp', 'resonemang')),
    U('antineutrinons energi ur spektrumet', BM,
      '<p>Grafen visar rörelseenergin hos elektronerna när fosfor-32 beta-minus-sönderfaller.</p>{FIG}'
      '<p>I ett av sönderfallen får elektronen rörelseenergin 0,50 MeV. Hur mycket energi får antineutrinon? Bortse från '
      'dotterkärnans rörelseenergi.</p>',
      Num(1.2, 'MeV', 0.02),
      [S('Den frigjorda energin ur grafen', P('Den största energi som en elektron kan få är energin som frigörs vid '
         'sönderfallet. Kurvan når noll vid ungefär 1,7 MeV.')),
       S('Energin delas: \\(E=E_e+E_{\\bar\\nu}\\)', M('E_{\\bar\\nu}=1{,}7\\ \\text{MeV}-0{,}50\\ \\text{MeV}=1{,}2\\ \\text{MeV}'))],
      'Antineutrinon får ungefär 1,2 MeV.', 'Hur stor energi får elektronen som mest?', 2,
      fig_spektrum(), raknare=False, formaga=('procedur', 'resonemang')),
    U('två gammafotoner från magnesium-24', BP,
      '<p>Natrium-24 beta-minus-sönderfaller till en exciterad magnesiumkärna. Magnesiumkärnan går till grundtillståndet i '
      'två steg och sänder ut två gammafotoner, γ₁ och γ₂.</p>{FIG}<p>Hur stor energi har var och en av fotonerna?</p>',
      Flera([Num(2.75, 'MeV', 0.01), Num(1.37, 'MeV', 0.01)], ['γ₁', 'γ₂']),
      [S('Varje foton tar med sig skillnaden mellan två nivåer', P('γ₁ sänds ut när kärnan går från 4,12 MeV till 1,37 MeV, '
         'och γ₂ när den går från 1,37 MeV till 0.')),
       S('Energin: \\(E_\\gamma=E_{\\text{före}}-E_{\\text{efter}}\\)', M('E_1=4{,}12\\ \\text{MeV}-1{,}37\\ \\text{MeV}=2{,}75\\ \\text{MeV}'),
         M('E_2=1{,}37\\ \\text{MeV}-0=1{,}37\\ \\text{MeV}')),
       S('Kontroll', P('Tillsammans har fotonerna energin \\(2{,}75+1{,}37=4{,}12\\) MeV, lika mycket som nivån 4,12 MeV.'))],
      'γ₁ har energin 2,75 MeV och γ₂ har 1,37 MeV.', 'Läs av nivåerna före och efter varje foton.', 2,
      fig_magnesium(), raknare=True, formaga=('procedur',)),
    U('röntgenstrålning efter elektroninfångning', BP,
      '<p>Järn-55 sönderfaller genom elektroninfångning. Kärnan fångar in en elektron från atomens innersta skal. Efteråt '
      'mäter man röntgenstrålning från atomen.</p><p>Varför uppstår röntgenstrålningen?</p>',
      Alt([('En elektron från ett yttre skal fyller platsen som blev tom och sänder ut en foton', True,
            'Elektronen faller till en lägre energinivå, och skillnaden blir en röntgenfoton.'),
           ('Kärnan sänder ut röntgenstrålning när protonen blir en neutron', False,
            'Strålning från kärnan efter ett sönderfall är gammastrålning. Röntgenstrålningen kommer från elektronskalen.'),
           ('Neutrinon bromsas i atomen och sänder ut strålning', False, 'Neutrinon passerar nästan aldrig något.'),
           ('Elektronen som fångas in sänder ut strålning på väg in i kärnan', False,
            'Den infångade elektronen försvinner in i kärnan och sänder inte ut någon röntgenfoton.')]),
      [S('Ett tomt hål i innersta skalet', P('När kärnan har fångat in en elektron saknas det en elektron i det innersta '
         'skalet.')),
       S('Elektronerna faller ner', P('En elektron från ett yttre skal faller ner och fyller hålet. Den går till en lägre '
         'energinivå, och energiskillnaden sänds ut som en röntgenfoton.'))],
      'En elektron från ett yttre skal fyller den tomma platsen och sänder ut en röntgenfoton.',
      'Vad saknas i atomen efter infångningen?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    ]


UPPG = uppgifter()
