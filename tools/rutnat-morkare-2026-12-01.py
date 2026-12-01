"""Mörkare rutnät i Ma2 och Fy1 (felrapport Uppgiftslabbet 2026-12-01 08:48, Ma2 2.06, Carolin Brink).

Läraren: ”Gör gärna rutnätet med tjockare linjer. De syns inte när man kopierar.” 2.06 och elva grafer från samma
generator rättades samma dag (tools/felrapporter-ul-2026-12-01-0848.py). Här görs samma sak i alla figurer i
uppgifterma2.js och uppgifter.js (användarbeslut 2026-12-01: ”ja”).

Regel per SVG: ett ljust streck (alla färgkanaler ≥ 0xD0) räknas som rutnät när samma färg förekommer minst 8 gånger
som <line> eller som en rak <path> med ett enda segment (M…V/H/L). Rutnätet får färgen #A29EA8 och bredden 1,2.
Finns två eller fler rutnätsfärger i samma figur får den ljusaste (stödlinjerna) #BDB9C2 med bredden 1, så att
skillnaden mellan stödlinjer och huvudlinjer finns kvar. Bredare streck behåller sin bredd. Inget annat ändras.

  python tools/rutnat-morkare-2026-12-01.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
FILER = ['uppgifterma2.js', 'uppgifter.js']
HUVUD, STOD = '#A29EA8', '#BDB9C2'
ELEM = re.compile(r'<(line|path)\b[^>]*>')
RAK = re.compile(r'^\s*M\s*-?[\d.]+[ ,]+-?[\d.]+\s*([VH]\s*-?[\d.]+|L\s*-?[\d.]+[ ,]+-?[\d.]+)\s*$')


def farg(el):
    m = re.search(r'\bstroke="(#[0-9A-Fa-f]{3}|#[0-9A-Fa-f]{6})"', el)
    if not m:
        return None
    c = m.group(1).upper()
    if len(c) == 4:
        c = '#' + ''.join(x * 2 for x in c[1:])
    return c


def ljushet(c):
    return min(int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16))


def ar_streck(el):
    if el.startswith('<line'):
        return True
    d = re.search(r'\bd="([^"]*)"', el)
    return bool(d and RAK.match(d.group(1)))


def ny_bredd(el, minst):
    m = re.search(r'\bstroke-width="([\d.]+)"', el)
    if m:
        if float(m.group(1)) >= minst:
            return el
        return el[:m.start()] + f'stroke-width="{minst:g}"' + el[m.end():]
    return re.sub(r'\s*/?>$', lambda e: f' stroke-width="{minst:g}"' + e.group().strip(), el, count=1)


def fixa_svg(sv):
    el = [m.group() for m in ELEM.finditer(sv)]
    antal = {}
    for e in el:
        c = farg(e)
        if c and ljushet(c) >= 0xD0 and ar_streck(e):
            antal[c] = antal.get(c, 0) + 1
    rut = sorted([c for c, n in antal.items() if n >= 8], key=lambda c: -ljushet(c))
    if not rut:
        return sv, 0
    karta = {c: (STOD, 1.0) if len(rut) > 1 and i == 0 else (HUVUD, 1.2) for i, c in enumerate(rut)}

    def byt(m):
        e = m.group()
        c = farg(e)
        if c not in karta or not ar_streck(e):
            return e
        ny_f, b = karta[c]
        e = re.sub(r'\bstroke="#[0-9A-Fa-f]{3,6}"', f'stroke="{ny_f}"', e, count=1)
        e = re.sub(r'\s*stroke-opacity="[\d.]+"', '', e)
        return ny_bredd(e, b)
    return ELEM.sub(byt, sv), len(rut)


def fixa(v, stat):
    if isinstance(v, str):
        if '<svg' not in v:
            return v

        def f(m):
            ny, n = fixa_svg(m.group())
            if n:
                stat['svg'] += 1
            return ny
        return re.sub(r'<svg[\s\S]*?</svg>', f, v)
    if isinstance(v, list):
        return [fixa(x, stat) for x in v]
    if isinstance(v, dict):
        return {k: fixa(x, stat) for k, x in v.items()}
    return v


ATTR = re.compile(r'\s*(stroke="#[0-9A-Fa-f]{3,6}"|stroke-width="[\d.]+"|stroke-opacity="[\d.]+")')


def rensa(v):
    if isinstance(v, str):
        return ATTR.sub('', v)
    if isinstance(v, list):
        return [rensa(x) for x in v]
    if isinstance(v, dict):
        return {k: rensa(x) for k, x in v.items()}
    return v


def dumpare(src, start, slut, obj):
    gammal = src[start:slut]
    for f in (lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')),
              lambda o: json.dumps(o, ensure_ascii=False),
              lambda o: json.dumps(o, ensure_ascii=False, indent=2)):
        if f(obj) == gammal:
            return f
    radstart = src.rfind('\n', 0, start) + 1
    indrag = src[radstart:start]
    assert indrag.strip() == ''
    f = lambda o: json.dumps(o, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag)  # noqa: E731
    assert f(obj) == gammal, 'okänt format'
    return f


def las(text):
    return json.loads(text[text.index('['):text.rindex(']') + 1])


def main():
    for fil in FILER:
        p = ROT / fil
        src = p.read_text(encoding='utf-8')
        stat = {'svg': 0}

        def byt(m):
            seg = m.group().replace('\\"', '"')
            ny, n = fixa_svg(seg)
            if n:
                stat['svg'] += 1
            return ny.replace('"', '\\"')
        # SVG står inuti JSON-strängar där citattecknen är escapade
        ny_src = re.sub(r'<svg[\s\S]*?</svg>', byt, src)
        fore, efter = las(src), las(ny_src)
        assert [q['id'] for q in fore] == [q['id'] for q in efter]
        andrade = [x['id'] for x, y in zip(fore, efter) if x != y]
        for x, y in zip(fore, efter):
            assert rensa(x) == rensa(y), x['id']  # bara streckfärg och streckbredd har ändrats
        print(fil, len(andrade), 'uppgifter,', stat['svg'], 'figurer')
        if '--skriv' in sys.argv:
            p.write_text(ny_src, encoding='utf-8', newline='')


if __name__ == '__main__':
    main()
