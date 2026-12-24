"""Kvalitetslyftet omgång 215: likhetstecknen stod inte under varandra i 53 facit i Ma3c.

Raderna i formeln började med ett extra &, så vänsterledet och likhetstecknet hamnade i var sin kolumn med ett stort
mellanrum. Första & på raden tas bort, så att varje rad har ett & före likhetstecknet.
Dessutom två ordval i Ma1: "4 personal" är "4 anställda" (7.143), "En yrkesarbetare" är "En elektriker" (7.175).

    python -X utf8 tools/likhetstecken-i-rad-2026-12-24.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

BLOCK = re.compile(r'(\\begin\{aligned\})((?:(?!\\begin\{)[\s\S])*?)(\\end\{aligned\})')


def ratta(m):
    rader = re.split(r'(\\\\(?:\[[^\]]*\])?)', m[2])
    if not all(r.startswith('&') and len(re.findall(r'&(?!lt;|gt;|amp;)', r)) == 2 for r in rader[::2]):
        return m[0]
    return m[1] + ''.join(r[1:] if i % 2 == 0 else r for i, r in enumerate(rader)) + m[3]


def ga(x):
    if isinstance(x, str):
        return BLOCK.sub(ratta, x)
    if isinstance(x, list):
        return [ga(v) for v in x]
    if isinstance(x, dict):
        return {k: ga(v) for k, v in x.items()}
    return x


ORD = {
    '7.143': [
        ('1 personal per 6 boende dagtid', '1 anställd per 6 boende dagtid'),
        ('Hur många personal behövs dagtid?', 'Hur många anställda behövs dagtid?'),
        ('Hur många personaltimmar går åt per dygn?', 'Hur många arbetstimmar går åt per dygn?'),
        (r'\text{Antal personal}=\dfrac{\text{antal boende}}{\text{boende per personal}}', r'\text{Antal anställda}=\dfrac{\text{antal boende}}{\text{boende per anställd}}'),
        ('4 personal.', '4 anställda.'),
        ('3 personal på kvällen', '3 anställda på kvällen'),
        ('Personal under dygnets tre pass', 'Anställda under dygnets tre pass'),
        ('Personaltimmar = antal personal · passets längd', 'Arbetstimmar = antal anställda · passets längd'),
        ('72 personaltimmar', '72 arbetstimmar')],
    '7.175': [('En yrkesarbetare använder', 'En elektriker använder')],
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Kortbyte('mato1')
    for uid in list(k.Q):
        if '&' in str(k.Q[uid].get('s', '')) or 'spelDelar' in k.Q[uid]:
            q = ga(k.kopia(uid))
            if q != k.Q[uid]:
                k.byt(q)
    k.spara(skriv)
    k = Kortbyte('ma1')
    for uid, par in ORD.items():
        q = k.kopia(uid)
        if ersatt(q, par):
            k.byt(q)
    k.spara(skriv)
