r"""Kvalitetslyftet omgång 306: sju kort med orimligt eller upprepat sammanhang. Te som värms av sig självt har blivit en
ugn, ett rum utan tidsgräns har blivit ett tält under en dag, och en taxi för 6 kr/km har blivit ett cykelbud. Ma1 2.680 hade
samma tal som 2.334 och handlar nu om en tårta, och Matf1 1.503 hade samma tal som 1.130.

    python -X utf8 tools/rimliga-sammanhang-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RADER = {
    'ma1': {
        '2.334': [('En taxiresa kostar 40 kr', 'Ett cykelbud kostar 40 kr'), (r'för en resa på \(x\) km', r'för en leverans på \(x\) km'),
                  ('Vad kostar resan innan bilen har börjat rulla?', 'Vad kostar leveransen innan budet har börjat cykla?'), ('en gång per resa', 'en gång per leverans')],
        '2.680': [('En taxiresa kostar 40 kr i startavgift och 6 kr per kilometer.', 'En tårta kostar 80 kr i grundpris och 35 kr per portion.'),
                  (r'för en resa på \(x\) km med en formel', r'för en tårta med \(x\) portioner med en formel'),
                  (r'Hur mycket kostar själva körningen om du åker \(x\) km?', r'Hur mycket kostar \(x\) portioner utan grundpriset?'),
                  (r'Sträckan kostar \(6x\) kr. Startavgiften 40 kr', r'Portionerna kostar \(35x\) kr. Grundpriset 80 kr'), (r'\(y=6x+40\)', r'\(y=35x+80\)')],
        '3.480': [('ett årskort på simhallen', 'ett månadskort på simhallen'), ('Vad kostade årskortet', 'Vad kostade månadskortet')],
    },
    'matf1': {
        '1.503': [('En glass väljs med 3 smaker och 4 sorters strössel. Hur många val av en smak och ett strössel finns?',
                   'En glasskiosk har 9 smaker och 4 sorters strössel. På hur många sätt kan du välja en smak och ett strössel?'),
                  (r'\[3\cdot4=12\]', r'\[9\cdot4=36\]'), ('</strong> 12 val', '</strong> 36 sätt')],
    },
    'fy1': {
        '3.894': [('Charlie, en hund, springer med farten 2,0 m/s. När hen ser en ekorre ökar hen farten', 'Hunden Charlie springer med farten 2,0 m/s. När den ser en ekorre ökar den farten')],
    },
    'mato1': {
        '2.1812': [(r'Temperaturen i en kopp te är \(T(t)\) °C, där \(t\) är tiden i minuter efter att teet hällts upp.',
                    r'En ugn slås på och stängs av efter en stund. Temperaturen i ugnen är \(T(t)\) °C, där \(t\) är tiden i minuter efter att den slogs på.')],
        '3.1502': [(r'Temperaturen i ett rum är \(T(t)=-(t-4)^2+25\) °C, där \(t\) är tiden i timmar.',
                    r'En dag är temperaturen i ett tält \(T(t)=-(t-4)^2+25\) °C, där \(t\) är antalet timmar efter kl. 9 och \(0\le t\le7\).')],
    },
}
SVAR = {('ma1', '2.680'): '35*x+80', ('matf1', '1.503'): 36}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ny = ersatt(q, par)
            if (kurs, id_) in SVAR and q['rättSvar'] != SVAR[kurs, id_]:
                q['rättSvar'] = SVAR[kurs, id_]
                ny = True
            if ny:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
