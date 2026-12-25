r"""Kvalitetslyftet omgång 290: en fråga börjar med vad symbolen står för, "Talet \(x\) är minst −5", inte med en lös symbol.

Dessutom skrivs bråk i fristående formler med \frac i stället för \tfrac, så att de är lika stora som i resten av facit.
Raderna finns i fragan-borjar-med-ord-2026-12-25.txt.

    python -X utf8 tools/fragan-borjar-med-ord-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

FALT = {'t', 's', 'ledtrad', 'fraga', 'spelIntro', 'txt', 'kommentar', 'kgInstruktion'}
TOKEN = re.compile(r'\\[a-zA-Z]+|\\.|[{}^_]|\s+|.', re.S)


def argument(tok, i):
    while i < len(tok) and tok[i].isspace():
        i += 1
    if i < len(tok) and tok[i] == '{':
        djup = 0
        while i < len(tok):
            djup += (tok[i] == '{') - (tok[i] == '}')
            i += 1
            if not djup:
                break
        return i
    if i < len(tok) and tok[i] in (r'\frac', r'\dfrac', r'\tfrac'):
        return argument(tok, argument(tok, i + 1))
    return i + 1


def stora(formel):
    """\\tfrac blir \\frac utom i exponenter, index och inuti andra bråk."""
    tok, i = TOKEN.findall(formel), 0
    while i < len(tok):
        if tok[i] in ('^', '_', r'\frac', r'\dfrac', r'\tfrac'):
            slut = argument(tok, i + 1)
            if tok[i] not in '^_':
                slut = argument(tok, slut)
                if tok[i] == r'\tfrac':
                    tok[i] = r'\frac'
            i = slut
        else:
            i += 1
    return ''.join(tok)


def byt(o, falt=''):
    if isinstance(o, str):
        return re.sub(r'\\\[[\s\S]*?\\\]', lambda m: stora(m[0]), o) if falt in FALT and 'tfrac' in o else o
    if isinstance(o, list):
        return [byt(x, falt) for x in o]
    return {k: byt(v, k) for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    skriv, kurser = '--skriv' in sys.argv, {k: {} for k in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2')}
    for rad in open(os.path.join(HAR, 'fragan-borjar-med-ord-2026-12-25.txt'), encoding='utf-8'):
        if rad.strip() and not rad.startswith('#'):
            nyckel, gammal, ny = rad.rstrip('\r\n').split(' | ')
            kurs, id_ = nyckel.split()
            kurser[kurs].setdefault(id_, []).append((gammal, ny))
    for kurs, byten in kurser.items():
        k = Kortbyte(kurs)
        for id_, kort in list(k.Q.items()):
            if kort.get('historisk') or not (id_ in byten or 'tfrac' in str(kort)):
                continue
            q = k.kopia(id_)
            # bara fältens början byts, så att samma ord mitt i en text lämnas
            for gammal, ny in byten.get(id_, []):
                ersatt(q, [('<p>' + gammal, '<p>' + ny)])
            q = byt(q)
            if q != kort:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
