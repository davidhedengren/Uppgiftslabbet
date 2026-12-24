r"""Omgång 185: även exakta svar säger vad som är uträknat.

Vektorer ("\(\vec u-\vec v=(5,\ -2)\)"), punkter, vinklar, argument, perioder, areor, volymer och exakta
sinus- och cosinusvärden. Värdena är oförändrade.

Kör:  python -X utf8 tools/svar-namnger-exakta-2026-12-24.py [--skriv]
"""
import re, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROT / 'tools' / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
SKILDA = ('4.483', '2.104', '5.18')   # två storheter i samma svar respektive rättat kommatecken i en punkt
SVAR = re.compile(r'(<p class="facit-svar"><strong>Svar:</strong> )([\s\S]*?)(</p>)')


def ren(s):
    return re.sub(r'\\[(),]|[\s\u00a0.{}]', '', re.sub(r'^Cirka ', '', s).replace('−', '-'))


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
            assert uid in SKILDA or ren(svar[nr][1]).lower() in ren(ny).lower(), (kurs, uid, svar[nr][1], ny)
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
