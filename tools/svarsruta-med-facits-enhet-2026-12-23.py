# -*- coding: utf-8 -*-
r"""Omgång 124: svarsrutan visar samma enhet som facit.

I Kunskapsgymmet står enheten vid svarsrutan. På 48 frågor i fysik stod grundenheten (Pa, N, Sv …), medan facit
svarade i kPa, kN eller mSv. Nu är enheten vid rutan densamma som i facit. rättSvar och toleransen är omräknade med
samma faktor, så kravet på svaret är oförändrat.

Kör:  python -X utf8 tools/svarsruta-med-facits-enhet-2026-12-23.py [--skriv]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
FAKTOR = {'k': 1e3, 'M': 1e6, 'c': 1e-2, 'm': 1e-3, 'µ': 1e-6}
ENHET = {  # id (och del): ny enhet
    'fy1': {'9.341c': 'kBq', '9.351': 'km', '9.377': 'mSv', '9.378b': 'mSv', '9.379': 'µSv', '9.386b': 'mSv', '9.387': 'mSv',
            '6.436a': 'kPa', '6.436b': 'kPa', '6.437a': 'kPa', '6.442a': 'kPa', '6.442c': 'kPa', '6.444a': 'kPa', '6.444b': 'kPa',
            '6.444c': 'kPa', '6.445a': 'kPa', '6.452': 'kN', '6.454a': 'kPa', '6.457a': 'kPa', '6.458a': 'kPa', '6.458b': 'kPa',
            '6.464a': 'kPa', '6.464b': 'kPa', '6.470a': 'kN', '6.476a': 'kN', '6.476b': 'kN', '4.1155': 'kN', '4.1369': 'kN',
            '2.384': 'km', '8.930': 'kΩ', '5.863': 'kJ'},
    'fy2': {'3.348': 'mm', '1.102a': 'kN', '1.102b': 'kN', '1.102c': 'kN', '1.106a': 'kN', '1.108b': 'kN', '1.108c': 'kN',
            '1.110c': 'kN', '5.338c': 'km', '2.426': 'mm', '2.375': 'mm', '2.382': 'kHz', '3.384': 'cm', '3.397c': 'mm',
            '4.451': 'kW', '4.458': 'kW', '4.463': 'kW', '4.464': 'kW', '4.472a': 'kW', '1.139': 'kN', '1.141': 'kN'},
}
FRAGA = {'6.444': ('i hjärtat i pascal', 'i hjärtat i kilopascal')}


def delat(v, f):
    return None if v is None else float(f'{v / f:.15g}')


def ga(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [ga(v, f) for v in x]
    if isinstance(x, dict):
        return {n: ga(v, f) for n, v in x.items()}
    return x


if __name__ == '__main__':
    for kurs, kort in ENHET.items():
        k = Kortbyte(kurs)
        for nyckel, enhet in kort.items():
            uid, bokstav = (nyckel[:-1], nyckel[-1]) if nyckel[-1].isalpha() else (nyckel, None)
            f, q = FAKTOR[enhet[0]], k.kopia(uid)
            if bokstav is None:
                if q['svarEnhet'] == enhet:
                    continue
                assert q['svarEnhet'] == enhet[1:] and not isinstance(q['rättSvar'], list) and not q.get('svarTabell'), nyckel
                q['svarEnhet'], q['rättSvar'], q['tolerans'] = enhet, delat(q['rättSvar'], f), delat(q['tolerans'], f)
            else:
                i = next(j for j, d in enumerate(q['spelDelar']) if d['etikett'].startswith(bokstav))
                if q['svarEnhet'][i] == enhet:
                    continue
                assert q['svarEnhet'][i] == enhet[1:] and not q.get('svarTabell'), nyckel
                q['svarEnhet'][i], q['rättSvar'][i], q['tolerans'][i] = enhet, delat(q['rättSvar'][i], f), delat(q['tolerans'][i], f)
                d = q['spelDelar'][i]
                if d.get('svarEnhet') is not None:
                    d['svarEnhet'] = enhet
                for falt in ('rättSvar', 'tolerans'):
                    if d.get(falt) is not None:
                        d[falt] = delat(d[falt], f)
            if uid in FRAGA:
                q = ga(q, lambda s: s if FRAGA[uid][1] in s else s.replace(*FRAGA[uid]))
            k.byt(q)
        print(kurs, end=': ')
        print(*k.spara(SKRIV))
