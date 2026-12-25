r"""Kvalitetslyftet omgång 282: bråk i facitrubriker skrivs med \dfrac, så att täljare och nämnare går att läsa på en mobil.

Samma formel stod tidigare ibland med litet och ibland med stort bråk. Bråk i exponenter, index och inuti andra bråk
behåller sin storlek.

    python -X utf8 tools/stora-brak-i-rubriker-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

RUBRIK = re.compile(r'(<p class="facit-rubrik">)(.*?)(</p>)', re.S)
TOKEN = re.compile(r'\\[a-zA-Z]+|\\.|[{}^_]|\s+|.', re.S)


def argument(tok, i):
    """Index efter ett argument som börjar vid i."""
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
    tok, ut, i = TOKEN.findall(formel), [], 0
    while i < len(tok):
        if tok[i] in '^_' or tok[i] in (r'\frac', r'\dfrac', r'\tfrac'):
            slut = argument(tok, i + 1)
            if tok[i] not in '^_':
                slut = argument(tok, slut)
            ut.append(r'\dfrac' if tok[i] not in '^_' else tok[i])
            ut += tok[i + 1:slut]
            i = slut
        else:
            ut.append(tok[i])
            i += 1
    return ''.join(ut)


def rubriker(s):
    return RUBRIK.sub(lambda m: m[1] + re.sub(r'\\\((.*?)\\\)', lambda f: r'\(' + stora(f[1]) + r'\)', m[2], flags=re.S) + m[3], s)


def varv(v):
    if isinstance(v, str):
        return rubriker(v) if 'facit-rubrik' in v and re.search(r'\\t?frac', v) else v
    if isinstance(v, list):
        return [varv(x) for x in v]
    if isinstance(v, dict):
        return {k: varv(x) for k, x in v.items()}
    return v


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for id_, kort in k.Q.items():
            if kort.get('historisk') or not re.search(r'\\t?frac', (kort.get('s') or '') + str(kort.get('spelDelar') or '')):
                continue
            q = varv(k.kopia(id_))
            if q != kort:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
