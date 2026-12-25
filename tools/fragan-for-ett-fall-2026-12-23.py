"""Kvalitetslyftet omgång 85: inledningen passar när en del visas ensam.

Kunskapsgymmet visar en deluppgift i taget. Då blir "i varje fall", "följande sönderfall" och
"Lös ekvationerna" fel, eftersom eleven bara ser ett fall. Singular fungerar både där och i en lista.

    python -X utf8 tools/fragan-for-ett-fall-2026-12-23.py [--skriv]
"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
from strangbyte import Strangbyte  # noqa: E402

BYT = {
    'fy1': {
        '2.22': [('Skriv värdet utan prefix, i Hz, Bq, Gy respektive Sv.', 'Skriv värdet utan prefix.')],
        '2.57': [('Omvandla krafterna till N och trycken till Pa.', 'Omvandla till enheten utan prefix, N eller Pa.')],
        '2.66': [('Skriv värdena utan prefix, alltså i enheten ampere (A), ohm (Ω) eller volt (V).', 'Skriv värdet utan prefix, alltså i ampere (A), ohm (Ω) eller volt (V).')],
        '3.54': [('Omvandla farterna till den enhet som efterfrågas.', 'Omvandla farten.')],
        '3.209': [('Båda vagnarnas rörelser har konstant acceleration längs ett lutande plan.', 'En vagn rör sig med konstant acceleration längs ett lutande plan.'),
                  ('En vagn startar från', 'Vagnen startar från'), ('En vagn skjuts uppför', 'Vagnen skjuts uppför')],
        '4.516': [('Båda fallen börjar med släden i vila.', 'Släden är i vila från början.')],
        '4.537': [('Bestäm bromssträckan i varje fall.', 'Bestäm bromssträckan.')],
        '4.636': [('Bestäm spännkraften i repet i varje fall.', 'Bestäm spännkraften i repet.')],
        '4.647': [('Hur mycket är fjädern förlängd i varje fall?', 'Hur mycket är fjädern förlängd?')],
        '4.720': [('Hur stort är luftmotståndet i varje fall?', 'Hur stort är luftmotståndet?')],
        '4.735': [('Beräkna gravitationskraften mellan föremålen i varje par. Avstånden mäts mellan tyngdpunkterna.', 'Beräkna gravitationskraften. Avståndet mäts mellan tyngdpunkterna.')],
        '4.736': [('Hur stor är gravitationskraften i varje fall?', 'Hur stor är gravitationskraften?')],
        '4.742': [('För varje himlakropp anges massan \\(M\\) och radien \\(R\\).', 'En himlakropp har massan \\(M\\) och radien \\(R\\).')],
        '4.747': [('Utgå från samma startläge i båda fallen. ', ''), (' Utgå från samma startläge i båda fallen.', '')],
        '4.751': [('Beräkna personens tyngd på var och en av följande planeter. Jämför massor och radier med jordens och bortse från rotationen.',
                   'Beräkna personens tyngd på en annan planet, där massan och radien jämförs med jordens. Bortse från rotationen.')],
        '6.513': [('Varje behållare är lufttät och har konstant volym.', 'Behållaren är lufttät och har konstant volym.')],
        '7.31': [('Omvandla temperaturerna.', 'Omvandla temperaturen.')],
        '9.6': [('Skriv fullständiga reaktionsformler för följande sönderfall.', 'Skriv en fullständig reaktionsformel för sönderfallet.')],
        '9.17': [('Skriv färdigt följande reaktionsformler.', 'Skriv färdigt reaktionsformeln.')],
        '9.23': [('Vilka partiklar skickas ut vid följande typer av radioaktivt sönderfall?', 'Vilka partiklar skickas ut vid sönderfallet?')],
        '9.39': [('Skriv reaktionsformler för följande sönderfall.', 'Skriv reaktionsformeln för sönderfallet.')],
        '9.50': [('Skriv färdigt reaktionsformlerna.', 'Skriv färdigt reaktionsformeln.')],
        '9.105': [('Skriv reaktionsformeln när följande nuklider sönderfaller med alfasönderfall.', 'Skriv reaktionsformeln när nukliden sönderfaller med alfasönderfall.')],
    },
    'ma1': {
        '2.690': [('Bestäm följande värden utan att rita grafen.', 'Räkna med formeln, utan att rita grafen.')],
        '2.741': [('Beräkna de båda värdena med hjälp av formeln', 'Räkna med hjälp av formeln')],
    },
    'matf1': {'1.672': [('Lös ekvationerna.', 'Lös ekvationen.')]},
    'mato1': {
        **{i: [('Beräkna gränsvärdena.', 'Beräkna gränsvärdet.')] for i in ('1.103', '1.1496', '1.1510')},
        **{i: [('Förenkla uttrycken', 'Förenkla uttrycket')] for i in ('1.1007', '1.1011', '1.1079', '1.1082', '1.1085')},
        **{i: [('Faktorisera uttrycken.', 'Faktorisera uttrycket.')] for i in ('1.1032', '1.1036')},
        **{i: [('Lös ekvationerna', 'Lös ekvationen')] for i in ('1.1038', '1.1039', '1.1041', '1.1042', '1.1043', '1.1045', '4.891', '4.901', '4.902')},
        '3.1561': [('Var och en av funktionerna är antingen växande eller avtagande i hela intervallet.', 'Funktionen är antingen växande eller avtagande i hela intervallet.')],
    },
    'mato2': {
        '1.80': [('Bestäm värdena utan att först bestämma \\(v\\).', 'Räkna utan att först bestämma \\(v\\).')],
        '2.78': [('<p>Ange båda asymptoternas ekvationer.</p>', '')],
        '4.91': [('skriv varje svar exakt på formen', 'skriv svaret exakt på formen')],
        '4.114': [('Skriv talen på polär form med argument i intervallet', 'Skriv talet på polär form med argumentet i intervallet')],
        '4.145': [('Lös andragradsekvationerna.', 'Lös andragradsekvationen.')],
        '4.196': [('För vart och ett av talen, bestäm realdel, imaginärdel och absolutbelopp.', 'Bestäm talets realdel, imaginärdel och absolutbelopp.')],
        '4.288': [('Skriv talen i polär form', 'Skriv talet i polär form')],
    },
}
# mellanvärden som såg felavrundade ut mot svaret (2025 och svaret 2 020), och två stela ord i facit och fråga
FACIT = {
    '4.1276': [(r'\approx1{,}08\cdot10^{3}\ \mathrm N', r'=1\,075\ \mathrm N')],
    '4.1286': [(r'\approx2{,}55\cdot10^{3}\ \mathrm N', r'\approx2\,546\ \mathrm N')],
    '5.792': [(r'\approx1{,}75\cdot10^{3}\ \mathrm m', r'\approx1\,746\ \mathrm m')],
    '6.368': [(r'\approx286\ \mathrm{N}', r'\approx286{,}4\ \mathrm{N}'), (r'\frac{286}{9{,}82}\approx29{,}1', r'\frac{286{,}4}{9{,}82}\approx29{,}2'),
              ('<p>Med oavrundade värden blir massan 29,2 kg.</p>', '')],
    '6.442': [(r'\approx101\,500\ \mathrm{Pa}', r'\approx101\,499\ \mathrm{Pa}')],
    '6.451': [(r'\approx90{,}6\ \mathrm{N}', r'\approx90{,}65\ \mathrm{N}'), (r'\frac{90{,}6}{1600}\approx0{,}0566', r'\frac{90{,}65}{1600}\approx0{,}0567')],
    '7.182': [('Bestäm metallens specifika värmekapacitet.', 'Bestäm blyets specifika värmekapacitet.')],
    '8.359': [(r'\approx2025\ \mathrm{N/C}', r'\approx2024{,}8\ \mathrm{N/C}')],
}
FALT = ('t', 'spelIntro', 'fraga', 'spelDelar', 'kgInstruktion')


def strangar(x, a, b, falt=None, var=FALT):
    if isinstance(x, str):
        return x.replace(a, b) if falt in var else x
    if isinstance(x, list):
        return [strangar(v, a, b, falt, var) for v in x]
    if isinstance(x, dict):
        return {n: strangar(v, a, b, n, var) for n, v in x.items()}
    return x


if __name__ == '__main__':
    for kurs, kort in BYT.items():
        k = Strangbyte(kurs)
        alla = {i: (par, FALT) for i, par in kort.items()}
        if kurs == 'fy1':
            alla.update({i: (par, ('t', 'spelIntro', 'fraga', 's', 'spelDelar')) for i, par in FACIT.items()})
        for i, (par, var) in alla.items():
            fore = k.kopia(i)
            ny = copy.deepcopy(fore)
            for a, b in par:
                ny2 = strangar(ny, a, b, None, var)
                if ny2 == ny and b not in str(ny).replace('\\\\', '\\'):
                    print('  hittades inte:', kurs, i, a)
                ny = ny2
            if ny != fore:
                k.byt(ny)
        k.spara('--skriv' in sys.argv)

    # med ekvationen i singular blev 1.1038 b ordagrant samma uppgift som 1.283, som får egna tal
    k = Kortbyte('mato1')
    q = copy.deepcopy(k.Q['1.283'])
    if q['rättSvar'] == [-3, 0, 3]:
        for a, b in [('x^3-9x', 'x^3-100x'), ('x^2-9', 'x^2-100'), ('(x-3)(x+3)', '(x-10)(x+10)'),
                     (r'x=0,\quad x=3,\quad x=-3', r'x=0,\quad x=10,\quad x=-10'), (r'\(x=-3,\ 0,\ 3\)', r'\(x=-10,\ 0,\ 10\)')]:
            q['t'], q['s'], q['ledtrad'] = (q[f].replace(a, b) for f in ('t', 's', 'ledtrad'))
        q['rättSvar'] = [-10, 0, 10]
        k.byt(q)
    k.spara('--skriv' in sys.argv)
