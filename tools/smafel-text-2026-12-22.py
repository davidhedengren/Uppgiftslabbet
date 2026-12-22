r"""Småfel i frågetexter: ”Endast svar krävs” (säger inget i Kunskapsgymmet) och delfrågor som slutar med kommatecken (omgång 23, 2026-12-22). Idempotent.

  python -X utf8 tools/smafel-text-2026-12-22.py [--skriv]
"""
import json
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

ENDAST = re.compile(r'Endast\s+svar\s+(?:krävs|fordras)\.?')
TAGG = re.compile(r'<(p|em|strong|span)>\s*Endast\s+svar\s+(?:krävs|fordras)\.?\s*</\1>')
KOMMA = re.compile(r',(\s*(?:</(?:li|p|div|span)>\s*)*)$')
BYT = [
    ('fy1', '8.469', 'eller förstärker den den?', 'eller bidrar den till strömmen?'),
    ('fy2', '4.504', 'Hur får den den farten?', 'Vad ger elektronen den farten?'),
    ('ma1', '2.468', 'Var möter den den andra grafen?', 'Var skär de två graferna varandra?'),
    ('ma1', '6.30', 'Efter 7 år räcker det inte, efter 8 år gör det det.', 'Efter 7 år räcker det inte, men efter 8 år räcker det.'),
    ('mato1', '4.54', 'Är det det största eller det minsta värdet som söks?', 'Söks det största eller det minsta värdet?'),
    ('mato1', '2.1609', 'Är det det talet eller \\(-5\\) som blir \\(k\\)?', 'Vilket av det talet och \\(-5\\) blir \\(k\\)?'),
] + [('fy1', i, 'två trianglar triangel \\(\\dfrac{bh}{2}\\) och en rektangel rektangel \\(bh\\)', 'två trianglar med arean \\(\\dfrac{bh}{2}\\) och en rektangel med arean \\(bh\\)') for i in ('3.35', '3.67', '3.78', '3.139')]


def stada(s):
    if not ENDAST.search(s):
        return s
    s = re.sub(r'<p>\s*Endast\s+svar\s+(?:krävs|fordras)\.?\s*(?:<br>)?\s*</p>', '', TAGG.sub('', s))
    return re.sub(r' {2,}', ' ', re.sub(r'\s+(</(?:p|li|div)>)', r'\1', ENDAST.sub('', s))).replace('<p></p>', '').strip()


def byt_allt(o, a, b):
    if isinstance(o, str):
        return o.replace(a, b)
    if isinstance(o, list):
        return [byt_allt(x, a, b) for x in o]
    return {k: byt_allt(v, a, b) for k, v in o.items()} if isinstance(o, dict) else o


for kurs in ('fy1', 'fy2', 'ma1', 'mato1'):
    k = Kortbyte(kurs)
    for _, uid, a, b in (x for x in BYT if x[0] == kurs):
        q = k.nya.get(uid) or k.kopia(uid)
        if a not in str(byt_allt(q, '\\', '\\')) and b not in str(q) and '\\' not in a:
            sys.exit(f'{uid}: hittar inte {a}')
        k.byt(byt_allt(q, a, b))
    for uid in list(k.Q) if kurs.startswith('ma') else []:
        q = k.nya.get(uid) or k.Q[uid]
        rå = str(q.get('t')) + str(q.get('spelIntro')) + ''.join(str(d.get('t')) + str(d.get('fraga')) for d in q.get('spelDelar') or [])
        komma = kurs == 'mato1' and uid in ('4.06', '4.11', '4.16')
        if not ENDAST.search(rå) and not komma:
            continue
        ny = json.loads(json.dumps(q))
        for obj in [ny] + (ny.get('spelDelar') or []):
            for f in ('t', 'spelIntro', 'fraga'):
                if isinstance(obj.get(f), str):
                    obj[f] = stada(obj[f])
                    if komma and obj is not ny and obj.get('etikett') == 'a':
                        obj[f] = KOMMA.sub(r'.\1', obj[f])
        k.byt(ny)
        if '--visa' in sys.argv and ny != q:
            print(uid, ny['t'][-260:], '\n   ', [(d.get('t') or d.get('fraga'))[-130:] for d in ny.get('spelDelar') or []])
    k.spara('--skriv' in sys.argv)
