r"""Kvalitetslyftet omgång 292: textfrågor i Ma1 får ett svar som säger vad talet är, "Överslaget ger 600.", inte bara "600".

Raderna finns i svaret-sager-vad-talet-ar-2-2026-12-25.txt. rättSvar och rättningen ändras inte.

    python -X utf8 tools/svaret-sager-vad-talet-ar-2-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SVAR = re.compile(r'(<p class="facit-svar"><strong>Svar:</strong> )(.*?)(</p>)', re.S)

if __name__ == '__main__':
    skriv, kurser = '--skriv' in sys.argv, {}
    for rad in open(os.path.join(HAR, 'svaret-sager-vad-talet-ar-2-2026-12-25.txt'), encoding='utf-8'):
        if rad.strip() and not rad.startswith('#'):
            nyckel, svar = rad.rstrip('\r\n').split(' | ')
            kurs, id_, del_ = re.fullmatch(r'(\w+) ([\d.]+)([a-z]?)', nyckel).groups()
            kurser.setdefault(kurs, []).append((id_, del_, svar))
    for kurs, rader in kurser.items():
        k = Kortbyte(kurs)
        for id_, del_, svar in rader:
            q = k.kopia(id_)
            nr = 'abcdef'.index(del_ or 'a')
            traffar = list(SVAR.finditer(q['s']))
            assert len(traffar) > nr and (del_ or len(traffar) == 1), (kurs, id_, len(traffar))
            m = traffar[nr]
            q['s'] = q['s'][:m.start(2)] + svar + q['s'][m.end(2):]
            for d in q.get('spelDelar') or []:
                if del_ and d['etikett'] == del_:
                    d['s'] = SVAR.sub(lambda m: m[1] + svar + m[3], d['s'])
            if q != k.Q[id_]:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
