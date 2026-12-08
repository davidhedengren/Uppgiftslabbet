"""Fy1, kraftmoment och jämvikt (moment). Nio uppgifter, sex på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 19 kort på nivå 1, men bara ett i delmomentet ”Stödkrafter och balkar” och tre i ”Tyngdpunkt och tippning”.
Här finns nya sammanhang i alla fyra delmomenten: en parkbänk där två personer sitter, en katt på en bräda mellan två stolar,
en hammares tyngdpunkt, en skottkärra, en mobil som hänger i taket, en parkeringsbom, en skiftnyckel som dras snett, en hantel
med olika vikter och en planka med en låda nära ena stödet.

Facit följer agent/FACITMALL.md: givet och sökt, formeln i en rubrik och en svarsrad. Momentjämvikt skrivs som
\\(\\sum M_\\text{medurs}=\\sum M_\\text{moturs}\\), som i områdets övriga facit.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy1_acceleration import pil
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'moment'
VARDESIFFROR = 2
NB = ' '
GRA = '#4a5b6a'
GRON = '#2f7d4a'
TRA = '#e9d3b0'
HAV = 'Momentjämvikt och hävstänger'
TYNG = 'Tyngdpunkt och tippning'
KRAFT = 'Kraftmoment och momentarm'
STOD = 'Stödkrafter och balkar'
MOM = 'Kraftmoment: \\(M=F\\cdot l\\)'
JMV = 'Momentjämvikt: \\(\\sum M_\\text{medurs}=\\sum M_\\text{moturs}\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def stod(x, y, b=16):
    """Triangelstöd med spetsen i (x, y)."""
    return f'<polygon points="{x},{y} {x - b},{y + 2 * b} {x + b},{y + 2 * b}" fill="#9aa6b2" stroke="{INK}" stroke-width="1.6"/>'


def mattlinje(x1, x2, y, s, farg=GRA):
    return (linje((x1, y), (x2, y), farg, 1.3) + linje((x1, y - 6), (x1, y + 6), farg, 1.3) + linje((x2, y - 6), (x2, y + 6), farg, 1.3)
            + text((x1 + x2) / 2, y - 7, s, 13, 'middle', farg, True))


def person(x, y, farg=INK):
    """Sittande figur med sätet i (x, y)."""
    return (f'<circle cx="{x}" cy="{y - 46}" r="9" fill="#fff" stroke="{farg}" stroke-width="2"/>'
            + linje((x, y - 37), (x, y), farg, 2.4) + linje((x, y), (x + 18, y), farg, 2.4) + linje((x + 18, y), (x + 18, y + 22), farg, 2.4)
            + linje((x, y - 26), (x + 14, y - 14), farg, 2.4))


# ------------------------------------------------------------------ figurer
def fig_bank():
    inre = (linje((20, 200), (420, 200), INK, 2)
            + f'<rect x="80" y="140" width="280" height="12" fill="{TRA}" stroke="{INK}" stroke-width="1.6"/>'
            + f'<rect x="100" y="152" width="10" height="48" fill="#9aa6b2" stroke="{INK}"/><rect x="330" y="152" width="10" height="48" fill="#9aa6b2" stroke="{INK}"/>'
            + person(150, 140) + person(270, 140)
            + text(158, 70, f'600{NB}N', 14, fill=ROD, bold=True) + text(278, 70, f'750{NB}N', 14, fill=ROD, bold=True)
            + text(220, 175, f'bänken 250{NB}N', 13, fill=GRA, bold=True))
    return svg(440, 215, 'En parkbänk på två ben. Två personer sitter på bänken. Den ena har tyngden 600 newton och den andra 750 newton. '
               'Bänken har tyngden 250 newton.', inre)


def fig_katt():
    def stol(x):
        return (f'<rect x="{x - 30}" y="120" width="60" height="10" fill="{TRA}" stroke="{INK}" stroke-width="1.4"/>'
                + linje((x - 26, 130), (x - 26, 200), INK, 2.4) + linje((x + 26, 130), (x + 26, 200), INK, 2.4))
    katt = (f'<ellipse cx="130" cy="98" rx="24" ry="12" fill="#e2a05a" stroke="{INK}" stroke-width="1.4"/>'
            + f'<circle cx="104" cy="86" r="10" fill="#e2a05a" stroke="{INK}" stroke-width="1.4"/>'
            + f'<polygon points="98,78 101,68 106,77" fill="#e2a05a" stroke="{INK}" stroke-width="1.2"/>'
            + f'<polygon points="104,77 110,68 112,79" fill="#e2a05a" stroke="{INK}" stroke-width="1.2"/>'
            + f'<path d="M154 96 Q 172 84 166 70" fill="none" stroke="{INK}" stroke-width="2"/>')
    inre = (linje((20, 200), (420, 200), INK, 2) + stol(80) + stol(360)
            + f'<rect x="56" y="110" width="328" height="10" fill="#c99a63" stroke="{INK}" stroke-width="1.4"/>' + katt
            + text(80, 225, 'vänster stol', 13, fill=GRA, bold=True) + text(360, 225, 'höger stol', 13, fill=GRA, bold=True))
    return svg(440, 240, 'En bräda ligger på två stolar. En katt ligger på brädan nära den vänstra stolen.', inre)


def fig_hammare():
    inre = (f'<rect x="60" y="92" width="300" height="16" rx="6" fill="{TRA}" stroke="{INK}" stroke-width="1.6"/>'
            + f'<rect x="350" y="50" width="40" height="100" rx="4" fill="#8d8d86" stroke="{INK}" stroke-width="1.8"/>')
    for x, b in ((70, 'A'), (205, 'B'), (325, 'C'), (370, 'D')):
        inre += f'<circle cx="{x}" cy="100" r="5" fill="{ROD}"/>' + text(x, 82 if b != 'D' else 40, b, 15, fill=ROD, bold=True)
    inre += text(130, 140, 'trähandtag', 13, fill=GRA, bold=True) + text(370, 170, 'järnhuvud', 13, fill=GRA, bold=True)
    return svg(440, 185, 'En hammare med ett långt trähandtag och ett tungt järnhuvud. Fyra punkter är markerade: A i handtagets ände, '
               'B mitt på handtaget, C på handtaget strax intill huvudet och D mitt i huvudet.', inre)


def fig_skottkarra():
    inre = (linje((20, 210), (420, 210), INK, 2)
            + f'<circle cx="70" cy="186" r="24" fill="#fff" stroke="{INK}" stroke-width="2.4"/><circle cx="70" cy="186" r="4" fill="{INK}"/>'
            + linje((70, 186), (390, 150), INK, 3)
            + f'<polygon points="90,140 210,128 196,178 100,184" fill="#7fa7cf" stroke="{INK}" stroke-width="1.6"/>'
            + linje((177, 180), (177, 240), GRA, 1.2) + pil((177, 150), (177, 205), ROD) + text(189, 200, f'600{NB}N', 14, 'start', ROD, True)
            + pil((390, 150), (390, 90), BLA) + text(400, 110, 'F', 16, 'start', BLA, True)
            + linje((70, 212), (70, 250), GRA, 1.2) + linje((390, 152), (390, 250), GRA, 1.2)
            + mattlinje(70, 177, 236, f'0,40{NB}m') + mattlinje(70, 390, 262, f'1,2{NB}m'))
    return svg(440, 275, 'En skottkärra med hjulet till vänster. Lasten har tyngden 600 newton och verkar 0,40 meter från hjulets axel. '
               'Handtagen är 1,2 meter från axeln, och där lyfter man med kraften F uppåt.', inre)


def fig_mobil():
    inre = (linje((20, 20), (420, 20), INK, 2) + linje((190, 20), (190, 80), INK, 1.4) + linje((70, 80), (370, 80), '#8a6a3c', 3)
            + linje((70, 80), (70, 130), INK, 1.2) + linje((370, 80), (370, 130), INK, 1.2)
            + f'<circle cx="70" cy="146" r="16" fill="#f3c06b" stroke="{INK}" stroke-width="1.6"/>'
            + f'<polygon points="370,130 386,165 354,165" fill="#9ec9a8" stroke="{INK}" stroke-width="1.6"/>'
            + text(70, 192, f'0,30{NB}N', 14, fill=ROD, bold=True) + text(370, 192, '?', 16, fill=ROD, bold=True)
            + mattlinje(70, 190, 64, f'12{NB}cm') + mattlinje(190, 370, 64, f'18{NB}cm'))
    return svg(440, 205, 'En mobil som hänger i taket i en tråd. En lätt pinne hänger i tråden. En stjärna med tyngden 0,30 newton hänger '
               '12 centimeter till vänster om tråden. En okänd figur hänger 18 centimeter till höger.', inre)


def fig_bom():
    inre = (linje((20, 200), (420, 200), INK, 2) + f'<rect x="40" y="90" width="30" height="110" fill="#9aa6b2" stroke="{INK}" stroke-width="1.6"/>'
            + f'<circle cx="55" cy="110" r="6" fill="{INK}"/>'
            + ''.join(f'<rect x="{55 + 30 * i}" y="103" width="30" height="14" fill="{ROD if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="1"/>'
                      for i in range(11))
            + f'<circle cx="220" cy="110" r="5" fill="{INK}"/>' + pil((220, 117), (220, 175), BLA) + text(232, 165, f'160{NB}N', 14, 'start', BLA, True)
            + text(55, 80, 'axel', 13, fill=GRA, bold=True)
            + mattlinje(55, 385, 140 + 92, f'3,0{NB}m') + linje((55, 117), (55, 240), GRA, 1.1, '4 3') + linje((385, 117), (385, 240), GRA, 1.1, '4 3'))
    return svg(440, 250, 'En parkeringsbom som är 3,0 meter lång. Den kan vrida sig kring en axel i vänstra änden. '
               'Bommens tyngd 160 newton verkar mitt på bommen.', inre)


def fig_nyckel():
    inre = (f'<circle cx="80" cy="150" r="22" fill="#c9d3dc" stroke="{INK}" stroke-width="1.8"/><circle cx="80" cy="150" r="4" fill="{INK}"/>'
            + f'<rect x="96" y="143" width="240" height="14" rx="6" fill="#8d8d86" stroke="{INK}" stroke-width="1.6"/>'
            + pil((330, 150), (270.4, 96.7), ROD) + text(262, 118, f'50{NB}N', 14, 'end', ROD, True)
            + linje((270.4, 96.7), (191.1, 25.8), ROD, 1.2, '5 4')
            + '<polyline points="197.1,31.1 191.8,37.1 185.8,31.8" fill="none" stroke="' + GRON + '" stroke-width="1.4"/>'
            + linje((80, 150), (191.1, 25.8), GRON, 1.6, '6 4') + text(122, 80, f'0,20{NB}m', 13, 'end', GRON, True)
            + linje((80, 175), (80, 200), GRA, 1.1) + linje((330, 160), (330, 200), GRA, 1.1) + mattlinje(80, 330, 192, f'0,30{NB}m'))
    return svg(440, 215, 'En skiftnyckel som griper om en mutter. Kraften 50 newton drar snett i nyckelns ände, 0,30 meter från mutterns mitt. '
               'Det vinkelräta avståndet från mutterns mitt till kraftens verkningslinje är 0,20 meter.', inre)


def fig_hantel():
    inre = (linje((80, 110), (360, 110), INK, 4)
            + f'<rect x="50" y="85" width="30" height="50" rx="4" fill="#5f6b76" stroke="{INK}" stroke-width="1.6"/>'
            + f'<rect x="360" y="65" width="44" height="90" rx="6" fill="#5f6b76" stroke="{INK}" stroke-width="1.6"/>'
            + text(65, 160, f'2,0{NB}kg', 14, fill=INK, bold=True) + text(382, 175, f'6,0{NB}kg', 14, fill=INK, bold=True)
            + mattlinje(65, 382, 40, f'0,40{NB}m'))
    return svg(440, 190, 'En hantel med en lätt stång. Vikten i ena änden har massan 2,0 kilogram och vikten i andra änden 6,0 kilogram. '
               'Avståndet mellan vikternas mittpunkter är 0,40 meter.', inre)


def fig_planka():
    inre = (f'<rect x="60" y="120" width="320" height="12" fill="{TRA}" stroke="{INK}" stroke-width="1.6"/>' + stod(70, 132) + stod(370, 132)
            + f'<rect x="115" y="82" width="60" height="38" fill="#c99a63" stroke="{INK}" stroke-width="1.6"/>'
            + text(145, 106, f'400{NB}N', 13, fill=INK, bold=True)
            + linje((70, 170), (70, 212), GRA, 1.1) + linje((145, 132), (145, 212), GRA, 1.1, '4 3') + linje((370, 170), (370, 212), GRA, 1.1)
            + mattlinje(70, 145, 200, f'1,0{NB}m') + mattlinje(70, 370, 230, f'4,0{NB}m', GRA)
            + text(44, 160, 'V', 15, fill=INK, bold=True) + text(396, 160, 'H', 15, fill=INK, bold=True))
    return svg(440, 245, 'En lätt planka som är 4,0 meter lång vilar på ett stöd i varje ände, V till vänster och H till höger. '
               'En låda med tyngden 400 newton står 1,0 meter från det vänstra stödet.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('parkbänken med två personer', STOD,
      '<p>Två personer sitter på en parkbänk. Den ena har tyngden 600 N och den andra 750 N. Bänken har tyngden 250 N.</p>{FIG}'
      '<p>Hur stor kraft verkar från marken på bänkens två ben tillsammans?</p>',
      Num(1600, 'N', 1e-9),
      [givet(['F_1=600\\ \\text{N}', 'F_2=750\\ \\text{N}', 'F_\\text{bänk}=250\\ \\text{N}'], 'stödkraften \\(N\\) från marken på båda benen.'),
       S('Kraftjämvikt: \\(F_\\text{upp}=F_\\text{ned}\\)', P('Bänken är i vila. Stödkrafterna uppåt tar ut alla tyngder nedåt.'),
         M('N=600\\ \\text{N}+750\\ \\text{N}+250\\ \\text{N}=1600\\ \\text{N}'))],
      'Marken trycker på de två benen med 1600 N tillsammans.', 'Bänken rör sig inte. Vad gäller då för krafterna uppåt och nedåt?', 1,
      fig_bank(), formaga=('procedur',)),
    U('katten på brädan mellan två stolar', STOD,
      '<p>En bräda ligger på två stolar. En katt lägger sig på brädan nära den vänstra stolen.</p>{FIG}'
      '<p>Vilken stol får bära mest av kattens tyngd?</p>',
      Alt([('Den vänstra stolen', True, 'Katten ligger närmast den stolen. Den stolen bär den största delen av tyngden.'),
           ('Den högra stolen', False, 'Den högra stolen är längre bort från katten och bär mindre.'),
           ('Stolarna bär lika mycket', False, 'Det gäller bara om katten ligger mitt emellan stolarna.'),
           ('Det beror på hur lång brädan är', False, 'Det som avgör är var katten ligger i förhållande till stolarna.')]),
      [S('Momentjämvikt kring den högra stolen: \\(N_V\\cdot l=F_\\text{katt}\\cdot l_\\text{katt}\\)',
         P('Katten är långt från den högra stolen, så \\(l_\\text{katt}\\) är nästan lika stor som avståndet \\(l\\) mellan stolarna. '
           'Då blir \\(N_V\\) nästan lika stor som kattens tyngd.')),
       S('Kraftjämvikt: \\(N_V+N_H=F_\\text{katt}\\)', P('Den högra stolen bär resten, som är en liten del.'))],
      'Den vänstra stolen bär mest.', 'Tänk dig att katten ligger precis ovanför den vänstra stolen. Vilken stol bär då allt?', 1,
      fig_katt(), formaga=('begrepp',)),
    U('hammarens tyngdpunkt', TYNG,
      '<p>En hammare har ett lätt trähandtag och ett tungt järnhuvud.</p>{FIG}<p>Vilken av punkterna A–D ligger närmast hammarens tyngdpunkt?</p>',
      Alt([('Punkten A', False, 'A är handtagets ände. Där finns nästan ingen massa.'),
           ('Punkten B', False, 'B är mitt på handtaget. Det vore tyngdpunkten om huvudet vore lika lätt som handtaget.'),
           ('Punkten C', True, 'Huvudet är mycket tyngre än handtaget, så tyngdpunkten ligger nära huvudet men lite ut på handtaget.'),
           ('Punkten D', False, 'Tyngdpunkten hamnar inte mitt i huvudet, eftersom handtaget också har en massa som drar den mot handtaget.')]),
      [S('Tyngdpunkten ligger där hammaren balanserar: \\(\\sum M_\\text{medurs}=\\sum M_\\text{moturs}\\)',
         P('Om hammaren läggs på ett stöd i tyngdpunkten väger den jämnt.')),
       S('Den tunga delen behöver en kort momentarm', P('Järnhuvudet är tungt, så stödet måste ligga nära huvudet. '
                                                       'Handtaget är lätt men långt och drar tyngdpunkten en liten bit ut på handtaget.'))],
      'Punkten C ligger närmast tyngdpunkten.', 'Var skulle du sätta fingret för att balansera hammaren?', 1,
      fig_hammare(), formaga=('begrepp',)),
    U('skottkärran med last', HAV,
      '<p>En skottkärra är lastad med sand. Lastens tyngd är 600 N och verkar 0,40 m från hjulets axel. Handtagen är 1,2 m från axeln. '
      'Bortse från skottkärrans egen tyngd.</p>{FIG}<p>Hur stor kraft uppåt behövs vid handtagen för att lyfta skottkärran?</p>',
      Num(200, 'N', 1e-9),
      [givet(['F_\\text{last}=600\\ \\text{N}', 'l_\\text{last}=0{,}40\\ \\text{m}', 'l_F=1{,}2\\ \\text{m}'], 'kraften \\(F\\) vid handtagen.'),
       S(JMV + ' kring hjulets axel', P('Lasten vrider skottkärran nedåt, kraften vid handtagen vrider den uppåt.'),
         M('F\\cdot1{,}2\\ \\text{m}=600\\ \\text{N}\\cdot0{,}40\\ \\text{m}')),
       S('Lös ut \\(F\\)', M('F=\\dfrac{600\\ \\text{N}\\cdot0{,}40\\ \\text{m}}{1{,}2\\ \\text{m}}=200\\ \\text{N}'))],
      'Det behövs kraften 200 N.', 'Välj hjulets axel som vridpunkt.', 1,
      fig_skottkarra(), formaga=('procedur',)),
    U('mobilen som hänger i taket', HAV,
      '<p>En mobil hänger i taket. En stjärna med tyngden 0,30 N hänger 12 cm till vänster om tråden, och en gran hänger 18 cm till höger. '
      'Pinnen väger nästan ingenting och är i balans.</p>{FIG}<p>Vilken tyngd har granen?</p>',
      Num(0.20, 'N', 1e-9),
      [givet(['F_\\text{stjärna}=0{,}30\\ \\text{N}', 'l_\\text{stjärna}=12\\ \\text{cm}', 'l_\\text{gran}=18\\ \\text{cm}'], 'granens tyngd \\(F\\).'),
       S(JMV + ' kring tråden', M('F\\cdot18\\ \\text{cm}=0{,}30\\ \\text{N}\\cdot12\\ \\text{cm}'),
         P('Längderna får stå i cm, eftersom enheten finns på båda sidor och tar ut sig.')),
       S('Lös ut \\(F\\)', M('F=\\dfrac{0{,}30\\ \\text{N}\\cdot12\\ \\text{cm}}{18\\ \\text{cm}}=0{,}20\\ \\text{N}'))],
      'Granen har tyngden 0,20 N.', 'Granen sitter längre ut än stjärnan. Ska den vara tyngre eller lättare?', 1,
      fig_mobil(), formaga=('procedur',)),
    U('parkeringsbommen', KRAFT,
      '<p>En parkeringsbom är 3,0 m lång och kan vrida sig kring en axel i ena änden. Bommens tyngd är 160 N och verkar mitt på bommen.</p>'
      '{FIG}<p>Hur stort kraftmoment ger bommens tyngd kring axeln?</p>',
      Num(240, 'Nm', 1e-9),
      [givet(['F=160\\ \\text{N}', 'l=\\dfrac{3{,}0\\ \\text{m}}{2}=1{,}5\\ \\text{m}'], 'kraftmomentet \\(M\\) kring axeln.'),
       S(MOM, P('Momentarmen är avståndet från axeln till mitten av bommen, där tyngden verkar.'),
         M('M=160\\ \\text{N}\\cdot1{,}5\\ \\text{m}=240\\ \\text{Nm}'))],
      'Kraftmomentet är 240 Nm.', 'Var verkar tyngden, och hur långt är det från axeln?', 1,
      fig_bom(), formaga=('procedur',)),
    U('skiftnyckeln som dras snett', KRAFT,
      '<p>Kraften 50 N drar snett i änden av en skiftnyckel, 0,30 m från mutterns mitt. Det vinkelräta avståndet från mutterns mitt '
      'till kraftens verkningslinje är 0,20 m.</p>{FIG}<p>Hur stort är kraftmomentet kring muttern?</p>',
      Num(10, 'Nm', 1e-9),
      [givet(['F=50\\ \\text{N}', 'l=0{,}20\\ \\text{m}\\ \\text{(vinkelrätt mot kraften)}'], 'kraftmomentet \\(M\\).'),
       S(MOM, P('Momentarmen \\(l\\) är det vinkelräta avståndet från vridpunkten till kraftens verkningslinje, alltså 0,20 m och inte 0,30 m.'),
         M('M=50\\ \\text{N}\\cdot0{,}20\\ \\text{m}=10\\ \\text{Nm}'))],
      'Kraftmomentet är 10 Nm.', 'Vilket av de två avstånden är momentarmen?', 2,
      fig_nyckel(), formaga=('begrepp', 'procedur')),
    U('hanteln med olika vikter', TYNG,
      '<p>En hantel har en lätt stång. Vikten i ena änden har massan 2,0 kg och vikten i andra änden 6,0 kg. '
      'Avståndet mellan vikternas mittpunkter är 0,40 m.</p>{FIG}'
      '<p>Hur långt från mitten av den tunga vikten ska du hålla stången för att hanteln ska vara i balans?</p>',
      Num(0.10, 'm', 1e-9),
      [givet(['m_1=2{,}0\\ \\text{kg}', 'm_2=6{,}0\\ \\text{kg}', '\\text{avstånd}\\ 0{,}40\\ \\text{m}'],
             'avståndet \\(x\\) från den tunga vikten till balanspunkten.'),
       S(JMV + ' kring handen', P('Om handen är \\(x\\) från den tunga vikten är den \\(0{,}40-x\\) från den lätta.'),
         M('6{,}0\\cdot g\\cdot x=2{,}0\\cdot g\\cdot(0{,}40-x)'), P('\\(g\\) finns på båda sidor och tar ut sig.')),
       S('Lös ut \\(x\\)', M('6{,}0x=0{,}80-2{,}0x'), M('8{,}0x=0{,}80\\quad\\Rightarrow\\quad x=0{,}10\\ \\text{m}'))],
      'Du ska hålla stången 0,10 m från mitten av den tunga vikten.', 'Den tunga vikten behöver kortare momentarm. Kalla avståndet till den för x.', 2,
      fig_hantel(), formaga=('procedur', 'problemlösning')),
    U('plankan med en låda nära ena stödet', STOD,
      '<p>En lätt planka är 4,0 m lång och vilar på ett stöd i varje ände. En låda med tyngden 400 N står 1,0 m från det vänstra stödet.</p>'
      '{FIG}<p>Hur stor kraft verkar från det högra stödet på plankan?</p>',
      Num(100, 'N', 1e-9),
      [givet(['F=400\\ \\text{N}', 'l_F=1{,}0\\ \\text{m}\\ \\text{från V}', 'l_H=4{,}0\\ \\text{m}\\ \\text{från V}'], 'stödkraften \\(N_H\\).'),
       S(JMV + ' kring det vänstra stödet', P('Stödkraften från V har ingen momentarm kring V och kommer inte med.'),
         M('N_H\\cdot4{,}0\\ \\text{m}=400\\ \\text{N}\\cdot1{,}0\\ \\text{m}')),
       S('Lös ut \\(N_H\\)', M('N_H=\\dfrac{400\\ \\text{N}\\cdot1{,}0\\ \\text{m}}{4{,}0\\ \\text{m}}=100\\ \\text{N}'),
         P('Kontroll: det vänstra stödet bär resten, \\(400\\ \\text{N}-100\\ \\text{N}=300\\ \\text{N}\\). Lådan står närmast V, och V bär mest.'))],
      'Det högra stödet trycker på plankan med 100 N.', 'Välj det vänstra stödet som vridpunkt.', 2,
      fig_planka(), formaga=('procedur',)),
]
