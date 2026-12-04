"""Fy2, Atomens struktur. Tio uppgifter på träningsnivå 1–2 (2026-12-04).

Området handlade nästan bara om väteatomens nivåformel. Här: natriumlampans gula ljus (våglängd), antalet
spektrallinjer från n = 4, en väteatom som faller från n = 3 till grundtillståndet, vilken foton en tänkt atom kan
absorbera (flerval), absorptionsspektrum från kall natriumgas (flerval), en blå laser (fotonenergi i eV), en foton
på 10,2 eV (vilken sorts strålning, flerval), ett lysrör där atomen faller i två steg, en neonskylt (fotonenergi i J)
och en elektron som krockar med en väteatom (rörelseenergin efteråt).
Inga konstanter står i texten. Svaren avrundas till samma två värdesiffror med h = 6,626·10⁻³⁴ Js,
c = 2,998·10⁸ eller 3,00·10⁸ m/s och 1 eV = 1,602·10⁻¹⁹ J.
"""
from .figurer import BLA, GRON, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet, pil
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter2.js', 4, None, 'atomstruktur'
VARDESIFFROR = 2
VATE = 'Energinivåer i väteatomen'
SPEKTRUM = 'Spektrallinjer och fotoner'

H, E = 6.626e-34, 1.602e-19


def tva(x):
    return float(f'{x:.2g}')


for c in (2.998e8, 3.00e8):
    assert tva(H * c / (2.10 * E)) == tva(H * 2.998e8 / (2.10 * E))
    assert tva(H * c / 405e-9 / E) == 3.1
    assert tva(H * c / 640e-9) == 3.1e-19
LAMBDA_NA = H * 2.998e8 / (2.10 * E)
assert tva(LAMBDA_NA * 1e9) == 590

FOTON = 'Fotonens energi: \\(E=hf=\\dfrac{hc}{\\lambda}\\)'
OVERGANG = 'Övergång mellan nivåer: \\(E_{\\text{foton}}=E_{\\text{övre}}-E_{\\text{undre}}\\)'


# ------------------------------------------------------------------ figurer
def fmt(e):
    if e == 0:
        return '0'
    s = f'{e:.2f}' if round(e, 1) != e else f'{e:.1f}'
    return s.replace('.', ',').replace('-', '−')


def nivaer(nivaer, pilar=(), w=420, h=230, etikett='Energinivådiagram', e0=None, e1=None, x0=90, x1=300, enh='eV', ypos=None):
    """nivaer: [(E, text till höger)], pilar: [(Efrån, Etill, x, färg)]."""
    lo = min(e for e, _ in nivaer) if e0 is None else e0
    hi = max(e for e, _ in nivaer) if e1 is None else e1
    Y = lambda v: ypos[v] if ypos else 200 - (v - lo) / (hi - lo) * 170  # noqa: E731
    ut = linje((x0 - 30, 205), (x0 - 30, 20), INK, 1.4) + text(x0 - 34, 16, f'E ({enh})', 13, 'start')
    for e, s in nivaer:
        ut += linje((x0, Y(e)), (x1, Y(e)), INK, 2.4) + text(x0 - 36, Y(e) + 5, fmt(e), 13, 'end')
        if s:
            ut += text(x1 + 8, Y(e) + 5, s, 13, 'start', '#4a5b6a')
    for a, b, x, farg in pilar:
        ut += pil((x, Y(a)), (x, Y(b)), farg, 2.4)
    return svg(w, h, etikett, ut)


def fig_natrium():
    inre = (f'<circle cx="110" cy="90" r="40" fill="#ffd95a" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="96" y="128" width="28" height="30" fill="#9aa9b6" stroke="{INK}"/>'
            + ''.join(linje((160 + 10 * i, 90 - 30 + 15 * i), (190 + 10 * i, 90 - 30 + 15 * i), '#e0a800', 2) for i in range(5)))
    inre += (linje((250, 60), (390, 60), INK, 2.4) + linje((250, 150), (390, 150), INK, 2.4) + pil((268, 62), (268, 148), '#e0a800')
             + text(282, 50, '2,10 eV över grundnivån', 12, 'start', INK) + text(282, 168, 'grundnivån', 12, 'start', INK)
             + text(110, 190, 'natriumlampa', 14, fill=INK, bold=True))
    return svg(420, 205, 'En natriumlampa och två nivåer i natriumatomen. Den övre ligger 2,10 elektronvolt över grundnivån.', inre)


def fig_vate4():
    yp = {-13.6: 200, -3.4: 130, -1.51: 85, -0.85: 45}
    return nivaer([(-13.6, 'n = 1'), (-3.4, 'n = 2'), (-1.51, 'n = 3'), (-0.85, 'n = 4')], ypos=yp,
                  etikett='Väteatomens fyra lägsta energinivåer, n = 1 till n = 4, inte skalenligt. Elektronen är på nivån n = 4.') \
        .replace('</svg>', f'<circle cx="200" cy="45" r="6" fill="{ROD}"/>' + text(300, 224, '(inte skalenligt)', 12, 'end', '#5b6b78') + '</svg>')


def fig_vate3():
    return nivaer([(-13.6, 'n = 1'), (-3.4, 'n = 2'), (-1.51, 'n = 3')], [(-1.51, -13.6, 200, ROD)],
                  etikett='Väteatomens tre lägsta energinivåer med en pil från n = 3 ned till n = 1.', e1=0)


TANKT = [(-8.0, 'grundtillstånd'), (-3.0, ''), (-1.5, '')]


def fig_tankt():
    return nivaer(TANKT, etikett='En tänkt atom med energinivåerna −8,0, −3,0 och −1,5 elektronvolt. Atomen är i grundtillståndet.', e1=0)


def fig_absorption():
    def band(y, morka, tit):
        ut = ''.join(f'<rect x="{60 + 3 * i}" y="{y}" width="3" height="34" fill="hsl({270 - i * 2.7:.0f},85%,55%)"/>' for i in range(100))
        ut += ''.join(f'<rect x="{x}" y="{y}" width="4" height="34" fill="#111"/>' for x in morka)
        return ut + text(56, y + 22, tit, 13, 'end', INK)
    inre = (f'<circle cx="40" cy="40" r="14" fill="#fffbe8" stroke="{INK}"/>' + pil((58, 40), (120, 40), '#c9a200')
            + f'<rect x="122" y="22" width="90" height="36" rx="8" fill="#fff2b8" stroke="{INK}"/>' + text(167, 45, 'kall Na-gas', 12)
            + pil((214, 40), (276, 40), '#c9a200') + f'<path d="M280 22 L310 58 L250 58 Z" fill="#e6eef6" stroke="{INK}"/>'
            + text(330, 45, 'prisma', 12, 'start') + band(110, [], 'vitt ljus') + band(160, [], '?')
            + text(210, 208, 'Hur ser spektrumet ut efter gasen?', 13, fill=INK))
    return svg(420, 220, 'Vitt ljus går genom kall natriumgas och sedan genom ett prisma.', inre)


def fig_laser():
    inre = (f'<rect x="40" y="80" width="120" height="40" rx="8" fill="#dbe4ec" stroke="{INK}" stroke-width="2"/>'
            + linje((160, 100), (380, 100), '#4b3bd6', 4) + text(270, 86, 'λ = 405 nm', 15, fill='#4b3bd6', bold=True)
            + text(100, 145, 'blå laser', 14, fill=INK))
    return svg(420, 170, 'En laser som sänder ut blått ljus med våglängden 405 nanometer.', inre)


def fig_lysror():
    return nivaer([(0, 'grundtillstånd'), (2.6, 'mellannivå'), (4.9, 'exciterad')],
                  [(4.9, 2.6, 160, ROD), (2.6, 0, 160, GRON), (0, 4.9, 120, BLA)],
                  etikett='Tre nivåer i en atom i ett lysrör: 0, en mellannivå och 4,9 elektronvolt. En pil uppåt och två pilar nedåt.',
                  e0=0, e1=5.5).replace('>2,6<', '>?<')


def fig_neon():
    inre = (f'<rect x="40" y="30" width="340" height="100" rx="14" fill="#2b2f36"/>'
            + '<text x="210" y="104" font-family="Arial,sans-serif" font-size="58" font-weight="bold" text-anchor="middle" '
            'fill="none" stroke="#ff4d4d" stroke-width="3">ÖPPET</text>' + text(210, 165, 'neon: rött ljus, λ = 640 nm', 15, fill=ROD, bold=True))
    return svg(420, 190, 'En neonskylt som lyser rött med våglängden 640 nanometer.', inre)


def fig_krock():
    inre = (f'<circle cx="60" cy="70" r="7" fill="{BLA}"/>' + pil((72, 70), (150, 70), BLA) + text(110, 56, '11,0 eV', 14, fill=BLA, bold=True)
            + f'<circle cx="210" cy="70" r="22" fill="#f1f4f7" stroke="{INK}" stroke-width="2"/>' + text(210, 75, 'H', 15, bold=True)
            + text(210, 116, 'grundtillstånd', 12, fill='#4a5b6a'))
    niv = [(-13.6, 'n = 1'), (-3.4, 'n = 2'), (-1.51, 'n = 3')]
    Y = lambda v: 200 - (v + 13.6) / 13.6 * 160  # noqa: E731
    for e, s in niv:
        inre += linje((280, Y(e)), (360, Y(e)), INK, 2.2) + text(366, Y(e) + 5, s, 12, 'start', '#4a5b6a') + text(274, Y(e) + 5, f'{e}'.replace('.', ',').replace('-', '−'), 12, 'end')
    return svg(420, 215, 'En elektron med rörelseenergin 11,0 elektronvolt på väg mot en väteatom i grundtillståndet, och väteatomens tre lägsta nivåer.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('natriumlampans gula ljus', SPEKTRUM,
      '<p>En natriumlampa lyser gult. Ljuset kommer från övergångar från en nivå som ligger 2,10 eV över grundnivån ned till grundnivån.</p>{FIG}'
      '<p>Bestäm ljusets våglängd.</p>',
      Num(LAMBDA_NA * 1e9, 'nm', 0.5),
      [givet('\\(E=2{,}10\\) eV \\(=2{,}10\\cdot1{,}602\\cdot10^{-19}\\) J \\(\\approx3{,}36\\cdot10^{-19}\\) J. Sökt: \\(\\lambda\\).'),
       S(FOTON + ', lös ut \\(\\lambda=\\dfrac{hc}{E}\\)',
         M('\\lambda=\\frac{6{,}626\\cdot10^{-34}\\cdot2{,}998\\cdot10^{8}}{3{,}36\\cdot10^{-19}}\\ \\text{m}'), M('\\lambda\\approx5{,}9\\cdot10^{-7}\\ \\text{m}=590\\ \\text{nm}'))],
      'Våglängden är ungefär 590 nm.', 'Gör om energin till joule. Vilket samband kopplar fotonens energi till våglängden?', 2,
      fig_natrium(), formaga=('procedur',), kg='Svara i nm.'),
    U('spektrallinjer från nivån n = 4', VATE,
      '<p>En väteatom är exciterad till nivån \\(n=4\\). Elektronen kan falla tillbaka till grundtillståndet i ett eller flera steg.</p>{FIG}'
      '<p>Hur många olika spektrallinjer kan bildas?</p>',
      Antal(6, 'linjer'),
      [S('Varje par av nivåer ger en linje: \\(\\dbinom{4}{2}=\\dfrac{4\\cdot3}{2}\\)', P('Elektronen kan hoppa mellan vilka två nivåer som helst nedåt.')),
       S('Räkna övergångarna', P('Från \\(n=4\\): till 3, 2 och 1. Från \\(n=3\\): till 2 och 1. Från \\(n=2\\): till 1.'), M('3+2+1=6'))],
      'Det kan bildas 6 olika spektrallinjer.', 'Räkna alla möjliga hopp nedåt mellan två nivåer.', 1,
      fig_vate4(), raknare=False, formaga=('begrepp',)),
    U('väteatomen faller från n = 3 till grundtillståndet', VATE,
      '<p>Figuren visar väteatomens tre lägsta energinivåer. Elektronen faller direkt från \\(n=3\\) till \\(n=1\\).</p>{FIG}'
      '<p>Hur stor energi har den foton som sänds ut?</p>',
      Num(13.6 - 1.51, 'eV', 0.01),
      [givet('\\(E_3=-1{,}51\\) eV, \\(E_1=-13{,}6\\) eV. Sökt: fotonens energi.'),
       S(OVERGANG, M('E_{\\text{foton}}=-1{,}51\\ \\text{eV}-(-13{,}6\\ \\text{eV})\\approx12\\ \\text{eV}'),
         P('Fotonen har hög energi. Den är ultraviolett.'))],
      'Fotonen har energin ungefär 12 eV.', 'Fotonens energi är skillnaden mellan nivåerna.', 1,
      fig_vate3(), formaga=('procedur',)),
    U('vilken foton kan en tänkt atom absorbera', SPEKTRUM,
      '<p>En tänkt atom har bara de tre energinivåerna i figuren. Atomen är i grundtillståndet.</p>{FIG}'
      '<p>Vilken av fotonerna kan atomen absorbera?</p>',
      Alt([('En foton med energin 5,0 eV', True, 'Den lyfter elektronen från −8,0 eV till −3,0 eV.'),
           ('En foton med energin 3,0 eV', False, '3,0 eV är nivåns energivärde utan minustecken, inte en skillnad mellan två nivåer.'),
           ('En foton med energin 1,5 eV', False, '1,5 eV är skillnaden mellan de två övre nivåerna, men atomen är i grundtillståndet.'),
           ('En foton med energin 4,0 eV', False, 'Ingen nivå ligger 4,0 eV över grundtillståndet, så fotonen absorberas inte.')]),
      [S(OVERGANG, P('En foton absorberas bara om dess energi exakt lyfter elektronen till en annan nivå, eller lossar den helt.')),
       S('Möjliga hopp från grundtillståndet', M('-3{,}0-(-8{,}0)=5{,}0\\ \\text{eV}'), M('-1{,}5-(-8{,}0)=6{,}5\\ \\text{eV}'),
         P('Bland alternativen passar bara 5,0 eV.'))],
      'Fotonen med energin 5,0 eV kan absorberas.', 'Vilka energier krävs för att lyfta elektronen från grundtillståndet till de andra nivåerna?', 2,
      fig_tankt(), raknare=False, formaga=('begrepp', 'procedur')),
    U('vitt ljus genom kall natriumgas', SPEKTRUM,
      '<p>Vitt ljus går genom en behållare med kall natriumgas och sedan genom ett prisma.</p>{FIG}<p>Hur ser spektrumet ut?</p>',
      Alt([('Ett regnbågsspektrum med mörka linjer på natriums våglängder.', True, 'Natriumatomerna absorberar just de fotoner som passar deras nivåskillnader.'),
           ('Bara några ljusa linjer på natriums våglängder.', False, 'Det är natriums emissionsspektrum. Det ser man när gasen själv lyser, till exempel när den hettas upp.'),
           ('Ett regnbågsspektrum utan linjer.', False, 'Gasen absorberar vissa våglängder, så de saknas i spektrumet.'),
           ('Ett helt gult spektrum.', False, 'Gasen färgar inte ljuset gult. Den tar bara bort några få våglängder.')]),
      [S('Absorption: \\(E_{\\text{foton}}=E_{\\text{övre}}-E_{\\text{undre}}\\)', P('En kall gas har atomerna i grundtillståndet. De absorberar fotoner som precis räcker för ett hopp uppåt.')),
       S('Resultatet är ett absorptionsspektrum', P('Alla andra våglängder går igenom. Därför syns ett kontinuerligt spektrum med mörka linjer, på samma ställen som natriums ljusa emissionslinjer.'))],
      'Man ser ett regnbågsspektrum med mörka linjer där natrium har sina spektrallinjer.', 'Vilka fotoner kan atomerna i gasen ta upp?', 1,
      fig_absorption(), raknare=False, formaga=('begrepp',)),
    U('fotonenergin i en blå laser', SPEKTRUM,
      '<p>En blå laser sänder ut ljus med våglängden 405 nm.</p>{FIG}<p>Hur stor energi har en foton?</p>',
      Num(H * 2.998e8 / 405e-9 / E, 'eV', 0.01),
      [givet('\\(\\lambda=405\\) nm \\(=4{,}05\\cdot10^{-7}\\) m. Sökt: fotonens energi i eV.'),
       S(FOTON, M('E=\\frac{6{,}626\\cdot10^{-34}\\cdot2{,}998\\cdot10^{8}}{4{,}05\\cdot10^{-7}}\\ \\text{J}'), M('E\\approx4{,}90\\cdot10^{-19}\\ \\text{J}')),
       S('Till elektronvolt: \\(1\\ \\text{eV}=1{,}602\\cdot10^{-19}\\) J', M('E=\\frac{4{,}90\\cdot10^{-19}}{1{,}602\\cdot10^{-19}}\\ \\text{eV}\\approx3{,}1\\ \\text{eV}'))],
      'Fotonen har energin ungefär 3,1 eV.', 'Räkna först energin i joule och gör sedan om till elektronvolt.', 1,
      fig_laser(), formaga=('procedur',), kg='Svara i eV.'),
    U('vilken strålning en foton på 10,2 eV är', SPEKTRUM,
      '<p>När en väteatom faller från \\(n=2\\) till \\(n=1\\) sänds en foton med energin 10,2 eV ut.</p>'
      '<p>Vilken sorts strålning är det?</p>',
      Alt([('Ultraviolett strålning', True, 'Våglängden blir ungefär 120 nm, kortare än synligt ljus.'),
           ('Violett synligt ljus', False, 'Synligt ljus har fotonenergier på ungefär 1,6–3,3 eV. 10,2 eV är mycket mer.'),
           ('Infraröd strålning', False, 'Infraröda fotoner har lägre energi än synligt ljus, inte högre.'),
           ('Röntgenstrålning', False, 'Röntgenfotoner har energier från omkring 100 eV och uppåt.')]),
      [S(FOTON + ', lös ut \\(\\lambda=\\dfrac{hc}{E}\\)', M('E=10{,}2\\cdot1{,}602\\cdot10^{-19}\\ \\text{J}\\approx1{,}63\\cdot10^{-18}\\ \\text{J}'),
         M('\\lambda=\\frac{6{,}626\\cdot10^{-34}\\cdot2{,}998\\cdot10^{8}}{1{,}63\\cdot10^{-18}}\\ \\text{m}'), M('\\lambda\\approx1{,}2\\cdot10^{-7}\\ \\text{m}')),
       S('Jämför med synligt ljus, 400–700 nm', P('120 nm är kortare än violett ljus, alltså ultraviolett strålning.'))],
      'Det är ultraviolett strålning.', 'Räkna ut våglängden och jämför med det synliga området.', 2,
      formaga=('procedur', 'begrepp')),
    U('atomen i ett lysrör faller i två steg', SPEKTRUM,
      '<p>I ett lysrör exciteras en atom till en nivå 4,9 eV över grundtillståndet. Atomen faller tillbaka i två steg via en mellannivå. '
      'Den ena fotonen har energin 2,3 eV.</p>{FIG}<p>Hur stor energi har den andra fotonen?</p>',
      Num(2.6, 'eV', 0.001),
      [givet('Hela fallet är 4,9 eV, det ena steget ger en foton på 2,3 eV. Sökt: den andra fotonens energi.'),
       S('Energin bevaras: \\(E_1+E_2=4{,}9\\) eV', M('E_2=4{,}9\\ \\text{eV}-2{,}3\\ \\text{eV}=2{,}6\\ \\text{eV}'),
         P('De två fotonerna tillsammans bär bort lika mycket energi som atomen fick.'))],
      'Den andra fotonen har energin 2,6 eV.', 'Hur mycket energi måste de två fotonerna bära bort tillsammans?', 1,
      fig_lysror(), raknare=False, formaga=('procedur', 'begrepp')),
    U('fotonenergin i en neonskylt', SPEKTRUM,
      '<p>En neonskylt lyser rött med våglängden 640 nm.</p>{FIG}<p>Hur stor energi i joule har en foton?</p>',
      Num(H * 2.998e8 / 640e-9, 'J', 0.002e-19),
      [givet('\\(\\lambda=640\\) nm \\(=6{,}40\\cdot10^{-7}\\) m. Sökt: fotonens energi \\(E\\).'),
       S(FOTON, M('E=\\frac{6{,}626\\cdot10^{-34}\\ \\text{Js}\\cdot2{,}998\\cdot10^{8}\\ \\text{m/s}}{6{,}40\\cdot10^{-7}\\ \\text{m}}'),
         M('E\\approx3{,}1\\cdot10^{-19}\\ \\text{J}'))],
      'Fotonen har energin ungefär \\(3{,}1\\cdot10^{-19}\\) J.', 'Vilket samband ger fotonens energi ur våglängden?', 1,
      fig_neon(), formaga=('procedur',)),
    U('en elektron som krockar med en väteatom', VATE,
      '<p>En elektron med rörelseenergin 11,0 eV krockar med en väteatom i grundtillståndet. Väteatomen exciteras till \\(n=2\\).</p>{FIG}'
      '<p>Hur stor rörelseenergi har elektronen kvar efter krocken?</p>',
      Num(round(11.0 - (13.6 - 3.4), 2), 'eV', 0.001),
      [givet('Elektronens rörelseenergi 11,0 eV, \\(E_1=-13{,}6\\) eV, \\(E_2=-3{,}4\\) eV. Sökt: rörelseenergin efteråt.'),
       S(OVERGANG.replace('E_{\\text{foton}}', '\\Delta E'), M('\\Delta E=-3{,}4-(-13{,}6)=10{,}2\\ \\text{eV}'),
         P('Så mycket energi tar atomen från elektronen.')),
       S('Energin bevaras: \\(E_{k,\\text{efter}}=E_{k,\\text{före}}-\\Delta E\\)', M('E_{k,\\text{efter}}=11{,}0-10{,}2=0{,}8\\ \\text{eV}'),
         P('En elektron kan ge bort en del av sin energi. En foton måste däremot ha precis rätt energi för att absorberas.'))],
      'Elektronen har rörelseenergin 0,8 eV kvar.', 'Hur mycket energi behöver väteatomen för att komma upp till \\(n=2\\)?', 2,
      fig_krock(), raknare=False, formaga=('procedur', 'begrepp')),
]
