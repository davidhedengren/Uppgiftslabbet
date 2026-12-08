"""Fy1, Storheter och enheter (enheter). Tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 45 kort på nivå 1–2, men många var listor av typen ”Omvandla … till …” och delmomentet rimlighet och
enhetskontroll hade bara tolv kort. Här finns en hastighetsmätare, ett maratonlopp, avståndet till solen, en spruta,
atomavståndet i en kristall, två rimlighetsfrågor (promenadfart och papperstjocklek), kakel på ett golv, ett akvarium
och en enhetskontroll av en formel.
"""
import math

from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 2, None, 'enheter'
VARDESIFFROR = 2
OMV = 'Enhetsomvandling'
PREF = 'Prefix och tiopotenser'
AV = 'Area- och volymenheter'
RIM = 'Rimlighet och enhetskontroll'
GRA = '#4a5b6a'


# ------------------------------------------------------------------ figurer
def fig_matare():
    cx, cy, R = 210, 160, 120
    ut = (f'<path d="M{cx - R - 14} {cy} A {R + 14} {R + 14} 0 0 1 {cx + R + 14} {cy} L{cx + R + 14} {cy + 24} '
          f'L{cx - R - 14} {cy + 24} Z" fill="#1e2a36"/>'
          + f'<path d="M{cx - R} {cy} A {R} {R} 0 0 1 {cx + R} {cy}" fill="none" stroke="#c8d0d8" stroke-width="3"/>')
    for v in range(0, 161, 10):
        a = math.radians(180 - v / 160 * 180)
        L = 14 if v % 20 == 0 else 7
        p = (cx + R * math.cos(a), cy - R * math.sin(a))
        q = (cx + (R - L) * math.cos(a), cy - (R - L) * math.sin(a))
        ut += linje(p, q, '#c8d0d8', 2.2 if v % 20 == 0 else 1.4)
        if v % 20 == 0:
            ut += text(cx + (R - 32) * math.cos(a), cy - (R - 32) * math.sin(a) + 5, str(v), 14, 'middle', '#c8d0d8', True)
    a = math.radians(180 - 90 / 160 * 180)
    ut += (linje((cx, cy), (cx + (R - 18) * math.cos(a), cy - (R - 18) * math.sin(a)), '#ff5a4f', 4)
           + f'<circle cx="{cx}" cy="{cy}" r="9" fill="#ff5a4f"/>'
           + text(cx + 46, cy - 12, 'km/h', 15, 'middle', '#c8d0d8', True))
    return svg(420, 190, 'En hastighetsmätare med skala från 0 till 160 km/h. Nålen pekar på 90.', ut)


def fig_spruta():
    x0, y0, k = 60, 70, 55
    ut = (f'<rect x="{x0}" y="{y0}" width="{5.6 * k}" height="40" rx="4" fill="#f4f7fa" stroke="{INK}" stroke-width="2"/>'
          + f'<rect x="{x0}" y="{y0 + 2}" width="{3.5 * k}" height="36" fill="#bcd7f2"/>'
          + linje((x0 - 34, y0 + 20), (x0, y0 + 20), INK, 2) + f'<rect x="{x0 - 8}" y="{y0 + 12}" width="8" height="16" fill="{INK}"/>'
          + f'<rect x="{x0 + 3.5 * k}" y="{y0 + 2}" width="9" height="36" fill="#55606b"/>'
          + linje((x0 + 3.5 * k + 9, y0 + 20), (x0 + 5.6 * k + 30, y0 + 20), '#55606b', 6)
          + f'<rect x="{x0 + 5.6 * k + 30}" y="{y0 - 4}" width="8" height="48" fill="#55606b"/>')
    for i in range(0, 11):
        v = i / 2
        x = x0 + v * k
        L = 16 if i % 2 == 0 else 9
        ut += linje((x, y0), (x, y0 + L), INK, 1.6 if i % 2 == 0 else 1.1)
        if i % 2 == 0:
            ut += text(x, y0 - 8, str(int(v)), 14, 'middle', INK, True)
    ut += text(x0 + 5.6 * k - 4, y0 - 8, 'ml', 14, 'end', INK, True)
    return svg(420, 130, 'En spruta med skala från 0 till 5 ml i steg om 0,5 ml. Vätskan når fram till 3,5 ml.', ut)


def fig_golv():
    x0, y0, k = 90, 24, 60
    W, H = 4.0 * k, 3.0 * k
    ut = f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="#f4efe6" stroke="{INK}" stroke-width="2"/>'
    t = 0.2 * k
    for i in range(6):
        for j in range(5):
            ut += (f'<rect x="{x0 + i * t}" y="{y0 + H - (j + 1) * t}" width="{t}" height="{t}" fill="#cfe0f3" '
                   f'stroke="{BLA}" stroke-width="0.8"/>')
    ut += (linje((x0, y0 + H + 16), (x0 + W, y0 + H + 16), INK, 1.4) + linje((x0, y0 + H + 10), (x0, y0 + H + 22), INK, 1.4)
           + linje((x0 + W, y0 + H + 10), (x0 + W, y0 + H + 22), INK, 1.4) + text(x0 + W / 2, y0 + H + 36, '4,0 m', 15, 'middle', INK, True)
           + linje((x0 - 16, y0), (x0 - 16, y0 + H), INK, 1.4) + linje((x0 - 22, y0), (x0 - 10, y0), INK, 1.4)
           + linje((x0 - 22, y0 + H), (x0 - 10, y0 + H), INK, 1.4) + text(x0 - 24, y0 + H / 2 + 5, '3,0 m', 15, 'end', INK, True)
           + text(x0 + W / 2 + 40, y0 + 60, 'en platta:', 13, 'middle', BLA, True)
           + text(x0 + W / 2 + 40, y0 + 78, '20 cm × 20 cm', 13, 'middle', BLA, True))
    return svg(420, 250, 'Ett golv som är 4,0 m långt och 3,0 m brett. I ena hörnet ligger några kvadratiska plattor med sidan 20 cm.', ut)


def fig_akvarium():
    x0, y0, w, h, dx, dy = 70, 70, 240, 160, 60, -40
    ut = (f'<path d="M{x0} {y0} L{x0 + dx} {y0 + dy} L{x0 + w + dx} {y0 + dy} L{x0 + w} {y0} Z" fill="#e3eef8" stroke="{INK}" stroke-width="1.6"/>'
          + f'<path d="M{x0 + w} {y0} L{x0 + w + dx} {y0 + dy} L{x0 + w + dx} {y0 + h + dy} L{x0 + w} {y0 + h} Z" fill="#cfe2f4" stroke="{INK}" stroke-width="1.6"/>'
          + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#bcd7f2" fill-opacity="0.7" stroke="{INK}" stroke-width="1.8"/>'
          + text(x0 + w / 2, y0 + h + 24, '60 cm', 15, 'middle', INK, True)
          + text(x0 - 10, y0 + h / 2 + 5, '40 cm', 15, 'end', INK, True)
          + text(x0 + w + dx / 2 + 12, y0 + h + dy / 2 + 14, '30 cm', 15, 'start', INK, True))
    return svg(420, 262, 'Ett rätblocksformat akvarium som är 60 cm långt, 30 cm djupt och 40 cm högt.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    return [
    U('hastighetsmätaren visar 90 km/h', OMV,
      '<p>En bils hastighetsmätare visar farten.</p>{FIG}<p>Hur många meter per sekund kör bilen?</p>',
      Num(25, 'm/s', 0.25),
      [S('Omvandlingen: \\(1\\ \\text{km/h}=\\dfrac{1}{3{,}6}\\ \\text{m/s}\\)', M('1\\ \\text{km/h}=\\dfrac{1\\,000\\ \\text{m}}{3\\,600\\ \\text{s}}=\\dfrac{1}{3{,}6}\\ \\text{m/s}')),
       S('Dela med 3,6', M('\\dfrac{90}{3{,}6}\\ \\text{m/s}=25\\ \\text{m/s}'))],
      'Bilen kör 25 m/s.', 'Hur många meter är en kilometer, och hur många sekunder är en timme?', 1,
      fig_matare(), formaga=('procedur',)),
    U('maratonloppet i sekunder', OMV,
      '<p>År 2023 sprang Kelvin Kiptum maraton på 2 h 0 min 35 s.</p><p>Hur många sekunder är det?</p>',
      Antal(2 * 3600 + 35, 's'),
      [S('En timme: \\(1\\ \\text{h}=3\\,600\\ \\text{s}\\)', M('2\\ \\text{h}=2\\cdot3\\,600\\ \\text{s}=7\\,200\\ \\text{s}')),
       S('Lägg till sekunderna', M('7\\,200\\ \\text{s}+35\\ \\text{s}=7\\,235\\ \\text{s}'))],
      'Loppet tog 7 235 s.', 'Hur många sekunder är en timme?', 1,
      None, formaga=('procedur',)),
    U('avståndet till solen i grundpotensform', PREF,
      '<p>Avståndet från jorden till solen är ungefär 150 miljoner kilometer.</p>'
      '<p>Hur många meter är det? Skriv svaret i grundpotensform.</p>',
      Num(1.5e11, 'm', 1.5e9),
      [S('Miljoner kilometer i kilometer', M('150\\ \\text{miljoner km}=150\\cdot10^{6}\\ \\text{km}'), M('150\\cdot10^{6}\\ \\text{km}=1{,}5\\cdot10^{8}\\ \\text{km}')),
       S('Kilometer i meter: \\(1\\ \\text{km}=10^3\\ \\text{m}\\)', M('1{,}5\\cdot10^{8}\\cdot10^{3}\\ \\text{m}=1{,}5\\cdot10^{11}\\ \\text{m}'))],
      'Avståndet är \\(1{,}5\\cdot10^{11}\\) m.', 'Skriv 150 miljoner som en tiopotens först.', 1,
      None, formaga=('procedur',)),
    U('sprutan i kubikcentimeter', AV,
      '<p>Figuren visar en spruta med vätska.</p>{FIG}<p>Hur många kubikcentimeter vätska innehåller sprutan?</p>',
      Num(3.5, 'cm³', 0.035),
      [S('Läs av skalan', P('Vätskan når fram till 3,5 ml.')),
       S('En milliliter är en kubikcentimeter: \\(1\\ \\text{ml}=1\\ \\text{cm}^3\\)', M('3{,}5\\ \\text{ml}=3{,}5\\ \\text{cm}^3'))],
      'Sprutan innehåller 3,5 cm³.', 'Hur många kubikcentimeter är en milliliter?', 1,
      fig_spruta(), formaga=('procedur',)),
    U('atomavståndet i pikometer', PREF,
      '<p>I en kopparkristall är avståndet mellan två grannatomer ungefär 0,26 nm.</p><p>Hur många pikometer är det?</p>',
      Num(260, 'pm', 2.6),
      [S('Prefixen: \\(1\\ \\text{nm}=10^{-9}\\ \\text{m}\\) och \\(1\\ \\text{pm}=10^{-12}\\ \\text{m}\\)',
         P('En nanometer är tusen pikometer.'), M('1\\ \\text{nm}=1\\,000\\ \\text{pm}')),
       S('Multiplicera med 1 000', M('0{,}26\\ \\text{nm}=0{,}26\\cdot1\\,000\\ \\text{pm}=260\\ \\text{pm}'))],
      'Avståndet är 260 pm.', 'Hur många pikometer går det på en nanometer?', 1,
      None, formaga=('procedur',)),
    U('rimlig promenadfart', RIM,
      '<p>Vilken av farterna är rimlig för en människa som promenerar?</p>',
      Alt([('1,4 m/s', True, 'Det är ungefär 5 km/h, en vanlig promenadtakt.'),
           ('14 m/s', False, 'Det är 50 km/h, snabbare än världens snabbaste sprinter.'),
           ('0,14 km/h', False, 'Det är bara drygt 2 meter per minut.'),
           ('140 km/h', False, 'Det är farten för en bil på motorväg.')]),
      [S('Gör om till km/h: \\(1\\ \\text{m/s}=3{,}6\\ \\text{km/h}\\)', M('1{,}4\\ \\text{m/s}\\cdot3{,}6\\approx5\\ \\text{km/h}'), M('14\\ \\text{m/s}\\cdot3{,}6\\approx50\\ \\text{km/h}')),
       S('Jämför med erfarenhet', P('En människa promenerar ungefär 5 km på en timme. Det stämmer med 1,4 m/s.'))],
      'En rimlig promenadfart är 1,4 m/s.', 'Hur långt hinner du gå på en timme?', 1,
      None, formaga=('begrepp',)),
    U('rimlig tjocklek för ett papper', RIM,
      '<p>En bunt med 500 kopieringspapper är ungefär 5 cm tjock.</p><p>Vilken tjocklek har ett papper?</p>',
      Alt([('0,1 mm', True, '5 cm delat på 500 ger 0,01 cm, alltså 0,1 mm.'),
           ('0,1 µm', False, 'Det är tusen gånger för tunt. En bunt på 500 papper skulle bara bli 0,05 mm.'),
           ('1 mm', False, 'Då skulle bunten bli 50 cm tjock.'),
           ('1 cm', False, 'Då skulle bunten bli 5 m tjock.')]),
      [S('Dela buntens tjocklek med antalet papper', M('\\dfrac{5\\ \\text{cm}}{500}=0{,}01\\ \\text{cm}')),
       S('Omvandla till millimeter: \\(1\\ \\text{cm}=10\\ \\text{mm}\\)', M('0{,}01\\ \\text{cm}=0{,}1\\ \\text{mm}'))],
      'Ett papper är ungefär 0,1 mm tjockt.', 'Dela buntens tjocklek med antalet papper.', 1,
      None, formaga=('procedur', 'begrepp')),
    U('kakelplattor på ett golv', AV,
      '<p>Ett golv ska täckas med kvadratiska plattor.</p>{FIG}<p>Hur många plattor behövs?</p>',
      Antal(300),
      [S('Area av en rektangel: \\(A=l\\cdot b\\)', M('A_{\\text{golv}}=4{,}0\\ \\text{m}\\cdot3{,}0\\ \\text{m}=12\\ \\text{m}^2')),
       S('En plattas area i kvadratmeter', M('20\\ \\text{cm}=0{,}20\\ \\text{m}'), M('A_{\\text{platta}}=0{,}20\\ \\text{m}\\cdot0{,}20\\ \\text{m}=0{,}040\\ \\text{m}^2')),
       S('Antal plattor', M('\\dfrac{12\\ \\text{m}^2}{0{,}040\\ \\text{m}^2}=300')),
       S('Kontroll längs kanterna', P('Längs 4,0 m ryms 20 plattor och längs 3,0 m ryms 15 plattor. \\(20\\cdot15=300\\).'))],
      'Det behövs 300 plattor.', 'Skriv golvets och plattans area i samma enhet.', 2,
      fig_golv(), formaga=('procedur',)),
    U('akvariets volym i liter', AV,
      '<p>Ett akvarium har formen av ett rätblock.</p>{FIG}<p>Hur många liter vatten rymmer akvariet?</p>',
      Num(72, 'liter', 0.72),
      [S('Volym av ett rätblock: \\(V=l\\cdot b\\cdot h\\)', M('V=60\\ \\text{cm}\\cdot30\\ \\text{cm}\\cdot40\\ \\text{cm}=72\\,000\\ \\text{cm}^3')),
       S('Kubikcentimeter i liter: \\(1\\ \\text{liter}=1\\ \\text{dm}^3=1\\,000\\ \\text{cm}^3\\)',
         M('\\dfrac{72\\,000}{1\\,000}\\ \\text{liter}=72\\ \\text{liter}')),
       S('Annat sätt: räkna i decimeter', M('6{,}0\\ \\text{dm}\\cdot3{,}0\\ \\text{dm}\\cdot4{,}0\\ \\text{dm}=72\\ \\text{dm}^3'), M('72\\ \\text{dm}^3=72\\ \\text{liter}'))],
      'Akvariet rymmer 72 liter.', 'Hur många kubikcentimeter är en liter?', 2,
      fig_akvarium(), formaga=('procedur',)),
    U('enhetskontroll av en sträckformel', RIM,
      '<p>Tim har glömt formeln för sträckan som ett föremål rör sig från stillastående med konstant acceleration \\(a\\) under '
      'tiden \\(t\\).</p><p>Vilken av formlerna kan vara rätt, om man bara ser på enheterna?</p>',
      Alt([('\\(s=\\dfrac{at^2}{2}\\)', True, 'Enheten blir \\(\\text{m/s}^2\\cdot\\text{s}^2=\\text{m}\\), en sträcka.'),
           ('\\(s=\\dfrac{at}{2}\\)', False, 'Enheten blir \\(\\text{m/s}^2\\cdot\\text{s}=\\text{m/s}\\), en fart.'),
           ('\\(s=\\dfrac{a}{2t}\\)', False, 'Enheten blir \\(\\text{m/s}^3\\).'),
           ('\\(s=\\dfrac{2a}{t^2}\\)', False, 'Enheten blir \\(\\text{m/s}^4\\).')]),
      [S('Enheterna för \\(a\\) och \\(t\\)', P('Accelerationen har enheten \\(\\text{m/s}^2\\) och tiden \\(\\text{s}\\). '
         'Sträckan ska få enheten \\(\\text{m}\\). Talet 2 har ingen enhet.')),
       S('Pröva \\(s=\\dfrac{at^2}{2}\\)', M('\\dfrac{\\text{m}}{\\text{s}^2}\\cdot\\text{s}^2=\\text{m}')),
       S('Pröva de andra', P('\\(\\dfrac{at}{2}\\) ger \\(\\text{m/s}\\), \\(\\dfrac{a}{2t}\\) ger \\(\\text{m/s}^3\\) och '
         '\\(\\dfrac{2a}{t^2}\\) ger \\(\\text{m/s}^4\\). Bara den första formeln ger en sträcka.'))],
      'Formeln \\(s=\\dfrac{at^2}{2}\\) har rätt enhet.', 'Vilken enhet ska en sträcka ha? Sätt in enheterna i varje formel.', 2,
      None, formaga=('begrepp', 'resonemang')),
    ]


UPPG = uppgifter()
