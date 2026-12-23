# Omgång 76 och 77: rätt alternativ får en egen kommentar, eftersom appen alltid visar den.
# Texterna står i tools/kommentar-ratt-<kurs>-2026-12-23.txt: "id|text" eller "id/del|text".
import sys
from pathlib import Path
HAR = Path(__file__).parent
sys.path.insert(0, str(HAR / 'sprak'))
from kortbyte import Kortbyte


def main(skriv):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for rad in (HAR / f'kommentar-ratt-{kurs}-2026-12-23.txt').read_text(encoding='utf8').splitlines():
            nyckel, text = rad.split('|', 1)
            uid, _, delar = nyckel.partition('/')
            q = k.kopia(uid)
            o = next(d for d in q['spelDelar'] if d['etikett'].strip(')') == delar.strip(')')) if delar else q
            # Samma alternativ kan stå både på kortet och på en ensam del.
            for x in [o] + ([] if delar else [d for d in q.get('spelDelar') or [] if d.get('alternativ')]):
                ratt = [a for a in x['alternativ'] if a.get('ratt')]
                if len(ratt) == 1 and not ratt[0].get('kommentar'):
                    ratt[0]['kommentar'] = text
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
