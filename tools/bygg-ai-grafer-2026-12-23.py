"""AI-banken 2026-12-23: BFS och DFS i grafer med slingor, A* i grafer med fågelvägen som h(n).

Användaren frågade vilka uppgifter som saknas i sökalgoritmerna och valde ”Bygg punkt 1 och 2”:
1. BFS och DFS i grafer med slingor, där sökningen måste hålla reda på besökta noder (1.109–1.119).
2. A* i grafer med kostnader på kanterna och h(n) vid noderna, till exempel fågelvägen mellan orter (2.189–2.198).

Varje uppgift har ett eget sammanhang (tunnelbana, rykte i en by, flyg, museum, grotta, datornät, fjällstugor, tåg,
skärgård, lager, ambulans …). Svaren räknas fram med tools/ai_grafsok.py och jämförs med de handskrivna facit:
skriptet stoppar om de skiljer sig. Fågelvägen räknas ur figurens koordinater, och ai_grafsok kontrollerar att ingen
väg är kortare än fågelvägen och att h(n) aldrig överskattar. Graferna är valda så att två noder i kön aldrig har samma
lägsta f(n), så ingen regel vid lika värden behövs.

Nivåer: E med träningsnivå 1–2 för ett steg eller en kort körning, C (3) för en hel körning, en billigare väg som
ersätter en dyrare eller ett resonemang. Kör sedan bygg-ai-omgruppering-2026-11-11.py, bygg-ai-efterbearbetning och
bygg-ai-nivaer-2026-11-11.py. Idempotent; torrkörning utan --skriv. Test: tools/ai-grafer-2026-12-23.test.js.
"""
import importlib.util
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ai_grafsok import Graf, astar, bfs, bfs_utan_kontroll, dfs, dfs_utan_minne, svg  # noqa: E402

_spec = importlib.util.spec_from_file_location('am', os.path.join(HERE, 'bygg-ai-agenter-miljoer-2026-12-01.py'))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)
p, step, alt, val, bas, uppgift, bokstaver = M.p, M.step, M.alt, M.val, M.bas, M.uppgift, M.bokstaver
BANK = os.path.join(HERE, '..', 'uppgifterai.js')
F_BFS, F_DFS = 'BFS i träd och grafer', 'DFS i träd och grafer'
F_ASTAR, F_GIRIG = 'A* steg för steg', 'Girig bäst först jämfört med A*'
KG_ORD = 'Skriv bokstäverna i ordning, åtskilda med kommatecken.'


def tal(fraga, svar, steg, led, niva='E', tn=1, papper=None, enhet=None):
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'numeriskt', 'rättSvar': svar, 'tolerans': 0, 'svarFormat': 'numeriskt', 'svarEnhet': enhet}
    return dict(d=d, steg=steg, svar=f'{svar}' + (f' {enhet}' if enhet else '') + '.', papper=papper or fraga)


def mangd(sort, fraga, ratt, steg, led, **kw):
    """Bokstavslista i valfri ordning. Svaret får ett substantiv (”Rummen C och D.”), så att det inte liknar
    flervalsbokstäver på papper."""
    x = bokstaver(fraga, ratt, steg, led, **kw)
    x['svar'] = f'{sort} {x["svar"]}'
    return x


def ordning(fraga, ratt, steg, led, niva='E', tn=2, papper=None, kg=KG_ORD):
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'kort_text', 'rättSvar': ', '.join(ratt), 'tolerans': None, 'svarFormat': 'namnordning',
         'svarEnhet': None, 'kgInstruktion': kg}
    return dict(d=d, steg=steg, svar=', '.join(ratt) + '.', papper=papper or fraga)


def vag_och_langd(fraga, vag, langd, enhet, steg, led, niva='C', tn=3, papper=None):
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'flera_delar', 'rättSvar': [', '.join(vag), langd], 'tolerans': [None, 0],
         'svarFormat': ['namnordning', 'numeriskt'], 'svarEnhet': [None, enhet],
         'svarEtiketter': ['Vägen', f'Längd ({enhet})' if enhet != 'min' else 'Restid (min)'], 'svarsstruktur': 'ordnad',
         'kgInstruktion': 'Skriv vägen med bokstäverna i ordning, åtskilda med kommatecken, från start till mål.'}
    return dict(d=d, steg=steg, svar=' → '.join(vag) + f', {langd} {enhet}.', papper=papper or fraga)


def fvarden(fraga, noder, varden, steg, led, niva='E', tn=1, papper=None):
    n = len(noder)
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'flera_delar', 'rättSvar': list(varden), 'tolerans': [0] * n, 'svarFormat': ['numeriskt'] * n,
         'svarEnhet': [None] * n, 'svarEtiketter': [f'f({x})' for x in noder], 'svarsstruktur': 'ordnad'}
    svar = ', '.join(f'f({x}) = {v}' for x, v in zip(noder, varden))
    return dict(d=d, steg=steg, svar=svar + '.', papper=papper or fraga)


def titel(g, sort):
    noder = [n for n in g.pos if n not in (g.start, g.mal)]
    t = f'{sort} med {g.start}, ' + ', '.join(noder)
    t += f' och målet {g.mal}.' if g.mal else '.'
    t += ' Kanter: ' + g.kantlista() + '.'
    if g.h:
        t += ' h: ' + ', '.join(f'{n} {g.h[n]}' for n in g.pos) + '.'
    return t


def bfs_vag(far, mal):
    v = [mal]
    while far[v[0]]:
        v.insert(0, far[v[0]])
    return v


def figur(g, sort, **kw):
    return svg(g, titel(g, sort), **kw)


# ======================================================================================== 1. BFS i grafer med slingor

def u_tunnelbana():
    g = Graf({'S': (40, 150), 'A': (130, 150), 'B': (200, 60), 'C': (260, 150), 'D': (320, 60), 'E': (390, 150),
              'F': (320, 240), 'G': (200, 240), 'M': (480, 150)},
             [('S', 'A'), ('A', 'B'), ('A', 'C'), ('A', 'G'), ('B', 'D'), ('C', 'E'), ('D', 'E'), ('E', 'F'),
              ('F', 'G'), ('E', 'M')], mal='M')
    ut, inl, far, _ = bfs(g, 'M')
    assert inl['A'] == ['B', 'C', 'G'] and far['E'] == 'C'
    assert ut == ['S', 'A', 'B', 'C', 'G', 'D', 'E', 'F', 'M'] and bfs_vag(far, 'M') == ['S', 'A', 'C', 'E', 'M']
    intro = figur(g, 'Tunnelbanenät') + p(
        'Kartan visar ett tunnelbanenät. En reseapp söker en resa från S till M med så få delsträckor mellan '
        'intilliggande stationer som möjligt. Den använder BFS (grannar i bokstavsordning), och en station som redan har '
        'lagts in i kön läggs inte in igen.')
    return uppgift('1.109', F_BFS, intro, [
        mangd('Stationerna', 'Vilka stationer läggs in i kön när A tas ut?', ['B', 'C', 'G'],
                  [step('A:s grannar är B, C, G och S', 'S har redan tagits ut. B, C och G är nya och läggs in i '
                        'bokstavsordning.')],
                  'Vilka stationer ligger bredvid A, och vilken av dem har redan varit i kön?', tn=1),
        val('När D tas ut ligger E redan i kön. Vilken station lade in E?', [
            alt('Stationen C', True, 'C togs ut före D och lade in E, som var ny då.'),
            alt('Stationen D', False, 'E fanns redan i kön när D togs ut, så D lägger inte in E en gång till.'),
            alt('Stationen F', False, 'F tas ut först efter E, så F kan inte ha lagt in E.'),
            alt('Stationen A', False, 'A ligger inte bredvid E. A lade in B, C och G.')],
            [step('Kön efter A', 'Kön är B, C, G. B tas ut och lägger in D, så kön blir C, G, D.'),
             step('C tas ut före D', 'C:s grannar är A och E. A har redan tagits ut, så C lägger in E.'),
             step('När D tas ut', 'D:s grannar B och E finns redan i sökningen, så D lägger inte in något.')],
            'Skriv upp kön efter varje uttag. Vilken av E:s grannar tas ut först?', tn=2),
        ordning('I vilken ordning tas stationerna ut ur kön, fram till och med M?', ut,
                [step('S och A', 'S lägger in A. A lägger in B, C och G.'),
                 step('B, C och G', 'B lägger in D, C lägger in E och G lägger in F. Kön är nu D, E, F.'),
                 step('D, E och F', 'D har inga nya grannar. E lägger in M. F:s grannar E och G har redan varit i '
                      'kön.'),
                 step('Sist M', 'M tas ut och sökningen stoppar.')],
                'Ringen gör att flera stationer kan nås från två håll. Lägg bara in en station första gången den '
                'hittas.'),
        tal('Hur många delsträckor har resan som BFS hittar?', 4,
            [step('Följ vem som lade in vem, bakåt från M', 'M lades in av E, E av C, C av A och A av S. Resan är '
                  'S → A → C → E → M.'),
             step('Räkna delsträckorna', '5 stationer ger 4 delsträckor.')],
            'Vilken station lade in M i kön, och vilken lade in den stationen?', tn=2),
    ], 'Linjen genom C är en genväg. Håll reda på vilka stationer som redan har lagts in i kön.',
        ['procedur', 'begrepp'], omr='bfs')


def u_rykte():
    g = Graf({'S': (50, 140), 'A': (160, 50), 'B': (160, 140), 'C': (160, 230), 'D': (280, 50), 'E': (280, 140),
              'F': (280, 230), 'M': (400, 140)},
             [('S', 'A'), ('S', 'B'), ('S', 'C'), ('A', 'B'), ('A', 'D'), ('B', 'E'), ('C', 'E'), ('C', 'F'),
              ('D', 'M'), ('E', 'M'), ('F', 'M')], mal='M')
    ut, inl, far, _ = bfs(g, 'M')
    niva2 = sorted(inl['A'] + inl['B'] + inl['C'])
    assert niva2 == ['D', 'E', 'F'] and far['E'] == 'B' and len(bfs_vag(far, 'M')) - 1 == 3
    intro = figur(g, 'Hus i en by') + p(
        'Grafen visar vilka hus i en by som ligger granne med varandra. Familjen i S hör ett rykte på måndagen. Varje '
        'dag berättar alla som har hört ryktet för sina grannar. Spridningen följs med BFS (grannar i bokstavsordning), '
        'och ett hus som redan har lagts in i kön läggs inte in igen.')
    return uppgift('1.110', F_BFS, intro, [
        mangd('Husen', 'Vilka hus får höra ryktet på onsdagen?', niva2,
                  [step('Tisdag', 'S:s grannar A, B och C hör ryktet.'),
                   step('Onsdag', 'A berättar för D, B för E och C för F. A och B är grannar, men båda har redan hört '
                        'ryktet.')],
                  'Vilka hus ligger två steg från S men inte ett steg?', tn=1),
        val('Huset E ligger granne med både B och C. Vilket hus lägger in E i kön?', [
            alt('Huset B', True, 'B tas ut före C och lägger in E, som då är ny.'),
            alt('Huset C', False, 'C tas ut efter B. Då finns E redan i kön.'),
            alt('Både B och C', False, 'Ett hus läggs in i kön bara en gång. B hinner först.'),
            alt('Huset S', False, 'S ligger inte granne med E.')],
            [step('Kön efter S', 'S lägger in A, B och C i bokstavsordning.'),
             step('B före C', 'B tas ut före C och lägger in E. När C tas ut ligger E redan i kön.')],
            'Vilket av husen B och C tas ut först ur kön?', tn=2),
        tal('Hur många dagar efter måndagen får familjen i M höra ryktet?', 3,
            [step('Följ ryktet bakåt från M', 'M lades in av D, D av A och A av S.'),
             step('Räkna stegen', 'Vägen S → A → D → M har 3 steg. Varje steg tar en dag, så M hör ryktet på '
                  'torsdagen.')],
            'Hur många grannsteg från S ligger M?', tn=2),
    ], 'BFS undersöker husen lager för lager: först grannarna till S, sedan deras grannar.',
        ['procedur', 'begrepp'], omr='bfs')


def u_flyg():
    g = Graf({'S': (50, 150), 'A': (150, 60), 'B': (150, 240), 'C': (270, 150), 'D': (270, 40), 'E': (380, 240),
              'M': (470, 120)},
             [('S', 'A'), ('S', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C'), ('B', 'E'), ('C', 'M'), ('D', 'M'),
              ('E', 'M')], mal='M')
    ut, inl, far, _ = bfs(g, 'M')
    assert ut == ['S', 'A', 'B', 'C', 'D', 'E', 'M'] and bfs_vag(far, 'M') == ['S', 'A', 'C', 'M']
    tre = [v for v in itertools.permutations([n for n in g.pos if n not in 'SM'], 2)
           if all(b in g.gr[a] for a, b in zip(('S',) + v, v + ('M',)))]
    assert len(tre) == 4
    intro = figur(g, 'Flyglinjer') + p(
        'Kartan visar flyglinjer mellan flygplatser. En resebyrå söker en resa från S till M med så få flygningar som '
        'möjligt. Den använder BFS (grannar i bokstavsordning), och en flygplats som redan har lagts in i kön läggs '
        'inte in igen.')
    return uppgift('1.111', F_BFS, intro, [
        ordning('I vilken ordning tas flygplatserna ut ur kön, fram till och med M?', ut,
                [step('S lägger in A och B', 'A och B är S:s grannar i bokstavsordning.'),
                 step('A och B', 'A lägger in C och D. B lägger bara in E, eftersom C redan finns i kön.'),
                 step('C, D och E', 'C lägger in M. D och E har inga nya grannar, för M finns redan i kön.'),
                 step('Sist M', 'M tas ut och sökningen stoppar.')],
                'C kan nås både från A och från B. Vem hinner lägga in C först?'),
        ordning('Vilken resa hittar BFS?', bfs_vag(far, 'M'),
                [step('Följ vem som lade in vem, bakåt från M', 'M lades in av C, C av A och A av S.')],
                'Vilken flygplats lade in M i kön?', kg='Skriv flygplatserna i ordning från S till M, åtskilda med '
                'kommatecken.'),
        tal('Hur många olika resor från S till M har exakt tre flygningar?', 4,
            [step('Resor via A', 'S → A → C → M och S → A → D → M.'),
             step('Resor via B', 'S → B → C → M och S → B → E → M.'),
             step('BFS hittar en av dem', 'Alla fyra är lika korta. BFS hittar den som går genom flygplatserna som '
                  'kommer först i bokstavsordning.')],
            'Börja med S:s grannar A och B. Vilka vägar går vidare till M med två flygningar till?', niva='C', tn=3),
    ], 'BFS undersöker alla flygplatser en flygning bort innan den går vidare till två flygningar bort.',
        ['procedur', 'resonemang'], omr='bfs')


def u_museum():
    g = Graf({'S': (50, 60), 'A': (170, 60), 'B': (290, 60), 'C': (50, 190), 'D': (170, 190), 'E': (290, 190),
              'M': (410, 190)},
             [('S', 'A'), ('S', 'C'), ('A', 'B'), ('A', 'D'), ('B', 'E'), ('C', 'D'), ('D', 'E'), ('E', 'M')], mal='M')
    ut, inl, far, _ = bfs(g, 'M')
    assert ut == ['S', 'A', 'C', 'B', 'D', 'E', 'M'] and inl['C'] == []
    assert bfs_vag(far, 'M') == ['S', 'A', 'B', 'E', 'M']
    intro = figur(g, 'Rum i ett museum') + p(
        'Bilden visar rummen i ett museum. Rummen är noder och dörrarna kanter. En guiderobot ska ta sig från entrén S '
        'till kaféet M genom så få dörrar som möjligt. Den söker med BFS (grannar i bokstavsordning), och ett rum som '
        'redan har lagts in i kön läggs inte in igen.')
    return uppgift('1.112', F_BFS, intro, [
        val('Vilket rum tas ut ur kön direkt efter C?', [
            alt('Rummet B', True, 'B lades in av A före D och står först i kön när C har tagits ut.'),
            alt('Rummet D', False, 'D lades in efter B, så B tas ut först.'),
            alt('Rummet E', False, 'E har ännu inte lagts in i kön. Det gör B när B tas ut.'),
            alt('Rummet A', False, 'A har redan tagits ut, direkt efter S.')],
            [step('Kön efter S och A', 'S lägger in A och C. A lägger in B och D. Kön är C, B, D.'),
             step('C tas ut', 'Därefter står B först i kön.')],
            'Skriv upp kön efter varje uttag. Vad står först i kön när C har tagits ut?', tn=2),
        val('Varför lägger C inte in något rum i kön?', [
            alt('C:s grannar S och D har redan lagts in i kön', True,
                'S tas ut först och D läggs in av A. Därför är ingen av C:s grannar ny.'),
            alt('C är en återvändsgränd', False, 'C har två dörrar, till S och till D. Rummet är ingen återvändsgränd.'),
            alt('BFS lägger bara in grannar till rum på vägen till målet', False,
                'BFS vet inte vilken väg som leder till målet. Den lägger in alla nya grannar.'),
            alt('C ligger längre från kaféet än D', False,
                'BFS bryr sig inte om avståndet till målet, bara om grannen redan har lagts in.')],
            [step('C:s grannar', 'C har dörrar till S och D.'),
             step('Båda finns redan', 'S var det första rummet, och D lades in av A innan C togs ut.')],
            'Vilka rum har dörr till C, och när lades de in i kön?', niva='C', tn=3),
        tal('Hur många dörrar går roboten igenom på vägen som BFS hittar?', 4,
            [step('Bakåt från M', 'M lades in av E, E av B, B av A och A av S. Vägen är S → A → B → E → M.'),
             step('Räkna dörrarna', '5 rum ger 4 dörrar.')],
            'Vilket rum lade in kaféet M i kön? Följ sedan kedjan bakåt till S.', tn=2),
    ], 'Två vägar leder runt till E. BFS tar ut rummen i den ordning de lades in i kön.',
        ['procedur', 'begrepp'], omr='bfs')


def u_utan_kontroll():
    g = Graf({'S': (50, 120), 'A': (170, 40), 'B': (170, 200), 'C': (290, 120), 'M': (400, 120)},
             [('S', 'A'), ('S', 'B'), ('A', 'B'), ('A', 'C'), ('B', 'C'), ('C', 'M')], mal='M')
    steg3 = bfs_utan_kontroll(g, 3)
    assert steg3[1] == ('A', ['B', 'B', 'C', 'S']) and len(steg3[2][1]) == 6
    assert bfs(g, 'M')[3][3] == ['C']  # med kontrollen ligger bara C i kön efter tre uttag
    intro = figur(g, 'Graf') + p(
        'En elev har programmerat BFS (grannar i bokstavsordning) men glömt en kontroll. Programmet lägger in alla '
        'grannar i kön, även noder som redan har lagts in eller tagits ut.')
    return uppgift('1.113', F_BFS, intro, [
        mangd('Noderna', 'Vilka noder läggs in i kön när A tas ut?', ['B', 'C', 'S'],
                  [step('A:s grannar', 'A är granne med B, C och S. Utan kontrollen läggs alla tre in, även S som '
                        'redan har tagits ut och B som redan ligger i kön.')],
                  'Utan kontrollen läggs varje granne in. Vilka grannar har A?', tn=2),
        tal('Hur många noder ligger i kön efter att S, A och B har tagits ut?', 6,
            [step('Efter S', 'Kön är A, B.'),
             step('Efter A', 'A lägger in B, C och S. Kön är B, B, C, S.'),
             step('Efter B', 'B lägger in A, C och S. Kön är B, C, S, A, C, S, alltså 6 noder.'),
             step('Jämför med kontrollen', 'Med kontrollen hade bara C legat i kön.')],
            'Skriv upp hela kön efter varje uttag. Varje uttagen nod lägger in alla sina grannar sist.',
            niva='C', tn=3),
        val('Hittar programmet ändå målet M?', [
            alt('Ja, men samma noder läggs in och tas ut många gånger', True,
                'BFS tar ut noderna i tur och ordning, så M nås till slut. Men kön växer, och arbetet blir onödigt '
                'stort.'),
            alt('Nej, det fastnar i slingan mellan S, A och B', False,
                'BFS följer inte en slinga på djupet. Kön tas i tur och ordning, och till slut står M först.'),
            alt('Ja, och det gör lika mycket arbete som med kontrollen', False,
                'Utan kontrollen läggs samma noder in flera gånger. Kön blir mycket längre.'),
            alt('Nej, kön blir tom innan M hittas', False,
                'Kön blir aldrig tom, eftersom varje uttag lägger in alla grannar igen.')],
            [step('Lager för lager', 'Noderna tas ut i den ordning de lades in. M ligger tre kanter från S, så M läggs '
                  'in när C tas ut första gången och tas ut lite senare.'),
             step('Priset', 'Kön växer snabbt, och samma noder tas ut om och om igen. Kontrollen behövs för att slippa '
                  'det onödiga arbetet.')],
            'Kön tas fortfarande i tur och ordning. Kommer M till slut först i kön?', niva='C', tn=3,
            papper='Hittar programmet ändå målet M? Motivera.'),
    ], 'Jämför med vanlig BFS, där en nod som redan har lagts in i kön inte läggs in igen.',
        ['procedur', 'resonemang'], omr='bfs')


def u_byar():
    g = Graf({'S': (50, 140), 'A': (150, 50), 'B': (150, 230), 'C': (260, 140), 'D': (260, 30), 'E': (370, 230),
              'F': (370, 50), 'M': (470, 140)},
             [('S', 'A'), ('S', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C'), ('B', 'E'), ('C', 'F'), ('D', 'F'),
              ('E', 'M'), ('F', 'M')], mal='M')
    ut, inl, far, koer = bfs(g, 'M')
    assert koer[ut.index('C') + 1] == ['D', 'E', 'F'] and bfs_vag(far, 'M') == ['S', 'B', 'E', 'M']
    intro = figur(g, 'Cykelvägar mellan byar') + p(
        'Kartan visar cykelvägar mellan byar. Ett program söker en väg från S till M med så få cykelvägar som möjligt. '
        'Det använder BFS (grannar i bokstavsordning), och en by som redan har lagts in i kön läggs inte in igen.')
    return uppgift('1.114', F_BFS, intro, [
        ordning('Vilka byar ligger i kön precis efter att C har tagits ut?', ['D', 'E', 'F'],
                [step('Fram till C', 'S lägger in A och B. A lägger in C och D. B lägger bara in E, eftersom C redan '
                      'finns i kön. Kön är C, D, E.'),
                 step('C tas ut', 'C:s grannar är A, B och F. Bara F är ny och läggs sist i kön.')],
                'Skriv upp kön efter varje uttag. Nya byar läggs sist i kön.',
                kg='Skriv byarna i den ordning de står i kön, åtskilda med kommatecken.',
                papper='Vilka byar ligger i kön precis efter att C har tagits ut? Skriv dem i den ordning de står i '
                       'kön.'),
        ordning('Vilken väg hittar BFS?', bfs_vag(far, 'M'),
                [step('Bakåt från M', 'M lades in av E, E av B och B av S.')],
                'Vilken by lade in M i kön?', kg='Skriv byarna i ordning från S till M, åtskilda med kommatecken.'),
        val('Vägen S → A → C → F → M undersöks också. Varför blir den inte BFS:s väg?', [
            alt('Den har fyra cykelvägar, och BFS når M med tre', True,
                'BFS tar ut byarna lager för lager. M läggs in av E på tre cykelvägars avstånd innan F hinner '
                'tas ut.'),
            alt('A kommer först i bokstavsordning', False,
                'Bokstavsordningen avgör bara vem som läggs in först i varje lager. M nås ändå först via E.'),
            alt('Cykelvägarna är längre i km', False, 'BFS räknar inte längden på vägarna, bara hur många de är.'),
            alt('F läggs aldrig in i kön', False, 'F läggs in av C, men då har E redan lagt in M.')],
            [step('Lager för lager', 'E ligger två cykelvägar från S och F tre. E tas därför ut före F.'),
             step('M läggs in av E', 'När F tas ut finns M redan i kön och läggs inte in igen.')],
            'Hur många cykelvägar från S ligger E och F?', niva='C', tn=3,
            papper='Vägen S → A → C → F → M undersöks också. Varför blir den inte BFS:s väg?'),
    ], 'BFS tar ut byarna lager för lager. Den första vägen som når M har därför färst cykelvägar.',
        ['procedur', 'resonemang'], omr='bfs')


# ======================================================================================== 1. DFS i grafer med slingor

def u_grotta():
    g = Graf({'S': (50, 140), 'A': (160, 50), 'B': (280, 50), 'C': (160, 230), 'D': (280, 140), 'E': (280, 230),
              'F': (400, 50), 'M': (400, 230)},
             [('S', 'A'), ('S', 'C'), ('A', 'B'), ('A', 'D'), ('B', 'F'), ('C', 'D'), ('C', 'E'), ('D', 'E'),
              ('E', 'M')], mal='M')
    ordn, vag, backar = dfs(g, 'M')
    assert ordn == ['S', 'A', 'B', 'F', 'D', 'C', 'E', 'M'] and vag == ['S', 'A', 'D', 'C', 'E', 'M']
    assert backar[0] == 'F'
    intro = figur(g, 'Grotta') + p(
        'En robot utforskar en grotta. Grottrummen är noder och gångarna kanter. Roboten letar efter M med DFS '
        '(grannar i bokstavsordning) och går aldrig in i ett rum den redan har besökt.')
    return uppgift('1.115', F_DFS, intro, [
        val('I vilket rum vänder roboten första gången och går tillbaka?', [
            alt('Rummet F', True, 'F:s enda granne är B, som redan är besökt. Roboten måste vända.'),
            alt('Rummet B', False, 'Roboten går tillbaka genom B, men först har den vänt i F.'),
            alt('Rummet D', False, 'Från D finns obesökta grannar, C och E.'),
            alt('Rummet C', False, 'Från C finns den obesökta grannen E.')],
            [step('Djupet först', 'S → A → B → F. A kommer före C och B före D i bokstavsordning.'),
             step('F är en återvändsgränd', 'F:s enda granne B är redan besökt.')],
            'Följ den första grannen i bokstavsordning så långt det går. Var tar det stopp?', tn=2),
        ordning('I vilken ordning besöker roboten rummen, fram till och med M?', ordn,
                [step('Från S till F', 'S → A → B → F.'),
                 step('Tillbaka till A', 'F och B har inga obesökta grannar. Roboten går tillbaka till A och vidare '
                      'till D.'),
                 step('D, C och E', 'D:s grannar är A, C och E. C kommer först. Från C går roboten till E, eftersom D '
                      'redan är besökt.'),
                 step('E till M', 'E:s grannar C och D är besökta, så roboten går till M.')],
                'När roboten vänder går den tillbaka till det senaste rummet som har en obesökt granne.'),
        mangd('Rummen', 'När roboten kommer till E, vilka av E:s grannar har den redan besökt?', ['C', 'D'],
                  [step('E:s grannar', 'E är granne med C, D och M.'),
                   step('Redan besökta', 'Roboten har varit i D och kom till E från C.')],
                  'Vilka rum har roboten varit i innan den når E?', tn=2),
        tal('Hur många gångar har vägen som DFS hittar?', 5,
            [step('Stryk återvändsgränderna B och F', 'B och F ingår inte, eftersom roboten vände där. Vägen är S → A → D → C → E → M.'),
             step('Räkna gångarna', '6 rum ger 5 gångar.')],
            'Rummen där roboten vände ingår inte i vägen. Vilka rum blir kvar?', tn=2),
    ], 'Slingan A, D, C och S gör att samma rum kan nås från flera håll. Roboten hoppar över rum den redan har besökt.',
        ['procedur', 'begrepp'], omr='dfs')


def u_tre_versioner():
    g = Graf({'S': (50, 130), 'A': (160, 130), 'B': (260, 40), 'C': (360, 130), 'D': (260, 220), 'M': (470, 130)},
             [('S', 'A'), ('A', 'B'), ('A', 'D'), ('B', 'C'), ('C', 'D'), ('C', 'M')], mal='M')
    v1 = ['S']
    for _ in range(5):
        v1.append(g.grannar(v1[-1])[0])
    assert v1 == ['S', 'A', 'B', 'A', 'B', 'A']
    v2 = dfs_utan_minne(g, 9)
    assert v2 == ['S', 'A', 'B', 'C', 'D', 'A', 'B', 'C', 'D']
    ordn, vag, _ = dfs(g, 'M')
    assert ordn == ['S', 'A', 'B', 'C', 'D', 'M']
    intro = figur(g, 'Graf') + p(
        'Grafen söks igenom med DFS (grannar i bokstavsordning). Tre versioner av programmet minns olika mycket om var '
        'det har varit.')
    kg2 = 'Skriv noderna i ordning, åtskilda med kommatecken. Samma nod kan stå flera gånger.'
    return uppgift('1.116', F_DFS, intro, [
        ordning('Version 1 minns ingenting och går alltid till sin första granne i bokstavsordning. Vilka är de sex '
                'första noderna den besöker?', v1,
                [step('S och A', 'S har bara grannen A. A:s grannar är B, D och S, och B kommer först.'),
                 step('Tillbaka till A', 'B:s grannar är A och C. A kommer först, så programmet går tillbaka till A '
                      'och sedan till B igen.')],
                'Vilken är den första grannen i bokstavsordning till B?', kg=kg2),
        ordning('Version 2 minns bara noden den nyss kom ifrån och går aldrig direkt tillbaka dit. Vilka är de nio '
                'första noderna den besöker?', v2,
                [step('S, A, B och C', 'Från B kan programmet inte gå tillbaka till A, så det går till C. C:s grannar '
                      'är B, D och M. Programmet kom från B, och D kommer före M.'),
                 step('D och tillbaka till A', 'D:s grannar är A och C. Programmet kom från C och går därför till A.'),
                 step('Runt igen', 'Från A går det till B, eftersom det kom från D. Sedan följer C och D igen. '
                      'Programmet går runt slingan A, B, C, D utan att nå M.')],
                'Vid varje nod: stryk noden programmet kom ifrån och ta den första av de andra grannarna.',
                niva='C', tn=3, kg=kg2),
        ordning('Version 3 minns alla noder den har besökt och går aldrig till en besökt nod. I vilken ordning besöker '
                'den noderna, fram till och med M?', ordn,
                [step('S, A, B och C', 'A går till B, som kommer först i bokstavsordning. B går till C, eftersom A är '
                      'besökt.'),
                 step('D', 'C:s första obesökta granne är D. D:s grannar A och C är besökta, så programmet går '
                      'tillbaka till C.'),
                 step('M', 'C:s sista obesökta granne är M.')],
                'När alla grannar till en nod är besökta går programmet tillbaka ett steg.'),
    ], 'Slingan A, B, C, D gör att ett program som glömmer var det har varit kan gå runt för alltid.',
        ['procedur', 'resonemang'], omr='dfs')


def u_natverk():
    g = Graf({'S': (60, 130), 'A': (170, 50), 'B': (170, 210), 'C': (290, 50), 'D': (290, 210), 'E': (410, 50),
              'F': (410, 210), 'G': (520, 130)},
             [('S', 'A'), ('S', 'B'), ('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'), ('E', 'F'), ('E', 'G'),
              ('F', 'G')])
    ordn, _, _ = dfs(g)
    assert ordn == ['S', 'A', 'B', 'D', 'C']
    g2 = Graf(g.pos, [k[:2] for k in g.kanter if k[:2] != ('B', 'D')])
    assert {'C', 'D'} <= set(dfs(g2)[0])
    intro = figur(g, 'Datornätverk') + p(
        'Grafen visar datorer och kablar i ett nätverk. Ett program kontrollerar vilka datorer som går att nå från '
        'servern S. Det söker med DFS (grannar i bokstavsordning), besöker varje dator bara en gång och fortsätter tills '
        'det inte finns fler datorer att nå.')
    return uppgift('1.117', F_DFS, intro, [
        ordning('I vilken ordning besöker programmet datorerna?', ordn,
                [step('S, A och B', 'S:s första granne är A. A:s grannar är B, C och S, och B kommer först.'),
                 step('D och C', 'B:s obesökta granne är D. D:s obesökta granne är C.'),
                 step('Tillbaka', 'C:s grannar A och D är besökta. Programmet går tillbaka hela vägen till S utan att '
                      'hitta fler obesökta datorer.')],
                'Från A finns kablar både till B och till C. Vilken tar programmet först, och hur långt kommer det '
                'innan det vänder?'),
        mangd('Datorerna', 'Vilka datorer går inte att nå från S?', ['E', 'F', 'G'],
                  [step('Två delar', 'Ingen kabel går mellan datorerna S, A, B, C, D och datorerna E, F, G.')],
                  'Finns det någon kabel som leder från S:s del av nätet till den högra delen?', tn=1),
        val('Kabeln mellan B och D går sönder. Går C och D fortfarande att nå från S?', [
            alt('Ja, båda nås via A och C', True, 'Kablarna S–A, A–C och C–D finns kvar.'),
            alt('Nej, ingen av dem', False, 'Kabeln A–C finns kvar, så C nås från A och D från C.'),
            alt('Bara C', False, 'D är kopplad till C, så D nås också.'),
            alt('Bara D', False, 'D nås nu bara via C, så C måste också gå att nå.')],
            [step('Utan kabeln B–D', 'Datorerna nås via S → A → C → D.'),
             step('Slingan ger en reservväg', 'S, A, C, D och B bildar en slinga. Om en kabel i slingan går sönder '
                  'finns en annan väg runt.')],
            'Leta efter en annan väg runt slingan som inte använder kabeln B–D.', niva='C', tn=3,
            papper='Kabeln mellan B och D går sönder. Går C och D fortfarande att nå från S? Motivera.'),
    ], 'Programmet besöker bara datorer som är kopplade till S, direkt eller via andra datorer.',
        ['procedur', 'resonemang'], omr='dfs')


def u_park():
    g = Graf({'S': (50, 140), 'A': (150, 50), 'B': (270, 50), 'C': (390, 50), 'D': (150, 230), 'E': (270, 230),
              'F': (390, 230), 'M': (490, 140)},
             [('S', 'A'), ('S', 'D'), ('A', 'B'), ('A', 'E'), ('B', 'C'), ('C', 'F'), ('D', 'E'), ('E', 'F'),
              ('F', 'M')], mal='M')
    ordn, vag, _ = dfs(g, 'M')
    assert ordn == ['S', 'A', 'B', 'C', 'F', 'E', 'D', 'M'] and len(vag) - 1 == 5
    _, _, far, _ = bfs(g, 'M')
    assert len(bfs_vag(far, 'M')) - 1 == 4
    intro = figur(g, 'Stigar i en park') + p(
        'Stigarna i en park bildar två slingor. En robotgräsklippare ska ta sig från S till M och söker med DFS '
        '(grannar i bokstavsordning). Den går aldrig till en plats den redan har besökt.')
    return uppgift('1.118', F_DFS, intro, [
        ordning('I vilken ordning besöker roboten platserna, fram till och med M?', ordn,
                [step('Övre stigen', 'S → A → B → C → F. A kommer före D och B före E i bokstavsordning.'),
                 step('Från F till E och D', 'F:s grannar är C, E och M. E kommer före M, så roboten går till E och '
                      'sedan till D.'),
                 step('Tillbaka till F och vidare till M', 'D:s grannar E och S är besökta, och E har inga fler '
                      'obesökta grannar. Roboten går tillbaka till F och sedan till M.')],
                'Vid F kommer E före M i bokstavsordning. Vad händer då?'),
        tal('Hur många stigar har vägen som DFS hittar?', 5,
            [step('Stryk återvändsgränden D och E', 'D och E var en återvändsgränd och ingår inte. Vägen är S → A → B → C → F → M.'),
             step('Räkna stigarna', '6 platser ger 5 stigar.')],
            'Platserna roboten gick tillbaka från ingår inte i vägen.', tn=1),
        tal('Hur många stigar har den kortaste vägen från S till M?', 4,
            [step('Genom mitten', 'S → A → E → F → M och S → D → E → F → M har 4 stigar var.')],
            'Leta efter en väg som går genom E i mitten av parken.', tn=2),
        val('Vilken sökmetod hade säkert hittat en väg med så få stigar som möjligt?', [
            alt('BFS', True, 'BFS undersöker alla platser ett steg bort, sedan två steg bort och så vidare. Den första '
                'vägen till M har därför färst stigar.'),
            alt('DFS med en annan grannordning', False,
                'En annan ordning kan ge en kortare väg i just den här parken, men DFS ger ingen sådan garanti.'),
            alt('Ingen metod kan garantera det', False, 'BFS hittar alltid en väg med så få kanter som möjligt.')],
            [step('Lager för lager', 'BFS undersöker platserna efter hur många stigar bort de ligger. Den hittar därför '
                  'en väg med färst stigar.')],
            'Vilken av metoderna undersöker platserna efter hur många stigar bort de ligger?', tn=2,
            papper='Vilken sökmetod hade säkert hittat en väg med så få stigar som möjligt? Motivera.'),
    ], 'DFS följer en stig så långt det går. Den väg den hittar först behöver inte vara den kortaste.',
        ['procedur', 'resonemang'], omr='dfs')


def u_spel():
    g = Graf({'S': (50, 130), 'A': (160, 40), 'B': (160, 220), 'C': (280, 40), 'D': (280, 220), 'E': (390, 130),
              'M': (490, 130)},
             [('S', 'A'), ('S', 'B'), ('A', 'C'), ('B', 'D'), ('B', 'E'), ('C', 'E'), ('D', 'E'), ('E', 'M')], mal='M')
    ordn, vag, _ = dfs(g, 'M')
    assert ordn == ['S', 'A', 'C', 'E', 'B', 'D', 'M'] and vag == ['S', 'A', 'C', 'E', 'M']
    intro = figur(g, 'Rum i ett spel') + p(
        'I ett äventyrsspel går en figur mellan rum. Rummen är noder och dörrarna kanter. Figuren letar efter skatten '
        'i M med DFS (grannar i bokstavsordning) och går aldrig in i ett rum den redan har besökt.')
    return uppgift('1.119', F_DFS, intro, [
        val('Vilket rum besöker figuren direkt efter E?', [
            alt('Rummet B', True, 'E:s grannar är B, C, D och M. B är den första obesökta i bokstavsordning.'),
            alt('Rummet M', False, 'M kommer sist i bokstavsordning. Figuren går först till B, trots att skatten ligger '
                'bredvid.'),
            alt('Rummet D', False, 'B kommer före D i bokstavsordning.'),
            alt('Rummet C', False, 'Figuren kom till E från C, så C är redan besökt.')],
            [step('Fram till E', 'S → A → C → E. A kommer före B och C är A:s enda nya granne.'),
             step('E:s grannar', 'B, C, D och M. C är besökt, och B kommer först av de andra.')],
            'Vilka av E:s grannar är obesökta, och vilken kommer först i bokstavsordning?', tn=2),
        mangd('Rummen', 'När figuren kommer till D, vilka av D:s grannar har den redan besökt?', ['B', 'E'],
                  [step('D:s grannar', 'D är granne med B och E.'),
                   step('Båda är besökta', 'Figuren kom till D från B och var i E innan dess. D är en återvändsgränd.')],
                  'Hur kom figuren till D?', tn=2),
        ordning('I vilken ordning besöker figuren rummen, fram till och med M?', ordn,
                [step('S, A, C och E', 'Figuren följer den första grannen i bokstavsordning.'),
                 step('B och D', 'Från E går figuren till B och sedan till D. D:s grannar är besökta.'),
                 step('Tillbaka till E och vidare till M', 'Figuren går tillbaka genom B till E, vars sista obesökta '
                      'granne är M.')],
                'Vid E finns flera obesökta dörrar. Ta dem i bokstavsordning och gå på djupet.'),
        tal('Hur många av rummen som figuren besöker ligger inte på vägen till skatten?', 2,
            [step('Vägen till skatten', 'S → A → C → E → M.'),
             step('Rum utanför vägen', 'B och D besöktes men ledde inte till skatten.')],
            'Jämför alla besökta rum med rummen på vägen från S till M.', niva='C', tn=3),
    ], 'Slingan genom B, D och E gör att figuren kan komma till E från två håll. Den hoppar över rum den redan har '
       'besökt.', ['procedur', 'begrepp'], omr='dfs')


# ======================================================================================== 2. A* i grafer

def kontroll_astar(g, uttag, vag, kost):
    logg, v, c = astar(g)
    assert [x[0] for x in logg] == uttag, [x[0] for x in logg]
    assert v == vag and c == kost, (v, c)
    return logg


def fn(g, logg, nod, n=0):
    """f(n) när noden läggs in (n = 0) eller får sin n:te billigare väg."""
    v = [(gv, f) for x in logg for (m, gv, f, _) in x[3] if m == nod]
    return v[n]


def u_bil():
    g = Graf({'S': (40, 150), 'A': (150, 60), 'B': (170, 240), 'C': (290, 50), 'D': (300, 200), 'M': (450, 130)},
             [('S', 'A', 37), ('S', 'B', 42), ('A', 'C', 39), ('A', 'D', 53), ('B', 'D', 41), ('C', 'M', 47),
              ('D', 'M', 45)], mal='M', h='fagel', skala=4)
    logg = kontroll_astar(g, ['S', 'A', 'B', 'C', 'M'], ['S', 'A', 'C', 'M'], 123)
    assert fn(g, logg, 'A') == (37, 114) and fn(g, logg, 'D', 1) == (83, 124)
    intro = figur(g, 'Vägkarta', hpos={'B': (0, 38), 'D': (0, 38)}) + p(
        'Kartan visar vägar mellan orter. Talen vid vägarna är längder i km, och vid varje ort står fågelvägen till '
        'målet M i km. En navigator söker den kortaste vägen från S till M med A*, med fågelvägen som h(n).')
    return uppgift('2.189', F_ASTAR, intro, [
        tal('Vilket f(A) får A när A läggs in i kön?', 114,
            [step('f(n) = g(n) + h(n)', 'g(A) = 37 km, vägen från S. h(A) = 77 km. f(A) = 37 + 77 = 114.')],
            'Lägg ihop vägen från S till A och fågelvägen från A till målet.', tn=1),
        tal('D kan nås både via A och via B. Vilket g(D) har D när A* har hittat båda vägarna?', 83,
            [step('Via A', 'g(D) = 37 + 53 = 90 km.'),
             step('Via B', 'g(D) = 42 + 41 = 83 km.'),
             step('A* sparar den kortare vägen', 'När A* hittar en kortare väg till en ort i kön ersätter den det gamla '
                  'värdet.')],
            'Räkna ut båda vägarna till D. Vilken sparar A*?', niva='C', tn=3, enhet='km'),
        vag_och_langd('Vilken väg hittar A*, och hur lång är den?', ['S', 'A', 'C', 'M'], 123, 'km',
                      [step('Två vägar till M', 'Via C blir g(M) = 37 + 39 + 47 = 123 km. Via D blir den '
                            '42 + 41 + 45 = 128 km.'),
                       step('M tas ut före D', 'f(M) = 123 + 0 = 123 är lägre än f(D) = 83 + 41 = 124. A* tar ut M och '
                            'stoppar.')],
                      'Vilka två orter kan M nås ifrån? Jämför f(M) med f(n) för orterna som ligger kvar i kön.'),
        ordning('I vilken ordning tas orterna ut ur kön, fram till och med M?', [x[0] for x in logg],
                [step('Från S', 'A får f(A) = 37 + 77 = 114 och B får f(B) = 42 + 75 = 117. A har lägst f(n).'),
                 step('A tas ut', 'C får f(C) = 76 + 44 = 120 och D får f(D) = 90 + 41 = 131. Nu har B lägst f(n), '
                      '117.'),
                 step('B tas ut', 'Via B blir g(D) = 83 och f(D) = 124. C har lägst f(n), 120.'),
                 step('C tas ut, sedan M', 'Via C får M f(M) = 123. Det är lägre än f(D) = 124, så M tas ut och '
                      'sökningen stoppar.')],
                'Räkna f(n) för varje ort som läggs in, och ta alltid ut den med lägst f(n).', niva='C', tn=3),
    ], 'f(n) är vägen hittills plus fågelvägen kvar. Ta alltid ut den ort som har lägst f(n).',
        ['procedur', 'begrepp'], omr='astar_sokning')


def u_fjall():
    g = Graf({'S': (45, 150), 'A': (170, 35), 'B': (150, 220), 'C': (280, 70), 'D': (315, 195), 'M': (450, 140)},
             [('S', 'A', 10), ('S', 'B', 7), ('A', 'C', 6), ('B', 'D', 18), ('C', 'D', 7), ('C', 'M', 16),
              ('D', 'M', 8)], mal='M', h='fagel', skala=20)
    logg = kontroll_astar(g, ['S', 'B', 'A', 'C', 'D', 'M'], ['S', 'A', 'C', 'D', 'M'], 31)
    assert fn(g, logg, 'D') == (25, 32) and fn(g, logg, 'D', 1) == (23, 30) and fn(g, logg, 'M') == (32, 32)
    intro = figur(g, 'Vandringsleder', hpos={'B': (0, 38), 'D': (0, 38)}) + p(
        'Kartan visar vandringsleder mellan fjällstugor. Talen vid lederna är längder i km, och vid varje stuga står '
        'fågelvägen till målet M i km. Leden mellan B och D går runt en sjö. En app söker den kortaste vägen från S '
        'till M med A*, med fågelvägen som h(n).')
    return uppgift('2.190', F_ASTAR, intro, [
        tal('Vilket g(D) får D första gången D läggs in i kön?', 25,
            [step('B tas ut före A', 'f(B) = 7 + 15 = 22 och f(A) = 10 + 14 = 24. B har lägst f(n).'),
             step('D läggs in via B', 'g(D) = 7 + 18 = 25 km.')],
            'Vilken av S:s grannar tas ut först? Därifrån läggs D in.', tn=2, enhet='km'),
        tal('Vilket g(D) har D när D tas ut?', 23,
            [step('A och C tas ut', 'Efter B tas A ut, med f(A) = 24, och sedan C, med f(C) = 16 + 9 = 25.'),
             step('Kortare väg via C', 'g(D) = 16 + 7 = 23 km, kortare än 25 km. Det nya värdet ersätter det gamla.'),
             step('D tas ut', 'f(D) = 23 + 7 = 30 är lägst i kön.')],
            'Leden runt sjön är lång. Finns det en kortare väg till D via A och C?', niva='C', tn=3, enhet='km'),
        vag_och_langd('Vilken väg hittar A*, och hur lång är den?', ['S', 'A', 'C', 'D', 'M'], 31, 'km',
                      [step('M läggs in via C', 'g(M) = 10 + 6 + 16 = 32 km.'),
                       step('Kortare via D', 'När D tas ut blir g(M) = 10 + 6 + 7 + 8 = 31 km. M tas sedan ut med '
                            'f(M) = 31.'),
                       step('Bakåt från M', 'M fick sitt värde via D, D via C, C via A och A från S.')],
                      'M kan nås både från C och från D. Vilken väg ger M det lägsta g(M)?'),
    ], 'Leden runt sjön gör att den första vägen till D inte är den kortaste.', ['procedur', 'begrepp'],
        omr='astar_sokning')


def u_tag():
    g = Graf({'S': (30, 155), 'A': (180, 40), 'B': (165, 240), 'C': (310, 160), 'D': (330, 40), 'M': (465, 150)},
             [('S', 'A', 34), ('S', 'B', 27), ('A', 'D', 29), ('A', 'C', 30), ('B', 'C', 31), ('C', 'M', 30),
              ('D', 'M', 32)], mal='M', h='fagel', skala=6)
    logg = kontroll_astar(g, ['S', 'B', 'C', 'A', 'M'], ['S', 'B', 'C', 'M'], 88)
    assert fn(g, logg, 'B') == (27, 79)
    intro = figur(g, 'Tågsträckor', hpos={'B': (0, 38), 'C': (0, 38)}) + p(
        'Kartan visar tågsträckor mellan städer. Talen vid sträckorna är restider i minuter. Vid varje stad står h(n): '
        'fågelvägen till målet M delad med tågens högsta fart. Det är restiden i minuter om ett tåg kunde åka rakt mot '
        'M i högsta fart hela vägen. En reseplanerare söker den snabbaste resan från S till M med A*.')
    return uppgift('2.191', F_ASTAR, intro, [
        val('Varför räknas h(n) med tågens högsta fart?', [
            alt('Då blir h(n) aldrig större än den verkliga restiden kvar', True,
                'Ingen resa går snabbare än rakt fram i högsta fart. h(n) överskattar aldrig, och då hittar A* den '
                'snabbaste resan.'),
            alt('Då blir h(n) så stort som möjligt', False,
                'Ett för stort h(n) kan få A* att missa den snabbaste resan. Den högsta farten ger tvärtom ett litet '
                'h(n).'),
            alt('Tågen kör alltid i högsta fart', False,
                'Tågen stannar och saktar in. Den verkliga restiden är oftast längre än h(n).'),
            alt('Då behövs inte g(n)', False, 'A* använder alltid både g(n) och h(n).')],
            [step('Den kortaste tänkbara restiden', 'Rakt fram i högsta fart är det snabbaste ett tåg kan ta sig till '
                  'M. Den verkliga restiden kan bara bli lika lång eller längre.'),
             step('Därför fungerar A*', 'När h(n) aldrig överskattar restiden kvar hittar A* den snabbaste resan.')],
            'Kan en verklig resa någonsin gå snabbare än rakt fram i högsta fart?', niva='C', tn=3),
        tal('Vilket f(B) får B när B läggs in i kön?', 79,
            [step('f(n) = g(n) + h(n)', 'g(B) = 27 min och h(B) = 52 min. f(B) = 27 + 52 = 79.')],
            'Lägg ihop restiden från S till B och h(B).', tn=1),
        tal('Hur lång restid har resan som A* hittar?', 88,
            [step('Resan via B och C', '27 + 31 + 30 = 88 minuter.'),
             step('Ingen snabbare resa', 'A* tar ut M med f(M) = g(M) = 88. Ingen stad i kön har lägre f(n) då, och '
                  'h(n) överskattar aldrig. Det finns alltså ingen snabbare resa.')],
            'Följ resan som ger M lägst g(M), och lägg ihop restiderna.', niva='C', tn=3, enhet='min'),
        ordning('I vilken ordning tas städerna ut ur kön, fram till och med M?', [x[0] for x in logg],
                [step('Från S', 'f(A) = 34 + 50 = 84 och f(B) = 27 + 52 = 79. B tas ut.'),
                 step('B tas ut', 'C får f(C) = 58 + 25 = 83, som är lägre än f(A) = 84.'),
                 step('C tas ut', 'M får f(M) = 88 + 0 = 88. Nu har A lägst f(n), 84.'),
                 step('A tas ut, sedan M', 'D får f(D) = 63 + 29 = 92. M har lägst f(n) och tas ut.')],
                'Jämför f(n) för alla städer i kön efter varje uttag, inte bara för grannarna till den senaste.',
                niva='C', tn=3),
    ], 'h(n) är den kortaste tänkbara restiden kvar. A* tar alltid ut staden med lägst f(n) = g(n) + h(n).',
        ['procedur', 'begrepp', 'resonemang'], omr='astar_sokning')


def u_stad():
    g = Graf({'S': (40, 145), 'A': (180, 60), 'B': (300, 125), 'C': (160, 245), 'D': (325, 260), 'M': (460, 155)},
             [('S', 'A', 10), ('S', 'C', 8), ('A', 'B', 9), ('B', 'M', 13), ('C', 'D', 9), ('D', 'M', 12)],
             mal='M', h='fagel', skala=20)
    logg = kontroll_astar(g, ['S', 'C', 'A', 'D', 'B', 'M'], ['S', 'C', 'D', 'M'], 29)
    gl, gv, gk = astar(g, girig=True)
    assert gv == ['S', 'A', 'B', 'M'] and gk == 32
    intro = figur(g, 'Cykelvägar runt en sjö', hpos={'C': (0, 38), 'D': (0, 38)}) + p(
        'Kartan visar cykelvägar i en stad med en sjö i mitten. Talen vid vägarna är längder i km, och vid varje plats '
        'står fågelvägen till målet M i km. Ett cykelbud jämför två sökmetoder: girig bäst först, som tar ut den plats '
        'som har lägst h(n), och A*, som tar ut den plats som har lägst f(n) = g(n) + h(n).')
    return uppgift('2.192', F_GIRIG, intro, [
        ordning('Vilken väg hittar girig bäst först?', gv,
                [step('Från S', 'h(A) = 14 och h(C) = 15. A verkar närmast målet.'),
                 step('Från A', 'B har h(B) = 8, lägre än h(C) = 15.'),
                 step('Från B', 'M har h(M) = 0 och tas ut.')],
                'Ta alltid ut platsen med lägst fågelväg kvar. Vägen hittills spelar ingen roll.',
                kg='Skriv platserna i ordning från S till M, åtskilda med kommatecken.'),
        tal('Hur lång är vägen som girig bäst först hittar?', 32,
            [step('Lägg ihop vägarna', 'S → A → B → M: 10 + 9 + 13 = 32 km.')],
            'Lägg ihop längderna längs vägen som girig bäst först valde.', tn=1, enhet='km'),
        ordning('Vilken väg hittar A*?', ['S', 'C', 'D', 'M'],
                [step('Från S', 'f(A) = 10 + 14 = 24 och f(C) = 8 + 15 = 23. C tas ut.'),
                 step('C och A', 'D får f(D) = 17 + 8 = 25. A har lägre f(n), 24, och tas ut. B får '
                      'f(B) = 19 + 8 = 27.'),
                 step('D tas ut', 'M får f(M) = 29 + 0 = 29.'),
                 step('B och sedan M', 'B tas ut med f(B) = 27. Via B blir g(M) = 32, längre än 29. M tas ut med '
                      'f(M) = 29.')],
                'Räkna f(n) = g(n) + h(n). Vilken väg runt sjön ger lägst f(M)?', niva='C', tn=3,
                kg='Skriv platserna i ordning från S till M, åtskilda med kommatecken.'),
        val('Varför hittar girig bäst först inte den kortaste vägen här?', [
            alt('Den väljer efter fågelvägen kvar och räknar inte med hur lång vägen dit är', True,
                'Girig bäst först tittar bara på h(n). Vägen från B till M går runt sjön och är mycket längre än '
                'fågelvägen.'),
            alt('Fågelvägen är fel uppmätt', False,
                'Fågelvägen är rätt, men den säger inget om att vägen från B går runt sjön.'),
            alt('Den undersöker för många platser', False,
                'Girig bäst först undersöker färre platser än A*. Problemet är att den inte jämför vägarnas längd.'),
            alt('A* använder en annan karta', False,
                'Båda metoderna använder samma karta. A* räknar också med g(n), vägen hittills.')],
            [step('Bara h(n)', 'Girig bäst först går mot den plats som ser närmast ut, oavsett hur lång vägen blir.'),
             step('Sjön', 'Vägen B–M är 13 km fast fågelvägen från B bara är 8 km. Det ser girig bäst först inte i '
                  'förväg.')],
            'Vad tar girig bäst först hänsyn till, och vad struntar den i?', niva='C', tn=3,
            papper='Varför hittar girig bäst först inte den kortaste vägen här?'),
    ], 'Girig bäst först tittar bara på h(n). A* lägger också till g(n), vägen hittills.',
        ['procedur', 'resonemang'], omr='astar_sokning')


def u_skargard():
    g = Graf({'S': (30, 145), 'A': (160, 30), 'B': (165, 150), 'C': (160, 270), 'D': (300, 90), 'E': (315, 240),
              'M': (430, 140)},
             [('S', 'A', 12), ('S', 'B', 7), ('S', 'C', 13), ('A', 'D', 11), ('B', 'D', 8), ('B', 'E', 12),
              ('C', 'E', 10), ('D', 'M', 8), ('E', 'M', 8)], mal='M', h='fagel', skala=20)
    logg = kontroll_astar(g, ['S', 'B', 'D', 'M'], ['S', 'B', 'D', 'M'], 23)
    assert [f for (_, _, f, _) in logg[0][3]] == [26, 20, 27] and logg[-1][4] == ['A', 'C', 'E']
    intro = figur(g, 'Båtrutter', hpos={'C': (0, 38), 'E': (0, 38), 'B': (-34, -26)}) + p(
        'Kartan visar båtrutter mellan öar i en skärgård. Talen vid rutterna är längder i km, och vid varje ö står '
        'fågelvägen till målet M i km. En båtapp söker den kortaste rutten från S till M med A*, med fågelvägen som '
        'h(n).')
    return uppgift('2.193', F_ASTAR, intro, [
        fvarden('Vilka f(n) får A, B och C när S tas ut?', ['A', 'B', 'C'], [26, 20, 27],
                [step('f(n) = g(n) + h(n) för varje granne', 'f(A) = 12 + 14 = 26, f(B) = 7 + 13 = 20 och '
                      'f(C) = 13 + 14 = 27.')],
                'g(n) är rutten från S, och h(n) står vid ön.'),
        vag_och_langd('Vilken rutt hittar A*, och hur lång är den?', ['S', 'B', 'D', 'M'], 23, 'km',
                      [step('B tas ut', 'B har lägst f(n). Via B får D f(D) = 15 + 6 = 21 och E f(E) = 19 + 7 = 26.'),
                       step('D tas ut, sedan M', 'Via D får M f(M) = 23 + 0 = 23, lägst i kön.'),
                       step('Rutten', 'S → B → D → M: 7 + 8 + 8 = 23 km.')],
                      'Börja med ön som har lägst f(n), och räkna f(n) för dess grannar.', niva='E', tn=2),
        mangd('Öarna', 'Vilka öar läggs in i kön men tas aldrig ut?', ['A', 'C', 'E'],
                  [step('Kön när M tas ut', 'A med f(A) = 26, C med f(C) = 27 och E med f(E) = 26 ligger kvar. M har '
                        'lägre f(n), 23.'),
                   step('Sökningen stoppar', 'När målet tas ut stoppar A*, så de tre öarna tas aldrig ut.')],
                  'Vilka öar ligger kvar i kön när M har lägst f(n)?', niva='C', tn=3),
    ], 'A* tar ut den ö som har lägst f(n) och stoppar när M tas ut. Öar med högre f(n) kan bli kvar i kön.',
        ['procedur', 'begrepp'], omr='astar_sokning')


def u_lager():
    g = Graf({'S': (30, 130), 'A': (170, 55), 'B': (210, 205), 'C': (330, 105), 'M': (435, 155)},
             [('S', 'A', 8), ('S', 'B', 17), ('A', 'B', 8), ('A', 'C', 12), ('B', 'C', 10), ('C', 'M', 6)],
             mal='M', h='fagel', skala=20)
    logg = kontroll_astar(g, ['S', 'A', 'C', 'M'], ['S', 'A', 'C', 'M'], 26)
    assert fn(g, logg, 'B') == (17, 28) and fn(g, logg, 'B', 1) == (16, 27) and fn(g, logg, 'C') == (20, 25)
    intro = figur(g, 'Gångar i ett lager', hpos={'B': (0, 38)}) + p(
        'Bilden visar gångar i ett lager. Talen vid gångarna är längder i meter, och vid varje plats står fågelvägen '
        'till målet M i meter. En lagerrobot söker den kortaste vägen från S till M med A*, med fågelvägen som h(n).')
    return uppgift('2.194', F_ASTAR, intro, [
        tal('Vilket g(B) får B när S tas ut?', 17,
            [step('Direkt från S', 'Gången S–B är 17 m, så g(B) = 17.')],
            'g(n) är vägen från S. Hur lång är gången från S till B?', tn=1, enhet='m'),
        tal('När A tas ut hittar roboten vägen S → A → B. Vilket g(B) sparar A* då?', 16,
            [step('Via A', 'g(B) = 8 + 8 = 16 m.'),
             step('Kortare än förut', '16 m är kortare än 17 m, så A* ersätter det gamla värdet.')],
            'Räkna vägen via A och jämför med gången direkt från S.', tn=2, enhet='m'),
        val('Vilken plats tas ut direkt efter A?', [
            alt('Platsen C', True, 'f(C) = 20 + 5 = 25 är lägre än f(B) = 16 + 11 = 27.'),
            alt('Platsen B', False, 'f(B) = 27 är högre än f(C) = 25, även med den kortare vägen.'),
            alt('Platsen M', False, 'M har inte lagts in i kön än. Det sker när C tas ut.')],
            [step('Kön efter A', 'B har g(B) = 16 och f(B) = 16 + 11 = 27. C har g(C) = 8 + 12 = 20 och '
                  'f(C) = 20 + 5 = 25.'),
             step('Lägst f(n)', 'C har lägst f(n) och tas ut.')],
            'Räkna f(n) för båda platserna i kön.', tn=2),
    ], 'g(n) kan bli mindre när A* hittar en kortare väg. Räkna alltid f(n) = g(n) + h(n) med det senaste g(n).',
        ['procedur', 'begrepp'], omr='astar_sokning')


def u_ambulans():
    g = Graf({'S': (30, 155), 'A': (160, 40), 'B': (135, 240), 'C': (270, 150), 'D': (290, 30), 'E': (305, 260),
              'M': (440, 140)},
             [('S', 'A', 25), ('S', 'B', 17), ('A', 'C', 24), ('A', 'D', 20), ('B', 'C', 22), ('B', 'E', 25),
              ('C', 'M', 27), ('D', 'M', 25), ('E', 'M', 25)], mal='M', h='fagel', skala=8)
    logg = kontroll_astar(g, ['S', 'B', 'C', 'A', 'E', 'M'], ['S', 'B', 'C', 'M'], 66)
    assert logg[-1][4] == ['D'] and fn(g, logg, 'D') == (45, 68)
    intro = figur(g, 'Vägar på landsbygden', hpos={'B': (0, 38), 'E': (0, 38), 'C': (0, 38)}) + p(
        'Kartan visar vägar mellan platser på landsbygden. Talen vid vägarna är längder i km, och vid varje plats står '
        'fågelvägen till sjukhuset M i km. En ambulans söker den kortaste vägen från S till sjukhuset med A*, med '
        'fågelvägen som h(n).')
    return uppgift('2.195', F_ASTAR, intro, [
        vag_och_langd('Vilken väg hittar A*, och hur lång är den?', ['S', 'B', 'C', 'M'], 66, 'km',
                      [step('B och C tas ut', 'f(B) = 17 + 40 = 57 är lägre än f(A) = 25 + 37 = 62. Via B får C '
                            'f(C) = 39 + 21 = 60, som är lägst i kön.'),
                       step('M läggs in via C', 'g(M) = 17 + 22 + 27 = 66 km.'),
                       step('Ingen kortare väg', 'A och E tas ut innan M, men ingen av dem ger en kortare väg till M.')],
                      'Ta ut platserna i ordning efter f(n). Vilken plats lägger in sjukhuset först?'),
        val('Vilken plats läggs in i kön men tas aldrig ut?', [
            alt('Platsen D', True, 'D får f(D) = 45 + 23 = 68. Sjukhuset tas ut med f(M) = 66 innan D.'),
            alt('Platsen E', False, 'E tas ut med f(E) = 42 + 22 = 64, före sjukhuset.'),
            alt('Platsen A', False, 'A tas ut med f(A) = 25 + 37 = 62.'),
            alt('Ingen plats', False, 'Sökningen stoppar när sjukhuset tas ut, och då ligger D kvar i kön.')],
            [step('D läggs in sent', 'D läggs in när A tas ut, med g(D) = 25 + 20 = 45 och f(D) = 45 + 23 = 68.'),
             step('Sjukhuset först', 'f(M) = 66 är lägre än 68, så sjukhuset tas ut och sökningen stoppar.')],
            'Jämför f(n) för platserna i kön med f(M) = 66.', niva='C', tn=3),
        tal('Hur många platser tas ut ur kön, om man räknar med S och sjukhuset?', 6,
            [step('Uttagen i ordning', 'S (f(n) = 51), B (57), C (60), A (62), E (64) och M (66).'),
             step('Platserna som tas ut till och med sjukhuset', '6 platser.')],
            'Skriv upp alla platser i kön med sina f(n) och ta ut dem från lägst till högst tills sjukhuset tas ut.',
            niva='C', tn=3),
    ], 'A* tar ut platserna i ordning efter f(n) och stoppar först när sjukhuset tas ut.', ['procedur', 'begrepp'],
        omr='astar_sokning')


def u_paketbud():
    g = Graf({'S': (30, 165), 'A': (180, 50), 'B': (175, 240), 'C': (320, 80), 'D': (320, 250), 'E': (335, 160),
              'M': (450, 140)},
             [('S', 'A', 13), ('S', 'B', 9), ('S', 'E', 24), ('A', 'C', 11), ('B', 'D', 8), ('C', 'M', 11),
              ('D', 'M', 11), ('E', 'M', 11)], mal='M', h='fagel', skala=20)
    logg = kontroll_astar(g, ['S', 'B', 'D', 'A', 'M'], ['S', 'B', 'D', 'M'], 28)
    gl, gv, gk = astar(g, girig=True)
    assert gv == ['S', 'E', 'M'] and gk == 35 and fn(g, logg, 'E') == (24, 29)
    intro = figur(g, 'Vägar runt ett berg', hpos={'B': (0, 38), 'D': (0, 38), 'E': (0, 38)},
                  kpos={('S', 'E'): (0, 12)}) + p(
        'Kartan visar vägar mellan platser. Talen vid vägarna är längder i km, och vid varje plats står fågelvägen till '
        'målet M i km. Vägen mellan S och E slingrar sig runt ett berg. Ett paketbud jämför girig bäst först, som tar ut '
        'den plats som har lägst h(n), med A*.')
    return uppgift('2.196', F_GIRIG, intro, [
        ordning('Vilken väg hittar girig bäst först?', gv,
                [step('Lägst h(n) från S', 'h(E) = 5 är lägre än h(A) = 14 och h(B) = 14.'),
                 step('Från E', 'M har h(M) = 0 och tas ut.')],
                'Vilken av S:s grannar ligger närmast målet enligt fågelvägen?', tn=1,
                kg='Skriv platserna i ordning från S till M, åtskilda med kommatecken.'),
        tal('Vilket f(E) får E när S tas ut i A*?', 29,
            [step('f(n) = g(n) + h(n)', 'g(E) = 24 km och h(E) = 5 km. f(E) = 24 + 5 = 29.')],
            'Vägen till E är lång. Lägg ihop den och fågelvägen kvar från E.', tn=1),
        tal('Hur många km längre är vägen som girig bäst först hittar än vägen som A* hittar?', 7,
            [step('Girig bäst först', 'S → E → M: 24 + 11 = 35 km.'),
             step('A*', 'Från S: f(A) = 13 + 14 = 27, f(B) = 9 + 14 = 23 och f(E) = 29. B tas ut, och D får '
                  'f(D) = 17 + 8 = 25. D tas ut, och M får f(M) = 28. A tas ut med f(A) = 27, och sedan M med '
                  'f(M) = 28. Vägen är S → B → D → M, 28 km.'),
             step('Den giriga vägen är längre', '35 − 28 = 7 km.')],
            'Kör A* och ta alltid ut platsen med lägst f(n). Jämför längden med vägen runt berget.', niva='C', tn=3,
            enhet='km'),
    ], 'Girig bäst först ser bara fågelvägen kvar. Den ser inte att vägen till E går runt berget.',
        ['procedur', 'resonemang'], omr='astar_sokning')


def u_buss():
    g = Graf({'S': (30, 135), 'A': (155, 60), 'B': (175, 240), 'C': (300, 215), 'M': (430, 125)},
             [('S', 'A', 8), ('S', 'B', 11), ('A', 'M', 21), ('B', 'C', 7), ('C', 'M', 8)],
             mal='M', h='fagel', skala=20)
    logg = kontroll_astar(g, ['S', 'A', 'B', 'C', 'M'], ['S', 'B', 'C', 'M'], 26)
    assert fn(g, logg, 'M') == (29, 29) and fn(g, logg, 'M', 1) == (26, 26)
    intro = figur(g, 'Vägar mellan sevärdheter', hpos={'B': (0, 38), 'C': (0, 38)}) + p(
        'Kartan visar vägar mellan sevärdheter. Talen vid vägarna är längder i km, och vid varje plats står fågelvägen '
        'till målet M i km. Vägen mellan A och M går runt en vik. En turistbuss söker den kortaste vägen från S till M '
        'med A*, med fågelvägen som h(n).')
    return uppgift('2.197', F_ASTAR, intro, [
        tal('Vilket f(M) får M första gången M läggs in i kön?', 29,
            [step('A tas ut först', 'f(A) = 8 + 14 = 22 är lägre än f(B) = 11 + 13 = 24.'),
             step('M läggs in via A', 'g(M) = 8 + 21 = 29 och f(M) = 29 + 0 = 29.')],
            'Vilken av S:s grannar tas ut först, och hur lång blir vägen därifrån till M?', tn=2),
        tal('Hur lång är vägen som A* hittar?', 26,
            [step('B och C tas ut före M', 'f(B) = 24 och sedan f(C) = 18 + 7 = 25. Båda är lägre än f(M) = 29.'),
             step('Kortare väg via C', 'g(M) = 11 + 7 + 8 = 26 km.'),
             step('M tas ut', 'f(M) = 26 är nu lägst. Vägen är S → B → C → M.')],
            'M ligger redan i kön. Finns det platser med lägre f(n) som tas ut först?', niva='C', tn=3, enhet='km'),
        tal('Ett annat program stoppar så fort målet läggs in i kön. Hur många km längre blir vägen då?', 3,
            [step('Stopp vid första insättningen', 'Programmet stoppar när M läggs in via A, med vägen S → A → M på '
                  '8 + 21 = 29 km.'),
             step('Jämför med A*', 'A* väntar tills M tas ut och hittar 26 km. Skillnaden är 29 − 26 = 3 km.')],
            'Vilken väg har programmet hittat när M läggs in första gången?', niva='C', tn=3, enhet='km'),
    ], 'A* stoppar när målet tas ut, inte när det läggs in. Då hinner en kortare väg upptäckas.',
        ['procedur', 'resonemang'], omr='astar_sokning')


def u_skog():
    g = Graf({'S': (50, 160), 'A': (145, 50), 'B': (150, 150), 'C': (155, 265), 'D': (290, 50), 'E': (285, 160),
              'F': (285, 265), 'M': (440, 155)},
             [('S', 'A', 11), ('S', 'B', 9), ('S', 'C', 10), ('A', 'D', 8), ('B', 'D', 13), ('B', 'E', 8),
              ('C', 'F', 9), ('D', 'M', 10), ('E', 'F', 9), ('E', 'M', 10), ('F', 'M', 13)],
             mal='M', h='fagel', skala=20)
    logg = kontroll_astar(g, ['S', 'B', 'E', 'C', 'A', 'M'], ['S', 'B', 'E', 'M'], 27)
    assert logg[-1][4] == ['D', 'F']
    billigare = [(m, gv) for x in logg for (m, gv, _, t) in x[3] if t == 'billigare']
    assert billigare == [('F', 19), ('D', 19)]
    intro = figur(g, 'Stigar i en skog', hpos={'C': (0, 38), 'F': (0, 38), 'B': (0, 38), 'E': (30, -24)}) + p(
        'Kartan visar stigar i ett skogsområde. Talen vid stigarna är längder i km, och vid varje plats står fågelvägen '
        'till stugan M i km. Ett räddningsteam söker den kortaste vägen från S till stugan med A*, med fågelvägen som '
        'h(n).')
    return uppgift('2.198', F_ASTAR, intro, [
        vag_och_langd('Vilken väg hittar A*, och hur lång är den?', ['S', 'B', 'E', 'M'], 27, 'km',
                      [step('B och E tas ut först', 'f(B) = 9 + 14 = 23 är lägst bland S:s grannar. Via B får E '
                            'f(E) = 17 + 7 = 24, som är lägst i kön.'),
                       step('M läggs in via E', 'g(M) = 9 + 8 + 10 = 27 km.'),
                       step('M tas ut med f(M) = 27', 'C och A tas ut före M, med f(n) = 25 och 26, men ingen av dem '
                            'ger en kortare väg till M.')],
                      'Börja med den plats som har lägst f(n) bland S:s grannar.', niva='E', tn=2),
        mangd('Platserna', 'Vilka platser läggs in i kön men tas aldrig ut?', ['D', 'F'],
                  [step('Kön när M tas ut', 'D och F ligger kvar, båda med f(n) = 19 + 9 = 28. M har lägre f(n), 27.'),
                   step('Sökningen stoppar', 'När stugan tas ut stoppar A*, så D och F tas aldrig ut.')],
                  'Skriv upp f(n) för alla platser som ligger kvar i kön när M har lägst f(n).', niva='C', tn=3),
        tal('Hur många gånger hittar A* en kortare väg till en plats som redan ligger i kön?', 2,
            [step('F', 'F läggs in via E med g(F) = 17 + 9 = 26. När C tas ut blir g(F) = 10 + 9 = 19.'),
             step('D', 'D läggs in via B med g(D) = 9 + 13 = 22. När A tas ut blir g(D) = 11 + 8 = 19.'),
             step('Gångerna en kortare väg hittas', '2 gånger.')],
            'Kontrollera för varje uttag om en granne i kön får ett lägre g(n) än förut.', niva='C', tn=3),
    ], 'Flera platser kan nås från två håll. Spara alltid det lägsta g(n) och ta ut platsen med lägst f(n).',
        ['procedur', 'begrepp'], omr='astar_sokning')


# ======================================================================================== 3. Värdera en heuristik

F_HEUR, F_BILLIG = 'Heuristiken h', 'Billigaste väg i grafer'


def tabell(rubriker, rader):
    td = '<td style="text-align:left">{}</td>'
    return ('<table class="data"><thead><tr>' + ''.join(f'<th style="text-align:left">{r}</th>' for r in rubriker)
            + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(td.format(x) for x in rad) + '</tr>' for rad in rader)
            + '</tbody></table>')


def u_tva_appar():
    pos = {'S': (40, 150), 'A': (170, 50), 'B': (170, 250), 'C': (310, 60), 'D': (310, 240), 'M': (450, 150)}
    kanter = [('S', 'A', 10), ('S', 'B', 9), ('A', 'C', 9), ('B', 'D', 8), ('C', 'M', 11), ('D', 'M', 9), ('A', 'D', 15)]
    g = Graf(pos, kanter, mal='M', h='fagel', skala=20)
    h1 = dict(g.h)
    h2 = dict(h1, B=22)
    from ai_grafsok import dijkstra
    sann = dijkstra(g, 'M')
    assert sann['B'] == 17 and h2['B'] > sann['B'] and all(h2[n] <= sann[n] for n in pos if n != 'B')
    a1, a2 = astar(g), astar(g.med_h(h2))
    assert a1[1] == ['S', 'B', 'D', 'M'] and a1[2] == 26 and a2[1] == ['S', 'A', 'C', 'M'] and a2[2] == 30
    assert [x[0] for x in a2[0]] == ['S', 'A', 'C', 'M']
    fig = svg(Graf(pos, kanter, mal='M'), titel(Graf(pos, kanter, mal='M'), 'Vägkarta'))
    intro = fig + p('Två navigeringsappar söker den kortaste vägen från S till M med A*. Talen vid vägarna är längder '
                    'i km. Appen 1 använder fågelvägen till M som h₁(n). Appen 2 använder h₂(n), som är samma som h₁(n) '
                    'utom i en nod.') + tabell(
        ['Nod'] + list(pos), [['h₁(n)'] + [h1[n] for n in pos], ['h₂(n)'] + [h2[n] for n in pos]])
    return uppgift('2.199', F_HEUR, intro, [
        tal('Hur lång är den kortaste vägen från B till M?', 17,
            [step('Vägen via D', 'B → D → M är 8 + 9 = 17 km.'),
             step('Vägen via S är längre', 'B:s andra väg går till S, bort från målet. Den blir längre än 17 km.')],
            'B har bara två vägar. Vilken av dem leder närmast mot M?', tn=2, enhet='km'),
        val('För vilken nod överskattar h₂(n) hur långt det är kvar till M?', [
            alt('Noden B', True, 'h₂(B) = 22, men vägen från B till M är bara 17 km.'),
            alt('Noden A', False, 'h₂(A) = 14, och den kortaste vägen från A till M är 20 km.'),
            alt('Noden S', False, 'h₂(S) = 20, och den kortaste vägen från S till M är 26 km.'),
            alt('Ingen nod', False, 'h₂(B) = 22 är större än de 17 km som faktiskt är kvar från B.')],
            [step('Jämför h₂(n) med vägen kvar', 'Från B är det 17 km kvar, men h₂(B) = 22.'),
             step('De andra noderna', 'För S, A, C och D är h₂(n) samma som fågelvägen, och den överskattar aldrig.')],
            'Jämför h₂(n) med den verkliga kortaste vägen kvar, nod för nod. h₁(n) och h₂(n) skiljer sig bara på '
            'ett ställe.', niva='C', tn=3),
        vag_och_langd('Vilken väg hittar appen 2, och hur lång är den?', ['S', 'A', 'C', 'M'], 30, 'km',
                      [step('Från S', 'f(A) = 10 + 14 = 24 och f(B) = 9 + 22 = 31. A tas ut.'),
                       step('A tas ut', 'C får f(C) = 19 + 8 = 27 och D får f(D) = 25 + 8 = 33.'),
                       step('C tas ut', 'M får f(M) = 30 + 0 = 30, lägre än f(B) = 31 och f(D) = 33.'),
                       step('M tas ut', 'A* stoppar. Vägen är S → A → C → M, 10 + 9 + 11 = 30 km.')],
                      'Kör A* med h₂(n). Vilket f(n) får B, och tas B någonsin ut?', niva='A', tn=4),
        val('Appen 1 hittar en kortare väg via B. Varför missar appen 2 den?', [
            alt('h₂(B) är för stort, så B ser sämre ut än den är och tas inte ut före M', True,
                'f(B) = 9 + 22 = 31 är högre än f(M) = 30 via C. A* stoppar innan vägen via B har undersökts.'),
            alt('Appen 2 använder inte g(n)', False, 'Båda apparna räknar f(n) = g(n) + h(n). Skillnaden ligger i h(B).'),
            alt('Ett större h(n) gör alltid A* bättre', False,
                'Ett större h(n) hjälper bara så länge det inte överskattar. h₂(B) gör det.'),
            alt('Vägen via B är längre', False, 'Vägen via B är 9 + 8 + 9 = 26 km, kortare än 30 km.')],
            [step('h₂(B) överskattar', 'h₂(B) = 22, fast det bara är 17 km kvar från B.'),
             step('B kommer för sent', 'Med h₂(n) får B f(B) = 31. M tas ut med f(M) = 30 innan B, och då stoppar A*.'),
             step('En heuristik som överskattar kan ge fel väg', 'En heuristik som överskattar kan få A* att missa den kortaste vägen.')],
            'Vad händer med f(B) när h(B) är större än vägen som faktiskt är kvar?', niva='A', tn=4,
            papper='Appen 1 hittar en kortare väg via B. Varför missar appen 2 den?'),
    ], 'A* hittar den kortaste vägen bara om h(n) aldrig är större än vägen som faktiskt är kvar.',
        ['begrepp', 'resonemang'], omr='astar_varden')


def u_noll():
    g = Graf({'S': (205, 140), 'A': (105, 45), 'B': (75, 215), 'C': (305, 65), 'D': (295, 240), 'E': (35, 130),
              'M': (450, 160)},
             [('S', 'A', 7), ('S', 'B', 9), ('S', 'C', 11), ('S', 'D', 10), ('A', 'E', 7), ('B', 'E', 7), ('C', 'M', 12),
              ('D', 'M', 12)], mal='M', h='fagel', skala=20)
    kontroll_astar(g, ['S', 'D', 'C', 'M'], ['S', 'D', 'M'], 22)
    z = astar(g.med_h({n: 0 for n in g.pos}, tillaten=True))
    assert [x[0] for x in z[0]] == ['S', 'A', 'B', 'D', 'C', 'E', 'M'] and z[1] == ['S', 'D', 'M'] and z[2] == 22
    intro = figur(g, 'Vägar runt start', hpos={'B': (0, 38), 'D': (0, 38), 'E': (-46, 4)}) + p(
        'Talen vid vägarna är längder i km, och vid platserna står fågelvägen till M i km. A* söker den kortaste vägen '
        'från S till M två gånger: med fågelvägen som h(n) och med h(n) = 0 för alla platser.')
    return uppgift('2.200', F_HEUR, intro, [
        val('Med h(n) = 0 blir f(n) = g(n). Vilken plats tas ut direkt efter S?', [
            alt('Platsen A', True, 'g(A) = 7 är lägst. Med h(n) = 0 spelar det ingen roll att A ligger åt fel håll.'),
            alt('Platsen D', False, 'D ligger närmast målet, men med h(n) = 0 räknas bara g(n), och g(D) = 10.'),
            alt('Platsen C', False, 'g(C) = 11 är högre än g(A) = 7.'),
            alt('Platsen B', False, 'g(B) = 9 är högre än g(A) = 7.')],
            [step('Bara vägen hittills räknas', 'g(A) = 7, g(B) = 9, g(D) = 10 och g(C) = 11. A har lägst f(n).')],
            'Med h(n) = 0 är det bara g(n) som avgör. Vilken väg från S är kortast?', tn=2),
        tal('Hur många platser tas ut med h(n) = 0, om man räknar med S och M?', 7,
            [step('Kortast väg först', 'S, sedan A (7), B (9), D (10) och C (11).'),
             step('Bakom start', 'E får g(E) = 7 + 7 = 14 och tas ut före M, fast E ligger åt fel håll.'),
             step('M sist', 'M har g(M) = 10 + 12 = 22 via D och tas ut sist. Det blir 7 platser.')],
            'Ta ut platserna i ordning efter g(n), tills M har lägst g(n) av allt som ligger kvar i kön.',
            niva='C', tn=3),
        tal('Hur många platser tas ut med fågelvägen som h(n), om man räknar med S och M?', 4,
            [step('Från S', 'f(A) = 7 + 18 = 25, f(B) = 9 + 18 = 27, f(C) = 11 + 8 = 19 och f(D) = 10 + 8 = 18. D tas ut.'),
             step('D och C', 'Via D får M f(M) = 22 + 0 = 22. C har f(C) = 19 och tas ut, men via C blir g(M) = 23.'),
             step('M tas ut', 'f(M) = 22 är lägst. S, D, C och M är 4 platser.')],
            'Räkna f(n) = g(n) + h(n) för S:s grannar. Platserna bakom start får stora f(n).', niva='C', tn=3),
        val('Båda körningarna hittar samma väg. Vad visar jämförelsen om hur bra en heuristik är?', [
            alt('Fågelvägen gör att A* slipper undersöka platser åt fel håll', True,
                'Fågelvägen ligger närmare den verkliga vägen kvar än 0, utan att överskatta. Då behöver A* ta ut färre '
                'platser.'),
            alt('h(n) = 0 ger en längre väg', False,
                'h(n) = 0 överskattar aldrig, så A* hittar den kortaste vägen även då. Den undersöker bara fler platser.'),
            alt('Ju större h(n), desto bättre, vilket värde det än är', False,
                'h(n) får inte överskatta. Då kan A* missa den kortaste vägen.'),
            alt('Fågelvägen gör att A* behöver ta ut fler platser', False,
                'Med fågelvägen tas 4 platser ut, med h(n) = 0 tas 7 ut.')],
            [step('Samma väg', 'Båda heuristikerna överskattar aldrig, så båda körningarna hittar den kortaste vägen.'),
             step('Olika mycket arbete', 'Med fågelvägen tas 4 platser ut, med h(n) = 0 tas 7. En heuristik som ligger '
                  'nära den verkliga vägen kvar, men aldrig över, sparar arbete.')],
            'Jämför antalet uttag. Vilken av heuristikerna ligger närmast den verkliga vägen kvar?', niva='A', tn=4,
            papper='Båda körningarna hittar samma väg. Vad visar jämförelsen om hur bra en heuristik är? Motivera.'),
    ], 'h(n) = 0 överskattar aldrig men hjälper inte heller. Fågelvägen visar åt vilket håll målet ligger.',
        ['procedur', 'begrepp', 'resonemang'], omr='astar_varden')


def u_perfekt():
    pos = {'S': (30, 155), 'A': (155, 35), 'B': (155, 135), 'C': (155, 260), 'D': (305, 75), 'E': (300, 220),
           'M': (435, 150)}
    kanter = [('S', 'A', 9), ('S', 'B', 7), ('S', 'C', 11), ('A', 'D', 11), ('B', 'D', 9), ('B', 'E', 11),
              ('C', 'E', 9), ('D', 'M', 11), ('E', 'M', 10)]
    g = Graf(pos, kanter, mal='M', h='fagel', skala=20)
    from ai_grafsok import dijkstra
    exakt = dijkstra(g, 'M')
    p_ = astar(g.med_h(exakt, tillaten=True))
    assert exakt['B'] == 20 and [x[0] for x in p_[0]] == ['S', 'B', 'D', 'M']
    kontroll_astar(g, ['S', 'B', 'D', 'A', 'E', 'C', 'M'], ['S', 'B', 'D', 'M'], 27)
    g0 = Graf(pos, kanter, mal='M')
    intro = svg(g0, titel(g0, 'Vägkarta')) + p(
        'Talen vid vägarna är längder i km. A* söker den kortaste vägen från S till M. Med den perfekta heuristiken är '
        'h(n) längden på den kortaste vägen kvar från n till M. Fågelvägen till M är S 20, A 15, B 14, C 15, D 7, E 7 '
        'och M 0 km.')
    return uppgift('2.201', F_HEUR, intro, [
        tal('Vilket värde får h(B) med den perfekta heuristiken?', 20,
            [step('Vägarna från B', 'B → D → M är 9 + 11 = 20 km och B → E → M är 11 + 10 = 21 km.'),
             step('Den kortaste', 'Den perfekta heuristiken ger den kortaste av dem, h(B) = 20.')],
            'Räkna längden på båda vägarna från B till M.', niva='C', tn=3, enhet='km'),
        ordning('Vilka platser tas ut med den perfekta heuristiken, i ordning fram till och med M?', ['S', 'B', 'D', 'M'],
                [step('f(n) är hela vägens längd', 'Med perfekt h(n) är f(n) = g(n) + h(n) längden på den kortaste '
                      'vägen från S till M genom n.'),
                 step('Från S', 'f(A) = 9 + 22 = 31, f(B) = 7 + 20 = 27 och f(C) = 11 + 19 = 30. B tas ut.'),
                 step('Från B', 'f(D) = 16 + 11 = 27 och f(E) = 18 + 10 = 28. D tas ut, och sedan M med f(M) = 27.')],
                'Med den perfekta heuristiken är f(n) längden på hela den kortaste vägen genom n. Vilka platser har '
                'lägst f(n)?', niva='A', tn=4),
        tal('Hur många platser tas ut med fågelvägen som h(n), om man räknar med S och M?', 7,
            [step('Från S och B', 'f(B) = 7 + 14 = 21 är lägst. Via B får D f(D) = 16 + 7 = 23 och E f(E) = 18 + 7 = 25.'),
             step('D tas ut', 'M får f(M) = 27 + 0 = 27.'),
             step('A, E och C före M', 'f(A) = 9 + 15 = 24, f(E) = 25 och f(C) = 11 + 15 = 26 är lägre än 27. Alla tre '
                  'tas ut innan M.'),
             step('Platserna som tas ut till och med M', 'S, B, D, A, E, C och M är 7 platser.')],
            'Fågelvägen är mindre än den verkliga vägen kvar. Fler platser får då f(n) under 27.', niva='C', tn=3),
        val('Varför används inte den perfekta heuristiken i en riktig navigator?', [
            alt('För att räkna ut den måste man redan känna till den kortaste vägen från varje plats', True,
                'Den perfekta heuristiken kräver att problemet redan är löst. Fågelvägen går däremot snabbt att räkna '
                'ut.'),
            alt('Den överskattar ibland', False, 'Den perfekta heuristiken är exakt rätt och överskattar aldrig.'),
            alt('Den gör att A* tar ut fler platser', False,
                'Den gör tvärtom att A* bara tar ut platserna på den kortaste vägen.'),
            alt('Den ger fel väg', False, 'Med den perfekta heuristiken hittar A* den kortaste vägen direkt.')],
            [step('Bäst men dyr', 'Med den perfekta heuristiken tas bara S, B, D och M ut. Men för att veta att '
                  'h(B) = 20 måste man redan ha räknat ut den kortaste vägen från B.'),
             step('En bra heuristik', 'En bra heuristik ligger nära den verkliga vägen kvar, överskattar aldrig och går '
                  'snabbt att räkna ut, som fågelvägen.')],
            'Vad måste man veta för att kunna räkna ut h(n) med den perfekta heuristiken?', niva='A', tn=4,
            papper='Varför används inte den perfekta heuristiken i en riktig navigator?'),
    ], 'Ju närmare den verkliga vägen kvar h(n) ligger, utan att överskatta, desto färre platser behöver A* ta ut.',
        ['procedur', 'begrepp', 'resonemang'], omr='astar_varden')


def u_tre_heuristiker():
    intro = p('En reseplanerare söker den snabbaste bussresan med A*, och kostnaden är restid i minuter. Bussarna kör '
              'som fortast 90 km/h och i genomsnitt 50 km/h.') + bokstavslista_h([
        ('Heuristik 1', 'fågelvägen till målet delad med 90 km/h'),
        ('Heuristik 2', 'fågelvägen till målet delad med 50 km/h'),
        ('Heuristik 3', 'h(n) = 0')])
    assert 30 / 90 * 60 == 20
    return uppgift('2.202', F_HEUR, intro, [
        tal('Fågelvägen från en hållplats till målet är 30 km. Vilket värde ger heuristik 1?', 20,
            [step('Tid = sträcka / fart', '30 km / 90 km/h = 1/3 h.'),
             step('Till minuter', '1/3 · 60 = 20 minuter.')],
            'Hur lång tid tar 30 km i 90 km/h? Räkna om timmar till minuter.', tn=2, enhet='min'),
        val('Vilka heuristiker överskattar aldrig restiden kvar? Välj alla som stämmer.', [
            alt('Heuristik 1', True, 'Ingen buss kommer fram snabbare än rakt fram i 90 km/h, så restiden kvar är minst '
                'så lång.'),
            alt('Heuristik 2', False, 'En buss som kör fortare än 50 km/h en del av vägen kan komma fram snabbare än '
                'heuristik 2 säger. Då överskattar den.'),
            alt('Heuristik 3', True, 'Restiden kvar är aldrig mindre än 0.')],
            [step('Heuristik 1', 'Rakt fram i högsta fart är det snabbaste som går. Den överskattar aldrig.'),
             step('Heuristik 2', 'Genomsnittsfarten är lägre än högsta farten. En snabb resa kan ta kortare tid än '
                  'heuristiken säger.'),
             step('Heuristik 3', '0 minuter är aldrig mer än den verkliga restiden.')],
            'Kan en verklig resa någonsin gå snabbare än heuristiken säger?', niva='C', tn=3,
            papper='Vilka heuristiker överskattar aldrig restiden kvar?'),
        val('Vilken heuristik gör att A* hittar den snabbaste resan och samtidigt undersöker färst hållplatser?', [
            alt('Heuristik 1', True, 'Den överskattar aldrig och ligger närmare den verkliga restiden än 0. Då slipper '
                'A* undersöka hållplatser åt fel håll.'),
            alt('Heuristik 2', False, 'Den ger större värden men kan överskatta. Då kan A* missa den snabbaste resan.'),
            alt('Heuristik 3', False, 'Med h(n) = 0 hittar A* den snabbaste resan, men den undersöker många fler '
                'hållplatser.')],
            [step('Två krav', 'h(n) får inte överskatta, och den ska ligga så nära den verkliga restiden som möjligt.'),
             step('Heuristik 1 uppfyller båda', 'Heuristik 2 kan överskatta, och heuristik 3 ger ingen ledning alls.')],
            'En bra heuristik överskattar aldrig men ligger så nära den verkliga restiden som möjligt.', niva='A', tn=4,
            papper='Med vilken heuristik hittar A* den snabbaste resan med minst arbete?'),
        val('Vad kan hända om reseplaneraren använder heuristik 2?', [
            alt('A* kan föreslå en resa som inte är den snabbaste', True,
                'När h(n) överskattar kan en hållplats på den snabbaste resan se sämre ut än den är, och A* stoppar '
                'innan den har undersökts.'),
            alt('A* hittar ingen resa alls', False,
                'A* hittar fortfarande en resa till målet, men den behöver inte vara den snabbaste.'),
            alt('Ingenting, eftersom heuristiken bara påverkar ordningen', False,
                'Ordningen avgör när A* stoppar. Ett för stort h(n) kan göra att den snabbaste resan aldrig undersöks.')],
            [step('Heuristik 2 kan överskatta', 'En hållplats nära en snabb motorväg kan få ett för stort h(n).'),
             step('Följden', 'Hållplatsen tas ut för sent, och A* kan stoppa vid en långsammare resa.')],
            'Vad händer med f(n) för en hållplats där h(n) är större än den verkliga restiden kvar?', niva='A', tn=4,
            papper='Vad kan hända med heuristik 2? Motivera dina svar.'),
    ], 'En tillåten heuristik överskattar aldrig. Bland de tillåtna är den som ligger närmast den verkliga kostnaden bäst.',
        ['begrepp', 'resonemang'], omr='astar_varden')


def bokstavslista_h(par_):
    return ''.join(f'<p><strong>{k}:</strong> {v}.</p>' for k, v in par_)


# ======================================================================================== 4. När hittar metoden den bästa vägen?

def u_fyra_metoder():
    g = Graf({'S': (30, 150), 'A': (150, 40), 'B': (155, 170), 'C': (145, 260), 'D': (295, 50), 'E': (300, 170),
              'F': (290, 270), 'M': (445, 160)},
             [('S', 'A', 10), ('S', 'B', 10), ('S', 'C', 8), ('A', 'D', 11), ('A', 'M', 21), ('B', 'E', 10),
              ('C', 'F', 11), ('D', 'M', 12), ('E', 'M', 12), ('F', 'M', 10), ('E', 'F', 9)],
             mal='M', h='fagel', skala=20)
    _, _, far, _ = bfs(g, 'M')
    vb = bfs_vag(far, 'M')
    vd = dfs(g, 'M')[1]
    _, vg, kg_ = astar(g, girig=True)
    logg = kontroll_astar(g, ['S', 'C', 'B', 'A', 'E', 'F', 'M'], ['S', 'C', 'F', 'M'], 29)
    assert (vb, g.kostnad(vb)) == (['S', 'A', 'M'], 31) and (vd, g.kostnad(vd)) == (['S', 'A', 'D', 'M'], 33)
    assert (vg, kg_) == (['S', 'B', 'E', 'M'], 32)
    intro = figur(g, 'Vägkarta', hpos={'B': (0, 38), 'C': (0, 38), 'F': (0, 38), 'E': (24, -24)}) + p(
        'Kartan visar vägar mellan platser. Talen vid vägarna är längder i km, och vid varje plats står fågelvägen till '
        'målet M i km. Fyra program söker en väg från S till M: BFS, DFS, girig bäst först och A*. BFS och DFS tar '
        'grannarna i bokstavsordning och bryr sig inte om längderna.')
    return uppgift('2.203', F_BILLIG, intro, [
        vag_och_langd('Vilken väg hittar BFS, och hur lång är den?', vb, 31, 'km',
                      [step('Färst vägsträckor', 'När A tas ut läggs M in i kön med A som föregångare. När M senare '
                            'tas ut är vägen S → A → M, med bara två vägsträckor.'),
                       step('Längden på vägen som BFS hittar', 'S → A → M är 10 + 21 = 31 km.')],
                      'BFS letar efter vägen med färst vägsträckor. Finns det en väg till M med bara två?',
                      niva='E', tn=2),
        vag_och_langd('Vilken väg hittar DFS, och hur lång är den?', vd, 33, 'km',
                      [step('Djupet först', 'S → A, A:s första granne D och sedan D:s granne M.'),
                       step('Längden på vägen som DFS hittar', '10 + 11 + 12 = 33 km.')],
                      'Följ den första grannen i bokstavsordning från varje plats tills M nås.', niva='E', tn=2),
        vag_och_langd('Vilken väg hittar girig bäst först, och hur lång är den?', vg, 32, 'km',
                      [step('Från S', 'h(B) = 14 är lägst. A och C har h(n) = 15.'),
                       step('Från B', 'E har h(E) = 7, lägst i kön.'),
                       step('Från E', 'M har h(M) = 0. Vägen är S → B → E → M, 10 + 10 + 12 = 32 km.')],
                      'Ta alltid ut platsen med lägst fågelväg kvar.', niva='E', tn=2),
        vag_och_langd('Vilken väg hittar A*, och hur lång är den?', ['S', 'C', 'F', 'M'], 29, 'km',
                      [step('Från S', 'f(A) = 10 + 15 = 25, f(B) = 10 + 14 = 24 och f(C) = 8 + 15 = 23. C tas ut, och '
                            'F får f(F) = 19 + 9 = 28.'),
                       step('B och A', 'B tas ut och E får f(E) = 20 + 7 = 27. A tas ut och M får f(M) = 31 + 0 = 31.'),
                       step('E och F', 'E ger ingen kortare väg. F tas ut med f(F) = 28, och via F blir g(M) = 29.'),
                       step('M tas ut', 'f(M) = 29 är lägst. Vägen är S → C → F → M, 8 + 11 + 10 = 29 km.')],
                      'Räkna f(n) = g(n) + h(n) och ta alltid ut platsen med lägst f(n).', niva='C', tn=3),
        val('Vad visar jämförelsen?', [
            alt('Bara A* hittar säkert den kortaste vägen, eftersom den räknar med både vägen hittills och fågelvägen '
                'kvar', True, 'A* hittar 29 km. De andra hittar 31, 33 och 32 km.'),
            alt('BFS hittar alltid den kortaste vägen', False,
                'BFS hittar vägen med färst vägsträckor, S → A → M, men den är 31 km.'),
            alt('Girig bäst först hittar den kortaste vägen om fågelvägen är rätt uppmätt', False,
                'Girig bäst först tittar bara på h(n). Den valde B, och vägen blev 32 km.'),
            alt('DFS hittar den kortaste vägen om grannarna tas i bokstavsordning', False,
                'Bokstavsordningen gav vägen S → A → D → M på 33 km.')],
            [step('Resultaten', 'BFS 31 km, DFS 33 km, girig bäst först 32 km och A* 29 km.'),
             step('Vad metoderna tar hänsyn till', 'BFS räknar vägsträckor, DFS följer en fast ordning och girig bäst '
                  'först ser bara h(n). A* räknar f(n) = g(n) + h(n), och med en heuristik som aldrig överskattar '
                  'hittar den säkert den kortaste vägen.')],
            'Vad tar varje metod hänsyn till när den väljer nästa plats?', niva='A', tn=4,
            papper='Vad visar jämförelsen om när metoderna hittar den kortaste vägen? Motivera.'),
    ], 'BFS räknar vägsträckor, DFS följer en fast ordning, girig bäst först ser bara h(n) och A* räknar g(n) + h(n).',
        ['procedur', 'resonemang'], omr='viktade_vagar')


def u_bfs_lika():
    pos = {'S': (40, 120), 'A': (240, 40), 'B': (150, 210), 'C': (330, 210), 'M': (440, 120)}
    top = [('S', 'A'), ('A', 'M'), ('S', 'B'), ('B', 'C'), ('C', 'M')]
    g1 = Graf(pos, [(u, v, 4) for u, v in top], mal='M')
    g2 = Graf(pos, [(u, v, c) for (u, v), c in zip(top, [3, 12, 2, 3, 3])], mal='M')
    from ai_grafsok import dijkstra
    for g in (g1, g2):
        assert bfs_vag(bfs(g, 'M')[2], 'M') == ['S', 'A', 'M']
    assert g1.kostnad(['S', 'A', 'M']) == 8 == dijkstra(g1, 'S')['M']
    assert g2.kostnad(['S', 'A', 'M']) == 15 and dijkstra(g2, 'S')['M'] == 8
    intro = (p('<strong>Karta 1</strong>') + svg(g1, titel(g1, 'Karta 1'))
             + p('<strong>Karta 2</strong>') + svg(g2, titel(g2, 'Karta 2'))
             + p('Kartorna har samma vägar. Talen vid vägarna är längder i km. På karta 1 är alla vägar 4 km, och på karta '
                 '2 är de olika långa. BFS (grannar i bokstavsordning) söker en väg från S till M på båda kartorna.'))
    return uppgift('2.204', F_BILLIG, intro, [
        tal('Hur lång är vägen som BFS hittar på karta 1?', 8,
            [step('Färst vägsträckor', 'S → A → M har 2 vägsträckor och S → B → C → M har 3. BFS hittar S → A → M.'),
             step('Längden på karta 1', '2 · 4 = 8 km.')],
            'BFS hittar vägen med färst vägsträckor. Hur många har vägen via A?', tn=1, enhet='km'),
        tal('Hur lång är vägen som BFS hittar på karta 2?', 15,
            [step('Samma väg', 'BFS bryr sig inte om längderna, så den hittar S → A → M även här.'),
             step('Längden på karta 2', '3 + 12 = 15 km.')],
            'Ändrar längderna vilken väg BFS hittar?', tn=2, enhet='km'),
        tal('Hur lång är den kortaste vägen från S till M på karta 2?', 8,
            [step('Via B och C', 'S → B → C → M är 2 + 3 + 3 = 8 km.'),
             step('Fler vägsträckor men kortare väg', 'Vägen via A är 15 km. Vägen via B och C har fler vägsträckor men är kortare.')],
            'Räkna längden på båda vägarna från S till M.', niva='C', tn=3, enhet='km'),
        val('När hittar BFS säkert den kortaste vägen?', [
            alt('När alla vägar är lika långa', True,
                'Då är vägen med färst vägsträckor också den kortaste, som på karta 1.'),
            alt('När grannarna tas i bokstavsordning', False,
                'Bokstavsordningen gav vägen S → A → M på båda kartorna, men på karta 2 är den inte kortast.'),
            alt('Alltid', False, 'På karta 2 hittar BFS en väg på 15 km, fast det finns en på 8 km.'),
            alt('Aldrig', False, 'På karta 1 hittar BFS den kortaste vägen.')],
            [step('Karta 1', 'Alla vägar är 4 km. Färst vägsträckor betyder då kortast väg.'),
             step('Karta 2', 'Vägarna är olika långa. Vägen med färst vägsträckor är 15 km, men den kortaste är 8 km.'),
             step('BFS räknar vägsträckor, inte kilometer', 'BFS hittar säkert den kortaste vägen bara när alla vägsträckor kostar lika mycket.')],
            'Jämför karta 1 och karta 2. Vad skiljer dem åt?', niva='A', tn=4,
            papper='När hittar BFS säkert den kortaste vägen? Motivera med hjälp av kartorna.'),
    ], 'BFS räknar hur många vägsträckor en väg har, inte hur långa de är.', ['procedur', 'resonemang'],
        omr='viktade_vagar')


def u_dfs_ordning():
    g = Graf({'S': (40, 150), 'A': (150, 50), 'B': (280, 40), 'C': (400, 80), 'D': (170, 250), 'E': (330, 240),
              'M': (470, 170)},
             [('S', 'A', 10), ('A', 'B', 9), ('B', 'C', 9), ('C', 'M', 8), ('S', 'D', 9), ('D', 'E', 9), ('E', 'M', 8),
              ('A', 'D', 12)], mal='M')
    from ai_grafsok import dijkstra
    v1 = dfs(g, 'M')[1]
    g.omvand = True
    v2 = dfs(g, 'M')[1]
    g.omvand = False
    assert (v1, g.kostnad(v1)) == (['S', 'A', 'B', 'C', 'M'], 36) and (v2, g.kostnad(v2)) == (['S', 'D', 'E', 'M'], 26)
    assert dijkstra(g, 'S')['M'] == 26
    intro = figur(g, 'Vägkarta') + p(
        'Kartan visar vägar mellan platser. Talen vid vägarna är längder i km. DFS söker en väg från S till M två '
        'gånger: först med grannarna i bokstavsordning (A, B, C …) och sedan i omvänd bokstavsordning (M, E, D …). '
        'DFS går aldrig till en plats den redan har besökt.')
    return uppgift('2.205', F_BILLIG, intro, [
        vag_och_langd('Vilken väg hittar DFS med bokstavsordning, och hur lång är den?', v1, 36, 'km',
                      [step('Djupet först', 'S → A, eftersom A kommer före D. A:s första granne är B, B:s är C och C:s '
                            'är M.'),
                       step('Längden med bokstavsordning', '10 + 9 + 9 + 8 = 36 km.')],
                      'Välj alltid grannen som kommer först i alfabetet.', niva='E', tn=2),
        vag_och_langd('Vilken väg hittar DFS med omvänd bokstavsordning, och hur lång är den?', v2, 26, 'km',
                      [step('Djupet först', 'S → D, eftersom D kommer före A i omvänd ordning. D:s grannar i omvänd '
                            'ordning är S, E och A. S är besökt, så DFS går till E och sedan till M.'),
                       step('Längden med omvänd bokstavsordning', '9 + 9 + 8 = 26 km.')],
                      'Välj alltid grannen som kommer sist i alfabetet, och hoppa över platser som redan är besökta.',
                      niva='E', tn=2),
        tal('Hur lång är den kortaste vägen från S till M?', 26,
            [step('Jämför vägarna', 'S → D → E → M är 26 km, S → A → B → C → M är 36 km och vägar via kanten A–D blir '
                  'längre än 26 km.')],
            'Räkna längden på vägen över kartans övre del och på vägen över den nedre.', niva='C', tn=3, enhet='km'),
        val('Vad visar de två körningarna om DFS?', [
            alt('Vilken väg DFS hittar beror på grannordningen, så DFS ger ingen garanti för den kortaste vägen', True,
                'Samma karta gav 36 km med den ena ordningen och 26 km med den andra.'),
            alt('DFS med omvänd bokstavsordning hittar alltid den kortaste vägen', False,
                'Här hade den omvända ordningen tur. På en annan karta kan det bli tvärtom.'),
            alt('DFS räknar med vägarnas längd', False,
                'DFS tar grannarna i en bestämd ordning och bryr sig inte om längderna.'),
            alt('Båda körningarna hittar den kortaste vägen', False,
                'Med bokstavsordning blir vägen 36 km, längre än 26 km.')],
            [step('Två ordningar, två vägar', 'Bokstavsordning gav 36 km och omvänd ordning 26 km.'),
             step('DFS ger ingen garanti för den kortaste vägen', 'DFS följer den första grannen så långt det går. Om den vägen blir kort är tur, så DFS '
                  'ger ingen garanti för den kortaste vägen.')],
            'Bryr sig DFS om längderna när den väljer granne? Vad avgör då vilken väg den hittar?', niva='A', tn=4,
            papper='Vad visar de två körningarna om DFS? Motivera.'),
    ], 'DFS följer en fast grannordning och bryr sig inte om längderna. Ordningen avgör vilken väg den hittar.',
        ['procedur', 'resonemang'], omr='viktade_vagar')


# ======================================================================================== Billigaste väg i grafer, nivå E (2026-12-23)

def alla_vagar(g, a='S', b='M'):
    ut = []

    def rek(v):
        if v[-1] == b:
            ut.append((g.kostnad(v), v))
            return
        for m in g.grannar(v[-1]):
            if m not in v:
                rek(v + [m])
    rek([a])
    return sorted(ut)


def billigast(g, vag, kost, a='S', b='M'):
    v = alla_vagar(g, a, b)
    assert v[0] == (kost, vag) and v[1][0] > kost, v[:3]


def vag_kost(fraga, vag, kost, enhet, etikett, steg, led, niva='E', tn=2, papper=None):
    x = vag_och_langd(fraga, vag, kost, enhet, steg, led, niva=niva, tn=tn, papper=papper)
    x['d']['svarEtiketter'] = ['Vägen', f'{etikett} ({enhet})']
    return x


def kost_till(fraga, noder, varden, enhet, steg, led, niva='E', tn=2, papper=None):
    n = len(noder)
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'flera_delar', 'rättSvar': list(varden), 'tolerans': [0] * n, 'svarFormat': ['numeriskt'] * n,
         'svarEnhet': [enhet] * n, 'svarEtiketter': [f'Till {x} ({enhet})' for x in noder], 'svarsstruktur': 'ordnad'}
    svar = ', '.join(f'till {x} {v} {enhet}' for x, v in zip(noder, varden))
    return dict(d=d, steg=steg, svar=svar[0].upper() + svar[1:] + '.', papper=papper or fraga)


def graf_b(pos, kanter):
    return Graf(pos, kanter, mal='M')


P6 = {'S': (40, 140), 'A': (170, 50), 'B': (170, 230), 'C': (310, 60), 'D': (310, 220), 'M': (440, 140)}


def u_vandring():
    g = graf_b(P6, [('S', 'A', 25), ('S', 'B', 15), ('A', 'C', 20), ('B', 'D', 30), ('A', 'B', 12), ('C', 'M', 18),
                    ('D', 'M', 10), ('C', 'D', 14)])
    billigast(g, ['S', 'B', 'D', 'M'], 55)
    g2 = graf_b(P6, [k for k in g.kanter if k[:2] != ('D', 'M')])
    billigast(g2, ['S', 'A', 'C', 'M'], 63)
    intro = figur(g, 'Vandringsleder') + p('Kartan visar vandringsleder mellan rastplatser. Talen är gångtiden i '
                                            'minuter för varje led. Familjen Ek går från S till M.')
    return uppgift('2.206', F_BILLIG, intro, [
        tal('Hur lång tid tar vägen S → A → C → M?', 63,
            [step('Lägg ihop ledernas tider', '25 + 20 + 18 = 63 minuter.')],
            'Leta upp de tre lederna på kartan och lägg ihop deras tider.', tn=1, enhet='min'),
        vag_kost('Vilken väg tar kortast tid, och hur lång tid tar den?', ['S', 'B', 'D', 'M'], 55, 'min', 'Tid',
                 [step('Jämför vägarna', 'S → A → C → M tar 63 min, S → B → D → M tar 15 + 30 + 10 = 55 min och '
                       'S → B → A → C → M tar 15 + 12 + 20 + 18 = 65 min.'),
                  step('Den snabbaste', 'Vägar som går mellan A och B eller mellan C och D blir längre än 55 min. '
                       'S → B → D → M är snabbast.')],
                 'Räkna tiden för vägen över kartans övre del och för vägen över den nedre. Lönar det sig att byta '
                 'sida på vägen?'),
        vag_kost('Leden mellan D och M är avstängd. Vilken väg tar nu kortast tid, och hur lång tid tar den?',
                 ['S', 'A', 'C', 'M'], 63, 'min', 'Tid',
                 [step('Vägar utan D–M', 'Till M kommer man nu bara via C.'),
                  step('Snabbast till C', 'S → A → C tar 45 min, S → B → A → C tar 47 min och S → B → D → C tar '
                       '59 min.'),
                  step('Hela vägen', 'S → A → C → M tar 45 + 18 = 63 min.')],
                 'Utan leden D–M måste man gå in i M från C. Vilken väg till C är snabbast?', niva='C', tn=3),
    ], 'Lägg ihop tiderna längs varje väg och jämför.', ['procedur'], omr='viktade_vagar')


def u_elbil():
    pos = {'S': (40, 140), 'A': (220, 40), 'B': (150, 230), 'C': (300, 180), 'M': (440, 120)}
    g = graf_b(pos, [('S', 'A', 6), ('A', 'M', 9), ('S', 'B', 4), ('B', 'C', 3), ('C', 'M', 5), ('S', 'C', 9)])
    billigast(g, ['S', 'B', 'C', 'M'], 12)
    v = {1: ['S', 'A', 'M'], 2: ['S', 'B', 'C', 'M'], 3: ['S', 'C', 'M']}
    assert [g.kostnad(v[i]) for i in (1, 2, 3)] == [15, 12, 14]
    intro = figur(g, 'Vägar för en elbil') + p(
        'Talen vid vägarna är hur många kWh en elbil förbrukar på varje sträcka. Tabellen visar tre vägar från S till '
        'M.') + tabell(['Väg', 'Platser'], [[f'Väg {i}', ' → '.join(v[i])] for i in (1, 2, 3)])
    return uppgift('2.207', F_BILLIG, intro, [
        val('Vilken av de tre vägarna förbrukar minst energi?', [
            alt('Väg 2', True, 'Väg 2 förbrukar 4 + 3 + 5 = 12 kWh, minst av de tre.'),
            alt('Väg 1', False, 'Väg 1 förbrukar 6 + 9 = 15 kWh, mer än väg 2.'),
            alt('Väg 3', False, 'Väg 3 förbrukar 9 + 5 = 14 kWh, mer än väg 2.'),
            alt('Alla förbrukar lika mycket', False, 'Vägarna förbrukar 15, 12 och 14 kWh.')],
            [step('Förbrukningen för varje väg', 'Väg 1: 6 + 9 = 15 kWh. Väg 2: 4 + 3 + 5 = 12 kWh. Väg 3: 9 + 5 = '
                  '14 kWh.')],
            'Lägg ihop talen längs varje väg i tabellen.', tn=1),
        tal('Hur många kWh förbrukar bilen på den väg som förbrukar minst?', 12,
            [step('Väg 2 förbrukar minst', '4 + 3 + 5 = 12 kWh.')],
            'Det är summan för den väg du valde nyss.', tn=1, enhet='kWh'),
        tal('Hur många kWh mindre förbrukar väg 2 än väg 1?', 3,
            [step('Väg 1 minus väg 2', '15 − 12 = 3 kWh.')],
            'Räkna ut förbrukningen för väg 1 och dra bort förbrukningen för väg 2.', tn=1, enhet='kWh'),
    ], 'Summan längs en väg är vägens kostnad.', ['procedur'], omr='viktade_vagar')


def u_routrar():
    pos = {'S': (40, 140), 'A': (160, 50), 'C': (170, 220), 'B': (310, 40), 'D': (310, 200), 'M': (440, 120)}
    g = graf_b(pos, [('S', 'A', 4), ('S', 'C', 10), ('A', 'B', 7), ('A', 'C', 3), ('B', 'M', 5), ('C', 'D', 2),
                     ('D', 'M', 6), ('B', 'D', 4)])
    billigast(g, ['S', 'A', 'C', 'D', 'M'], 15)
    assert g.kostnad(['S', 'A', 'B', 'M']) == 16
    intro = figur(g, 'Datornätverk') + p('Bilden visar routrar i ett datornätverk. Talen är fördröjningen i '
                                         'millisekunder (ms) mellan två routrar. Ett meddelande skickas från S till M.')
    return uppgift('2.208', F_BILLIG, intro, [
        tal('Hur stor är fördröjningen längs S → A → B → M?', 16,
            [step('Lägg ihop fördröjningarna', '4 + 7 + 5 = 16 ms.')],
            'Följ vägen S → A → B → M och lägg ihop de tre talen.', tn=1, enhet='ms'),
        tal('Hur stor är den minsta fördröjningen från S till M?', 15,
            [step('Via C och D', 'S → A → C → D → M ger 4 + 3 + 2 + 6 = 15 ms.'),
             step('Den snabbaste vägen genom nätet', 'S → A → B → M ger 16 ms och S → C → D → M ger 10 + 2 + 6 = 18 ms. 15 ms är minst.')],
            'En väg med fler routrar kan ändå gå fortare. Pröva vägen som går ned via C.', tn=2, enhet='ms'),
        tal('Hur många routrar passerar meddelandet på den snabbaste vägen, utan S och M?', 3,
            [step('Routrarna på vägen', 'S → A → C → D → M passerar A, C och D, alltså 3 routrar.')],
            'Räkna bokstäverna mellan S och M på den snabbaste vägen.', tn=2),
    ], 'Den snabbaste vägen är den med minst sammanlagd fördröjning, inte den med färst routrar.', ['procedur'],
        omr='viktade_vagar')


def u_broar():
    pos = {'S': (40, 140), 'A': (240, 40), 'B': (140, 230), 'C': (270, 240), 'D': (380, 260), 'M': (450, 100)}
    g = graf_b(pos, [('S', 'A', 30), ('S', 'B', 10), ('A', 'M', 25), ('B', 'C', 10), ('C', 'D', 10), ('D', 'M', 15),
                     ('B', 'A', 40), ('C', 'M', 50)])
    billigast(g, ['S', 'B', 'C', 'D', 'M'], 45)
    assert [v for c, v in alla_vagar(g) if len(v) == 3] == [['S', 'A', 'M']]
    intro = figur(g, 'Broar mellan öar') + p('Bilden visar öar i en skärgård och broarna mellan dem. Talen är '
                                             'avgiften i kronor för att köra över bron. Lisa kör från ön S till ön M.')
    return uppgift('2.209', F_BILLIG, intro, [
        tal('Vad kostar den väg som har färst broar?', 55,
            [step('Färst broar', 'S → A → M går över bara två broar.'),
             step('Avgiften', '30 + 25 = 55 kr.')],
            'Hitta en väg till M med bara två broar och lägg ihop avgifterna.', tn=1, enhet='kr'),
        vag_kost('Vilken väg är billigast, och vad kostar den?', ['S', 'B', 'C', 'D', 'M'], 45, 'kr', 'Avgift',
                 [step('Över de små öarna', 'S → B → C → D → M kostar 10 + 10 + 10 + 15 = 45 kr.'),
                  step('Den billigaste vägen över broarna', 'S → A → M kostar 55 kr och S → B → C → M kostar 70 kr. 45 kr är billigast.')],
                 'Många billiga broar kan kosta mindre än få dyra. Pröva vägen längs de små öarna.'),
        val('Är den billigaste vägen också vägen med färst broar?', [
            alt('Nej, den billigaste vägen går över fyra broar', True,
                'Den billigaste vägen S → B → C → D → M har fyra broar, men vägen med färst broar har två.'),
            alt('Ja, de är alltid samma väg', False,
                'Här kostar vägen med två broar 55 kr, men vägen med fyra broar bara 45 kr.'),
            alt('Ja, eftersom varje bro kostar lika mycket', False, 'Broarna kostar olika mycket, från 10 till 50 kr.'),
            alt('Nej, den billigaste vägen har tre broar', False, 'S → B → C → D → M har fyra broar.')],
            [step('Jämför vägarna', 'Färst broar: S → A → M, 2 broar och 55 kr. Billigast: S → B → C → D → M, 4 '
                  'broar och 45 kr.'),
             step('Färst broar är inte alltid billigast', 'När broarna kostar olika mycket behöver vägen med färst broar inte vara billigast.')],
            'Jämför antalet broar och avgiften för de två vägarna du har hittat.', tn=2,
            papper='Är den billigaste vägen också vägen med färst broar? Motivera.'),
    ], 'Räkna avgiften för hela vägen, inte antalet broar.', ['procedur', 'resonemang'], omr='viktade_vagar')


def u_skidspar():
    g = graf_b(P6, [('S', 'A', 8), ('S', 'B', 5), ('A', 'C', 4), ('B', 'C', 9), ('B', 'D', 12), ('C', 'D', 3),
                    ('C', 'M', 15), ('D', 'M', 6)])
    billigast(g, ['S', 'A', 'C', 'D', 'M'], 21)
    billigast(g, ['S', 'A', 'C'], 12, b='C')
    intro = figur(g, 'Skidspår') + p('Kartan visar skidspår mellan stugor. Talen är hur många minuter det tar att åka '
                                     'varje spår. Amir startar vid stugan S.')
    return uppgift('2.210', F_BILLIG, intro, [
        tal('Hur många minuter tar den snabbaste vägen från S till C?', 12,
            [step('Två vägar till C', 'S → A → C tar 8 + 4 = 12 min och S → B → C tar 5 + 9 = 14 min.'),
             step('Den snabbaste', '12 min via A.')],
            'Det finns två vägar till C med två spår var. Jämför dem.', tn=1, enhet='min'),
        vag_kost('Vilken väg från S till M är snabbast, och hur lång tid tar den?', ['S', 'A', 'C', 'D', 'M'], 21,
                 'min', 'Tid',
                 [step('Bygg vidare från C', 'Från C tar C → M 15 min, men C → D → M bara 3 + 6 = 9 min.'),
                  step('Hela vägen', 'S → A → C → D → M tar 12 + 9 = 21 min.'),
                  step('De andra vägarna tar längre tid', 'S → B → D → M tar 5 + 12 + 6 = 23 min och S → A → C → M tar 27 min.')],
                 'Använd den snabbaste vägen till C. Är det snabbare att åka C → M direkt eller via D?'),
    ], 'Den snabbaste vägen till en stuga kan användas som en del av den snabbaste vägen längre fram.', ['procedur'],
        omr='viktade_vagar')


def u_dronare():
    pos = {'S': (40, 150), 'A': (200, 40), 'B': (150, 250), 'C': (290, 170), 'M': (440, 110)}
    g = graf_b(pos, [('S', 'A', 30), ('A', 'M', 35), ('S', 'B', 20), ('B', 'C', 15), ('C', 'M', 22), ('A', 'C', 10),
                     ('S', 'C', 45)])
    billigast(g, ['S', 'B', 'C', 'M'], 57)
    intro = figur(g, 'Flygsträckor för en drönare') + p(
        'En drönare ska leverera ett paket från S till M. Talen är hur många procent av batteriet den använder på varje '
        'sträcka. Den startar med fulladdat batteri.')
    return uppgift('2.211', F_BILLIG, intro, [
        tal('Hur många procent av batteriet använder drönaren på vägen S → A → M?', 65,
            [step('Batteriet på vägen S → A → M', '30 + 35 = 65 %.')],
            'Lägg ihop talen på sträckorna S–A och A–M.', tn=1, enhet='%'),
        vag_kost('Vilken väg använder minst batteri, och hur många procent?', ['S', 'B', 'C', 'M'], 57, '%', 'Batteri',
                 [step('Batteriet på varje väg', 'S → A → M: 65 %. S → C → M: 45 + 22 = 67 %. S → A → C → M: 30 + 10 + 22 = 62 %. '
                       'S → B → C → M: 20 + 15 + 22 = 57 %.'),
                  step('Vägen som använder minst batteri', 'S → B → C → M använder 57 %.')],
                 'Alla vägar till M går in via A eller C. Vilken väg till C är billigast?'),
        tal('Hur många procent av batteriet har drönaren kvar när den kommer fram den väg som använder minst?', 43,
            [step('Det som är kvar av batteriet', 'Drönaren började på 100 %. 100 − 57 = 43 %.')],
            'Fulladdat är 100 %. Dra bort det som vägen använder.', tn=2, enhet='%'),
    ], 'Lägg ihop procenten längs varje väg och välj den minsta summan.', ['procedur'], omr='viktade_vagar')


def u_falla():
    pos = {'S': (40, 140), 'A': (170, 50), 'B': (170, 230), 'C': (300, 140), 'M': (440, 140)}
    k = [('S', 'A', 3), ('S', 'B', 2), ('A', 'C', 4), ('B', 'M', 5), ('B', 'C', 2), ('C', 'M', 4), ('A', 'M', 9)]
    g = graf_b(pos, k)
    billigast(g, ['S', 'B', 'M'], 7)
    g2 = graf_b(pos, [(u, v, c + 6 if (u, v) == ('B', 'M') else c) for u, v, c in k])
    billigast(g2, ['S', 'B', 'C', 'M'], 8)
    intro = figur(g, 'Rum i ett spel') + p('En spelfigur ska ta sig från rummet S till skatten i M. Talen är hur många '
                                           'energipoäng det kostar att gå genom varje gång.')
    return uppgift('2.212', F_BILLIG, intro, [
        vag_kost('Vilken väg kostar minst energi, och hur många poäng kostar den?', ['S', 'B', 'M'], 7, 'poäng',
                 'Energi',
                 [step('Jämför vägarna', 'S → B → M: 2 + 5 = 7. S → B → C → M: 2 + 2 + 4 = 8. S → A → C → M: 3 + 4 + '
                       '4 = 11. S → A → M: 3 + 9 = 12.'),
                  step('Den billigaste vägen före fällan', 'S → B → M kostar 7 poäng.')],
                 'Räkna energin för de vägar som går via B och jämför med vägarna via A.'),
        vag_kost('En fälla gör gången mellan B och M 6 poäng dyrare. Vilken väg kostar nu minst, och hur många poäng '
                 'kostar den?', ['S', 'B', 'C', 'M'], 8, 'poäng', 'Energi',
                 [step('Den nya kostnaden', 'B–M kostar nu 5 + 6 = 11, så S → B → M kostar 2 + 11 = 13.'),
                  step('Andra vägar', 'S → B → C → M kostar fortfarande 8, och S → A → C → M kostar 11.'),
                  step('Den billigaste vägen med fällan', 'S → B → C → M med 8 poäng.')],
                 'Bara vägar som använder gången B–M blir dyrare. Vilken väg var näst billigast förut?', niva='C', tn=3),
    ], 'När en gång blir dyrare kan en annan väg bli billigast.', ['procedur'], omr='viktade_vagar')


def u_flyg_pris():
    pos = {'S': (40, 150), 'A': (180, 40), 'B': (330, 30), 'C': (160, 250), 'D': (320, 250), 'M': (450, 150)}
    g = graf_b(pos, [('S', 'A', 900), ('S', 'C', 600), ('A', 'M', 1100), ('B', 'M', 500),
                     ('C', 'A', 500), ('C', 'D', 700), ('D', 'M', 800), ('A', 'B', 300)])
    billigast(g, ['S', 'A', 'B', 'M'], 1700)
    assert g.kostnad(['S', 'C', 'D', 'M']) == 2100
    intro = figur(g, 'Flyglinjer') + p('Kartan visar flyglinjer mellan städer. Talen är biljettpriset i kronor för '
                                       'varje flygning. En resa med byten kostar summan av biljetterna.')
    return uppgift('2.213', F_BILLIG, intro, [
        tal('Vad kostar resan S → C → D → M?', 2100,
            [step('Tre biljetter', '600 + 700 + 800 = 2 100 kr.')],
            'Resan har tre flygningar. Lägg ihop deras priser.', tn=1, enhet='kr'),
        tal('Vad kostar den billigaste resan från S till M?', 1700,
            [step('Via A och B', 'S → A → B → M kostar 900 + 300 + 500 = 1 700 kr.'),
             step('Den billigaste av de tre biljetterna', 'S → A → M kostar 2 000 kr, S → C → A → B → M 1 900 kr och S → C → D → M 2 100 kr.')],
            'Det kan löna sig att byta flyg en gång extra. Jämför resorna som går via A.', tn=2,
            enhet='kr'),
        tal('Hur många byten har den billigaste resan?', 2,
            [step('Bytena', 'S → A → B → M byter flyg i A och i B, alltså 2 byten.')],
            'Ett byte görs i varje stad mellan S och M.', tn=2),
    ], 'Lägg ihop biljettpriserna längs varje resa.', ['procedur'], omr='viktade_vagar')


def u_lastbil():
    pos = {'S': (40, 140), 'A': (200, 50), 'B': (150, 230), 'C': (320, 200), 'M': (450, 90)}
    g = graf_b(pos, [('S', 'A', 7), ('S', 'B', 3), ('A', 'B', 2), ('A', 'C', 5), ('B', 'C', 9), ('C', 'M', 4),
                     ('A', 'M', 12)])
    for n, c in (('A', 5), ('B', 3), ('C', 10)):
        assert alla_vagar(g, 'S', n)[0][0] == c
    billigast(g, ['S', 'B', 'A', 'C', 'M'], 14)
    intro = figur(g, 'Vägar för en lastbil') + p('Talen vid vägarna är hur många liter diesel en lastbil gör av med '
                                                 'på varje sträcka. Lastbilen startar i S.')
    return uppgift('2.214', F_BILLIG, intro, [
        kost_till('Hur många liter går det åt på den billigaste vägen till A, till B och till C?', ['A', 'B', 'C'],
                  [5, 3, 10], 'liter',
                  [step('Till B', 'Direkt S → B kostar 3 liter.'),
                   step('Till A', 'Direkt S → A kostar 7 liter, men S → B → A kostar bara 3 + 2 = 5 liter.'),
                   step('Till C', 'Via A: 5 + 5 = 10 liter. Via B: 3 + 9 = 12 liter. Den billigaste är 10 liter.')],
                  'Börja med den plats som är billigast att nå. Kan den vägen göra en annan plats billigare?'),
        tal('Hur många liter går det åt på den billigaste vägen till M?', 14,
            [step('Två sätt att komma in i M', 'Via C: 10 + 4 = 14 liter. Via A: 5 + 12 = 17 liter.'),
             step('Den billigaste vägen till M', '14 liter, längs S → B → A → C → M.')],
            'Använd kostnaderna till A och C och lägg till den sista sträckan in i M.', tn=2, enhet='liter'),
    ], 'Den billigaste vägen till en plats kan gå via en annan plats, fast det finns en direkt väg.', ['procedur'],
        omr='viktade_vagar')


def u_orientering():
    pos = {'S': (40, 160), 'A': (230, 40), 'B': (140, 250), 'C': (260, 250), 'D': (360, 280), 'M': (450, 120)}
    k = [('S', 'A', 9), ('A', 'M', 14), ('S', 'B', 4), ('B', 'C', 5), ('C', 'D', 3), ('D', 'M', 4), ('B', 'A', 8),
         ('C', 'M', 11)]
    g = graf_b(pos, k)
    billigast(g, ['S', 'B', 'C', 'D', 'M'], 16)
    g2 = graf_b(pos, k + [('S', 'D', 10)])
    billigast(g2, ['S', 'D', 'M'], 14)
    intro = figur(g, 'Stigar mellan kontroller') + p('Kartan visar stigar i en orienteringsbana. Talen är hur många '
                                                     'minuter det tar att springa varje stig.')
    return uppgift('2.215', F_BILLIG, intro, [
        tal('Hur lång tid tar vägen S → A → M?', 23,
            [step('Tiden för S → A → M', '9 + 14 = 23 min.')], 'Två stigar. Lägg ihop deras tider.', tn=1, enhet='min'),
        vag_kost('Vilken väg från S till M är snabbast, och hur lång tid tar den?', ['S', 'B', 'C', 'D', 'M'], 16,
                 'min', 'Tid',
                 [step('Längs södra delen', 'S → B → C → D → M tar 4 + 5 + 3 + 4 = 16 min.'),
                  step('De andra vägarna tar längre tid', 'S → B → C → M tar 20 min och S → A → M tar 23 min.')],
                 'Stigarna i kartans nedre del är korta. Hur lång tid tar det att springa hela vägen där?'),
        tal('En ny stig mellan S och D tar 10 minuter. Hur lång tid tar den snabbaste vägen från S till M nu?', 14,
            [step('Den nya vägen', 'S → D → M tar 10 + 4 = 14 min.'),
             step('Den nya stigen slår den gamla vägen', 'Den gamla snabbaste vägen tog 16 min. 14 min är snabbare.')],
            'Räkna tiden för en väg som använder den nya stigen och jämför med den snabbaste vägen förut.',
            niva='C', tn=3, enhet='min'),
    ], 'En ny väg kan ge en snabbare väg till målet.', ['procedur'], omr='viktade_vagar')


def u_sjukhusrobot():
    g = graf_b(P6, [('S', 'A', 5), ('S', 'B', 7), ('A', 'C', 6), ('B', 'C', 3), ('C', 'M', 8), ('B', 'D', 4),
                    ('D', 'M', 6), ('A', 'B', 4)])
    billigast(g, ['S', 'B', 'D', 'M'], 17)
    assert g.kostnad(['S', 'A', 'C', 'M']) == 19 and g.kostnad(['S', 'B', 'C', 'M']) == 18
    intro = figur(g, 'Korridorer på ett sjukhus') + p(
        'En robot kör mediciner från förrådet S till avdelningen M. Talen är hur många minuter det tar att köra '
        'genom varje korridor.')
    return uppgift('2.216', F_BILLIG, intro, [
        tal('Hur lång tid tar vägen S → A → C → M?', 19,
            [step('Tiden för S → A → C → M', '5 + 6 + 8 = 19 min.')], 'Lägg ihop tiderna för korridorerna S–A, A–C och C–M.',
            tn=1, enhet='min'),
        val('Vilken av vägarna S → A → C → M och S → B → C → M går fortast?', [
            alt('S → B → C → M', True, 'Den tar 7 + 3 + 8 = 18 min, en minut mindre än vägen via A.'),
            alt('S → A → C → M', False, 'Den tar 19 min, men S → B → C → M tar 18 min.'),
            alt('De tar lika lång tid', False, 'Vägarna tar 19 och 18 min.'),
            alt('Det går inte att avgöra', False, 'Lägg ihop tiderna längs vägarna: 19 och 18 min.')],
            [step('Båda vägarna', 'S → A → C → M tar 19 min och S → B → C → M tar 7 + 3 + 8 = 18 min.')],
            'Räkna ut tiden för vägen via B och jämför med vägen via A.', tn=1),
        vag_kost('Vilken väg från S till M går allra fortast, och hur lång tid tar den?', ['S', 'B', 'D', 'M'], 17,
                 'min', 'Tid',
                 [step('Vägen via D', 'S → B → D → M tar 7 + 4 + 6 = 17 min.'),
                  step('Vägen via D slår de andra', 'Vägarna via C tar 18 och 19 min, och S → A → B → D → M tar 19 min.')],
                 'Alla vägar till M går in via C eller via D. Pröva också vägen via D.'),
    ], 'Jämför den sammanlagda tiden för alla vägar, även de som inte nämns i frågan.', ['procedur'],
        omr='viktade_vagar')


def u_paketpris():
    k = [('S', 'A', 40), ('S', 'B', 25), ('A', 'M', 30), ('B', 'A', 10), ('B', 'M', 60)]
    g = graf_b({'S': (0, 0), 'A': (1, 0), 'B': (0, 1), 'M': (1, 1)}, k)
    billigast(g, ['S', 'B', 'A', 'M'], 65)
    intro = p('Ett företag skickar paket mellan sina lager. Tabellen visar priset i kronor för att skicka ett paket '
              'mellan två lager. Ett paket ska skickas från lagret S till lagret M, och det får gå via andra lager.'
              ) + tabell(['Mellan', 'Pris (kr)'], [[f'{u} och {v}', c] for u, v, c in k])
    return uppgift('2.217', F_BILLIG, intro, [
        tal('Vad kostar det att skicka paketet S → A → M?', 70,
            [step('Priset för S → A → M', '40 + 30 = 70 kr.')], 'Leta upp priserna för S och A och för A och M i tabellen.',
            tn=1, enhet='kr'),
        vag_kost('Vilken väg är billigast, och vad kostar den?', ['S', 'B', 'A', 'M'], 65, 'kr', 'Pris',
                 [step('Rita gärna en graf', 'Lagren är noder och raderna i tabellen är kanter med priser.'),
                  step('Jämför vägarna', 'S → A → M: 70 kr. S → B → M: 25 + 60 = 85 kr. S → B → A → M: 25 + 10 + 30 '
                       '= 65 kr. S → A → B → M: 40 + 10 + 60 = 110 kr.'),
                  step('Den billigaste vägen går via B och A', 'S → B → A → M kostar 65 kr.')],
                 'Rita lagren som punkter och raderna i tabellen som linjer. Kan det löna sig att gå via två lager?'),
    ], 'En tabell med priser mellan platser kan ritas som en graf.', ['procedur'], omr='viktade_vagar')


def alla():
    U = [u_tunnelbana(), u_rykte(), u_flyg(), u_museum(), u_utan_kontroll(), u_byar(),
         u_grotta(), u_tre_versioner(), u_natverk(), u_park(), u_spel(),
         u_bil(), u_fjall(), u_tag(), u_stad(), u_skargard(), u_lager(), u_ambulans(), u_paketbud(), u_buss(), u_skog(),
         u_tva_appar(), u_noll(), u_perfekt(), u_tre_heuristiker(), u_fyra_metoder(), u_bfs_lika(), u_dfs_ordning(),
         u_vandring(), u_elbil(), u_routrar(), u_broar(), u_skidspar(), u_dronare(), u_falla(), u_flyg_pris(),
         u_lastbil(), u_orientering(), u_sjukhusrobot(), u_paketpris()]
    ids = [u['id'] for u in U]
    assert ids == [f'1.{i}' for i in range(109, 120)] + [f'2.{i}' for i in range(189, 218)], ids
    leds = [d['ledtrad'] for u in U for d in u['spelDelar']] + [u['ledtrad'] for u in U]
    assert len(leds) == len(set(leds)), 'samma ledtråd två gånger'
    return U


def main():
    skriv = '--skriv' in sys.argv
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    nya = alla()
    nya_id = {u['id'] for u in nya}
    gamla = {u['id'] for u in bank if u['id'] in nya_id}
    # Omgrupperingen sorterar banken, och efterbearbetningen och nivåskriptet körs sedan på nytt (som i
    # bygg-ai-sokproblem). Hela kedjan ger då samma bank vid omkörning.
    bank = [u for u in bank if u['id'] not in nya_id] + nya
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    delkort = sum(len(u['spelDelar']) for u in nya)
    print(f'{len(nya)} uppgifter, {delkort} delkort ({len(gamla)} fanns redan). Ändrad: {ut != src}')
    if skriv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
