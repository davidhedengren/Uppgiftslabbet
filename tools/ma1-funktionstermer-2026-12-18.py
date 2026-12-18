"""Ta bort endast Ma1a för de 99 uppgifter som läraren valde 2026-12-18."""
import json
import re
import sys
from pathlib import Path

FIL = Path(__file__).resolve().parents[1] / 'uppgifterma1.js'
VALDA = set("""
2.06 2.15 2.24 2.26 2.30 2.48 2.61 2.62 2.63 2.86 2.87 2.89
2.91 2.94 2.95 2.100 2.103 2.104 2.108 2.109 2.112 2.114 2.149 2.150
2.151 2.152 2.154 2.189 2.201 2.219 2.227 2.229 2.231 2.232 2.233 2.234
2.235 2.236 2.238 2.241 2.250 2.258 2.259 2.260 2.267 2.269 2.270 2.271
2.272 2.274 2.279 2.280 2.281 2.283 2.287 2.288 2.290 2.291 2.295 2.299
2.300 2.305 2.320 2.321 2.322 2.323 2.324 2.325 2.326 2.327 2.328 2.329
2.376 2.377 2.378 2.380 2.389 2.410 2.411 2.430 2.431 2.432 2.436 2.438
2.439 2.492 2.493 2.494 2.495 2.496 2.497 2.514 2.515 2.516 2.517 2.518
2.519 6.133 8.05
""".split())
ORD = re.compile(r'riktnings[\s-]*koefficient|funktions[\s-]*(värde|uttryck)', re.I)
FALT = ('t', 's', 'ledtrad', 'alternativ', 'kgInstruktion', 'spelIntro', 'spelDelar', 'svarEtiketter', 'metoder')


def uppdatera(src):
    start, slut = src.index('['), src.rindex(']')
    gamla = json.loads(src[start:slut+1])
    assert len(VALDA) == 99 and len({q['id'] for q in gamla}) == len(gamla)
    kvar = VALDA.copy()
    nya = []
    antal = 0
    for q in gamla:
        if q['id'] in VALDA:
            kvar.remove(q['id'])
            assert q['kurs'] in (['1a', '1b', '1c'], ['1b', '1c']), q['id']
            if '1a' in q['kurs']:
                assert ORD.search(json.dumps([q.get(k) for k in FALT], ensure_ascii=False)), q['id']
                q = dict(q, kurs=['1b', '1c'])
                antal += 1
        nya.append(q)
    assert not kvar, kvar
    # Behåll bankfilens indrag, radslut och alla andra fält exakt som de är.
    def byt(träff):
        if träff['id'] in VALDA:
            return träff['start']
        return träff[0]

    text, _ = re.subn(r'(?P<start>^    "id": "(?P<id>\d+\.\d+)",\r?\n'
                      r'(?:    "(?:kap|omr)": [^\n]+\n){2}    "kurs": \[\r?\n)'
                      r'      "1a",\r?\n(?=      "1b",)', byt, src, flags=re.M)
    assert json.loads(text[start:text.rindex(']')+1]) == nya
    print(f'{antal} ändrade spårval av {len(VALDA)} valda uppgifter.')
    return text


if __name__ == '__main__':
    with FIL.open(encoding='utf-8', newline='') as f:
        src = f.read()
    ut = uppdatera(src)
    if ut != src and '--skriv' in sys.argv:
        with FIL.open('w', encoding='utf-8', newline='') as f:
            f.write(ut)
