"""Tabellvärden i kgInstruktion på de kort och delkort som räknar med dem.

Kunskapsgymmet visar kortets kgInstruktion bara när hela uppgiften visas. Ett delkort måste ha en egen.
Dessutom saknade 59 kort i Fysik 2 ljudhastigheten, och den som räknade med 343 m/s kunde få fel.

  python -X utf8 tools/fy-instruktion-delkort-2026-12-22.py [--skriv]
"""
import json
import os
import re
import sys

ROT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LJUD = 'Ljudhastigheten i luft är 340 m/s.'
TRÖSKEL = 'Hörtröskeln är 10⁻¹² W/m².'
UPP = 'Uppåt räknas som positiv riktning.'

# id: instruktion. Kort utan delkort, eller där bara hela uppgiften behöver den.
HELA2 = {i: LJUD for i in '''2.71 2.72 2.73 2.74 2.77 2.78 2.79 2.84 2.85 2.92 2.93 2.94 2.95 2.122 2.141 2.142 2.143 2.149 2.150
2.157 2.165 2.166 2.167 2.168 2.169 2.170 2.171 2.354 2.355 2.356 2.358 2.359 2.361 2.362 2.363 2.364 2.369 2.370 2.371 2.372
2.373 2.375 2.378 2.381 2.382 2.384 2.385 2.386 2.610 2.613 2.614 2.615 2.616 2.618 2.620 2.621 2.622 2.626 2.627'''.split()}
HELA2 |= {i: TRÖSKEL for i in '''2.96 2.103 2.104 2.105 2.172 2.194 2.195 2.319 2.320 2.322 2.323 2.325 2.326 2.327 2.328 2.329
2.330 2.335 2.338 2.339 2.349 2.350'''.split()}
# id: (delkort, instruktion)
DELAR2 = {
    '1.69': ('abc', 'Tyngdaccelerationen är 1,62 m/s² på månen och 9,82 m/s² på jorden.'),
    '1.119': ('b', UPP), '2.304': ('be', UPP), '2.306': ('b', UPP),
    '2.498': ('b', 'Tyngdaccelerationen på månen är 1,62 m/s².'),
    '2.157': ('b', LJUD), '2.171': ('a', LJUD), '2.358': ('ab', LJUD), '2.362': ('ab', LJUD), '2.364': ('abc', LJUD),
    '2.369': ('ab', LJUD), '2.370': ('ab', LJUD), '2.371': ('ab', LJUD), '2.378': ('b', LJUD), '2.385': ('ab', LJUD),
    '2.322': ('abc', TRÖSKEL), '2.323': ('ab', TRÖSKEL), '2.325': ('ab', TRÖSKEL), '2.326': ('ab', TRÖSKEL),
    '2.172': ('ab', TRÖSKEL), '2.327': ('b', TRÖSKEL), '2.330': ('a', TRÖSKEL), '2.335': ('abc', TRÖSKEL), '2.338': ('a', TRÖSKEL),
    '2.339': ('ab', TRÖSKEL), '2.349': ('abc', TRÖSKEL), '2.350': ('abc', TRÖSKEL),
}
DELAR2['2.510'] = ('a', 'Ett negativt värde betyder under jämviktsläget.')
DELAR2['3.406'] = ('b', r'Koppars resistivitet är \\(1{,}7\\cdot10^{-8}\\) Ωm.')
SOLMAG = 'Solens absoluta magnitud är +4,74.'
HELA2 |= {i: SOLMAG for i in '5.32 5.33 5.34 5.39 5.360 5.361 5.362 5.365 5.366 5.367 5.368 5.455 5.457'.split()}
DELAR2 |= {i: (d, SOLMAG) for i, d in (('5.32', 'b'), ('5.39', 'b'), ('5.360', 'b'), ('5.361', 'a'), ('5.362', 'b'), ('5.365', 'b'),
                                      ('5.366', 'c'), ('5.368', 'c'))}
HELA2 |= {i: SOLMAG for i in '5.30 5.31 5.35 5.40 5.42 5.356 5.357 5.358 5.428 5.447 5.448'.split()}
DELAR2 |= {i: (d, SOLMAG) for i, d in (('5.30', 'ab'), ('5.35', 'bc'), ('5.40', 'cd'), ('5.42', 'def'))}
VATTENINDEX = 'Vattnets brytningsindex är 1,33.'
DELAR2 |= {i: (d, VATTENINDEX) for i, d in (('4.368', 'b'), ('4.369', 'b'), ('4.389', 'b'), ('4.410', 'bc'), ('4.441', 'b'))}
DELAR2['4.394'] = ('ab', 'Isens brytningsindex är 1,309. Vattnets brytningsindex är 1,333.')
VATTEN = 'Vattnets densitet är 998 kg/m³.'
GULD = 'Guld har densiteten 19,3 g/cm³ och silver 10,5 g/cm³.'
DELAR1 = {
    '2.77': ('ab', 'Järnets densitet är 7,87 g/cm³.'), '6.72': ('bc', VATTEN), '6.104': ('bc', VATTEN),
    '7.36': ('b', 'Luftens densitet är 1,2 kg/m³.'), '8.8': ('a', 'Kopparns resistivitet är 1,72·10⁻⁸ Ωm.'),
    '9.15': ('b', 'Viktfaktorn är 1 för gammastrålning och 20 för alfastrålning.'),
    '6.476': ('b', 'Havsvattnets densitet är 1025 kg/m³.'), '2.372': ('ab', GULD),
}


def satt(rå, start, slut, ankare, text):
    """Lägg till text i objektets kgInstruktion mellan start och slut. ankare är fältet som den skrivs före."""
    d = rå[start:slut]
    m = re.search(r'"kgInstruktion": "((?:[^"\\]|\\.)*)"', d)
    if m:
        if text in m[1]:
            return rå
        ny = f'"kgInstruktion": "{text} {m[1]}"'
        return rå[:start + m.start()] + ny + rå[start + m.end():]
    i = d.index(ankare)
    indrag = d[d.rindex('\n', 0, i) + 1:i]
    assert not indrag.strip(), d[max(0, i - 80):i + 20]
    return rå[:start + i] + f'"kgInstruktion": "{text}",\n{indrag}' + rå[start + i:]


def objekt(rå, i, a, b):
    """Det innersta objektet i rå[a:b] som når förbi i."""
    k = i
    while True:
        k = rå.rindex('{', a, k)
        try:
            slut = k + json.JSONDecoder().raw_decode(rå[k:b])[1]
        except json.JSONDecodeError:
            continue
        if slut > i:
            return k, slut


def kortgranser(rå, uid):
    """Kortets början och slut och indraget för dess fält (två eller fyra blanksteg)."""
    m = re.search(rf'\n( +)"id": "{re.escape(uid)}"', rå)
    a, b = objekt(rå, m.start() + 1, 0, len(rå))
    return a, b, len(m[1])


def delgranser(rå, a, b, etikett):
    m = re.compile(rf'\n( +)"etikett": "{etikett}"').search(rå, a, b)
    return objekt(rå, m.start() + 1, a, b)


def kor(fil, hela, delar, skriv):
    p = os.path.join(ROT, fil)
    före = open(p, encoding='utf8', newline='').read()
    crlf = '\r\n' in före
    rå = före.replace('\r\n', '\n')
    for uid, text in hela.items():
        a, b, n = kortgranser(rå, uid)
        # Bara kortets egna fält, inte delkortens: de ligger längre in.
        kort, in_ = rå[a:b], ' ' * n
        m = re.search(rf'\n{in_}"kgInstruktion": "((?:[^"\\]|\\.)*)"', kort)
        if m:
            if text not in m[1]:
                rå = rå[:a + m.start()] + f'\n{in_}"kgInstruktion": "{text} {m[1]}"' + rå[a + m.end():]
        else:
            i = a + kort.index(f'\n{in_}"id": "{uid}"') + 1
            rå = rå[:i] + f'{in_}"kgInstruktion": "{text}",\n' + rå[i:]
    for uid, (etiketter, text) in delar.items():
        for e in etiketter:
            a, b, _ = kortgranser(rå, uid)
            c, d = delgranser(rå, a, b, e)
            rå = satt(rå, c, d, f'"etikett": "{e}"', text)
    # Bara kgInstruktion får ha ändrats
    las = lambda t: json.loads(t[t.index('['):t.rindex(']') + 1])
    try:
        bank1, bank2 = las(före), las(rå)
    except json.JSONDecodeError:
        bank1 = bank2 = None
    if bank1 is not None:
        assert len(bank1) == len(bank2)
        for x, y in zip(bank1, bank2):
            for o in (x, y):
                o.pop('kgInstruktion', 0)
                for d in o.get('spelDelar') or []:
                    d.pop('kgInstruktion', 0)
            assert x == y, x['id']
    if crlf:
        rå = rå.replace('\n', '\r\n')
    print(fil, 'inga ändringar' if rå == före else f'{rå.count("kgInstruktion") - före.count("kgInstruktion")} nya fält', '' if bank1 else '(ej JSON)')
    if skriv and rå != före:
        open(p, 'w', encoding='utf8', newline='').write(rå)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    kor('uppgifter2.js', HELA2, DELAR2, skriv)
    kor('uppgifter.js', {}, DELAR1, skriv)
