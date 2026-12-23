# -*- coding: utf-8 -*-
r"""Omgång 132: fler föremål än "En låda" och "Ett föremål" i fysiken.

45 av 129 friktionskort började med "En låda". Här byts lådan i kort utan figur mot något som har ungefär rätt massa:
en stol, en resväska, en cementsäck. Drygt femtio kort som började med "Ett föremål" får på samma sätt något eleven
kan se framför sig: en tegelsten, en livboj, en stekpanna. Talen är oförändrade. Lista: fler-foremal-fysik-2026-12-23.txt.

Kör:  python -X utf8 tools/fler-foremal-fysik-2026-12-23.py [--skriv]
"""
import importlib.util
import json
import sys
from pathlib import Path

MAPP = Path(__file__).parent
sys.path.insert(0, str(MAPP / 'sprak'))
spec = importlib.util.spec_from_file_location('konkreta', MAPP / 'konkreta-foremal-2026-12-23.py')
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)

def kor(fil, skriv):
    lista, kort = {}, None
    for rad in fil.read_text(encoding='utf-8').splitlines():
        if rad.startswith('# '):
            kort = lista.setdefault(rad[2:].strip(), {})
        elif rad.strip():
            uid, gammal, ny = rad.split(' | ')
            kort.setdefault(uid, []).append((gammal, ny))
    for kurs, kort in lista.items():
        k, saknas = K.Kortbyte(kurs), []
        for uid, par in kort.items():
            traff, q = set(), k.kopia(uid)
            q = K.byt(q, par, traff)
            hel = json.dumps(q, ensure_ascii=False).replace('\\"', '"').replace('\\\\', '\\').replace('\xa0', ' ')
            saknas += [(uid, a) for i, (a, b) in enumerate(par) if i not in traff and b.replace('\xa0', ' ') not in hel]
            k.byt(q)
        K.ledtradsfiler(kurs, kort)
        print(kurs, *k.spara(skriv and not saknas))
        if saknas:
            print('SAKNAS', *saknas, sep='\n  ')


if __name__ == '__main__':
    kor(Path(__file__).with_suffix('.txt'), K.SKRIV)
