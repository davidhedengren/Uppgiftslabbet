r"""Kvalitetslyftet omgång 232: delkortets ledtråd frågar efter nästa steg, inte efter det frågan redan ger.

"Perioden är 0,567 s. Vilken frekvens får svängningen?" hade ledtråden "Vilken period har svängningen?". Listan har
`id del | ny ledtråd` per kurs. Med --kallor byts samma ledtråd också i de listor som den kom från.

    python -X utf8 tools/ledtrad-efter-givet-varde-2026-12-24.py [--skriv] [--kallor]
"""
import glob
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

LISTA = os.path.join(HAR, 'ledtrad-efter-givet-varde-2026-12-24.txt')


def rader():
    ut, kurs = {}, None
    for rad in open(LISTA, encoding='utf-8').read().split('\n'):
        if rad.startswith('# '):
            kurs = rad[2:].strip()
        elif rad.strip():
            nyckel, ny = rad.split(' | ')
            ut.setdefault(kurs, {})[tuple((nyckel + ' ').split(' ')[:2])] = f'<p>{ny.strip()}</p>'
    return ut


def byt_i_kallor(kurs, byten):
    for fil in glob.glob(os.path.join(HAR, f'{kurs}-rubriker-*.txt')) + glob.glob(os.path.join(HAR, f'ledtradar-{kurs}-*.txt')):
        text = open(fil, encoding='utf-8', newline='').read()
        block = re.split(r'(?m)^(?=## )', text)
        for i, b in enumerate(block):
            uid = b[3:].split('\n')[0].strip()
            for (id_, e), (gammal, ny) in byten.items():
                if id_ == uid:
                    block[i] = re.sub(r'(?m)^(\?%s ?)%s(?=\r?$)' % (e, re.escape(gammal)), lambda m: m[1] + ny, block[i])
        nytt = ''.join(block)
        if nytt != text:
            open(fil, 'w', encoding='utf-8', newline='').write(nytt)
            print('källa', os.path.basename(fil))


if __name__ == '__main__':
    for kurs, lista in rader().items():
        k, byten = Kortbyte(kurs), {}
        for (id_, e), ny in lista.items():
            q = k.kopia(id_)
            mal = next(d for d in q['spelDelar'] if d['etikett'] == e) if e else q
            if mal['ledtrad'] != ny:
                byten[id_, e] = re.sub('</?p>', '', mal['ledtrad']), ny[3:-4]
                mal['ledtrad'] = ny
            k.byt(q)
        if '--kallor' in sys.argv:
            byt_i_kallor(kurs, byten)
        k.spara('--skriv' in sys.argv)
