#!/usr/bin/env python3
"""AI kapitel 0: facit för uppgifter utan deluppgifter.

- 17 uppgifter utan a), b) … hade ändå ett ensamt ”a)” i huvudfacit. Ramen runt den enda delen tas bort.
- 0.04: svarsraden citerade Kunskapsgymmets alternativtexter i stället för orden i pappersfrågan.
- 0.33, 0.34, 0.55, 0.56: parningsuppgifterna får bokstaven i rubriken, som 0.35–0.37, och hela meningar.
Idempotent. Kör: python3 tools/sprak/ai_kap0_facit_2026-12-25.py [--skriv]
"""
import json
import re
import sys

BANK = 'uppgifterai.js'
UTAN_DELAR = ['0.04', '0.33', '0.34', '0.35', '0.36', '0.37', '0.38', '0.39', '0.40', '0.41', '0.42', '0.43',
              '0.44', '0.55', '0.56', '0.65', '0.66']
RAM = re.compile(r'^<div class="facit-v2 facit-stegvis"><div class="facit-del"><span class="facit-mark">a\)</span>'
                 r'<div class="facit-arbete">(.*)</div></div></div>$', re.S)

SVAR_004 = ('<strong>Svar:</strong> ”Instruktionen för att ställa upp och räkna ut en multiplikation” och ”BFS, som '
            'söker en väg i en labyrint” och ”Ett recept med mått, ordning och tider”.',
            '<strong>Svar:</strong> Uppställd multiplikation, BFS i en labyrint och receptet.')

PAR = {
    '0.33': [('1. Stokastisk', '1. Stokastisk: C'), ('2. Episodisk', '2. Episodisk: D'),
             ('3. Dynamisk', '3. Dynamisk: A'), ('4. Delvis observerbar', '4. Delvis observerbar: B')],
    '0.34': [('1. Deterministisk', '1. Deterministisk: B'), ('2. Sekventiell', '2. Sekventiell: D'),
             ('3. Kontinuerlig', '3. Kontinuerlig: C'), ('4. Flera agenter', '4. Flera agenter: A')],
}
PAR_TEXT = {
    '0.55': [('1. Tillstånd', 'Den stad bilen befinner sig i', '1. Tillstånd: C',
              'Tillståndet är den stad bilen befinner sig i.'),
             ('2. Handling', 'Köra vägen till en grannstad', '2. Handling: B',
              'En handling är att köra vägen till en grannstad.'),
             ('3. Måltest', 'Är bilen i Göteborg?', '3. Måltest: D',
              'Måltestet frågar om bilen är i Göteborg.'),
             ('4. Vägkostnad', 'Den sammanlagda restiden längs vägen', '4. Vägkostnad: A',
              'Vägkostnaden är den sammanlagda restiden längs vägen.')],
    '0.56': [('1. Tillstånd', 'Hur brickorna ligger just nu', '1. Tillstånd: B',
              'Tillståndet är hur brickorna ligger just nu.'),
             ('2. Handling', 'Flytta en bricka in i den tomma rutan', '2. Handling: D',
              'En handling är att flytta en bricka in i den tomma rutan.'),
             ('3. Måltest', 'Står brickorna 1–8 i ordning?', '3. Måltest: A',
              'Måltestet frågar om brickorna 1–8 står i ordning.'),
             ('4. Vägkostnad', 'Antalet drag', '4. Vägkostnad: C',
              'Vägkostnaden är antalet drag.')],
}


def rub(r, t):
    return f'<p class="facit-rubrik">{r}</p><p>{t}</p>'


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    a, b = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[a:b])
    U = {u['id']: u for u in bank}
    for i in UTAN_DELAR:
        u = U[i]
        assert not re.search(r'(^|[\s>])a\) ', u['t']), i
        m = RAM.match(u['s'])
        if m:
            assert m.group(1).count('class="facit-del"') == 0, i
            u['s'] = m.group(1)
        assert 'facit-mark' not in u['s'], i
    u = U['0.04']
    u['s'] = u['s'].replace(*SVAR_004)
    assert SVAR_004[1] in u['s']
    for i, lista in PAR.items():  # huvudfacit och delkortets facit har samma steglista
        for o in [U[i]] + U[i]['spelDelar']:
            for gammal, ny in lista:
                o['s'] = o['s'].replace(f'<p class="facit-rubrik">{gammal}</p>', f'<p class="facit-rubrik">{ny}</p>')
                assert f'<p class="facit-rubrik">{ny}</p>' in o['s'], (i, ny)
    for i, lista in PAR_TEXT.items():
        for o in [U[i]] + U[i]['spelDelar']:
            for gr, gt, nr, nt in lista:
                o['s'] = o['s'].replace(rub(gr, gt), rub(nr, nt))
                assert rub(nr, nt) in o['s'], (i, nr)
    ut = src[:a] + json.dumps(bank, ensure_ascii=False, indent=2) + src[b:]
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)
    print(f'{len(UTAN_DELAR)} uppgifter. Ändrad: {ut != src}')


if __name__ == '__main__':
    main()
