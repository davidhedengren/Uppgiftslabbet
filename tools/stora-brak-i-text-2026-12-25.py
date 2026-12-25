r"""Kvalitetslyftet omgång 283: bråk i frågor, svarsalternativ, ledtrådar och svarsrader skrivs med \dfrac.

Samma regel som för rubrikerna i omgång 282: litet bråk bara i exponenter, index och inuti andra bråk. Uträkningar på
egen rad ändras inte. När `rättSvar` är samma text som det rätta alternativet följer den med.

    python -X utf8 tools/stora-brak-i-text-2026-12-25.py [--skriv]
"""
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

_spec = importlib.util.spec_from_file_location('rubrikbrak', os.path.join(HAR, 'stora-brak-i-rubriker-2026-12-25.py'))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)

TEXT = {'t', 's', 'ledtrad', 'fraga', 'spelIntro', 'kgInstruktion', 'txt', 'kommentar'}
FORMEL = re.compile(r'<svg.*?</svg>|<img[^>]*>|\\\[.*?\\\]|\\\((.*?)\\\)', re.S)


def text(v):
    if not re.search(r'\\t?frac', v):
        return v
    return FORMEL.sub(lambda m: m[0] if m[1] is None else r'\(' + _mod.stora(m[1]) + r'\)', v)


def varv(v, falt=''):
    if isinstance(v, str):
        return text(v) if falt in TEXT else v
    if isinstance(v, list):
        return [varv(x, falt) for x in v]
    if isinstance(v, dict):
        ny = {k: varv(x, k) for k, x in v.items()}
        byte = {a['txt']: text(a['txt']) for a in v.get('alternativ') or [] if isinstance(a, dict) and isinstance(a.get('txt'), str)}
        if byte and 'rättSvar' in v:
            r = v['rättSvar']
            ny['rättSvar'] = [byte.get(x, x) if isinstance(x, str) else x for x in r] if isinstance(r, list) else byte.get(r, r) if isinstance(r, str) else r
        return ny
    return v


def kortet(q):
    ny = varv(q)
    # rättSvar på kortet är ibland en lista med rätt alternativ från varje deluppgift
    if isinstance(ny.get('rättSvar'), list):
        byte = {a['txt']: text(a['txt']) for d in q.get('spelDelar') or [] for a in d.get('alternativ') or [] if isinstance(a.get('txt'), str)}
        ny['rättSvar'] = [byte.get(x, x) if isinstance(x, str) else x for x in ny['rättSvar']]
    return ny


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for id_, kort in k.Q.items():
            if kort.get('historisk'):
                continue
            q = kortet(k.kopia(id_))
            if q != kort:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
