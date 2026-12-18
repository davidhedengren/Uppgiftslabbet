"""Som Kortbyte, men skriver genom exakta strängbyten inom varje korts JSON-objekt (kvalitetslyftet, 2026-12-18).

Ma2-banken blandar kompakta och indenterade objekt, så hela objekt kan inte skrivas om utan att formatet ändras.
Strangbyte ändrar bara de textfält som faktiskt har nytt innehåll, och bara inom kortets eget objekt.

    from strangbyte import Strangbyte
    k = Strangbyte('ma2')
    q = k.kopia('2.71'); q['s'] = ...; k.byt(q)
    k.spara('--skriv' in sys.argv)
"""
import json
import os
import sys

HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HÄR))
sys.path.insert(0, HÄR)
from kortbyte import Kortbyte  # noqa: E402


def j(text):
    """Texten som den står inne i en JSON-sträng."""
    return json.dumps(text, ensure_ascii=False)[1:-1]


def strangar(gammal, ny, vag=()):
    """Par (gammal, ny) för alla textfält som ändrats. Bara textvärden får ändras."""
    if gammal == ny:
        return []
    if isinstance(gammal, dict) and isinstance(ny, dict):
        assert gammal.keys() == ny.keys(), vag
        return [p for k in gammal for p in strangar(gammal[k], ny[k], vag + (k,))]
    if isinstance(gammal, list) and isinstance(ny, list):
        assert len(gammal) == len(ny), vag
        return [p for i, (a, b) in enumerate(zip(gammal, ny)) for p in strangar(a, b, vag + (i,))]
    assert isinstance(gammal, str) and isinstance(ny, str), vag
    return [(gammal, ny)]


def objektspann(src):
    """{id: (start, slut)} för bankens kort, oavsett om de står kompakt eller indenterat."""
    ut, djup, istr, start = {}, 0, False, None
    k = src.index('[')
    n = len(src)
    while k < n:
        ch = src[k]
        if istr:
            if ch == '\\':
                k += 2
                continue
            if ch == '"':
                istr = False
        elif ch == '"':
            istr = True
        elif ch == '{':
            if djup == 0:
                start = k
            djup += 1
        elif ch == '}':
            djup -= 1
            if djup == 0:
                uid = json.loads(src[start:k + 1])['id']
                assert uid not in ut, uid
                ut[uid] = (start, k + 1)
        elif ch == ']' and djup == 0:
            break
        k += 1
    return ut


class Strangbyte(Kortbyte):
    def spara(self, skriv):
        andrade = {uid: q for uid, q in self.nya.items() if q != self.Q[uid]}
        if not andrade:
            print('inga ändringar')
            return []
        delar, pos = [], 0
        spann = objektspann(self.src)
        for start, slut, uid in sorted(spann[uid] + (uid,) for uid in andrade):
            txt, pos2 = self.src[start:slut], 0
            # Bladen kommer i dokumentordning. Samma sträng kan stå i flera fält (t.ex. huvudfacit och
            # deluppgiftens facit), så varje blad byts vid nästa förekomst efter det förra bytet. Bladet söks med
            # sina citattecken, så att en sträng som råkar stå inuti ett annat fält inte träffas.
            for gammal, ny in strangar(self.Q[uid], andrade[uid]):
                a, b = '"' + j(gammal) + '"', '"' + j(ny) + '"'
                i = txt.find(a, pos2)
                assert i >= 0, (uid, gammal[:80])
                txt = txt[:i] + b + txt[i + len(a):]
                pos2 = i + len(b)
            delar += [self.src[pos:start], txt]
            pos = slut
        delar.append(self.src[pos:])
        ny = ''.join(delar)
        efter = json.loads(ny[ny.index('['):ny.rindex(']') + 1])
        assert [x['id'] for x in efter] == [x['id'] for x in self.bank]
        diff = sorted(x['id'] for x, y in zip(efter, self.bank) if x != y)
        assert diff == sorted(andrade), (diff, sorted(andrade))
        for x in efter:
            if x['id'] in andrade:
                assert x == andrade[x['id']], x['id']
        if self.crlf:
            ny = ny.replace('\n', '\r\n')
        print(len(diff), 'objekt ändrade' + (' och skrivna' if skriv else ' (torrkörning)'))
        if skriv:
            with open(self.fil, 'w', encoding='utf-8', newline='') as fh:
                fh.write(ny)
        return diff
