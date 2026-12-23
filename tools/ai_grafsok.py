"""Grafer, figurer och sökningar för AI-bankens grafuppgifter (2026-12-23).

Används av tools/bygg-ai-grafer-2026-12-23.py. Sökningarna följer bankens regler:
- BFS: grannar i bokstavsordning, en nod läggs in i kön bara en gång, målet testas när det tas ut.
- DFS: rekursiv, grannar i bokstavsordning, en nod besöks bara en gång, sökningen stoppar vid målet.
- A*: f(n) = g(n) + h(n), lägst f(n) tas ut, en billigare väg ersätter g(n) för en nod i kön, målet testas när det
  tas ut. Funktionen stoppar om två noder i kön har samma lägsta f(n), så att ingen regel vid lika värden behövs.
- Girig bäst först: lägst h(n) tas ut, en nod läggs in bara en gång.
"""
import math


class Graf:
    def __init__(self, pos, kanter, start='S', mal=None, h=None, skala=None, tillaten=True):
        """pos: nod -> (x, y) i figuren. kanter: lista med (u, v) eller (u, v, kostnad).
        h: nod -> h(n), eller 'fagel' för fågelvägen till målet (pixlar / skala, avrundat nedåt)."""
        self.pos, self.start, self.mal = pos, start, mal
        self.kanter = [(k[0], k[1], k[2] if len(k) > 2 else 1) for k in kanter]
        self.viktad = any(len(k) > 2 for k in kanter)
        self.gr = {n: {} for n in pos}
        for u, v, c in self.kanter:
            assert u in pos and v in pos and v not in self.gr[u], (u, v)
            self.gr[u][v] = c
            self.gr[v][u] = c
        if h == 'fagel':
            gx, gy = pos[mal]
            h = {n: int(math.hypot(x - gx, y - gy) / skala) for n, (x, y) in pos.items()}
        self.h = h
        if self.viktad:
            for u, v, c in self.kanter:  # vägen är aldrig kortare än fågelvägen
                if skala:
                    assert c * skala >= math.hypot(pos[u][0] - pos[v][0], pos[u][1] - pos[v][1]) - 1e-9, (u, v)
        if h and tillaten:
            billigast = dijkstra(self, mal)
            for n in pos:
                assert h[n] <= billigast[n], ('h överskattar', n)
                for m, c in self.gr[n].items():
                    assert h[n] <= c + h[m], ('h inte konsistent', n, m)

    def grannar(self, n):
        return sorted(self.gr[n], reverse=getattr(self, 'omvand', False))

    def med_h(self, h, tillaten=False):
        """Samma graf med en annan heuristik (dict), som får överskatta om tillaten=False."""
        return Graf(self.pos, self.kanter, self.start, self.mal, h=dict(h), tillaten=tillaten)

    def kostnad(self, vag):
        return sum(self.gr[a][b] for a, b in zip(vag, vag[1:]))

    def kantlista(self):
        return ', '.join(f'{u}–{v}' + (f' {c}' if self.viktad else '') for u, v, c in self.kanter)


def dijkstra(g, fran):
    d, klar = {fran: 0}, set()
    while len(klar) < len(d):
        n = min((x for x in d if x not in klar), key=d.get)
        klar.add(n)
        for m, c in g.gr[n].items():
            if d[n] + c < d.get(m, math.inf):
                d[m] = d[n] + c
    return d


def bfs(g, mal=None, start=None):
    """Returnerar (uttag, inlagda per uttag, förälder, kö före varje uttag)."""
    start = start or g.start
    ko, far, uttag, inlagda, koer = [start], {start: None}, [], {}, []
    while ko:
        koer.append(list(ko))
        n = ko.pop(0)
        uttag.append(n)
        if n == mal:
            break
        nya = [m for m in g.grannar(n) if m not in far]
        for m in nya:
            far[m] = n
            ko.append(m)
        inlagda[n] = nya
    return uttag, inlagda, far, koer


def bfs_utan_kontroll(g, steg):
    """BFS som lägger in alla grannar utan att kontrollera något. Returnerar kön efter varje uttag."""
    ko, ut = [g.start], []
    for _ in range(steg):
        n = ko.pop(0)
        ko += g.grannar(n)
        ut.append((n, list(ko)))
    return ut


def dfs(g, mal=None, start=None):
    """Rekursiv DFS. Returnerar (besöksordning, väg till målet eller None, återgångar)."""
    start = start or g.start
    besokt, ordning, backar = set(), [], []

    def besok(n, vag):
        besokt.add(n)
        ordning.append(n)
        if n == mal:
            return vag
        for m in g.grannar(n):
            if m not in besokt:
                r = besok(m, vag + [m])
                if r:
                    return r
        backar.append(n)
        return None
    return ordning, besok(start, [start]), backar


def dfs_utan_minne(g, steg):
    """DFS som inte minns besökta noder men inte går direkt tillbaka till noden den kom ifrån."""
    vag = [g.start]
    for _ in range(steg - 1):
        n = vag[-1]
        forra = vag[-2] if len(vag) > 1 else None
        vag.append([m for m in g.grannar(n) if m != forra][0])
    return vag


def astar(g, girig=False):
    """Returnerar en lista med händelser per uttag: (nod, g, f, [(granne, g, f, 'ny'|'billigare')]) och vägen."""
    h, s = g.h, g.start
    gv, far, oppen, stangd, logg = {s: 0}, {s: None}, {s}, set(), []
    while oppen:
        pri = (lambda x: h[x]) if girig else (lambda x: gv[x] + h[x])
        lagst = min(pri(x) for x in oppen)
        kand = [x for x in oppen if pri(x) == lagst]
        assert len(kand) == 1, ('lika värden', kand, lagst)
        n = kand[0]
        oppen.remove(n)
        stangd.add(n)
        h_ = []
        if n != g.mal:
            for m in g.grannar(n):
                ny = gv[n] + g.gr[n][m]
                if m in stangd:
                    continue
                if girig:
                    if m not in oppen:
                        gv[m], far[m] = ny, n
                        oppen.add(m)
                        h_.append((m, ny, h[m], 'ny'))
                elif m not in oppen:
                    gv[m], far[m] = ny, n
                    oppen.add(m)
                    h_.append((m, ny, ny + h[m], 'ny'))
                elif ny < gv[m]:
                    gv[m], far[m] = ny, n
                    h_.append((m, ny, ny + h[m], 'billigare'))
        logg.append((n, gv[n], gv[n] + h[n], h_, sorted(oppen)))
        if n == g.mal:
            break
    vag = [g.mal]
    while far[vag[0]]:
        vag.insert(0, far[vag[0]])
    return logg, vag, gv[g.mal]


# ------------------------------------------------------------------------------------------------ figurer

def svg(g, titel, hpos=None, kpos=None, hetikett='h = {}'):
    """Figur i samma stil som bankens grafer (1.67, 2.86). hpos: nod -> (dx, dy) för h-etiketten (standard ovanför).
    kpos: (u, v) -> (dx, dy) för kostnadsetiketten. Figuren flyttas så att allt får plats."""
    hpos, kpos = hpos or {}, kpos or {}
    r = 20 if g.viktad or g.h else 18
    topp, botten, hoger, vanster = [], [], [], []
    for n, (x, y) in g.pos.items():
        vanster.append(x - r)
        topp.append(y - r)
        botten.append(y + r)
        hoger.append(x + r)
        if g.h:
            dx, dy = hpos.get(n, (0, -29))
            topp.append(y + dy - 14)
            botten.append(y + dy + 4)
            hoger.append(x + dx + 4 * len(hetikett.format(g.h[n])))
            vanster.append(x + dx - 4 * len(hetikett.format(g.h[n])))
    fy = 8 - min(topp)
    fx = max(0, 4 - min(vanster))  # flytta bara när en etikett annars hamnar utanför vänsterkanten
    P = {n: (x + fx, y + fy) for n, (x, y) in g.pos.items()}
    bredd = max(max(hoger) + fx + 12, 250)
    ly = max(botten) + fy + 14
    hojd = ly + 24
    ut = []
    for u, v, c in g.kanter:
        (x1, y1), (x2, y2) = P[u], P[v]
        ut.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#64748b" stroke-width="{2.5 if g.viktad else 2}"/>')
    if g.viktad:
        for u, v, c in g.kanter:
            (x1, y1), (x2, y2) = P[u], P[v]
            dx, dy = kpos.get((u, v), (0, 0))
            mx, my = (x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy
            w = 18 + 9 * len(str(c))
            ut.append(f'<rect x="{mx - w / 2:g}" y="{my - 13:g}" width="{w}" height="24" rx="5" fill="#fff" stroke="#94a3b8"/>'
                      f'<text x="{mx:g}" y="{my + 5:g}" text-anchor="middle" font-size="16" font-weight="bold" '
                      f'fill="#111827">{c}</text>')
    for n, (x, y) in P.items():
        if n == g.start:
            fill, stroke, tf = '#22a05a', '#14532d', '#fff'
        elif n == g.mal:
            fill, stroke, tf = '#d94343', '#7f1d1d', '#fff'
        else:
            fill, stroke, tf = '#fff', '#334155', '#111827'
        ut.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
                  f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-size="18" font-weight="bold" fill="{tf}">'
                  f'{n}</text>')
        if g.h:
            dx, dy = hpos.get(n, (0, -29))
            ut.append(f'<text x="{x + dx}" y="{y + dy}" text-anchor="middle" font-size="15" font-style="italic" '
                      f'fill="#6d28d9">{hetikett.format(g.h[n])}</text>')
    ut.append(f'<rect x="20" y="{ly}" width="14" height="14" fill="#22a05a" stroke="#334155" stroke-width="0.8"/>'
              f'<text x="41" y="{ly + 12}" font-size="14" fill="#111827">Start</text>')
    if g.mal:
        ut.append(f'<rect x="110" y="{ly}" width="14" height="14" fill="#d94343" stroke="#334155" stroke-width="0.8"/>'
                  f'<text x="131" y="{ly + 12}" font-size="14" fill="#111827">Mål</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {bredd:g} {hojd:g}" role="img" aria-label="{titel}" '
            f'style="width:100%;max-width:{bredd:g}px;height:auto"><title>{titel}</title>' + ''.join(ut) + '</svg>')
