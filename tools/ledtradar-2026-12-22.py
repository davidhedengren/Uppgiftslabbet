r"""Ledtrådar som bara var en formel är ersatta med en fråga (kvalitetslyftet fas 5, 2026-12-22).

Texten står i tools/ledtradar-<kurs>-2026-12-22.txt:

  ## 3.369     kortet
  ? / ?a       ny ledtråd för hela kortet / för delkort a
  ?,a          samma ledtråd för båda

Bara ledtrådar utan ord får bytas, så att ingen handskriven ledtråd försvinner av misstag. Filer som heter
ledtradar-<kurs>-formel-… får också byta ledtrådar som inte frågar något. ledtradar-<kurs>-fel-… rättar ledtrådar
som hörde till en annan uppgift eller hade kvar gamla tal, och får byta allt.

  python -X utf8 tools/ledtradar-2026-12-22.py [--skriv]
"""
import glob
import json
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte, objektspann  # noqa: E402


def bara_formel(h):
    """Ledtråden har inget ord utanför formlerna."""
    h = re.sub(r'\\\(.*?\\\)', '', re.sub(r'<[^>]+>', ' ', h), flags=re.S)
    return not re.search('[a-zåäö]{3,}', h, re.I)


def fragar_inget(h):
    return '?' not in h


def tex(t):
    """0,45 blir 0{,}45 i formler."""
    return re.sub(r'\\\(.*?\\\)', lambda m: re.sub(r'(?<=\d),(?=\d)', '{,}', m[0]), t)


def las(fil):
    kort, uid = {}, None
    for rad in open(fil, encoding='utf-8').read().split('\n'):
        rad = rad.strip()
        if rad.startswith('## '):
            uid = rad[3:]
            assert uid not in kort, uid
            kort[uid] = {}
        elif rad:
            m = re.fullmatch(r'\?((?:,?[a-h])*) (.+)', rad)
            assert m, (uid, rad)
            for del_ in m[1].split(','):
                assert del_ not in kort[uid], (uid, rad)
                kort[uid][del_] = '<p>' + tex(m[2]) + '</p>'
    return kort


def lagg_till(kurs, led):
    """Tomma ledtrådsfält i de delkort som hittills visat kortets ledtråd. De fylls sedan som vanligt."""
    k = Strangbyte(kurs)
    saknas = {uid: [m for m in d if m and 'ledtrad' not in next(x for x in k.Q[uid]['spelDelar'] if x['etikett'] == m)]
              for uid, d in led.items()}
    src, spann, n = k.src, objektspann(k.src), 0
    for uid in sorted((u for u in saknas if saknas[u]), key=lambda u: -spann[u][0]):
        a, b = spann[uid]
        txt = src[a:b]
        for m in saknas[uid]:
            traff = re.compile(r'"etikett"(:\s*)"%s"' % m).search(txt, txt.index('"spelDelar"'))
            txt = txt[:traff.start()] + '"ledtrad"' + traff[1] + '"", ' + txt[traff.start():]
            n += 1
        json.loads(txt)
        src = src[:a] + txt + src[b:]
    if n:
        with open(k.fil, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src.replace('\n', '\r\n') if k.crlf else src)
        print(kurs, 'nya fält:', n)


def main():
    for fil in sorted(glob.glob(os.path.join(HÄR, 'ledtradar-*-2026-12-22.txt'))):
        kurs, n = re.search(r'ledtradar-(\w+)-', fil)[1], 0
        if '--skriv' in sys.argv:
            lagg_till(kurs, las(fil))
        k = Strangbyte(kurs)
        for uid, led in las(fil).items():
            q = k.kopia(uid)
            for m, ny in led.items():
                d = next(d for d in q['spelDelar'] if d['etikett'] == m) if m else q
                if d['ledtrad'] != ny and '?' in d['ledtrad'] and '-fel-' not in fil:
                    continue  # en senare omgång har gjort om kortet och skrivit en ny fråga
                assert d['ledtrad'] == ny or bara_formel(d['ledtrad']) or '-fel-' in fil or '-formel-' in fil and fragar_inget(re.sub(r'<[^>]+>', '', d['ledtrad'])), (uid, m, d['ledtrad'])
                n += d['ledtrad'] != ny
                d['ledtrad'] = ny
            k.byt(q)
        print(os.path.basename(fil), 'nya ledtrådar:', n)
        k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
