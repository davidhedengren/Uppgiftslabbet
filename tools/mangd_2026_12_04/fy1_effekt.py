"""Fy1, effekt och verkningsgrad (effekt). Nio uppgifter, sju på nivå 1 och två på nivå 2 (2026-12-08).

Området hade 20 kort på nivå 1, och de flesta var en ren insättning om ”en maskin” eller ”en motor”. Här finns vardagliga
sammanhang och andra frågeformer: en mixer, två kranar som lyfter samma last på olika lång tid (flerval), en cyklist och ett
tåg (P = F·v), två lampor i ett stapeldiagram (flerval om verkningsgrad), en solcellspanel, en elbil som laddas, en elev som
springer uppför en trappa och en bastu där elen kostar pengar.

Facit följer agent/FACITMALL.md: givet och sökt, formeln i en rubrik och en svarsrad. Svaret i procent och elpriset står i
kgInstruktion respektive i uppgiften, eftersom elpriset hör till situationen.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy1_acceleration import pil
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 5, None, 'effekt'
VARDESIFFROR = 2
NB = '\u00a0'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
GUL = '#f3c06b'
PWT = 'Effekt P = W/t'
VERK = 'Verkningsgrad'
PFV = 'Effekt och fart (P = F·v)'
KWH = 'Energi i kWh och vardagen'
EFF = 'Effekt: \\(P=\\dfrac{W}{t}\\)'
FART = 'Effekt och fart: \\(P=F\\cdot v\\)'
ETA = 'Verkningsgrad: \\(\\eta=\\dfrac{P_\\text{nyttig}}{P_\\text{tillförd}}\\)'
ENERGI = 'Energi: \\(E=P\\cdot t\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


# ------------------------------------------------------------------ figurer
def fig_kranar():
    def kran(x, namn, tid):
        return (f'<rect x="{x}" y="40" width="12" height="170" fill="{GUL}" stroke="{INK}" stroke-width="1.4"/>'
                + f'<rect x="{x}" y="40" width="110" height="10" fill="{GUL}" stroke="{INK}" stroke-width="1.4"/>'
                + linje((x + 96, 50), (x + 96, 120), INK, 1.4)
                + f'<rect x="{x + 80}" y="120" width="32" height="26" fill="#c99a63" stroke="{INK}" stroke-width="1.4"/>'
                + pil((x + 130, 150), (x + 130, 90), GRON, 2) + text(x + 6, 30, namn, 15, 'middle', INK, True)
                + text(x + 60, 235, f'lyfter på {tid}{NB}s', 13, 'middle', GRA, True))
    inre = linje((20, 210), (420, 210), INK, 2) + kran(40, 'A', 20) + kran(250, 'B', 40)
    return svg(440, 250, 'Två byggkranar, A och B, lyfter likadana lådor lika högt. Kran A gör det på 20 sekunder och kran B på 40 sekunder.', inre)


def fig_cyklist():
    inre = (linje((20, 190), (420, 190), INK, 2)
            + f'<circle cx="150" cy="160" r="28" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            + f'<circle cx="270" cy="160" r="28" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            + linje((150, 160), (205, 160), INK, 2.4) + linje((205, 160), (255, 110), INK, 2.4) + linje((270, 160), (255, 110), INK, 2.4)
            + linje((150, 160), (180, 110), INK, 2.4) + linje((180, 110), (255, 110), INK, 2.4) + linje((180, 110), (176, 100), INK, 2.4)
            + linje((166, 100), (188, 100), INK, 3) + linje((255, 110), (252, 96), INK, 2.4) + linje((252, 96), (266, 92), INK, 2.4)
            + f'<circle cx="214" cy="42" r="10" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + linje((206, 52), (180, 98), INK, 2.6) + linje((198, 64), (252, 94), INK, 2.4)
            + linje((180, 98), (212, 126), INK, 2.6) + linje((212, 126), (205, 160), INK, 2.6)
            + pil((300, 70), (380, 70), GRON, 2.2) + text(340, 58, f'5,0{NB}m/s', 14, 'middle', GRON, True)
            + text(340, 100, f'P = 250{NB}W', 14, 'middle', BLA, True))
    return svg(440, 205, 'En cyklist som cyklar åt höger med farten 5,0 meter per sekund. Cyklistens effekt är 250 watt.', inre)


def fig_lampor():
    X0, Y0, S_ = 90, 210, 2.6

    def stapel(x, varde, farg, etik):
        h = varde * S_
        return (f'<rect x="{x}" y="{Y0 - h:.1f}" width="46" height="{h:.1f}" fill="{farg}" stroke="{INK}" stroke-width="1.2"/>'
                + text(x + 23, Y0 - h - 6, etik, 13, 'middle', INK, True))
    inre = (linje((X0 - 10, Y0), (420, Y0), INK, 1.6) + linje((X0 - 10, Y0), (X0 - 10, 30), INK, 1.6)
            + text(X0 - 4, 24, 'effekt (W)', 13, 'start', GRA, True)
            + stapel(X0 + 10, 60, '#c9d3dc', f'60{NB}W') + stapel(X0 + 60, 6, GUL, f'6{NB}W')
            + stapel(X0 + 180, 10, '#c9d3dc', f'10{NB}W') + stapel(X0 + 230, 4, GUL, f'4{NB}W')
            + text(X0 + 56, Y0 + 22, 'lampa A', 14, 'middle', INK, True) + text(X0 + 226, Y0 + 22, 'lampa B', 14, 'middle', INK, True)
            + f'<rect x="300" y="40" width="14" height="14" fill="#c9d3dc" stroke="{INK}"/>' + text(320, 52, 'tillförd', 12, 'start', GRA, True)
            + f'<rect x="300" y="62" width="14" height="14" fill="{GUL}" stroke="{INK}"/>' + text(320, 74, 'ljus', 12, 'start', GRA, True))
    return svg(440, 245, 'Stapeldiagram för två lampor. Lampa A tar emot 60 watt och ger 6 watt ljus. Lampa B tar emot 10 watt och ger 4 watt ljus.', inre)


def fig_solcell():
    inre = (f'<circle cx="60" cy="50" r="24" fill="{GUL}" stroke="#d99a2b" stroke-width="2"/>'
            + ''.join(linje((60 + 32 * c, 50 + 32 * s), (60 + 42 * c, 50 + 42 * s), '#d99a2b', 2)
                      for c, s in ((1, 0), (0.7, 0.7), (0, 1), (-0.7, 0.7), (-1, 0), (-0.7, -0.7), (0, -1), (0.7, -0.7)))
            + pil((100, 80), (180, 130), '#d99a2b', 2) + text(118, 128, f'1000{NB}W', 13, 'middle', '#b07a12', True)
            + '<polygon points="190,170 330,110 350,140 210,200" fill="#2f4f7a" stroke="' + INK + '" stroke-width="1.6"/>'
            + linje((236, 150), (256, 180), '#6f8fb8', 1) + linje((283, 130), (303, 160), '#6f8fb8', 1)
            + linje((260, 200), (380, 200), INK, 2) + pil((340, 180), (410, 180), BLA, 2) + text(400, 170, f'el 200{NB}W', 13, 'end', BLA, True))
    return svg(440, 215, 'Solljus med effekten 1000 watt träffar en solcellspanel. Panelen ger elektrisk effekt 200 watt.', inre)


def fig_trappa():
    steg = ''.join(f'<rect x="{120 + 30 * i}" y="{200 - 20 * (i + 1)}" width="{300 - 30 * i}" height="20" fill="#dfe8f3" stroke="{INK}" stroke-width="1"/>'
                   for i in range(8))
    inre = (linje((20, 200), (420, 200), INK, 2) + steg
            + linje((110, 200), (110, 40), GRA, 1.3) + linje((104, 200), (116, 200), GRA, 1.3) + linje((104, 40), (116, 40), GRA, 1.3)
            + text(102, 100, f'4,0{NB}m', 14, 'end', GRA, True)
            + f'<circle cx="48" cy="142" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + linje((50, 150), (54, 174), INK, 2.4) + linje((54, 174), (66, 186), INK, 2.4) + linje((66, 186), (62, 199), INK, 2.4)
            + linje((54, 174), (44, 186), INK, 2.4) + linje((44, 186), (34, 196), INK, 2.4)
            + linje((51, 158), (64, 166), INK, 2.2) + linje((51, 158), (40, 168), INK, 2.2)
            + text(48, 124, f'600{NB}N', 13, 'middle', ROD, True))
    return svg(440, 215, 'En trappa som är 4,0 meter hög. Noor, som har tyngden 600 newton, springer upp till toppen.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('mixern', KWH,
      '<p>Kalle gör en smoothie och kör mixern i 30 s. Mixern har effekten 500 W.</p><p>Hur mycket elektrisk energi använder mixern?</p>',
      Num(15000, 'J', 1e-9),
      [givet(['P=500\\ \\text{W}', 't=30\\ \\text{s}'], 'energin \\(E\\).'),
       S(ENERGI, P('Effekten är energi per sekund. På 30 s blir det 30 gånger så mycket som på 1 s.'),
         M('E=500\\ \\text{W}\\cdot30\\ \\text{s}=15\\,000\\ \\text{J}'))],
      'Mixern använder 15 000 J, alltså 15 kJ.', 'Hur mycket energi använder mixern varje sekund?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('två kranar som lyfter samma last', PWT,
      '<p>Två byggkranar, A och B, lyfter likadana lådor lika högt. Kran A gör det på 20 s och kran B på 40 s.</p>{FIG}'
      '<p>Vilket påstående stämmer?</p>',
      Alt([('Kran A uträttar dubbelt så stort arbete som kran B', False, 'Båda lyfter lika tung last lika högt. Arbetet är lika stort.'),
           ('Kran A har dubbelt så stor effekt som kran B', True, 'Samma arbete på halva tiden ger dubbelt så stor effekt.'),
           ('Kran B har störst effekt, eftersom den arbetar längre tid', False, 'Effekten är arbete per tid. Längre tid ger mindre effekt.'),
           ('Kranarna har lika stor effekt', False, 'Arbetet är lika stort, men tiden är olika. Då är effekterna olika.')]),
      [S('Arbetet är lika stort för båda kranarna', P('Lådorna är likadana och lyfts lika högt, så \\(W_A=W_B\\).')),
       S(EFF, M('P_A=\\dfrac{W}{20\\ \\text{s}}\\qquad P_B=\\dfrac{W}{40\\ \\text{s}}'),
         P('Kran A gör samma arbete på halva tiden och har därför dubbelt så stor effekt.'))],
      'Kran A har dubbelt så stor effekt som kran B.', 'Är arbetet lika stort för båda? Vad skiljer då?', 1,
      fig_kranar(), formaga=('begrepp',)),
    U('cyklistens kraft', PFV,
      '<p>En cyklist håller den konstanta farten 5,0 m/s på en plan väg. Cyklisten trampar med effekten 250 W.</p>{FIG}'
      '<p>Hur stor är den drivande kraften på cykeln?</p>',
      Num(50, 'N', 1e-9),
      [givet(['P=250\\ \\text{W}', 'v=5{,}0\\ \\text{m/s}'], 'den drivande kraften \\(F\\).'),
       S(FART, P('Lös ut kraften: \\(F=\\dfrac{P}{v}\\).'), M('F=\\dfrac{250\\ \\text{W}}{5{,}0\\ \\text{m/s}}=50\\ \\text{N}'))],
      'Den drivande kraften är 50 N.', 'Vilken formel kopplar effekt, kraft och fart?', 1,
      fig_cyklist(), raknare=False, formaga=('procedur',)),
    U('tåget i full fart', PFV,
      '<p>Ett tåg kör med den konstanta farten 25 m/s. Loket drar tåget med kraften 80 kN.</p>'
      '<p>Hur många megawatt utvecklar loket?</p>',
      Num(2.0, 'MW', 1e-9),
      [givet(['F=80\\ \\text{kN}=80\\,000\\ \\text{N}', 'v=25\\ \\text{m/s}'], 'effekten \\(P\\) i MW.'),
       S(FART, M('P=80\\,000\\ \\text{N}\\cdot25\\ \\text{m/s}=2\\,000\\,000\\ \\text{W}')),
       S('Omvandla till megawatt: \\(1\\ \\text{MW}=10^6\\ \\text{W}\\)', M('P=2{,}0\\cdot10^6\\ \\text{W}=2{,}0\\ \\text{MW}'))],
      'Loket utvecklar 2,0 MW.', 'Gör om kilonewton till newton först.', 1,
      None, formaga=('procedur',)),
    U('två lampor i ett stapeldiagram', VERK,
      '<p>Diagrammet visar hur stor effekt två lampor tar emot och hur stor del av den som blir ljus.</p>{FIG}'
      '<p>Vilken lampa har högst verkningsgrad?</p>',
      Alt([('Lampa A, eftersom den ger mest ljus', False, 'A ger 6 W ljus, men den tar emot 60 W. Bara 10 % blir ljus.'),
           ('Lampa B', True, 'B gör om 4 W av 10 W till ljus, alltså 40 %.'),
           ('Lampa A, eftersom den tar emot mest effekt', False, 'Verkningsgraden beror på hur stor del som blir nyttig, inte på hur mycket som tillförs.'),
           ('Lamporna har samma verkningsgrad', False, 'A: 6/60 = 0,10. B: 4/10 = 0,40. De är olika.')]),
      [S(ETA, M('\\eta_A=\\dfrac{6\\ \\text{W}}{60\\ \\text{W}}=0{,}10=10\\ \\%'), M('\\eta_B=\\dfrac{4\\ \\text{W}}{10\\ \\text{W}}=0{,}40=40\\ \\%')),
       S('Jämför andelarna', P('Lampa B gör om en större del av den tillförda effekten till ljus.'))],
      'Lampa B har högst verkningsgrad.', 'Hur stor del av den tillförda effekten blir ljus i varje lampa?', 1,
      fig_lampor(), raknare=False, formaga=('begrepp', 'procedur')),
    U('solcellspanelen', VERK,
      '<p>Solljus med effekten 1000 W träffar en solcellspanel. Panelen ger den elektriska effekten 200 W.</p>{FIG}'
      '<p>Hur stor är panelens verkningsgrad?</p>',
      Num(20, '%', 1e-9),
      [givet(['P_\\text{tillförd}=1000\\ \\text{W}', 'P_\\text{nyttig}=200\\ \\text{W}'], 'verkningsgraden \\(\\eta\\).'),
       S(ETA, M('\\eta=\\dfrac{200\\ \\text{W}}{1000\\ \\text{W}}=0{,}20=20\\ \\%'))],
      'Panelens verkningsgrad är 20 %.', 'Vilken effekt är nyttig och vilken är tillförd?', 1,
      fig_solcell(), raknare=False, formaga=('procedur',)),
    U('elbilen som laddas', KWH,
      '<p>En elbil laddas med effekten 11 kW i 4,0 timmar.</p><p>Hur många kWh energi får batteriet?</p>',
      Num(44, 'kWh', 1e-9),
      [givet(['P=11\\ \\text{kW}', 't=4{,}0\\ \\text{h}'], 'energin \\(E\\) i kWh.'),
       S(ENERGI, P('Med effekten i kW och tiden i timmar blir energin i kWh.'), M('E=11\\ \\text{kW}\\cdot4{,}0\\ \\text{h}=44\\ \\text{kWh}'))],
      'Batteriet får 44 kWh.', 'Vilken enhet får du om du multiplicerar kW med h?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('eleven som springer uppför trappan', PWT,
      '<p>Noor har tyngden 600 N och springer uppför en trappa som är 4,0 m hög. Det tar 5,0 s.</p>{FIG}'
      '<p>Hur stor effekt utvecklar Noor för att lyfta sig själv?</p>',
      Num(480, 'W', 1e-9),
      [givet(['F_g=600\\ \\text{N}', 'h=4{,}0\\ \\text{m}', 't=5{,}0\\ \\text{s}'], 'effekten \\(P\\).'),
       S('Arbete mot tyngdkraften: \\(W=F_g\\cdot h\\)', M('W=600\\ \\text{N}\\cdot4{,}0\\ \\text{m}=2400\\ \\text{J}')),
       S(EFF, M('P=\\dfrac{2400\\ \\text{J}}{5{,}0\\ \\text{s}}=480\\ \\text{W}'))],
      'Noor utvecklar effekten 480 W.', 'Räkna först ut arbetet för att lyfta kroppen 4,0 m.', 2,
      fig_trappa(), formaga=('procedur',)),
    U('vad bastun kostar', KWH,
      '<p>Ett bastuaggregat har effekten 6,0 kW och är på i 1,5 timmar. Elen kostar 2,00 kr per kWh.</p>'
      '<p>Vad kostar det att bada bastu en gång?</p>',
      Num(18, 'kr', 1e-9),
      [givet(['P=6{,}0\\ \\text{kW}', 't=1{,}5\\ \\text{h}', '\\text{pris}=2{,}00\\ \\text{kr/kWh}'], 'kostnaden.'),
       S(ENERGI, M('E=6{,}0\\ \\text{kW}\\cdot1{,}5\\ \\text{h}=9{,}0\\ \\text{kWh}')),
       S('Kostnad = energi · pris', M('9{,}0\\ \\text{kWh}\\cdot2{,}00\\ \\text{kr/kWh}=18\\ \\text{kr}'))],
      'Det kostar 18 kr.', 'Hur många kWh använder aggregatet?', 2,
      None, raknare=True, formaga=('procedur', 'problemlösning')),
]
