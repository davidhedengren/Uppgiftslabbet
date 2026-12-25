r"""Kvalitetslyftet omgång 313: ett mellansteg var avrundat så att nästa rad inte gick att räkna fram.

Exempel: 60,0·a = 100·cos 30° − 59,3 ger 0,46, men facit skrev 0,45. Med 59,31 stämmer raden.
Mellansteget får en siffra till. Svaren är oförändrade.

    python -X utf8 tools/sista-siffran-gar-att-rakna-fram-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RADER = {
    'fy1': {
        '3.145': [(r'\approx65{,}85\ \mathrm m', r'\approx65{,}84\ \mathrm m'), (r's\approx65{,}85+23{,}85\approx', r's\approx65{,}84+23{,}85\approx')],
        '3.172': [(r'\approx369{,}4\end', r'\approx369{,}3\end'), (r'\sqrt{369{,}4}', r'\sqrt{369{,}3}')],
        '3.373': [(r'\frac{20{,}83^2-12{,}5^2}{2\cdot1{,}4}', r'\frac{(75/3{,}6)^2-12{,}5^2}{2\cdot1{,}4}')],
        '3.389': [(r'\approx167{,}64\ ', r'\approx167{,}6\ ')],
        '3.403': [(r'\approx4{,}037\ ', r'\approx4{,}036\ ')],
        '4.549': [(r'100\sin30^\circ)\approx59{,}3\ \mathrm N', r'100\sin30^\circ)\approx59{,}31\ \mathrm N'),
                  (r'30^\circ-59{,}3}{60', r'30^\circ-59{,}31}{60')],
        '5.557': [(r'{1{,}10}\approx20\,455\ ', r'{1{,}10}\approx20\,454{,}5\ '),
                  (r'\frac{20\,455}{8760}', r'\frac{20\,454{,}5}{8760}')],
        '5.473': [(r'=4198+3040\approx', r'\approx4198+3040\approx')],
        '5.775': [(r'\approx9{,}17\ ', r'\approx9{,}16\ '), (r'\[9{,}17\cdot60', r'\[9{,}16\cdot60')],
        '6.111': [(r'9{,}82\approx23{,}57\ ', r'9{,}82=23{,}568\ '), (r'\frac{23{,}57}{998', r'\frac{23{,}568}{998')],
        '6.508': [(r'\approx6{,}805\cdot', r'\approx6{,}806\cdot'), (r'000\cdot6{,}805\cdot', r'000\cdot6{,}806\cdot')],
        '8.424': [(r'\approx1{,}177\cdot10^{-4}', r'\approx1{,}178\cdot10^{-4}')],
        '8.479': [(r'\approx1{,}6\cdot10^{-14}\ ', r'\approx1{,}602\cdot10^{-14}\ '),
                  (r'\sqrt{1{,}6\cdot10^{-14}}', r'\sqrt{1{,}602\cdot10^{-14}}')],
        '9.341': [(r'\approx1{,}093\cdot10^{16}', r'\approx1{,}092\cdot10^{16}'), (r'm=1{,}093\cdot10^{16}', r'm=1{,}092\cdot10^{16}')],
        '9.527': [(r'\approx1{,}637\cdot10^{-13}\ ', r'\approx1{,}6372\cdot10^{-13}\ '),
                  (r'{1{,}637\cdot10^{-13}}', r'{1{,}6372\cdot10^{-13}}')],
    },
    'fy2': {
        '1.15': [(r'\approx8{,}84\ ', r'=8{,}838\ '), (r'\frac{120}{8{,}84}', r'\frac{120}{8{,}838}')],
        '1.41': [(r'\approx4{,}037\ ', r'\approx4{,}036\ '), (r'16{,}0\cdot4{,}037', r'16{,}0\cdot4{,}036'),
                 (r'9{,}82\cdot4{,}037', r'9{,}82\cdot4{,}036')],
        '2.349': [(r'\approx0{,}316\ ', r'\approx0{,}3162\ '), (r'\[I=5\cdot0{,}316=1{,}58\ ', r'\[I=5\cdot0{,}3162=1{,}581\ '),
                  (r'\frac{1{,}58\cdot1{,}00^2}', r'\frac{1{,}581\cdot1{,}00^2}'), (r'\frac{1{,}58}{10^{-9}}', r'\frac{1{,}581}{10^{-9}}')],
        '6.28': [(r'\approx5{,}28\ ', r'\approx5{,}29\ ')],
        '6.36': [(r'\dfrac{K}{c^2}', r'\dfrac{E_k}{c^2}'), (r'\approx9{,}65\cdot', r'\approx9{,}66\cdot')],
        '6.41': [(r'1{,}673\cdot10^{-27}', r'1{,}6726\cdot10^{-27}'), (r'\approx1{,}504\cdot10^{-10}', r'\approx1{,}5033\cdot10^{-10}'),
                 (r'\frac{1{,}504\cdot', r'\frac{1{,}5033\cdot')],
        '6.42': [(r'&=3004\ ', r'&\approx3004\ ')],
        '6.38': [(r'\approx2{,}37\cdot10^9', r'\approx2{,}367\cdot10^9'), (r'\frac{2{,}37\cdot10^9}', r'\frac{2{,}367\cdot10^9}')],
    },
    'mato1': {
        '4.599': [(r'1{,}538\cdot0{,}574\\', r'1{,}538\cdot0{,}5736\\')],
    },
    'matf1': {
        '3.297': [(r'\approx7{,}44\ ', r'\approx7{,}444\ '), (r'4\pi\cdot7{,}44^2', r'4\pi\cdot7{,}444^2')],
        '4.535': [(r'\approx0{,}1892\]', r'\approx0{,}18918\]'), (r'\frac{\ln0{,}1892}', r'\frac{\ln0{,}18918}')],
        '4.553': [(r'\approx0{,}6367\]', r'\approx0{,}63666\]'), (r'28\cdot0{,}6367^2', r'28\cdot0{,}63666^2')],
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            if ersatt(q, par):
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
