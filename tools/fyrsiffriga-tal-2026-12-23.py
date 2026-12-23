# -*- coding: utf-8 -*-
"""Omgång 111: samma tal skrivs på ett sätt i ett kort. Står 1 000 med mellanrum någonstans i kortet
skrivs kortets alla fyrsiffriga tal så, utom årtal, kod, koder och andra talbaser.

Kör:  python -X utf8 tools/fyrsiffriga-tal-2026-12-23.py [--skriv] [--visa]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion')
GOMD = re.compile(r'(<svg.*?</svg>|<code.*?</code>|<pre.*?</pre>|<img[^>]*>)', re.S)
TAGG = re.compile(r'(<[^>]*>|&#?\w+;)')
MATTE = re.compile(r'(\\\(.*?\\\)|\\\[.*?\\\])', re.S)
TAL = re.compile(r'(?<![\d.,^_#])(?<!\{,\})(?<!\\,)([1-9]\d{3})(?![\d_])(?!\)_)(?!\\,\d)(?!-?tal)')
ISAR = re.compile(r'(?<![\d,}])(?<!\\,)([1-9])(?:\\,|\u00a0| )(\d{3})(?!\d)(?!(?:\\,|[\u00a0 ])\d{3})')
ARTAL = re.compile(r'(\bår(et|en|s)?|\bsedan|\bmellan|\bfrån|\btill|\bårsskiftet|\bmars|\bmaj|\bjuni|\baugusti|\bvåren|\bhösten|\bsommaren|[–-])\s*$', re.I)
ENHET = re.compile(r'[ \u00a0](Pa|m|km|mm|kcal|kr|W|J|Hz|N|V|kg|g|s|h|liter|Bq|st|kronor|meter|gram)\b')
# Talbaser i Matf1 och kort där siffrorna är kod eller koordinater.
EJ = {('matf1', x) for x in ('2.54', '2.84', '2.166', '2.168', '2.205', '2.350', '2.381', '2.689')} | {('ma1', '0.1053'), ('matf1', '1.711')}


def strangar(o):
    if isinstance(o, list):
        for x in o:
            yield from strangar(x)
    elif isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                if k in FALT:
                    yield v
            else:
                yield from strangar(v)


def ar(m, matte, isar):
    """Sant om talet 1700–2100 är ett årtal: i en formel bara när två årtal subtraheras, i text när ingen enhet följer."""
    if matte:
        return bool(re.search(r'(1[789]|20)\d\d\s*-\s*(1[789]|20)\d\d(?!\d)', m.string))
    if ENHET.match(m.string[m.end():]):
        return False
    return m[1] not in isar or bool(ARTAL.search(m.string[:m.start()]))


def byt(s, isar, spar):
    def ett(m, mellan):
        fore = re.search(r'\\?[A-Za-zÅÄÖåäö]+$', m.string[:m.start()])
        if fore and (not fore[0].startswith('\\') or re.fullmatch(r'\\([dt]?frac|sqrt|d?binom)', fore[0])):
            return m[0]
        n = int(m[1])
        if 1700 <= n <= 2100 and ar(m, mellan == r'\,', isar):
            return m[0]
        if 1700 <= n <= 2100:
            spar.append(m.string[max(0, m.start() - 25):m.end() + 12])
        return m[1][0] + mellan + m[1][1:]
    ut = []
    for i, del_ in enumerate(GOMD.split(s)):
        if i % 2:
            ut.append(del_)
            continue
        for bit in MATTE.split(del_):
            mellan = r'\,' if MATTE.fullmatch(bit) else '\u00a0'
            ut.append(''.join(x if TAGG.fullmatch(x) or 'Integral(' in x else TAL.sub(lambda m: ett(m, mellan), x) for x in TAGG.split(bit)))
    return ''.join(ut)


def ga(o, isar, spar):
    if isinstance(o, list):
        return [ga(x, isar, spar) for x in o]
    if isinstance(o, dict):
        ny = {k: byt(v, isar, spar) if k in FALT and isinstance(v, str) else ga(v, isar, spar) if isinstance(v, (list, dict)) else v for k, v in o.items()}
        ratt = [(a.get('txt'), b.get('txt')) for a, b in zip(o.get('alternativ') or [], ny.get('alternativ') or []) if a.get('ratt')]
        if len(ratt) == 1 and o.get('rättSvar') == ratt[0][0]:
            ny['rättSvar'] = ratt[0][1]
        return ny
    return o


if __name__ == '__main__':
    antal = 0
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid, q in k.Q.items():
            if (kurs, uid) in EJ:
                continue
            text = GOMD.sub(' ', ' ¦ '.join(strangar(q)))
            text = re.sub(r'<[^>]*>', ' ', text)
            isar = {a + b for a, b in ISAR.findall(text)}
            if not isar or not TAL.search(text):
                continue
            spar = []
            ny = ga(q, isar, spar)
            # Ett tal som nu är delat i formeln ska vara delat i texten också.
            text = re.sub(r'<[^>]*>', ' ', GOMD.sub(' ', ' ¦ '.join(strangar(ny))))
            ny = ga(ny, isar | {a + b for a, b in ISAR.findall(text)}, spar)
            if ny != q:
                antal += 1
                k.byt(ny)
                if '--visa' in sys.argv and spar:
                    print(kurs, uid, ' | '.join(spar[:4]))
        k.spara('--skriv' in sys.argv)
    print(antal, 'kort')
