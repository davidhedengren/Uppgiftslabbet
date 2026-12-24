r"""Kvalitetslyftet omgång 253–255: kraftstegen i Fysik 1 säger vilka krafter som är med innan siffrorna sätts in.

Raderna i .txt-filen är "id[del] steg | förklaring". Förklaringen läggs mellan stegets rubrik och uträkning,
både i delkortets lösning och i hela kortets.

    python -X utf8 tools/forklaring-i-kraftsteg-2026-12-24.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

LISTA = os.path.join(HAR, 'forklaring-i-kraftsteg-2026-12-24.txt')
# Rubriker som nämnde fel föremål eller fel läge
RUBRIK = {
    '3.717': ('komposant längs planet:', 'komposant längs bandet:'),
    '4.19': ('Jämvikt för vikten:', 'Jämvikt för lasten:'),
    '4.63': ('Jämvikt för vikten:', 'Jämvikt för klossen:'),
    '4.65': ('Jämvikt för vikten:', 'Jämvikt för lasten:'),
    '4.212': ('Jämvikt för vikten:', 'Jämvikt för ananasen:'),
    '4.341': ('Jämvikt för vikten:', 'Jämvikt för plattan:'),
    '4.489': ('Vila längs planet:', 'Vila längs hällen:'),
    '4.565': ('Kontaktkraften skjuter de två bakre:', 'Kontaktkraften skjuter de två främre klossarna:'),
    '4.614': ('när lådan glider uppför:', 'när pulkan glider uppför:'),
    '4.616': ('när lådan glider uppför:', 'när skidåkaren glider uppför:'),
    '4.620': ('när lådan glider uppför:', 'när bilen glider uppför:'),
    '4.807': ('Newtons andra lag i hissen,', 'Newtons andra lag i vagnen,'),
    '4.1191': ('Normalkraft på planet:', 'Normalkraft från rullbandet:'),
    '4.1443': ('komposant längs planet:', 'komposant längs kanan:'),
    '4.1451': ('vinkelrätt mot planet:', 'vinkelrätt mot kanan:'),
    '5.450': ('Energiprincipen i backen:', 'Energiprincipen på vägen ner:'),
}
STEG = re.compile(r'<li>.*?</li>', re.S)


def rader():
    with open(LISTA, encoding='utf-8') as f:
        for rad in f:
            if rad.strip() and not rad.startswith('#'):
                nyckel, text = rad.rstrip('\n').split(' | ', 1)
                id_, steg = nyckel.split()
                m = re.match(r'(\d+\.\d+)([a-z]?)$', id_)
                yield id_, m[1], m[2], int(steg), text.strip()


def nytt_steg(li, text, id_):
    slut = li.index('</p>') + 4  # efter rubriken
    if li[slut:].startswith(f'<p>{text}</p>'):
        return li
    rest = li[slut:]
    if rest.startswith('<p>'):  # förklaringen är omformulerad i listan
        rest = rest[rest.index('</p>') + 4:]
    assert rest == '</li>' or rest.startswith('<div class="facit-matte">'), f'{id_}: {rest[:80]}'
    return f'{li[:slut]}<p>{text}</p>{rest}'


def byt_i(html, steg, text, id_):
    trad = list(STEG.finditer(html))
    m = trad[steg - 1]
    return html[:m.start()] + nytt_steg(m[0], text, id_) + html[m.end():]


if __name__ == '__main__':
    k = Kortbyte('fy1')
    rorda = {}
    for id_, kort, del_, steg, text in rader():
        q = rorda.setdefault(kort, k.kopia(kort))
        if not del_:
            q['s'] = byt_i(q['s'], steg, text, id_)
            continue
        i = next(i for i, d in enumerate(q['spelDelar']) if d['etikett'] == del_)
        d = q['spelDelar'][i]
        d['s'] = byt_i(d['s'], steg, text, id_)
        bitar = re.split(r'(?=<div class="facit-del">)', q['s'])
        j = next(j for j, b in enumerate(bitar) if f'<span class="facit-mark">{del_})</span>' in b)
        bitar[j] = byt_i(bitar[j], steg, text, id_)
        q['s'] = ''.join(bitar)
    for kort, (gammalt, nytt) in RUBRIK.items():
        q = rorda.setdefault(kort, k.kopia(kort))
        assert gammalt in q['s'] or nytt in q['s'], f'{kort}: saknar {gammalt}'
        for objekt in (q, *(q.get('spelDelar') or [])):
            if objekt.get('s'):
                objekt['s'] = objekt['s'].replace(gammalt, nytt)
    for q in rorda.values():
        k.byt(q)
    k.spara('--skriv' in sys.argv)
