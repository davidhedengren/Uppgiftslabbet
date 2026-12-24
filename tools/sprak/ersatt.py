# -*- coding: utf-8 -*-
"""Byt text i alla textfält på ett kort, också i deluppgifter och alternativ.

    from ersatt import ersatt
    andrad = ersatt(q, [(gammalt, nytt), ...])

Vanligt och hårt mellanslag räknas som samma tecken, och ett mellanslag i `gammalt` matchar också ett styckebryt. Ett par som redan är bytt hoppas över; ett par som varken finns i
gammal eller ny form ger fel, så att en körning aldrig missar en ändring tyst.
"""
import re

FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ'}


def _monster(s):
    return re.compile(r'(?:[ \u00a0]|</p>\s*<p>)'.join(re.escape(x) for x in s.split(' ')))


def ersatt(q, par):
    andrad = False
    for gammal, ny in par:
        a, b = _monster(gammal), _monster(ny)
        traff = [0]

        def text(v):
            klar = b.search(v)
            if klar and gammal in ny:
                traff[0] += 1
                return v
            ut, n = a.subn(lambda m: ny, v)
            traff[0] += n or bool(klar)
            return ut

        def ga(v, falt):
            if isinstance(v, str):
                return text(v)
            if isinstance(v, list):
                return [ga(x, falt) for x in v]
            if isinstance(v, dict):
                return {k: ga(x, k) if k in FALT or (k == 'rättSvar' and isinstance(x, str)) else x for k, x in v.items()}
            return v

        nytt = ga(q, None)
        if not traff[0]:
            raise SystemExit(f"{q.get('id')}: saknas: {gammal}")
        if nytt != q:
            q.clear()
            q.update(nytt)
            andrad = True
    return andrad
