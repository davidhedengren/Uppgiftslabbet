"""Fy2, Växelström i spole och kondensator. Tio spoleuppgifter på träningsnivå 1–2 (2026-12-07).

Användaren vill inte ha fler kondensatoruppgifter, så alla tio handlar om spolar. Sammanhang: reaktansen ur en graf
(läsa av och bestämma induktansen), strömmen när frekvensen fördubblas (flerval), vilken graf som hör till en spole
(flerval), spolen i en högtalares delningsfilter, drosseln i en lysrörsarmatur, frekvensen för en given reaktans,
likspänning eller växelspänning genom samma spole (flerval), reaktansen ur två mätare och frekvensen som ger en
viss ström. Inga konstanter behövs. Svaren rättas med svarVardesiffror: 2.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .hjalp import Alt, M, Num, P, S, U
from .fy2_langdkontraktion import givet

BANK, KAP, KURS, OMR = 'uppgifter2.js', 3, None, 'vaxelstrom_spole_kondensator'
VARDESIFFROR = 2
REAK = 'Induktiv och kapacitiv reaktans'
GRAF = 'Reaktans och frekvens i grafer och kretsar'
GRA = '#4a5b6a'


def tva(x):
    return float(f'{x:.2g}')


L_GRAF = 50 / (2 * math.pi * 400)
X_FILTER = 2 * math.pi * 2000 * 0.80e-3
I_DROSSEL = 160 / (2 * math.pi * 50 * 1.2)
F_100 = 100 / (2 * math.pi * 0.025)
F_50MA = 12 / 0.050 / (2 * math.pi * 0.15)
assert tva(L_GRAF) == 0.020 and tva(X_FILTER) == 10 and tva(I_DROSSEL) == 0.42 and tva(F_100) == 640 and tva(F_50MA) == 250
assert 3.0 / 0.025 == 120

XL = 'Induktiv reaktans: \\(X_L=2\\pi fL\\)'
OHM = 'Ohms lag för spolen: \\(U=X_L I\\)'


# ------------------------------------------------------------------ figurer
def spole(x1, y, n=4, b=20, farg=INK):
    d = f'M{x1} {y}' + ''.join(f' q {b / 2:.0f} -18 {b} 0' for _ in range(n))
    return f'<path d="{d}" fill="none" stroke="{farg}" stroke-width="2.6"/>'


def kalla_ac(x, y):
    return f'<circle cx="{x}" cy="{y}" r="17" fill="#fff" stroke="{INK}" stroke-width="2.2"/>' + text(x, y + 6, '~', 18, fill=INK, bold=True)


def batteri(x, y):
    return (linje((x - 17, y - 5), (x + 17, y - 5), INK, 2.4) + linje((x - 9, y + 5), (x + 9, y + 5), INK, 5))


def matare(x, y, bokstav):
    return f'<circle cx="{x}" cy="{y}" r="14" fill="#fff" stroke="{INK}" stroke-width="2"/>' + text(x, y + 6, bokstav, 15, fill=INK, bold=True)


def krets(x0, x1, y0, y1, kalla='ac', spole_text='', ampere=None, volt=None):
    """Slinga med källan på vänster sida, spolen i övre ledningen, ev. amperemeter nederst och voltmeter över spolen."""
    ym = (y0 + y1) / 2
    sx = (x0 + x1) / 2 - 40
    gap = 17 if kalla == 'ac' else 5  # ledningarna slutar vid källan och mätaren i stället för att gå bakom dem
    ax = sx + 40
    ut = (linje((x0, y0), (sx, y0), INK, 2) + spole(sx, y0) + linje((sx + 80, y0), (x1, y0), INK, 2) + linje((x1, y0), (x1, y1), INK, 2)
          + (linje((x0, y1), (ax - 14, y1), INK, 2) + linje((ax + 14, y1), (x1, y1), INK, 2) if ampere is not None else linje((x0, y1), (x1, y1), INK, 2))
          + linje((x0, y0), (x0, ym - gap), INK, 2) + linje((x0, ym + gap), (x0, y1), INK, 2)
          + (kalla_ac(x0, ym) if kalla == 'ac' else batteri(x0, ym)))
    if spole_text:
        ut += text(sx + 40, y0 - 26, spole_text, 14, fill=BLA, bold=True)
    if ampere is not None:
        ut += matare(sx + 40, y1, 'A') + text(sx + 40, y1 + 32, ampere, 13, fill=ROD, bold=True) if ampere else matare(sx + 40, y1, 'A')
    if volt is not None:
        yv = y0 + 50
        ut += (linje((sx, y0), (sx, yv), INK, 1.6) + linje((sx, yv), (sx + 26, yv), INK, 1.6)
               + linje((sx + 54, yv), (sx + 80, yv), INK, 1.6) + linje((sx + 80, yv), (sx + 80, y0), INK, 1.6)
               + matare(sx + 40, yv, 'V') + text(sx + 40, yv + 32, volt, 13, fill=ROD, bold=True))
    return ut


def fig_las():
    def extra(X, Y):
        return (linje((X(200), Y(0)), (X(200), Y(50)), ROD, 1.4, '5 4') + linje((X(0), Y(50)), (X(200), Y(50)), ROD, 1.4, '5 4')
                + f'<circle cx="{X(200):.1f}" cy="{Y(50):.1f}" r="4.5" fill="{ROD}"/>'
                + linje((X(400), Y(0) - 4), (X(400), Y(0) + 4), INK, 1.4) + text(X(400), Y(0) + 18, '400', 13, fill=GRA))
    return graf(420, 260, 0, 420, 0, 110, [(lambda f: 0.25 * f, BLA)], [(v, str(v)) for v in (100, 200, 300)],
                [(v, str(v)) for v in (25, 50, 75, 100)], xnamn='f (Hz)', ynamn='X (Ω)', marg=(48, 30, 26, 36),
                etikett='Reaktansen för en spole som funktion av frekvensen. Grafen är en rät linje genom origo som går genom punkten 200 hertz, 50 ohm.', extra=extra)


def fig_induktans():
    def extra(X, Y):
        return (linje((X(400), Y(0)), (X(400), Y(50)), ROD, 1.4, '5 4') + linje((X(0), Y(50)), (X(400), Y(50)), ROD, 1.4, '5 4')
                + f'<circle cx="{X(400):.1f}" cy="{Y(50):.1f}" r="4.5" fill="{ROD}"/>'
                + linje((X(500), Y(0) - 4), (X(500), Y(0) + 4), INK, 1.4) + text(X(500), Y(0) + 18, '500', 13, fill=GRA))
    return graf(420, 260, 0, 520, 0, 70, [(lambda f: 0.125 * f, BLA)], [(v, str(v)) for v in (100, 200, 300, 400)],
                [(v, str(v)) for v in (10, 20, 30, 40, 50, 60)], xnamn='f (Hz)', ynamn='X (Ω)', marg=(48, 30, 26, 36),
                etikett='Reaktansen för en spole som funktion av frekvensen. Grafen är en rät linje genom origo som går genom punkten 400 hertz, 50 ohm.', extra=extra)


def fig_fordubbla():
    inre = (krets(150, 330, 55, 165, spole_text='spole', ampere='') + text(124, 106, '230 V', 14, 'end', INK, True)
            + text(124, 126, '50 Hz → 100 Hz', 13, 'end', ROD, True))
    return svg(420, 200, 'En spole ansluten till en växelspänning på 230 volt. Frekvensen ökas från 50 till 100 hertz. En amperemeter mäter strömmen.', inre)


def fig_valj():
    def ruta(x, y, namn, kurva):
        w, h = 160, 90
        return (linje((x, y + h), (x + w, y + h), INK, 1.6) + linje((x, y + h), (x, y), INK, 1.6)
                + text(x + w - 2, y + h + 16, 'f', 13, 'end', GRA) + text(x - 6, y + 12, 'X', 13, 'end', GRA)
                + f'<path d="{kurva(x, y, w, h)}" fill="none" stroke="{BLA}" stroke-width="2.4"/>'
                + text(x + w / 2, y - 10, namn, 15, fill=INK, bold=True))
    rak = lambda x, y, w, h: f'M{x} {y + h} L{x + w - 8} {y + 8}'  # noqa: E731
    hyp = lambda x, y, w, h: 'M' + ' L'.join(f'{x + 12 + t:.1f} {y + h - min(h - 4, 900 / (t + 10)):.1f}' for t in range(0, w - 12, 4))  # noqa: E731
    vag = lambda x, y, w, h: f'M{x} {y + 40} L{x + w - 8} {y + 40}'  # noqa: E731
    sne = lambda x, y, w, h: f'M{x} {y + 60} L{x + w - 8} {y + 8}'  # noqa: E731
    inre = (ruta(50, 35, 'A', rak) + ruta(260, 35, 'B', hyp) + ruta(50, 170, 'C', vag) + ruta(260, 170, 'D', sne))
    return svg(440, 285, 'Fyra grafer med reaktansen X mot frekvensen f. A är en rät linje genom origo, B en kurva som avtar, C en horisontell linje och D en rät linje som börjar ovanför origo.', inre)


def fig_filter():
    inre = (f'<rect x="30" y="80" width="96" height="60" rx="6" fill="#eef4fc" stroke="{INK}" stroke-width="2"/>'
            + text(78, 115, 'förstärkare', 13, fill=INK, bold=True)
            + linje((126, 100), (180, 100), INK, 2) + spole(180, 100) + linje((260, 100), (330, 100), INK, 2) + linje((126, 120), (330, 120), INK, 2)
            + f'<rect x="330" y="92" width="14" height="36" fill="#dbe4ec" stroke="{INK}" stroke-width="2"/>'
            + f'<path d="M344 92 L372 70 L372 150 L344 128 Z" fill="#dbe4ec" stroke="{INK}" stroke-width="2"/>'
            + text(220, 66, 'L = 0,80 mH', 14, fill=BLA, bold=True) + text(352, 172, 'bashögtalare', 13, fill=INK, bold=True))
    return svg(420, 190, 'En förstärkare kopplad till en bashögtalare genom en spole med induktansen 0,80 millihenry.', inre)


def fig_drossel():
    inre = (krets(150, 330, 60, 170, spole_text='L = 1,2 H', ampere='I = ?') + text(124, 112, '160 V', 14, 'end', INK, True)
            + text(124, 132, '50 Hz', 14, 'end', INK, True))
    return svg(420, 220, 'En drossel med induktansen 1,2 henry ansluten till 160 volt och 50 hertz. En amperemeter mäter strömmen.', inre)


def fig_frekvens():
    inre = (krets(150, 330, 60, 170, spole_text='L = 25 mH') + text(124, 122, 'f = ?', 15, 'end', ROD, True)
            + text(240, 124, 'X = 100 Ω', 14, fill=ROD, bold=True))
    return svg(420, 200, 'En spole med induktansen 25 millihenry ansluten till en växelspänning med okänd frekvens. Reaktansen ska vara 100 ohm.', inre)


def fig_lik_vaxel():
    inre = (krets(50, 180, 60, 160, kalla='dc', ampere='') + text(115, 196, 'likspänning 6,0 V', 13, fill=INK, bold=True)
            + krets(260, 390, 60, 160, kalla='ac', ampere='') + text(325, 196, 'växelspänning 6,0 V', 13, fill=INK, bold=True))
    return svg(440, 210, 'Samma spole kopplas till vänster till ett batteri på 6,0 volt och till höger till en växelspänning med effektivvärdet 6,0 volt. I båda kretsarna mäter en amperemeter strömmen.', inre)


def fig_matare():
    inre = krets(150, 330, 50, 180, ampere='25 mA', volt='3,0 V')
    return svg(420, 225, 'En spole ansluten till en växelspänning. Voltmetern över spolen visar 3,0 volt och amperemetern visar 25 milliampere.', inre)


def fig_strom():
    inre = (krets(150, 330, 60, 170, spole_text='L = 0,15 H', ampere='50 mA') + text(124, 112, '12 V', 14, 'end', INK, True)
            + text(124, 132, 'f = ?', 14, 'end', ROD, True))
    return svg(420, 225, 'En spole med induktansen 0,15 henry ansluten till 12 volt med okänd frekvens. Amperemetern ska visa 50 milliampere.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('reaktansen ur en graf', GRAF,
      '<p>Grafen visar hur reaktansen för en spole beror på frekvensen.</p>{FIG}<p>Hur stor är spolens reaktans vid 320 Hz?</p>',
      Num(80, 'Ω', 0),
      [givet('Ur grafen: \\(X_L=50\\ \\Omega\\) vid \\(f=200\\) Hz. Sökt: \\(X_L\\) vid 320 Hz.'),
       S('Reaktansen är proportionell mot frekvensen: \\(X_L=2\\pi fL\\)', P('Grafen är en rät linje genom origo, så reaktansen ökar lika många gånger som frekvensen.')),
       S('Räkna om från 200 Hz till 320 Hz', M('\\frac{320}{200}=1{,}6'), M('X_L=1{,}6\\cdot50\\ \\Omega=80\\ \\Omega'))],
      'Reaktansen är 80 Ω vid 320 Hz.', 'Läs av en punkt där linjen går genom ett jämnt rutnätsvärde. Hur många gånger större är 320 Hz?', 1,
      fig_las(), formaga=('procedur',)),
    U('induktansen ur en graf', GRAF,
      '<p>Grafen visar hur reaktansen för en spole beror på frekvensen.</p>{FIG}<p>Hur stor induktans har spolen?</p>',
      Num(L_GRAF, 'H', 1e-5),
      [givet('Ur grafen: \\(X_L=50\\ \\Omega\\) vid \\(f=400\\) Hz. Sökt: induktansen \\(L\\).'),
       S(XL + ', lös ut \\(L\\)', M('L=\\frac{X_L}{2\\pi f}')),
       S('Sätt in den avlästa punkten', M('L=\\frac{50\\ \\Omega}{2\\pi\\cdot400\\ \\text{Hz}}\\approx0{,}020\\ \\text{H}'))],
      'Spolen har induktansen ungefär 0,020 H (20 mH).', 'Välj en punkt på linjen som är lätt att läsa av. Vilket samband kopplar ihop reaktans, frekvens och induktans?', 2,
      fig_induktans(), formaga=('procedur',)),
    U('strömmen när frekvensen fördubblas', GRAF,
      '<p>En spole är ansluten till en växelspänning med effektivvärdet 230 V och frekvensen 50 Hz. Spolens resistans är försumbar. '
      'Frekvensen ökas till 100 Hz medan spänningen är densamma.</p>{FIG}<p>Hur ändras strömmen genom spolen?</p>',
      Alt([('Strömmen halveras.', True, 'Reaktansen fördubblas när frekvensen fördubblas. Med samma spänning blir strömmen hälften så stor.'),
           ('Strömmen fördubblas.', False, 'Det skulle gälla om reaktansen halverades. För en spole ökar reaktansen med frekvensen.'),
           ('Strömmen är oförändrad.', False, 'Så är det för ett vanligt motstånd. En spoles reaktans beror på frekvensen.'),
           ('Strömmen blir en fjärdedel så stor.', False, 'Reaktansen är proportionell mot frekvensen, inte mot kvadraten på den.')]),
      [S(XL, P('När frekvensen fördubblas blir reaktansen dubbelt så stor.')),
       S('Ohms lag för spolen: \\(I=\\dfrac{U}{X_L}\\)', P('Spänningen är densamma och reaktansen dubbelt så stor. Strömmen blir därför hälften så stor.'))],
      'Strömmen halveras.', 'Vad händer med spolens reaktans när frekvensen fördubblas?', 1,
      fig_fordubbla(), raknare=False, formaga=('begrepp',)),
    U('vilken graf som hör till en spole', GRAF,
      '<p>Graferna visar reaktansen \\(X\\) som funktion av frekvensen \\(f\\) för fyra olika komponenter.</p>{FIG}'
      '<p>Vilken graf kan höra till en ideal spole?</p>',
      Alt([('Graf A', True, 'En spoles reaktans är proportionell mot frekvensen. Grafen blir en rät linje genom origo.'),
           ('Graf B', False, 'Här minskar reaktansen när frekvensen ökar. För en spole ökar den.'),
           ('Graf C', False, 'Här beror reaktansen inte på frekvensen. En spoles reaktans ökar med frekvensen.'),
           ('Graf D', False, 'Linjen ökar, men vid frekvensen 0 skulle reaktansen inte vara 0. En ideal spole har ingen reaktans vid likström.')]),
      [S(XL, P('Reaktansen är proportionell mot frekvensen. Om frekvensen fördubblas, fördubblas reaktansen.'),
         P('Vid \\(f=0\\), alltså likström, är reaktansen 0. Grafen är därför en rät linje genom origo, graf A.'))],
      'Graf A hör till en ideal spole.', 'Vad blir \\(X_L\\) när \\(f=0\\)? Hur ändras \\(X_L\\) när \\(f\\) ökar?', 1,
      fig_valj(), raknare=False, formaga=('begrepp',)),
    U('spolen i en högtalares delningsfilter', REAK,
      '<p>En bashögtalare är kopplad till förstärkaren genom en spole med induktansen 0,80 mH. Spolen dämpar de ljusa tonerna.</p>{FIG}'
      '<p>Hur stor är spolens reaktans för en ton med frekvensen 2,0 kHz?</p>',
      Num(X_FILTER, 'Ω', 0.001),
      [givet('\\(L=0{,}80\\cdot10^{-3}\\) H, \\(f=2{,}0\\cdot10^3\\) Hz. Sökt: reaktansen \\(X_L\\).'),
       S(XL, M('X_L=2\\pi\\cdot2{,}0\\cdot10^3\\ \\text{Hz}\\cdot0{,}80\\cdot10^{-3}\\ \\text{H}'), M('X_L\\approx10\\ \\Omega'),
         P('Vid låga frekvenser är reaktansen liten, så bastonerna går igenom spolen.'))],
      'Reaktansen är ungefär 10 Ω.', 'Omvandla mH och kHz till H och Hz innan du sätter in.', 1,
      fig_filter(), formaga=('procedur',)),
    U('strömmen genom en drossel i en lysrörsarmatur', REAK,
      '<p>I en äldre lysrörsarmatur sitter en drossel, en spole med induktansen 1,2 H. Spänningen över drosseln har effektivvärdet 160 V och '
      'frekvensen är 50 Hz. Drosselns resistans är försumbar.</p>{FIG}<p>Hur stor är strömmens effektivvärde?</p>',
      Num(I_DROSSEL, 'A', 1e-4),
      [givet('\\(L=1{,}2\\) H, \\(U=160\\) V, \\(f=50\\) Hz. Sökt: strömmen \\(I\\).'),
       S(XL, M('X_L=2\\pi\\cdot50\\ \\text{Hz}\\cdot1{,}2\\ \\text{H}\\approx377\\ \\Omega')),
       S(OHM + ', lös ut \\(I\\)', M('I=\\frac{U}{X_L}=\\frac{160\\ \\text{V}}{377\\ \\Omega}\\approx0{,}42\\ \\text{A}'))],
      'Strömmens effektivvärde är ungefär 0,42 A.', 'Bestäm först drosselns reaktans. Den fungerar som resistansen i Ohms lag.', 2,
      fig_drossel(), formaga=('procedur',)),
    U('frekvensen som ger reaktansen 100 Ω', REAK,
      '<p>En spole har induktansen 25 mH.</p>{FIG}<p>Vid vilken frekvens är spolens reaktans 100 Ω?</p>',
      Num(F_100, 'Hz', 0.01),
      [givet('\\(L=25\\cdot10^{-3}\\) H, \\(X_L=100\\ \\Omega\\). Sökt: frekvensen \\(f\\).'),
       S(XL + ', lös ut \\(f\\)', M('f=\\frac{X_L}{2\\pi L}')),
       S('Sätt in reaktansen och induktansen', M('f=\\frac{100\\ \\Omega}{2\\pi\\cdot25\\cdot10^{-3}\\ \\text{H}}\\approx640\\ \\text{Hz}'))],
      'Reaktansen är 100 Ω vid ungefär 640 Hz.', 'Lös ut frekvensen ur sambandet för induktiv reaktans.', 2,
      fig_frekvens(), formaga=('procedur',)),
    U('likspänning eller växelspänning genom samma spole', GRAF,
      '<p>En spole har en liten resistans i lindningen. Den kopplas först till ett batteri på 6,0 V och sedan till en växelspänning '
      'med effektivvärdet 6,0 V och frekvensen 50 Hz.</p>{FIG}<p>I vilken krets blir strömmen störst?</p>',
      Alt([('I kretsen med batteriet', True, 'Med likspänning begränsas strömmen bara av lindningens resistans. Med växelspänning tillkommer reaktansen.'),
           ('I kretsen med växelspänningen', False, 'Med växelspänning har spolen reaktans utöver resistansen, så strömmen blir mindre.'),
           ('Strömmen blir lika stor, eftersom spänningarna är lika stora.', False, 'Spolen hindrar strömmen mer när strömmen hela tiden ändras, alltså vid växelspänning.'),
           ('Det går inte att avgöra utan spolens induktans.', False, 'Induktansen påverkar hur mycket mindre strömmen blir, men med växelspänning blir den alltid mindre.')]),
      [S('Med likspänning är frekvensen 0: \\(X_L=2\\pi fL=0\\)', P('Det är bara lindningens lilla resistans som begränsar strömmen.')),
       S('Med växelspänning är \\(X_L=2\\pi fL>0\\)', P('Spolen hindrar strömmen både med sin resistans och sin reaktans, så strömmen blir mindre.'))],
      'Strömmen blir störst i kretsen med batteriet.', 'Vilken frekvens har en likspänning? Vad blir spolens reaktans då?', 1,
      fig_lik_vaxel(), raknare=False, formaga=('begrepp',)),
    U('reaktansen ur två mätare', REAK,
      '<p>En spole med försumbar resistans är ansluten till en växelspänning. En voltmeter över spolen visar 3,0 V och en amperemeter '
      'i kretsen visar 25 mA. Båda visar effektivvärden.</p>{FIG}<p>Hur stor är spolens reaktans?</p>',
      Num(120, 'Ω', 0),
      [givet('\\(U=3{,}0\\) V, \\(I=25\\cdot10^{-3}\\) A. Sökt: reaktansen \\(X_L\\).'),
       S(OHM + ', lös ut \\(X_L\\)', M('X_L=\\frac{U}{I}=\\frac{3{,}0\\ \\text{V}}{0{,}025\\ \\text{A}}=120\\ \\Omega'))],
      'Spolens reaktans är 120 Ω.', 'Reaktansen används som resistansen i Ohms lag. Tänk på att strömmen är given i mA.', 1,
      fig_matare(), formaga=('procedur',)),
    U('frekvensen som ger strömmen 50 mA', REAK,
      '<p>En spole med induktansen 0,15 H och försumbar resistans är ansluten till en tongenerator. Spänningen har effektivvärdet 12 V, '
      'och frekvensen kan ändras.</p>{FIG}<p>Vid vilken frekvens har strömmen effektivvärdet 50 mA?</p>',
      Num(F_50MA, 'Hz', 0.01),
      [givet('\\(L=0{,}15\\) H, \\(U=12\\) V, \\(I=50\\cdot10^{-3}\\) A. Sökt: frekvensen \\(f\\).'),
       S(OHM + ', lös ut \\(X_L\\)', M('X_L=\\frac{U}{I}=\\frac{12\\ \\text{V}}{0{,}050\\ \\text{A}}=240\\ \\Omega')),
       S(XL + ', lös ut \\(f\\)', M('f=\\frac{X_L}{2\\pi L}=\\frac{240\\ \\Omega}{2\\pi\\cdot0{,}15\\ \\text{H}}'), M('f\\approx250\\ \\text{Hz}'))],
      'Strömmen är 50 mA vid ungefär 250 Hz.', 'Vilken reaktans behövs för att strömmen ska bli 50 mA?', 2,
      fig_strom(), formaga=('procedur',)),
]
