"""AI-banken 2026-12-01: gånglabyrinter utan öppna block i kapitel 1, och jämförelser mellan BFS och DFS.

Användaren (2026-12-01): labyrinterna ska vara färdiga gångar med några avstickare, utan att flera vita
rutor ligger bredvid varandra i block. 30 av 47 labyrinter i kapitel 1 (Oinformerad sökning) hade minst
ett öppet 2 × 2-block av gångrutor. Att jämföra flera algoritmer i samma labyrint är det mest värdefulla.

1. OMRITADE: de 30 labyrinterna är omritade. Kartorna står i ai-labyrintval.json (samma storlek, start
   och mål som förut, utom 1.18 där start och mål flyttade för att båda grannordningarna ska ge olika
   vägar). Id, område, delmoment, antal delkort, nivå och frågornas typ är oförändrade. Alla svar räknas
   om här ur kartan: rättSvar, flervalsalternativ med kommentarer, huvudfacit och delkortens facit.
   1.105 och 1.106 är öppna rutnät med flit och ändras inte.
2. JAMFOR: tio uppgifter får ett nytt delkort som jämför BFS och DFS i samma labyrint, antingen vilken
   sökning som undersöker flest rutor fram till målet eller hur många fler steg DFS-vägen har. C,
   träningsnivå 3, som de jämförelser som redan fanns (1.83 d, 1.85 d, 1.86 d, 1.90 e). Svaret på ”flest” är
   BFS i fem av uppgifterna och DFS i fyra, så att eleverna ser att det beror på labyrinten.
   1.83–1.90 behåller sina roller som jämförelsekartor (ai-mangdtraning-2026-11-12.test.js): i 1.83 undersöker
   DFS färre rutor och hittar en lika kort väg, i 1.85 färre rutor och en längre väg, i 1.86 och 1.90 en väg
   som är minst 4 steg längre.

Texten följer beslutet om korta uppgifter (agent/AI_KAP1_KORTARE_2026-12-01.md): grannordningen står i
delkortens kgInstruktion och i en rad först i huvudfacit, och flervalen finns bara i Kunskapsgymmets
delkort (utom 1.15 c och 1.18 c, som har kvar sina alternativ på papper).

Kör därefter bygg-ai-nivaer-2026-11-11.py, som lägger in ”Pröva på kartan” och jämförelsebilden i facit
(ai_labyrintdidaktik.tillampning). Torrkörning utan --skriv. Idempotent.
Test: tools/ai-gangar-2026-12-01.test.js.
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import ai_sokalgoritmer as A  # noqa: E402
from ai_bankredigering import corridors  # noqa: E402
from ai_figurer import maze, step, tab  # noqa: E402
from ai_labyrintdidaktik import kartval, vagval  # noqa: E402

BANK = os.path.join(HERE, '..', 'uppgifterai.js')
STD = A.STD
NEDFORST = (A.DOWN, A.RIGHT, A.UP, A.LEFT)
ORDNINGAR = {'↑ → ↓ ←': STD, '↓ → ↑ ←': NEDFORST}
RIKTNING = {A.UP: 'uppåt', A.RIGHT: 'åt höger', A.DOWN: 'nedåt', A.LEFT: 'åt vänster'}
ORD = {1: 'första', 2: 'andra', 3: 'tredje', 4: 'fjärde', 5: 'femte', 6: 'sjätte', 7: 'sjunde',
       8: 'åttonde', 9: 'nionde', 10: 'tionde'}
ORDTAL = {v: k for k, v in ORD.items()}

OMRITADE = ['1.01', '1.02', '1.06', '1.07', '1.15', '1.17', '1.18', '1.24', '1.25', '1.27', '1.31', '1.40',
            '1.43', '1.49', '1.50', '1.51', '1.53', '1.61', '1.62', '1.63', '1.83', '1.85', '1.86', '1.90',
            '1.99', '1.100', '1.101', '1.102', '1.103', '1.104']
# Nya jämförelser: uppgift → (sort, etikett). ”flest”: vilken sökning undersöker flest rutor fram till
# målet. ”steg”: hur många fler steg DFS-vägen har än BFS-vägen.
JAMFOR = {'1.01': ('flest', 'e'), '1.02': ('steg', 'e'), '1.07': ('flest', 'e'), '1.31': ('flest', 'd'),
          '1.43': ('flest', 'e'), '1.53': ('flest', 'e'), '1.62': ('flest', 'e'), '1.63': ('flest', 'e'),
          '1.85': ('flest', 'e'), '1.86': ('flest', 'e')}
KG_ORDNING = 'Grannarna prövas i ordningen ↑ → ↓ ←.'


def cn(c):
    return A.cname(c)


def namn(cs):
    return [cn(c) for c in cs]


def lista(xs):
    return ', '.join(xs)


def pil(xs):
    return ' → '.join(xs)


def och(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' och ' + xs[-1]


def ordtal(n):
    return ORD.get(n, f'{n}:e')


def ren(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()


# ---------------------------------------------------------------- sökningar

def dfs_med_foraldrar(rows, order=STD):
    """DFS som i ai_sokalgoritmer, men med föräldrar så att backningarna kan beskrivas."""
    start, goal = A.parse(rows)
    seen, ut, far = set(), [], {}

    def besok(n):
        seen.add(n)
        ut.append(n)
        if n == goal:
            return True
        for v in A.neigh(rows, n, order):
            if v not in seen:
                far[v] = n
                if besok(v):
                    return True
        return False

    besok(start)
    ref = A.dfs(rows, order=order)
    assert ut == ref['order']
    return ut, ref['path'], far


def dfs_berattelse(rows, order=STD):
    """Steg som beskriver DFS: en gång i taget, och varje backning vid stopp."""
    ut, _, far = dfs_med_foraldrar(rows, order)
    bitar, nu = [], [ut[0]]
    for a, b in zip(ut, ut[1:]):
        if A.manhattan(a, b) == 1 and far.get(b) == a:
            nu.append(b)
        else:
            bitar.append((nu, a, far[b]))
            nu = [b]
    bitar.append((nu, None, None))
    steg = []
    for i, (gang, stopp, tillbaka) in enumerate(bitar):
        if i == 0:
            rubrik = 'DFS följer gången så långt det går'
            text = pil(namn(gang)) + '.'
        else:
            prev = bitar[i - 1]
            rubrik = f'Det tar stopp i {cn(prev[1])}'
            text = f'DFS backar till {cn(prev[2])}, som har en obesökt granne, och fortsätter {pil(namn(gang))}.'
        steg.append(step(rubrik, text))
    return steg


def backningar(rows, order=STD):
    """(ruta där DFS fastnar, ruta den backar till) för varje backning, i besöksordning."""
    ut, _, far = dfs_med_foraldrar(rows, order)
    return [(i, a, far[b]) for i, (a, b) in enumerate(zip(ut, ut[1:]), 1) if far.get(b) != a]


def forsta_besok(K, k):
    """De k första DFS-besöken. Pilar bara när de följer en gång utan backning."""
    o = K.dorder[:k]
    stopp = [(cn(a), cn(b)) for i, a, b in backningar(K.rows) if i < k]
    if not stopp:
        return pil(o) + '.'
    return lista(o) + '. ' + ' '.join(f'I {a} tar det stopp, och DFS backar till {b}.' for a, b in stopp)


def kotabell(r, k):
    rader = [['Från början', cn(r['order'][0])]] + [[cn(n), ' '.join(namn(q)) or 'tom'] for n, q in r['snaps']]
    return tab(['Tas ut', 'Kön efter uttaget'], rader[:k])


def alt(txt, ratt, kommentar):
    return {'txt': txt, 'ratt': ratt, 'kommentar': kommentar}


def plats(x, ordning, verb):
    if x in ordning:
        return f'{x} {verb} som {ordtal(ordning.index(x) + 1)} ruta.'
    return f'{x} {"tas aldrig ut" if verb == "tas ut" else "besöks aldrig"} innan sökningen stoppar.'


def kth_alt(ordning, k, annan_k, annan, verb):
    """Rätt ruta, rutorna före och efter i ordningen och den ruta som den andra sökningen tar som nummer k."""
    ratt = ordning[k - 1]
    extra = [x for x in [annan_k] + ordning[k + 1:] if x not in (ratt, ordning[k - 2], ordning[k])][:1]
    val = sorted({ratt, ordning[k - 2], ordning[k], *extra})

    def kom(x):
        if x == ratt:
            return f'{x} {verb} som {ORD[k]} ruta.'
        c = plats(x, ordning, verb)
        if x == annan_k:
            c += f' Det är den ruta som {annan} skulle ta som {ORD[k]}.'
        return c
    return [alt(x, x == ratt, kom(x)) for x in val]


# ---------------------------------------------------------------- en karta, alla mått

class Karta:
    def __init__(self, rows):
        self.rows = rows
        self.s, self.g = A.parse(rows)
        self.b = A.bfs(rows)
        self.border = namn(self.b['order'])
        self.bvag = namn(self.b['path'])
        self.dorder, dvag, _ = dfs_med_foraldrar(rows)
        self.dorder = namn(self.dorder)
        self.dvag = namn(dvag)
        self.avst = A.dist_all(rows, self.s)
        self.nb, self.nd = len(self.border), len(self.dorder)
        self.lb, self.ld = len(self.bvag) - 1, len(self.dvag) - 1

    def grannar(self, c, order=STD):
        return [((c[0] + a, c[1] + b), (a, b)) for a, b in order if A.open_cell(self.rows, (c[0] + a, c[1] + b))]

    def ruta(self, namn_):
        return ord(namn_[0]) - 65, int(namn_[1:]) - 1


# ---------------------------------------------------------------- delfrågor

def del_(steg, svar, ratt, alts=None, fraga=None, papper=None, ledtrad=None, papper_alts=None, papper_svar=None):
    return dict(steg=steg, svar=svar, ratt=ratt, alts=alts, fraga=fraga, papper=papper, ledtrad=ledtrad,
                papper_alts=papper_alts, papper_svar=papper_svar)


def jamfor_steg(K):
    return [step('Sök i bredd', f'BFS tar ut {K.nb} rutor. Vägen till mål har {K.lb} steg.'),
            step('Sök på djupet', f'DFS besöker {K.nd} rutor. Vägen till mål har {K.ld} steg.')]


def bygg_del(u, d, K, enhet):
    F = ren(d['fraga'])
    alg = 'DFS' if 'DFS' in ren(u['spelIntro']) and 'BFS' not in ren(u['spelIntro']) else 'BFS'
    if d['svarstyp'] == 'numeriskt' or d['svarstyp'] == 'alternativ' and re.fullmatch(r'\d+', str(d['rättSvar'])):
        tal = lambda n: f'{n}{enhet}.'  # noqa: E731
    else:
        tal = lambda n: f'{n}.'  # noqa: E731
    ordning, vag = (K.dorder, K.dvag) if alg == 'DFS' else (K.border, K.bvag)

    if F == 'Ange i vilken ordning rutorna tas ut ur kön.':
        lager = {}
        for x in K.b['order']:
            lager.setdefault(K.avst[x], []).append(cn(x))
        steg = [step('BFS tar ut rutorna i ordning efter avstånd från start',
                     ' '.join(f'{n} steg: {lista(xs)}.' for n, xs in lager.items()))]
        kvar = namn(K.b['snaps'][-1][1])
        if kvar:
            steg.append(step('Kvar i kön när målet tas ut', f'{och(kvar)} har upptäckts men tas aldrig ut.'))
        return del_(steg, lista(K.border) + '.', lista(K.border))
    if F == 'Ange besöksordningen.':
        return del_(dfs_berattelse(K.rows), lista(K.dorder) + '.', lista(K.dorder))
    m = re.fullmatch(r'Ange vägen (?:DFS hittar )?till målet\.|Ange vägen DFS hittar och antalet steg\.', F)
    if m:
        if alg == 'BFS':
            steg = [step('Följ föregångarna', f'Börja i målet {K.bvag[-1]} och gå till den ruta som lade in det i kön. '
                         'Fortsätt så tillbaka till start.')]
        else:
            utanfor = [x for x in K.dorder if x not in K.dvag]
            steg = [step('Återvändsgränder ingår inte',
                         f'{och(utanfor)} besöks, men DFS backar därifrån.' if utanfor else 'DFS når målet utan att backa.')]
        led = None
        if re.fullmatch(r'<p>Fortsätt från [A-Z]\d+ i ordningen ↑ → ↓ ←\.</p>', d['ledtrad']):
            led = f'<p>Fortsätt från {K.dorder[2]} i ordningen ↑ → ↓ ←.</p>'  # 1.27 b bygger på a (tredje besöket)
        if 'antalet steg' in F:
            steg.append(step('Räkna stegen', f'{len(vag)} rutor ger {len(vag) - 1} steg.'))
            return del_(steg, pil(vag) + f', {len(vag) - 1} steg.', [lista(vag), len(vag) - 1])
        return del_(steg, pil(vag) + '.', lista(vag), ledtrad=led)
    m = re.fullmatch(r'Ange vägen DFS hittar med ordningen (.+)\. Hur många steg har vägen\?', F)
    if m:
        o = ORDNINGAR[m[1]]
        _, p, _ = dfs_med_foraldrar(K.rows, o)
        steg = dfs_berattelse(K.rows, o) + [step('Vägen', f'{pil(namn(p))}: {len(p)} rutor ger {len(p) - 1} steg.')]
        return del_(steg, pil(namn(p)) + f', {len(p) - 1} steg.', [lista(namn(p)), len(p) - 1])
    m = re.fullmatch(r'Hur många steg har vägen som DFS hittar med grannordningen (.+)\?', F)
    if m:
        _, p, _ = dfs_med_foraldrar(K.rows, ORDNINGAR[m[1]])
        steg = [step('Vägen', pil(namn(p)) + '.'), step('Räkna stegen', f'{len(p) - 1} steg.')]
        return del_(steg, tal(len(p) - 1), len(p) - 1)
    m = re.fullmatch(r'Hur många steg har vägen(?: som (BFS|DFS) (?:hittar|returnerar))?\?|'
                     r'Hur många steg har den kortaste vägen till målet\?|Hur många steg från start ligger målet\?', F)
    if m:
        if m.group(1):
            ordning, vag = (K.dorder, K.dvag) if m[1] == 'DFS' else (K.border, K.bvag)
        if 'kortaste' in F or 'från start ligger' in F:
            ordning, vag = K.border, K.bvag
        n = len(vag) - 1
        if d['svarstyp'] == 'alternativ':
            gammal = ' '.join(x['kommentar'] for x in d['alternativ'])
            if 'kortaste' in gammal:
                tredje = alt(str(K.lb), False, 'Detta är kortaste vägens längd. DFS med grannordningen ↑ → ↓ ← returnerar en längre väg.')
            else:
                tredje = alt(str(len(ordning)), False, 'Detta är antalet utforskade rutor, inte väglängden.')
            alts = [alt(str(n + 1), False, 'Detta räknar rutorna på vägen, inklusive start.'),
                    alt(str(n), True, 'En förflyttning räknas för varje par av intilliggande rutor.'), tredje]
            assert len({x['txt'] for x in alts}) == 3, u['id']
            return del_([step('Steg är övergångar', f'{n + 1} rutor på vägen ger {n} steg.')], tal(n), str(n), alts)
        steg = [step('Vägen' if alg == 'DFS' or m.group(1) == 'DFS' else 'Följ föregångarna från målet', pil(vag) + '.'),
                step('Räkna stegen', f'{n + 1} rutor ger {n} steg.')]
        return del_(steg, tal(n), n)
    if re.fullmatch(r'Hur många rutor tas ut ur kön, inklusive start och mål\?', F):
        return del_([step('Hela uttagsordningen', lista(K.border) + '.')], tal(K.nb), K.nb)
    if re.fullmatch(r'Hur många rutor (?:besöks|besöker DFS), inklusive start och mål\?', F):
        return del_([step('Hela besöksordningen', lista(K.dorder) + '.')], tal(K.nd), K.nd)
    m = re.fullmatch(r'Vilken ruta tas ut ur kön som (\w+) ruta\?', F)
    if m:
        k = ORDTAL[m[1]]
        o = K.border
        steg = [step('Kön efter varje uttag', kotabell(K.b, k)),
                step(f'{o[k - 1]} står först i kön',
                     f'Efter att {o[k - 2]} har tagits ut står {o[k - 1]} först i kön och tas ut som {ORD[k]} ruta.')]
        return del_(steg, o[k - 1] + '.', o[k - 1], kth_alt(o, k, K.dorder[k - 1], 'DFS', 'tas ut'))
    m = re.fullmatch(r'Vilken ruta besöks som (\w+) ruta, räknat med start\?', F)
    if m:
        k = ORDTAL[m[1]]
        o = K.dorder
        steg = [step('DFS fortsätter alltid från den senast besökta rutan',
                     'Grannarna prövas i ordningen ↑ → ↓ ←, och DFS backar bara när det tar stopp.'),
                step(f'De {k} första besöken', forsta_besok(K, k))]
        return del_(steg, o[k - 1] + '.', o[k - 1], kth_alt(o, k, K.border[k - 1], 'BFS', 'besöks'))
    m = re.fullmatch(r'Hur många rutor ligger exakt (\d+) steg från start\?', F)
    if m:
        n = int(m[1])
        xs = sorted(cn(c) for c, v in K.avst.items() if v == n)
        assert xs, u['id']
        return del_([step('Räkna steg utåt från start', f'Rutorna {n} steg bort: {lista(xs)}.')], tal(len(xs)), len(xs))
    m = re.fullmatch(r'Vilka rutor ligger exakt (\d+) steg från start\?', F)
    if m:
        n = next(k for k in (int(m[1]), 4, 3) if sum(v == k for v in K.avst.values()) == 2)
        xs = sorted(cn(c) for c, v in K.avst.items() if v == n)
        R, C = len(K.rows), len(K.rows[0])
        tabell = tab([''] + [str(c + 1) for c in range(C)],
                     [[chr(65 + r)] + ['vägg' if K.rows[r][c] == '#' else str(K.avst[(r, c)]) for c in range(C)]
                      for r in range(R)])
        steg = [step('Räkna steg utåt från start', 'Grannarna till start ligger 1 steg bort. Deras nya grannar ligger 2 steg '
                     'bort, och så vidare. Tabellen visar antal steg för varje vit ruta.', tabell),
                step(f'Rutorna med talet {n}', f'{och(xs)} ligger {n} steg från start.')]
        ny = f'Vilka rutor ligger exakt {n} steg från start?'
        return del_(steg, och(xs) + '.', lista(xs), fraga=f'<p>{ny}</p>', papper=ny)
    if F.startswith('Vilken vit ruta tas aldrig ut ur kön innan BFS tar ut målet?'):
        tagna = set(K.border)
        aldrig = [cn(c) for c in K.avst if K.rows[c[0]][c[1]] == '.' and cn(c) not in tagna]
        assert len(aldrig) == 1, (u['id'], aldrig)
        x = aldrig[0]
        dx = K.avst[K.ruta(x)]
        if dx > K.lb:
            forkl = (f'{x} ligger {dx} steg från start. Målet ligger {K.lb} steg bort och tas ut innan någon ruta som '
                     f'ligger {dx} steg bort.')
        else:
            forkl = f'{x} ligger lika långt från start som målet, {dx} steg, men läggs in i kön efter målet.'
        val = [alt(x, True, f'{x} ligger {dx} steg från start och tas aldrig ut före målet.')]
        lika = [y for y in K.border[:-1] if K.avst[K.ruta(y)] == K.lb]
        nara = [y for y in K.border if K.avst[K.ruta(y)] == K.lb - 1 and y not in K.bvag]
        pa_vag = [y for y in K.bvag[-3:-1]]
        for grupp, kom in ((lika, '{y} ligger {d} steg från start, lika långt som målet, och tas ut före målet.'),
                           (nara, '{y} ligger {d} steg från start och tas ut innan någon ruta som ligger {d1} steg bort.'),
                           (pa_vag, '{y} ligger på vägen till målet och tas ut före det.'),
                           (K.border[-2:0:-1], '{y} ligger {d} steg från start och tas ut före målet.')):
            for y in grupp:
                if len(val) < 4 and y not in [v['txt'] for v in val]:
                    dy = K.avst[K.ruta(y)]
                    val.append(alt(y, False, kom.format(y=y, d=dy, d1=dy + 1)))
                    break
        while len(val) < 4:
            y = next(y for y in K.border[-2:0:-1] if y not in [v['txt'] for v in val])
            val.append(alt(y, False, f'{y} ligger {K.avst[K.ruta(y)]} steg från start och tas ut före målet.'))
        val.sort(key=lambda v: (v['txt'][0], int(v['txt'][1:])))
        return del_([step('BFS tar ut rutorna i ordning efter avstånd', forkl)], x + '.', x, val, papper_alts=True,
                    ledtrad=f'<p>Hur många steg från start ligger {x}?</p>')
    if F == 'Vilka besökta rutor ingår inte i vägen?':
        xs = [x for x in K.dorder if x not in K.dvag]
        steg = [step('Jämför besöksordningen med vägen', f'{K.nd} rutor besöks och {len(K.dvag)} av dem ingår i vägen.')]
        return del_(steg, och(xs) + '.', lista(xs))
    if F == 'Ange de sex första rutorna som tas ut ur kön.':
        forsta = K.border[:6]
        g = namn(c for c, _ in K.grannar(K.s))
        steg = [step(f'{K.border[0]} lägger in {och(g)}', 'Ordningen ↑ → ↓ ← avgör i vilken ordning de läggs in.'),
                step('Kön efter varje uttag', kotabell(K.b, 6))]
        return del_(steg, lista(forsta) + '.', lista(forsta))
    if F == 'I vilken ordning läggs rutorna in i kön när start tas ut?':
        delar = []
        for a, b in STD:
            c = (K.s[0] + a, K.s[1] + b)
            if 0 <= c[0] < len(K.rows) and 0 <= c[1] < len(K.rows[0]):
                delar.append(f'{RIKTNING[(a, b)]} {cn(c)}' + (' är en vägg' if K.rows[c[0]][c[1]] == '#' else ''))
        g = namn(c for c, _ in K.grannar(K.s))
        text = och(delar) + '.'
        return del_([step('Pröva grannarna i ordningen ↑ → ↓ ←', text[0].upper() + text[1:])], lista(g) + '.', lista(g))
    if F == 'Vilken ruta tas ut efter start?':
        gr = K.grannar(K.s)
        g = namn(c for c, _ in gr)
        forst = g[0]
        nara = min(g, key=lambda x: (A.manhattan(K.ruta(x), K.g), x))
        val = [alt(forst, True, f'{forst} lades in först och står först i kön.')]
        for i, x in enumerate(g[1:], 2):
            kom = (f'{x} ligger närmast målet, men BFS tar ut rutorna i den ordning de lades in.' if x == nara
                   else f'{x} lades in som {ORD[i]} ruta.')
            val.append(alt(x, False, kom))
        for a, b in STD:
            c = (K.s[0] + a, K.s[1] + b)
            if 0 <= c[0] < len(K.rows) and 0 <= c[1] < len(K.rows[0]) and K.rows[c[0]][c[1]] == '#' and len(val) < 4:
                val.append(alt(cn(c), False, f'{cn(c)} är en vägg och kan inte läggas in i kön.'))
        val.sort(key=lambda v: (v['txt'][0], int(v['txt'][1:])))
        riktning = RIKTNING[gr[0][1]].replace('åt ', '')
        steg = [step('Den först inlagda rutan tas ut först', f'{forst} lades in först, eftersom {riktning} prövas före de andra riktningarna.')]
        return del_(steg, forst + '.', forst, val)
    if F == 'Vilken ruta tas ut direkt före målet?':
        x = K.border[-2]
        far = K.bvag[-2]
        steg = [step('De sista uttagen', lista(K.border[-5:]) + '.'),
                step(f'{x} tas ut direkt före målet',
                     f'{x} ligger {K.avst[K.ruta(x)]} steg från start' +
                     (', lika långt som målet, och lades in i kön före målet.' if K.avst[K.ruta(x)] == K.lb else '.'))]
        val = [alt(x, True, f'{x} ligger {K.avst[K.ruta(x)]} steg från start och lades in i kön före målet.')]
        if far != x:
            val.append(alt(far, False, f'{far} lägger in målet men tas ut tidigare, som {ordtal(K.border.index(far) + 1)} ruta.'))
        for y in reversed(K.border[1:-2]):
            if len(val) < 4 and y not in [v['txt'] for v in val]:
                val.append(alt(y, False, f'{y} tas ut som {ordtal(K.border.index(y) + 1)} ruta.'))
        val.sort(key=lambda v: (v['txt'][0], int(v['txt'][1:])))
        return del_(steg, x + '.', x, val)
    if F == 'Hittade DFS den kortaste vägen?':
        assert K.ld > K.lb, u['id']
        gren, bval, dval = vagval(K.b['path'], A.dfs(K.rows)['path'])
        ratt = f'Nej, det finns en väg med {K.lb} steg.'
        val = [alt('Ja, DFS hittar alltid den kortaste vägen.', False,
                   'DFS följer en gång så långt det går och kan därför hitta en lång väg först.'),
               alt(ratt, True, f'BFS hittar vägen {pil(K.bvag)}, som har {K.lb} steg.'),
               alt('Ja, det finns ingen annan väg till målet.', False,
                   f'Det finns en kortare väg: från {gren} går den till {bval} i stället för till {dval}.'),
               alt(f'Nej, det finns en väg med {K.lb - 1} steg.', False,
                   f'Ingen väg är kortare än {K.lb} steg. Så många steg har vägen som BFS hittar.')]
        steg = [step('Jämför med BFS', f'BFS hittar {K.lb} steg: {pil(K.bvag)}. DFS-vägen har {K.ld} steg.')]
        return del_(steg, ratt, ratt, val)
    if F == 'Är vägen som DFS hittar en av de kortaste vägarna?':
        lika = K.ld == K.lb
        val = [alt('Ja', lika, f'Ingen väg är kortare än {K.lb} steg.' if lika else f'Det finns en väg med {K.lb} steg.'),
               alt('Nej', not lika, f'DFS-vägen har {K.ld} steg, men en kortaste väg har bara {K.lb}.' if not lika
                   else f'DFS-vägen har {K.lb} steg, lika många som en kortaste väg.')]
        steg = [step('Jämför med BFS', f'BFS hittar en kortaste väg med {K.lb} steg. DFS-vägen har {K.ld} steg.')]
        return del_(steg, ('Ja' if lika else 'Nej') + '.', 'Ja' if lika else 'Nej', val)
    if F == 'Hittar BFS en kortare väg i samma labyrint?':
        assert K.ld == K.lb, u['id']
        ratt = f'Nej, båda vägarna har {K.lb} steg.'
        val = [alt('Ja, BFS hittar alltid en kortare väg än DFS.', False, 'BFS hittar en kortaste väg, men DFS kan råka hitta en lika kort.'),
               alt(ratt, True, f'BFS-vägen {pil(K.bvag)} har också {K.lb} steg.'),
               alt(f'Ja, BFS hittar en väg med {K.lb - 1} steg.', False, f'Ingen väg är kortare än {K.lb} steg.')]
        steg = [step('Den kortaste vägen', f'BFS hittar en kortaste väg med {K.lb} steg: {pil(K.bvag)}. DFS-vägen har också {K.ld} steg.')]
        return del_(steg, ratt, ratt, val)
    if F.startswith('Med ordningen ↑ → ↓ ← hittar DFS en väg med'):
        o1, p1, _ = dfs_med_foraldrar(K.rows, STD)
        o2, p2, _ = dfs_med_foraldrar(K.rows, NEDFORST)
        l1, l2 = len(p1) - 1, len(p2) - 1
        assert p1 != p2 and l1 > K.lb == l2 and len(o2) < len(o1), u['id']
        fler = 'Med ordningen ↓ → ↑ ← besöker DFS fler rutor.'
        val = [alt('DFS hittar alltid den kortaste vägen.', False,
                   f'Med ordningen ↑ → ↓ ← hittar DFS en väg med {l1} steg, fast det finns en med {K.lb} steg.'),
               alt('Grannordningen kan ändra vilken väg DFS hittar.', True, 'De två ordningarna ger olika vägar i samma labyrint.'),
               alt(f'BFS hade hittat en väg med {K.lb} steg.', True,
                   f'BFS hittar en kortaste väg när alla steg kostar lika mycket, och den kortaste vägen har {K.lb} steg.'),
               alt(fler, False, f'Den besöker {len(o2)} rutor' + (', alla på vägen' if len(o2) == len(p2) else '') +
                   f'. Med ↑ → ↓ ← besöks {len(o1)} rutor.')]
        steg = [step('Jämför de två vägarna', f'Samma labyrint ger en väg med {l1} steg och en med {l2} steg. '
                     'Det är grannordningen som avgör vilken väg DFS hittar.'),
                step('BFS hittar en kortaste väg', f'När varje steg kostar lika mycket hittar BFS en väg med minst antal steg, här {K.lb}.')]
        ratta = [v['txt'] for v in val if v['ratt']]
        fraga = (f'<p>Med ordningen ↑ → ↓ ← hittar DFS en väg med {l1} steg, och med ordningen ↓ → ↑ ← en väg med {l2} steg. '
                 'Vilka påståenden stämmer? Välj alla som stämmer.</p>')
        svar = ' och '.join(f'”{x.rstrip(".")}”' for x in ratta) + '.'
        papper = ' och '.join(chr(65 + i) for i, v in enumerate(val) if v['ratt']) + '.'
        return del_(steg, svar, ratta, val, fraga=fraga, papper_alts=True, papper_svar=papper)
    if F.startswith('Vilket påstående stämmer för alla labyrinter'):
        _, p1, _ = dfs_med_foraldrar(K.rows, STD)
        _, p2, _ = dfs_med_foraldrar(K.rows, NEDFORST)
        l1, l2 = len(p1) - 1, len(p2) - 1
        assert l1 == K.lb < l2, u['id']
        val = [dict(x) for x in d['alternativ']]
        for x in val:
            if x['txt'] == 'DFS hittar alltid en längre väg än BFS':
                x['kommentar'] = f'Med ↑ → ↓ ← hittade DFS här en lika kort väg, {l1} steg.'
        steg = [step('Jämför', f'Med olika grannordning hittade DFS {l1} och {l2} steg. BFS hittar alltid en väg med färst steg, här {K.lb}.'),
                step('Generalisera', 'DFS stoppar vid den första vägen den hittar, och vilken väg det blir beror på grannordningen. '
                     'BFS tar ut rutorna efter avstånd, så längden på BFS-vägen beror inte på ordningen.')]
        ratt = next(x['txt'] for x in val if x['ratt'])
        return del_(steg, ratt + '.', ratt, val)
    if F == 'Hur många öppna grannar har startrutan?':
        gr = K.grannar(K.s)
        steg = [step(f'Grannarna till {cn(K.s)}', ', '.join(f'{RIKTNING[r]}: {cn(c)}' for c, r in gr) + '.')]
        return del_(steg, tal(len(gr)), len(gr))
    if F == 'Vilken ruta besöker DFS direkt efter start?':
        gr = K.grannar(K.s)
        x, r = gr[0]
        val = [alt(f'Rutan {cn(c)}', i == 0,
                   f'{cn(c)} ligger {RIKTNING[rr]} och är den första öppna grannen i ordningen.' if i == 0 else
                   f'{cn(c)} ligger {RIKTNING[rr]} och prövas först senare i ordningen ↑ → ↓ ←.')
               for i, (c, rr) in enumerate(gr)]
        steg = [step('Första tillåtna riktningen', f'Ordningen är ↑ → ↓ ←. Den första öppna grannen är {cn(x)} ({RIKTNING[r]}).')]
        return del_(steg, f'Rutan {cn(x)}.', f'Rutan {cn(x)}', val)
    if re.fullmatch(r'DFS har just kommit till rutan \w+\. Vilken ruta besöks härnäst\?', F):
        o = K.dorder
        for i, x in enumerate(o[1:4], 1):
            sett = set(o[:i + 1])
            gr = K.grannar(K.ruta(x))
            if len([c for c, _ in gr if cn(c) not in sett]) >= 2 and len(gr) >= 3:
                break
        else:
            raise ValueError(u['id'] + ': ingen förgrening bland de första besöken')
        nasta = o[i + 1]
        status = [(cn(c), cn(c) in sett) for c, _ in gr]
        assert nasta == next(c for c, s in status if not s), u['id']
        val = [alt(f'Rutan {c}', c == nasta, f'{c} är redan besökt.' if s else
                   f'{c} är den första obesökta grannen i ordningen ↑ → ↓ ←.' if c == nasta else
                   f'{c} kommer senare i ordningen ↑ → ↓ ←.') for c, s in status]
        steg = [step(f'Grannarna till {x} i ordningen ↑ → ↓ ←',
                     ', '.join(f'{c} ({"redan besökt" if s else "obesökt"})' for c, s in status) + '.'),
                step('Den första obesökta grannen', f'{nasta} besöks härnäst.')]
        ny = f'DFS har just kommit till rutan {x}. Vilken ruta besöks härnäst?'
        return del_(steg, f'Rutan {nasta}.', f'Rutan {nasta}', val, fraga=f'<p>{ny}</p>', papper=ny)
    if F == 'Vad kostar vägen som BFS hittar?':
        p = K.b['path']
        kost = [A.cost(K.rows, c) for c in p[1:]]
        steg = [step('BFS hittar en väg med färst steg', pil(namn(p)) + '.'),
                step('Summera kostnaderna', ' + '.join(map(str, kost)) + f' = {sum(kost)}.')]
        return del_(steg, tal(sum(kost)), sum(kost))
    if F == 'Vad kostar den billigaste vägen?':
        billig, p = A.ucs_grid(K.rows)
        kost = [A.cost(K.rows, c) for c in p[1:]]
        runt = [cn(c) for c in K.b['path'][1:] if A.cost(K.rows, c) > 1 and c not in p]
        rubrik = (f'Den billigaste vägen går runt {"lerrutan" if len(runt) == 1 else "lerrutorna"} {och(runt)}'
                  if runt else 'Den billigaste vägen')
        steg = [step(rubrik, pil(namn(p)) + '.'), step('Summera kostnaderna', ' + '.join(map(str, kost)) + f' = {billig}.')]
        assert sum(kost) == billig
        return del_(steg, tal(billig), billig)
    if F.startswith('Vilket påstående om BFS stämmer i alla labyrinter'):
        cb = A.path_cost(K.rows, K.b['path'])
        cm = A.ucs_grid(K.rows)[0]
        assert cb > cm, u['id']
        val = [dict(x) for x in d['alternativ']]
        for x in val:
            if x['ratt']:
                x['kommentar'] = f'Här kostar BFS-vägen {cb}, men den billigaste vägen bara {cm}.'
            elif x['txt'] == 'BFS hittar alltid den billigaste vägen':
                x['kommentar'] = f'Här är BFS-vägen dyrare: {cb} mot {cm}.'
        steg = [step('BFS räknar steg', 'BFS hittar alltid en väg med färst steg, men tittar inte på vad rutorna kostar.'),
                step('Färst steg är inte alltid billigast', 'När alla steg kostar lika mycket är BFS-vägen också billigast. '
                     'Annars kan en annan väg vara billigare.')]
        ratt = next(x['txt'] for x in val if x['ratt'])
        return del_(steg, ratt + '.', ratt, val)
    if F.startswith('Hur stor är skillnaden mellan antalet rutor som BFS och DFS undersöker'):
        return del_(jamfor_steg(K), tal(abs(K.nb - K.nd)), abs(K.nb - K.nd))
    if F.endswith('Hur många fler steg har vägen som DFS hittar än vägen som BFS hittar?'):
        assert K.ld > K.lb, u['id']
        return del_(jamfor_steg(K), tal(K.ld - K.lb), K.ld - K.lb)
    if F.endswith('Vilken av sökningarna undersöker flest rutor fram till målet?'):
        assert K.nb != K.nd, u['id']
        ratt = 'BFS' if K.nb > K.nd else 'DFS'
        val = [alt('BFS', ratt == 'BFS', f'BFS tar ut {K.nb} rutor och DFS besöker bara {K.nd}.' if ratt == 'BFS'
                   else f'BFS tar ut {K.nb} rutor, färre än de {K.nd} som DFS besöker.'),
               alt('DFS', ratt == 'DFS', f'DFS besöker {K.nd} rutor och BFS tar ut bara {K.nb}.' if ratt == 'DFS'
                   else f'DFS besöker {K.nd} rutor, färre än de {K.nb} som BFS tar ut.'),
               alt('Lika många', False, f'BFS tar ut {K.nb} rutor och DFS besöker {K.nd}.')]
        if ratt == 'BFS':
            forkl = 'BFS tar ut alla rutor som ligger närmare start än målet innan den når målet.'
        else:
            n = len(backningar(K.rows))
            delar = ([f'går in i {"en återvändsgränd" if n == 1 else f"{n} återvändsgränder"}'] if n else []) +                 ([f'följer en väg som är {K.ld - K.lb} steg längre än BFS-vägen'] if K.ld > K.lb else [])
            forkl = 'DFS ' + ' och '.join(delar) + ' innan den når målet.'
        steg = jamfor_steg(K) + [step(f'{ratt} undersöker flest rutor', forkl)]
        return del_(steg, ratt + '.', ratt, val)
    raise ValueError(f'{u["id"]}{d["etikett"]}: okänd fråga {F!r}')


# ---------------------------------------------------------------- nya jämförelsedelar

def ny_jamforelse(u, sort, etikett):
    intro = ren(u['spelIntro'])
    annan = 'DFS' if 'BFS' in intro and 'DFS' not in intro else 'BFS'
    if sort == 'flest':
        fraga = f'Labyrinten söks också igenom med {annan}. Vilken av sökningarna undersöker flest rutor fram till målet?'
        led = 'BFS tar ut alla rutor som ligger närmare start än målet. DFS följer en gång i taget.'
        typ = dict(alternativ=[], visaAlternativ=True, svarstyp='alternativ', rättSvar=None, tolerans=None, svarFormat=None)
    else:
        fraga = (f'Labyrinten söks också igenom med {annan}. ' if annan not in intro else '') + \
            'Hur många fler steg har vägen som DFS hittar än vägen som BFS hittar?'
        led = 'Ta fram båda vägarna och räkna stegen i var och en.'
        typ = dict(alternativ=[], visaAlternativ=False, svarstyp='numeriskt', rättSvar=None, tolerans=0, svarFormat='numeriskt')
    d = {'fraga': f'<p>{fraga}</p>', 's': '', 'ledtrad': f'<p>{led}</p>', 'alternativ': typ['alternativ'],
         'visaAlternativ': typ['visaAlternativ'], 'traningsniva': 3, 'arbetsinsats': 1, 'niva': 'C', 'poang': '0/1/0',
         'miniräknare': True, 'geogebra': False, 'självrättning': True, 'spel': True, 'svarstyp': typ['svarstyp'],
         'rättSvar': None, 'tolerans': typ['tolerans'], 'svarFormat': typ['svarFormat'], 'svarEnhet': None,
         'etikett': etikett, 'kgInstruktion': KG_ORDNING + ' Räkna med start och mål.' if sort == 'flest' else KG_ORDNING}
    return d


# ---------------------------------------------------------------- uppgiften

def facit(steg, svar, alts=None, etiketter=False):
    s = '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steg) + '</ol>'
    s += f'<p class="facit-svar"><strong>Svar:</strong> {svar}</p>'
    if alts and etiketter:
        s += '<ul>' + ''.join(f'<li><strong>{x["txt"].rstrip(".")}:</strong> {x["kommentar"]}</li>' for x in alts) + '</ul>'
    return s + '</div>'


def gammal_enhet(d):
    m = re.search(r'<p class="facit-svar"><strong>Svar:</strong> (.*?)</p>', d['s'])
    gammal = m[1] if m else ''
    for ord_ in (' steg.', ' rutor.'):
        if re.fullmatch(r'\d+' + re.escape(ord_), gammal):
            return ord_[:-1]
    return ''


def ny_svg(u, rows):
    s, g = A.parse(rows)
    div = maze(rows, s, g)
    svg = re.search(r'<svg.*?</svg>', div)[0]
    ny = corridors(u, svg)
    return div.replace(svg, ny)


def bygg(u, rows):
    K = Karta(rows)
    gammal_t, gammal_s = u['t'], u['s']
    if u['id'] in JAMFOR:
        sort, et = JAMFOR[u['id']]
        if not any(d['etikett'] == et for d in u['spelDelar']):
            assert u['spelDelar'][-1]['etikett'] == chr(ord(et) - 1), u['id']
            u['spelDelar'].append(ny_jamforelse(u, sort, et))
            u['rättSvar'].append(None)
            u['tolerans'].append(None)
            u['svarFormat'].append(None)
            u['svarEnhet'].append(None)
            u['svarEtiketter'].append(et)
    # 1.01 och 1.02 hade figuren utan omslutande div; den nya figuren har samma form som de andra.
    div = re.search(r'(?:<div style="overflow-x:auto">)?<svg.*?</svg>(?:</div>)?', u['spelIntro'])[0]
    nydiv = ny_svg(u, rows)
    intro = u['spelIntro'].replace(div, nydiv)
    t_intro = gammal_t[:gammal_t.index('<p>a) ')].replace(div, nydiv)
    assert t_intro == intro, u['id']
    # Pappersfrågorna som de står nu, med eventuella A–D-alternativ.
    papper = dict(re.findall(r'<p>([a-z])\) ((?:(?!</p>).)*)</p>', gammal_t))
    papper_alts = {}
    for m in re.finditer(r'<p>([a-z])\) (?:(?!</p>).)*</p><p class="ul-alt">', gammal_t):
        papper_alts[m[1]] = True
    forutsattning = re.search(r'<p class="facit-forutsattning">.*?</p>', gammal_s)
    t, s = intro, '<div class="facit-v2 facit-stegvis">' + (forutsattning[0] if forutsattning else '')
    for i, d in enumerate(u['spelDelar']):
        et = d['etikett']
        r = bygg_del(u, d, K, gammal_enhet(d) if d['s'] else '')
        if r['fraga']:
            d['fraga'] = r['fraga']
        if r['ledtrad']:
            d['ledtrad'] = r['ledtrad']
        alts = r['alts'] or []
        d['alternativ'] = alts
        d['visaAlternativ'] = bool(alts)
        d['rättSvar'] = r['ratt']
        u['rättSvar'][i] = r['ratt']
        u['tolerans'][i] = d['tolerans']
        u['svarFormat'][i] = d['svarFormat']
        d['s'] = facit(r['steg'], r['svar'], alts, etiketter=True)
        fraga_papper = r['papper'] or papper.get(et) or ren(d['fraga'])
        t += f'<p>{et}) {fraga_papper}</p>'
        if papper_alts.get(et):
            assert r['papper_alts'], (u['id'], et)
            t += ''.join(f'<p class="ul-alt"><strong>{chr(65 + k)}.</strong> {x["txt"]}</p>' for k, x in enumerate(alts))
        s += (f'<div class="facit-del"><span class="facit-mark">{et})</span><div class="facit-arbete">'
              + facit(r['steg'], r['papper_svar'] or r['svar']) + '</div></div>')
    s += '</div>'
    u['spelIntro'], u['t'], u['s'] = intro, t, s


def main():
    skriv = '--skriv' in sys.argv
    with open(BANK, encoding='utf-8', newline='') as fh:
        src = fh.read()
    i, j = src.index('['), src.rindex(']')
    bank = json.loads(src[i:j + 1])
    val = kartval()
    ids = {u['id']: u for u in bank}
    for id_ in OMRITADE:
        bygg(ids[id_], val[id_]['rows'])
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j + 1:]
    print(f'{len(OMRITADE)} labyrinter omritade, {len(JAMFOR)} jämförelser. Ändrad: {ut != src}')
    if skriv and ut != src:
        with open(BANK, 'w', encoding='utf-8', newline='') as fh:
            fh.write(ut)


if __name__ == '__main__':
    main()
