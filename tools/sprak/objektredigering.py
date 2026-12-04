"""Skriv tillbaka ändrade uppgiftsobjekt utan att ändra filens format (2026-12-04).

Användning:
    from objektredigering import Andringar
    a = Andringar('fy1')
    u = a.obj('9.159')            # kopia att ändra fritt
    u['t'] = ...; u['spelDelar'][0]['kgInstruktion'] = ...
    a.satt(u)
    a.spara()                     # torrkörning om spara(skriv=False)

Bara strängvärden får ändras, och nya nycklar får läggas till (strängar, tal eller sanningsvärden). Varje ändrat
strängfält ersätts vid sitt fältnamn och sin plats bland likadana fält, och nya nycklar läggs in efter objektets
"t" (eller "fraga", eller sista strängfältet) i samma stil som omgivningen. Till sist kontrolleras att objekttexten
tolkas som exakt det nya objektet.
"""
import copy
import json
import re

from sprakverktyg import Bank, lit


def _strangar(o, vag=()):
    """(väg, nyckel, värde) för alla strängvärden i dokumentordning."""
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                yield vag + (k,), k, v
            elif isinstance(v, (dict, list)):
                yield from _strangar(v, vag + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, (dict, list)):
                yield from _strangar(v, vag + (i,))


def _hamta(o, vag):
    for k in vag:
        o = o[k]
    return o


def _traffar(txt, nyckel, varde):
    rx = re.compile(re.escape(lit(nyckel)) + r'\s*:\s*' + re.escape(lit(varde)))
    return list(rx.finditer(txt))


class Andringar:
    def __init__(self, kod):
        self.bank = Bank(kod)
        self.antal = 0

    def obj(self, id_):
        return copy.deepcopy(self.bank.obj(id_))

    def satt(self, ny):
        id_ = ny['id']
        gammal = self.bank.obj(id_)
        if ny == gammal:
            return False
        txt = self.bank.byte.get(id_, self.bank.text(id_))
        # 1. ändrade strängar
        alla = list(_strangar(gammal))
        for vag, k, v in alla:
            try:
                nyv = _hamta(ny, vag)
            except (KeyError, IndexError, TypeError):
                raise ValueError(f'{id_}: fältet {vag} saknas i det nya objektet')
            if nyv == v:
                continue
            if not isinstance(nyv, str):
                raise ValueError(f'{id_}: {vag} är inte längre en sträng')
            ordning = [x for x, kk, vv in alla if kk == k and vv == v].index(vag)
            hits = _traffar(txt, k, v)
            # tidigare ersatta förekomster med samma värde har försvunnit ur hits
            redan = [x for x, kk, vv in alla if kk == k and vv == v][:ordning]
            redan = sum(1 for x in redan if _hamta(ny, x) != v)
            m = hits[ordning - redan]
            start = m.end() - len(lit(v))
            txt = txt[:start] + lit(nyv) + txt[m.end():]
        # 2. nya nycklar
        def nya(g, n, vag=()):
            if isinstance(g, dict):
                for k, v in n.items():
                    if k not in g:
                        yield vag, k, v
                    elif isinstance(v, (dict, list)):
                        yield from nya(g[k], v, vag + (k,))
            elif isinstance(g, list):
                if len(g) != len(n):
                    raise ValueError(f'{id_}: listan {vag} har ändrad längd')
                for i, (a, b) in enumerate(zip(g, n)):
                    yield from nya(a, b, vag + (i,))
        nu = list(_strangar(ny))
        for vag, k, v in nya(gammal, ny):
            d = _hamta(ny, vag)
            ankare = next((x for x in ('t', 'fraga') if isinstance(d.get(x), str) and x in _hamta(gammal, vag)), None)
            if ankare is None:
                ankare = [kk for kk in _hamta(gammal, vag) if isinstance(d.get(kk), str)][-1]
            av = d[ankare]
            ordning = [x for x, kk, vv in nu if kk == ankare and vv == av].index(vag + (ankare,))
            m = _traffar(txt, ankare, av)[ordning]
            fore = txt[:m.start()]
            ind = re.search(r'(\r?\n[ \t]*)$', fore)
            ins = f',{ind.group(1)}{lit(k)}: {json.dumps(v, ensure_ascii=False)}' if ind else f',{lit(k)}:{json.dumps(v, ensure_ascii=False)}'
            txt = txt[:m.end()] + ins + txt[m.end():]
        if json.loads(txt) != ny:
            raise ValueError(f'{id_}: objekttexten blev inte det nya objektet')
        self.bank.byte[id_] = txt
        self.antal += 1
        return True

    def spara(self, skriv=True):
        if skriv:
            return self.bank.spara()
        return len(self.bank.byte)
