# Omgång 78: tal med fem siffror eller fler skrivs i grupper om tre: 86\,400 i formler och 86 400 (hårt mellanslag) i text.
# Undantag: talbaser, siffror efter decimaltecknet, kod, länkar och kort där själva siffrorna är frågan.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion'}
FREDAT = re.compile(r'(<svg.*?</svg>|<code.*?</code>|<pre.*?</pre>|<[^>]*>|&#?\w+;)', re.S)
MATTE = re.compile(r'(\\\(.*?\\\)|\\\[.*?\\\])', re.S)
TAL = re.compile(r'(?<![\d.,^_#])(?<!\{,\})(\d{5,})(?![\d_])(?!\)_)')
EJ = {('ma1', '0.1053'), ('matf1', '1.711')}


def grupp(s, mellan):
    n = len(s) % 3 or 3
    return mellan.join([s[:n]] + [s[i:i + 3] for i in range(n, len(s), 3)])


def text(s, kurs):
    def byt(m, mellan):
        # Bokstav före talet är tillåten bara i kommandon som \cdot86400.
        fore = re.search(r'\\?[A-Za-zÅÄÖåäö]+$', m.string[:m.start()])
        if fore and not fore[0].startswith('\\'):
            return m[0]
        # Nollor och ettor i Matf1 är tal i basen två.
        if m[1][0] == '0' or kurs == 'matf1' and set(m[1]) <= {'0', '1', '2'} and m[1] not in ('10000', '100000', '1000000', '10000000000', '12000', '120000', '22100'):
            return m[0]
        return grupp(m[1], mellan)
    ut = []
    for bit in MATTE.split(s):
        if MATTE.fullmatch(bit):
            ut.append(''.join(x if FREDAT.fullmatch(x) else TAL.sub(lambda m: byt(m, r'\,'), x) for x in FREDAT.split(bit)))
        else:
            ut.append(''.join(x if FREDAT.fullmatch(x) or 'Integral(' in x else TAL.sub(lambda m: byt(m, '\u00a0'), x) for x in FREDAT.split(bit)))
    return ''.join(ut)


def hela(s, kurs):
    # Figurer och kod delas bort först, så att de aldrig blandas ihop med formler.
    bitar = re.split(r'(<svg.*?</svg>|<code.*?</code>|<pre.*?</pre>|<img[^>]*>)', s, flags=re.S)
    return ''.join(b if i % 2 else text(b, kurs) for i, b in enumerate(bitar))


def ga(o, kurs):
    if isinstance(o, list):
        return [ga(x, kurs) for x in o]
    if isinstance(o, dict):
        ny = {k: hela(v, kurs) if k in FALT and isinstance(v, str) else ga(v, kurs) if isinstance(v, (list, dict)) else v for k, v in o.items()}
        ratt = [(a.get('txt'), b.get('txt')) for a, b in zip(o.get('alternativ') or [], ny.get('alternativ') or []) if a.get('ratt')]
        if len(ratt) == 1 and o.get('rättSvar') == ratt[0][0]:
            ny['rättSvar'] = ratt[0][1]
        return ny
    return o


for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
    k = Kortbyte(kurs)
    for uid in list(k.Q):
        if (kurs, uid) in EJ or '"' in uid:
            continue
        q = k.kopia(uid)
        ny = ga(q, kurs)
        if ny != q:
            k.byt(ny)
            if '--visa' in sys.argv:
                fore, efter = str(q), str(ny)
                print(kurs, uid, ' | '.join(sorted(set(re.findall(r'.{12}\d{1,3}(?:(?:\\\\,|\\xa0|\u00a0)\d{3})+.{8}', efter)) - set(re.findall(r'.{12}\d{1,3}(?:(?:\\\\,|\\xa0|\u00a0)\d{3})+.{8}', fore)))[:3]))
    k.spara('--skriv' in sys.argv)
