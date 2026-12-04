"""Ma3c, Deriverbarhet. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: taxitaxa med ny kilometertaxa, porto som trappstegsfunktion (derivatan noll på de plana delarna), en cyklist
som stannar vid ett rödljus, en termostat som slår på värmen, en hiss som passerar en våning (\\(|2t-6|\\)), kontinuitet
med en kubisk del, en tabell med differenskvoter från båda hållen och ett hopp där lutningen är lika på båda sidor.
"""
from .figurer import BLA, INK, ROD, graf, text
from .hjalp import Alt, Flera, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermato1.js', 3, ['1b', '1c'], 'deriverbarhet'
D = 'Deriverbarhet'
G = 'Deriverbarhet i grafer, tabeller och tillämpningar'


def taxi(x):
    return 45 + 15 * x if x <= 10 else 195 + 12 * (x - 10)


def cykel(t):
    return 0.3 * t if t <= 4 else 1.2 if t <= 6 else 1.2 + 0.4 * (t - 6)


def termo(t):
    return 21 - t if t <= 3 else 18 + 1.5 * (t - 3)


nara(taxi(10), 195)
nara((taxi(14) - taxi(12)) / 2, 12)
nara((cykel(9) - cykel(7)) / 2, 0.4)
nara(termo(3), 18)
nara(termo(5), 21)
nara(taxi(20), 315)
nara(1 ** 3, 3 * 1 - 2)
for h, v in ((-0.1, 3.9), (-0.01, 3.99), (-0.001, 3.999), (0.1, 4.1), (0.01, 4.01), (0.001, 4.001)):
    nara(((2 + h) ** 2 - 4) / h, v, 1e-9)


# ------------------------------------------------------------------ figurer
def fig_taxi():
    def extra(X, Y):
        return f'<circle cx="{X(10):.1f}" cy="{Y(195):.1f}" r="4.5" fill="{INK}"/>'
    return graf(420, 230, 0, 21, 0, 360, [(taxi, BLA)], [(5, '5'), (10, '10'), (15, '15'), (20, '20')],
                [(45, '45'), (195, '195'), (315, '315')], xnamn='x (km)', ynamn='K (kr)', marg=(52, 22, 22, 34),
                etikett='Grafen visar taxipriset K i kronor som funktion av körsträckan x. Den är rät från 0 till 10 km och '
                'rät med en annan lutning efter 10 km.', extra=extra)


def fig_porto():
    steg = [(0, 50, 15), (50, 100, 30), (100, 250, 45)]
    kurvor = [(lambda x, a=a, b=b, p=p: p if a < x <= b else None, BLA) for a, b, p in steg]
    punkter = []
    for a, b, p in steg:
        punkter += [(a, p, False, BLA), (b, p, True, BLA)]
    return graf(420, 220, 0, 260, 0, 55, kurvor, [(50, '50'), (100, '100'), (150, '150'), (200, '200'), (250, '250')],
                [(15, '15'), (30, '30'), (45, '45')], punkter=punkter, xnamn='x (g)', ynamn='P (kr)', marg=(48, 22, 22, 34),
                etikett='Portot P i kronor som funktion av brevets vikt x i gram. Grafen består av tre vågräta sträckor med '
                'hopp vid 50 och 100 gram. Ofyllda punkter hör inte till grafen.')


def fig_cykel():
    return graf(420, 220, 0, 10.5, 0, 3.2, [(cykel, BLA)], [(2, '2'), (4, '4'), (6, '6'), (8, '8'), (10, '10')],
                [(1.2, '1,2'), (2.8, '2,8')], xnamn='t (min)', ynamn='s (km)',
                etikett='Cyklistens sträcka s i kilometer som funktion av tiden t i minuter. Från 0 till 4 minuter ökar s till 1,2 km, '
                'från 4 till 6 minuter är s konstant och från 6 till 10 minuter ökar s till 2,8 km.')


def fig_termo():
    return graf(420, 220, 0, 6.5, 15, 23, [(termo, ROD)], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5'), (6, '6')],
                [(16, '16'), (18, '18'), (21, '21')], xnamn='t (h)', ynamn='T (°C)',
                etikett='Temperaturen i ett rum som funktion av tiden. Den sjunker först linjärt och stiger sedan linjärt.')


def fig_hiss():
    return graf(400, 220, 0, 6.3, 0, 7, [(lambda t: abs(2 * t - 6), BLA)], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5'), (6, '6')],
                [(2, '2'), (4, '4'), (6, '6')], xnamn='t (s)', ynamn='d (m)',
                etikett='Grafen till d(t) = |2t − 6|, hissens avstånd till våningsplanet. Den har formen av ett V med spetsen i t = 3.')


def fig_kubisk():
    def extra(X, Y):
        return (f'<circle cx="{X(1):.1f}" cy="{Y(1):.1f}" r="4.5" fill="{BLA}"/>'
                + text(X(1.55), Y(2.6), 'y = kx − 2 ?', 15, fill=ROD, bold=True))
    return graf(400, 220, -1.6, 2.4, -3, 4, [(lambda x: x ** 3 if x <= 1 else None, BLA)],
                [(-1, '−1'), (1, '1'), (2, '2')], [(-2, '−2'), (2, '2'), (4, '4')], marg=(40, 22, 22, 34),
                etikett='Grafen till y = x upphöjt till 3 fram till x = 1. Fortsättningen för x större än 1 är okänd.', extra=extra)


def fig_hopp():
    return graf(400, 220, 0, 2.6, 0, 6.5, [(lambda x: 2 * x if x < 1 else None, BLA), (lambda x: 2 * x + 1 if x >= 1 else None, BLA)],
                [(1, '1'), (2, '2')], [(2, '2'), (3, '3'), (4, '4'), (6, '6')],
                punkter=[(1, 2, False, BLA), (1, 3, True, BLA)],
                etikett='Grafen till f. För x mindre än 1 är f(x) = 2x och för x från 1 är f(x) = 2x + 1. I x = 1 hoppar grafen från 2 till 3.')


TABELL = ('<table class="data" style="width:100%;max-width:300px;border-collapse:collapse;text-align:center">'
          '<tr><th>\\(h\\)</th><th>\\(\\dfrac{f(2+h)-f(2)}{h}\\)</th></tr>'
          + ''.join(f'<tr><td>{h}</td><td>{v}</td></tr>' for h, v in (('−0,1', '3,9'), ('−0,01', '3,99'), ('−0,001', '3,999'),
                                                                      ('0,001', '4,001'), ('0,01', '4,01'), ('0,1', '4,1')))
          + '</table>')


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('taxipris efter tio kilometer', G,
      '<p>En taxiresa kostar \\(K(x)\\) kronor för \\(x\\) km. Grafen består av två räta sträckor som möts vid 10 km, där '
      'kilometertaxan ändras.</p>{FIG}<p>Bestäm \\(K\'(14)\\).</p>',
      Num(12, 'kr/km'),
      [S('\\(K\'(14)\\) är lutningen på den räta sträckan efter 10 km', P('Läs av två punkter på den sträckan, till exempel vid 10 km och 20 km.'),
         M('K\'(14)=\\frac{315-195}{20-10}=\\frac{120}{10}=12')),
       S('Tolka svaret', P('Varje extra kilometer kostar 12 kr när resan är längre än 10 km. Vid 10 km själv är \\(K\\) inte '
                           'deriverbar, eftersom grafen har ett hörn där.'))],
      '\\(K\'(14)=12\\) kr/km', 'Derivatan på en rät sträcka är sträckans lutning.', 1,
      fig_taxi(), raknare=False, formaga=('begrepp', 'procedur'), kg='Svara i kr/km.'),
    U('derivatan av en trappstegsfunktion', G,
      '<p>Grafen visar portot \\(P(x)\\) kronor för ett brev som väger \\(x\\) gram. Ofyllda punkter hör inte till grafen.</p>{FIG}'
      '<p>Bestäm \\(P\'(30)\\).</p>',
      Num(0),
      [S('Grafen är vågrät kring \\(x=30\\)', P('Mellan 0 och 50 g kostar alla brev 15 kr. Portot ändras inte när vikten ändras lite.'),
         M('P\'(30)=0')),
       S('Vid hoppen är \\(P\\) inte deriverbar',
         P('I \\(x=50\\) och \\(x=100\\) gör grafen ett hopp. Där finns ingen tangent, så derivatan saknas.'))],
      '\\(P\'(30)=0\\)', 'Hur mycket ändras portot om brevet blir ett gram tyngre än 30 g?', 1,
      fig_porto(), raknare=False, formaga=('begrepp',), kg='Svara med ett tal.'),
    U('cyklistens fart ur en sträcka–tid-graf', G,
      '<p>En cyklist stannar vid ett rödljus. Grafen visar sträckan \\(s(t)\\) km efter \\(t\\) minuter.</p>{FIG}'
      '<p>Bestäm \\(s\'(8)\\).</p>',
      Num(0.4, 'km/min'),
      [S('\\(s\'(8)\\) är lutningen på sträckan mellan \\(t=6\\) och \\(t=10\\)',
         M('s\'(8)=\\frac{2{,}8-1{,}2}{10-6}=\\frac{1{,}6}{4}=0{,}4')),
       S('Tolka svaret', P('Cyklisten har farten 0,4 km/min, det vill säga 24 km/h. Under stoppet är \\(s\'(t)=0\\), och i '
                           '\\(t=4\\) och \\(t=6\\) har grafen hörn där \\(s\\) inte är deriverbar.'))],
      '\\(s\'(8)=0{,}4\\) km/min', 'Läs av två punkter på den räta sträcka som \\(t=8\\) ligger på.', 1,
      fig_cykel(), raknare=False, formaga=('begrepp', 'procedur'), kg='Svara i km/min.'),
    U('när termostaten slår på värmen', G,
      '<p>Grafen visar temperaturen \\(T(t)\\) i ett rum \\(t\\) timmar efter midnatt. Vid en viss tidpunkt slår termostaten på '
      'värmen.</p>{FIG}<p>Bestäm den tidpunkt då \\(T\\) inte är deriverbar.</p>',
      Num(3, 'h'),
      [S('Leta efter ett hörn i grafen', P('Grafen består av två räta sträckor som möts i \\(t=3\\). Där ändras lutningen tvärt.')),
       S('Lutningen från vänster och från höger', M('\\text{vänster: }\\frac{18-21}{3-0}=-1'), M('\\text{höger: }\\frac{21-18}{5-3}=1{,}5'),
         P('Lutningarna är olika, så det finns ingen tangent i \\(t=3\\). Grafen hänger ändå ihop där.'))],
      '\\(T\\) är inte deriverbar vid \\(t=3\\), klockan 03.00.', 'Var ändras lutningen tvärt?', 1,
      fig_termo(), raknare=False, formaga=('begrepp',), kg='Svara med antalet timmar efter midnatt.'),
    U('hissen som passerar en våning', D,
      '<p>En hiss åker uppåt förbi ett våningsplan. Hissens avstånd till våningsplanet är \\(d(t)=|2t-6|\\) meter efter '
      '\\(t\\) sekunder.</p>{FIG}<p>Bestäm \\(d\'(1)\\) och \\(d\'(5)\\).</p>',
      Flera([Num(-2, 'm/s'), Num(2, 'm/s')], ["d'(1)", "d'(5)"]),
      [S('Före passagen, \\(t&lt;3\\): \\(2t-6\\) är negativt', M('d(t)=-(2t-6)=6-2t'), M('d\'(t)=-2\\quad\\Rightarrow\\quad d\'(1)=-2')),
       S('Efter passagen, \\(t&gt;3\\): \\(2t-6\\) är positivt', M('d\'(t)=2\\quad\\Rightarrow\\quad d\'(5)=2')),
       S('Tolka tecknen', P('Avståndet minskar med 2 m/s på väg mot våningen och ökar med 2 m/s efteråt. I \\(t=3\\) har grafen en '
                            'spets och \\(d\\) är inte deriverbar.'))],
      '\\(d\'(1)=-2\\) m/s och \\(d\'(5)=2\\) m/s',
      'Skriv \\(d(t)\\) utan absolutbelopp på var sida om den tidpunkt då hissen är vid våningen.', 2,
      fig_hiss(), raknare=False, formaga=('procedur', 'begrepp'), kg='Svara i m/s.'),
    U('kontinuitet med en kubisk del', D,
      '<p>Funktionen \\(f\\) ges av \\(f(x)=x^3\\) för \\(x\\le1\\) och \\(f(x)=kx-2\\) för \\(x&gt;1\\).</p>{FIG}'
      '<p>Bestäm \\(k\\) så att grafen hänger ihop i \\(x=1\\).</p>',
      Num(3),
      [S('Grafen hänger ihop när båda uttrycken ger samma värde i \\(x=1\\)', M('1^3=k\\cdot1-2')),
       S('Lös ut \\(k\\)', M('1=k-2\\quad\\Rightarrow\\quad k=3')),
       S('Kontroll av lutningen', M('\\frac{d}{dx}x^3=3x^2=3\\ \\text{vid}\\ x=1'), M('\\frac{d}{dx}(3x-2)=3'),
         P('Lutningarna är lika, så med \\(k=3\\) blir \\(f\\) dessutom deriverbar i \\(x=1\\). Linjen är tangent till kurvan där.'))],
      '\\(k=3\\)', 'Vilket värde har \\(x^3\\) i \\(x=1\\)? Den räta linjen ska ha samma värde där.', 2,
      fig_kubisk(), raknare=False, formaga=('procedur', 'begrepp')),
    U('derivatan ur en tabell med differenskvoter', G,
      '<p>För en funktion \\(f\\) har differenskvoten räknats ut för några små värden på \\(h\\), både negativa och positiva.</p>'
      + TABELL + '<p>Bestäm \\(f\'(2)\\).</p>',
      Num(4),
      [S('Derivatan är gränsvärdet av differenskvoten: \\(f\'(2)=\\lim\\limits_{h\\to0}\\dfrac{f(2+h)-f(2)}{h}\\)',
         P('Från vänster går värdena 3,9, 3,99, 3,999 mot 4. Från höger går 4,1, 4,01, 4,001 också mot 4.')),
       S('Samma värde från båda hållen', M('f\'(2)=4'),
         P('Om värdena hade närmat sig olika tal från vänster och höger hade \\(f\\) inte varit deriverbar i \\(x=2\\).'))],
      '\\(f\'(2)=4\\)', 'Vilket tal närmar sig differenskvoten när \\(h\\) kommer närmare 0, från båda hållen?', 2,
      raknare=False, formaga=('begrepp',)),
    U('hopp trots lika lutning', D,
      '<p>Funktionen \\(f\\) ges av \\(f(x)=2x\\) för \\(x&lt;1\\) och \\(f(x)=2x+1\\) för \\(x\\ge1\\). Båda delarna har '
      'lutningen 2.</p>{FIG}<p>Avgör om \\(f\\) är deriverbar i \\(x=1\\).</p>',
      Alt([('Nej, grafen gör ett hopp i \\(x=1\\).', True,
            'Från vänster närmar sig \\(f\\) värdet 2, men \\(f(1)=3\\). En funktion som inte är kontinuerlig kan inte vara deriverbar.'),
           ('Ja, eftersom lutningen är 2 på båda sidor.', False,
            'Lika lutning räcker inte. Delarna måste också mötas i samma punkt, och här skiljer det 1 mellan dem.'),
           ('Ja, eftersom \\(f(1)=3\\) är definierat.', False,
            'Att funktionsvärdet finns räcker inte. Från vänster ger differenskvoten \\(\\dfrac{2(1+h)-3}{h}=2-\\dfrac1h\\), som inte närmar sig något tal.'),
           ('Nej, eftersom en rät linje aldrig är deriverbar.', False,
            'En rät linje är deriverbar överallt, med derivatan lika med lutningen. Felet här är hoppet.')]),
      [S('Kontrollera först om grafen hänger ihop i \\(x=1\\)',
         M('\\text{från vänster: }2\\cdot1=2'), M('f(1)=2\\cdot1+1=3'),
         P('Värdena är olika, så grafen gör ett hopp och \\(f\\) är inte kontinuerlig i \\(x=1\\).')),
       S('Deriverbar kräver kontinuerlig', P('Utan att grafen hänger ihop finns ingen tangent i punkten, hur lika lutningarna än är.'))],
      'Nej, \\(f\\) är inte deriverbar i \\(x=1\\), eftersom grafen gör ett hopp där.',
      'Titta först på om grafens två delar möts i \\(x=1\\).', 2,
      fig_hopp(), raknare=False, formaga=('begrepp',)),
]
