r"""Kvalitetslyftet omgång 319: svaret säger bara Ja eller Nej när frågan kan besvaras så.

- "Visa att …" och "Vilka poler får …" besvaras inte med Ja eller Nej.
- Fy1 9.21 c och Ma1 1.1893 c frågar olika i kortet och i Kunskapsgymmet. Svaret passar nu båda.
- Fy1 3.109 a, Ma1 1.958 och Fy2 2.100 svarar på hela frågan.

    python -X utf8 tools/svaret-passar-fragan-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RADER = {
    'fy1': {
        '3.109': [('</strong> Cirka 40 m/s.</p>', '</strong> Cirka 40 m/s, men den kan inte bestämmas säkert eftersom grafen slutar vid 24 s.</p>')],
        '9.21': [('Nej. Kärnan har fortfarande 8 protoner och 8 neutroner.', 'Kärnan är oförändrad, med 8 protoner och 8 neutroner.')],
    },
    'fy2': {
        '2.100': [('Ljudet med frekvensen 15 kHz ligger inom hörselområdet.', 'En ung person kan höra tonen på 15 kHz men inte den på 25 kHz.')],
        '3.35': [('Nej, varje bit får både en nordpol och en sydpol.', 'Varje bit får både en nordpol och en sydpol.')],
    },
    'ma1': {
        '1.958': [('Bland heltal är minsta lösningen 3. Bland reella tal finns ingen minsta lösning.',
                   'Nej, inte i något av fallen. Bland heltal är den minsta lösningen 3, och bland alla tal finns ingen minsta lösning.')],
        '1.1893': [('Ja, figur 9 har exakt 120 rör.', 'Figur 9 har exakt 120 rör.')],
    },
    'matf1': {
        '4.14': [(r'Ja. Vänsterledet blir 0 för alla \(x\), så', r'Vänsterledet blir 0 för alla \(x\), så')],
        '4.36': [(r'Ja. Vänsterledet blir −3 för alla \(x\),', r'Vänsterledet blir −3 för alla \(x\),')],
        '4.89': [(r'Ja. Vänsterledet är 12 för alla \(x\).', r'Vänsterledet är 12 för alla \(x\), precis som ekvationen kräver.')],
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
