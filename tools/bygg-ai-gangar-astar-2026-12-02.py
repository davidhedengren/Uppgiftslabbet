"""AI: gånglabyrinter utan öppna 2 × 2-block i Heuristik, Girig/A* och Viktade vägar (användarbeslut 2026-12-02).

72 av 137 labyrinter hade öppna block. Kartorna i ai-gangar-astar.json är framsökta så att start, mål, storlek,
terrängslag och nästan alla tal (g, h, f, kostnader, antal steg) är desamma som förut. Det som beror på kartan skrivs
om: figuren, vägarna och summorna i facit, vägar i frågorna och svar som är listor av rutor. Uppgifterna i
ai_gangar_astar_hand.py har också nya tal eller flyttade markeringar och är skrivna för hand.

Idempotent: en uppgift vars figur redan har den nya kartan hoppas över.
  python tools/bygg-ai-gangar-astar-2026-12-02.py [--skriv]     därefter bygg-ai-nivaer-2026-11-11.py
"""
import json
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ai_sokalgoritmer as A  # noqa: E402
from ai_gangar_astar_hand import HAND, HELT_FOR_HAND, SVAR, UTFORSKADE  # noqa: E402
from ai_labyrintdidaktik import las_karta  # noqa: E402

BANK = os.path.join(HERE, '..', 'uppgifterai.js')
KARTOR = json.load(open(os.path.join(HERE, 'ai-gangar-astar.json'), encoding='utf-8'))
FARG = {'#': '#334155', '.': '#fff', 'S': '#22a05a', 'G': '#d94343', '3': '#d6b98c', '4': '#c4d7ef', '5': '#f4ba88'}
TERR = {'3': 'lerruta', '4': 'isruta', '5': 'backruta'}
PIL = re.compile(r'[A-Z]\d+(?: → [A-Z]\d+)+')
PROV = re.compile(r'<svg.*?</svg>|<figure class="labyrintvagar".*?</figure>|<p class="labyrintprov">.*?</p>'
                  r'(?:<details class="labyrintforklaring">.*?</details>|<p class="labyrintforklaring">.*?</p>)|'
                  r'<p class="labyrintfokus">.*?</p>', re.S)


def cel(t):
    return ord(t[0]) - 65, int(t[1:]) - 1


def namn(p):
    return [A.cname(c) for c in p]


def vag(s):
    return tuple(cel(x) for x in re.split(r' → |, ', s))


def pil(p):
    return ' → '.join(namn(p))


def kost(rows, p):
    return [A.cost(rows, c) for c in p[1:]]


def billigast(rows, mal):
    tmp = [x.replace('G', '.') for x in rows]
    tmp[mal[0]] = tmp[mal[0]][:mal[1]] + 'G' + tmp[mal[0]][mal[1] + 1:]
    return tuple(A.ucs_grid(tmp)[1])


def giltig(rows, p):
    return all(A.open_cell(rows, c) for c in p) and all(A.manhattan(a, b) == 1 for a, b in zip(p, p[1:]))


def stigar(rows):
    s, g = A.parse(rows)
    ut, st = [], [(s, (s,))]
    while st:
        x, p = st.pop()
        if x == g:
            ut.append(p)
            continue
        st += [(v, p + (v,)) for v in A.neigh(rows, x) if v not in p]
    return sorted(ut, key=namn)


def rita(svg, rows, marks, utforskade=()):
    """Måla om rutorna och flytta terrängtal och markeringar. Ram, rubriker och teckenförklaring står kvar."""
    cell = re.compile(r'<rect data-cell="([A-Z]\d+)" x="(\d+)" y="(\d+)" width="(\d+)"[^>]*?/>')
    sida = int(cell.search(svg)[4])
    terr = (r'<text x="\d+" y="\d+" text-anchor="middle" font-size="18" font-weight="bold" fill="#111827">'
            r'\d</text>')
    ruta = r'<rect x="\d+" y="\d+" width="38" height="38" fill="#fff3b0"[^>]*/>'
    bokst = (r'<text x="\d+" y="\d+"( text-anchor="middle" font-size="1[79]" font-weight="bold"'
             r'(?: fill="#111827")?>)[A-Z]</text>')
    har_ruta = bool(re.search(ruta, svg))
    mall = re.search(bokst, svg)
    mall = mall and mall[1]
    svg = re.sub(f'{terr}|{ruta}|{bokst}', '', svg)
    var = {v: k for k, v in marks.items()}

    def ny(m):
        n, x, y = m[1], int(m[2]), int(m[3])
        r, c = cel(n)
        ch = rows[r][c]
        farg = '#bfdbfe' if n in utforskade and ch == '.' else FARG[ch]
        ut = re.sub(r'fill="[^"]*"', f'fill="{farg}"', m[0], count=1)
        if ch.isdigit():
            ut += (f'<text x="{x + sida // 2}" y="{y + 33}" text-anchor="middle" font-size="18" font-weight="bold" '
                   f'fill="#111827">{ch}</text>')
        if n in var:
            if har_ruta:
                ut += (f'<rect x="{x + 7}" y="{y + 7}" width="38" height="38" fill="#fff3b0" stroke="#8a6500" '
                       f'stroke-width="2"/>')
            ut += f'<text x="{x + sida // 2}" y="{y + (33 if sida == 52 else 25)}"{mall}{var[n]}</text>'
        return ut
    return cell.sub(ny, svg)


def runt(rows, dyr, billig):
    undvik = [c for c in dyr[1:] if A.cost(rows, c) > 1 and c not in billig]
    if not undvik:
        return 'Den billigaste vägen'
    if len(undvik) == 1:
        r, c = undvik[0]
        return f'Den billigaste vägen går runt {TERR[rows[r][c]]}n {A.cname(undvik[0])}'
    slag = sorted({TERR[rows[r][c]][:-1] + 'orna' for r, c in undvik})
    return ('Den billigaste vägen går runt ' + ' och '.join(slag) + ' ' + ', '.join(namn(undvik[:-1])) + ' och '
            + A.cname(undvik[-1]))


class Byte:
    """Översätter vägar, summor och listor av rutor från den gamla kartan till den nya."""

    def __init__(self, u, gammal, gmark, ny, nmark):
        self.g, self.n, self.gm, self.nm = gammal, ny, gmark, nmark
        self.mal = A.parse(gammal)[1]
        self.vagar, self.fel = {}, []
        self.givna = list(dict.fromkeys(vag(x) for x in PIL.findall(PROV.sub(' ', u['t']))))
        alla = stigar(ny) if self.givna else []
        opt0, opt1 = A.ucs_grid(gammal)[0], A.ucs_grid(ny)[0]
        tagna = set()
        for p in self.givna:
            k = (len(p), A.path_cost(gammal, p))
            kand = [q for q in alla if (len(q), A.path_cost(ny, q)) == k and q not in tagna]
            assert kand, (u['id'], 'ingen motsvarande given väg', k)
            assert (k[1] == opt0) == (k[1] == opt1), u['id']
            q = min(kand, key=lambda q: (q != p, kost(ny, q) != kost(gammal, p), namn(q)))
            self.vagar[p] = q
            tagna.add(q)

    def vag(self, p):
        if p in self.vagar:
            return self.vagar[p]
        if p == tuple(A.greedy(self.g)['path']):
            q = tuple(A.greedy(self.n)['path'])
        elif p == tuple(A.astar(self.g)['path']):
            q = tuple(A.astar(self.n)['path'])
        elif p[-1] == self.mal:
            q = tuple(A.ucs_grid(self.n)[1])
        else:
            bokstav = [k for k, v in self.gm.items() if v == p[-1]]
            if not bokstav:
                self.fel.append('okänd väg ' + pil(p))
                return p
            q = billigast(self.n, self.nm[bokstav[0]])
            if q[-1] == p[-1] and giltig(self.n, p) and A.path_cost(self.n, p) == A.path_cost(self.n, q):
                q = p
        self.vagar[p] = q
        return q

    def text(self, h):
        """Byt i en text, men inte i figurer eller i ”Pröva på kartan”, som nivåskriptet räknar om."""
        ut, i = [], 0
        for m in PROV.finditer(h):
            ut += [self._del(h[i:m.start()]), m[0]]
            i = m.end()
        return ''.join(ut + [self._del(h[i:])])

    def _del(self, h):
        if not h:
            return h
        klart = []

        def spara(x):
            klart.append(x)
            return f'\x01{len(klart) - 1}\x02'
        h = PIL.sub(lambda m: spara(pil(self.vag(vag(m[0])))), h)
        for p, q in sorted(self.vagar.items(), key=lambda x: -len(x[0])):
            a, b = kost(self.g, p), kost(self.n, q)
            if p == q and a == b:
                continue
            par = [(', '.join(namn(p)), ', '.join(namn(q))),
                   (', '.join(f'{A.cname(c)}: {x}' for c, x in zip(p[1:], a)),
                    ', '.join(f'{A.cname(c)}: {x}' for c, x in zip(q[1:], b)))]
            if a != b and len(a) > 2:
                par.append((' + '.join(map(str, a)) + ' = ', ' + '.join(map(str, b)) + ' = '))
            ga, gb = ([A.cname(c) for c in x[1:] if A.cost(r, c) > 1] for r, x in ((self.g, p), (self.n, q)))
            if p in self.givna and ga:
                par += [(', '.join(ga) + ' kostar 3 var', ', '.join(gb) + ' kostar 3 var'),
                        ('<p>' + ', '.join(ga) + '.</p>', '<p>' + ', '.join(gb) + '.</p>')]
            for x, y in par:
                h = re.sub(r'(?<![A-Z\d])(?<!\+ )' + re.escape(x), lambda m: spara(y), h)
        while '\x01' in h:
            h = re.sub('\x01(\\d+)\x02', lambda m: klart[int(m[1])], h)
        return h

    def allt(self, o):
        if isinstance(o, str):
            return self.text(o)
        if isinstance(o, list):
            return [self.allt(x) for x in o]
        if isinstance(o, dict):
            return {k: self.allt(v) for k, v in o.items()}
        return o


def ers(u, par):
    """Handskrivna byten i hela uppgiften. Varje byte måste träffa."""
    t = json.dumps(u, ensure_ascii=False)
    for a, b in par:
        if not a.startswith('"'):  # annars ett helt JSON-värde
            a, b = (json.dumps(x, ensure_ascii=False)[1:-1] for x in (a, b))
        assert a in t, (u['id'], a[:90])
        t = t.replace(a, b)
    return json.loads(t)


def flyttade(u, gm, ny, nm):
    """h-raderna för markeringar som har flyttats: ”P ligger i F4 och målet i E7: 1 + 3 = 4.”"""
    mal = A.parse(ny)[1]
    par = []
    for k, c in nm.items():
        if c != gm[k]:
            g = gm[k]
            par.append((f'{k} ligger i {A.cname(g)} och målet i {A.cname(mal)}: '
                        f'{abs(g[0] - mal[0])} + {abs(g[1] - mal[1])} = ',
                        f'{k} ligger i {A.cname(c)} och målet i {A.cname(mal)}: '
                        f'{abs(c[0] - mal[0])} + {abs(c[1] - mal[1])} = '))
    return ers(u, par)


def main():
    skriv = '--skriv' in sys.argv
    with open(BANK, encoding='utf-8', newline='') as fh:
        src = fh.read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    n = 0
    for k, u in enumerate(bank):
        id_ = u['id']
        if id_ not in KARTOR:
            continue
        ny, nm = KARTOR[id_]['rows'], {a: cel(b) for a, b in KARTOR[id_]['markers'].items()}
        svg = re.search(r'<svg.*?</svg>', u['spelIntro'])[0]
        gammal, gm = las_karta(svg)
        if gammal == ny and gm == nm:
            continue
        n += 1
        b = Byte(u, gammal, gm, ny, nm)
        b.allt(u)  # första varvet registrerar vägarna, så att kommalistor som står före dem också översätts
        v = u if id_ in HELT_FOR_HAND else b.allt(u)
        if id_ in ('2.29', '2.44'):
            rubrik = runt(ny, b.vagar[b.givna[0]], A.ucs_grid(ny)[1])
            v = json.loads(re.sub(r'Den billigaste vägen går runt [^<"]*', rubrik, json.dumps(v, ensure_ascii=False)))
        if id_ in HAND:
            v = ers(v, HAND[id_])
        elif gm != nm:
            v = flyttade(v, gm, ny, nm)
        for d_nr, d in enumerate(v['spelDelar']):
            if d['etikett'] in SVAR.get(id_, {}):
                d['rättSvar'] = v['rättSvar'][d_nr] = SVAR[id_][d['etikett']]
        nysvg = rita(svg, ny, KARTOR[id_]['markers'], UTFORSKADE.get(id_, ()))
        v['t'], v['spelIntro'] = v['t'].replace(svg, nysvg), v['spelIntro'].replace(svg, nysvg)
        assert las_karta(nysvg) == (ny, nm), id_
        assert v['spelIntro'] in v['t'], id_
        if b.fel and id_ not in HELT_FOR_HAND:
            print(id_, b.fel)
        bank[k] = v
        # Rutor som nämns i texten men nu är väggar granskas för hand (de kan vara felaktiga alternativ).
        txt = PROV.sub(' ', ' '.join([v['t'], v['s']] + [d['s'] + d['ledtrad'] for d in v['spelDelar']]))
        vagg = sorted({x for x in re.findall(r'\b[A-Z]\d\b', txt)
                       if cel(x)[0] < len(ny) and cel(x)[1] < len(ny[0]) and not A.open_cell(ny, cel(x))})
        if vagg:
            print(id_, 'nämner väggrutor:', vagg)
    print(n, 'labyrinter omritade')
    if skriv and n:
        nl = '\r\n' if '\r\n' in src else '\n'
        with open(BANK, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src[:i] + json.dumps(bank, ensure_ascii=False, indent=2).replace('\n', nl) + src[j:])


if __name__ == '__main__':
    main()
