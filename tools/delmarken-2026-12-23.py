"""Kvalitetslyftet omgång 54: uträkningen till a) står under märket a), inte ovanför det.

    python -X utf8 tools/delmarken-2026-12-23.py [--skriv]

I cirka 95 facit stod alla steg till a) före märket a), och under a) stod bara svaret. Stegen flyttas in om de finns i a-delens eget facit.
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FORM = re.compile(r'^(<div class="facit-v2[^"]*">)(<ol class="facit-steglista" role="list">.*?</ol>)(<div class="facit-del"><span class="facit-mark">a\)</span><div class="facit-arbete">)(<p class="facit-svar">)', re.S)


def main(skriv):
    for kurs in ('fy2', 'matf1', 'mato1', 'mato2', 'fy1', 'ma1'):
        k = Kortbyte(kurs)
        ids, kvar = [], []
        for uid, q in list(k.Q.items()):
            m = FORM.match(q.get('s') or '')
            if not m:
                continue
            steg = re.findall(r'<li>.*?</li>', m[2], re.S)
            a = next((d for d in q.get('spelDelar') or [] if str(d.get('etikett')).startswith('a')), None)
            if m[2].count('<ol') != 1 or (a and any(s not in a['s'] for s in steg)):
                kvar.append(uid)
                continue
            q = k.kopia(uid)
            q['s'] = m[1] + m[3] + m[2] + m[4] + q['s'][m.end():]
            k.byt(q)
            ids.append(uid)
        print(kurs, len(ids), 'flyttade, kvar:', kvar)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
