"""Fy1, Arkimedes princip (arkimedes). Tio uppgifter, sex på träningsnivå 1 och fyra på nivå 2 (2026-12-09).

Området hade 59 kort på nivå 1–2, och många var samma mening med nya tal (”Ett föremål är helt nedsänkt … Bestäm
lyftkraften.”). Här finns nya sammanhang och representationer: ett bräddkärl där vattnet rinner över i ett mätglas, ett
ägg som svävar i saltvatten, tre lika stora kulor av olika material (flerval), en ubåt som fyller sina tankar (flerval),
en kraftmätare där värdet i luft söks, ett fartyg som går från havet upp i en flod (flerval), en mättabell med tre
föremål (flerval om densitet), ett diagram över kraftmätarens utslag mot sänkdjupet, heliumballonger som ska lyfta en
leksak och en flotte av cellplast. Vattnets densitet står bara i kgInstruktion; luftens och heliumets densitet är
gasdensiteter och står i texten. g = 9,82 m/s² i facit som i övriga Fy1.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_fjadrar import morkt, tabell
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 6, None, 'arkimedes'
VARDESIFFROR = 2
G = 9.82
VOLYM = 'Lyftkraft och undanträngd volym'
JAMV = 'Lyftkraft och kraftjämvikt'
FLYT = 'Flytande kroppar'
VAG = 'Vägning i vätska'
BALL = 'Ballonger och lastförmåga'
GRA = '#4a5b6a'
VATTEN = '#cfe3f7'
VATTENKANT = '#7fb0de'
STEN = '#9aa3ad'
NB = '\u00a0'
ARK = 'Arkimedes princip: \\(F_L=\\rho_{\\text{vätska}}\\cdot V\\cdot g\\)'
KG_VATTEN = 'Vattnets densitet är 1000 kg/m³.'


def pil(p, q, farg=INK, w=2.4, spets=10):
    import math
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def rekt(x, y, b, h, fyll, kant=INK, w=1.8, rx=0):
    return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="{rx}" fill="{fyll}" stroke="{kant}" stroke-width="{w}"/>'


def kraftmatare(x, y0, y1, visning):
    """Kraftmätare mellan y0 och y1 med en ruta som visar värdet till höger."""
    ut = linje((x, y0 - 14), (x, y0), INK, 2)
    ut += rekt(x - 14, y0, 28, y1 - y0, '#f4f8fc', INK, 1.8, 5)
    for i in range(1, 6):
        yy = y0 + i * (y1 - y0) / 6
        ut += linje((x - 8, yy), (x + 8, yy), GRA, 1.2)
    ut += rekt(x + 26, y0 + 16, 74, 30, '#1d2733', INK, 1.4, 6) + text(x + 63, y0 + 37, visning, 17, 'middle', '#7CFC9A', True)
    return ut


# ------------------------------------------------------------------ figurer
def fig_braddkarl():
    ut = (f'<path d="M60 70 L60 230 L210 230 L210 70" fill="none" stroke="{INK}" stroke-width="2.4"/>'
          + f'<rect x="62" y="96" width="146" height="132" fill="{VATTEN}"/>'
          + linje((62, 96), (208, 96), VATTENKANT, 2)
          # pip som leder vattnet åt höger
          + f'<path d="M210 90 L262 118 L262 128 L210 102 Z" fill="#dce4ed" stroke="{INK}" stroke-width="1.6"/>'
          + linje((256, 128), (256, 160), VATTENKANT, 2.4, '4 4')
          # sten i tråd
          + linje((135, 24), (135, 150), INK, 1.6)
          + f'<ellipse cx="135" cy="170" rx="32" ry="22" fill="{STEN}" stroke="{INK}" stroke-width="1.8"/>'
          + text(135, 176, 'sten', 13, 'middle', INK, True)
          # mätglas
          + f'<path d="M222 164 L222 250 L292 250 L292 164" fill="none" stroke="{INK}" stroke-width="2"/>'
          + f'<rect x="224" y="222" width="66" height="26" fill="{VATTEN}"/>'
          + linje((224, 222), (290, 222), VATTENKANT, 2))
    for i, yy in enumerate(range(176, 248, 12)):
        ut += linje((222, yy), (232, yy), GRA, 1.2)
    ut += (linje((294, 222), (318, 222), BLA, 1.6) + text(322, 227, f'200{NB}ml', 15, 'start', BLA, True)
           + text(135, 252, 'bräddkärl', 13, 'middle', GRA, True) + text(257, 268, 'mätglas', 13, 'middle', GRA, True))
    return svg(420, 280, 'Ett bräddkärl är fullt med vatten upp till pipen. En sten i en tråd sänks ned helt under vattnet, '
                         'och vattnet som rinner ut genom pipen samlas i ett mätglas. Mätglaset visar 200 ml.', ut)


def fig_agg():
    ut = (rekt(150, 30, 120, 200, 'none', INK, 2.4, 4)
          + f'<rect x="152" y="58" width="116" height="170" fill="#dbe9f6"/>'
          + linje((152, 58), (268, 58), VATTENKANT, 2)
          + f'<ellipse cx="210" cy="142" rx="24" ry="32" fill="#f3e4c8" stroke="#8a6a12" stroke-width="1.8"/>'
          + linje((268, 190), (300, 190), GRA, 1.2) + text(304, 195, 'saltvatten', 14, 'start', INK, True)
          + linje((234, 142), (300, 120), GRA, 1.2) + text(304, 124, 'ägg', 14, 'start', INK, True))
    return svg(420, 250, 'Ett glas med saltvatten. Ett ägg svävar stilla mitt i vätskan, utan att röra botten eller ytan.', ut)


def fig_kulor():
    ut = (rekt(30, 40, 360, 190, 'none', INK, 2.2)
          + f'<rect x="32" y="62" width="356" height="166" fill="{VATTEN}"/>'
          + linje((32, 62), (388, 62), VATTENKANT, 2))
    for x, y, fyll, namn in [(100, 110, '#c99a5b', 'trä'), (210, 170, '#c9ced6', 'aluminium'), (320, 130, '#6e7681', 'bly')]:
        ut += (linje((x, 18), (x, y - 26), INK, 2.4)
               + f'<circle cx="{x}" cy="{y}" r="26" fill="{fyll}" stroke="{INK}" stroke-width="1.8"/>'
               + text(x, y + 46, namn, 14, 'middle', INK, True))
    return svg(420, 244, 'Tre lika stora kulor av trä, aluminium och bly hålls helt under vattenytan med var sin stång, '
                         'på olika djup.', ut)


def fig_ubat():
    ut = (f'<rect x="10" y="30" width="400" height="200" fill="{VATTEN}"/>'
          + linje((10, 30), (410, 30), VATTENKANT, 2)
          + f'<ellipse cx="210" cy="120" rx="150" ry="38" fill="#8a96a3" stroke="{INK}" stroke-width="2"/>'
          + rekt(180, 66, 50, 24, '#8a96a3', INK, 2, 4)
          + rekt(150, 122, 120, 26, '#f4f8fc', INK, 1.6, 4)
          + f'<rect x="151" y="137" width="118" height="10" fill="{BLA}" opacity="0.55"/>'
          + text(210, 116, 'tank', 13, 'middle', '#f4f8fc', True)
          + pil((300, 196), (246, 152), BLA, 2.6)
          + text(402, 222, 'vatten pumpas in', 14, 'end', BLA, True))
    return svg(420, 240, 'En ubåt svävar stilla under vattnet. Vatten pumpas in i en tank i ubåten.', ut)


def fig_kraftmatare_sten():
    ut = (linje((60, 16), (260, 16), INK, 3) + kraftmatare(160, 30, 120, f'2,6{NB}N')
          + linje((160, 120), (160, 186), INK, 1.6)
          + rekt(90, 140, 140, 110, 'none', INK, 2.2)
          + f'<rect x="92" y="160" width="136" height="88" fill="{VATTEN}"/>'
          + linje((92, 160), (228, 160), VATTENKANT, 2)
          + f'<ellipse cx="160" cy="206" rx="30" ry="20" fill="{STEN}" stroke="{INK}" stroke-width="1.8"/>'
          + text(160, 212, 'sten', 13, 'middle', INK, True))
    return svg(320, 262, 'En sten hänger i en kraftmätare och är helt under vattnet i en bägare. Kraftmätaren visar 2,6 N.', ut)


def fig_fartyg():
    ut = (f'<rect x="10" y="10" width="190" height="220" fill="#a9cdee"/>'
          + f'<path d="M200 10 L410 10 L410 104 L270 104 C 240 104 230 130 200 136 Z" fill="#eef5e6"/>'
          + f'<path d="M200 136 C 230 130 240 104 270 104 L410 104 L410 146 L270 146 C 250 146 236 170 200 176 Z" fill="#d6ebfb"/>'
          + f'<path d="M200 176 C 236 170 250 146 270 146 L410 146 L410 230 L200 230 Z" fill="#eef5e6"/>'
          + text(105, 36, 'havet', 15, 'middle', INK, True) + text(105, 56, '(saltvatten)', 13, 'middle', INK)
          + text(340, 88, 'floden (sötvatten)', 14, 'middle', INK, True)
          # fartyget sett uppifrån
          + '<path d="M60 140 L140 140 L160 150 L140 160 L60 160 Z" fill="#c8372d" stroke="#172b3a" stroke-width="1.6"/>'
          + pil((170, 150), (300, 126), INK, 2.4))
    return svg(420, 240, 'En karta sedd uppifrån. Ett lastfartyg ligger i havet med saltvatten och ska gå upp i en flod med '
                         'sötvatten.', ut)


def fig_graf():
    def kurva(x):
        return 6.0 - 1.5 * x / 5.0 if x <= 5 else 4.5

    def extra(X, Y):
        return text(X(8), Y(0) + 38, 'sänkdjup (cm)', 14, 'end') + text(X(0) + 8, Y(7) - 12, 'kraftmätaren (N)', 14, 'start')
    g = graf(420, 300, 0, 8, 0, 7, [(kurva, ROD)], [(v, str(v)) for v in range(0, 9)],
             [(v / 2, str(v // 2) if v % 2 == 0 else '') for v in range(0, 15)], xnamn='', ynamn='',
             marg=(46, 22, 34, 46), etikett='Diagram över kraftmätarens utslag mot sänkdjupet. Utslaget är 6,0 N vid '
             'sänkdjupet 0, minskar jämnt till 4,5 N vid 5 cm och är sedan 4,5 N fram till 8 cm.', extra=extra)
    return morkt(g)


def fig_ballong():
    ut = (f'<ellipse cx="210" cy="70" rx="44" ry="54" fill="#f2c94c" stroke="{INK}" stroke-width="1.8"/>'
          + '<path d="M204 123 L216 123 L210 131 Z" fill="#f2c94c" stroke="#172b3a" stroke-width="1.4"/>'
          + text(210, 66, 'helium', 14, 'middle', INK, True) + text(210, 86, f'12{NB}liter', 14, 'middle', INK, True)
          + '<path d="M210 131 C 200 160 222 180 210 206" fill="none" stroke="#172b3a" stroke-width="1.4"/>'
          # leksaken
          + rekt(186, 206, 48, 40, '#e87ba0', INK, 1.8, 8)
          + f'<circle cx="200" cy="222" r="3" fill="{INK}"/><circle cx="220" cy="222" r="3" fill="{INK}"/>'
          + text(250, 232, f'leksak 25{NB}g', 14, 'start', INK, True)
          + text(262, 40, f'ballongens gummi 2,0{NB}g', 13, 'start', GRA, True))
    return svg(420, 260, 'En heliumballong på 12 liter med en tråd ned till en leksak på 25 g. Ballongens gummi väger 2,0 g.', ut)


def fig_flotte():
    ut = (f'<rect x="10" y="130" width="400" height="100" fill="{VATTEN}"/>'
          + linje((10, 130), (410, 130), VATTENKANT, 2)
          + rekt(90, 104, 240, 40, '#f4f4f0', INK, 2, 4)
          + text(210, 129, 'cellplast', 14, 'middle', GRA, True)
          + rekt(130, 64, 50, 40, '#c99a5b', INK, 1.6) + rekt(184, 64, 50, 40, '#c99a5b', INK, 1.6)
          + rekt(157, 26, 50, 38, '#c99a5b', INK, 1.6) + text(286, 60, 'last ?', 15, 'start', ROD, True)
          + text(210, 176, f'flotten: V = 0,18{NB}m³, m = 3,0{NB}kg', 14, 'middle', INK, True))
    return svg(420, 240, 'En flotte av cellplast med lådor ovanpå flyter i vatten. Flottens volym är 0,18 m³ och dess massa '
                         'är 3,0 kg.', ut)


MATDATA = tabell(['Föremål', 'Kraftmätaren i luft', 'Kraftmätaren helt under vatten'],
                 [['A', f'5,0{NB}N', f'3,0{NB}N'], ['B', f'4,0{NB}N', f'3,5{NB}N'], ['C', f'2,4{NB}N', f'1,4{NB}N']])

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vattnet som rinner ur bräddkärlet', VOLYM,
      '<p>Ett bräddkärl är fyllt med vatten ända upp till pipen. En sten sänks ned helt under vattnet. Vattnet som rinner '
      'ut genom pipen samlas i ett mätglas.</p>{FIG}<p>Hur stor är lyftkraften på stenen?</p>',
      Num(1000 * 0.20e-3 * G, 'N', 0.02),
      [givet('Undanträngd volym \\(V=200\\ \\text{ml}=0{,}20\\ \\text{dm}^3=2{,}0\\cdot10^{-4}\\ \\text{m}^3\\), '
             'vattnets densitet \\(\\rho=1000\\ \\text{kg/m}^3\\), \\(g=9{,}82\\ \\text{m/s}^2\\). Sökt: lyftkraften \\(F_L\\).'),
       S(ARK, P('Vattnet i mätglaset är precis det vatten som stenen trängde undan.'),
         M('F_L=1000\\ \\text{kg/m}^3\\cdot2{,}0\\cdot10^{-4}\\ \\text{m}^3\\cdot9{,}82\\ \\text{m/s}^2'),
         M('F_L\\approx1{,}96\\ \\text{N}\\approx2{,}0\\ \\text{N}'))],
      'Lyftkraften på stenen är ungefär 2,0 N.', 'Vattnet i mätglaset är det vatten som stenen har trängt undan. Vad väger det?', 1,
      fig_braddkarl(), formaga=('procedur',), kg=KG_VATTEN),
    U('ägget som svävar i saltvatten', FLYT,
      '<p>Ett ägg med massan 60 g läggs i ett glas med saltvatten. Ägget svävar stilla mitt i vätskan.</p>{FIG}'
      '<p>Hur stor är lyftkraften på ägget?</p>',
      Num(0.060 * G, 'N', 0.006),
      [givet('\\(m=60\\ \\text{g}=0{,}060\\ \\text{kg}\\), \\(g=9{,}82\\ \\text{m/s}^2\\). Ägget är i vila. Sökt: lyftkraften \\(F_L\\).'),
       S('Kraftjämvikt: \\(F_L=mg\\)', P('Ägget står still, så lyftkraften uppåt är lika stor som tyngdkraften nedåt.'),
         M('F_L=0{,}060\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2\\approx0{,}59\\ \\text{N}'))],
      'Lyftkraften på ägget är ungefär 0,59 N.', 'Ägget rör sig inte. Vilka krafter tar ut varandra?', 1,
      fig_agg(), formaga=('procedur', 'begrepp')),
    U('tre lika stora kulor under vattnet', VOLYM,
      '<p>Tre lika stora kulor av trä, aluminium och bly hålls helt under vattenytan.</p>{FIG}'
      '<p>På vilken kula är lyftkraften störst?</p>',
      Alt([('Blykulan', False, 'Blykulan har störst massa, men lyftkraften beror inte på kulans eget material.'),
           ('Träkulan', False, 'Träkulan skulle flyta upp om den släpptes, men det beror på att den är lätt, inte på att '
                               'lyftkraften är större.'),
           ('Aluminiumkulan, eftersom den är djupast', False, 'När en kula är helt under ytan ändras inte lyftkraften med djupet.'),
           ('Lyftkraften är lika stor på alla tre', True, 'Kulorna tränger undan lika mycket vatten.')]),
      [S(ARK, P('Lyftkraften beror på vätskans densitet och den undanträngda volymen, inte på kulans material eller massa.')),
       S('Jämför kulorna', P('Kulorna är lika stora och helt under vattnet, så de tränger undan lika mycket vatten. '
                             'Lyftkraften är därför lika stor på alla tre. Det som skiljer är tyngdkraften: blykulan '
                             'sjunker om den släpps, och träkulan flyter upp.'))],
      'Lyftkraften är lika stor på alla tre kulorna.', 'Vad i formeln för lyftkraften skiljer sig mellan kulorna?', 1,
      fig_kulor(), formaga=('begrepp',)),
    U('ubåten som fyller sina tankar', JAMV,
      '<p>En ubåt svävar stilla under vattnet. Sedan pumpas mer vatten in i en tank i ubåten.</p>{FIG}'
      '<p>Vad händer med ubåten?</p>',
      Alt([('Den sjunker, eftersom tyngdkraften ökar medan lyftkraften är lika stor som förut', True,
            'Ubåtens yttre volym är densamma, så lyftkraften ändras inte. Vattnet i tanken gör ubåten tyngre.'),
           ('Den stiger, eftersom vattnet i tanken ger mer lyftkraft', False,
            'Lyftkraften beror på ubåtens yttre volym, och den ändras inte när tanken fylls.'),
           ('Den står kvar, eftersom vatten inte väger något under vattnet', False,
            'Vattnet i tanken har massa och följer med ubåten. Det ökar tyngdkraften på ubåten.'),
           ('Den sjunker, eftersom lyftkraften minskar', False, 'Ubåten tränger undan lika mycket vatten som förut, så '
                                                            'lyftkraften är oförändrad.')]),
      [S('Före: kraftjämvikt \\(F_L=mg\\)', P('Ubåten svävar stilla, så lyftkraften och tyngdkraften är lika stora.')),
       S(ARK, P('Ubåtens yttre volym ändras inte, så den tränger undan lika mycket vatten och lyftkraften är oförändrad.')),
       S('Efter: \\(mg>F_L\\)', P('Vattnet i tanken ökar ubåtens massa. Tyngdkraften blir större än lyftkraften, och ubåten '
                                  'sjunker. För att stiga pumpar ubåten ut vatten igen.'))],
      'Ubåten sjunker, eftersom tyngdkraften ökar medan lyftkraften är oförändrad.',
      'Ändras ubåtens yttre volym när tanken fylls? Vad ändras då?', 1,
      fig_ubat(), formaga=('begrepp', 'resonemang')),
    U('stenen i kraftmätaren i luft', VAG,
      '<p>En sten hänger i en kraftmätare och är helt under vattnet. Lyftkraften på stenen är 1,9 N.</p>{FIG}'
      '<p>Vad visar kraftmätaren när stenen i stället hänger i luften?</p>',
      Num(2.6 + 1.9, 'N', 0.045),
      [givet('Kraftmätaren under vattnet \\(F_{\\text{mätare}}=2{,}6\\) N, lyftkraften \\(F_L=1{,}9\\) N. '
             'Sökt: kraftmätarens utslag i luft, alltså tyngdkraften \\(mg\\).'),
       S('Kraftjämvikt under vattnet: \\(F_{\\text{mätare}}+F_L=mg\\)',
         P('Stenen hänger stilla. Kraftmätaren och vattnet håller tillsammans uppe stenen.'),
         M('mg=2{,}6\\ \\text{N}+1{,}9\\ \\text{N}=4{,}5\\ \\text{N}')),
       S('I luft', P('I luften finns ingen lyftkraft att tala om, så kraftmätaren bär hela tyngdkraften och visar 4,5 N.'))],
      'Kraftmätaren visar 4,5 N i luften.', 'Under vattnet hjälps kraftmätaren och vattnet åt att bära stenen.', 1,
      fig_kraftmatare_sten(), formaga=('procedur', 'begrepp')),
    U('lastfartyget som går upp i floden', FLYT,
      '<p>Ett lastfartyg går från havet upp i en flod. Havet har saltvatten, och floden har sötvatten. Lasten är densamma '
      'hela vägen.</p>{FIG}<p>Hur ligger fartyget i floden jämfört med i havet?</p>',
      Alt([('Djupare, eftersom sötvatten har lägre densitet', True,
            'Lyftkraften ska vara lika stor. Med lägre densitet måste fartyget tränga undan större volym.'),
           ('Grundare, eftersom sötvatten har lägre densitet', False,
            'Lägre densitet ger mindre lyftkraft per liter. Fartyget måste tränga undan mer vatten, inte mindre.'),
           ('Lika djupt, eftersom fartyget väger lika mycket', False,
            'Lyftkraften är lika stor, men den beror också på vattnets densitet. Då måste volymen ändras.'),
           ('Djupare, eftersom lyftkraften blir mindre än i havet', False,
            'Fartyget flyter i båda fallen, så lyftkraften är lika stor som tyngdkraften båda gångerna.')]),
      [S('Fartyget flyter: \\(F_L=mg\\)', P('Massan är densamma, så lyftkraften är lika stor i havet och i floden.')),
       S(ARK, P('Samma lyftkraft med mindre \\(\\rho_{\\text{vätska}}\\) kräver större undanträngd volym \\(V\\).')),
       S('Slutsats', P('Sötvattnet har lägre densitet än saltvattnet. Fartyget sjunker därför ned lite djupare i floden. '
                       'Därför har fartyg lastlinjer för både sötvatten och saltvatten.'))],
      'Fartyget ligger djupare i floden, eftersom sötvatten har lägre densitet.',
      'Lyftkraften är lika stor i båda fallen. Vad måste då ändras när vattnets densitet blir mindre?', 1,
      fig_fartyg(), formaga=('begrepp', 'resonemang')),
    U('vilket föremål som har störst densitet', VAG,
      '<p>Tre föremål vägs med en kraftmätare, först i luft och sedan helt under vatten.</p>' + MATDATA
      + '<p>Vilket föremål har störst densitet?</p>',
      Alt([('Föremål A', False, 'A har störst tyngd, men också störst lyftkraft, 2,0 N. Tyngden är 2,5 gånger lyftkraften.'),
           ('Föremål B', True, 'B tappar bara 0,5 N i vatten. Tyngden är 8 gånger lyftkraften, så B har störst densitet.'),
           ('Föremål C', False, 'C har lyftkraften 1,0 N, och tyngden är 2,4 gånger lyftkraften.'),
           ('Alla har samma densitet', False, 'Kvoten mellan tyngd och lyftkraft är olika för föremålen.')]),
      [S('Lyftkraften är skillnaden: \\(F_L=F_{\\text{luft}}-F_{\\text{vatten}}\\)',
         P('A: \\(5{,}0-3{,}0=2{,}0\\) N, B: \\(4{,}0-3{,}5=0{,}5\\) N, C: \\(2{,}4-1{,}4=1{,}0\\) N.')),
       S('Tyngd delat med lyftkraft: \\(\\dfrac{mg}{F_L}=\\dfrac{\\rho_{\\text{föremål}}}{\\rho_{\\text{vatten}}}\\)',
         P('Tyngden är \\(\\rho_{\\text{föremål}}Vg\\) och lyftkraften \\(\\rho_{\\text{vatten}}Vg\\). Volymen och \\(g\\) tar ut varandra, '
           'så kvoten säger hur många gånger tätare än vatten föremålet är.'),
         M('A:\\ \\dfrac{5{,}0}{2{,}0}=2{,}5'), M('B:\\ \\dfrac{4{,}0}{0{,}5}=8{,}0'), M('C:\\ \\dfrac{2{,}4}{1{,}0}=2{,}4')),
       S('Slutsats', P('B har störst densitet, ungefär 8 gånger vattnets. A är tyngst, men A har också mycket större volym.'))],
      'Föremål B har störst densitet.', 'Räkna ut lyftkraften på varje föremål och jämför den med föremålets tyngd.', 2,
      None, formaga=('problemlösning', 'begrepp')),
    U('cylindern som sänks ned i vatten', VAG,
      '<p>En metallcylinder hänger i en kraftmätare och sänks sakta ned i ett kärl med vatten. Diagrammet visar '
      'kraftmätarens utslag mot hur djupt cylinderns underkant är under vattenytan.</p>{FIG}'
      '<p>Hur stor volym har cylindern?</p>',
      Num(1.5 / (1000 * G) * 1e6, 'cm³', 1.6),
      [givet('Utslag i luft (sänkdjup 0): 6,0 N. Utslag när cylindern är helt under vattnet: 4,5 N. '
             'Vattnets densitet \\(\\rho=1000\\ \\text{kg/m}^3\\), \\(g=9{,}82\\ \\text{m/s}^2\\). Sökt: volymen \\(V\\).'),
       S('Lyftkraften är skillnaden: \\(F_L=F_{\\text{luft}}-F_{\\text{vatten}}\\)',
         P('Kurvan planar ut vid 5 cm. Där är cylindern helt under vattnet, och lyftkraften ökar inte mer.'),
         M('F_L=6{,}0\\ \\text{N}-4{,}5\\ \\text{N}=1{,}5\\ \\text{N}')),
       S(ARK + ' ger \\(V=\\dfrac{F_L}{\\rho g}\\)',
         M('V=\\dfrac{1{,}5\\ \\text{N}}{1000\\ \\text{kg/m}^3\\cdot9{,}82\\ \\text{m/s}^2}'),
         M('V\\approx1{,}53\\cdot10^{-4}\\ \\text{m}^3\\approx150\\ \\text{cm}^3'))],
      'Cylindern har volymen ungefär 150 cm³.',
      'Var i diagrammet är cylindern helt under vattnet? Hur stor är lyftkraften där?', 2,
      fig_graf(), formaga=('procedur', 'modellering'), kg=KG_VATTEN),
    U('heliumballonger som lyfter en leksak', BALL,
      '<p>En leksak med massan 25 g ska lyftas med heliumballonger. Varje ballong rymmer 12 liter helium, och gummit i '
      'varje ballong väger 2,0 g. '
      'Luften har densiteten 1,29 kg/m³ och heliumet 0,18 kg/m³.</p>{FIG}'
      '<p>Hur många ballonger behövs minst för att leksaken ska lyfta?</p>',
      Antal(3),
      [givet('\\(V=12\\ \\text{liter}=0{,}012\\ \\text{m}^3\\) per ballong, \\(\\rho_{\\text{luft}}=1{,}29\\ \\text{kg/m}^3\\), '
             '\\(\\rho_{\\text{He}}=0{,}18\\ \\text{kg/m}^3\\), gummi 2,0 g, leksak 25 g. Sökt: minsta antal ballonger.'),
       S(ARK.replace('vätska', 'luft') + ' för en ballong',
         M('F_L=1{,}29\\cdot0{,}012\\cdot9{,}82\\ \\text{N}\\approx0{,}152\\ \\text{N}')),
       S('Ballongens egen tyngd: \\(mg=(\\rho_{\\text{He}}V+m_{\\text{gummi}})\\,g\\)',
         M('mg=(0{,}18\\cdot0{,}012+0{,}0020)\\cdot9{,}82\\ \\text{N}'), M('mg\\approx0{,}041\\ \\text{N}'),
         P('Varje ballong kan alltså lyfta \\(0{,}152-0{,}041\\approx0{,}111\\) N extra.')),
       S('Jämför med leksakens tyngd: \\(F=mg\\)',
         M('F=0{,}025\\cdot9{,}82\\ \\text{N}\\approx0{,}246\\ \\text{N}'),
         M('\\dfrac{0{,}246\\ \\text{N}}{0{,}111\\ \\text{N}}\\approx2{,}2'),
         P('Två ballonger räcker inte. Det behövs tre.'))],
      'Det behövs minst 3 ballonger.', 'Hur mycket mer än sin egen tyngd kan en ballong lyfta?', 2,
      fig_ballong(), formaga=('problemlösning', 'modellering')),
    U('flotten av cellplast', BALL,
      '<p>En flotte av cellplast har volymen 0,18 m³ och massan 3,0 kg. Lådor lastas på flotten, som flyter i en sjö.</p>{FIG}'
      '<p>Hur stor massa kan lasten högst ha innan flotten hamnar helt under vattenytan?</p>',
      Num(1000 * 0.18 - 3.0, 'kg', 1.8),
      [givet('\\(V=0{,}18\\ \\text{m}^3\\), flottens massa 3,0 kg, vattnets densitet \\(\\rho=1000\\ \\text{kg/m}^3\\). '
             'Sökt: lastens största massa \\(m_{\\text{last}}\\).'),
       S(ARK + ' när hela flotten är under ytan',
         M('F_L=1000\\ \\text{kg/m}^3\\cdot0{,}18\\ \\text{m}^3\\cdot g'), M('F_L=180\\ \\text{kg}\\cdot g')),
       S('Flyter precis: \\(F_L=(m_{\\text{flotte}}+m_{\\text{last}})\\,g\\)', P('\\(g\\) finns i båda leden och tar ut varandra.'),
         M('180\\ \\text{kg}=3{,}0\\ \\text{kg}+m_{\\text{last}}'), M('m_{\\text{last}}=177\\ \\text{kg}\\approx180\\ \\text{kg}'))],
      'Lasten kan högst ha massan ungefär 180 kg.',
      'Hur stor massa vatten tränger hela flotten undan? Vad ska den massan räcka till?', 2,
      fig_flotte(), formaga=('problemlösning', 'modellering'), kg=KG_VATTEN),
]
