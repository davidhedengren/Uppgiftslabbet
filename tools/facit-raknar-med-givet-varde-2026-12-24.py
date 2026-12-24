r"""Kvalitetslyftet omgång 225: delfrågans facit räknar med det värde som frågan ger.

Frågan i delkortet kunde ge ”Arbetet är 23,57 kJ” medan facit satte in 23 568 J, eller ge 1,008 kJ medan facit räknade
med 1,01. Nu står samma siffror på båda ställena. Svaren är oförändrade. Fy2 1.119 b avrundade −14,5 en gång till till −14.

    python -X utf8 tools/facit-raknar-med-givet-varde-2026-12-24.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

PAR = {
    'fy1': {
        '4.57': [(r'0{,}80\cdot13\,748', r'0{,}80\cdot13\,750')],
        '4.682': [(r'76\cdot1{,}4167', r'76\cdot1{,}417')],
        '4.684': [(r'1\,450\cdot1{,}62037', r'1\,450\cdot1{,}620')],
        '4.686': [(r'\frac{13\,000}{15{,}625}=832', r'\frac{13\,000}{15{,}63}\approx832')],
        '4.691': [(r'78\cdot1{,}1935', r'78\cdot1{,}194')],
        '5.9': [(r'\frac{942{,}72}{25}', r'\frac{942{,}7}{25}')],
        '5.30': [(r'\frac{23\,568}{12}=1964', r'\frac{23\,570}{12}\approx1964'), (r'\frac{23\,568}{6{,}0}=3928', r'\frac{23\,570}{6{,}0}\approx3928')],
        '5.42': [(r'\frac{79\,542}{25}', r'\frac{79\,540}{25}'), (r'\frac{3181{,}68}{0{,}78}', r'\frac{3182}{0{,}78}')],
        '6.95': [('Klacken ger 5,40 MPa = 5400 kPa', 'Klacken ger 5,401 MPa = 5401 kPa'), (r'\frac{5400}{491}', r'\frac{5401}{491}')],
        '7.16': [('Uppvärmningen kräver 1,01 kJ', 'Uppvärmningen kräver 1,008 kJ'), (r'1{,}01+26{,}72=27{,}73', r'1{,}008+26{,}72\approx27{,}73')],
        '7.26': [('Uppvärmningen kräver 17,7 kJ', 'Uppvärmningen kräver 17,71 kJ'), (r'17{,}7+8{,}4=26{,}1', r'17{,}71+8{,}4\approx26{,}1')],
        '7.30': [('Effekten är 40,1 kW', 'Effekten är 40,13 kW'), (r'E=40{,}1\cdot1=40{,}1', r'E=40{,}13\cdot1\approx40{,}1')],
        '7.33': [('Energin är 120 384 J', 'Energin är 120 400 J'), (r'\frac{120\,384}{2\,000}\approx60{,}2', r'\frac{120\,400}{2\,000}=60{,}2')],
        '7.36': [('Energin är 868 320 J', 'Energin är 868 300 J'), (r'\frac{868\,320}{6\,000}', r'\frac{868\,300}{6\,000}')],
        '7.42': [('Energin är 1 003 200 J', 'Energin är 1 003 000 J'), (r'\frac{1\,003\,200}{1200\cdot9{,}82}', r'\frac{1\,003\,000}{1200\cdot9{,}82}')],
        '8.138': [('Samma ström, 0,0164 A,', 'Samma ström, 0,01636 A,'), (r'220\cdot0{,}0164', r'220\cdot0{,}01636'), (r'330\cdot0{,}0164', r'330\cdot0{,}01636')],
        '8.159': [(r'Kraften är \(4{,}21\cdot', r'Kraften är \(4{,}214\cdot'), (r'\frac{4{,}21\cdot10^{-5}}{4}', r'\frac{4{,}214\cdot10^{-5}}{4}')],
        '9.30': [(r'ger \(\lambda\approx4{,}81\cdot', r'ger \(\lambda\approx4{,}814\cdot'), (r'A=4{,}81\cdot10^{-3}\cdot5{,}0', r'A=4{,}814\cdot10^{-3}\cdot5{,}0')],
        '9.66': [(r'volymen \(4{,}053\cdot', r'volymen \(4{,}05\cdot'), (r'{4{,}053\cdot10^{-43}}', r'{4{,}05\cdot10^{-43}}')],
        '7.82': [('Kopparn ger 24,35 °C och aluminiumet 29,49 °C.', 'Kopparn ger 24,4 °C och aluminiumet 29,5 °C.'),
                 (r'29{,}49-24{,}35\approx5{,}1', r'29{,}5-24{,}4=5{,}1')],
        '7.150': [('Energin är 35 843 500 J', 'Energin är 35 840 000 J'), (r'\frac{35\,843\,500}{9\,500}', r'\frac{35\,840\,000}{9\,500}')],
        '2.299': [(r'\frac{11\,934}{2100}', r'\frac{11\,930}{2100}')],
        '4.629': [(r'-5\,955\sin31{,}0', r'-5\,960\sin31{,}0')],
        '9.385': [(r'17{,}14\cdot0{,}015', r'17{,}1\cdot0{,}015')],
        '9.416': [(r'1{,}916\cdot10^{22}\cdot8{,}353', r'1{,}92\cdot10^{22}\cdot8{,}353')],
    },
    'fy2': {
        '1.119': [('Hastigheten är −14 m/s.', 'Hastigheten är −14,5 m/s.')],
    },
}

if __name__ == '__main__':
    for kurs, kort in PAR.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ersatt(q, par)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
