"""Ge ett kort eller en deluppgift egna tal, så att alla ställen följer med (kvalitetslyftet fas 5, 2026-12-23).

    from nyatal import Nyatal
    n = Nyatal('mato1')
    n.kort('2.515', [('8x^2', '32x^2'), ...], ratt=[-4, 0, 4])
    n.del_('1.1650', 'a', ('gammalt uttryck i frågan', 'nytt'), [('old', 'new'), ...], ratt='6x-2')
    n.spara('--skriv' in sys.argv)

Alla byten i en lista görs i ett enda svep, så ett nytt tal byts aldrig en gång till. Ett byte som inte hittas ger fel,
utom när kortet redan har de nya talen. Text i svg-figurer ändras aldrig.
"""
import copy, re
from kortbyte import Kortbyte

TEXT = ('t', 's', 'ledtrad', 'fraga', 'spelIntro')
OMSLAG = '<div class="facit-v2 facit-stegvis">'


def svep(text, byten, traff=None):
    """Byt alla par i ett svep utanför svg. De längsta först."""
    if not byten:
        return text
    karta = dict(byten)
    rx = re.compile('|'.join(re.escape(a) for a in sorted(karta, key=len, reverse=True)))

    def ett(m):
        if traff is not None:
            traff.add(m.group(0))
        return karta[m.group(0)]
    delar = re.split(r'(<svg[\s\S]*?</svg>)', text)
    return ''.join(d if d.startswith('<svg') else rx.sub(ett, d) for d in delar)


def inre(html):
    if html.startswith(OMSLAG) and html.endswith('</div>'):
        return html[len(OMSLAG):-len('</div>')]
    return re.sub(r'^<p>|</p>$', '', html)


class Nyatal(Kortbyte):
    def _klar(self, uid, traff, byten, ratt, nuvarande):
        saknas = [a for a, _ in byten if a not in traff]
        if not saknas:
            return False
        assert nuvarande == ratt, (uid, 'hittar inte', saknas)
        return True

    def kort(self, uid, byten, ratt=None, **falt):
        q = self.kopia(uid)
        mal = q.get('rättSvar') if ratt is None else ratt
        if ratt is not None and q.get('rättSvar') == ratt:
            return
        traff = set()
        for f in TEXT:
            if isinstance(q.get(f), str):
                q[f] = svep(q[f], byten, traff)
        if self._klar(uid, traff, byten, mal, q.get('rättSvar')):
            return
        q['rättSvar'] = mal
        q.update(falt)
        self.byt(q)

    def del_(self, uid, et, fraga, byten, ratt=None, tolerans=None):
        q = self.kopia(uid)
        i = next(i for i, d in enumerate(q['spelDelar']) if d['etikett'].rstrip(')') == et)
        d = q['spelDelar'][i]
        nu = d.get('rättSvar', q['rättSvar'][i] if isinstance(q.get('rättSvar'), list) else None)
        if nu == ratt and fraga[0] not in q['t']:
            return
        gammal = copy.deepcopy(d)
        traff = set()
        for f in TEXT:
            if isinstance(d.get(f), str):
                d[f] = svep(d[f], [fraga, *byten], traff)
        if self._klar(uid + et, traff, byten, ratt, nu):
            return
        assert fraga[0] in q['t'], (uid, et, 'frågan')
        q['t'] = q['t'].replace(fraga[0], fraga[1], 1)
        a, b = inre(gammal['s']), inre(d['s'])
        if q['s'].count(a) == 1:
            q['s'] = q['s'].replace(a, b)
        else:  # kortets facit har ett gemensamt första steg: byt i deluppgiftens eget avsnitt
            avsnitt = q['s'].split('<div class="facit-del">')
            avsnitt[i + 1] = svep(avsnitt[i + 1], [fraga, *byten])
            assert d['s'][d['s'].index('<p class="facit-svar">'):].replace('</div>', '') in avsnitt[i + 1], (uid, et, 'facit')
            q['s'] = '<div class="facit-del">'.join(avsnitt)
        a, b = inre(gammal.get('ledtrad') or '\0'), inre(d.get('ledtrad') or '')
        if a in (q.get('ledtrad') or ''):
            q['ledtrad'] = q['ledtrad'].replace(a, b)
        if isinstance(q.get('rättSvar'), list):
            q['rättSvar'][i] = ratt
        if 'rättSvar' in d:
            d['rättSvar'] = ratt
        self.byt(q)
