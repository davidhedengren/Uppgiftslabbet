r"""Kvalitetslyftet omgång 312: när frågan bara ger kurvan y = … och facit räknar med f, säger facit först vad f är.

"Låt \(f(x)=x^2-2x\)." läggs i det steg där f används första gången. Står f redan i rubriken blir det "Här är \(f(x)=…\)."
Bara Ma3c: korten om tangenter och sekanter. I Ma4 står f bara i regelrubriker.

    python -X utf8 tools/funktionen-definieras-2026-12-25.py [--skriv | --lista]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

KURSER = ('mato1',)
KURVA = re.compile(r"\\[(\[]\s*y\s*=\s*((?:(?!\\[)\]]).)+?)[.,]?\s*\\[)\]]", re.S)
ANV = re.compile(r"(?<![A-Za-z\\])f(?:'|\^\{\\prime\})?\(")
REGEL = re.compile(r"(?<![A-Za-z\\])f(?:'|\^\{\\prime\})?\((?:a|b|a[+-]h)\)")
DEF = re.compile(r"(?<![A-Za-z\\])f\(x\)\s*&?=")
RUBRIK = re.compile(r'<p class="facit-rubrik">.*?</p>', re.S)


def uttryck(fraga):
    text = re.sub(r'<svg.*?</svg>', ' ', fraga, flags=re.S)
    if ANV.search(text) or re.search(r"\\\(f('|\^\{\\prime\})?\\\)", text):
        return None
    alla = {m.group(1).strip() for m in KURVA.finditer(text) if not re.match(r'kx\+m$|-?\d*$', m.group(1).strip())}
    alla = {u for u in alla if not re.fullmatch(r'-?[\d{},]*[a-z]?x?([+-](\d+|[a-z]))?', u)}
    return alla.pop() if len(alla) == 1 else None


def med_definition(s, u):
    """Lägg in definitionen i det första steget som använder f. Regelrubriker med a och b räknas inte."""
    if DEF.search(REGEL.sub('', s)) or "y'" in s or r'y^{\prime}' in s:
        return s
    for m in ANV.finditer(s):
        fore = s[:m.start()]
        if REGEL.match(s, m.start()):
            continue
        r = [x for x in RUBRIK.finditer(s) if x.start() < m.start()]
        if not r:
            return s
        slut = r[-1].end()
        namnd = ANV.search(REGEL.sub('', r[-1].group()))  # rubriken använder redan f
        mening = ('Här är' if namnd else 'Låt') + r' \(f(x)=' + u + r'\).'
        rest = s[slut:]
        if rest.startswith('<p>'):
            return s[:slut] + '<p>' + mening + ' ' + rest[3:]
        return s[:slut] + '<p>' + mening + '</p>' + rest
    return s


def main():
    skriv, lista = '--skriv' in sys.argv, '--lista' in sys.argv
    andrat = False
    for kurs in KURSER:
        k = Kortbyte(kurs)
        n = 0
        for q0 in list(k.Q.values()):
            if q0.get('historisk') or not isinstance(q0.get('s'), str) or q0.get('spelDelar'):
                continue
            u = uttryck(q0['t'])
            if not u:
                continue
            ny = med_definition(q0['s'], u)
            if ny != q0['s']:
                q = k.kopia(q0['id'])
                q['s'] = ny
                k.byt(q)
                n += 1
                if lista:
                    i = ny.index(r' \(f(x)=' + u + r'\).')
                    print(q0['id'], '|', re.sub(r'<[^>]+>', ' ', ny[max(0, i - 75):i + len(u) + 90]))
        if n:
            k.spara(skriv)
            andrat = True
        print(kurs, n, 'kort')
    print(('skrivet' if skriv else 'provkörning') if andrat else 'inga ändringar')


if __name__ == '__main__':
    main()
