r"""Kvalitetslyftet omgång 310: facit och ledtrådar säger lampan, boken eller bollen i stället för kroppen och föremålet.

- Rubriken "Frilägg kroppen" namnger det som ska friläggas, och alla krafter som räknas upp står före "verkar på".
- Några ledtrådar och förklaringar i Fy1 använder ordet från frågan.
- Sex Fy1-kort och två Fy2-kort visar värdena insatta i formeln. Fy2 6.344 skriver rörelseenergin som E_k.

    python -X utf8 tools/foremalet-har-ett-namn-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RITA = ': rita bara krafter som verkar på '
TRE = r': \(F_g\), \(N\) och \(f\)'

# kort: (det som friläggs, pronomen)
RITAS = {
    'den': {'4.87': 'pucken', '4.400': 'boken', '4.133': 'den undre lådan', '4.401': 'lampan', '4.135': 'järnkulan', '4.402': 'bollen',
            '4.137': 'bilen', '4.139': 'ballongen', '4.404': 'bilen', '4.141': 'lampan', '4.405': 'pulkan', '4.143': 'lampan',
            '4.145': 'båten', '4.408': 'skylten', '4.147': 'hinken', '4.410': 'bilen', '4.150': 'bollen', '4.197': 'bollen',
            '4.198': 'klossen', '4.414': 'båten', '4.415': 'den högra lådan', '4.223': 'boken', '4.257': 'bollen', '4.259': 'tavlan',
            '4.419': 'kulan', '4.260': 'krukan', '4.261': 'fågeln', '4.421': 'kulan', '4.423': 'ballongen', '4.265': 'bollen',
            '4.266': 'bilen', '4.292': 'kulan', '4.1332': 'boken', '4.1333': 'boken', '4.1334': 'bilen', '4.1344': 'gungbrädan',
            '4.1345': 'skottkärran', '4.1338': 'pucken', '4.1339': 'bilen', '4.1340': 'klossen', '4.1335': 'husvagnen',
            '4.1336': 'kartongen', '4.1326': 'containern', '4.1327': 'vagnen', '4.1328': 'lådan', '4.1320': 'kassen',
            '4.1321': 'magneten', '4.1323': 'kälken', '4.1324': 'båten', '4.1341': 'klossen', '4.1342': 'lådan', '4.1343': 'klossen'},
    'det': {'4.142': 'flygplanet', '4.148': 'rymdskeppet', '4.1329': 'äpplet', '4.1331': 'släpet', '4.1346': 'skåpet', '4.1322': 'paketet'},
    'dem': {'4.411': 'cykeln och cyklisten', '4.136': 'hopparen och fallskärmen', '4.413': 'hopparen och fallskärmen',
            '4.1325': 'pulkan och barnet'},
    'personen': {'4.134': 'personen', '4.406': 'personen', '4.412': 'personen', '4.199': 'personen'},
    'varje kloss': {'4.1330': 'klossarna'},
    'varje låda': {'4.1337': 'lådorna'},
}

# kort: (det som friläggs, det gamla slutet, krafterna)
RAKNAS_UPP = {
    '4.123': ('lådan', ' verkar på den', r'\(F_g\), \(N\) och \(f\)'),
    '4.196': ('lådan', ' verkar på den', r'\(F_g\), \(N\) och \(f\)'),
    '4.221': ('lådan', ' verkar på den', r'\(F_g\), \(N\) och \(f\)'),
    '4.420': ('lådan', ' verkar på den', r'\(F_g\), \(N\) och \(f\)'),
    '4.132': ('skidåkaren', '', r'\(F_g\), \(N\) och \(f\)'),
    '4.144': ('lådan', '', r'\(F_g\), \(N\) och \(f\)'),
    '4.407': ('lådan', '', r'\(F_g\), \(N\) och \(f\)'),
    '4.222': ('klossen', '', r'\(F_g\), \(N\) och \(f\)'),
    '4.417': ('lådan', '', r'\(F_g\), \(N\) och \(f\)'),
    '4.146': ('klossen', ' verkar på den', r'handens kraft, \(F_g\), \(N\) och \(f\)'),
    '4.262': ('klossen', ' verkar på den och tryckkraften', r'\(F\), \(F_g\), \(N\) och \(f\)'),
    '4.416': ('lådan', ' verkar på den och väggens normalkraft', r'tryckkraften, \(F_g\), \(N\) och \(f\)'),
    '4.258': ('lådan', ' verkar på den och snörkraften', r'snörkraften, \(F_g\), \(N\) och \(f\)'),
    '4.264': ('lådan', ' verkar på den och snörkraften', r'dragkraften, \(F_g\), \(N\) och \(f\)'),
    '4.424': ('pulkan', ' verkar på den och dragkraften', r'dragkraften, \(F_g\), \(N\) och \(f\)'),
}

FLYTER = {'2.144': 'träblocket', '2.149': 'stocken', '2.150': 'isbiten', '2.151': 'träbiten', '2.289': 'träbiten'}

RADER = {
    'fy1': {
        '2.151': [('Hur hänger kroppens densitet ihop', 'Hur hänger träbitens densitet ihop')],
        '3.46': [(', personen går nedåt', ', du går nedåt'), ('Personen rör sig nedåt relativt byggnaden.', 'Du rör dig nedåt i förhållande till byggnaden.')],
        '3.196': [('Föremålet vänder:', 'Vagnen vänder:')],
        '3.743': [('Hur långt cyklar personen åt varje håll?', 'Hur långt kommer cyklisten åt varje håll?')],
        '4.39': [('Massan är en egenskap hos kroppen', 'Massan är densamma i hissen')],
        '4.59': [('Vilken del av tyngdkraften drar föremålet nedför planet?', 'Vilken del av tyngdkraften drar lådan nedför planet?')],
        '4.74': [('Vilket avstånd ska användas för en kropp vid jordytan?', 'Vilket avstånd ska användas vid jordytan?')],
        '4.215': [('beskriver kroppens tröghet', 'beskriver personens tröghet'), ('gravitationens kraft på kroppen', 'gravitationens kraft på personen')],
        '4.241': [(r'\[F_s=mg=343{,}7\ \mathrm N\]', r'\[F_s=mg=35\cdot9{,}82=343{,}7\ \mathrm N\]')],
        '4.469': [('beror på var i universum kroppen är?', 'beror på var i universum astronauten är?'),
                  ('Massan är en egenskap hos kroppen och ändras inte', 'Astronautens massa ändras inte av resan')],
        '5.37': [('Ändras lägesenergin när föremålet återvänder till samma höjd?', 'Ändras lägesenergin när järnbiten återvänder till samma höjd?')],
        '5.203': [('noll när föremålet står still', 'noll när stången står still')],
        '5.216': [('Vilka två arbeten bromsar föremålet på vägen upp?', 'Vilka två krafter bromsar bollen på vägen upp?'),
                  ('Byter motståndskraftens arbete tecken när rörelsen vänder?', 'Hur mycket energi förlorar bollen till luften på vägen ner, jämfört med på vägen upp?')],
        '2.129': [(r'\[r=\sqrt{\frac{A}{\pi}}\approx7{,}492\cdot10^{-4}\ \mathrm m\]',
                   r'\[r=\sqrt{\frac{A}{\pi}}=\sqrt{\frac{1{,}7634\cdot10^{-6}}{\pi}}\approx7{,}492\cdot10^{-4}\ \mathrm m\]')],
        '2.184': [(r'\[a=\sqrt[3]{V}\approx5{,}3414\ \mathrm{cm}\]', r'\[a=\sqrt[3]{V}=\sqrt[3]{152{,}4}\approx5{,}34\ \mathrm{cm}\]'),
                  ('<p>Behåll hela volymvärdet i kubikroten.</p>', '')],
        '9.144': [(r'\[A=A_1+A_2\approx343\ \mathrm{Bq}\]', r'\[A=A_1+A_2\approx125+217{,}6\approx343\ \mathrm{Bq}\]')],
        '9.147': [(r'\[\frac{A_\mathrm{B}}{A_\mathrm{A}+A_\mathrm{B}}\approx0{,}765\]',
                   r'\[\frac{A_\mathrm{B}}{A_\mathrm{A}+A_\mathrm{B}}\approx\frac{143{,}6}{44{,}2+143{,}6}\approx0{,}765\]')],
    },
    'fy2': {
        '6.343': [(r'E_0&=m_pc^2\approx1{,}503\cdot10^{-10}\ \mathrm J',
                   r'E_0&=m_pc^2\\&=1{,}6726\cdot10^{-27}\cdot(2{,}998\cdot10^8)^2\\&\approx1{,}503\cdot10^{-10}\ \mathrm J')],
        '6.344': [(r'E_0&=m_ec^2\approx8{,}187\cdot10^{-14}\ \mathrm J',
                   r'E_0&=m_ec^2\\&=9{,}109\cdot10^{-31}\cdot(2{,}998\cdot10^8)^2\\&\approx8{,}187\cdot10^{-14}\ \mathrm J'),
                  (r'\\K&=0{,}25E_0', r'\\E_k&=0{,}25E_0')],
    },
}


def lagg_till(kort, par):
    RADER['fy1'].setdefault(kort, []).append(par)


for pronomen, lista in RITAS.items():
    for kort, namn in lista.items():
        lagg_till(kort, ('Frilägg kroppen' + RITA + 'den', 'Frilägg ' + namn + RITA + pronomen))
for kort, (namn, slut, krafter) in RAKNAS_UPP.items():
    lagg_till(kort, ('Frilägg kroppen' + TRE + slut + '</p>', 'Frilägg ' + namn + ': ' + krafter + ' verkar på ' + ('skidåkaren' if namn == 'skidåkaren' else 'den') + '</p>'))
for kort, namn in FLYTER.items():
    lagg_till(kort, ('När föremålet flyter stilla balanserar', 'När ' + namn + ' flyter stilla balanserar'))


def main():
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        n = 0
        for i, par in kort.items():
            q = k.kopia(i)
            if ersatt(q, par):
                k.byt(q)
                n += 1
        if n:
            k.spara(skriv)
            print(kurs, n, 'kort ändrade' + (' och skrivna' if skriv else ''))
        else:
            print(kurs, 'inga ändringar')


if __name__ == '__main__':
    main()
