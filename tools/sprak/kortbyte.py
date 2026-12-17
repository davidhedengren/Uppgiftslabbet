"""Byt hela uppgiftsobjekt i en bank och behåll filens radslut (kvalitetslyftet fas 5, 2026-12-17).

    from kortbyte import Kortbyte
    k = Kortbyte('mato1')
    q = k.kopia('3.127'); q['t'] = ...; k.byt(q)
    k.spara('--skriv' in sys.argv)

`spara` kontrollerar att bara de bytta objekten ändras och att filen fortfarande är giltig, och skriver
med samma radslut som originalet (bankerna står med CRLF i arbetskopian). Utan skriv visas bara vad som ändras.
"""
import json, os, re, sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HÄR))
sys.path.insert(0, HÄR)
import bankobjekt as B  # noqa: E402
from sprakverktyg import FIL, UL  # noqa: E402


class Kortbyte:
    def __init__(self, kod):
        self.fil = os.path.join(UL, FIL[kod])
        self.ra = open(self.fil, encoding='utf-8', newline='').read()
        self.crlf = '\r\n' in self.ra
        self.src = self.ra.replace('\r\n', '\n')
        self.bank = json.loads(self.src[self.src.index('['):self.src.rindex(']') + 1])
        self.Q = {q['id']: q for q in self.bank}
        self.nya = {}

    def kopia(self, uid):
        return json.loads(json.dumps(self.nya.get(uid, self.Q[uid])))

    def byt(self, q):
        self.nya[q['id']] = q

    def _kompakta(self, ny, andrade):
        """Listor som stod på en rad i originalobjektet (t.ex. omrTidigare i Fy1) skrivs på en rad igen."""
        kompakt = {}
        for start, slut, obj in B.spann(self.src):
            if str(obj.get('id')) in andrade:
                for m in re.finditer(r'^[ \t]*("[^"\n]+"): (\[[^\n]*\]),?$', self.src[start:slut], re.M):
                    kompakt.setdefault(str(obj['id']), []).append((m.group(1), json.loads(m.group(2)), m.group(2)))
        if not kompakt:
            return ny
        delar, pos = [], 0
        for start, slut, obj in B.spann(ny):
            uid = str(obj.get('id'))
            if uid in kompakt:
                txt = ny[start:slut]
                for nyckel, varde, rad in kompakt[uid]:
                    rx = re.compile(r'^([ \t]*)' + re.escape(nyckel) + r': \[\n(?:.*\n)*?\1\]', re.M)
                    for m in rx.finditer(txt):
                        if json.loads(m.group(0)[m.group(0).index('['):]) == varde:
                            txt = txt[:m.start()] + m.group(1) + nyckel + ': ' + rad + txt[m.end():]
                            break
                delar += [ny[pos:start], txt]
                pos = slut
        delar.append(ny[pos:])
        return ''.join(delar)

    def spara(self, skriv):
        andrade = {uid: q for uid, q in self.nya.items() if q != self.Q[uid]}
        if not andrade:
            print('inga ändringar')
            return []
        ny = self._kompakta(B.ersatt(self.src, andrade), andrade)
        efter = json.loads(ny[ny.index('['):ny.rindex(']') + 1])
        assert [x['id'] for x in efter] == [x['id'] for x in self.bank]
        diff = sorted(x['id'] for x, y in zip(efter, self.bank) if x != y)
        assert diff == sorted(andrade), diff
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
