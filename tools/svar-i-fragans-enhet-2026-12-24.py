# -*- coding: utf-8 -*-
r"""Omgång 197: svaret står i samma storleksenhet som frågan, och exakta vinklar avrundas inte

Fem Fy2-kort gav svaret i meter, newton eller tesla fast frågan räknade i µm, nm, µN eller mT. Bananklasen i 2.526 hängde
i en fjäder som skulle ha varit utdragen 2,5 m. Ma4 1.81 skrev v ≈ 45,0° när vinkeln är exakt 45°.

Kör:  python -X utf8 tools/svar-i-fragans-enhet-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

BYT = {
    'fy2': {
        '2.526': [('fjäderkonstanten 16 N/m', 'fjäderkonstanten 250 N/m'), ('amplituden 20,0 cm', 'amplituden 4,0 cm'),
                  (r'\omega=\frac{40}{20{,}0}=2{,}0', r'\omega=\frac{40}{4{,}0}=10'),
                  (r'\frac{16}{2{,}0^2}=4{,}0', r'\frac{250}{10^2}=2{,}5'), ('Bananerna väger 4,0 kg.', 'Bananerna väger 2,5 kg.')],
        '3.352': [(r'F=2{,}4-1{,}6=0{,}8\,\mu', r'F=2{,}4-1{,}6=0{,}80\,\mu'), ('8,0·10⁻⁷ N', '0,80 µN')],
        '3.387': [('Flödestätheten är 3,5·10⁻³ T.', 'Flödestätheten är 3,5 mT.'),
                  (r'\approx3{,}5\cdot10^{-3}\ \mathrm{T}', r'\approx3{,}5\cdot10^{-3}\ \mathrm{T}=3{,}5\ \mathrm{mT}'),
                  ('Flödestätheten blir 0,011 T.', 'Flödestätheten blir 11 mT.'), ('Flödestätheten blir 0,028 T.', 'Flödestätheten blir 28 mT.')],
        '4.359': [(r'\approx2{,}95\cdot10^{-7}\ \mathrm{m}', r'\approx2{,}95\cdot10^{-7}\ \mathrm{m}=295\ \mathrm{nm}'),
                  ('Gränsvåglängden är 2,95·10⁻⁷ m.', 'Gränsvåglängden är 295 nm.')],
        '4.366': [(r'\approx1{,}94\cdot10^{-6}\ \mathrm{m}', r'\approx1{,}94\cdot10^{-6}\ \mathrm{m}=1\,940\ \mathrm{nm}'),
                  ('Våglängden är 1,94·10⁻⁶ m.', 'Våglängden är 1 940 nm.')],
        '4.477': [('maximum vid 1,4·10⁻⁵ m.', 'maximum vid 14 µm.')],
    },
    'mato2': {
        '1.81': [(r'v=45{,}0^\circ', r'v=45^\circ'), (r'v=30{,}0^\circ', r'v=30^\circ'), (r'v=-60{,}0^\circ', r'v=-60^\circ'),
                 (r'v\approx45{,}0^\circ', r'v=45^\circ'), (r'v\approx30{,}0^\circ', r'v=30^\circ'), (r'v\approx-60{,}0^\circ', r'v=-60^\circ')],
        '2.458': [('Bestäm dy/dt.', r'Bestäm \(\dfrac{dy}{dt}\).')],
    },
}
VARDEN = {
    'fy2': {
        '2.526': {'rättSvar': 2.5, 'tolerans': 0.04},
        '3.352': {'rättSvar': 0.8, 'tolerans': 0.012, 'svarEnhet': 'µN'},
        '3.387': {'rättSvar': [3.518583772020568, 7.957747154594768, 11.259468070465819, 28.148670176164545],
                  'tolerans': [0.0528, 0.119, 0.51, 0.51], 'svarEnhet': ['mT', None, 'mT', 'mT']},
        '4.359': {'rättSvar': [1015454271053426, 295.23732239462573, 2.688870855874601], 'tolerans': [15200000000000, 4.43, 0.0403],
                  'svarEnhet': ['Hz', 'nm', 'V']},
        '4.366': {'rättSvar': 1938.1818181818184, 'tolerans': 29.1, 'svarEnhet': 'nm'},
        '4.477': {'rättSvar': 14, 'tolerans': 0.51, 'svarEnhet': 'µm'},
    },
    'mato2': {'1.81': {'rättSvar': [['\\sqrt{2}', 45], [2, 30], [2, -60], [5, 53.13010235415598]]}},
}


def byt(v, par, traff):
    if isinstance(v, str):
        for i, (a, b) in enumerate(par):
            if b in v and a in b:
                traff[i] += 1
            elif a in v:
                v = v.replace(a, b); traff[i] += 1
            elif b in v:
                traff[i] += 1
        return v
    if isinstance(v, list):
        return [byt(x, par, traff) for x in v]
    if isinstance(v, dict):
        return {k: byt(x, par, traff) if k in ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'spelDelar', 'kgInstruktion') else x for k, x in v.items()}
    return v


for kurs, kort in BYT.items():
    k = Kortbyte(kurs)
    for uid, par in kort.items():
        q = k.kopia(uid)
        fore = repr(q)
        traff = [0] * len(par)
        ny = byt(q, par, traff)
        if 0 in traff:
            raise SystemExit(f'{kurs} {uid}: saknas {par[traff.index(0)]}')
        q.clear(); q.update(ny)
        q.update(VARDEN[kurs].get(uid, {}))
        if uid == '1.81':
            for d in q['spelDelar'][:3]:
                d['kgInstruktion'] = r'Svara exakt.'
        if repr(q) != fore:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
