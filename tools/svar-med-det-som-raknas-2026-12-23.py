r"""Omgång 151: svarsraden på en antalsfråga säger vad som räknas.

Frågan "Hur många skruvar tillverkas?" besvarades med bara "96". Nu står "96 skruvar", som eleven själv ska skriva.
Några frågor som också ber om en förklaring får en hel mening som svar. Alla värden är oförändrade.

Kör:  python -X utf8 tools/svar-med-det-som-raknas-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROT / 'tools' / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
SVAR = re.compile(r'(<p class="facit-svar"><strong>Svar:</strong> )([\s\S]*?)(</p>)')


def main():
    kurs, listor = None, {}
    for rad in Path(__file__).with_suffix('.txt').read_text(encoding='utf-8').splitlines():
        if rad.startswith('# '):
            kurs = rad[2:].strip()
        elif rad.strip():
            uid, ny = rad.split(' | ', 1)
            listor.setdefault(kurs, {})[uid] = re.sub(r'(?<=\d) (?=\d{3})', '\u00a0', ny)
    for kurs, lista in listor.items():
        k = Kortbyte(kurs)
        for uid, ny in lista.items():
            q = k.kopia(uid)
            svar = SVAR.findall(q['s'])
            assert len(svar) == 1, (kurs, uid, svar)
            tal = re.sub(r'\\[(),]|[\s\u00a0.{}]', '', svar[0][1])
            assert tal in re.sub(r'\\[(),]|[\s\u00a0.{}]', '', ny), (kurs, uid, svar[0][1], ny)
            if svar[0][1] != ny:
                q['s'] = SVAR.sub(lambda m: m[1] + ny + m[3], q['s'])
                k.byt(q)
        print(kurs, *k.spara(SKRIV), sep='\n')


if __name__ == '__main__':
    main()
