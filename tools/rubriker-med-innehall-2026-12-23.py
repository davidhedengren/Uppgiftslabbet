# Omgång 73: rubriker i facit som bara sade "Lägg ihop", "Skillnaden", "Sätt in" eller "Lös"
# säger nu vad som läggs ihop, jämförs eller löses.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte


def lika(ids, text):
    return {i: text for i in ids.split()}


ENERGI = 'Lägg ihop energierna'
NY = {
    'fy1': {
        **lika('7.14 7.15 7.21 7.23 7.99 7.25 7.26 7.46 7.108 7.50 7.191 7.192 7.199 7.203 7.209 7.222 7.268 7.269 7.271 7.272', ENERGI),
        **lika('3.874 3.733 3.830', 'Lägg ihop delsträckorna'),
        '3.230': 'Skillnaden i tid', '3.162': 'Skillnaden i reaktionstid', '3.147': 'Skillnaden i sträcka',
        '3.58': 'Summan av den geometriska serien',
        '3.72': 'Kvoten mellan falltiderna', '3.83': 'Kvoten mellan sträckorna', '3.248': 'Kvoten mellan sträcka och avstånd',
        '3.153': 'Den andra bollen måste kastas innan den första har landat',
        '4.395': 'Samma acceleration för båda klossarna',
        '4.568': 'Summera krafterna åt vänster på den undre lådan',
        '4.703': 'Kvoten mellan massorna', '4.315': r'Kombinera ekvationerna: \(F=150\tan28^\circ\)',
        '5.294': 'Lägg ihop lägesenergin och förlusten', '5.62': 'Lägg ihop lägesenergin och förlusten',
        '5.130': 'Pröva med siffror', '5.219': 'Lägg ihop arbetena', '5.218': 'Lägg ihop de tre termerna',
        '5.493': 'Lägg ihop energiändringarna', '5.494': 'Lägg ihop energiändringarna', '5.546': 'Lägg ihop de tre termerna',
        '5.248': 'Dividera ekvationerna och dra roten ur',
        '5.846': 'Skillnaden i rörelseenergi',
        '3.376': ['Kvoten mellan tiderna', 'Kvoten mellan sträckorna'],
        '4.1237': 'Kvoten mellan krafterna', '4.1384': 'Kvoten mellan krafterna',
        '6.716': 'Kvoten mellan trycken', '9.326': 'Kvoten mellan krafterna', '9.431': 'Kvoten mellan krafterna',
        '9.229': 'Skillnaden i antal neutroner', '9.237': 'Skillnaden i bindningsenergi', '9.577': 'Skillnaden i våglängd',
        '8.770': 'Strömmens ökning', '8.777': 'Spänningens minskning',
    },
    'fy2': {
        '2.436': 'Skillnaden i tid', '2.491': 'Skillnaden i period', '6.373': 'Skillnaden i tid',
        '2.495': 'Kvoten mellan tyngdaccelerationerna', '6.363': 'Kvoten mellan rörelseenergierna',
    },
    'ma1': {
        '1.149': 'Skillnaden mellan areorna', '1.401': 'Skillnaden i pris', '1.946': 'Skriv ihop ekvationen',
        '1.1110': 'Lägg ihop vågräta och lodräta stickor',
        '3.40': 'Räkna ut kapitalet efter 5 år', '3.162': 'Räkna ut priset', '3.165': 'Räkna ut värdet efter tre år',
        '3.83': 'Skillnaden i ränta', '3.173': 'Skillnaden mellan kontona', '3.542': 'Skillnaden i ränta',
        '4.13': 'Skillnaden i omkrets', '4.401': 'Skillnaden mellan diagonalerna',
        **lika('4.547 4.583', 'Lägg ihop areorna'), '4.548': 'Lägg ihop väggarnas areor',
        **lika('4.587 4.711', 'Lägg ihop volymerna'), '4.733': 'Lägg ihop de raka delarna och bågen',
        '5.489': 'Skillnaden i antal olyckor', '6.141': r'Sätt in \(k\) och \(M_0\)', '7.76': 'Skillnaden i volym',
        '7.111': 'Lägg ihop de avrundade talen', '7.166': 'Skillnaden i kostnad', '7.224': 'Skillnaden i pris',
        '0.842': 'Lägg ihop priserna', '0.1030': 'Skillnaden i antal lärare', '0.1039': 'Skillnaden i kostnad',
        '3.681': 'Lägg ihop de två insättningarna', '1.1872': 'Skillnaden mellan formlerna',
        '0.800': 'Skriv formeln', '0.287': 'Räkna från vänster till höger',
    },
    'matf1': {
        '2.172': 'Faktorisera andragradsekvationen', '3.241': 'Lägg ihop integralerna', '1.546': 'Addera koefficienterna',
        '1.768': 'Subtrahera utvecklingarna', '2.665': 'Addera talen', '2.683': 'Subtrahera resterna',
        '2.588': 'Faktorisera uttrycket', '4.629': 'Faktorisera och använd nollproduktmetoden',
        '4.634': 'Dra roten ur båda leden', '4.649': 'Den homogena delen dör ut', '4.651': 'Lös ekvationssystemet',
        '4.683': 'Tangenten ligger under kurvan',
    },
    'mato1': {
        '1.02': 'Subtrahera funktionsvärdena', **lika('1.149 1.177', 'Addera funktionsvärdena'),
        '1.252': 'Utveckla kvadraten', **lika('1.438 1.470', r'Bryt ut \(x\)'),
        **lika('2.81 2.96', 'Sätt in i ändringskvoten'), '2.254': 'Lägg ihop derivatorna', '3.199': 'Sätt in integralernas värden',
        '1.444': 'Nämnaren får inte vara noll', '2.608': 'Derivera båda funktionerna', '2.813': 'Derivera båda funktionerna',
        '2.1318': r'Sätt in \(f(3)=2^3=8\)', '2.1483': 'Subtrahera derivatan från funktionen',
        '4.825': 'Kvoten mellan baserna är kvoten mellan areorna', '4.880': 'Subtrahera värdena',
        '4.887': 'Produktens tecken', '2.1839': 'Skillnaden mot derivatan',
        **lika('2.1872 2.1880', 'Derivatans tecken mellan nollställena'),
    },
    'mato2': {
        '4.520': 'Addera potenserna', '1.697': 'Uttrycket ska vara definierat', '2.704': r'Lös \(\tan v=1\)',
        '2.705': 'Funktionens värden', '2.716': 'Sätt in omskrivningen i ekvationen',
    },
}
TOMMA = {'Lös', 'Sätt in', 'Addera', 'Subtrahera', 'Multiplicera', 'Dividera', 'Utveckla', 'Beräkna', 'Faktorisera', 'Kombinera',
         'Tecken', 'Värden', 'Lägg ihop', 'Kvoten', 'Skillnaden', 'Skillnad', 'Addera dem', 'Beräkna uttrycket', 'Ekvationen blir',
         'Formeln', 'Varför', 'Villkor', 'Summera', 'Derivera båda', 'Sätt ihop', 'Värdet'}
RUB = re.compile(r'(<p class="facit-rubrik">)([^<]*)(</p>)')


def main(skriv, ex):
    for kurs, val in NY.items():
        k = Kortbyte(kurs)
        for uid, ny in val.items():
            q = k.kopia(uid)
            anvand = {'n': 0}

            def rubrik(s, start=0):
                n = [start]

                def f(m):
                    if m.group(2).strip() not in TOMMA:
                        return m.group(0)
                    t = ny if isinstance(ny, str) else ny[min(n[0], len(ny) - 1)]
                    n[0] += 1
                    anvand['n'] += 1
                    return m.group(1) + t + m.group(3)
                return RUB.sub(f, s)

            q['s'] = rubrik(q['s'])
            nr = 0
            for d in q.get('spelDelar') or []:
                if isinstance(d.get('s'), str):
                    fore = anvand['n']
                    d['s'] = rubrik(d['s'], nr)
                    nr += anvand['n'] - fore
            if anvand['n']:
                k.byt(q)
                if ex:
                    print(kurs, uid, re.findall(r'facit-rubrik">([^<]*)<', q['s']))
            elif ex:
                print('INGET', kurs, uid)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--ex' in sys.argv)
