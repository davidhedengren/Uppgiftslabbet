# -*- coding: utf-8 -*-
"""Omgång 116: 1) I 141 kort i Ma1 hade den samlade ledtråden kvar uppmaningar ("Dra först bort den fasta
avgiften."), fast delkorten redan ställer en fråga. Nu står delkortets fråga även i den samlade ledtråden.
2) Riktningar och areor "räknas som positiva/negativa", skrivet på ett sätt. 3) Ma4 1.153 inför inte ett k
som inte finns i formeln.

Kör:  python -X utf8 tools/samma-ledtrad-i-del-och-kort-2026-12-23.py [--skriv] [--visa]
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ'}
MARKE = re.compile(r'(<strong>[a-h]\)</strong>)')
SARSKILT = [
    ('Båda gångsträckorna räknas positivt', 'Båda gångsträckorna räknas som positiva'),
    ('Alla delsträckor ska räknas positivt', 'Alla delsträckor ska räknas som positiva'),
    ('alla delar räknas positivt', 'alla delar räknas som positiva'),
    ('en av de två areorna ska räknas negativt', 'en av de två areorna ska räknas som negativ'),
    ('Vilken av de två areorna ska räknas negativt', 'Vilken av de två areorna ska räknas som negativ'),
    ('elen under \\(x\\)-axeln räknas negativt', 'elen under \\(x\\)-axeln räknas som negativ'),
    ('Area under \\(x\\)-axeln räknas negativt', 'Area under \\(x\\)-axeln räknas som negativ'),
    ('Förflyttning åt höger räknas positivt', 'Förflyttning åt höger räknas som positiv'),
    ('sträckan bakåt räknas negativt', 'sträckan bakåt räknas som negativ'),
]
MA4_1153 = ('Perioden är \\(2\\pi\\), så \\(k=1\\).', 'Perioden är \\(2\\pi\\), så \\(x\\) behöver ingen faktor framför sig.')


def positiv(s):
    for a, b in SARSKILT:
        s = s.replace(a, b)
    s = re.sub(r'räknas (positiv|negativ)([ta]?)(?![a-zåäö])', r'räknas som \1\2', s)
    s = s.replace('räknas som positiv och nedåt negativt', 'räknas som positiv och nedåt negativ')
    # Riktningar och delar skrivs "Uppåt räknas som positiv" i resten av banken.
    return re.sub(r'(?i)((?:uppåt|nedåt|framåt|bakåt|någon area|\(4–6\)|ligger överst) räknas som (?:positiv|negativ))t(?![a-zåäö])', r'\1', s)


def ga(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [ga(x, f) for x in o]
    if isinstance(o, dict):
        return {k: ga(v, f) if k in FALT else v for k, v in o.items()}
    return o


def samlad(q):
    """Byt varje bit utan fråga i kortets ledtråd mot delkortets egen ledtråd."""
    bitar = MARKE.split(q.get('ledtrad') or '')
    delar = {d['etikett'].rstrip(')'): d.get('ledtrad') for d in q.get('spelDelar') or []}
    for i in range(1, len(bitar), 2):
        ny = delar.get(bitar[i][8])
        if '?' in bitar[i + 1] or not ny or '?' not in ny:
            continue
        ny = re.sub(r'^\s*<p>|</p>\s*$', '', ny)
        if '<p>' in ny:
            continue
        slut = re.search(r'(?:\s*</?(?:p|li|ol|br)[^>]*>\s*)*$', bitar[i + 1])[0]
        bitar[i + 1] = ' ' + ny.strip() + slut
    return ''.join(bitar)


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid, q in k.Q.items():
            ny = ga(json.loads(json.dumps(q)), positiv)
            if kurs == 'ma1' and ny.get('ledtrad'):
                ny['ledtrad'] = samlad(ny)
            if (kurs, uid) == ('mato2', '1.153'):
                ny['s'] = ny['s'].replace(*MA4_1153)
            if ny != q:
                k.byt(ny)
                if '--visa' in sys.argv and ny.get('ledtrad') != q.get('ledtrad'):
                    print(kurs, uid, ny['ledtrad'])
        k.spara('--skriv' in sys.argv)
