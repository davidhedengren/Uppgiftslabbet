"""Kvalitetslyftet omgång 213: figurer vars beskrivning bara sa "Graf", "Enhetscirkel" eller "tallinje" får en som bär innehåll.

En elev som använder skärmläsare fick inte veta vad figuren visar. Beskrivningen återger nu axlar, markerade
punkter, mått och kurvans gång, men aldrig det som eleven ska räkna ut. Raderna står i
figurbeskrivningar-2-2026-12-24.txt (kurs, kort, figurens nyckel | text) med samma nyckel som i
figurbeskrivningar-2026-12-22.py. Bilden själv ändras inte.

    python -X utf8 tools/figurbeskrivningar-2-2026-12-24.py [--skriv]
"""
import importlib.util
import os
import re
import sys

HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('figurbeskrivningar', os.path.join(HÄR, 'figurbeskrivningar-2026-12-22.py'))
fb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fb)


def las():
    ut = {}
    with open(os.path.join(HÄR, 'figurbeskrivningar-2-2026-12-24.txt'), encoding='utf-8') as f:
        for rad in f.read().splitlines():
            huvud, text = rad.split(' | ', 1)
            kurs, uid, n = huvud.split(' ')
            assert '"' not in text and '<' not in text, rad
            ut.setdefault(kurs, {}).setdefault(uid, {})[n] = text
    return ut


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in las().items():
        k = fb.Strangbyte(kurs)
        alla = {n: t for v in kort.values() for n, t in v.items()}
        brukt = set()
        monster = re.compile('<svg')
        for uid in k.Q:
            if not monster.search(repr(k.Q[uid])):
                continue
            ny = fb.ga(k.kopia(uid), alla, brukt)
            if ny != k.Q[uid]:
                k.byt(ny)
        assert not set(alla) - brukt, (kurs, set(alla) - brukt)
        print(kurs, len(alla), 'figurer:', end=' ')
        k.spara(skriv)
