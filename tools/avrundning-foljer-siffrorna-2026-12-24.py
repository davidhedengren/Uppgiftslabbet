r"""Kvalitetslyftet omgång 239: avrundningen i facit följer av siffrorna som visas.

I tre procentkort stod "0,1855 ≈ 18,5 %", som ser ut att vara avrundat åt fel håll. Nu visas en siffra till (Ma1 3.65
och 8.08), och Ma3c 2.784 har exponenten 0,11 så att svaret blir detsamma med det avrundade värdet från a).
I åtta svarsrader stod bara ett tal, eller ett intervall när frågan gällde minsta och största värdet.
I Fy1 5.428 och 5.429 betydde u både fart och atommassenhet. Bilen i Fy1 4.539 är en dragracingbil.

    python -X utf8 tools/avrundning-foljer-siffrorna-2026-12-24.py [--skriv]
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

ENHETEN = 'Massorna kan stå kvar i atommassenheter, eftersom enheten är densamma i båda leden.'
KORT = {
    'ma1': {
        '3.65': [(r'\approx1{,}0845\]', r'\approx1{,}08447\]'), (r'1{,}0845-1=0{,}0845\approx', r'1{,}08447-1=0{,}08447\approx')],
        '7.779': [('Svar:</strong> 23</p>', 'Svar:</strong> 23 kartonger</p>')],
        '8.08': [(r'\approx0{,}8145\]', r'\approx0{,}81451\]'), (r'1-0{,}8145=0{,}1855\approx', r'1-0{,}81451=0{,}18549\approx')],
    },
    'matf1': {
        '1.167': [('Svar:</strong> 44.</p>', 'Svar:</strong> 44 element.</p>'), ('Svar:</strong> 32.</p>', 'Svar:</strong> 32 element.</p>')],
        '1.172': [('Svar:</strong> 734.</p>', 'Svar:</strong> 734 tal.</p>'), ('Svar:</strong> 266.</p>', 'Svar:</strong> 266 tal.</p>')],
    },
    'mato1': {
        '1.920': [('Svar:</strong> 1,5</p>', 'Svar:</strong> 1,5 gånger så mycket</p>')],
        '1.931': [('Svar:</strong> 2</p>', 'Svar:</strong> Minst 2 gånger</p>')],
        '3.734': [('Svar:</strong> Mellan cirka 1,467 och 6,51 kg/år</p>', 'Svar:</strong> Den minsta ökningen är cirka 1,467 kg/år och den största är 6,51 kg/år.</p>')],
        '2.784': [(r'e^{0{,}12t}', r'e^{0{,}11t}'), (r'e^{0{,}12}', r'e^{0{,}11}'), (r'1{,}1275-1=0{,}1275\approx12{,}7', r'1{,}1163-1=0{,}1163\approx11{,}6'),
                  (r'\approx1{,}1275', r'\approx1{,}1163'), ('Förändringsfaktorn 1,1275', 'Förändringsfaktorn 1,1163'),
                  ('Talet 0,12 i exponenten är alltså inte exakt 12 %.', 'Talet 0,11 i exponenten är alltså inte exakt 11 %.'),
                  ('12,7 %', '11,6 %'), (r'450\cdot0{,}12e', r'450\cdot0{,}11e'), (r'=54e^', r'=49{,}5e^'),
                  (r'e^{0{,}48}\approx87{,}3', r'e^{0{,}44}\approx76{,}9'), ('87,3 fynd', '76,9 fynd')],
    },
    'fy2': {
        '6.370': [(r'0{,}90c}=4{,}67\ \text{år}\approx4{,}7\ \text{år}', r'0{,}90c}\approx4{,}67\ \text{år}')],
    },
    'fy1': {
        '4.539': [('<p>En bil startar', '<p>En dragracingbil startar')],
        '5.428': [(r'Massorna kan stå kvar i \(u\), eftersom enheten är densamma i båda leden.', ENHETEN), (r'+4{,}0u\]', r'+4{,}0u_2\]'),
                  (r'Lös ut \(u\)', r'Lös ut \(u_2\)'), (r'\[u=\frac', r'\[u_2=\frac')],
        '5.429': [(r'Massorna kan stå kvar i \(u\).', ENHETEN), (r'\[234{,}0u=4{,}0\cdot1{,}50\cdot10^7\]', r'\[4{,}0\cdot1{,}50\cdot10^7=234{,}0u_2\]'),
                  (r'Lös ut \(u\)', r'Lös ut \(u_2\)'), (r'\[u=\frac', r'\[u_2=\frac')],
    },
}
A = round(math.exp(0.11), 4)
SVAR = [A, 11.6, 76.9]

if __name__ == '__main__':
    for kurs, kort in KORT.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ersatt(q, par)
            if (kurs, id_) == ('mato1', '2.784'):
                q['rättSvar'] = list(SVAR)
                for d, v in zip(q['spelDelar'], SVAR):
                    if d.get('rättSvar') is not None:
                        d['rättSvar'] = v
            k.byt(q)
        k.spara('--skriv' in sys.argv)
