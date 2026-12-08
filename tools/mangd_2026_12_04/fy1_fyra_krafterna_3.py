"""Fy1, De fyra fundamentala krafterna (fyra_krafterna), tredje omgången. Tio uppgifter, sex på nivå 1 och fyra på
nivå 2 (2026-12-08). Tidigare omgångar: `fy1_fyra_krafterna.py` (9.755–9.764) och `fy1_fyra_krafterna_2.py`
(9.795–9.804).

Området hade 37 kort på nivå 1–2. Här finns bindningen i en vattenmolekyl, kylskåpsmagneten mot hela jordens
gravitation, ett svart hål, vattendroppen under kranen med två krafter (figur), elektricitet och magnetism som en kraft,
norrsken, klyvningsprodukterna som flyger isär, raketmotorn, hur många krafter som påverkar en proton och en elektron
och kvoten mellan elektrisk kraft och gravitation när avståndet ändras.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .hjalp import Alt, Antal, Flera, M, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'fyra_krafterna'
VARDESIFFROR = 2
FAM = 'De fyra fundamentala krafterna'
GRA = '#4a5b6a'


def pil(p, q, farg=INK, w=2.6, spets=11):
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
def fig_droppe():
    ut = (f'<rect x="40" y="30" width="130" height="24" rx="6" fill="#b8c2cc" stroke="{GRA}" stroke-width="1.6"/>'
          + f'<rect x="130" y="54" width="30" height="26" fill="#b8c2cc" stroke="{GRA}" stroke-width="1.6"/>'
          + f'<path d="M134 80 C134 100 117 112 117 132 C117 148 130 160 145 160 C160 160 173 148 173 132 C173 112 156 100 156 80 Z" '
            f'fill="#cfe3f7" stroke="{BLA}" stroke-width="1.8"/>')
    ut += pil((145, 128), (145, 84), ROD) + text(182, 104, 'F₁', 16, 'start', ROD, True)
    ut += pil((145, 132), (145, 176), ROD) + text(158, 180, 'F₂', 16, 'start', ROD, True)
    return svg(260, 210, 'En vattendroppe hänger under en kran. Kraften F1 drar droppen uppåt mot kranen, och kraften F2 '
                         'drar den nedåt.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    return [
    U('bindningen i en vattenmolekyl', FAM,
      '<p>En vattenmolekyl består av en syreatom och två väteatomer. Elektronerna dras mot syreatomen, och atomerna hålls '
      'ihop till en molekyl.</p><p>Vilken av de fyra fundamentala krafterna håller ihop molekylen?</p>',
      Alt([('Den elektromagnetiska kraften', True, 'Kemiska bindningar beror på elektriska krafter mellan kärnor och elektroner.'),
           ('Den starka kraften', False, 'Den starka kraften verkar bara inne i atomkärnorna.'),
           ('Den svaga kraften', False, 'Den svaga kraften märks vid vissa sönderfall, inte i kemiska bindningar.'),
           ('Gravitationen', False, 'Gravitationen mellan atomerna är alldeles för svag.')]),
      [S('Laddningar i atomerna', P('Atomerna består av positiva kärnor och negativa elektroner.')),
       S('Kemisk bindning är elektrisk', P('I molekylen delar atomerna på elektroner. Kärnorna och elektronerna drar '
         'varandra till sig med elektriska krafter, och det håller ihop molekylen. All kemi bygger på den '
         'elektromagnetiska kraften.'))],
      'Den elektromagnetiska kraften håller ihop molekylen.', 'Vilka laddade partiklar finns i atomerna?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('kylskåpsmagneten mot hela jorden', FAM,
      '<p>En liten magnet håller fast en lapp på kylskåpsdörren. Hela jorden drar lappen och magneten nedåt med '
      'gravitationen, men de faller inte.</p><p>Vad visar det om de två krafterna?</p>',
      Alt([('Den elektromagnetiska kraften är mycket starkare än gravitationen', True,
            'En liten magnet klarar att stå emot dragningen från hela jordens massa.'),
           ('Gravitationen verkar inte på föremål som sitter fast', False, 'Gravitationen verkar på alla föremål med massa.'),
           ('Gravitationen är starkare, men magneten är närmare', False,
            'Det är tvärtom. Gravitationen behöver en hel planet för att bli märkbar.'),
           ('Krafterna är lika starka och tar ut varandra', False,
            'Krafterna på lappen tar ut varandra, men det betyder inte att krafterna är lika starka i grunden.')]),
      [S('Jämför källorna', P('Gravitationen kommer från hela jordens massa, \\(6\\cdot10^{24}\\) kg. Den magnetiska '
         'kraften kommer från en magnet på några gram.')),
       S('Slutsats', P('Den lilla magneten håller ändå emot. Den elektromagnetiska kraften är alltså mycket starkare än '
         'gravitationen, ungefär \\(10^{36}\\) gånger mellan två protoner.'))],
      'Den elektromagnetiska kraften är mycket starkare än gravitationen.',
      'Jämför hur stort det är som drar uppåt och det som drar nedåt.', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('ett svart hål', FAM,
      '<p>Ett svart hål är så kompakt att ingenting kommer ut från det, inte ens ljus. Det bildas när en mycket tung stjärna '
      'faller ihop.</p><p>Vilken av de fyra fundamentala krafterna gör att ljuset inte kommer ut?</p>',
      Alt([('Gravitationen', True, 'Massan är så stor och så samlad att gravitationen håller kvar till och med ljuset.'),
           ('Den elektromagnetiska kraften', False, 'Ljuset har ingen laddning. Det är gravitationen som håller kvar det.'),
           ('Den starka kraften', False, 'Den starka kraften når bara över avstånd som en atomkärna.'),
           ('Den svaga kraften', False, 'Den svaga kraften har mycket kort räckvidd och styr vissa sönderfall.')]),
      [S('Bara gravitationen räcker så långt', P('Stjärnan består av lika mycket positiv och negativ laddning, så de '
         'elektriska krafterna tar ut varandra. Den starka och den svaga kraften har mycket kort räckvidd.')),
       S('Gravitationen växer med massan', P('Gravitationen kan bara dra till sig. När en stor massa samlas på en liten yta '
         'blir den så stark att inte ens ljus kommer ut.'))],
      'Det är gravitationen som håller kvar ljuset.', 'Vilken kraft styr stjärnor och planeter?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('vattendroppen under kranen', FAM,
      '<p>En vattendroppe hänger under en kran en stund innan den faller. Figuren visar två krafter på droppen.</p>{FIG}'
      '<p>Vilka fundamentala krafter är \\(F_1\\) och \\(F_2\\)?</p>',
      Alt([('\\(F_1\\) är elektromagnetisk och \\(F_2\\) är gravitation', True,
            'Vattenmolekylerna dras mot kranen och mot varandra med elektriska krafter. Jorden drar droppen nedåt.'),
           ('\\(F_1\\) är gravitation och \\(F_2\\) är elektromagnetisk', False, 'Gravitationen från jorden drar nedåt, inte uppåt.'),
           ('Båda är gravitation', False, 'Gravitationen från kranen är alldeles för svag för att hålla droppen.'),
           ('\\(F_1\\) är den starka kraften och \\(F_2\\) är gravitation', False,
            'Den starka kraften verkar bara inne i atomkärnorna.')]),
      [S('Kraften nedåt', P('Jorden drar droppen nedåt. \\(F_2\\) är tyngdkraften, alltså gravitation.')),
       S('Kraften uppåt', P('Vattenmolekylerna dras mot metallen i kranen och mot varandra. Det är elektriska krafter mellan '
         'molekylerna, alltså den elektromagnetiska kraften. När droppen blir för tung vinner gravitationen, och droppen '
         'faller.'))],
      '\\(F_1\\) är den elektromagnetiska kraften och \\(F_2\\) är gravitationen.',
      'Vilken kraft drar alla föremål mot jorden?', 1,
      fig_droppe(), raknare=False, formaga=('begrepp',)),
    U('elektricitet och magnetism', FAM,
      '<p>Förr trodde man att elektriska och magnetiska krafter var två olika saker. I dag vet man att en elektrisk ström '
      'ger ett magnetfält och att en magnet som rör sig kan ge en ström.</p><p>Hur räknas de i dag bland de fyra '
      'fundamentala krafterna?</p>',
      Alt([('Som en enda kraft, den elektromagnetiska', True, 'Elektriska och magnetiska krafter är två sidor av samma kraft.'),
           ('Som två av de fyra krafterna', False, 'De fyra är gravitationen, den elektromagnetiska, den starka och den svaga kraften.'),
           ('Magnetism räknas som en del av gravitationen', False, 'Magneter påverkar inte alla föremål med massa, bara vissa material.'),
           ('Elektricitet räknas som en del av den svaga kraften', False,
            'Den svaga kraften märks vid vissa sönderfall och har mycket kort räckvidd.')]),
      [S('Ström och magnetfält hänger ihop', P('En ström i en ledning får en kompassnål att vrida sig, och en magnet som rör '
         'sig i en spole ger en ström.')),
       S('En kraft', P('Därför räknas elektriska och magnetiska krafter som en enda fundamental kraft, den elektromagnetiska. '
         'Fotonen förmedlar den.'))],
      'De räknas som en enda kraft, den elektromagnetiska.', 'Vilka är de fyra fundamentala krafterna?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('norrsken', FAM,
      '<p>Från solen strömmar laddade partiklar ut i rymden. Jordens magnetfält styr dem in mot polerna, där de krockar '
      'med luften och får den att lysa. Det är norrsken.</p><p>Vilken av de fyra fundamentala krafterna styr '
      'partiklarna mot polerna?</p>',
      Alt([('Den elektromagnetiska kraften', True, 'Magnetfält påverkar laddade partiklar som rör sig.'),
           ('Gravitationen', False, 'Jordens gravitation drar mot jordens mitt, inte särskilt mot polerna.'),
           ('Den starka kraften', False, 'Den starka kraften verkar bara inne i atomkärnorna.'),
           ('Den svaga kraften', False, 'Den svaga kraften har mycket kort räckvidd.')]),
      [S('Laddade partiklar i ett magnetfält', P('Partiklarna från solen är mest protoner och elektroner. Jordens magnetfält '
         'påverkar dem eftersom de är laddade och rör sig.')),
       S('Ljuset', P('När partiklarna krockar med atomer i luften avges ljus. Även det är elektromagnetiskt.'))],
      'Den elektromagnetiska kraften styr partiklarna mot polerna.', 'Vilken kraft verkar mellan magnetfält och laddningar?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('klyvningsprodukterna flyger isär', FAM,
      '<p>När en urankärna klyvs bildas två mindre kärnor, till exempel barium och krypton. De flyger isär med mycket stor '
      'fart.</p><p>Vilken av de fyra fundamentala krafterna skjuter isär de två kärnorna?</p>',
      Alt([('Den elektromagnetiska kraften', True, 'Båda kärnorna är positivt laddade och stöter bort varandra.'),
           ('Den starka kraften', False, 'Den starka kraften drar ihop nukleoner och verkar bara på mycket korta avstånd.'),
           ('Den svaga kraften', False, 'Den svaga kraften får inte kärnorna att röra sig isär.'),
           ('Gravitationen', False, 'Gravitationen drar ihop och är dessutom alldeles för svag.')]),
      [S('Två positiva kärnor', P('Barium har 56 protoner och krypton 36. Båda kärnorna är starkt positivt laddade.')),
       S('Kärnorna stöter bort varandra', P('Så fort kärnorna är några femtometer från varandra slutar '
         'den starka kraften att verka. Den elektriska repulsionen skjuter isär dem, och nästan all energi från klyvningen '
         'blir deras rörelseenergi.'))],
      'Den elektromagnetiska kraften skjuter isär kärnorna.', 'Vilken laddning har de två nya kärnorna?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('raketmotorn', FAM,
      '<p>En raketmotor trycker ut het gas bakåt i hög fart, och gasen trycker raketen framåt.</p>'
      '<p>Vilken av de fyra fundamentala krafterna ligger bakom kraften mellan gasen och raketen?</p>',
      Alt([('Den elektromagnetiska kraften', True,
            'Gasmolekylerna krockar med motorns väggar, och vid krockarna stöter elektronerna i atomerna bort varandra.'),
           ('Gravitationen', False, 'Gravitationen drar raketen mot jorden, alltså åt andra hållet.'),
           ('Den starka kraften', False, 'Ingenting händer med atomkärnorna i bränslet.'),
           ('Den svaga kraften', False, 'Den svaga kraften har med sönderfall att göra.')]),
      [S('Kontaktkrafter', P('Gasen trycker på raketen genom att molekylerna krockar med motorns väggar. Alla sådana '
         'kontaktkrafter beror på att elektronerna i atomerna stöter bort varandra.')),
       S('Även förbränningen', P('Energin kommer från förbränningen av bränslet, en kemisk reaktion. Också den bygger på '
         'den elektromagnetiska kraften.'))],
      'Kraften mellan gasen och raketen är elektromagnetisk.', 'Vad händer när en gasmolekyl krockar med en vägg?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('krafter på en proton och en elektron', FAM,
      '<p>Det är inte alla partiklar som påverkas av alla de fyra fundamentala krafterna.</p>'
      '<p>Hur många av de fyra krafterna påverkar en proton, och hur många påverkar en elektron?</p>',
      Flera([Antal(4), Antal(3)], ['antal krafter på en proton', 'antal krafter på en elektron']),
      [S('Protonen', P('Protonen har massa (gravitation), laddning (elektromagnetisk kraft) och består av kvarkar (stark '
         'kraft). Den svaga kraften påverkar alla kvarkar och leptoner. Alla fyra krafterna påverkar protonen.')),
       S('Elektronen', P('Elektronen har massa och laddning och påverkas av den svaga kraften. Den består inte av kvarkar, '
         'så den starka kraften påverkar den inte. Det blir tre krafter.'))],
      'Fyra krafter påverkar en proton, och tre påverkar en elektron.', 'Vilka partiklar påverkas av den starka kraften?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('kvoten mellan elektrisk kraft och gravitation', FAM,
      '<p>Mellan två protoner är den elektriska kraften ungefär \\(10^{36}\\) gånger större än gravitationskraften.</p>'
      '<p>Hur många gånger större är den elektriska kraften om avståndet mellan protonerna blir dubbelt så stort?</p>',
      Alt([('Fortfarande ungefär \\(10^{36}\\) gånger', True, 'Båda krafterna blir fyra gånger mindre, så kvoten ändras inte.'),
           ('Ungefär \\(4\\cdot10^{36}\\) gånger', False, 'Den elektriska kraften minskar också när avståndet ökar.'),
           ('Ungefär \\(\\tfrac14\\cdot10^{36}\\) gånger', False, 'Gravitationen minskar lika mycket som den elektriska kraften.'),
           ('Ungefär \\(2\\cdot10^{36}\\) gånger', False, 'Båda krafterna beror på avståndet på samma sätt.')]),
      [S('Coulombs lag och gravitationslagen', M('F_e=\\dfrac{ke^2}{r^2}\\qquad F_g=\\dfrac{Gm^2}{r^2}'),
         P('Båda krafterna är omvänt proportionella mot kvadraten på avståndet.')),
       S('Kvoten beror inte på avståndet', M('\\dfrac{F_e}{F_g}=\\dfrac{ke^2}{Gm^2}'),
         P('Avståndet förkortas bort. Med dubbelt avstånd blir båda krafterna fyra gånger mindre, och kvoten är fortfarande '
           'ungefär \\(10^{36}\\).'))],
      'Den elektriska kraften är fortfarande ungefär \\(10^{36}\\) gånger större.',
      'Hur beror de två krafterna på avståndet?', 2,
      None, raknare=False, formaga=('procedur', 'resonemang')),
    ]


UPPG = uppgifter()
