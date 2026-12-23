# -*- coding: utf-8 -*-
"""Omgång 117: ledtrådar som frågar efter mellanresultatet i stället för att skriva ut det.

Ledtrådarna i främst Ma1 gav talfaktorn i grundpotensformen, förändringsfaktorn, överslagstalen eller till och
med svaret. De nya texterna står i ledtradar-utan-mellanresultat-2026-12-23.txt. De äldre ledtrådsfilerna, som
testerna jämför banken med, får samma text.

Kör:  python -X utf8 tools/ledtradar-utan-mellanresultat-2026-12-23.py [--skriv]
"""
import glob, os, re, sys
from pathlib import Path
HAR = Path(__file__).parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
NYA = {}
for rad in (HAR / 'ledtradar-utan-mellanresultat-2026-12-23.txt').read_text(encoding='utf-8').splitlines():
    if rad and not rad.startswith('#'):
        m = re.fullmatch(r'(\w+) ([\d.]+)([a-h]?) \| (.+)', rad)
        assert m, rad
        assert (m[2], m[3]) not in NYA.setdefault(m[1], {}), rad
        NYA[m[1]][m[2], m[3]] = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', m[4])


def kort(kurs):
    k = Kortbyte(kurs)
    for (uid, del_), text in NYA[kurs].items():
        q = k.kopia(uid)
        if del_:
            d = next(x for x in q['spelDelar'] if x['etikett'].rstrip(')') == del_)
            gammal = re.sub(r'^\s*<p>|</p>\s*$', '', d.get('ledtrad') or '')
            d['ledtrad'] = '<p>' + text + '</p>'
            if gammal and gammal != text:
                q['ledtrad'] = (q.get('ledtrad') or '').replace(gammal, text)
        else:
            delar = [x for x in q.get('spelDelar') or [] if x.get('ledtrad') == q.get('ledtrad')]
            q['ledtrad'] = '<p>' + text + '</p>'
            for x in delar:
                x['ledtrad'] = q['ledtrad']
        k.byt(q)
    k.spara(SKRIV)


def filer(kurs):
    for fil in sorted(glob.glob(str(HAR / f'ledtradar-{kurs}-*.txt'))):
        rader = open(fil, encoding='utf-8', newline='').read()
        nl = '\r\n' if '\r\n' in rader else '\n'
        uid, ut, n = None, [], 0
        for rad in rader.split(nl):
            if rad.startswith('## '):
                uid = rad[3:].strip()
            m = re.fullmatch(r'\?((?:,?[a-h])*) (.+)', rad.strip())
            if m and uid:
                for del_ in m[1].split(','):
                    ny = NYA[kurs].get((uid, del_))
                    if ny and m[2] != ny:
                        rad = f'?{m[1]} {ny}'
                        n += 1
            ut.append(rad)
        if n and SKRIV:
            open(fil, 'w', encoding='utf-8', newline='').write(nl.join(ut))
        if n:
            print(os.path.basename(fil), n, 'rader')


if __name__ == '__main__':
    for kurs in NYA:
        print(kurs, len(NYA[kurs]))
        kort(kurs)
        filer(kurs)
