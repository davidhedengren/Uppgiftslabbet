r"""Skriv "totalt" i stället för "sammanlagt" i de sex bankerna (kvalitetslyftet fas 5, 2026-12-22).

typ, familj och svarEtiketter ändras inte, eftersom de används för gruppering. Kraft och fält som är vektorsummor
heter "resulterande". Uppgiftstexterna i tools/fy1-rubriker-*.txt och tools/ledtradar-*.txt ändras på samma sätt, så att
skripten inte skriver tillbaka det gamla ordet.

  python -X utf8 tools/totalt-2026-12-22.py [--skriv]
"""
import glob
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.dirname(HÄR)
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import objektspann  # noqa: E402

BANKER = ['uppgifter.js', 'uppgifter2.js', 'uppgifterma1.js', 'uppgiftermatf1.js', 'uppgiftermato1.js', 'uppgiftermato2.js']
FALT = re.compile(r'"(typ|familj\w*|svarEtiketter|omr|niva|källa)": ?("(?:[^"\\]|\\.)*"|\[[^\]]*\])')
RESULTERANDE = {'uppgifter.js': {'5.91', '5.113', '5.132', '6.29', '4.951', '5.607'}}
SÄRSKILT = [('sammanlagda fältet', 'resulterande fältet'), ('2 och 3, sammanlagt med 24', '2 och 3, alltså med 24'),
           ('och vilket på ”sammanlagd”?', 'och vilket ger summan?')]
ORD = [('ammanlagda', 'otala'), ('ammanlagt', 'otalt'), ('ammanlagd', 'otal')]


def byt(text, resulterande=False):
    if resulterande:
        text = re.sub(r'([Ss])ammanlagda? kraft', lambda m: ('R' if m[1] == 'S' else 'r') + 'esulterande kraft', text)
    for a, b in SÄRSKILT:
        text = text.replace(a, b)
    for a, b in ORD:
        text = text.replace('S' + a, 'T' + b).replace('s' + a, 't' + b)
    return text


def byt_bank(fil, src):
    n = 0
    for uid, (a, b) in sorted(objektspann(src).items(), key=lambda x: -x[1][0]):
        obj, ut, i = src[a:b], '', 0
        if 'ammanlag' not in obj:
            continue
        for m in FALT.finditer(obj):
            ut += byt(obj[i:m.start()], uid in RESULTERANDE.get(fil, ())) + m[0]
            i = m.end()
        ut += byt(obj[i:], uid in RESULTERANDE.get(fil, ()))
        n += ut != obj
        src = src[:a] + ut + src[b:]
    return src, n


def byt_txt(fil, text):
    """Rubrik- och ledtrådsfilerna: samma undantag, uppgift för uppgift."""
    bank = 'uppgifter.js' if 'fy1' in os.path.basename(fil) else ''
    return ''.join(byt(d, (re.match(r'## (\S+)', d) or [0, ''])[1] in RESULTERANDE.get(bank, ()))
                   for d in re.split(r'(?m)^(?=## )', text))


def main(skriv):
    for fil in BANKER:
        p = os.path.join(ROT, fil)
        rå = open(p, encoding='utf8', newline='').read()
        src, n = byt_bank(fil, rå)
        print(fil, 'ändrade kort:', n)
        if skriv and n:
            open(p, 'w', encoding='utf8', newline='').write(src)
    txt = glob.glob(os.path.join(HÄR, '*-rubriker-*.txt')) + glob.glob(os.path.join(HÄR, 'ledtradar-*.txt'))
    for p in txt + [os.path.join(HÄR, f) for f in ('fy1-svar-kap9-2026-12-18.txt',)]:
        rå = open(p, encoding='utf8', newline='').read()
        ny = byt_txt(p, rå)
        if ny != rå:
            print(os.path.basename(p))
            if skriv:
                open(p, 'w', encoding='utf8', newline='').write(ny)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
