"""Inga svarsprickar i Ma2:s avläsningsgrafer (felrapport Uppgiftslabbet 2026-12-01 08:48, Ma2 2.06).

Läraren: ”Ta bort prickarna på grafen också.” I 2.06 och tio andra grafer från samma generator togs prickarna bort
samma dag. Här tas prickar och punktetiketter bort i de övriga graferna där eleven ska läsa av just de punkterna
(nollställen, vertex, skärning med y-axeln eller med en linje): 16 andragradsgrafer och fyra exponentialgrafer.
Kurvetiketter (f, g, q) står kvar. Punkter som är givna i texten behåller sina prickar (2.259, 2.90 m.fl.).

  python tools/grafprickar-2026-12-01.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

FIL = Path(__file__).resolve().parent.parent / 'uppgifterma2.js'
IDS = ['2.140', '2.141', '2.142', '2.144', '2.146', '2.273', '2.305', '2.306', '2.307', '2.308', '2.309', '2.310',
       '2.311', '2.312', '2.313', '2.507', '2.12', '2.248', '2.361', '2.363']
# facit som hänvisade till en borttagen markering
FACIT = {'2.308': [('Den markerade punkten \\((0,5)\\) ligger på grafen', 'Grafen skär y-axeln i \\((0,5)\\)')]}
ETIKETT = re.compile(r'<text\b[^>]*>\s*(?:[TVABC]|\([^<]*\))\s*</text>')


def axeltal_2308():
    """2.308 hade bara talen −1 och 5 (nollställena) på x-axeln och inga tal på y-axeln. Rutnätet går från
    x = −3 till 7 (31,6 px per steg, y-axeln vid x = 138,8) och från y = −8 till 8 (15,4 px per steg, x-axeln vid 143)."""
    t = []
    for x in range(-3, 8):
        if x:
            t.append(f'<text x="{138.8 + 31.6 * x:.1f}" y="158" text-anchor="middle" font-size="11" fill="#2B2527" '
                     f'stroke="#fff" stroke-width="3" paint-order="stroke">{str(x).replace("-", "−")}</text>')
    for y in range(-8, 9, 2):
        if y:
            t.append(f'<text x="133" y="{143 - 15.4 * y + 4:.1f}" text-anchor="end" font-size="11" fill="#2B2527" '
                     f'stroke="#fff" stroke-width="3" paint-order="stroke">{str(y).replace("-", "−")}</text>')
    return ''.join(t)


def utan_prickar(sv, uid=None):
    ny = re.sub(r'<circle\b[^>]*/>', '', sv)
    ny = ETIKETT.sub('', ny)
    if uid == '2.308':
        n = len(re.findall(r'<text\b[^>]*>(?:−1|5)</text>', ny))
        assert n == 2, n
        ny = re.sub(r'<text\b[^>]*>(?:−1|5)</text>', '', ny).replace('</svg>', axeltal_2308() + '</svg>')
    return ny


def main():
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    B = {q['id']: q for q in bank}
    karta = {}
    for i in IDS:
        svgs = re.findall(r'<svg[\s\S]*?</svg>', B[i]['t'])
        assert len(svgs) == 1, i
        sv = svgs[0]
        ny = utan_prickar(sv, i)
        assert ny != sv and '<circle' not in ny, i
        karta[sv] = ny
    traff = {k: 0 for k in karta}

    def byt(m):
        seg = m.group().replace('\\"', '"')
        if seg in karta:
            traff[seg] += 1
            return karta[seg].replace('"', '\\"')
        return m.group()
    # bara inom de utvalda uppgifternas egna objekt (2.259 har samma figur men ska behålla prickarna)
    dec, pos, delar, sist = json.JSONDecoder(), src.index('[') + 1, [], 0
    while True:
        while src[pos] in ' \n\r\t,':
            pos += 1
        if src[pos] == ']':
            break
        obj, slut = dec.raw_decode(src, pos)
        if obj['id'] in IDS:
            del_ = re.sub(r'<svg[\s\S]*?</svg>', byt, src[pos:slut])
            for gl, ny in FACIT.get(obj['id'], []):
                g, n = json.dumps(gl, ensure_ascii=False)[1:-1], json.dumps(ny, ensure_ascii=False)[1:-1]
                assert g in del_, (obj['id'], gl)
                del_ = del_.replace(g, n)
            delar += [src[sist:pos], del_]
            sist = slut
        pos = slut
    ny_src = ''.join(delar) + src[sist:]
    assert all(traff.values()), [k[:80] for k, v in traff.items() if not v]
    efter = {q['id']: q for q in json.loads(ny_src[ny_src.index('['):ny_src.rindex(']') + 1])}
    andrade = sorted(i for i in B if B[i] != efter[i])
    assert set(andrade) == set(IDS), set(andrade) ^ set(IDS)
    for i in IDS:
        for k in ('rättSvar', 'ledtrad') + (() if i in FACIT else ('s',)):
            assert B[i].get(k) == efter[i].get(k), (i, k)
    print(len(andrade), 'uppgifter,', sum(traff.values()), 'figurer (t, spelIntro och delkort)')
    if '--skriv' in sys.argv:
        FIL.write_text(ny_src, encoding='utf-8', newline='')


if __name__ == '__main__':
    main()
