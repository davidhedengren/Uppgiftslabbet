r"""Kvalitetslyftet omgång 258: facit säger vad som gäller i stället för att hänvisa till frågan.

"Volymerna får adderas enligt uppgiftens modell" och "Använd den uppskattningsregel som frågan anger" är omskrivna så
att meningen säger själva regeln. Raderna finns i listan med samma namn.

    python -X utf8 tools/facit-utan-enligt-uppgiften-2026-12-24.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

if __name__ == '__main__':
    rader = {}
    with open(__file__[:-3] + '.txt', encoding='utf-8') as f:
        for rad in f:
            if rad.strip() and not rad.startswith('#'):
                var, gammalt, nytt = rad.rstrip('\n').split(' | ')
                kurs, id_ = var.split()
                rader.setdefault(kurs, {}).setdefault(id_, []).append((gammalt, nytt))
    for kurs, kort in rader.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ersatt(q, par)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
