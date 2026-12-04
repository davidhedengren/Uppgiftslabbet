"""Fy1: mellanresultat med maskinprecision i delkorten avrundas som en lärare skulle skriva dem (2026-12-04).

Delkortets svar är huvuduppgiftens rättSvar. Kunskapsgymmet godtar svaret om det ligger inom ett halvt steg i
elevens sista siffra, så avrundningen är vald för varje fall: med fyra värdesiffror ger det givna värdet ett svar som
fortfarande stämmer på svarVardesiffror siffror (kontroll i sessionens avrkoll.py, linjärt beroende; skillnader
kontrollerade för hand: 6.476 b ger 44 N av halvsteget 50 N, 6.17 b 0,5 mN, 7.82 c 5,1 °C). 9.415 b hade protonens
massa i frågan; den slås upp i formelsamlingen (toleransen 2,5 % rymmer 1,6726·10⁻²⁷ kg).
4.53 c (39,108 N) och 5.224 b (1,4457 N) står kvar: de är skyddade beslut (fysik1-newton2,
felrapport 2026-10-11 19:02, där 1,45 N gav 3,47 m i stället för 3,48 m).
python tools/sprak/fy1_mellanresultat_2026-12-04.py [--skriv]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from objektredigering import Andringar  # noqa: E402

R = {
    '4.57': [('13 748 N', '13,75 kN')],
    '4.657': [('1,9549 N', '1,955 N')],
    '4.682': [('1,4167 m/s²', '1,417 m/s²')],
    '4.684': [('1,62037 m/s²', '1,620 m/s²')],
    '4.686': [('15,625 m/s²', '15,63 m/s²')],
    '4.687': [('Farten minskar med 91,6667 m/s varje sekund.', 'Retardationen är 91,67 m/s².')],
    '4.691': [('1,1935 m/s²', '1,194 m/s²')],
    '5.9': [('942,72 J', '942,7 J')],
    '5.30': [('23 568 J', '23,57 kJ')],
    '5.42': [('79 542 J', '79,54 kJ'), ('3181,68 W', '3,182 kW')],
    '6.17': [('14,70054 N', '14,70 N'), ('12,73654 N', '12,737 N')],
    '7.26': [('17,7096 kJ', '17,71 kJ')],
    '7.30': [('40,128 kW', '40,13 kW')],
    '7.33': [('120 384 J', '120,4 kJ')],
    '7.36': [('868 320 J', '868,3 kJ')],
    '7.37': [('133,333 kW', '133,3 kW')],
    '7.42': [('1 003 200 J', '1,003 MJ')],
    '7.46': [('67,9188 kJ', '67,92 kJ')],
    '7.82': [('24,355 °C med koppar och 29,489 °C', '24,4 °C med koppar och 29,5 °C')],
    '7.150': [('35 843 500 J', '35,84 MJ')],
    '7.209': [('80,176 kJ', '80,18 kJ')],
    '2.299': [('11 934 m', '11,93 km')],
    '6.476': [('741,044 kN', '741 kN')],
    '6.512': [('4,2797 m/s²', '4,280 m/s²')],
    '9.415': [(' och massan 1,6735·10⁻²⁷ kg', '')],
}


def main():
    a = Andringar('fy1')
    for id_, ers in R.items():
        u = a.obj(id_)
        falt = [(d, k) for d in u.get('spelDelar') or [] for k in ('t', 'fraga')]
        for gam, ny in ers:
            traff = 0
            for o, k in falt:
                for v in (gam, gam.replace(' ', ' ')):
                    if isinstance(o.get(k), str) and v in o[k]:
                        o[k] = o[k].replace(v, ny); traff += 1
            assert traff, (id_, gam)
        a.satt(u)
    skriv = '--skriv' in sys.argv
    print(a.antal, 'uppgifter', a.spara(skriv), 'objekt', 'skrivna' if skriv else '(torrkörning)')


if __name__ == '__main__':
    main()
