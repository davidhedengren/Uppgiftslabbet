"""Fy1, Elektrisk laddning (laddning). Tio uppgifter, sex på träningsnivå 1 och fyra på nivå 2 (2026-12-09).

Området hade 55 kort på nivå 1–2, och många var omräkningar av typen ”får … extra elektroner. Bestäm laddningen.” utan
figur. Här finns en jon ritad med protoner och elektroner, en platta där tecknen räknas, ett åskmoln över marken
(flerval), en gnista vid ett dörrhandtag, ett elektroskop (flerval), en tankbil som jordas (flerval), en tabell med
laddningen på oljedroppar (flerval), fyra hängande kulor (flerval), ett diagram över kammens laddning mot antalet drag
och andelen extra elektroner i en metallkula. Elementarladdningen står inte i texten (formelsamlingen). Talen är valda
så att e = 1,60·10⁻¹⁹ och 1,602·10⁻¹⁹ C ger samma svar med tre värdesiffror.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_fjadrar import morkt, tabell
from .fy2_langdkontraktion import givet
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'laddning'
VARDESIFFROR = 2
E = 1.602e-19
LADD = 'Laddning och elementarladdning'
LED = 'Ledare, influens och laddningsutjämning'
GRA = '#4a5b6a'
NB = '\u00a0'
QNE = 'Laddning: \\(Q=N\\cdot e\\)'


def tecken(x, y, s, farg, r=9):
    """Ring med ett plus- eller minustecken ritat som linjer (inte text, som skulle krocka med ringen)."""
    ut = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{farg}" stroke-width="1.6"/>'
    ut += linje((x - 5, y), (x + 5, y), farg, 2.2)
    if s == '+':
        ut += linje((x, y - 5), (x, y + 5), farg, 2.2)
    return ut


def plus(x, y):
    return tecken(x, y, '+', ROD)


def minus(x, y):
    return tecken(x, y, '−', BLA)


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


# ------------------------------------------------------------------ figurer
def fig_jon():
    import math
    cx, cy = 170, 120
    ut = (f'<circle cx="{cx}" cy="{cy}" r="56" fill="none" stroke="#A29EA8" stroke-width="1.4" stroke-dasharray="5 4"/>'
          + f'<circle cx="{cx}" cy="{cy}" r="98" fill="none" stroke="#A29EA8" stroke-width="1.4" stroke-dasharray="5 4"/>'
          + f'<circle cx="{cx}" cy="{cy}" r="28" fill="#fbe9e7" stroke="{ROD}" stroke-width="1.6"/>')
    karna = [(-9, -9), (9, -9), (0, 0), (-12, 6), (12, 6), (-4, 14), (4, -16), (14, -2), (-14, -2)]
    for dx, dy in karna:
        ut += f'<circle cx="{cx + dx}" cy="{cy + dy}" r="5" fill="{ROD}"/>'
    for k in range(2):
        v = math.radians(90 + 180 * k)
        ut += minus(cx + 56 * math.cos(v), cy - 56 * math.sin(v))
    for k in range(8):
        v = math.radians(22.5 + 45 * k)
        ut += minus(cx + 98 * math.cos(v), cy - 98 * math.sin(v))
    ut += (text(300, 70, 'kärnan:', 13, 'start', INK, True) + text(300, 88, '9 protoner', 13, 'start', ROD, True)
           + text(300, 106, '(neutronerna', 12, 'start', GRA) + text(300, 122, 'är inte ritade)', 12, 'start', GRA)
           + text(300, 170, 'elektroner:', 13, 'start', INK, True) + text(300, 188, 'blå ringar', 13, 'start', BLA, True))
    return svg(420, 240, 'En jon. Kärnan har 9 protoner. Runt kärnan finns 2 elektroner i det inre skalet och 8 i det yttre, '
                         'alltså 10 elektroner.', ut)


def fig_platta():
    ut = f'<rect x="40" y="30" width="340" height="150" rx="10" fill="#eef1f4" stroke="{INK}" stroke-width="2"/>'
    plusar = [(70, 60), (130, 60), (190, 60), (250, 60), (310, 60), (350, 60), (100, 105), (160, 105), (220, 105),
              (280, 105), (340, 105), (70, 150), (190, 150), (310, 150)]
    minusar = [(100, 60), (160, 60), (220, 60), (280, 60), (70, 105), (130, 105), (250, 105), (130, 150), (250, 150),
               (350, 150)]
    for x, y in plusar:
        ut += plus(x, y)
    for x, y in minusar:
        ut += minus(x, y)
    ut += text(210, 206, 'metallplatta', 13, 'middle', GRA, True)
    return svg(420, 216, 'En metallplatta med 14 plustecken och 10 minustecken utspridda. Varje tecken är en elementarladdning.', ut)


def fig_aska():
    ut = ('<path d="M60 90 C 40 60 80 30 120 44 C 140 14 210 14 230 40 C 260 20 330 30 330 64 C 370 70 370 110 330 112 '
          'L90 112 C 50 112 44 94 60 90 Z" fill="#c9ced6" stroke="#6e7681" stroke-width="1.8"/>')
    for x in range(110, 320, 40):
        ut += minus(x, 98)
    for x in (150, 230, 290):
        ut += plus(x, 54)
    ut += (f'<rect x="10" y="200" width="400" height="34" fill="#dfe6d8"/>' + linje((10, 200), (410, 200), '#7d8a72', 1.6)
           + text(210, 224, '? ? ? ? ?', 16, 'middle', INK, True)
           + text(390, 190, 'marken', 13, 'end', GRA, True) + text(390, 26, 'åskmoln', 13, 'end', GRA, True))
    return svg(420, 244, 'Ett åskmoln. Molnets undersida är negativt laddad och översidan positivt laddad. Under molnet finns '
                         'marken, vars laddning är okänd.', ut)


def fig_gnista():
    ut = (f'<rect x="250" y="20" width="150" height="200" fill="#f0e6d6" stroke="{INK}" stroke-width="1.8"/>'
          + f'<rect x="260" y="110" width="60" height="14" rx="7" fill="#b0b6bd" stroke="{INK}" stroke-width="1.6"/>'
          + text(325, 70, 'dörr', 13, 'middle', GRA, True)
          + f'<path d="M40 140 L150 128 Q170 126 176 134 L208 124 Q216 122 218 130 Q218 136 210 138 L180 146 '
            f'Q176 160 160 162 L40 170 Z" fill="#f2c9a5" stroke="{INK}" stroke-width="1.6"/>'
          + f'<path d="M220 128 L232 118 L236 128 L248 116 L246 124 L258 118" fill="none" stroke="#f2a20c" stroke-width="3"/>'
          + text(222, 100, 'gnista', 13, 'middle', '#b06e00', True)
          + text(110, 200, f'0,40{NB}µC går över', 14, 'middle', BLA, True))
    return svg(420, 240, 'En hand närmar sig ett dörrhandtag av metall. En gnista hoppar mellan fingret och handtaget, och '
                         'laddningen 0,40 mikrocoulomb går över.', ut)


def fig_elektroskop():
    ut = (f'<rect x="150" y="110" width="120" height="120" rx="8" fill="none" stroke="{INK}" stroke-width="2"/>'
          + linje((210, 64), (210, 150), '#b0882c', 4)
          + f'<circle cx="210" cy="58" r="14" fill="#d8b75a" stroke="{INK}" stroke-width="1.6"/>'
          + f'<path d="M210 150 L186 200" stroke="#d8b75a" stroke-width="5" stroke-linecap="round"/>'
          + f'<path d="M210 150 L234 200" stroke="#d8b75a" stroke-width="5" stroke-linecap="round"/>'
          + linje((232, 46), (372, 18), '#6e7681', 20)
          + text(330, 74, 'negativt laddad', 13, 'middle', INK, True) + text(330, 92, 'stav', 13, 'middle', INK, True)
          + text(120, 190, 'metallblad', 13, 'end', GRA, True) + linje((124, 186), (190, 186), GRA, 1.2))
    return svg(420, 240, 'Ett elektroskop: en metallkula överst, en metallstång och två tunna metallblad i en glaslåda. En '
                         'negativt laddad stav nuddar kulan, och bladen har gått isär.', ut)


def fig_tankbil():
    ut = (f'<rect x="10" y="200" width="400" height="34" fill="#c9ced6"/>' + linje((10, 200), (410, 200), INK, 1.6)
          + f'<rect x="40" y="96" width="220" height="76" rx="30" fill="#e8eef4" stroke="{INK}" stroke-width="2"/>'
          + f'<path d="M264 116 L320 116 L344 140 L344 172 L264 172 Z" fill="#c8372d" stroke="{INK}" stroke-width="2"/>'
          + ''.join(f'<circle cx="{x}" cy="182" r="16" fill="#3a3f45" stroke="{INK}" stroke-width="1.6"/>' for x in (80, 210, 312))
          + text(150, 140, 'bränsle', 14, 'middle', GRA, True)
          + f'<path d="M60 150 Q 30 170 36 200" fill="none" stroke="#2f7d4a" stroke-width="3"/>'
          + f'<rect x="28" y="196" width="16" height="8" fill="#2f7d4a"/>'
          + text(30, 228, 'kabel till marken', 13, 'start', '#2f7d4a', True))
    return svg(420, 240, 'En tankbil med bränsle. En kabel går från tanken ned till marken.', ut)


def hangande(x, y0, vinkel, namn, farg='#f4f4f0'):
    import math
    v = math.radians(vinkel)
    bx, by = x + 90 * math.sin(v), y0 + 90 * math.cos(v)
    return (linje((x, y0), (x + 77 * math.sin(v), y0 + 77 * math.cos(v)), INK, 1.4) + f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="13" fill="{farg}" stroke="{INK}" stroke-width="1.6"/>'
            + text(bx, by + 5, namn, 13, 'middle', INK, True))


def fig_kedja():
    ut = ''
    for i, (a, b, rorelse, t) in enumerate([('A', 'B', 'bort', 'A och B stöter bort varandra'),
                                            ('B', 'C', 'mot', 'B och C dras mot varandra'),
                                            ('C', 'D', 'bort', 'C och D stöter bort varandra')]):
        x0 = 20 + i * 136
        ut += linje((x0, 20), (x0 + 120, 20), INK, 2.4)
        v = 16 if rorelse == 'bort' else -6
        ut += hangande(x0 + 36, 20, -v, a) + hangande(x0 + 84, 20, v, b)
        ut += text(x0 + 60, 150, t.split(' ')[0] + ' och ' + t.split(' ')[2], 13, 'middle', INK, True)
        ut += text(x0 + 60, 168, 'stöter bort' if rorelse == 'bort' else 'dras mot', 13, 'middle', GRA)
        ut += text(x0 + 60, 184, 'varandra', 13, 'middle', GRA)
    return svg(420, 196, 'Tre bilder med hängande kulor. A och B stöter bort varandra. B och C dras mot varandra. C och D '
                         'stöter bort varandra.', ut)


def fig_kam():
    data = [(2, -0.8), (4, -1.6), (6, -2.4), (8, -3.2), (10, -4.0)]

    def extra(X, Y):
        return (f'<rect x="{X(10) - 82:.0f}" y="{Y(0) - 26:.0f}" width="84" height="20" fill="#fff"/>'
                + text(X(10), Y(0) - 10, 'antal drag', 14, 'end')
                + f'<rect x="{X(0) + 5:.0f}" y="{Y(0.5) - 14:.0f}" width="52" height="20" fill="#fff"/>'
                + text(X(0) + 8, Y(0.5) + 2, 'Q (nC)', 14, 'start'))
    g = graf(420, 290, 0, 10, -5, 0.5, [(lambda n: -0.4 * n, ROD)], [(v, str(v) if v % 2 == 0 else '') for v in range(0, 11)],
             [(v, str(v).replace('-', '−')) for v in range(-5, 1)], punkter=[(x, y, True, ROD) for x, y in data],
             xnamn='', ynamn='', marg=(48, 24, 30, 24), extra=extra,
             etikett='Diagram över kammens laddning i nanocoulomb mot antalet drag genom håret. Punkterna ligger på en rät '
                     'linje från origo ned till −4,0 nC vid 10 drag.')
    return morkt(g)


DROPPAR = tabell(['Droppe', 'Uppmätt laddning'],
                 [['A', '3,2·10⁻¹⁹ C'], ['B', '8,0·10⁻¹⁹ C'], ['C', '5,6·10⁻¹⁹ C'], ['D', '9,6·10⁻¹⁹ C']])

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('jonen med nio protoner', LADD,
      '<p>Figuren visar en jon. Kärnan har 9 protoner, och de blå ringarna är elektroner.</p>{FIG}'
      '<p>Vilken laddning har jonen?</p>',
      Num(-E, 'C', 0.016e-19),
      [givet('9 protoner med laddningen \\(+e\\) var och 10 elektroner med laddningen \\(-e\\) var. '
             '\\(e=1{,}602\\cdot10^{-19}\\) C (formelsamlingen). Sökt: jonens laddning \\(Q\\).'),
       S('Räkna laddningarna: \\(Q=(N_p-N_e)\\cdot e\\)', M('Q=(9-10)\\cdot e=-1\\cdot e')),
       S('Sätt in elementarladdningen', M('Q=-1{,}602\\cdot10^{-19}\\ \\text{C}\\approx-1{,}6\\cdot10^{-19}\\ \\text{C}'),
         P('Jonen har en elektron för mycket och är därför negativ.'))],
      'Jonen har laddningen ungefär −1,6·10⁻¹⁹ C.', 'Räkna elektronerna. Är de fler eller färre än protonerna?', 1,
      fig_jon(), formaga=('procedur', 'begrepp')),
    U('plattan med plus- och minustecken', LADD,
      '<p>Varje tecken i figuren står för en elementarladdning på en metallplatta.</p>{FIG}'
      '<p>Hur många elektroner måste plattan få för att bli oladdad?</p>',
      Antal(4),
      [S('Nettoladdning: \\(Q=(N_+-N_-)\\cdot e\\)', P('Det finns 14 plustecken och 10 minustecken.'),
         M('Q=(14-10)\\cdot e=+4e')),
       S('Gör plattan oladdad', P('Plattan har fyra elementarladdningar för mycket positiv laddning. Varje elektron som '
                                  'kommer till plattan tar bort en av dem. Det behövs 4 elektroner.'))],
      'Plattan måste få 4 elektroner.', 'Räkna plustecknen och minustecknen var för sig.', 1,
      fig_platta(), formaga=('procedur', 'begrepp')),
    U('marken under åskmolnet', LED,
      '<p>Undersidan av ett åskmoln är negativt laddad.</p>{FIG}<p>Vilken laddning får marken närmast under molnet?</p>',
      Alt([('Positiv, eftersom elektroner i marken trycks bort från molnet', True,
            'Elektronerna i marken stöts bort av molnets negativa undersida. Kvar närmast molnet blir ett underskott av elektroner.'),
           ('Negativ, eftersom molnet ger marken sina elektroner', False,
            'Molnet rör inte marken. Laddningen i marken förskjuts innan någon blixt slår ned.'),
           ('Ingen, eftersom marken är för stor för att påverkas', False,
            'Marken leder ström, och elektronerna i den påverkas av molnets laddning.'),
           ('Negativ, eftersom lika laddningar dras mot varandra', False, 'Lika laddningar stöter bort varandra.')]),
      [S('Lika laddningar stöter bort varandra', P('Molnets negativa undersida stöter bort elektronerna i marken.')),
       S('Influens', P('Elektronerna flyttar sig bort från platsen under molnet. Där blir det färre elektroner än protoner, '
                       'så marken under molnet blir positivt laddad. Det kallas influens. Mellan molnet och marken kan '
                       'det sedan slå ned en blixt.'))],
      'Marken närmast under molnet blir positivt laddad.', 'Vad händer med elektronerna i marken när en negativ laddning kommer nära?', 1,
      fig_aska(), formaga=('begrepp', 'resonemang')),
    U('gnistan vid dörrhandtaget', LADD,
      '<p>Du har gått över en heltäckningsmatta och tar sedan i ett dörrhandtag. En gnista hoppar, och laddningen 0,40 µC '
      'går över i gnistan.</p>{FIG}<p>Hur många elektroner passerar i gnistan?</p>',
      Num(0.40e-6 / E, None, 0.025e12),
      [givet('\\(Q=0{,}40\\ \\mu\\text{C}=0{,}40\\cdot10^{-6}\\) C, \\(e=1{,}602\\cdot10^{-19}\\) C (formelsamlingen). '
             'Sökt: antalet elektroner \\(N\\).'),
       S(QNE + ' ger \\(N=\\dfrac{Q}{e}\\)',
         M('N=\\dfrac{0{,}40\\cdot10^{-6}\\ \\text{C}}{1{,}602\\cdot10^{-19}\\ \\text{C}}\\approx2{,}5\\cdot10^{12}'))],
      'Ungefär 2,5·10¹² elektroner passerar.', 'Hur stor laddning har en enda elektron?', 1,
      fig_gnista(), formaga=('procedur',)),
    U('bladen i elektroskopet', LED,
      '<p>En negativt laddad stav nuddar kulan på ett elektroskop. Bladen går isär.</p>{FIG}<p>Varför går bladen isär?</p>',
      Alt([('Båda bladen har fått negativ laddning och stöter bort varandra', True,
            'Elektroner har gått från staven genom kulan och stången ned till bladen.'),
           ('Bladen har fått olika laddningar och stöter bort varandra', False, 'Olika laddningar dras mot varandra.'),
           ('Staven stöter bort bladen direkt genom glaset', False,
            'Bladen går isär från varandra. Det beror på laddningen på bladen själva.'),
           ('Bladen blir varma av strömmen och böjer sig', False, 'Strömmen är mycket liten och varar bara ett ögonblick.')]),
      [S('Elektroner flyttas genom metallen', P('Metall leder. När staven nuddar kulan sprids en del av stavens extra '
                                                'elektroner ut över kulan, stången och bladen.')),
       S('Lika laddningar stöter bort varandra', P('Båda bladen blir negativt laddade och stöter bort varandra. Ju mer '
                                                   'laddning, desto längre isär går de.'))],
      'Båda bladen blir negativt laddade, och lika laddningar stöter bort varandra.',
      'Vart tar elektronerna från staven vägen när den nuddar metallkulan?', 1,
      fig_elektroskop(), formaga=('begrepp', 'resonemang')),
    U('tankbilen som jordas', LED,
      '<p>När en tankbil lastar eller lossar bränsle kopplas den först till marken med en kabel.</p>{FIG}'
      '<p>Varför gör man det?</p>',
      Alt([('Laddning som bildas när bränslet strömmar kan ledas bort, så att ingen gnista uppstår', True,
            'Bränslet gnids mot slangar och tank, och laddning skiljs åt. Kabeln låter laddningen jämnas ut med marken.'),
           ('Kabeln håller bilen stilla medan bränslet pumpas', False, 'Kabeln är en elektrisk ledare, inte en förtöjning.'),
           ('Bränslet behöver elektroner från marken för att kunna brinna', False, 'Kabeln ska tvärtom hindra att något '
                                                                                  'antänds.'),
           ('Kabeln mäter hur mycket bränsle som finns kvar', False, 'Kabeln går till marken och leder laddning.')]),
      [S('Laddning skiljs åt vid gnidning', P('När bränslet strömmar genom slangar och in i tanken gnids det mot ytorna, och '
                                              'elektroner flyttas. Tanken kan då bli laddad.')),
       S('Laddningsutjämning via marken', P('Marken är en stor ledare. Genom kabeln kan laddningen jämnas ut hela tiden, så '
                                            'att det aldrig blir så stor laddning att en gnista hoppar och tänder '
                                            'bränsleångorna.'))],
      'Kabeln leder bort laddning, så att ingen gnista uppstår och tänder bränslet.',
      'Vad kan hända när något gnids? Vad kan en gnista ställa till med här?', 1,
      fig_tankbil(), formaga=('begrepp', 'resonemang')),
    U('oljedropparna i tabellen', LADD,
      '<p>Nora mäter laddningen på fyra små oljedroppar.</p>' + DROPPAR
      + '<p>Ett av mätvärdena måste vara fel. Vilket?</p>',
      Alt([('Droppe A', False, '\\(3{,}2\\cdot10^{-19}/1{,}60\\cdot10^{-19}=2\\). Droppen saknar två elektroner.'),
           ('Droppe B', False, '\\(8{,}0\\cdot10^{-19}/1{,}60\\cdot10^{-19}=5\\). Det är fem elementarladdningar.'),
           ('Droppe C', True, '\\(5{,}6\\cdot10^{-19}/1{,}60\\cdot10^{-19}=3{,}5\\). En halv elektron finns inte.'),
           ('Droppe D', False, '\\(9{,}6\\cdot10^{-19}/1{,}60\\cdot10^{-19}=6\\). Det är sex elementarladdningar.')]),
      [S(QNE + ' där \\(N\\) är ett heltal', P('All laddning består av hela elementarladdningar. Kvoten \\(Q/e\\) måste '
                                               'därför vara ett heltal.')),
       S('Dela varje mätvärde med \\(e\\)', M('A:\\ 2\\qquad B:\\ 5'), M('C:\\ 3{,}5\\qquad D:\\ 6')),
       S('Slutsats', P('Bara droppe C ger inte ett heltal. Det mätvärdet måste vara fel.'))],
      'Mätvärdet för droppe C måste vara fel.', 'Hur många elementarladdningar motsvarar varje mätvärde?', 2,
      None, formaga=('begrepp', 'resonemang')),
    U('fyra hängande kulor', LADD,
      '<p>Fyra små kulor hänger i trådar. Kula A är negativt laddad. Figuren visar vad som händer när kulorna förs nära '
      'varandra två och två.</p>{FIG}<p>Vilken laddning har kula D?</p>',
      Alt([('Positiv', True, 'B är negativ som A. C stöter bort D och är alltså laddad, och den dras mot B. Då är C '
                             'positiv, och D också.'),
           ('Negativ', False, 'D har samma tecken som C. C dras mot den negativa kulan B och är laddad, alltså positiv.'),
           ('Oladdad', False, 'D stöter bort C. Bara laddade föremål stöter bort varandra.'),
           ('Det går inte att avgöra', False, 'Bortstötningarna visar att C och D är laddade, och dragningen mellan B och C '
                                             'avgör tecknet.')]),
      [S('Lika laddningar stöter bort varandra', P('A och B stöter bort varandra, så B är negativ som A.')),
       S('Bortstötning visar att båda är laddade', P('C och D stöter bort varandra. Därför är C laddad. En oladdad kula '
                                                     'kan dras mot en laddad, men aldrig stöta bort den.')),
       S('Olika laddningar dras mot varandra', P('C är laddad och dras mot den negativa kulan B, så C är positiv. D har '
                                                 'samma tecken som C och är också positiv.'))],
      'Kula D är positivt laddad.', 'Vilka par stöter bort varandra? Vad säger det om laddningarnas tecken?', 2,
      fig_kedja(), formaga=('resonemang', 'begrepp')),
    U('kammen som dras genom håret', LADD,
      '<p>Liam drar en kam genom håret flera gånger och mäter kammens laddning efter varannan gång.</p>{FIG}'
      '<p>Hur många elektroner får kammen vid varje drag?</p>',
      Num(0.40e-9 / E, None, 0.025e9),
      [givet('Efter 10 drag är laddningen \\(-4{,}0\\) nC. \\(e=1{,}602\\cdot10^{-19}\\) C (formelsamlingen). '
             'Sökt: antal elektroner per drag.'),
       S('Laddning per drag ur linjens lutning', P('Punkterna ligger på en rät linje genom origo, så kammen får lika '
                                                   'mycket laddning vid varje drag.'),
         M('\\dfrac{-4{,}0\\ \\text{nC}}{10}=-0{,}40\\ \\text{nC}=-0{,}40\\cdot10^{-9}\\ \\text{C}')),
       S(QNE + ' ger \\(N=\\dfrac{Q}{e}\\)',
         M('N=\\dfrac{0{,}40\\cdot10^{-9}\\ \\text{C}}{1{,}602\\cdot10^{-19}\\ \\text{C}}\\approx2{,}5\\cdot10^{9}'))],
      'Kammen får ungefär 2,5·10⁹ elektroner vid varje drag.', 'Hur mycket ändras laddningen vid ett enda drag?', 2,
      fig_kam(), formaga=('procedur', 'modellering')),
    U('andelen extra elektroner i en kula', LADD,
      '<p>En liten kopparkula innehåller ungefär 2,7·10²³ elektroner när den är oladdad. Kulan laddas till −8,0 nC.</p>'
      '<p>Hur stor andel av elektronerna i den laddade kulan är extra elektroner?</p>',
      Num(8.0e-9 / E / 2.7e23, None, 0.02e-13),
      [givet('\\(Q=-8{,}0\\) nC, 2,7·10²³ elektroner i den oladdade kulan, \\(e=1{,}602\\cdot10^{-19}\\) C '
             '(formelsamlingen). Sökt: andelen extra elektroner.'),
       S(QNE + ' ger antalet extra elektroner',
         M('N=\\dfrac{8{,}0\\cdot10^{-9}\\ \\text{C}}{1{,}602\\cdot10^{-19}\\ \\text{C}}\\approx5{,}0\\cdot10^{10}')),
       S('Andel: \\(\\dfrac{\\text{delen}}{\\text{det hela}}\\)',
         M('\\dfrac{5{,}0\\cdot10^{10}}{2{,}7\\cdot10^{23}}\\approx1{,}8\\cdot10^{-13}'),
         P('De extra elektronerna är ytterst få jämfört med alla elektroner i kulan. Ändå räcker de för att ge en tydlig '
           'elektrisk kraft.'))],
      'Andelen extra elektroner är ungefär 1,8·10⁻¹³.', 'Räkna först ut hur många extra elektroner kulan har fått.', 2,
      None, formaga=('procedur', 'problemlösning'), kg='Svara med ett tal i grundpotensform, till exempel 3,0·10^-12.'),
]
