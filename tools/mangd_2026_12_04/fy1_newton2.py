"""Fy1, Newtons andra lag (newton2). Åtta uppgifter, sex på träningsnivå 1 och två på nivå 2 (2026-12-08).

Området hade 18 kort på nivå 1, och nästan alla var en insättning i F = ma (”En … med massan … påverkas av den
resulterande kraften …”). Här finns fler delmoment och representationer: massan ur en a–F-graf, en låda med friktion,
den drivande kraften för en bil med luftmotstånd, en fallskärmshoppare (flerval), krafterna på en hiss som startar
uppåt (flerval), två kopplade vagnar, den resulterande kraften ur en v–t-graf och en curlingsten som bromsas av
friktionen.

Facit följer agent/FACITMALL.md: givet och sökt med vald positiv riktning, formeln i en rubrik och en svarsrad.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_acceleration import bil, pil
from .fy1_fjadrar import morkt
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'newton2'
VARDESIFFROR = 2
NB = '\u00a0'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
FMA = 'F = ma'
MOT = 'Motståndskrafter och kopplade kroppar'
KOPP = 'Kopplade klossar med snören och trissor'
RITA = 'Rita krafter vid acceleration'
N2 = 'Newtons andra lag: \\(F_\\text{res}=ma\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def lada(x, y, b, h, etikett=None, fyll='#e9d3b0'):
    ut = f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="{fyll}" stroke="{INK}" stroke-width="1.8"/>'
    if etikett:
        ut += text(x + b / 2, y + h / 2 + 5, etikett, 14, fill=INK, bold=True)
    return ut


# ------------------------------------------------------------------ figurer
def fig_af():
    def extra(X, Y):
        return (text(X(8.6), Y(0) + 40, 'F (N)', 14, 'end') + text(X(0) + 8, Y(2.5) - 10, 'a (m/s²)', 14, 'start'))
    return morkt(graf(420, 280, 0, 8.6, 0, 2.5, [(lambda f: f / 4 if f <= 8 else None, BLA)],
                      [(v, str(v)) for v in (2, 4, 6, 8)], [(v, f'{v:.1f}'.replace('.', ',')) for v in (0.5, 1.0, 1.5, 2.0)],
                      punkter=[(6, 1.5, True, BLA)], xnamn='', ynamn='', marg=(52, 30, 40, 50), extra=extra,
                      etikett='Vagnens acceleration a som funktion av den resulterande kraften F. Grafen är en rät linje genom origo '
                              'som går genom 6 newton och 1,5 meter per sekundkvadrat.'))


def fig_lada():
    inre = (linje((20, 160), (420, 160), INK, 2) + lada(170, 100, 90, 60, f'10{NB}kg')
            + pil((260, 130), (380, 130), ROD) + text(320, 118, f'60{NB}N', 14, fill=ROD, bold=True)
            + pil((170, 150), (90, 150), BLA) + text(120, 140, f'20{NB}N', 14, fill=BLA, bold=True)
            + text(120, 182, 'friktion', 13, fill=GRA, bold=True) + text(320, 150, 'dragkraft', 13, fill=GRA, bold=True))
    return svg(440, 195, 'En låda med massan 10 kilogram på ett golv. En dragkraft på 60 newton verkar åt höger och friktionen 20 newton åt vänster.', inre)


def fig_bil():
    inre = (linje((20, 170), (420, 170), INK, 2) + bil(220, 170)
            + pil((290, 120), (390, 120), ROD) + text(340, 108, 'F = ?', 14, fill=ROD, bold=True)
            + pil((150, 120), (70, 120), BLA) + text(110, 108, f'800{NB}N', 14, fill=BLA, bold=True)
            + text(110, 142, 'motstånd', 13, fill=GRA, bold=True) + text(340, 142, 'drivande kraft', 13, fill=GRA, bold=True)
            + pil((190, 40), (250, 40), GRON, 2.2) + text(260, 45, f'a = 1,0{NB}m/s²', 14, 'start', GRON, True))
    return svg(440, 190, 'En bil som accelererar åt höger med 1,0 meter per sekundkvadrat. Den drivande kraften åt höger är okänd. '
               'Luftmotstånd och rullmotstånd är tillsammans 800 newton åt vänster.', inre)


def fig_skarm():
    inre = ('<path d="M120 60 Q 200 -5 280 60 Z" fill="#f3c06b" stroke="' + INK + '" stroke-width="1.8"/>'
            + linje((125, 60), (192, 140), INK, 1.2) + linje((275, 60), (208, 140), INK, 1.2) + linje((200, 60), (200, 140), INK, 1.2)
            + f'<circle cx="200" cy="150" r="9" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + linje((200, 159), (200, 190), INK, 2.4) + linje((200, 190), (190, 215), INK, 2.4) + linje((200, 190), (210, 215), INK, 2.4)
            + linje((200, 168), (186, 182), INK, 2.4) + linje((200, 168), (214, 182), INK, 2.4)
            + pil((300, 140), (300, 70), BLA) + text(310, 100, 'luftmotstånd', 13, 'start', BLA, True)
            + pil((300, 160), (300, 230), ROD) + text(310, 205, 'tyngdkraft', 13, 'start', ROD, True))
    return svg(440, 245, 'En fallskärmshoppare med utfälld skärm. Pilen för luftmotståndet uppåt är lika lång som pilen för tyngdkraften nedåt.', inre)


def fig_hiss():
    inre = (linje((200, 10), (200, 70), INK, 2.4) + lada(150, 70, 100, 120, None, '#dfe8f3')
            + pil((290, 160), (290, 90), GRON, 2.2) + text(300, 130, 'a', 16, 'start', GRON, True)
            + text(200, 215, 'hissen startar uppåt', 13, fill=GRA, bold=True))
    return svg(400, 230, 'En hiss som hänger i en lina. Hissen startar uppåt, och accelerationen är riktad uppåt.', inre)


def fig_vagnar():
    def vagn(x, m):
        return (lada(x, 110, 90, 40, f'{m}{NB}kg', '#dfe8f3') + f'<circle cx="{x + 20}" cy="156" r="7" fill="{INK}"/>'
                + f'<circle cx="{x + 70}" cy="156" r="7" fill="{INK}"/>')
    inre = (linje((20, 163), (420, 163), INK, 2) + vagn(60, '2,0') + vagn(190, '4,0') + linje((150, 130), (190, 130), INK, 2.4)
            + pil((280, 130), (390, 130), ROD) + text(335, 118, f'12{NB}N', 14, fill=ROD, bold=True))
    return svg(440, 185, 'Två vagnar som är kopplade till varandra. Den vänstra har massan 2,0 kilogram och den högra 4,0 kilogram. '
               'Den högra vagnen dras åt höger med kraften 12 newton.', inre)


def fig_vt():
    def extra(X, Y):
        return (text(X(3.3), Y(0) + 40, 't (s)', 14, 'end') + text(X(0) + 8, Y(5) - 10, 'v (m/s)', 14, 'start'))
    return morkt(graf(420, 280, 0, 3.3, 0, 5, [(lambda t: 1.5 * t if t <= 3 else None, BLA)],
                      [(v, f'{v:.1f}'.replace('.', ',')) for v in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0)], [(v, str(v)) for v in (1, 2, 3, 4, 5)],
                      punkter=[(2, 3, True, BLA)], xnamn='', ynamn='', marg=(48, 30, 40, 50), extra=extra,
                      etikett='Farten v som funktion av tiden t för en vagn. Grafen är en rät linje från origo som går genom 3 meter per sekund vid 2 sekunder.'))


def fig_curling():
    inre = ('<rect x="20" y="150" width="400" height="16" fill="#e8f2fb"/>' + linje((20, 150), (420, 150), BLA, 1.6)
            + '<ellipse cx="220" cy="140" rx="44" ry="12" fill="#8d8d86" stroke="' + INK + '" stroke-width="1.8"/>'
            + '<rect x="176" y="118" width="88" height="22" fill="#8d8d86"/>'
            + '<ellipse cx="220" cy="118" rx="44" ry="12" fill="#a9a9a2" stroke="' + INK + '" stroke-width="1.8"/>'
            + linje((176, 118), (176, 140), INK, 1.8) + linje((264, 118), (264, 140), INK, 1.8)
            + f'<rect x="208" y="96" width="24" height="12" rx="4" fill="{ROD}"/>'
            + pil((280, 70), (360, 70), GRON, 2.2) + text(320, 58, 'rörelseriktning', 13, fill=GRON, bold=True)
            + pil((176, 146), (100, 146), BLA) + text(130, 182, f'friktion 4,0{NB}N', 13, fill=BLA, bold=True))
    return svg(440, 200, 'En curlingsten som glider åt höger på isen. Friktionen 4,0 newton verkar åt vänster, motsatt rörelsen.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vagnens massa ur en a–F-graf', FMA,
      '<p>Olika stora resulterande krafter får verka på samma vagn. Grafen visar vagnens acceleration som funktion av den resulterande kraften.</p>{FIG}'
      '<p>Hur stor massa har vagnen?</p>',
      Num(4.0, 'kg', 1e-9),
      [givet(['F_\\text{res}=6{,}0\\ \\text{N}', 'a=1{,}5\\ \\text{m/s}^2\\ \\text{(avläst i grafen)}'], 'massan \\(m\\).'),
       S(N2 + ' ger \\(m=\\dfrac{F_\\text{res}}{a}\\)', P('Välj en punkt på linjen, till exempel den markerade.'),
         M('m=\\dfrac{6{,}0\\ \\text{N}}{1{,}5\\ \\text{m/s}^2}=4{,}0\\ \\text{kg}'))],
      'Vagnen har massan 4,0 kg.', 'Läs av kraften och accelerationen i en punkt på linjen.', 1,
      fig_af(), formaga=('procedur',)),
    U('lådan som dras över ett golv med friktion', MOT,
      '<p>Moa drar en låda med massan 10 kg över ett golv med kraften 60 N. Friktionen på lådan är 20 N.</p>{FIG}'
      '<p>Hur stor acceleration får lådan?</p>',
      Num(4.0, 'm/s²', 1e-9),
      [givet(['m=10\\ \\text{kg}', 'F_\\text{drag}=60\\ \\text{N}\\ \\text{(framåt)}', 'F_\\text{friktion}=20\\ \\text{N}\\ \\text{(bakåt)}'],
             'accelerationen \\(a\\).'),
       S('Resulterande kraft: \\(F_\\text{res}=F_\\text{drag}-F_\\text{friktion}\\)', M('F_\\text{res}=60\\ \\text{N}-20\\ \\text{N}=40\\ \\text{N}')),
       S(N2 + ' ger \\(a=\\dfrac{F_\\text{res}}{m}\\)', M('a=\\dfrac{40\\ \\text{N}}{10\\ \\text{kg}}=4{,}0\\ \\text{m/s}^2'))],
      'Lådan får accelerationen 4,0 m/s².', 'Räkna först ut den resulterande kraften.', 1,
      fig_lada(), formaga=('procedur',)),
    U('den drivande kraften på en bil', MOT,
      '<p>En bil med massan 1200 kg accelererar med 1,0 m/s² på en rak väg. Luftmotståndet och rullmotståndet är tillsammans 800 N.</p>{FIG}'
      '<p>Hur stor är den drivande kraften på bilen?</p>',
      Num(2000, 'N', 1e-9),
      [givet(['m=1200\\ \\text{kg}', 'a=1{,}0\\ \\text{m/s}^2\\ \\text{(framåt)}', 'F_\\text{motstånd}=800\\ \\text{N}\\ \\text{(bakåt)}'],
             'den drivande kraften \\(F\\).'),
       S(N2, M('F_\\text{res}=1200\\ \\text{kg}\\cdot1{,}0\\ \\text{m/s}^2=1200\\ \\text{N}')),
       S('Resulterande kraft: \\(F_\\text{res}=F-F_\\text{motstånd}\\)', P('Den drivande kraften måste både övervinna motståndet och ge accelerationen.'),
         M('F=1200\\ \\text{N}+800\\ \\text{N}=2000\\ \\text{N}'))],
      'Den drivande kraften är 2000 N.', 'Vilken resulterande kraft behövs? Motståndet kommer till.', 2,
      fig_bil(), formaga=('procedur', 'begrepp')),
    U('fallskärmshopparen med utfälld skärm', MOT,
      '<p>En fallskärmshoppare faller med utfälld skärm. Luftmotståndet på hopparen och skärmen är lika stort som tyngdkraften.</p>{FIG}'
      '<p>Hur rör sig hopparen?</p>',
      Alt([('Hopparen faller allt fortare', False, 'Farten ökar bara om tyngdkraften är större än luftmotståndet.'),
           ('Hopparen hänger stilla i luften', False, 'Krafterna tar ut varandra, men det betyder inte att hopparen står still. Farten ändras bara inte.'),
           ('Hopparen faller med konstant fart', True, 'Den resulterande kraften är noll. Då är accelerationen noll, och farten ändras inte.'),
           ('Hopparen faller allt långsammare', False, 'Farten minskar bara om luftmotståndet är större än tyngdkraften.')]),
      [S('Resulterande kraft: \\(F_\\text{res}=mg-F_\\text{luft}=0\\)', P('Krafterna är lika stora och motsatt riktade.')),
       S(N2, M('a=\\dfrac{F_\\text{res}}{m}=0'), P('Accelerationen är noll, så farten är konstant. Hopparen faller nedåt med samma fart hela tiden.'))],
      'Hopparen faller med konstant fart.', 'Hur stor är den resulterande kraften? Vad betyder det för accelerationen?', 1,
      fig_skarm(), formaga=('begrepp',)),
    U('krafterna på en hiss som startar uppåt', RITA,
      '<p>En hiss hänger i en lina. Hissen startar uppåt och ökar farten.</p>{FIG}<p>Vilket påstående om krafterna på hissen stämmer?</p>',
      Alt([('Kraften från linan är lika stor som tyngdkraften', False, 'Då vore den resulterande kraften noll, och hissen skulle inte öka farten.'),
           ('Kraften från linan är mindre än tyngdkraften', False, 'Då skulle den resulterande kraften peka nedåt, men hissen accelererar uppåt.'),
           ('Tyngdkraften verkar inte medan hissen rör sig', False, 'Tyngdkraften verkar alltid på hissen.'),
           ('Kraften från linan är större än tyngdkraften', True, 'Accelerationen är uppåt, så den resulterande kraften måste vara uppåt.')]),
      [S(N2, P('Den resulterande kraften har samma riktning som accelerationen, alltså uppåt.')),
       S('Jämför krafterna', M('F_\\text{res}=F_\\text{lina}-mg\\gt 0'), P('Kraften från linan uppåt är större än tyngdkraften nedåt.'))],
      'Kraften från linan är större än tyngdkraften.', 'Åt vilket håll är accelerationen? Åt vilket håll måste den resulterande kraften peka?', 1,
      fig_hiss(), formaga=('begrepp',)),
    U('två kopplade vagnar', KOPP,
      '<p>Två vagnar med massorna 2,0 kg och 4,0 kg är kopplade till varandra. Den högra vagnen dras med kraften 12 N. '
      'Bortse från friktion.</p>{FIG}<p>Hur stor acceleration får vagnarna?</p>',
      Num(2.0, 'm/s²', 1e-9),
      [givet(['m=2{,}0\\ \\text{kg}+4{,}0\\ \\text{kg}=6{,}0\\ \\text{kg}', 'F_\\text{res}=12\\ \\text{N}'], 'accelerationen \\(a\\).'),
       S(N2 + ' för båda vagnarna tillsammans', P('Vagnarna följs åt och har samma acceleration. Räkna dem som en enda kropp.'),
         M('a=\\dfrac{12\\ \\text{N}}{6{,}0\\ \\text{kg}}=2{,}0\\ \\text{m/s}^2'))],
      'Vagnarna får accelerationen 2,0 m/s².', 'Vagnarna rör sig tillsammans. Vilken massa ska kraften accelerera?', 1,
      fig_vagnar(), formaga=('procedur',)),
    U('den resulterande kraften ur en v–t-graf', FMA,
      '<p>En vagn med massan 0,50 kg ökar farten. Grafen visar vagnens fart som funktion av tiden.</p>{FIG}'
      '<p>Hur stor är den resulterande kraften på vagnen?</p>',
      Num(0.75, 'N', 1e-9),
      [givet(['m=0{,}50\\ \\text{kg}', 'v=3{,}0\\ \\text{m/s}\\ \\text{vid}\\ t=2{,}0\\ \\text{s},\\ v_0=0'], 'den resulterande kraften \\(F_\\text{res}\\).'),
       S('Accelerationen: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', M('a=\\dfrac{3{,}0\\ \\text{m/s}}{2{,}0\\ \\text{s}}=1{,}5\\ \\text{m/s}^2')),
       S(N2, M('F_\\text{res}=0{,}50\\ \\text{kg}\\cdot1{,}5\\ \\text{m/s}^2=0{,}75\\ \\text{N}'))],
      'Den resulterande kraften är 0,75 N.', 'Ta först fram accelerationen ur grafen.', 2,
      fig_vt(), formaga=('procedur',)),
    U('curlingstenen som bromsas av friktionen', MOT,
      '<p>En curlingsten med massan 20 kg glider på isen. Den enda kraften längs isen är friktionen, som är 4,0 N.</p>{FIG}'
      '<p>Hur stor är stenens retardation?</p>',
      Num(0.20, 'm/s²', 1e-9),
      [givet(['m=20\\ \\text{kg}', 'F_\\text{res}=4{,}0\\ \\text{N}\\ \\text{(bakåt)}'], 'retardationen \\(a\\).'),
       S(N2 + ' ger \\(a=\\dfrac{F_\\text{res}}{m}\\)', M('a=\\dfrac{4{,}0\\ \\text{N}}{20\\ \\text{kg}}=0{,}20\\ \\text{m/s}^2'),
         P('Kraften är riktad bakåt, så stenen saktar in.'))],
      'Stenens retardation är 0,20 m/s².', 'Friktionen är den resulterande kraften.', 1,
      fig_curling(), formaga=('procedur',)),
]
