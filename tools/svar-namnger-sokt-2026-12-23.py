r"""Omgång 152: svarsraden namnger det sökta värdet.

Frågan "Vid vilket \(x\)-värde ..." besvarades med bara "4" på en del kort och med "\(x=4\)" på andra. Nu står
bokstaven från frågan med. Frågor om en lutning får "Lutningen är 4." Avrundade värden får ungefärstecken.
Alla värden är oförändrade. Rader som "2.1610a" gäller delfrågan a och ändras både i delkortet och i hela facit.

Kör:  python -X utf8 tools/svar-namnger-sokt-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROT / 'tools' / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
SVAR = re.compile(r'(<p class="facit-svar"><strong>Svar:</strong> )([\s\S]*?)(</p>)')


def ren(s):
    return re.sub(r'\\[(),]|[\s\u00a0.{}]', '', s)


def main():
    kurs, listor = None, {}
    for rad in Path(__file__).with_suffix('.txt').read_text(encoding='utf-8').splitlines():
        if rad.startswith('# '):
            kurs = rad[2:].strip()
        elif rad.strip():
            uid, ny = rad.split(' | ', 1)
            listor.setdefault(kurs, []).append((uid, ny))
    for kurs, lista in listor.items():
        k = Kortbyte(kurs)
        for uid, ny in lista:
            kort, del_ = re.fullmatch(r'([\d.]+)([a-z]?)', uid).groups()
            q = k.kopia(kort)
            nr = ord(del_) - ord('a') if del_ else 0
            svar = SVAR.findall(q['s'])
            assert del_ or len(svar) == 1, (kurs, uid, svar)
            assert ren(svar[nr][1]) in ren(ny), (kurs, uid, svar[nr][1], ny)
            if svar[nr][1] == ny:
                continue
            raknare = iter(range(99))
            q['s'] = SVAR.sub(lambda m: m[1] + ny + m[3] if next(raknare) == nr else m[0], q['s'])
            if del_:
                d = next(d for d in q['spelDelar'] if d['etikett'].startswith(del_))
                d['s'] = SVAR.sub(lambda m: m[1] + ny + m[3], d['s'])
            k.byt(q)
        print(kurs, *k.spara(SKRIV), sep='\n')


if __name__ == '__main__':
    main()
