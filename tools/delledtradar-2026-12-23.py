"""Omgång 51– (2026-12-23): egna ledtrådar till delar som bara hade kortets gemensamma ledtråd.

I Kunskapsgymmet visas en del för sig. Utan egen ledtråd fick eleven kortets, som kunde fråga om "c och d".
Texterna står i tools/delledtradar-<kurs>-<nr>-2026-12-23.txt:  ## kort, sedan  a: ledtråd  eller  a,b: ledtråd.

Bara delar utan egen ledtråd, eller med samma text som i filen, får ändras.  --skriv sparar.
"""
import glob, os, re, sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def läs(fil):
    ut, uid = {}, None
    for rad in open(fil, encoding='utf-8'):
        rad = rad.rstrip('\n')
        if rad.startswith('## '):
            uid = rad[3:].strip()
            assert uid not in ut, uid
            ut[uid] = {}
        elif rad:
            es, txt = rad.split(': ', 1)
            for e in es.split(','):
                assert e not in ut[uid], uid + e
                ut[uid][e] = txt
    return ut


def main():
    skriv = '--skriv' in sys.argv
    for kurs in ('mato2', 'matf1'):
        filer = sorted(glob.glob(os.path.join(HÄR, f'delledtradar-{kurs}-*-2026-12-23.txt')))
        if not filer:
            continue
        k, n, fel = Kortbyte(kurs), 0, 0
        for fil in filer:
            for uid, rader in läs(fil).items():
                q = k.kopia(uid)
                delar = {str(d['etikett']).rstrip(')'): d for d in q['spelDelar']}
                if set(rader) != {e for e, d in delar.items() if not d.get('ledtrad') or e in rader}:
                    print('DELAR', uid, sorted(delar), sorted(rader)); fel += 1
                    continue
                for e, txt in rader.items():
                    html = f'<p>{txt}</p>'
                    if delar[e].get('ledtrad') not in (None, '', html):
                        print('HAR REDAN', uid, e, delar[e]['ledtrad'][:80])
                        continue
                    if delar[e].get('ledtrad') != html:
                        delar[e]['ledtrad'] = html; n += 1
                if q != k.kopia(uid):
                    k.byt(q)
        print(kurs, n, 'ledtrådar')
        if not fel:
            k.spara(skriv)


main()
