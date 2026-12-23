# Omgång 77: två felalternativ får en egen kommentar i stället för samma som det rätta; decimaltal i talpar skrivs (5{,}6;\ 7{,}2), och "normaliseras om" blir vanligt språk (Ma1).
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

PAR = re.compile(r'\((\d+),(\d+);(\d+),(\d+)\)')
ORD = [('När behöver resultatet normaliseras om?', 'När måste resultatet skrivas om för att vara i grundpotensform?'),
       ('men måste normaliseras om.', 'men måste skrivas om för att vara i grundpotensform.')]


def rek(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [rek(v, f) for v in x]
    if isinstance(x, dict):
        return {k: rek(v, f) for k, v in x.items()}
    return x


def ordval(s):
    for a, b in ORD:
        s = s.replace(a, b)
    return s


for kurs, f in (('mato1', lambda s: PAR.sub(r'(\1{,}\2;\\ \3{,}\4)', s)), ('ma1', ordval)):
    k = Kortbyte(kurs)
    for uid in list(k.Q):
        q = k.kopia(uid)
        ny = rek(q, f)
        if ny != q:
            k.byt(ny)
            print(kurs, uid)
    k.spara('--skriv' in sys.argv)

FEL = {('ma1', '4.42'): (3, r'\(\sqrt5\) är en katet, men den ligger intill den minsta vinkeln, inte mitt emot.'),
       ('matf1', '2.719'): (2, r'Hälften av \(4k^2\) är \(2k^2\), inte \(k^2\).')}
for (kurs, uid), (i, text) in FEL.items():
    k = Kortbyte(kurs)
    q = k.kopia(uid)
    assert not q['alternativ'][i].get('ratt')
    q['alternativ'][i]['kommentar'] = text
    if q != k.Q[uid]:
        k.byt(q)
        print(kurs, uid)
    k.spara('--skriv' in sys.argv)
