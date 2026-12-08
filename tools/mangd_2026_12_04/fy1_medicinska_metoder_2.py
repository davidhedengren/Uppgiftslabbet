"""Fy1, Strålning i medicin (medicinska_metoder), andra omgången. Tio uppgifter, sju på nivå 1 och tre på nivå 2
(2026-12-08).

Läraren vill inte ha nivå 3 i området. Området hade 42 kort på nivå 1–2, de flesta om halveringstid, dos och bilder.
Här finns strålbehandling inifrån med jodkorn, sterilisering av sprutor, behandlingen uppdelad på många tillfällen,
röntgenröret (figur), jod till sköldkörteln, masken som håller huvudet stilla, råd efter jodbehandling, en koboltkälla
som blir svagare, molybdengeneratorn till teknetium och dosen i en sköldkörtel.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'medicinska_metoder'
VARDESIFFROR = 2
FAM = 'Strålning i medicin'
GRA = '#4a5b6a'
LILA = '#7b3fa0'
EV = 1.602e-19


def pil(p, q, farg=INK, w=2.2, spets=9):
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
def fig_rontgenror():
    ut = (f'<rect x="40" y="40" width="300" height="100" rx="46" fill="#f4f7fa" stroke="{GRA}" stroke-width="1.8"/>'
          # katod med glödtråd
          + f'<rect x="62" y="72" width="22" height="36" rx="3" fill="{GRA}"/>'
          + f'<path d="M84 80 l8 5 l-8 5 l8 5 l-8 5" fill="none" stroke="{ROD}" stroke-width="2"/>'
          # anod, snett avskuren
          + f'<path d="M318 62 L318 118 L270 118 L292 62 Z" fill="#b87333" stroke="{INK}" stroke-width="1.4"/>')
    for y in (80, 90, 100):
        ut += pil((104, y), (276, y), BLA, 1.8, 8)
    ut += text(190, 72, 'elektroner', 13, 'middle', BLA, True)
    # röntgenstrålning nedåt från anoden
    ut += (f'<path d="M286 122 q6 8 0 16 q-6 8 0 16 q6 8 0 16" fill="none" stroke="{LILA}" stroke-width="2.2"/>'
           + f'<path d="M280 172 L292 172 L286 184 Z" fill="{LILA}"/>'
           + text(300, 182, 'röntgenstrålning', 13, 'start', LILA, True))
    ut += text(73, 160, 'katod (−)', 13, 'middle', INK, True) + text(300, 32, 'anod (+)', 13, 'middle', INK, True)
    return svg(440, 200, 'Ett röntgenrör: elektroner lämnar en uppvärmd katod till vänster, accelereras åt höger och träffar '
                         'en anod av volfram. Från anoden går röntgenstrålning ut nedåt.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    e_sk = 2.0e9 * 0.19e6 * EV
    dos_sk = e_sk / 0.020
    return [
    U('strålbehandling med jodkorn i prostatan', FAM,
      '<p>Vid en behandling av prostatacancer placeras ett sextiotal små korn med radioaktivt jod-125 direkt i prostatan. '
      'Kornen sitter kvar och strålar under flera månader.</p><p>Vad är fördelen med att placera strålkällan inne i '
      'tumören?</p>',
      Alt([('Tumören får en hög dos, medan frisk vävnad längre bort får mycket mindre', True,
            'Strålningen avtar snabbt med avståndet från kornen.'),
           ('Kornen gör tumören mindre radioaktiv', False, 'Tumören blir inte radioaktiv. Det är kornen som strålar.'),
           ('Strålningen från kornen är inte joniserande', False, 'Behandlingen fungerar just för att strålningen joniserar och skadar cellerna.'),
           ('Kornen kyler tumören så att den slutar växa', False, 'Kornen verkar genom strålningen, inte genom temperaturen.')]),
      [S('Strålning skadar celler', P('Joniserande strålning skadar arvsmassan i cellerna. Det vill man ska hända i tumören '
         'men inte i den friska vävnaden runt om.')),
       S('Källan i tumören', P('Strålningen från kornen har kort räckvidd och avtar snabbt med avståndet. Tumören får en '
         'hög dos, medan till exempel urinblåsan och tarmen får mycket mindre.'))],
      'Tumören får en hög dos, medan den friska vävnaden runt om får mycket mindre.',
      'Hur ändras dosen när man kommer längre bort från kornen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('sterilisering av sprutor', FAM,
      '<p>Engångssprutor steriliseras med gammastrålning efter att de har packats i plastförpackningar.</p>'
      '<p>Varför fungerar det, och varför är sprutorna ofarliga att använda efteråt?</p>',
      Alt([('Gammastrålningen går igenom förpackningen och dödar bakterierna, och sprutorna blir inte radioaktiva', True,
            'Gammastrålning har lång räckvidd och skadar bakteriernas arvsmassa.'),
           ('Gammastrålningen värmer sprutorna så mycket att bakterierna dör', False,
            'Uppvärmningen är mycket liten. Det är joniseringen som dödar bakterierna.'),
           ('Sprutorna blir radioaktiva en kort stund och strålar sedan ut bakterierna', False,
            'Föremål som bestrålas med gammastrålning blir inte radioaktiva.'),
           ('Gammastrålningen stoppas av plasten, och plasten blir giftig för bakterier', False,
            'Gammastrålning går lätt igenom en tunn plastförpackning.')]),
      [S('Gammastrålning går igenom förpackningen', P('Plastförpackningen stoppar nästan ingen gammastrålning, så '
         'sprutorna kan steriliseras när de redan är förslutna.')),
       S('Bakterierna dör, sprutorna blir inte radioaktiva', P('Strålningen joniserar och skadar bakteriernas arvsmassa. '
         'Den gör inte atomkärnorna i plasten instabila, så sprutorna strålar inte efteråt.'))],
      'Gammastrålningen går igenom förpackningen och dödar bakterierna, och sprutorna blir inte radioaktiva.',
      'Vad gör joniserande strålning med en levande cell?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('behandlingen delas upp på många tillfällen', FAM,
      '<p>En patient ska få dosen 60 Gy i en tumör. I stället för en enda stor behandling får hon 2 Gy om dagen i sex '
      'veckor.</p><p>Varför delar man upp behandlingen?</p>',
      Alt([('Frisk vävnad hinner reparera sina skador mellan behandlingarna, men tumörcellerna klarar det sämre', True,
            'Därför kan tumören få en hög total dos utan att den friska vävnaden skadas lika mycket.'),
           ('Strålkällan räcker bara till 2 Gy om dagen', False, 'Maskinen kan ge mycket större doser. Uppdelningen är ett medicinskt val.'),
           ('Den totala dosen blir mindre om den delas upp', False, 'Den totala dosen är fortfarande 60 Gy.'),
           ('Tumören blir radioaktiv om den får hela dosen på en gång', False, 'Tumören blir inte radioaktiv av strålbehandlingen.')]),
      [S('Strålningen träffar också frisk vävnad', P('Strålen går genom frisk vävnad på väg till tumören, och den vävnaden '
         'skadas också.')),
       S('Tid att reparera', P('Friska celler är bättre än tumörceller på att reparera strålskador. Med ett dygn mellan '
         'behandlingarna hinner den friska vävnaden återhämta sig, medan skadorna i tumören byggs på.'))],
      'Frisk vävnad hinner reparera sig mellan behandlingarna, men tumören klarar det sämre.',
      'Vad händer med frisk vävnad mellan två behandlingar?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('röntgenröret', FAM,
      '<p>Figuren visar ett röntgenrör. Elektroner accelereras från katoden och träffar anoden med stor fart.</p>{FIG}'
      '<p>Hur bildas röntgenstrålningen?</p>',
      Alt([('Elektronerna bromsas in i anoden, och en del av deras rörelseenergi blir röntgenfotoner', True,
            'Strålningen kallas bromsstrålning.'),
           ('Anoden är radioaktiv och sänder ut röntgenstrålning', False,
            'Anoden är vanlig volfram. Strålningen upphör när strömmen stängs av.'),
           ('Elektronerna omvandlas till fotoner när de lämnar katoden', False,
            'Elektronerna finns kvar. De bromsas in när de träffar anoden.'),
           ('Glaset i röret lyser när elektronerna passerar', False, 'Röntgenstrålningen kommer från anoden, där elektronerna bromsas.')]),
      [S('Elektronerna får stor rörelseenergi', P('Spänningen mellan katoden och anoden accelererar elektronerna. Vid '
         '100 kV får varje elektron rörelseenergin 100 keV.')),
       S('Inbromsningen ger strålning', P('När elektronerna bromsas in i anoden avger de energi som röntgenfotoner, '
         'bromsstrålning. Det mesta av energin blir ändå värme, därför måste anoden kylas.'))],
      'Elektronerna bromsas in i anoden, och en del av rörelseenergin blir röntgenfotoner.',
      'Vad händer med elektronernas rörelseenergi när de träffar anoden?', 1,
      fig_rontgenror(), raknare=False, formaga=('begrepp',)),
    U('jod till sköldkörteln', FAM,
      '<p>När sköldkörteln ska undersökas eller behandlas får patienten radioaktivt jod, till exempel jod-123 eller '
      'jod-131.</p><p>Varför används just jod?</p>',
      Alt([('Sköldkörteln tar upp jod från blodet, så ämnet samlas där', True,
            'Sköldkörteln behöver jod för att tillverka sina hormoner.'),
           ('Jod är det enda grundämnet som har radioaktiva isotoper', False, 'Nästan alla grundämnen har radioaktiva isotoper.'),
           ('Jod sänder inte ut någon strålning utanför sköldkörteln', False, 'Ämnet strålar var det än befinner sig.'),
           ('Jod har längst halveringstid av alla spårämnen', False,
            'Jod-123 har halveringstiden 13 h. Det är var ämnet tar vägen som avgör valet.')]),
      [S('Kroppens kemi bestämmer vart ämnet går', P('En radioaktiv isotop beter sig kemiskt precis som en stabil isotop av '
         'samma grundämne.')),
       S('Sköldkörteln samlar jod', P('Sköldkörteln tar upp jod för att tillverka hormoner. Radioaktivt jod hamnar därför i '
         'sköldkörteln, där det kan ge en bild eller strålbehandla den.'))],
      'Sköldkörteln tar upp jod från blodet, så det radioaktiva jodet samlas där.',
      'Vilket ämne behöver sköldkörteln för att tillverka sina hormoner?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('masken vid strålbehandling', FAM,
      '<p>Vid strålbehandling av en tumör i halsen ligger patienten med en tättsittande plastmask över huvudet. Masken är '
      'fäst i britsen, så att huvudet ligger exakt likadant vid varje behandling.</p><p>Varför är det viktigt?</p>',
      Alt([('Strålen ska träffa tumören och inte den friska vävnaden runt om', True,
            'Om huvudet flyttas några millimeter kan strålen missa delar av tumören och träffa frisk vävnad.'),
           ('Masken skärmar ansiktet från strålningen', False, 'En tunn plastmask stoppar nästan ingen strålning.'),
           ('Masken hindrar att patienten blir radioaktiv', False, 'Patienten blir inte radioaktiv av strålbehandling utifrån.'),
           ('Masken gör att dosen blir större', False, 'Dosen bestäms av maskinen. Masken avgör bara var strålen träffar.')]),
      [S('Strålen är noga riktad', P('Behandlingen planeras så att strålen täcker tumören med några millimeters marginal.')),
       S('Samma läge varje gång', P('Om patienten ligger på samma sätt varje gång träffar strålen tumören, och frisk vävnad '
         'som ryggmärg och spottkörtlar skonas.'))],
      'Masken gör att strålen träffar tumören och inte den friska vävnaden runt om.',
      'Vad händer om huvudet ligger lite fel?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('råd efter behandling med jod-131', FAM,
      '<p>En patient har behandlats med jod-131 mot en för aktiv sköldkörtel. Hon får rådet att inte hålla små barn i '
      'famnen de närmaste dagarna.</p><p>Varför?</p>',
      Alt([('Jodet i sköldkörteln sänder ut gammastrålning som når personer nära patienten', True,
            'Gammastrålningen går ut ur kroppen, och barn är extra känsliga för strålning.'),
           ('Patienten kan smitta barnet med strålsjuka', False, 'Strålning smittar inte. Det är strålningen från jodet som når barnet.'),
           ('Barnet blir radioaktivt av att röra vid patienten', False, 'Barnet blir inte radioaktivt av strålningen.'),
           ('Alfastrålningen från jodet går genom kläderna', False, 'Jod-131 sänder ut beta- och gammastrålning, inte alfa.')]),
      [S('Jod-131 strålar inne i kroppen', P('Jod-131 sänder ut betastrålning, som stannar i sköldkörteln, och '
         'gammastrålning, som går ut ur kroppen.')),
       S('Avstånd och tid skyddar', P('Med större avstånd och kortare tid nära patienten får barnet mindre strålning. '
         'Efter några veckor har det mesta av jodet sönderfallit eller lämnat kroppen.'))],
      'Jodet sänder ut gammastrålning som går ut ur kroppen och når den som är nära.',
      'Vilken av jodets strålning tar sig ut ur kroppen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('koboltkällan blir svagare', FAM,
      '<p>En strålbehandlingsmaskin innehåller en källa med kobolt-60, som har halveringstiden 5,3 år. När källan är ny '
      'tar en behandling 2,0 minuter.</p><p>Hur lång tid tar samma behandling 10,6 år senare, om källan inte byts?</p>',
      Num(8.0, 'min', 0.08),
      [givet('\\(T_{1/2}=5{,}3\\) år, \\(t=10{,}6\\) år, behandlingstid 2,0 min med ny källa. Sökt: ny behandlingstid.'),
       S('Antal halveringstider', M('\\dfrac{10{,}6\\ \\text{år}}{5{,}3\\ \\text{år}}=2'),
         P('Aktiviteten har halverats två gånger och är en fjärdedel av den ursprungliga.')),
       S('Samma dos med en fjärdedel av aktiviteten', P('För att tumören ska få samma dos måste behandlingen pågå fyra '
         'gånger så länge.'), M('4\\cdot2{,}0\\ \\text{min}=8{,}0\\ \\text{min}'))],
      'Behandlingen tar 8,0 minuter.', 'Hur stor del av aktiviteten finns kvar efter 10,6 år?', 2,
      None, formaga=('procedur', 'resonemang')),
    U('molybdengeneratorn', FAM,
      '<p>Sjukhusets teknetium-99m tillverkas i en generator med molybden-99, som sönderfaller till teknetium. '
      'Molybden-99 har halveringstiden 66 h. Generatorn byts när molybdenets aktivitet har sjunkit till en fjärdedel.</p>'
      '<p>Hur många dygn används generatorn?</p>',
      Num(2 * 66 / 24, 'dygn', 0.055),
      [givet('\\(T_{1/2}=66\\) h, aktiviteten ska sjunka till \\(\\tfrac14\\). Sökt: tiden i dygn.'),
       S('En fjärdedel är två halveringstider', M('1\\rightarrow\\tfrac12\\rightarrow\\tfrac14'),
         M('t=2\\cdot66\\ \\text{h}=132\\ \\text{h}')),
       S('Omvandla till dygn', M('\\dfrac{132\\ \\text{h}}{24\\ \\text{h/dygn}}=5{,}5\\ \\text{dygn}'))],
      'Generatorn används i 5,5 dygn.', 'Hur många halveringstider tar det innan en fjärdedel finns kvar?', 2,
      None, formaga=('procedur',)),
    U('dosen i en sköldkörtel', FAM,
      '<p>Vid en undersökning sönderfaller \\(2{,}0\\cdot10^{9}\\) jodkärnor i en patients sköldkörtel, som har massan '
      '20 g. Vid varje sönderfall tar sköldkörteln i genomsnitt upp energin 0,19 MeV.</p>'
      '<p>Hur stor absorberad dos får sköldkörteln?</p>',
      Num(dos_sk * 1000, 'mGy', dos_sk * 1000 * 0.01),
      [givet('\\(N=2{,}0\\cdot10^{9}\\), 0,19 MeV per sönderfall, \\(m=20\\ \\text{g}=0{,}020\\) kg. Sökt: absorberad dos \\(D\\).'),
       S('Energi per sönderfall i joule', M('0{,}19\\cdot10^{6}\\cdot1{,}602\\cdot10^{-19}\\ \\text{J}'),
         M('\\approx3{,}04\\cdot10^{-14}\\ \\text{J}')),
       S('Hela energin', M('E=2{,}0\\cdot10^{9}\\cdot3{,}04\\cdot10^{-14}\\ \\text{J}'), M('E\\approx6{,}09\\cdot10^{-5}\\ \\text{J}')),
       S('Absorberad dos: \\(D=\\dfrac{E}{m}\\)', M('D=\\dfrac{6{,}09\\cdot10^{-5}\\ \\text{J}}{0{,}020\\ \\text{kg}}'),
         M('D\\approx3{,}0\\cdot10^{-3}\\ \\text{Gy}=3{,}0\\ \\text{mGy}'))],
      'Sköldkörteln får den absorberade dosen 3,0 mGy.', 'Räkna först ut hur mycket energi sköldkörteln tar upp.', 2,
      None, formaga=('procedur',)),
    ]


UPPG = uppgifter()
