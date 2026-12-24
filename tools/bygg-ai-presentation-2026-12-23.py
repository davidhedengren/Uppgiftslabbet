"""AI-banken 2026-12-23: uppgifter som följer lärarens presentation om sökalgoritmer (SCEN, sokalgoritmer.md).

Användaren frågade om påfyllnaden passar undervisningen och valde ”Utgå från presentationen”, utan Python-kod.
Uppgifterna tränar det som presentationen betonar men som banken hade lite av:
- målet upptäcks när det läggs in, men sökningen är klar först när det tas ut (bilden ”Hitta en väg från A till E”);
- barnen läggs in från vänster till höger, så DFS med stack tar höger gren först (”DFS följer en gren i taget”);
- DFS kan hitta ett mål längre bort fast ett närmare finns (”Vad hade DFS returnerat …”);
- BFS hittar lösningen med minst antal drag och behöver mer minne (”Fördelar/Nackdelar med BFS”);
- samma in- och uttag i en FIFO-kö, en stack och en prioritetskö (”Olika köer i algoritmer”).

1.130–1.135 (BFS och DFS i träd och grafer) och 2.218 (Uttag ur en prioritetskö). Varje svar räknas fram med
simuleringarna nedan, och skriptet stoppar om ett handskrivet svar skiljer sig. Kör sedan
bygg-ai-omgruppering-2026-11-11.py och bygg-ai-nivaer-2026-11-11.py, som behåller nivåerna härifrån. Idempotent;
torrkörning utan --skriv. Test: tools/ai-presentation-2026-12-23.test.js.
"""
import importlib.util
import json
import re
import os
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ai_figurer import search_tree  # noqa: E402

_spec = importlib.util.spec_from_file_location('am', os.path.join(HERE, 'bygg-ai-agenter-miljoer-2026-12-01.py'))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)
p, step, alt, val, bas, uppgift, bokstaver = M.p, M.step, M.alt, M.val, M.bas, M.uppgift, M.bokstaver
BANK = os.path.join(HERE, '..', 'uppgifterai.js')
F_BFS, F_DFS, F_PRIO = 'BFS i träd och grafer', 'DFS i träd och grafer', 'Uttag ur en prioritetskö'
KG_ORD = 'Skriv bokstäverna i ordning, åtskilda med kommatecken.'


def tal(fraga, svar, steg, led, niva='E', tn=1, papper=None):
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'numeriskt', 'rättSvar': svar, 'tolerans': 0, 'svarFormat': 'numeriskt', 'svarEnhet': None}
    return dict(d=d, steg=steg, svar=f'{svar}.', papper=papper or fraga)


def ordning(fraga, ratt, steg, led, niva='E', tn=2, papper=None, kg=KG_ORD):
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'kort_text', 'rättSvar': ', '.join(ratt), 'tolerans': None, 'svarFormat': 'namnordning',
         'svarEnhet': None, 'kgInstruktion': kg}
    return dict(d=d, steg=steg, svar=', '.join(ratt) + '.', papper=papper or fraga)


def mangd(sort, fraga, ratt, steg, led, **kw):
    x = bokstaver(fraga, ratt, steg, led, **kw)
    x['svar'] = f'{sort} {x["svar"]}'
    return x


# ======================================================================================== träd och sökningar

def lista(xs):
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' och ' + xs[-1]


def trad(barn, start, mal, ord_=''):
    """Ritar trädet. barn: nod -> barn från vänster till höger. Bladen får jämna avstånd, en förälder står mitt över
    sina barn. Titeln beskriver trädet så att testet kan läsa det."""
    pos, nasta = {}, [0]

    def placera(n, djup):
        bs = barn.get(n, [])
        for b in bs:
            placera(b, djup + 1)
        x = (pos[bs[0]][0] + pos[bs[-1]][0]) / 2 if bs else 40 + 70 * nasta[0]
        if not bs:
            nasta[0] += 1
        pos[n] = (int(x), 34 + 78 * djup)
    placera(start, 0)
    kanter = [(a, b) for a, bs in barn.items() for b in bs]
    bredd = max(x for x, _ in pos.values()) + 40
    delar = [f'{n} har {lista(bs)}' for n, bs in barn.items() if bs]
    titel = f'Sökträd{ord_} med {start} överst. ' + '. '.join(delar) + '.'
    if mal:
        titel += f' Målet är {mal[0]}.' if len(mal) == 1 else f' Målen är {lista(mal)}.'
    svg = search_tree(pos, kanter, start, set(mal), titel, max(bredd, 260))
    if not mal:  # inget mål: ta bort ”Mål” ur färgförklaringen
        svg, n = re.subn(r'<rect[^>]*/><text[^>]*>Mål</text>', '', svg)
        assert n == 1
    return svg


def bfs(barn, start, mal=()):
    """FIFO-kö, barnen läggs in från vänster till höger. Stoppar när ett mål tas ut.
    Ger (uttag, kön efter varje uttag, förälder, vem som lade in varje nod)."""
    q, ut, koer, far = deque([start]), [], [], {start: None}
    while q:
        n = q.popleft()
        ut.append(n)
        if n in mal:
            koer.append(list(q))
            break
        for b in barn.get(n, []):
            far[b] = n
            q.append(b)
        koer.append(list(q))
    return ut, koer, far


def dfs(barn, start, mal=(), hoger_forst=True):
    """Stack. Barnen läggs in från vänster till höger, så att den högra hamnar överst (som i presentationen), eller
    från höger till vänster om hoger_forst=False. Ger (uttag, stacken efter varje uttag, förälder, största stacken)."""
    s, ut, stackar, far, storst = [start], [], [], {start: None}, 1
    while s:
        n = s.pop()
        ut.append(n)
        if n in mal:
            stackar.append(list(s))
            break
        bs = barn.get(n, [])
        for b in (bs if hoger_forst else bs[::-1]):
            far[b] = n
            s.append(b)
        storst = max(storst, len(s))
        stackar.append(list(s))
    return ut, stackar, far, storst


def vag(far, mal):
    v = [mal]
    while far[v[0]]:
        v.insert(0, far[v[0]])
    return v


def storsta_ko(barn, start):
    q, storst = deque([start]), 1
    while q:
        n = q.popleft()
        q.extend(barn.get(n, []))
        storst = max(storst, len(q))
    return storst


INLAGG = 'Barnen läggs in från vänster till höger.'


# ======================================================================================== uppgifterna

def u_skattjakt():
    """Målet upptäcks när C tas ut, men BFS är klar först när M tas ut."""
    barn = {'S': ['A', 'B'], 'A': ['C', 'D'], 'B': ['E'], 'C': ['M'], 'D': ['F'], 'E': ['G']}
    ut, koer, far = bfs(barn, 'S', ['M'])
    assert ut == ['S', 'A', 'B', 'C', 'D', 'E', 'M'] and far['M'] == 'C' and koer[-1] == ['F', 'G']
    intro = trad(barn, 'S', ['M']) + p(
        'På en skattjakt leder varje lapp till nya gömställen. Trädet visar gömställena, och skatten ligger i M. Laget '
        'söker med BFS. ' + INLAGG + ' Ett gömställe läggs i kön när lappen som pekar dit hittas, och det undersöks '
        'när det tas ut ur kön.')
    return uppgift('1.130', F_BFS, intro, [
        val('Vilket gömställe tas ut ur kön i samma steg som M läggs in?', [
            alt('Gömstället C', True, 'M är barn till C. M läggs in när C tas ut och undersöks.'),
            alt('Gömstället M', False, 'M kan inte tas ut i samma steg som det läggs in. Det hamnar sist i kön.'),
            alt('Gömstället A', False, 'När A tas ut läggs C och D in. M ligger ett steg längre ned.'),
            alt('Gömstället S', False, 'S lägger bara in A och B.')],
            [step('M:s förälder', 'M sitter under C i trädet.'),
             step('Barnen läggs in när föräldern tas ut', 'När C tas ut läggs C:s barn M in sist i kön.')],
            'En nod läggs i kön när dess förälder tas ut.', tn=1),
        tal('Hur många gömställen tas ut ur kön, räknat med S och M?', 7,
            [step('Kön steg för steg', 'S lägger in A och B. A lägger in C och D. B lägger in E. C lägger in M. Kön '
                  'är nu D, E, M.'),
             step('M måste vänta på sin tur', 'D och E står före M och tas ut först. Sedan tas M ut och sökningen '
                  'stoppar.'),
             step('Räkna uttagen', 'S, A, B, C, D, E och M ger 7 uttag.')],
            'Skriv kön efter varje uttag och fortsätt tills M tas ut, inte bara tills M läggs in.', tn=2),
        mangd('Gömställena', 'Vilka gömställen ligger kvar i kön när M tas ut?', ['F', 'G'],
              [step('D och E tas ut före M', 'D lägger in F och E lägger in G. Båda hamnar efter M i kön.'),
               step('När M tas ut', 'Kvar i kön: F och G.')],
              'Vilka noder läggs in medan M står och väntar i kön?', niva='C', tn=3),
        val('Ella säger att sökningen kan sluta redan när M läggs in i kön. Vad gör BFS?', [
            alt('BFS kontrollerar om en nod är målet först när noden tas ut', True,
                'Algoritmen tar ut en nod, kontrollerar om den är målet och lägger annars in dess barn. Därför är '
                'lösningen hittad först när M tas ut.'),
            alt('BFS slutar när målet läggs in i kön', False,
                'M upptäcks när C tas ut, men BFS kontrollerar målet först vid uttaget.'),
            alt('BFS undersöker alltid hela trädet', False,
                'BFS stoppar när målet tas ut. F och G ligger kvar i kön och undersöks aldrig.'),
            alt('BFS kontrollerar målet när föräldern läggs in', False,
                'C läggs in när A tas ut. Då vet sökningen ingenting om M än.')],
            [step('Stegen i sökningen', 'Ta ut en nod, kontrollera om den är målet, lägg annars in dess barn i kön. '
                  'Upprepa tills målet tas ut eller kön är tom.'),
             step('Därför väntar BFS', 'M kontrolleras först när den tas ut. Det sker efter D och E.')],
            'Tänk på i vilken ordning stegen görs: ta ut, kontrollera, lägg in barnen.', tn=2,
            papper='Ella säger att sökningen kan sluta redan när M läggs in i kön. Har Ella rätt? Motivera.'),
    ], 'Målet läggs in i kön före det tas ut. Sökningen är klar först vid uttaget.', ['procedur', 'begrepp'],
        omr='bfs')


def u_tva_utgangar():
    """DFS tar höger gren först och hittar Q fast P ligger närmare (presentationens två F)."""
    barn = {'S': ['P', 'B'], 'P': ['C', 'D'], 'B': ['E', 'F'], 'F': ['G', 'Q']}
    ut, _, far, _ = dfs(barn, 'S', ['P', 'Q'])
    assert ut == ['S', 'B', 'F', 'Q'] and vag(far, 'Q') == ['S', 'B', 'F', 'Q']
    bu, _, _ = bfs(barn, 'S', ['P', 'Q'])
    assert bu == ['S', 'P']
    intro = trad(barn, 'S', ['P', 'Q']) + p(
        'En figur i ett datorspel letar efter en utgång. Trädet visar rummen, och P och Q är två utgångar. Spelet '
        'söker med DFS och en stack. ' + INLAGG + ' Sökningen stoppar när en utgång tas ut.')
    return uppgift('1.131', F_DFS, intro, [
        val('Vilken utgång hittar DFS?', [
            alt('Utgången Q', True, 'B läggs in efter P och ligger överst. DFS följer B:s gren ned till Q.'),
            alt('Utgången P', False, 'P läggs in före B och hamnar under B i stacken. P tas aldrig ut.'),
            alt('Båda utgångarna', False, 'Sökningen stoppar vid den första utgången som tas ut.'),
            alt('Ingen av utgångarna', False, 'Q nås längs den högra grenen.')],
            [step('S tas ut', 'P och sedan B läggs in. B ligger överst.'),
             step('Höger gren först', 'B tas ut och lägger in E och F. F ligger överst, tas ut och lägger in G och '
                  'Q. Q ligger överst och tas ut.')],
            'Vilket av S:s barn hamnar överst i stacken?', tn=2),
        ordning('Vilken väg hittar DFS? Skriv rummen från S till utgången.', ['S', 'B', 'F', 'Q'],
                [step('Följ grenen bakåt', 'Q lades in av F, F av B och B av S.'),
                 step('Vägen som DFS hittar till Q', 'S → B → F → Q, tre steg.')],
                'Gå bakåt från utgången: vilket rum lade in den i stacken?', tn=2),
        val('Jämför vägen som DFS hittar med vägen från S till P. Vad visar jämförelsen om DFS?', [
            alt('DFS hittar inte alltid den kortaste vägen', True,
                'DFS följer en gren hela vägen ned. Ett mål högre upp i en annan gren kan bli liggande.'),
            alt('DFS hittar alltid den kortaste vägen', False, 'Här är vägen till P ett steg, men DFS hittar en väg '
                'med tre steg.'),
            alt('DFS hittar alltid målet längst till höger', False, 'DFS tar den gren som ligger överst i stacken. '
                'Ett mål längre ned i en högergren hittas bara om grenen nås först.'),
            alt('DFS tar alltid ut färre noder än BFS', False, 'BFS skulle ta ut S och sedan P, alltså bara två '
                'noder.')],
            [step('Jämför vägarna', 'S → P har ett steg. S → B → F → Q har tre.'),
             step('Varför DFS missar P', 'P ligger under B i stacken. DFS hittar Q innan den backar till P.')],
            'Jämför antalet steg till P med antalet steg i vägen som DFS hittar.', tn=2),
    ], 'DFS följer grenen som ligger överst i stacken så långt det går innan den backar.', ['procedur', 'begrepp'],
        omr='dfs')


def u_mappar():
    """Höger gren först (presentationen) jämfört med vänster gren först."""
    barn = {'S': ['A', 'B'], 'A': ['C', 'D'], 'B': ['E', 'F'], 'D': ['M']}
    h, _, _, _ = dfs(barn, 'S', ['M'], hoger_forst=True)
    v, _, _, _ = dfs(barn, 'S', ['M'], hoger_forst=False)
    assert h == ['S', 'B', 'F', 'E', 'A', 'D', 'M'] and v == ['S', 'A', 'C', 'D', 'M'] and len(h) - len(v) == 2
    intro = trad(barn, 'S', ['M']) + p(
        'Trädet visar mapparna på ett USB-minne. Ett program letar efter en bild som ligger i mappen M. Det söker med '
        'DFS och en stack. ' + INLAGG + ' Sökningen stoppar när M tas ut.')
    return uppgift('1.132', F_DFS, intro, [
        val('Vilken mapp tas ut direkt efter S?', [
            alt('Mappen B', True, 'A läggs in först och B sist. B ligger överst och tas ut först.'),
            alt('Mappen A', False, 'A läggs in först och hamnar under B.'),
            alt('Mappen C', False, 'C läggs in först när A tas ut.'),
            alt('Mappen F', False, 'F är barn till B och läggs in först när B tas ut.')],
            [step('S tas ut', 'A och sedan B läggs i stacken.'),
             step('Överst ligger B', 'Den som läggs in sist tas ut först.')],
            'I en stack tas den nod ut som lades in sist.', tn=1),
        ordning('I vilken ordning tas mapparna ut, fram till och med M?', h,
                [step('Höger gren', 'B lägger in E och F. F tas ut, sedan E. De har inga undermappar.'),
                 step('Tillbaka till A', 'A tas ut och lägger in C och D. D ligger överst och lägger in M.'),
                 step('M', 'M tas ut och sökningen stoppar. C tas aldrig ut.')],
                'Skriv stacken efter varje uttag. Den högra mappen ligger alltid överst.', tn=2),
        tal('Hur många färre mappar tas ut om barnen i stället läggs in från höger till vänster?', 2,
            [step('Vänster gren först', 'Nu ligger det vänstra barnet överst. Uttagen blir S, A, C, D, M.'),
             step('Skillnaden mellan de två grenordningarna', 'Från vänster till höger: 7 uttag. Från höger till vänster: 5 uttag. Skillnaden är 2.')],
            'Gör om sökningen med den vänstra mappen överst och räkna uttagen i båda sökningarna.', niva='C', tn=3),
    ], 'I vilken ordning barnen läggs i stacken avgör vilken gren DFS följer först.', ['procedur', 'begrepp'],
        omr='dfs')


def u_lankar():
    """Hela trädet med BFS och DFS (höger först), och vilken som behöver mest minne."""
    barn = {'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['F', 'G']}
    b, _, _ = bfs(barn, 'A')
    d, _, _, storst = dfs(barn, 'A')
    assert b == list('ABCDEFG') and d == ['A', 'C', 'G', 'F', 'B', 'E', 'D'] and storst == 3
    assert storsta_ko(barn, 'A') == 4
    intro = trad(barn, 'A', []) + p(
        'En sökmotor följer länkar för att hitta alla sidor på en webbplats. Trädet visar sidorna, och A är '
        'startsidan. Hela trädet söks igenom, en gång med BFS och en gång med DFS. ' + INLAGG)
    return uppgift('1.133', F_DFS, intro, [
        ordning('I vilken ordning tar BFS ut sidorna?', b,
                [step('Nivå för nivå', 'Först A, sedan sidorna på nästa nivå, B och C, och sist D, E, F och G.')],
                'BFS tar ut en hel nivå innan den går vidare till nästa.', tn=1),
        ordning('I vilken ordning tar DFS ut sidorna?', d,
                [step('A tas ut', 'B och sedan C läggs i stacken. C ligger överst.'),
                 step('Höger gren', 'C lägger in F och G. G tas ut, sedan F.'),
                 step('Vänster gren', 'B tas ut och lägger in D och E. E tas ut, sedan D.')],
                'Lägg barnen i stacken från vänster till höger. Vilken sida ligger överst?', tn=2),
        val('Vilken av sökningarna har flest sidor i kön eller stacken på en gång?', [
            alt('BFS, med 4 sidor', True, 'När C har tagits ut väntar D, E, F och G i kön.'),
            alt('DFS, med 4 sidor', False, 'Stacken har som mest 3 sidor: B, F och G.'),
            alt('Båda har lika många', False, 'BFS har som mest 4 sidor i kön, DFS 3 i stacken.'),
            alt('DFS, med 7 sidor', False, 'Alla sju sidorna ligger aldrig i stacken samtidigt. Sidor som tas ut '
                'försvinner ur den.')],
            [step('BFS', 'Kön blir B, C, sedan C, D, E och sist D, E, F, G. Som mest 4.'),
             step('DFS', 'Stacken blir B, C, sedan B, F, G. Som mest 3.'),
             step('BFS behöver mer minne i breda träd', 'BFS måste hålla en hel nivå i kön. I breda träd kräver BFS mer minne.')],
            'Skriv kön och stacken efter varje uttag och räkna hur många sidor som väntar.', niva='C', tn=3),
    ], 'BFS tar ut sidorna nivå för nivå. DFS följer en gren i taget och börjar med den som ligger överst i stacken.',
        ['procedur', 'begrepp'], omr='dfs')


def u_pussel():
    """BFS hittar lösningen med minst antal drag, även när den ligger i den högra grenen."""
    barn = {'S': ['A', 'B'], 'A': ['C', 'D'], 'B': ['E', 'Q'], 'C': ['P']}
    ut, koer, far = bfs(barn, 'S', ['P', 'Q'])
    assert ut == ['S', 'A', 'B', 'C', 'D', 'E', 'Q'] and vag(far, 'Q') == ['S', 'B', 'Q'] and 'P' in koer[-1]
    intro = trad(barn, 'S', ['P', 'Q']) + p(
        'Trädet visar drag i ett pussel. Varje kant är ett drag, och P och Q är två olika lösningar. Pusslet söks med '
        'BFS. ' + INLAGG + ' Sökningen stoppar när en lösning tas ut.')
    return uppgift('1.134', F_BFS, intro, [
        ordning('I vilken ordning tas noderna ut ur kön?', ut,
                [step('Ett drag', 'S lägger in A och B.'),
                 step('Två drag', 'A lägger in C och D. B lägger in E och Q.'),
                 step('Tre drag', 'C tas ut och lägger in P sist i kön. D och E tas ut, och sedan Q.')],
                'Ta ut alla noder på en nivå innan du går vidare till nästa.', tn=2),
        tal('Hur många drag har lösningen som BFS hittar?', 2,
            [step('Följ lösningen bakåt', 'Q lades in av B, och B av S.'),
             step('Räkna dragen', 'S → B → Q är 2 drag.')],
            'Hur många kanter ligger mellan S och lösningen som tas ut?', tn=1),
        val('Kan det finnas en lösning med färre drag än den som BFS hittar?', [
            alt('Nej, BFS tar ut alla lägen med färre drag först', True,
                'Q nås efter två drag och P efter tre. BFS tar ut alla noder med två drag före dem med tre.'),
            alt('Ja, P ligger i den vänstra grenen och borde ha valts', False, 'A och C tas ut före B:s barn, men det '
                'är avståndet till S, inte grenen, som avgör. P ligger tre drag bort.'),
            alt('Ja, BFS stoppar innan den har sett alla lösningar', False, 'BFS stoppar vid den första lösningen, '
                'men alla lägen med färre drag har redan tagits ut då.'),
            alt('Nej, BFS jämför alla lösningar och väljer den bästa', False, 'BFS jämför ingenting. Den stoppar vid '
                'den första lösningen som tas ut, och den har minst antal drag eftersom BFS söker nivå för nivå.')],
            [step('Nivåer', 'Q ligger på nivå 2 och P på nivå 3.'),
             step('Ordningen i kön', 'Q läggs in när B tas ut. P läggs in senare, när C tas ut. Q står därför före P.'),
             step('Därför kan ingen kortare lösning finnas', 'När Q tas ut har alla lägen ett och två drag bort redan tagits ut. Ingen lösning med '
                  'färre drag kan ha missats.')],
            'Hur många drag från S ligger P och Q?', niva='C', tn=3),
    ], 'BFS provar först alla lägen ett drag bort, sedan alla två drag bort och så vidare.', ['procedur', 'begrepp'],
        omr='bfs')


def u_nyckel():
    """DFS: målet läggs in tidigt men får vänta längst ned i stacken."""
    barn = {'S': ['M', 'B'], 'B': ['C', 'D']}
    ut, stackar, _, _ = dfs(barn, 'S', ['M'])
    assert ut == ['S', 'B', 'D', 'C', 'M'] and stackar[0] == ['M', 'B']
    intro = trad(barn, 'S', ['M']) + p(
        'En hjälte i ett datorspel letar efter en nyckel. Trädet visar rummen, och nyckeln ligger i M. Spelet söker med '
        'DFS och en stack. ' + INLAGG + ' Ett rum undersöks när det tas ut ur stacken.')
    return uppgift('1.135', F_DFS, intro, [
        val('När läggs M in i stacken?', [
            alt('När S tas ut', True, 'M är barn till S och läggs in när S tas ut.'),
            alt('När B tas ut', False, 'B lägger in sina egna barn C och D.'),
            alt('När C tas ut', False, 'C har inga barn och lägger inte in något.'),
            alt('Först när alla andra rum är undersökta', False, 'M läggs in tidigt. Det är uttaget som dröjer.')],
            [step('S:s barn', 'S har barnen M och B. Båda läggs in när S tas ut.')],
            'Vilket rum är förälder till M?', tn=1),
        ordning('I vilken ordning tas rummen ut, fram till och med M?', ut,
                [step('S tas ut', 'M och sedan B läggs in. B ligger överst.'),
                 step('B:s gren', 'B lägger in C och D. D tas ut, sedan C.'),
                 step('Sist M', 'Nu ligger bara M kvar. M tas ut och sökningen stoppar.')],
                'Skriv stacken efter varje uttag. Vilket rum ligger längst ned?', tn=2),
        tal('Hur många rum tas ut efter att M har lagts in men innan M tas ut?', 3,
            [step('Mellan inlägg och uttag', 'B, D och C tas ut medan M ligger kvar längst ned.'),
             step('Rummen som tas ut under tiden', '3 rum.')],
            'Räkna uttagen mellan steget då M läggs in och steget då M tas ut.', tn=2),
    ], 'I en stack får en nod som läggs in tidigt vänta tills allt som läggs ovanpå den har tagits ut.',
        ['procedur', 'begrepp'], omr='dfs')


def u_skrivare():
    """Presentationens ”Olika köer i algoritmer”: samma in- och uttag i tre sorters köer."""
    sekv = [('in', 'A', 2), ('in', 'B', 3), ('in', 'C', 1), ('ut',), ('in', 'D', 1), ('in', 'E', 4)] + [('ut',)] * 4

    def kor(typ):
        k, ut = [], []
        for x in sekv:
            if x[0] == 'in':
                k.append((x[2], x[1]))
            elif typ == 'fifo':
                ut.append(k.pop(0)[1])
            elif typ == 'stack':
                ut.append(k.pop()[1])
            else:
                m = min(k)
                assert sum(1 for y in k if y[0] == m[0]) == 1, 'lika prioritet'
                k.remove(m)
                ut.append(m[1])
        return ut
    fifo, stack, prio = kor('fifo'), kor('stack'), kor('prio')
    assert fifo == list('ABCDE') and stack == ['C', 'E', 'D', 'B', 'A'] and prio == ['C', 'D', 'A', 'B', 'E']
    intro = p('Utskriftsjobben A (2), B (3) och C (1) skickas till en skrivare i den ordningen. Talet inom parentes '
              'är jobbets prioritet. Skrivaren skriver ut ett jobb. Sedan kommer D (1) och E (4), och skrivaren '
              'skriver ut resten. Samma jobb skickas till tre skrivare som sparar dem på olika sätt.')
    return uppgift('2.218', F_PRIO, intro, [
        ordning('I vilken ordning skriver en skrivare med en FIFO-kö ut jobben?', fifo,
                [step('Först in, först ut', 'Jobben skrivs ut i den ordning de kom: A, B, C, D, E. Prioriteten spelar '
                      'ingen roll.')],
                'I en FIFO-kö går det jobb först som har väntat längst.', tn=1),
        ordning('I vilken ordning skriver en skrivare med en stack ut jobben?', stack,
                [step('Första utskriften', 'C kom sist av A, B och C och skrivs ut först.'),
                 step('D och E läggs överst', 'Stacken är A, B, D, E nerifrån och upp. Jobben tas ut uppifrån: E, D, '
                      'B, A.')],
                'I en stack går det jobb först som kom in senast.', tn=2),
        ordning('I vilken ordning skriver en skrivare med en prioritetskö ut jobben, där lägst tal skrivs ut först?',
                prio,
                [step('Första utskriften', 'Av A (2), B (3) och C (1) har C lägst tal.'),
                 step('D och E kommer', 'Kvar är A (2), B (3), D (1) och E (4). De skrivs ut i ordningen D, A, B, E.'),
                 step('Lägg märke till D', 'D kom efter A och B men går före dem, eftersom D har lägst tal.')],
                'Leta varje gång upp jobbet med lägst tal bland dem som väntar.', tn=2),
    ], 'Samma jobb kommer i samma ordning. Det är bara sättet att välja nästa jobb som skiljer.',
        ['procedur', 'begrepp'], omr='prioritetsko')


def alla():
    U = [u_skattjakt(), u_tva_utgangar(), u_mappar(), u_lankar(), u_pussel(), u_nyckel(), u_skrivare()]
    ids = [u['id'] for u in U]
    assert ids == [f'1.{i}' for i in range(130, 136)] + ['2.218'], ids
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
    gamla_leds = {d.get('ledtrad') for u in bank if u['id'] not in nya_id for d in u.get('spelDelar') or []}
    assert not gamla_leds & {d['ledtrad'] for u in nya for d in u['spelDelar']}, 'ledtråd finns redan i banken'
    gamla = {u['id'] for u in bank if u['id'] in nya_id}
    bank = [u for u in bank if u['id'] not in nya_id] + nya
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    delkort = sum(len(u['spelDelar']) for u in nya)
    print(f'{len(nya)} uppgifter, {delkort} delkort ({len(gamla)} fanns redan). Ändrad: {ut != src}')
    if skriv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
