# -*- coding: utf-8 -*-
"""Omgång 113: svarsraden börjar med stor bokstav, som i nästan alla kort. Enheter och kvarkar behåller sin skrivning.
Ett avrundat värde får ≈ i stället för =. Tre rörelsekort i Ma3c säger var någon är, eftersom modellen inte är 0 vid start.

Kör:  python -X utf8 tools/svar-med-stor-bokstav-2026-12-23.py [--skriv]
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SVAR = re.compile(r'(<strong>Svar:</strong>[ \u00a0]*)([a-zåäö]{2,})(?![a-zåäöA-Z/³²])')
EJ = {'gray', 'sievert', 'becquerel', 'km', 'cm', 'mm', 'kg', 'uud', 'udd', 'mol', 'min', 'ms', 'ml', 'kr'}
# Där värdet är avrundat står ≈ och inte =.
TEXT = {'fy1': {
    '3.30': [(r'\cdot22=496{,}1', r'\cdot22\approx496{,}1')],
    '4.244': [(r'{0{,}34}=50\ ', r'{0{,}34}\approx50\ ')],
    '4.563': [(r'\cdot11{,}0=28{,}0', r'\cdot11{,}0\approx28{,}0')],
    '4.731': [(r'{0{,}4167}=2{,}4', r'{0{,}4167}\approx2{,}4')],
    '4.732': [(r'\cdot10^{6}=3750', r'\cdot10^{6}\approx3750')],
    '4.910': [(r'82\cdot9{,}82=805{,}2', r'82\cdot9{,}82\approx805{,}2')],
    '5.99': [(r'{2}=0{,}720', r'{2}\approx0{,}720')],
    '5.110': [(r'\approx5{,}828+3{,}074=8{,}901', r'\approx5{,}828+3{,}074\approx8{,}90'), ('8,901 m', '8,90 m')],
    '5.239': [(r'\cdot0{,}2195=135', r'\cdot0{,}2195\approx135')],
    '5.490': [(r'{17{,}67-1}=4{,}5', r'{17{,}67-1}\approx4{,}5')],
    '5.559': [(r'\cdot16{,}0=60\,491', r'\cdot16{,}0\approx60\,491')],
    '5.564': [(r'\approx995+16\,755=17\,751', r'\approx995{,}3+16\,755{,}4\approx17\,751')],
    '5.599': [(r'{22{,}22}=450', r'{22{,}22}\approx450')],
}, 'fy2': {
    '2.99': [(r'\approx70+3{,}01=73{,}0', r'\approx70+3{,}01\approx73{,}0')],
}, 'mato1': {
    '2.562': [(r"Och \((e^x)'=e^x\)", r"Derivatan av \(e^x\) är \(e^x\)")],
    '1.1500': [('>Och från höger<', r'>Läs av \(f(x)\) när \(x\) närmar sig 1 från höger<')],
    '3.941': [('En bob har åkt ', 'En bob är ')],
    '3.954': [('En cyklist har cyklat ', 'En cyklist är ')],
    '3.986': [('En löpare har sprungit ', 'En löpare är '), (r'\(s(t)=t^2+2t+2\) meter efter', r'\(s(t)=t^2+2t+2\) meter från startlinjen efter')],
}}


def stor(s):
    return SVAR.sub(lambda m: m[0] if m[2] in EJ else m[1] + m[2][0].upper() + m[2][1:], s)


def ga(o, par):
    if isinstance(o, str):
        for a, b in par:
            if b not in o:
                o = o.replace(a, b)
        return stor(o)
    if isinstance(o, list):
        return [ga(x, par) for x in o]
    if isinstance(o, dict):
        return {k: ga(v, par) for k, v in o.items()}
    return o


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid, q in k.Q.items():
            par = TEXT.get(kurs, {}).get(uid, [])
            if not par and not SVAR.search(json.dumps(q, ensure_ascii=False)):
                continue
            ny = ga(q, par)
            assert all(b in json.dumps(ny, ensure_ascii=False).replace('\\\\', '\\') for _, b in par), uid
            if ny != q:
                k.byt(ny)
        k.spara('--skriv' in sys.argv)
