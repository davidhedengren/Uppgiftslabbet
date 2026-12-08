"""Fy1, Blandat – rörelse och kraft (blandat_kraft), tredje omgången. Nio uppgifter, sex på nivå 1 och tre på nivå 2 (2026-12-08).

Tidigare omgångar är `fy1_blandat_kraft.py` och `fy1_blandat_kraft_2.py`. Området hade 20 kort på nivå 1, och de flesta var en bil, en hiss eller en sprinter där F = ma kombineras med
v = at. Här finns en rymdsond med avstängd motor (flerval), en skateboard som rullar ut, en mätserie i en tabell,
en leksaksbil med friktion, två vagnar med olika massa (flerval), en bil som kör uppför med konstant fart (flerval),
bromssträckan för en cyklist, en lyftkran och en vattenraket.

Facit följer agent/FACITMALL.md: givet och sökt med vald positiv riktning, formeln i en rubrik och en svarsrad.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy1_acceleration import pil, skejtare
from .fy1_lutande_plan import lada_pa, pil_langs, ramp
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'blandat_kraft'
VARDESIFFROR = 2
NB = '\u00a0'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
G = 9.82
BL = 'Blandat – rörelse och kraft'
N2 = 'Newtons andra lag: \\(F_\\text{res}=ma\\)'
HAST = 'Hastighetsformeln: \\(v=v_0+at\\)'
TIDLOSA = 'Tidlösa formeln: \\(v^2=v_0^2+2as\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def vagn(x, y, b, h, namn, fyll='#dfe8f3'):
    """Vagn med nederkant (hjulens underkant) vid y."""
    return (f'<rect x="{x}" y="{y - h - 14}" width="{b}" height="{h}" fill="{fyll}" stroke="{INK}" stroke-width="1.8"/>'
            + text(x + b / 2, y - 14 - h / 2 + 5, namn, 14, 'middle', INK, True)
            + f'<circle cx="{x + 18}" cy="{y - 7}" r="7" fill="{INK}"/><circle cx="{x + b - 18}" cy="{y - 7}" r="7" fill="{INK}"/>')


# ------------------------------------------------------------------ figurer
def fig_sond():
    ut = ''
    for x, y in ((40, 40), (110, 150), (190, 30), (330, 170), (400, 60), (260, 190), (60, 175), (420, 150)):
        ut += f'<circle cx="{x}" cy="{y}" r="2" fill="{GRA}"/>'
    ut += ('<rect x="140" y="90" width="80" height="40" rx="6" fill="#c9ccd1" stroke="' + INK + '" stroke-width="1.8"/>'
           + '<rect x="96" y="100" width="40" height="20" fill="#3f6aa8" stroke="' + INK + '" stroke-width="1.4"/>'
           + '<rect x="224" y="100" width="40" height="20" fill="#3f6aa8" stroke="' + INK + '" stroke-width="1.4"/>'
           + linje((136, 110), (140, 110), INK, 1.4) + linje((220, 110), (224, 110), INK, 1.4)
           + '<path d="M180 90 L172 74 L188 74 Z" fill="#c9ccd1" stroke="' + INK + '" stroke-width="1.4"/>'
           + pil((280, 110), (380, 110), GRON, 2.6) + text(330, 98, 'v', 16, 'middle', GRON, True)
           + text(180, 160, 'motorn är avstängd', 13, 'middle', GRA, True))
    return svg(440, 210, 'En rymdsond långt ute i rymden. Sonden rör sig åt höger, och motorn är avstängd.', ut)


def fig_skejt():
    ut = (linje((20, 190), (420, 190), GRA, 1.6) + skejtare(200, 190)
          + pil((240, 80), (330, 80), GRON, 2.4) + text(285, 68, f'v = 4,0{NB}m/s', 13, 'middle', GRON, True)
          + pil((168, 176), (100, 176), BLA, 2.4) + text(110, 162, f'30{NB}N', 14, 'middle', BLA, True)
          + text(110, 210, 'friktion och luftmotstånd', 12, 'middle', GRA, True))
    return svg(440, 222, 'Alva rullar åt höger på en skateboard med farten 4,0 meter per sekund. En bromsande kraft på 30 newton verkar åt vänster.', ut)


def fig_leksaksbil():
    ut = (linje((20, 160), (420, 160), GRA, 1.6) + vagn(150, 160, 90, 36, f'0,50{NB}kg', '#f3c06b')
          + linje((240, 130), (300, 130), INK, 1.6) + pil((300, 130), (390, 130), ROD, 2.4) + text(345, 118, f'1,5{NB}N', 14, 'middle', ROD, True)
          + pil((150, 150), (80, 150), BLA, 2.4) + text(115, 138, f'0,50{NB}N', 14, 'middle', BLA, True)
          + text(345, 150, 'dragkraft', 12, 'middle', GRA, True) + text(115, 182, 'friktion', 12, 'middle', GRA, True))
    return svg(440, 195, 'En leksaksbil med massan 0,50 kilogram dras åt höger i ett snöre med kraften 1,5 newton. Friktionen 0,50 newton verkar åt vänster.', ut)


def fig_tva_vagnar():
    ut = ''
    for y, namn, m, b in ((90, 'A', f'1,0{NB}kg', 70), (190, 'B', f'2,0{NB}kg', 110)):
        ut += (linje((20, y), (420, y), GRA, 1.6) + vagn(110, y, b, 34, m)
               + text(60, y - 26, namn, 17, 'middle', INK, True)
               + pil((110 + b, y - 31), (110 + b + 80, y - 31), ROD, 2.4) + text(110 + b + 40, y - 40, 'F', 15, 'middle', ROD, True))
    return svg(440, 205, 'Två vagnar på varsitt bord. Vagn A har massan 1,0 kilogram och vagn B har massan 2,0 kilogram. '
               'Båda dras åt höger med lika stor kraft F.', ut)


def fig_backe():
    def obj(fot, d, n):
        k = lada_pa((fot[0] + n[0] * 6, fot[1] + n[1] * 6), d, n, 90, 24, '#dfe8f3')
        k += lada_pa((fot[0] + n[0] * 30 - d[0] * 6, fot[1] + n[1] * 30 - d[1] * 6), d, n, 50, 20, '#dfe8f3')
        for kk in (-30, 30):
            c = (fot[0] + d[0] * kk + n[0] * 8, fot[1] + d[1] * kk + n[1] * 8)
            k += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="9" fill="{INK}"/>'
        return k + pil_langs(fot, d, n, True, 80, GRON, 70, 'konstant fart', 1)
    return ramp(12, 'En bil kör uppför en rak backe med konstant fart.', obj, h=210)


def fig_cykel():
    hj1, hj2, r = (150, 150), (250, 150), 30
    ut = (linje((20, 180), (420, 180), GRA, 1.6)
          + f'<circle cx="{hj1[0]}" cy="{hj1[1]}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
          + f'<circle cx="{hj2[0]}" cy="{hj2[1]}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
          + linje(hj1, (195, 150), INK, 2.2) + linje((195, 150), (240, 110), INK, 2.2) + linje(hj1, (180, 108), INK, 2.2)
          + linje((180, 108), (240, 110), INK, 2.2) + linje((240, 110), hj2, INK, 2.2) + linje((180, 108), (195, 150), INK, 2.2)
          + linje((240, 110), (236, 96), INK, 2.2) + linje((226, 94), (244, 94), INK, 2.6)
          + f'<circle cx="200" cy="44" r="10" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
          + linje((198, 54), (184, 102), INK, 2.6) + linje((194, 66), (234, 94), INK, 2.6)
          + linje((184, 102), (204, 124), INK, 2.6) + linje((204, 124), (195, 150), INK, 2.6)
          + pil((290, 60), (380, 60), GRON, 2.4) + text(335, 48, f'v = 6,0{NB}m/s', 13, 'middle', GRON, True)
          + pil((110, 170), (40, 170), BLA, 2.4) + text(75, 158, f'170{NB}N', 14, 'middle', BLA, True))
    return svg(440, 200, 'En cyklist som rör sig åt höger med farten 6,0 meter per sekund. En bromskraft på 170 newton verkar åt vänster.', ut)


def fig_kran():
    ut = (linje((200, 10), (200, 96), INK, 2) + f'<path d="M192 96 L208 96 L204 110 L196 110 Z" fill="{GRA}"/>'
          + linje((200, 110), (150, 140), INK, 1.4) + linje((200, 110), (250, 140), INK, 1.4)
          + '<rect x="130" y="140" width="140" height="60" fill="#c8372d" fill-opacity="0.8" stroke="' + INK + '" stroke-width="1.8"/>'
          + text(200, 176, f'2,0{NB}ton', 14, 'middle', '#fff', True)
          + pil((290, 120), (290, 50), ROD, 2.6) + text(300, 80, 'F = ?', 14, 'start', ROD, True)
          + text(300, 98, 'från vajern', 12, 'start', GRA, True)
          + pil((110, 170), (110, 240), BLA, 2.6) + text(100, 220, 'mg', 15, 'end', BLA, True)
          + pil((350, 200), (350, 150), GRON, 2.2) + text(358, 180, f'a = 0,50{NB}m/s²', 13, 'start', GRON, True))
    return svg(480, 255, 'En container med massan 2,0 ton hänger i en vajer. Kraften F från vajern är riktad uppåt och är okänd. '
               'Tyngdkraften mg är riktad nedåt. Accelerationen 0,50 meter per sekundkvadrat är riktad uppåt.', ut)


def fig_raket():
    ut = (linje((20, 230), (420, 230), GRA, 1.6)
          + '<path d="M200 40 L218 70 L218 170 L182 170 L182 70 Z" fill="#dfe8f3" stroke="' + INK + '" stroke-width="1.8"/>'
          + '<path d="M182 140 L164 176 L182 170 Z" fill="#7fa7cf" stroke="' + INK + '" stroke-width="1.4"/>'
          + '<path d="M218 140 L236 176 L218 170 Z" fill="#7fa7cf" stroke="' + INK + '" stroke-width="1.4"/>'
          + '<path d="M192 172 L186 214 M200 172 L200 220 M208 172 L214 214" stroke="#5aa0e0" stroke-width="3" fill="none"/>'
          + pil((260, 130), (260, 40), ROD, 2.6) + text(270, 80, f'12{NB}N', 14, 'start', ROD, True)
          + text(270, 98, 'från vattnet', 12, 'start', GRA, True)
          + pil((140, 110), (140, 160), BLA, 2.6) + text(130, 140, 'mg', 15, 'end', BLA, True))
    return svg(440, 245, 'En vattenraket med massan 0,50 kilogram. Vattnet som sprutar ut trycker raketen uppåt med kraften 12 newton. '
               'Tyngdkraften mg är riktad nedåt.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    f_kran = 2000 * (G + 0.50) / 1000
    a_raket = (12 - 0.50 * G) / 0.50
    for g in (9.8, 9.81, 9.82):
        assert abs(2000 * (g + 0.50) / 1000 - 20.6) < 0.05
        assert abs((12 - 0.50 * g) / 0.50 - 14.2) < 0.05
    assert abs(f_kran - 20.64) < 0.005 and abs(a_raket - 14.18) < 0.005
    tab = tabell(['Tid (s)', 'Fart (m/s)'], [('0', '0'), ('1,0', '0,60'), ('2,0', '1,20'), ('3,0', '1,80')])
    return [
    U('rymdsonden med avstängd motor', BL,
      '<p>En rymdsond färdas långt ute i rymden, långt från alla planeter och stjärnor. Motorn är avstängd.</p>{FIG}'
      '<p>Hur rör sig sonden?</p>',
      Alt([('Den saktar in och stannar till slut', False, 'Det finns ingen kraft som bromsar sonden. På jorden stannar saker för att friktion och luftmotstånd bromsar dem.'),
           ('Den fortsätter med samma fart i samma riktning', True, 'Ingen kraft verkar, så accelerationen är noll.'),
           ('Den ökar farten', False, 'Farten ökar bara om en kraft verkar i rörelseriktningen.'),
           ('Den börjar röra sig i en cirkel', False, 'Det behövs en kraft för att ändra rörelseriktningen.')]),
      [S('Resulterande kraft', P('Sonden är långt från alla planeter och stjärnor, och motorn är avstängd. Ingen kraft verkar på den.'),
         M('F_\\text{res}=0')),
       S(N2, M('a=\\dfrac{F_\\text{res}}{m}=0'),
         P('Accelerationen är noll. Farten och riktningen ändras inte, så sonden fortsätter rakt fram med samma fart.'))],
      'Den fortsätter med samma fart i samma riktning.', 'Vilka krafter verkar på sonden?', 1,
      fig_sond(), formaga=('begrepp',)),
    U('skateboarden som rullar ut', BL,
      '<p>Alva rullar på en skateboard med farten 4,0 m/s på plan mark. Alva och skateboarden har tillsammans massan 60 kg. '
      'Friktion och luftmotstånd bromsar med kraften 30 N.</p>{FIG}<p>Hur lång tid tar det innan skateboarden stannar?</p>',
      Num(8.0, 's', 1e-9),
      [givet(['v_0=4{,}0\\ \\text{m/s}\\ \\text{(framåt räknas positivt)}', 'v=0', 'm=60\\ \\text{kg}', 'F_\\text{res}=-30\\ \\text{N}'], 'tiden \\(t\\).'),
       S(N2 + ' ger \\(a=\\dfrac{F_\\text{res}}{m}\\)', M('a=\\dfrac{-30\\ \\text{N}}{60\\ \\text{kg}}=-0{,}50\\ \\text{m/s}^2')),
       S(HAST + ' ger \\(t=\\dfrac{v-v_0}{a}\\)', M('t=\\dfrac{0-4{,}0\\ \\text{m/s}}{-0{,}50\\ \\text{m/s}^2}=8{,}0\\ \\text{s}'))],
      '8,0 s.', 'Räkna först ut hur snabbt farten minskar.', 1,
      fig_skejt(), formaga=('procedur',)),
    U('kraften ur en mätserie', BL,
      '<p>Ebba låter en vagn med massan 0,40 kg dras av en konstant kraft. Vagnen står still från början, och farten mäts varje sekund.</p>'
      + tab + '<p>Hur stor är den resulterande kraften på vagnen?</p>',
      Num(0.24, 'N', 1e-9),
      [givet(['m=0{,}40\\ \\text{kg}', '\\text{farten ökar med }0{,}60\\ \\text{m/s varje sekund}'], 'den resulterande kraften \\(F_\\text{res}\\).'),
       S('Accelerationen: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', P('Farten ökar lika mycket varje sekund, så accelerationen är konstant.'),
         M('a=\\dfrac{1{,}80\\ \\text{m/s}-0}{3{,}0\\ \\text{s}}=0{,}60\\ \\text{m/s}^2')),
       S(N2, M('F_\\text{res}=0{,}40\\ \\text{kg}\\cdot0{,}60\\ \\text{m/s}^2=0{,}24\\ \\text{N}'))],
      '0,24 N.', 'Hur mycket ökar farten varje sekund?', 1,
      None, formaga=('procedur',)),
    U('leksaksbilen som dras i ett snöre', BL,
      '<p>Ella drar en leksaksbil med massan 0,50 kg i ett snöre. Dragkraften är 1,5 N och friktionen är 0,50 N. '
      'Bilen står still från början.</p>{FIG}<p>Vilken fart har bilen efter 2,0 s?</p>',
      Num(4.0, 'm/s', 1e-9),
      [givet(['m=0{,}50\\ \\text{kg}', 'F_\\text{drag}=1{,}5\\ \\text{N}\\ \\text{(framåt)}', 'F_\\text{friktion}=0{,}50\\ \\text{N}\\ \\text{(bakåt)}',
              'v_0=0,\\ t=2{,}0\\ \\text{s}'], 'farten \\(v\\).'),
       S('Resulterande kraft: \\(F_\\text{res}=F_\\text{drag}-F_\\text{friktion}\\)', M('F_\\text{res}=1{,}5\\ \\text{N}-0{,}50\\ \\text{N}=1{,}0\\ \\text{N}')),
       S(N2 + ' ger \\(a=\\dfrac{F_\\text{res}}{m}\\)', M('a=\\dfrac{1{,}0\\ \\text{N}}{0{,}50\\ \\text{kg}}=2{,}0\\ \\text{m/s}^2')),
       S(HAST, M('v=0+2{,}0\\ \\text{m/s}^2\\cdot2{,}0\\ \\text{s}=4{,}0\\ \\text{m/s}'))],
      '4,0 m/s.', 'Räkna först ut den resulterande kraften och accelerationen.', 1,
      fig_leksaksbil(), formaga=('procedur',)),
    U('två vagnar med olika massa', BL,
      '<p>Två vagnar står still. Vagn A har massan 1,0 kg och vagn B har massan 2,0 kg. Båda dras med lika stor kraft '
      'lika lång tid. Bortse från friktion.</p>{FIG}<p>Hur stor fart får vagn B jämfört med vagn A?</p>',
      Alt([('Lika stor', False, 'Kraften är lika stor, men vagn B har större massa och får mindre acceleration.'),
           ('Hälften så stor', True, 'Dubbelt så stor massa ger halva accelerationen och därför halva farten efter samma tid.'),
           ('Dubbelt så stor', False, 'Större massa ger mindre acceleration, inte större.'),
           ('En fjärdedel så stor', False, 'Accelerationen är omvänt proportionell mot massan, inte mot massan i kvadrat.')]),
      [S(N2 + ' ger \\(a=\\dfrac{F}{m}\\)', P('Kraften är lika stor, och massan för vagn B är dubbelt så stor.'),
         M('a_B=\\dfrac{F}{2{,}0\\ \\text{kg}}=\\dfrac{1}{2}\\cdot\\dfrac{F}{1{,}0\\ \\text{kg}}=\\dfrac{a_A}{2}')),
       S(HAST + ' med \\(v_0=0\\)', M('v=at'), P('Tiden är lika lång, så vagn B får halva farten.'))],
      'Hälften så stor.', 'Vilken vagn får störst acceleration?', 1,
      fig_tva_vagnar(), raknare=False, formaga=('begrepp',)),
    U('bilen som kör uppför med konstant fart', BL,
      '<p>En bil kör uppför en rak backe med konstant fart.</p>{FIG}<p>Hur stor är den resulterande kraften på bilen?</p>',
      Alt([('Den är noll', True, 'Farten och riktningen är konstanta, så accelerationen och den resulterande kraften är noll.'),
           ('Den är riktad uppför backen', False, 'Då skulle bilen öka farten.'),
           ('Den är riktad nedför backen', False, 'Då skulle bilen sakta in.'),
           ('Den är lika stor som tyngdkraften', False, 'Tyngdkraften verkar på bilen, men andra krafter tar ut den.')]),
      [S('Accelerationen', P('Bilen kör rakt fram och farten är konstant. Hastigheten ändras inte, så accelerationen är noll.')),
       S(N2, M('F_\\text{res}=m\\cdot0=0'),
         P('Motorns drivande kraft tar ut tyngdkraftens komposant längs backen och motståndet. Normalkraften tar ut resten av tyngdkraften.'))],
      'Den är noll.', 'Ändras bilens hastighet?', 1,
      fig_backe(), raknare=False, formaga=('begrepp',)),
    U('cyklistens bromssträcka', BL,
      '<p>Malte cyklar med farten 6,0 m/s och bromsar. Malte och cykeln har tillsammans massan 85 kg, och bromskraften är 170 N.</p>'
      '{FIG}<p>Hur lång blir bromssträckan?</p>',
      Num(9.0, 'm', 1e-9),
      [givet(['v_0=6{,}0\\ \\text{m/s}\\ \\text{(framåt räknas positivt)}', 'v=0', 'm=85\\ \\text{kg}', 'F_\\text{res}=-170\\ \\text{N}'],
             'bromssträckan \\(s\\).'),
       S(N2 + ' ger \\(a=\\dfrac{F_\\text{res}}{m}\\)', M('a=\\dfrac{-170\\ \\text{N}}{85\\ \\text{kg}}=-2{,}0\\ \\text{m/s}^2')),
       S(TIDLOSA, P('Tiden är inte given, så formeln utan tid passar.'),
         M('s=\\dfrac{v^2-v_0^2}{2a}=\\dfrac{0-(6{,}0\\ \\text{m/s})^2}{2\\cdot(-2{,}0\\ \\text{m/s}^2)}=9{,}0\\ \\text{m}'))],
      '9,0 m.', 'Räkna ut retardationen. Vilken rörelseformel behöver ingen tid?', 2,
      fig_cykel(), formaga=('procedur',)),
    U('kraften i lyftkranens vajer', BL,
      '<p>En lyftkran lyfter en container med massan 2,0 ton. När containern börjar lyftas ökar farten uppåt med accelerationen 0,50 m/s².</p>'
      '{FIG}<p>Hur stor är kraften från vajern på containern?</p>',
      Num(20.6, 'kN', 0.05),
      [givet(['m=2{,}0\\ \\text{ton}=2000\\ \\text{kg}', 'a=0{,}50\\ \\text{m/s}^2\\ \\text{(uppåt räknas positivt)}'], 'kraften \\(F\\) från vajern.'),
       S('Resulterande kraft: \\(F_\\text{res}=F-mg\\)', P('Kraften från vajern drar uppåt och tyngdkraften drar nedåt.')),
       S(N2 + ' ger \\(F-mg=ma\\)', M('F=m(g+a)'),
         M('F=2000\\ \\text{kg}\\cdot(9{,}82+0{,}50)\\ \\text{m/s}^2'), M('F\\approx20\\,640\\ \\text{N}\\approx20{,}6\\ \\text{kN}'))],
      'Ungefär 20,6 kN.', 'Vajern måste både bära containern och ge den accelerationen uppåt.', 2,
      fig_kran(), formaga=('procedur', 'begrepp')),
    U('vattenraketen som skjuts upp', BL,
      '<p>En vattenraket med massan 0,50 kg skjuts rakt uppåt. Vattnet som sprutar ut trycker raketen uppåt med kraften 12 N. '
      'Bortse från luftmotståndet.</p>{FIG}<p>Hur stor acceleration har raketen?</p>',
      Num(14.2, 'm/s²', 0.05),
      [givet(['m=0{,}50\\ \\text{kg}', 'F=12\\ \\text{N}\\ \\text{(uppåt räknas positivt)}'], 'accelerationen \\(a\\).'),
       S('Tyngdkraften: \\(F_g=mg\\)', M('F_g=0{,}50\\ \\text{kg}\\cdot9{,}82\\ \\text{m/s}^2=4{,}91\\ \\text{N}')),
       S('Resulterande kraft: \\(F_\\text{res}=F-mg\\)', M('F_\\text{res}=12\\ \\text{N}-4{,}91\\ \\text{N}=7{,}09\\ \\text{N}')),
       S(N2 + ' ger \\(a=\\dfrac{F_\\text{res}}{m}\\)', M('a=\\dfrac{7{,}09\\ \\text{N}}{0{,}50\\ \\text{kg}}\\approx14{,}2\\ \\text{m/s}^2'))],
      'Ungefär 14,2 m/s².', 'Tyngdkraften drar nedåt medan vattnet trycker uppåt.', 2,
      fig_raket(), formaga=('procedur',)),
    ]


UPPG = uppgifter()
