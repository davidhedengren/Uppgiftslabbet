"""Kvalitetslyftet omgång 215: två fel alternativ hade samma värde, så eleven kunde stryka båda utan att räkna.

    python -X utf8 tools/alternativ-med-olika-varde-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

BYTEN = {  # kurs, kort: (gammalt alternativ, nytt alternativ, ny kommentar, byten i facit)
    ('ma1', '0.402'): ('1,080', '1,081', '1,081 har åtta hundradelar och 1,008 har noll.',
                       [(r'1{,}080&\quad 1{,}008', r'1{,}081&\quad 1{,}008')]),
    ('ma1', '1.1097'): (r'\(\frac{2x}{18}\)', r'\(\frac{x^2}{18}\)', r'Det är produkten av bråken. Här ska de adderas.', []),
    ('ma1', '1.1328'): (r'\(9-2x-1\)', r'\(8+2x\)', r'Det är \(2x\) som ska få minustecken och \(-1\) som ska få plustecken.', []),
    ('ma1', '1.1365'): (r'\(\dfrac{x}{0{,}5}\)', r'\(\dfrac{2}{x}\)', 'Täljaren och nämnaren har bytt plats.', []),
    ('matf1', '1.795'): (r'\(3+3\)', r'\(2^3\)', 'Antalet val ska vara basen och antalet platser exponenten.', []),
    ('mato1', '2.1528'): (r'\(y=\dfrac{1}{e^x}\)', r'\(y=-\ln x\)', r'\(y=-\ln x\) avtar hela tiden, men \(K\) stiger.', []),
    ('mato2', '2.754'): (r'\(f(x)=\cos x-\sin x\)', r'\(f(x)=-\sin x-\cos x\)', r'Derivatan blir \(-\cos x+\sin x\). Båda termerna har fel tecken.', []),
}

if __name__ == '__main__':
    for kurs in ('ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for (kk, uid), (gammal, ny, kommentar, facit) in BYTEN.items():
            if kk != kurs:
                continue
            q = k.kopia(uid)
            if any(a['txt'] == ny for a in q['alternativ']):
                continue
            a, = [a for a in q['alternativ'] if a['txt'] == gammal and not a.get('ratt')]
            a['txt'], a['kommentar'] = ny, kommentar
            if facit:
                ersatt(q, facit)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
