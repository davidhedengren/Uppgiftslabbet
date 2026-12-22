r"""Facitspråk (kvalitetslyftet fas 5, 2026-12-22): "cirka" före tal och "vågrät/lodrät" i Fy1:s facit.

Bara fältet s ändras. "ungefär" som inte står direkt före ett tal är vanligt språk och får stå kvar. Matematiken skriver
"horisontell tangent" både i frågor och facit, och i Fy2 kommer indexen i B_h och B_v från orden, så där ändras de inte.

  python -X utf8 tools/cirka-vagrat-facit-2026-12-22.py [--skriv]
"""
import glob
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.dirname(HÄR)
BANKER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js']
VAGRAT = {'uppgifter.js'}
CIRKA = re.compile(r'\b([Uu])ngefär(?= (?:<strong>|\$|\\{1,2}\(\\{0,2}(?:mathrm\{)?)?[−+-]?\d)')


def byt(text, vagrat=True):
    text = CIRKA.sub(lambda m: 'Cirka' if m[1] == 'U' else 'cirka', text)
    if vagrat:
        text = re.sub(r'\b([Hh])orisontell(a|t)?\b', lambda m: ('V' if m[1] == 'H' else 'v') + 'ågrät' + (m[2] or ''), text)
        text = re.sub(r'\b([Vv])ertikal(a|t)?\b', lambda m: ('L' if m[1] == 'V' else 'l') + 'odrät' + (m[2] or ''), text)
    return text


def byt_bank(fil, src):
    antal = [0]

    def ett(m):
        ny = byt(m[2], fil in VAGRAT)
        antal[0] += ny != m[2]
        return m[1] + ny
    return re.sub(r'("s": ?")((?:[^"\\]|\\.)*)', ett, src), antal[0]


def main(skriv):
    for fil in BANKER:
        p = os.path.join(ROT, fil)
        rå = open(p, encoding='utf8', newline='').read()
        src, n = byt_bank(fil, rå)
        print(fil, 'ändrade facit:', n)
        if skriv and n:
            open(p, 'w', encoding='utf8', newline='').write(src)
    for p in glob.glob(os.path.join(HÄR, '*-rubriker-*-2026-12-21.txt')):
        namn = os.path.basename(p)
        rå = open(p, encoding='utf8', newline='').read()
        # Ledtrådarna (rader med ?) är inte facit.
        ny = ''.join(r if r.startswith('?') else byt(r, namn.startswith('fy1')) for r in rå.splitlines(True))
        if ny != rå:
            print(namn)
            if skriv:
                open(p, 'w', encoding='utf8', newline='').write(ny)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
