r"""Kvalitetslyftet omgång 266: ledtråden frågar "hur många gånger så stor" när faktorn inte är ett heltal.

Frågor och facit har skrivits så sedan omgång 214 och 221, eftersom "1,14 gånger större" kan läsas på två sätt.
Ledtrådarna hade kvar det gamla. Två ledtrådar var dessutom fel: Fy1 8.987 frågade hur många gånger större ett fält är
som har minskat, och Ma1 0.974 jämförde bredden i meter med talet 16. Listorna med ledtrådar ändras samtidigt.

    python -X utf8 tools/ledtradar-ganger-sa-stor-2026-12-24.py [--skriv]
"""
import glob
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    rader = {}
    with open(__file__[:-3] + '.txt', encoding='utf-8') as f:
        for rad in f:
            var, gammalt, nytt = rad.rstrip('\n').split(' | ')
            kurs, id_ = var.split()
            rader.setdefault(kurs, {}).setdefault(id_, []).append((gammalt, nytt))
    for kurs, kort in rader.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            for gammalt, nytt in par:
                traff = 0
                for falt in [q, *q.get('spelDelar', [])]:
                    led = falt.get('ledtrad') or ''
                    traff += gammalt in led or nytt in led
                    if gammalt in led:
                        falt['ledtrad'] = led.replace(gammalt, nytt)
                if not traff:
                    raise SystemExit(f'{kurs} {id_}: saknas: {gammalt}')
            k.byt(q)
        k.spara(skriv)
    # listorna med ledtrådar: block "## id" och rader som börjar med id eller 'id'
    listor = [n for m in ('ledtrad*', 'delledtradar-*.txt', 'fy[12]-rubriker-*.txt') for n in glob.glob(os.path.join(HAR, m))]
    for namn in sorted(listor):
        if 'ganger-sa-stor' in namn or namn.endswith('.js'):
            continue
        with open(namn, encoding='utf-8', newline='') as f:
            text = f.read()
        ny, kursinamn = text, re.search(r'(?:^|-)(fy1|fy2|ma1|matf1|mato1|mato2)-', os.path.basename(namn))
        for kurs, kort in rader.items():
            if kursinamn and kursinamn[1] != kurs:
                continue
            for id_, par in kort.items():
                for gammalt, nytt in par:
                    if gammalt not in ny:
                        continue
                    if re.search(r'(?m)^## ', ny):
                        ny = re.sub(rf'(?ms)^## {re.escape(id_)}\b.*?(?=^## |\Z)', lambda m: m[0].replace(gammalt, nytt), ny)
                    else:
                        ny = re.sub(rf"(?m)^[ {{]*(?:{kurs} )?'?{re.escape(id_)}[a-z]?\b[^\r\n]*", lambda m: m[0].replace(gammalt, nytt), ny)
        if ny != text:
            print('  lista:', os.path.basename(namn))
            if skriv:
                with open(namn, 'w', encoding='utf-8', newline='') as f:
                    f.write(ny)
