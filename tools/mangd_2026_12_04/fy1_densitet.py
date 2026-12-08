"""Fy1, Densitet (densitet). Elva uppgifter, nio på träningsnivå 1 och två på nivå 2 (2026-12-08).

Området hade 15 kort på nivå 1, och många av dem var samma mening med nya tal (”En vätska har densiteten … Hur stor
massa har …”). Här finns nya sammanhang och representationer: en guldtacka, en isbit, vätskor i skikt (flerval),
två material i ett diagram (flerval), en mättabell för diskmedel, en sockerbit, ett fartyg av stål (flerval), en
hammare av järn och trä, ett betongblock, vattnet i ett akvarium och luften i en varmluftsballong (flerval).
Vattnets densitet står bara i kgInstruktion.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy1_fjadrar import morkt, tabell
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 2, None, 'densitet'
VARDESIFFROR = 2
MVD = 'Massa, volym och densitet'
GEO = 'Densitet med geometri'
SAMM = 'Sammansatta och ihåliga föremål'
FLYT = 'Densitet, flytförmåga och modeller'
DIAG = 'Densitet ur diagram och mätdata'
GRA = '#4a5b6a'
RHO = 'Densitet: \\(\\rho=\\dfrac{m}{V}\\)'
NB = '\u00a0'


def lada(x, y, b, h, dj, fram, topp, sida):
    """Rätblock i snedbild: framsida b × h med övre vänstra hörnet i (x, y), djupet dj snett uppåt höger."""
    dx, dy = dj * 0.7, -dj * 0.5
    return (f'<polygon points="{x},{y} {x + b},{y} {x + b},{y + h} {x},{y + h}" fill="{fram}" stroke="{INK}" stroke-width="1.6"/>'
            f'<polygon points="{x},{y} {x + dx},{y + dy} {x + b + dx},{y + dy} {x + b},{y}" fill="{topp}" stroke="{INK}" stroke-width="1.6"/>'
            f'<polygon points="{x + b},{y} {x + b + dx},{y + dy} {x + b + dx},{y + h + dy} {x + b},{y + h}" fill="{sida}" stroke="{INK}" stroke-width="1.6"/>')


# ------------------------------------------------------------------ figurer
def fig_tacka():
    inre = ('<polygon points="110,150 330,150 300,90 140,90" fill="#e2b84a" stroke="#8a6a12" stroke-width="1.8"/>'
            '<polygon points="140,90 300,90 320,70 160,70" fill="#f0d27a" stroke="#8a6a12" stroke-width="1.8"/>'
            '<polygon points="300,90 320,70 350,130 330,150" fill="#c99d2e" stroke="#8a6a12" stroke-width="1.8"/>'
            + text(220, 126, 'GULD', 15, fill='#6b500c', bold=True)
            + text(160, 185, f'm = 1,0{NB}kg', 14, fill=BLA, bold=True) + text(290, 185, f'V = 52{NB}cm³', 14, fill=BLA, bold=True))
    return svg(440, 205, 'En guldtacka med massan 1,0 kilogram och volymen 52 kubikcentimeter.', inre)


def fig_isbit():
    inre = (lada(150, 70, 90, 90, 60, '#dcefff', '#eef8ff', '#c4e2fa')
            + '<path d="M162 84 L182 84" stroke="#fff" stroke-width="4"/>'
            + text(150, 195, f'm = 18,4{NB}g', 14, fill=BLA, bold=True) + text(280, 195, f'V = 20{NB}cm³', 14, fill=BLA, bold=True))
    return svg(420, 215, 'En isbit med massan 18,4 gram och volymen 20 kubikcentimeter.', inre)


def fig_skikt():
    x0, x1 = 150, 270
    lager = (('A', 60, 115, '#f3e08a'), ('B', 115, 170, '#bfe0f5'), ('C', 170, 225, '#c98b3c'))
    ut = ''
    for n, a, b, farg in lager:
        ut += f'<rect x="{x0}" y="{a}" width="{x1 - x0}" height="{b - a}" fill="{farg}"/>'
        ut += linje((x1 + 6, (a + b) / 2), (x1 + 30, (a + b) / 2), GRA, 1.2) + text(x1 + 36, (a + b) / 2 + 5, f'vätskan {n}', 14, 'start', INK, True)
    ut += (linje((x0, 30), (x0, 225), INK, 2.4) + linje((x1, 30), (x1, 225), INK, 2.4) + linje((x0, 225), (x1, 225), INK, 2.4))
    return svg(440, 250, 'Ett glas med tre vätskor som har lagt sig i skikt: vätskan A överst, vätskan B i mitten och vätskan C längst ned.', ut)


def fig_tva():
    def extra(X, Y):
        return (text(X(10.6), Y(0) + 38, 'V (cm³)', 14, 'end') + text(X(0) + 8, Y(90) - 10, 'm (g)', 14, 'start')
                + text(X(10) + 6, Y(80) + 22, 'A', 15, 'start', ROD, True) + text(X(10) + 6, Y(30) - 6, 'B', 15, 'start', BLA, True))
    return morkt(graf(420, 290, 0, 10.6, 0, 90, [(lambda v: 8 * v if v <= 10 else None, ROD), (lambda v: 3 * v if v <= 10 else None, BLA)],
                      [(v, str(v)) for v in (2, 4, 6, 8, 10)], [(v, str(v)) for v in (20, 40, 60, 80)],
                      xnamn='', ynamn='', marg=(48, 34, 40, 50), extra=extra,
                      etikett='Massan m i gram som funktion av volymen V i kubikcentimeter för två material A och B. Båda graferna är räta linjer '
                              'genom origo. Linjen A är brantare än linjen B.'))


def fig_socker():
    inre = (lada(140, 90, 160, 60, 70, '#ffffff', '#f6f6f6', '#e8e8e8')
            + text(220, 172, f'2,0{NB}cm', 14, fill=GRA, bold=True)
            + text(130, 125, f'1,0{NB}cm', 14, 'end', GRA, True)
            + text(358, 136, f'1,5{NB}cm', 14, 'start', GRA, True)
            + text(220, 210, f'm = 4,8{NB}g', 14, fill=BLA, bold=True))
    return svg(440, 225, 'En sockerbit formad som ett rätblock. Den är 2,0 centimeter lång, 1,5 centimeter djup och 1,0 centimeter hög. '
               'Massan är 4,8 gram.', inre)


def fig_fartyg():
    vatten = '<rect x="20" y="130" width="400" height="80" fill="#cfe6f7"/>' + linje((20, 130), (420, 130), BLA, 2)
    skrov = ('<path d="M70 95 L370 95 L340 165 L100 165 Z" fill="#8d99a6" stroke="' + INK + '" stroke-width="2"/>'
             '<path d="M86 103 L354 103 L330 157 L110 157 Z" fill="#fff" stroke="' + INK + '" stroke-width="1"/>')
    inre = (vatten + skrov + text(220, 122, 'luft', 15, fill=GRA, bold=True) + text(395, 120, 'stål', 14, 'end', INK, True)
            + linje((360, 112), (350, 125), INK, 1.2) + text(400, 190, 'vatten', 14, 'end', BLA, True))
    return svg(440, 215, 'Ett fartyg av stål i genomskärning. Skrovet är tunt och fyllt med luft inuti. Fartyget flyter med en del av skrovet under vattenytan.', inre)


def fig_hammare():
    inre = ('<rect x="60" y="92" width="300" height="20" rx="6" fill="#c99a5b" stroke="' + INK + '" stroke-width="1.6"/>'
            '<rect x="330" y="50" width="56" height="104" rx="4" fill="#7d8b97" stroke="' + INK + '" stroke-width="1.8"/>'
            + text(358, 36, 'järn', 14, fill=INK, bold=True)
            + text(358, 176, f'600{NB}g', 13, fill=BLA, bold=True) + text(358, 194, f'76{NB}cm³', 13, fill=BLA, bold=True)
            + text(190, 80, 'trä', 14, fill=INK, bold=True)
            + text(190, 136, f'150{NB}g', 13, fill=BLA, bold=True) + text(190, 154, f'250{NB}cm³', 13, fill=BLA, bold=True))
    return svg(420, 210, 'En hammare med ett huvud av järn och ett skaft av trä. Huvudet har massan 600 gram och volymen 76 kubikcentimeter. '
               'Skaftet har massan 150 gram och volymen 250 kubikcentimeter.', inre)


def fig_betong():
    inre = (f'<rect x="20" y="170" width="400" height="12" fill="#b8b8b0"/>' + linje((20, 170), (420, 170), INK, 1.6)
            + lada(140, 90, 150, 80, 60, '#c9c9c2', '#dcdcd6', '#b0b0a8')
            + text(150, 205, f'm = 1,2{NB}ton', 14, fill=BLA, bold=True) + text(290, 205, f'V = 0,50{NB}m³', 14, fill=BLA, bold=True))
    return svg(440, 220, 'Ett betongblock på en gata. Massan är 1,2 ton och volymen 0,50 kubikmeter.', inre)


def fig_akvarium():
    inre = ('<rect x="110" y="95" width="220" height="95" fill="#cfe6f7"/>'
            + linje((110, 95), (330, 95), BLA, 1.6)
            + '<rect x="110" y="70" width="220" height="120" fill="none" stroke="' + INK + '" stroke-width="2.4"/>'
            + '<path d="M170 140 q 14 -12 28 0 q -14 12 -28 0 Z M198 140 l 10 -7 l 0 14 Z" fill="' + ROD + '"/>'
            + '<path d="M260 190 q -6 -30 4 -60 M275 190 q 8 -26 -2 -50" fill="none" stroke="#2f7d4a" stroke-width="2.4"/>'
            + text(220, 220, f'60{NB}liter vatten', 14, fill=BLA, bold=True))
    return svg(440, 235, 'Ett akvarium som innehåller 60 liter vatten, med en fisk och några växter.', inre)


def fig_ballong():
    inre = ('<path d="M220 30 C 300 30, 320 110, 270 160 L 240 185 L 200 185 L 170 160 C 120 110, 140 30, 220 30 Z" '
            'fill="#f3c06b" stroke="' + INK + '" stroke-width="2"/>'
            + linje((205, 185), (205, 215), INK, 1.4) + linje((235, 185), (235, 215), INK, 1.4)
            + '<rect x="200" y="215" width="40" height="26" fill="#a0784a" stroke="' + INK + '" stroke-width="1.6"/>'
            + '<path d="M220 205 q -8 -10 0 -22 q 8 12 0 22 Z" fill="' + ROD + '"/>'
            + text(220, 110, 'varm luft', 15, fill=INK, bold=True) + text(330, 200, 'brännare', 13, 'start', GRA, True)
            + linje((326, 196), (232, 198), GRA, 1.2))
    return svg(440, 255, 'En varmluftsballong. En brännare under öppningen värmer upp luften inne i ballongen.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('densiteten hos en guldtacka', MVD,
      f'<p>En guldtacka har massan 1,0{NB}kg och volymen 52{NB}cm³.</p>{{FIG}}<p>Hur stor är guldets densitet?</p>',
      Num(1000 / 52, 'g/cm³', 1e-6),
      [givet(f'\\(m=1{{,}}0\\ \\text{{kg}}=1000\\) g, \\(V=52\\ \\text{{cm}}^3\\). Sökt: densiteten \\(\\rho\\).'),
       S(RHO, P('Massan skrivs i gram, så att densiteten blir i g/cm³.'),
         M('\\rho=\\dfrac{1000\\ \\text{g}}{52\\ \\text{cm}^3}\\approx19\\ \\text{g/cm}^3'))],
      'Guldets densitet är ungefär 19 g/cm³.', 'Skriv massan i gram och dela med volymen.', 1,
      fig_tacka(), formaga=('procedur',)),
    U('densiteten hos en isbit', MVD,
      f'<p>En isbit har massan 18,4{NB}g och volymen 20{NB}cm³.</p>{{FIG}}<p>Hur stor är isens densitet?</p>',
      Num(0.92, 'g/cm³', 1e-6),
      [givet('\\(m=18{,}4\\) g, \\(V=20\\ \\text{cm}^3\\). Sökt: densiteten \\(\\rho\\).'),
       S(RHO, M('\\rho=\\dfrac{18{,}4\\ \\text{g}}{20\\ \\text{cm}^3}=0{,}92\\ \\text{g/cm}^3'),
         P('Isen har lägre densitet än vatten. Därför flyter isbitar.'))],
      'Isens densitet är 0,92 g/cm³.', 'Densiteten är massan delad med volymen.', 1,
      fig_isbit(), formaga=('procedur',)),
    U('vätskor som lagt sig i skikt', FLYT,
      '<p>Tre vätskor som inte blandas med varandra har hällts i ett glas. De har lagt sig i skikt.</p>{FIG}'
      '<p>Vilken av vätskorna har störst densitet?</p>',
      Alt([('Vätskan A, som ligger överst', False, 'En vätska med liten densitet lägger sig ovanpå en vätska med större densitet.'),
           ('Vätskan B, som ligger i mitten', False, 'B ligger ovanpå C. Då har C större densitet än B.'),
           ('Vätskan C, som ligger längst ned', True, 'Den vätska som har störst densitet sjunker till botten.'),
           ('Alla tre har samma densitet', False, 'Vätskor med samma densitet skulle inte lägga sig i skikt i en bestämd ordning.')]),
      [S('Densiteten avgör ordningen: \\(\\rho=\\dfrac{m}{V}\\)',
         P('Lika stora volymer av vätskorna har olika massa. Den vätska som har störst massa per volym sjunker längst ned.')),
       S('Läs av glaset', P('Vätskan C ligger längst ned och har därför störst densitet. Vätskan A överst har minst densitet.'))],
      'Vätskan C har störst densitet.', 'Vilken vätska sjunker till botten?', 1,
      fig_skikt(), formaga=('begrepp',)),
    U('två material i samma diagram', DIAG,
      '<p>Diagrammet visar massan som funktion av volymen för två material A och B.</p>{FIG}<p>Vilket material har störst densitet?</p>',
      Alt([('Material B', False, 'Vid samma volym har B mindre massa än A.'),
           ('Material A', True, 'Linjen A är brantast. Vid samma volym har A störst massa.'),
           ('Båda har samma densitet', False, 'Linjerna har olika lutning, så kvoten m/V är olika.'),
           ('Det går inte att avgöra utan fler mätvärden', False, 'Diagrammet räcker. Jämför massorna vid samma volym.')]),
      [S(RHO, P('Densiteten är massan per volym, alltså linjens lutning i ett diagram med \\(m\\) mot \\(V\\).')),
       S('Jämför vid samma volym', P('Vid \\(V=10\\ \\text{cm}^3\\) har A massan 80 g och B massan 30 g. '
                                       'Material A har densiteten 8,0 g/cm³ och material B 3,0 g/cm³.'))],
      'Material A har störst densitet.', 'Vilket material har störst massa vid samma volym?', 1,
      fig_tva(), formaga=('begrepp',)),
    U('densiteten hos diskmedel ur en tabell', DIAG,
      '<p>Noah häller olika mängder diskmedel i ett mätglas och väger diskmedlet varje gång. Glasets massa är inte medräknad.</p>'
      + tabell(['Volym (cm³)', 'Massa (g)'], [['50', '52'], ['100', '104'], ['150', '156']])
      + '<p>Hur stor är diskmedlets densitet?</p>',
      Num(1.04, 'g/cm³', 1e-6),
      [givet('Till exempel \\(V=100\\ \\text{cm}^3\\) och \\(m=104\\) g. Sökt: densiteten \\(\\rho\\).'),
       S(RHO, P('Alla rader ger samma kvot. Välj en rad.'),
         M('\\rho=\\dfrac{104\\ \\text{g}}{100\\ \\text{cm}^3}=1{,}04\\ \\text{g/cm}^3'))],
      'Diskmedlets densitet är 1,04 g/cm³.', 'Välj en rad i tabellen och dela massan med volymen.', 1,
      formaga=('procedur',)),
    U('densiteten hos en sockerbit', GEO,
      f'<p>En sockerbit är 2,0{NB}cm lång, 1,5{NB}cm bred och 1,0{NB}cm hög. Den har massan 4,8{NB}g.</p>{{FIG}}'
      '<p>Hur stor är sockerbitens densitet?</p>',
      Num(1.6, 'g/cm³', 1e-6),
      [givet('Måtten 2,0 cm, 1,5 cm och 1,0 cm, \\(m=4{,}8\\) g. Sökt: densiteten \\(\\rho\\).'),
       S('Rätblockets volym: \\(V=l\\cdot b\\cdot h\\)', M('V=2{,}0\\ \\text{cm}\\cdot1{,}5\\ \\text{cm}\\cdot1{,}0\\ \\text{cm}=3{,}0\\ \\text{cm}^3')),
       S(RHO, M('\\rho=\\dfrac{4{,}8\\ \\text{g}}{3{,}0\\ \\text{cm}^3}=1{,}6\\ \\text{g/cm}^3'))],
      'Sockerbitens densitet är 1,6 g/cm³.', 'Räkna först ut volymen av rätblocket.', 2,
      fig_socker(), formaga=('procedur',)),
    U('fartyget av stål som flyter', SAMM,
      '<p>En kula av massivt stål sjunker i vatten. Ett stort fartyg av stål flyter.</p>{FIG}<p>Varför flyter fartyget?</p>',
      Alt([('Fartyget är så stort att vattnet inte orkar dra ned det', False, 'Storleken i sig avgör inte. En stor massiv stålkloss sjunker också.'),
           ('Stålet i fartyget har lägre densitet än stålet i kulan', False, 'Det är samma material, så stålet har samma densitet.'),
           ('Fartyget är fyllt med luft, så hela fartyget har lägre densitet än vatten', True,
            'Fartygets massa delas med hela volymen, även luften inuti. Medeldensiteten blir lägre än vattnets.'),
           ('Vatten har högre densitet än stål', False, 'Stål har mycket högre densitet än vatten. Därför sjunker kulan.')]),
      [S('Medeldensitet: \\(\\rho=\\dfrac{m_\\text{totalt}}{V_\\text{totalt}}\\)',
         P('För ett ihåligt föremål räknas hela volymen, även luften inuti.')),
       S('Jämför kulan och fartyget', P('Kulan är massiv och har stålets densitet, som är mycket högre än vattnets. Fartyget är tunt stål runt en stor volym luft. '
                                          'Dess medeldensitet är lägre än vattnets, och därför flyter det.'))],
      'Fartyget flyter eftersom det är fyllt med luft. Hela fartyget har lägre densitet än vatten.', 'Tänk på hela fartygets volym, inte bara stålets.', 1,
      fig_fartyg(), formaga=('begrepp', 'resonemang')),
    U('medeldensiteten hos en hammare', SAMM,
      f'<p>En hammare har ett huvud av järn och ett skaft av trä. Huvudet har massan 600{NB}g och volymen 76{NB}cm³. '
      f'Skaftet har massan 150{NB}g och volymen 250{NB}cm³.</p>{{FIG}}<p>Hur stor är hammarens medeldensitet?</p>',
      Num(750 / 326, 'g/cm³', 1e-6),
      [givet('Huvudet: 600 g och \\(76\\ \\text{cm}^3\\). Skaftet: 150 g och \\(250\\ \\text{cm}^3\\). Sökt: medeldensiteten \\(\\rho\\).'),
       S('Lägg ihop massorna och volymerna', M('m=600\\ \\text{g}+150\\ \\text{g}=750\\ \\text{g}'),
         M('V=76\\ \\text{cm}^3+250\\ \\text{cm}^3=326\\ \\text{cm}^3')),
       S('Medeldensitet: \\(\\rho=\\dfrac{m_\\text{totalt}}{V_\\text{totalt}}\\)',
         M('\\rho=\\dfrac{750\\ \\text{g}}{326\\ \\text{cm}^3}\\approx2{,}3\\ \\text{g/cm}^3'))],
      'Hammarens medeldensitet är ungefär 2,3 g/cm³.', 'Räkna ut hela hammarens massa och hela dess volym.', 2,
      fig_hammare(), formaga=('procedur',)),
    U('densiteten hos ett betongblock', MVD,
      f'<p>Ett betongblock har ställts ut för att stänga av en gata. Blocket har massan 1,2{NB}ton och volymen 0,50{NB}m³.</p>{{FIG}}'
      '<p>Hur stor är betongens densitet?</p>',
      Num(2400, 'kg/m³', 1e-6),
      [givet('\\(m=1{,}2\\ \\text{ton}=1200\\) kg, \\(V=0{,}50\\ \\text{m}^3\\). Sökt: densiteten \\(\\rho\\).'),
       S(RHO, M('\\rho=\\dfrac{1200\\ \\text{kg}}{0{,}50\\ \\text{m}^3}=2400\\ \\text{kg/m}^3'))],
      'Betongens densitet är 2400 kg/m³.', 'Ett ton är 1000 kg.', 1,
      fig_betong(), formaga=('procedur',)),
    U('massan av vattnet i ett akvarium', MVD,
      f'<p>Ett akvarium innehåller 60{NB}liter vatten.</p>{{FIG}}<p>Hur stor massa har vattnet?</p>',
      Num(60, 'kg', 1e-6),
      [givet('\\(V=60\\ \\text{liter}=60\\ \\text{dm}^3=0{,}060\\ \\text{m}^3\\). Vattnets densitet är \\(1000\\ \\text{kg/m}^3\\). '
             'Sökt: massan \\(m\\).'),
       S(RHO + ' ger \\(m=\\rho V\\)', M('m=1000\\ \\text{kg/m}^3\\cdot0{,}060\\ \\text{m}^3=60\\ \\text{kg}'),
         P('Varje liter vatten har massan 1 kg.'))],
      'Vattnet har massan 60 kg.', 'Hur stor massa har en liter vatten?', 1,
      fig_akvarium(), formaga=('procedur',), kg='Vattnets densitet är 1,00 g/cm³ (1000 kg/m³).'),
    U('luften i en varmluftsballong', FLYT,
      '<p>En brännare värmer upp luften i en varmluftsballong. Luften utvidgar sig, och en del av den strömmar ut genom öppningen.</p>{FIG}'
      '<p>Vad händer med densiteten hos luften i ballongen när den värms upp?</p>',
      Alt([('Densiteten ökar', False, 'Uppvärmd luft tar större plats. Samma massa i större volym ger lägre densitet.'),
           ('Densiteten minskar', True, 'Luften utvidgar sig, så varje kubikmeter innehåller mindre massa.'),
           ('Densiteten är oförändrad', False, 'Volymen per kilogram luft ökar när luften värms upp, så densiteten ändras.'),
           ('Densiteten blir noll', False, 'Ballongen innehåller fortfarande luft som har massa. Densiteten minskar men blir inte noll.')]),
      [S(RHO, P('Varm luft tar större plats än kall luft. Ett kilogram luft får större volym när den värms upp.')),
       S('Mindre massa per volym', P('Med större volym för samma massa blir kvoten \\(m/V\\) mindre. Den varma luften i ballongen har lägre densitet '
                                       'än den kalla luften runt omkring, och därför stiger ballongen.'))],
      'Densiteten hos luften i ballongen minskar.', 'Vad händer med volymen när luft värms upp?', 1,
      fig_ballong(), formaga=('begrepp',)),
]
