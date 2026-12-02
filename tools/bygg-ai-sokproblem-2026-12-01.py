"""AI-banken 2026-12-01: sökproblem och val av algoritm (0.45–0.67).

Användaren frågade vilka uppgiftstyper som saknas i kapitel 2 och vad ett prov borde fråga om. Av förslagen valde
användaren: formulera ett problem som sökproblem, välja och motivera algoritm, algoritmernas egenskaper, pseudokod och
felsökning. Agenttyper, spelträd i praktiken och att konstruera heuristiker ska inte med (användaren).

- Nytt område Sökproblem och val av algoritm (sokproblem), efter Agenter och miljöer och före Köer och stackar:
  - Formulera ett sökproblem (0.45–0.56): vattenhinkar (fyra varianter), floden med varg, get och kål, bron och
    ficklampan (två varianter), 8-pusslet, robot i ett rutnät och begreppen tillstånd, handling, måltest och
    vägkostnad att para ihop.
  - Välj och jämför sökalgoritmer (0.57–0.67): välja BFS, DFS, A* eller minimax för tolv scenarier, varför en färdig
    plan inte räcker i en stokastisk miljö, förgreningsfaktor, fullständighet och minne, optimalitet, BFS och DFS i
    pseudokod och tre fel i en BFS.
- 8-pusslet har en figur med ett läge, en pil som visar ett drag, och målläget.

Svaren för vattenhinkarna räknas fram med BFS över tillstånden, och för bron med billigaste-väg-sökning över vilka som
står på startsidan och var lampan är. Nivåerna sätts här (bygg-ai-nivaer behåller
dem för dessa id). Kör sedan bygg-ai-omgruppering-2026-11-11.py och bygg-ai-nivaer-2026-11-11.py. Idempotent.
Test: tools/ai-sokproblem-2026-12-01.test.js.
"""
import heapq
import importlib.util
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('am', os.path.join(HERE, 'bygg-ai-agenter-miljoer-2026-12-01.py'))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)
p, step, alt, val, bas, uppgift, bokstavslista, para, facit = (M.p, M.step, M.alt, M.val, M.bas, M.uppgift,
                                                               M.bokstavslista, M.para, M.facit)
BANK = os.path.join(HERE, '..', 'uppgifterai.js')
OMR = 'sokproblem'
F_FORM = 'Formulera ett sökproblem'
F_VAL = 'Välj och jämför sökalgoritmer'


def tal(fraga, svar, steg, led, niva='E', tn=1, papper=None, enhet=''):
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'numeriskt', 'rättSvar': svar, 'tolerans': 0, 'svarFormat': 'numeriskt', 'svarEnhet': None}
    return dict(d=d, steg=steg, svar=f'{svar:,}'.replace(',', ' ') + enhet + '.', papper=papper or fraga)


def ordning(fraga, ratt, steg, led, niva='E', tn=2, papper=None):
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'kort_text', 'rättSvar': ', '.join(ratt), 'tolerans': None, 'svarFormat': 'namnordning',
         'svarEnhet': None, 'kgInstruktion': 'Skriv bokstäverna i ordning, åtskilda med kommatecken.'}
    return dict(d=d, steg=steg, svar=', '.join(ratt) + '.', papper=papper or fraga)


# ---------------------------------------------------------------- vattenhinkar

def hinkar(A, B):
    """Grannar till (x, y): fyll, töm eller häll. A och B är hinkarnas volymer."""
    def drag(s):
        x, y = s
        h1, h2 = min(x, B - y), min(y, A - x)
        return {(A, y), (x, B), (0, y), (x, 0), (x - h1, y + h1), (x + h2, y - h2)} - {s}
    return drag


def kortast_hinkar(A, B, mal):
    drag = hinkar(A, B)
    start = (0, 0)
    far, ko = {start: None}, [start]
    for s in ko:
        if mal(s):
            vag = [s]
            while far[vag[0]]:
                vag.insert(0, far[vag[0]])
            return vag
        for t in sorted(drag(s)):
            if t not in far:
                far[t] = s
                ko.append(t)
    raise ValueError('ingen lösning')


def tillst(s):
    return f'({s[0]}, {s[1]})'


def hinkuppgift(id_, A, B, mal_i_stora, mal, delar_val):
    namn_mal = f'{mal} liter i {A}-litershinken' if mal_i_stora else f'{mal} liter i {B}-litershinken'
    malf = (lambda s: s[0] == mal) if mal_i_stora else (lambda s: s[1] == mal)
    vag = kortast_hinkar(A, B, malf)
    intro = p(f'Du har en hink som rymmer {A} liter och en som rymmer {B} liter, båda tomma, och en kran. Du kan fylla '
              f'en hink, tömma en hink eller hälla från den ena till den andra tills den ena är full eller den andra tom. '
              f'Ett tillstånd skrivs (x, y), där x är litrarna i {A}-litershinken och y i {B}-litershinken. Målet är '
              f'{namn_mal}.')
    delar = []
    for typ in delar_val:
        if typ == 'start':
            fel = [(A, B), (A, 0), (mal, 0) if mal_i_stora else (0, mal)]
            alts = [alt('(0, 0)', True, 'Båda hinkarna är tomma från början.')] + \
                [alt(tillst(s), False, f'I tillståndet {tillst(s)} finns det redan vatten, men båda hinkarna är tomma '
                     'från början.') for s in fel]
            delar.append(val('Vilket är starttillståndet?', alts, [step('Båda hinkarna är tomma', 'Starttillståndet är '
                             '(0, 0).')], 'Hur mycket vatten finns i hinkarna innan du har gjort något?'))
        elif typ == 'ett':
            n = sorted(hinkar(A, B)((0, 0)))
            delar.append(tal('Hur många olika tillstånd kan nås med ett drag från starttillståndet?', len(n),
                             [step('Från (0, 0)', 'Det går bara att fylla en av hinkarna: ' + ' eller '.join(map(tillst, n))
                                   + '. Att tömma eller hälla ändrar ingenting.')],
                             'Vilka drag ändrar något när båda hinkarna är tomma?'))
        elif typ == 'fran':
            s0 = (A, 0)
            n = sorted(hinkar(A, B)(s0))
            delar.append(tal(f'Hur många olika tillstånd kan nås med ett drag från {tillst(s0)}?', len(n),
                             [step(f'Från {tillst(s0)}', ', '.join(map(tillst, n)) + '.')],
                             'Pröva att fylla, tömma och hälla, och räkna bara drag som ändrar tillståndet.', tn=2))
        elif typ == 'mal':
            r = vag[-1]
            fel = [s for s in [(B, mal) if mal_i_stora else (mal, B), (mal + 1, 0) if mal_i_stora else (0, mal + 1),
                               (A, B), (0, B)] if s != r and (s[0] != mal if mal_i_stora else s[1] != mal)][:3]
            alts = [alt(tillst(r), True, f'Här innehåller rätt hink {mal} liter.')] + \
                [alt(tillst(s), False, f'I {tillst(s)} innehåller rätt hink inte {mal} liter.') for s in fel]
            delar.append(val('Vilket av tillstånden är ett måltillstånd?', alts,
                             [step('Måltestet', f'Ett tillstånd är ett mål när {namn_mal.replace(" i ", " finns i ", 1)}.')],
                             'Vad kontrollerar måltestet?'))
        elif typ == 'antal':
            delar.append(tal('Hur många olika tillstånd finns det om hinkarna alltid innehåller ett helt antal liter?',
                             (A + 1) * (B + 1),
                             [step('Räkna möjligheterna', f'x kan vara 0–{A} ({A + 1} värden) och y 0–{B} ({B + 1} värden): '
                                   f'{A + 1} · {B + 1} = {(A + 1) * (B + 1)}.')],
                             'Hur många värden kan x och y ha var för sig?', tn=2))
        elif typ == 'kortast':
            delar.append(tal('Hur många drag har en kortaste lösning?', len(vag) - 1,
                             [step('BFS över tillstånden', 'Sök nivå för nivå från (0, 0) tills ett måltillstånd hittas.'),
                              step('En kortaste lösning', ' → '.join(map(tillst, vag)) + '.')],
                             'Rita upp tillstånden nivå för nivå: först alla efter ett drag, sedan efter två, och så vidare.',
                             niva='C', tn=3))
    return uppgift(id_, F_FORM, intro, delar, 'Ett tillstånd beskriver hur mycket vatten som finns i båda hinkarna.',
                   ['procedur', 'begrepp'], omr=OMR)


# ---------------------------------------------------------------- bron och ficklampan

def bro(tider):
    """Billigaste tid för alla att gå över. Högst två går samtidigt och de måste ha lampan med sig."""
    alla = frozenset(range(len(tider)))
    start = (alla, 0)  # (vilka som står kvar på startsidan, lampans sida 0 = start)
    best, far, pq = {start: 0}, {start: None}, [(0, 0, start)]
    nr = itertools.count()
    while pq:
        t, _, s = heapq.heappop(pq)
        if t > best[s]:
            continue
        kvar, sida = s
        if not kvar:
            vag = [s]
            while far[vag[0]]:
                vag.insert(0, far[vag[0]][0])
            return t, vag
        grupp = kvar if sida == 0 else alla - kvar
        for k in (1, 2):
            for g in itertools.combinations(sorted(grupp), k):
                ny = (kvar - set(g), 1) if sida == 0 else (kvar | set(g), 0)
                nt = t + max(tider[i] for i in g)
                if nt < best.get(ny, 10 ** 9):
                    best[ny], far[ny] = nt, (s, g)
                    heapq.heappush(pq, (nt, next(nr), ny))


def brouppgift(id_, namn, tider, delar_val):
    total, vag = bro(tider)
    kod = dict(zip(range(len(tider)), namn))
    beskr = ', '.join(f'{n} {t} {"minut" if t == 1 else "minuter"}' for n, t in zip(namn, tider))
    intro = p(f'Fyra personer ska över en smal bro i mörker. De har en ficklampa, och högst två kan gå samtidigt. Den '
              f'som går måste ha lampan med sig, så någon måste gå tillbaka med den. Det tar {beskr}. När två går '
              'tillsammans går de i den långsammares takt.')
    steg_vag = []
    for (kvar0, sida0), (kvar1, sida1) in zip(vag, vag[1:]):
        g = sorted((kvar0 - kvar1) if sida0 == 0 else (kvar1 - kvar0))
        vem = ' och '.join(kod[i] for i in g)
        steg_vag.append(f'{vem} {"går över" if sida0 == 0 else "går tillbaka"} ({max(tider[i] for i in g)} min)')
    delar = []
    for typ in delar_val:
        if typ == 'kostnad':
            delar.append(val('Vad är vägkostnaden för ett drag, alltså en tur över bron?', [
                alt('Tiden för den långsammaste av dem som går', True, 'De går tillsammans i den långsammares takt.'),
                alt('Summan av tiderna för dem som går', False, 'De går samtidigt, så tiderna läggs inte ihop.'),
                alt('Tiden för den snabbaste av dem som går', False, 'Den snabbaste måste vänta in den långsamma.'),
                alt('En minut för varje tur', False, 'Turerna tar olika lång tid beroende på vem som går.')],
                [step('Kostnaden för ett drag', 'När två går tillsammans tar turen lika lång tid som för den långsammare.')],
                'Hur lång tid tar det när en snabb och en långsam går tillsammans?'))
        elif typ == 'total':
            delar.append(tal('Hur lång tid tar den snabbaste lösningen?', total,
                             [step('Pröva strategier', 'Antingen följer den snabbaste med varje gång, eller så går de två '
                                   'långsammaste tillsammans så att deras tider bara räknas en gång.'),
                              step('Den snabbaste lösningen', ', '.join(steg_vag) + f'. Totalt {total} minuter.')],
                             'Jämför att låta den snabbaste följa med varje gång med att låta de två långsammaste gå '
                             'tillsammans.', niva='C', tn=3, enhet=' minuter'))
        elif typ == 'tillbaka':
            delar.append(val('Varför måste någon gå tillbaka över bron?', [
                alt('Lampan måste föras tillbaka till dem som inte har gått över', True,
                    'Utan lampa kan ingen gå över, och lampan finns hos dem som redan har gått.'),
                alt('Bron rymmer bara en person', False, 'Två personer kan gå samtidigt.'),
                alt('Det går fortare om alla går fram och tillbaka', False, 'Varje tur tillbaka kostar tid.'),
                alt('Någon har glömt något på startsidan', False, 'Det är lampan som måste tillbaka.')],
                [step('Lampan styr handlingarna', 'En handling går bara att utföra på den sida där lampan är.')],
                'Var finns lampan efter den första turen?'))
        elif typ == 'vem':
            rast = min(tider)
            tillbaka = [g for (k0, s0), (k1, s1) in zip(vag, vag[1:]) if s0 == 1 for g in [sorted(k1 - k0)]]
            alla_snabb = all(g == [tider.index(rast)] for g in tillbaka)
            ratt = (f'{namn[tider.index(rast)]}, den snabbaste, varje gång' if alla_snabb else
                    'Olika personer, så att de två långsammaste kan gå över tillsammans')
            fel = ('Olika personer, så att de två långsammaste kan gå över tillsammans' if alla_snabb else
                   f'{namn[tider.index(rast)]}, den snabbaste, varje gång')
            delar.append(val('Vem går tillbaka med lampan i den snabbaste lösningen?', [
                alt(ratt, True, ', '.join(steg_vag) + '.'),
                alt(fel, False, 'Den strategin tar längre tid här.'),
                alt(f'{namn[tider.index(max(tider))]}, den långsammaste', False,
                    'Varje tur tillbaka med den långsammaste kostar mest tid.')],
                [step('Den snabbaste lösningen', ', '.join(steg_vag) + '.')],
                'Räkna ut båda strategierna och jämför.', niva='C', tn=3))
    return uppgift(id_, F_FORM, intro, delar, 'Ett tillstånd är vilka som står på startsidan och var lampan är.',
                   ['procedur', 'resonemang'], omr=OMR)


# ---------------------------------------------------------------- 8-pusslet

MAL8 = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]


def svg8(lage, pil=None, titel=''):
    """Figur: ett läge i 8-pusslet bredvid målläget. pil = (från, till) som rutor (rad, kolumn) visar ett drag."""
    def rutnat(x0, data, rubrik):
        d = [f'<text x="{x0 + 75}" y="18" text-anchor="middle" font-size="15" font-weight="bold" fill="#111827">{rubrik}</text>']
        for r in range(3):
            for c in range(3):
                v = data[r][c]
                x, y = x0 + c * 50, 28 + r * 50
                fyll = '#e2e8f0' if v == 0 else '#fff'
                d.append(f'<rect x="{x}" y="{y}" width="50" height="50" rx="5" fill="{fyll}" stroke="#334155" '
                         'stroke-width="2"/>')
                if v:
                    d.append(f'<text x="{x + 25}" y="{y + 33}" text-anchor="middle" font-size="22" font-weight="bold" '
                             f'fill="#111827">{v}</text>')
        return d
    delar = rutnat(10, lage, 'Ett läge') + rutnat(220, MAL8, 'Målläget')
    if pil:
        (r1, c1), (r2, c2) = pil
        x1, y1, x2, y2 = 35 + c1 * 50, 53 + r1 * 50, 35 + c2 * 50, 53 + r2 * 50
        dx, dy = (x2 - x1) * 0.28, (y2 - y1) * 0.28
        delar.append(f'<line x1="{x1 + dx:.0f}" y1="{y1 + dy:.0f}" x2="{x2 - dx:.0f}" y2="{y2 - dy:.0f}" stroke="#a63d80" '
                     'stroke-width="4" marker-end="url(#pil8)"/>')
    titel = titel or 'Två rutnät med 3 · 3 rutor: ett läge i 8-pusslet och målläget med brickorna 1–8 i ordning.'
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 190" role="img" '
           f'aria-label="{titel}" style="width:100%;max-width:390px;height:auto"><title>{titel}</title>'
           '<defs><marker id="pil8" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
           'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#a63d80"/></marker></defs>' + ''.join(delar) + '</svg>')
    return f'<div style="overflow-x:auto">{svg}</div>'


MAL_TXT = 'I målläget står brickorna 1–8 i ordning rad för rad, och den tomma rutan ligger nere till höger.'
FIG8 = svg8([[1, 2, 3], [4, 0, 5], [7, 8, 6]], pil=((1, 2), (1, 1)),
            titel='Till vänster ett läge där den tomma rutan ligger i mitten och en pil visar att brickan 5 flyttas in i '
                  'den. Till höger målläget med brickorna 1–8 i ordning och den tomma rutan nere till höger.')


# ---------------------------------------------------------------- välj algoritm

ALGORITMER = ['BFS', 'DFS', 'A*', 'Minimax']
KOM = {
    'BFS': 'BFS hittar en väg med färst steg när alla steg kostar lika mycket.',
    'DFS': 'DFS använder lite minne och hittar någon lösning, men inte säkert den kortaste.',
    'A*': 'A* hittar den billigaste vägen när stegen kostar olika och det finns en uppskattning av avståndet kvar.',
    'Minimax': 'Minimax används när en motståndare väljer drag mot dig.',
}
SCEN = [
    ('En app ska hitta den väg i tunnelbanan som har färst byten.', 'BFS', 'E',
     'Varje byte räknas lika, och BFS hittar en väg med färst steg.'),
    ('Ett navigationsprogram ska hitta den snabbaste vägen. Vägarna har olika restid, och programmet vet fågelvägen '
     'till målet.', 'A*', 'C', 'Stegen kostar olika, och fågelvägen är en heuristik som aldrig överskattar.'),
    ('Ett program ska välja drag i fyra i rad mot en människa.', 'Minimax', 'E',
     'Människan väljer drag som är dåliga för programmet, så det är ett spel med en motståndare.'),
    ('En robot med mycket lite minne ska hitta någon utgång ur ett stort hus. Vägen behöver inte vara kortast.', 'DFS',
     'C', 'DFS sparar bara den gren den följer, och vilken utgång som helst duger.'),
    ('Ett program ska hitta den kortaste vägen i en labyrint där alla steg är lika långa.', 'BFS', 'E',
     'Alla steg kostar lika mycket, så BFS hittar en kortaste väg.'),
    ('Ett schackprogram ska välja sitt nästa drag.', 'Minimax', 'E',
     'Schack har en motståndare, så programmet räknar med att motståndaren väljer sitt bästa drag.'),
    ('En figur i ett datorspel ska nå en skatt. Sand och vatten kostar mer att gå igenom, och avståndet till skatten '
     'är känt.', 'A*', 'C', 'Terrängen gör att stegen kostar olika, och avståndet till skatten kan användas som h.'),
    ('Ett program ska fylla i ett sudoku. Vilken korrekt lösning som helst duger.', 'DFS', 'C',
     'DFS prövar en siffra i taget och backar när det tar stopp, och första lösningen duger.'),
    ('Ett socialt nätverk ska räkna ut hur många vänskapssteg det är mellan två personer.', 'BFS', 'E',
     'Varje vänskapssteg räknas lika, så BFS hittar det minsta antalet steg.'),
    ('En robot spelar luffarschack mot ett barn.', 'Minimax', 'E',
     'Barnet är en motståndare som väljer egna drag.'),
    ('En leveransdrönare ska flyga den billigaste vägen mellan flera mellanlandningar. Varje sträcka har olika kostnad, '
     'och avståndet till målet är känt.', 'A*', 'C', 'Sträckorna kostar olika, och avståndet till målet är en heuristik.'),
    ('Ett program ska leta efter en fil bland alla mappar på en hårddisk. Det finns så många mappar på varje nivå att '
     'minnet inte räcker för att spara en hel nivå.', 'DFS', 'C', 'DFS behöver bara spara mapparna längs den väg den '
     'följer just nu.'),
]


def valuppgift(id_, scenarier):
    delar = []
    for text, ratt, niva, forkl in scenarier:
        alts = [alt(a, a == ratt, forkl if a == ratt else KOM[a]) for a in ALGORITMER]
        delar.append(val(f'{text} Vilken sökmetod passar bäst?', alts, [step(ratt, forkl)],
                         'Kostar stegen lika mycket? Finns det en motståndare? Räcker minnet? Duger vilken lösning som '
                         'helst?', niva=niva, tn=1 if niva == 'E' else 3,
                         papper=f'{text} Vilken sökmetod passar bäst: BFS, DFS, A* eller minimax? Motivera.'))
    return uppgift(id_, F_VAL, '', delar, 'Fråga dig vad som krävs av lösningen och hur miljön ser ut.',
                   ['begrepp', 'resonemang'], omr=OMR)


# ---------------------------------------------------------------- pseudokod

BFS_STEG = {'A': 'Ta ut den första noden ur kön.', 'B': 'Lägg startnoden i kön.',
            'C': 'Lägg in nodens obesökta grannar sist i kön.', 'D': 'Om noden är målet: stoppa.',
            'E': 'Upprepa från det första uttaget så länge kön inte är tom.'}
DFS_STEG = {'A': 'Lägg nodens obesökta grannar överst i stacken.', 'B': 'Upprepa från det första uttaget så länge '
            'stacken inte är tom.', 'C': 'Lägg startnoden i stacken.', 'D': 'Ta ut den översta noden ur stacken.',
            'E': 'Om noden är målet: stoppa.'}


def ordningsuppgift(id_, namn, stegen, ratt, forkl):
    intro = p(f'Raderna nedan beskriver {namn}, men de står i fel ordning.') + bokstavslista(sorted(stegen.items()))
    return uppgift(id_, F_VAL, intro, [
        ordning('I vilken ordning ska raderna stå?', ratt,
                [step('Ordningen', ' → '.join(f'{k} ({stegen[k].rstrip(".").lower()})' for k in ratt) + '.'),
                 step('Varför', forkl)],
                'Vad måste finnas innan något kan tas ut? Vad görs med noden som tas ut?',
                papper='I vilken ordning ska raderna stå? Skriv bokstäverna.'),
    ], 'Börja med det som görs en gång innan sökningen startar.', ['procedur'], omr=OMR)


def alla():
    U = []
    U.append(hinkuppgift('0.45', 4, 3, True, 2, ['start', 'ett', 'kortast']))
    U.append(hinkuppgift('0.46', 5, 3, True, 4, ['fran', 'mal', 'kortast']))
    U.append(hinkuppgift('0.47', 3, 5, False, 4, ['antal', 'kortast']))
    U.append(hinkuppgift('0.48', 7, 4, True, 5, ['mal', 'antal', 'kortast']))
    U.append(uppgift('0.49', F_FORM, p('En bonde ska ta en varg, en get och ett kålhuvud över en flod. Båten rymmer '
                                       'bonden och en sak till. Vargen äter geten och geten äter kålen om bonden inte '
                                       'är med. Ett tillstånd beskriver vilka som står på vilken strand.'), [
        val('Vilket drag är tillåtet från starttillståndet?', [
            alt('Ta geten över', True, 'Vargen och kålen kan stå kvar tillsammans.'),
            alt('Ta vargen över', False, 'Då äter geten kålen.'),
            alt('Ta kålhuvudet över', False, 'Då äter vargen geten.'),
            alt('Åka över ensam', False, 'Då äter vargen geten, eller geten kålen.')],
            [step('Förbjudna tillstånd', 'Vargen och geten får inte vara ensamma, och inte heller geten och kålen. Bara '
                  'om geten följer med blir det som står kvar säkert.')],
            'Vilka par får inte lämnas ensamma?', papper='Vilket drag är tillåtet från starttillståndet? Motivera.'),
        tal('Hur många överfärder behövs som minst, räknat i båda riktningarna?', 7,
            [step('En kortaste lösning', 'Ta geten över, åk tillbaka, ta vargen över, ta geten tillbaka, ta kålhuvudet '
                  'över, åk tillbaka och ta geten över.'),
             step('Räkna', 'Det blir 7 överfärder.')],
            'Geten måste åka fram och tillbaka en gång.', niva='C', tn=3),
        val('Varför är tillståndet där vargen och geten står ensamma på en strand inte tillåtet?', [
            alt('Vargen äter geten', True, 'Därför ingår det tillståndet inte bland de tillåtna.'),
            alt('Båten blir för tung', False, 'Båten har inget med vem som står på stranden att göra.'),
            alt('Kålhuvudet försvinner', False, 'Det är geten som är i fara här.')],
            [step('Regeln', 'Vargen äter geten om bonden inte är med.')], 'Vad händer om bonden inte är med?'),
    ], 'Ett tillstånd är vilka som står på vilken strand och var båten är.', ['procedur', 'begrepp'], omr=OMR))
    U.append(brouppgift('0.50', ['Ali', 'Bea', 'Cem', 'Dina'], [1, 2, 5, 10], ['kostnad', 'tillbaka', 'total']))
    U.append(brouppgift('0.51', ['Emil', 'Fia', 'Gus', 'Hana'], [1, 3, 4, 6], ['total', 'vem']))
    U.append(uppgift('0.52', F_FORM, p('I 8-pusslet ligger åtta brickor och en tom ruta i ett rutnät med 3 · 3 rutor. '
                                       'Ett drag flyttar en bricka som ligger bredvid den tomma rutan in i den. Målet '
                                       'är att få brickorna i ordning. ' + MAL_TXT + ' Pilen i figuren visar ett drag: '
                                       'brickan 5 flyttas in i den tomma rutan.') + FIG8, [
        tal('Hur många drag finns när den tomma rutan ligger i mitten?', 4,
            [step('Grannar till mitten', 'Brickorna ovanför, nedanför, till vänster och till höger kan flyttas in.')],
            'Hur många brickor ligger bredvid den tomma rutan?'),
        tal('Hur många drag finns när den tomma rutan ligger i ett hörn?', 2,
            [step('Grannar till ett hörn', 'Bara två brickor ligger bredvid ett hörn.')],
            'Hur många brickor ligger bredvid den tomma rutan?'),
        tal('Hur många drag finns när den tomma rutan ligger mitt på en kant?', 3,
            [step('Grannar till en kantruta', 'Tre brickor ligger bredvid en ruta mitt på en kant.')],
            'Hur många brickor ligger bredvid den tomma rutan?'),
    ], 'Antalet drag är antalet brickor som ligger bredvid den tomma rutan.', ['begrepp'], omr=OMR))
    U.append(uppgift('0.53', F_FORM, p('I 8-pusslet flyttas en bricka som ligger bredvid den tomma rutan in i den. I '
                                       'läget till vänster ligger den tomma rutan i ett hörn.')
                     + svg8([[0, 1, 3], [4, 2, 6], [7, 5, 8]], titel='Till vänster ett läge där den tomma rutan ligger i '
                            'hörnet uppe till vänster. Till höger målläget med brickorna 1–8 i ordning.'), [
        tal('Hur många olika lägen kan nås med ett drag?', 2,
            [step('Från ett hörn', 'Två brickor ligger bredvid hörnet.')], 'Hur många brickor ligger bredvid hörnet?'),
        tal('Hur många nya lägen kan nås med två drag, om man inte flyttar tillbaka samma bricka?', 4,
            [step('Efter första draget', 'Den tomma rutan ligger mitt på en kant och har tre grannar.'),
             step('Andra draget', 'En av grannarna är brickan som just flyttades. Kvar blir 2 drag i var och en av de '
                  'två grenarna: 2 · 2 = 4.')],
            'Var ligger den tomma rutan efter det första draget?', niva='C', tn=3),
    ], 'Rita de två första nivåerna i sökträdet.', ['procedur'], omr=OMR))
    U.append(uppgift('0.54', F_FORM, p('En robot kan stå i varje ruta i ett rutnät med 4 rader och 6 kolumner utan '
                                       'väggar. Den kan flytta ett steg upp, ned, åt höger eller åt vänster. Den ska '
                                       'till rutan nere till höger.'), [
        tal('Hur många tillstånd finns?', 24, [step('Ett tillstånd per ruta', '4 · 6 = 24.')],
            'Vad beskriver ett tillstånd här?'),
        tal('Hur många handlingar finns när roboten står i ett hörn?', 2,
            [step('I ett hörn', 'Två av de fyra riktningarna leder utanför rutnätet.')], 'Vilka riktningar går ut ur rutnätet?'),
        val('Vilket är ett bra måltest?', [
            alt('Står roboten i rutan nere till höger?', True, 'Måltestet kontrollerar om ett tillstånd är målet.'),
            alt('Har roboten flyttat tio steg?', False, 'Antalet steg säger inte om roboten är framme.'),
            alt('Står roboten bredvid en kant?', False, 'Många rutor ligger vid en kant.'),
            alt('Har roboten flyttat åt höger?', False, 'Det är en handling, inte ett test av tillståndet.')],
            [step('Måltest', 'Ett måltest svarar ja eller nej på frågan om ett tillstånd är målet.')],
            'Vad ska vara sant när roboten är framme?'),
    ], 'Ett tillstånd är robotens ruta, och en handling är ett steg i en riktning.', ['begrepp'], omr=OMR))
    TERM = ['Tillstånd', 'Handling', 'Måltest', 'Vägkostnad']

    def begrepp(id_, sammanhang, exempel, ordn):
        bok = 'ABCD'
        ex = [exempel[k] for k in ordn]
        intro = (p(sammanhang + ' Para ihop begreppen med exemplen.') + (FIG8 if '8-pusslet' in sammanhang else '')
                 + bokstavslista([(str(i + 1), t) for i, t in enumerate(TERM)])
                 + bokstavslista([(bok[i], e) for i, e in enumerate(ex)]))
        ratt = [bok[ex.index(exempel[i])] for i in range(4)]
        return uppgift(id_, F_FORM, intro, [
            para('Vilket exempel, A–D, hör till varje begrepp 1–4?', ['1', '2', '3', '4'], ratt,
                 [step(f'{i + 1}. {t}', exempel[i]) for i, t in enumerate(TERM)],
                 'Ett tillstånd beskriver ett läge, en handling ändrar läget, måltestet avgör om man är framme och '
                 'vägkostnaden mäter vad vägen kostar.', tn=1, papper='Para ihop begreppen 1–4 med exemplen A–D.'),
        ], 'Varje exempel hör till exakt ett begrepp.', ['begrepp'], omr=OMR)
    U.append(begrepp('0.55', 'En navigationsapp ska hitta vägen från Jönköping till Göteborg.',
                     ['Den stad bilen befinner sig i', 'Köra vägen till en grannstad', 'Är bilen i Göteborg?',
                      'Den sammanlagda restiden längs vägen'], [3, 1, 0, 2]))
    U.append(begrepp('0.56', 'Ett program löser 8-pusslet, där en bricka bredvid den tomma rutan flyttas in i den tills '
                     'brickorna står i ordning.',
                     ['Hur brickorna ligger just nu', 'Flytta en bricka in i den tomma rutan',
                      'Står brickorna 1–8 i ordning?', 'Antalet drag'], [2, 0, 3, 1]))

    U.append(valuppgift('0.57', SCEN[0:3]))
    U.append(valuppgift('0.58', SCEN[3:6]))
    U.append(valuppgift('0.59', SCEN[6:9]))
    U.append(valuppgift('0.60', SCEN[9:12]))
    U.append(uppgift('0.61', F_VAL, p('En robot ska ta sig genom ett lager. Golvet är halt, så ibland hamnar roboten i en '
                                      'annan ruta än den försökte köra till.'), [
        val('Varför räcker det inte att räkna ut en hel väg i förväg och sedan följa den?', [
            alt('Roboten kan hamna fel, så den måste titta efter varje steg och planera om', True,
                'I en stokastisk miljö kan en handling ge ett annat resultat än planen räknar med.'),
            alt('Vägen blir för lång för att räknas ut', False, 'Problemet är inte längden utan att resultatet är osäkert.'),
            alt('BFS fungerar bara i labyrinter med väggar', False, 'Det är inte väggarna som är problemet.'),
            alt('Roboten har ingen kamera', False, 'Det står inget om kameran. Problemet är det hala golvet.')],
            [step('Stokastisk miljö', 'En plan räknar med att varje handling ger ett bestämt resultat. När golvet är '
                  'halt kan roboten hamna någon annanstans, och då stämmer resten av planen inte.')],
            'Vad händer med planen om roboten hamnar i fel ruta?', niva='A', tn=4,
            papper='Varför räcker det inte att räkna ut en hel väg i förväg och sedan följa den? Motivera.'),
        val('Vilken egenskap hos en miljö gör att minimax behövs i stället för A*?', [
            alt('Det finns en motståndare som väljer egna drag', True, 'Minimax räknar med att motståndaren väljer det som '
                'är sämst för dig.'),
            alt('Stegen kostar olika mycket', False, 'Det hanterar A*.'),
            alt('Miljön är kontinuerlig', False, 'Det avgör inte valet mellan A* och minimax.'),
            alt('Miljön är delvis observerbar', False, 'Både A* och minimax förutsätter oftast att allt syns.')],
            [step('Flera agenter som tävlar', 'A* letar efter en väg som agenten själv bestämmer. I ett spel väljer '
                  'motståndaren varannat drag.')],
            'Vem väljer dragen i ett spel?', niva='C', tn=3),
    ], 'Jämför vad sökmetoden förutsätter med hur miljön ser ut.', ['begrepp', 'resonemang'], omr=OMR))
    U.append(uppgift('0.62', F_VAL, p('I ett sökträd har varje nod lika många barn. Antalet barn kallas '
                                      'förgreningsfaktor. Roten ligger på djup 0.'), [
        tal('Förgreningsfaktorn är 3. Hur många noder finns på djup 4?', 81,
            [step('Varje nivå tredubblas', '3 · 3 · 3 · 3 = 3⁴ = 81.')], 'Hur många noder finns på djup 1 och djup 2?',
            tn=2),
        tal('Förgreningsfaktorn är 2. Hur många noder finns på djup 10?', 1024,
            [step('Varje nivå fördubblas', '2¹⁰ = 1 024.')], 'Fördubbla tio gånger.', tn=2),
        tal('Förgreningsfaktorn är 2. Hur många noder finns sammanlagt på djup 0–3?', 15,
            [step('Nivå för nivå', '1 + 2 + 4 + 8 = 15.')], 'Glöm inte roten.', niva='C', tn=3),
    ], 'Antalet noder på djup d är förgreningsfaktorn upphöjt till d.', ['procedur'], omr=OMR))
    U.append(uppgift('0.63', F_VAL, '', [
        val('I ett sökträd ligger målet på djup 2 längst till höger. Trädets vänstra gren är 1 000 nivåer djup. Vilken '
            'sökning hittar målet först?', [
            alt('BFS', True, 'BFS tar en nivå i taget och når djup 2 snabbt.'),
            alt('DFS (vänster gren först)', False, 'DFS går först ned genom alla 1 000 nivåerna i den vänstra grenen.'),
            alt('De hittar målet lika snabbt', False, 'DFS fastnar länge i den djupa grenen.')],
            [step('Nivå för nivå eller gren för gren', 'BFS undersöker djup 0, 1 och 2 innan den går djupare. DFS följer '
                  'den vänstra grenen ända ned först.')],
            'Vad gör DFS med den vänstra grenen?', niva='C', tn=3,
            papper='I ett sökträd ligger målet på djup 2 längst till höger. Trädets vänstra gren är 1 000 nivåer djup. '
                   'Vilken sökning hittar målet först, BFS eller DFS (vänster gren först)? Motivera.'),
        val('Kan DFS fastna för alltid i en graf om den inte sparar vilka noder den redan har besökt?', [
            alt('Ja, den kan gå runt i en slinga', True, 'Utan en lista över besökta noder kommer DFS tillbaka till samma '
                'noder om och om igen.'),
            alt('Nej, DFS stannar alltid', False, 'I en graf med slingor kan DFS gå runt i all oändlighet.'),
            alt('Nej, bara BFS kan fastna', False, 'Båda behöver hålla reda på besökta noder i en graf med slingor.')],
            [step('Slingor', 'En graf kan ha vägar som leder tillbaka till samma nod. Utan att spara besökta noder vet '
                  'DFS inte att den redan har varit där.')],
            'Vad händer i slingan A–B–C–A?', niva='C', tn=3,
            papper='Kan DFS fastna för alltid i en graf om den inte sparar vilka noder den redan har besökt? Motivera.'),
        val('Varför behöver BFS mycket mer minne än DFS i ett brett träd?', [
            alt('BFS sparar en hel nivå i kön, DFS bara grenen den följer', True,
                'En nivå i ett brett träd kan innehålla väldigt många noder.'),
            alt('BFS undersöker fler noder än som finns i trädet', False, 'Ingen sökning undersöker fler noder än som finns.'),
            alt('DFS sparar ingenting', False, 'DFS sparar noderna längs den gren den följer.'),
            alt('BFS använder en stack', False, 'BFS använder en kö.')],
            [step('Vad som sparas', 'BFS måste spara alla noder på nästa nivå innan den kan gå vidare. DFS sparar bara '
                  'vägen från roten till noden den står i, och grannarna längs den.')],
            'Vad ligger i kön när BFS har kommit till djup 5?', niva='C', tn=3,
            papper='Varför behöver BFS mycket mer minne än DFS i ett brett träd? Motivera.'),
    ], 'Jämför hur BFS och DFS väljer nästa nod.', ['begrepp', 'resonemang'], omr=OMR))
    U.append(uppgift('0.64', F_VAL, p('Alla steg kostar lika mycket, om inget annat sägs.'), [
        val('Hittar BFS alltid en väg med färst steg, om det finns en väg?', [
            alt('Ja', True, 'BFS tar ut noderna i ordning efter antal steg från start.'),
            alt('Nej', False, 'BFS når alla noder på avstånd 1 före avstånd 2, och så vidare. Den första vägen till målet '
                'är därför kortast.')],
            [step('Nivå för nivå', 'BFS tar ut noderna i ordning efter avstånd från start.')], 'I vilken ordning tar BFS ut '
            'noderna?', papper='Hittar BFS alltid en väg med färst steg, om det finns en väg? Motivera.'),
        val('Hittar DFS alltid en väg med färst steg?', [
            alt('Nej', True, 'DFS följer en gren så långt det går och kan hitta en lång väg först.'),
            alt('Ja', False, 'DFS stoppar vid första vägen den hittar, och den kan vara lång.')],
            [step('Gren för gren', 'DFS följer en gren ända ned innan den prövar nästa. Den första vägen kan vara en omväg.')],
            'Vad gör DFS om den första grenen är en omväg?', papper='Hittar DFS alltid en väg med färst steg? Motivera.'),
        val('Stegen kostar nu olika mycket. Hittar A* alltid den billigaste vägen om h aldrig överskattar?', [
            alt('Ja', True, 'En heuristik som aldrig överskattar gör att A* inte missar en billigare väg.'),
            alt('Nej', False, 'Med en heuristik som aldrig överskattar hittar A* den billigaste vägen.')],
            [step('Optimal med en tillåten heuristik', 'När h aldrig överskattar kan A* inte ta ut målet innan en '
                  'billigare väg har undersökts.')],
            'Vad betyder det att h aldrig överskattar?', niva='C', tn=3,
            papper='Stegen kostar nu olika mycket. Hittar A* alltid den billigaste vägen om h aldrig överskattar? Motivera.'),
    ], 'Tänk på i vilken ordning sökningen tar ut noderna.', ['begrepp'], omr=OMR))
    U.append(ordningsuppgift('0.65', 'BFS', BFS_STEG, ['B', 'A', 'D', 'C', 'E'],
                             'Startnoden läggs in en gång. Sedan tas den första noden ut, testas mot målet och får lägga '
                             'in sina grannar sist i kön, om och om igen.'))
    U.append(ordningsuppgift('0.66', 'DFS med en stack', DFS_STEG, ['C', 'D', 'E', 'A', 'B'],
                             'Startnoden läggs i stacken. Sedan tas den översta noden ut, testas mot målet och får lägga '
                             'sina grannar överst, om och om igen.'))
    U.append(uppgift('0.67', F_VAL, p('En elev har skrivit en BFS men gjort tre olika fel i tre versioner av programmet.'), [
        val('I den första versionen tar programmet alltid ut den senast inlagda noden. Vilken sökning blir det?', [
            alt('DFS', True, 'Den senast inlagda noden först är en stack, och det ger DFS.'),
            alt('BFS', False, 'BFS tar ut den nod som lades in först.'),
            alt('A*', False, 'A* tar ut noden med lägst f(n).')],
            [step('Stack i stället för kö', 'Senast in, först ut är en stack. Då följer sökningen en gren i taget, '
                  'som DFS.')],
            'Vilken datastruktur tar ut det senast inlagda först?', tn=2),
        val('I den andra versionen läggs grannarna först i kön i stället för sist. Vilken sökning blir det?', [
            alt('DFS', True, 'Nya noder först betyder att de nyaste tas ut först, alltså som en stack.'),
            alt('BFS', False, 'BFS lägger nya noder sist, så att de äldsta tas ut först.'),
            alt('Ingen sökning alls', False, 'Programmet söker fortfarande, men i en annan ordning.')],
            [step('Kön blir en stack', 'Om nya noder läggs först tas de ut före de äldre. Det är samma sak som en stack.')],
            'Vilka noder tas ut först om nya noder läggs först?', niva='C', tn=3),
        val('I den tredje versionen sparas inte vilka noder som redan är besökta. Grafen har slingan A–B–C–A. Vad händer?', [
            alt('Samma noder läggs in om och om igen, och sökningen kan gå runt i slingan', True,
                'Utan en lista över besökta noder vet programmet inte att det redan har varit i A.'),
            alt('Programmet hittar målet snabbare', False, 'Det blir mer arbete, inte mindre.'),
            alt('Ingenting, BFS behöver inte spara besökta noder', False, 'I en graf med slingor behövs listan.')],
            [step('Slingan', 'Från A läggs B in, från B läggs C in, och från C läggs A in igen, och så vidare.')],
            'Vad händer när C lägger in sina grannar?', niva='C', tn=3,
            papper='I den tredje versionen sparas inte vilka noder som redan är besökta. Grafen har slingan A–B–C–A. Vad '
                   'händer? Motivera.'),
    ], 'Jämför varje fel med hur BFS ska fungera: kö, nya noder sist och en lista över besökta noder.', ['begrepp'],
        omr=OMR))

    return U


IDS = [f'0.{i}' for i in range(45, 68)]


def main():
    skriv = '--skriv' in sys.argv
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    nya = alla()
    assert [u['id'] for u in nya] == IDS, [u['id'] for u in nya]
    bank = [u for u in bank if u['id'] not in IDS] + nya
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    print(f'{len(nya)} uppgifter, {sum(len(u["spelDelar"]) for u in nya)} delkort. Ändrad: {ut != src}')
    if skriv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
