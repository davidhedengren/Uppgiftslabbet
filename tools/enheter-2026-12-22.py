"""Modeller med verkliga sammanhang får enheter i frågan och i svaret (kvalitetslyftet, omgång 14, 2026-12-22).

    python -X utf8 tools/enheter-2026-12-22.py [--skriv]

Varje byte anges som (fält, gammalt, nytt). Fältet 'fraga' är kortets text, inledning och delfrågor,
'facit' är alla facit och 'ledtrad' alla ledtrådar. Ett byte som redan är gjort hoppas över.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

FALT = {'fraga': ('t', 'spelIntro', 'fraga'), 'facit': ('s',), 'ledtrad': ('ledtrad',)}

BYTEN = {
    'mato2': {
        '1.129': [('fraga', 'varierar periodiskt enligt grafen.</p>', 'varierar periodiskt enligt grafen. Tiden \\(t\\) mäts i minuter och höjden i meter.</p>'),
                  ('facit', '<strong>Svar:</strong> 4 h.', '<strong>Svar:</strong> 4 minuter.')],
        '1.169': [('ledtrad', 'varierar sinus eller cosinus i modellen?', 'varierar sinus i modellen?')],
        '1.493': [('fraga', '<p>Vattennivån modelleras av</p>', '<p>Vattennivån i en hamn är \\(h(t)\\) meter vid tiden \\(t\\) timmar, där</p>'),
                  ('facit', '<strong>Svar:</strong> \\(t=7\\).', '<strong>Svar:</strong> \\(t=7\\) timmar.')],
        '1.495': [('fraga', '<p>En signal modelleras av</p>', '<p>Styrkan hos en signal modelleras av funktionen nedan, där \\(t\\) är tiden i minuter.</p>'),
                  ('facit', '<strong>Svar:</strong> 90 tidsenheter.', '<strong>Svar:</strong> 90 minuter.')],
        '1.499': [('fraga', '<p>Trycket modelleras av</p>', '<p>Trycket i en ledning är \\(p(t)\\) kPa efter \\(t\\) sekunder, där</p>'),
                  ('fraga', 'är trycket större än 80?', 'är trycket större än 80 kPa?'),
                  ('facit', 'Trycket är större än 80 när', 'Trycket är större än 80 kPa när')],
        '2.489': [('fraga', '\\(N(t)=1000e^{0{,}2t}\\).', '\\(N(t)=1000e^{0{,}2t}\\), där \\(t\\) är tiden i år.'),
                  ('facit', 'individer per tidsenhet', 'individer per år')],
        '2.490': [('fraga', '<p>Temperaturen modelleras av \\(T(t)=20+60e^{-0{,}1t}\\) °C.', '<p>Temperaturen i en kopp te är \\(T(t)=20+60e^{-0{,}1t}\\) °C efter \\(t\\) minuter.'),
                  ('facit', '°C per tidsenhet', '°C per minut')],
        '3.123': [('fraga', '<p>En partikels hastighet är</p>', '<p>En partikel har hastigheten \\(v(t)\\) m/s efter \\(t\\) sekunder, där</p>'),
                  ('facit', '9 längdenheter', '9 m'), ('facit', '11 längdenheter', '11 m')],
        '3.139': [('fraga', '<p>En partikels hastighet ges av</p>', '<p>En partikel har hastigheten \\(v(t)\\) m/s efter \\(t\\) sekunder, där</p>'),
                  ('facit', '\\(\\frac43\\) längdenheter', '\\(\\frac43\\) m'), ('facit', '4 längdenheter', '4 m')],
        '3.533': [('fraga', 'mg/l för \\(t\\ge0\\).', 'mg/l för \\(t\\ge0\\), där \\(t\\) är tiden i timmar.'),
                  ('facit', 'cirka 2,2 h.', 'cirka 2,2 timmar.')],
        '3.535': [('fraga', 'för \\(t\\ge0\\).', 'för \\(t\\ge0\\), där \\(t\\) är tiden i timmar.'),
                  ('facit', 'Effekten är störst för \\(t=4\\).', 'Effekten är störst efter 4 timmar.')],
        '3.536': [('fraga', 'En läkemedelshalt modelleras av \\(C(t)=20t^2e^{-0{,}6t}\\) för \\(t\\ge0\\).', 'Halten av ett läkemedel i blodet är \\(C(t)=20t^2e^{-0{,}6t}\\) mg/l efter \\(t\\) timmar, där \\(t\\ge0\\).'),
                  ('fraga', 'halten är större än 15.', 'halten är större än 15 mg/l.'),
                  ('facit', '<strong>Svar:</strong> Halten är störst för \\(t\\approx3{,}33\\). Den är större än 15 från \\(t\\approx1{,}27\\) till \\(t\\approx6{,}93\\), alltså i cirka 5,67 tidsenheter.',
                   '<strong>Svar:</strong> Halten är störst efter cirka 3,33 timmar. Den är större än 15 mg/l från \\(t\\approx1{,}27\\) till \\(t\\approx6{,}93\\), alltså i cirka 5,67 timmar.')],
        '4.334': [('ledtrad', 'Vilka reella nollställen visar grafen?', 'Vilka reella nollställen ser du om du ritar grafen?')],
    },
    'mato1': {
        '2.04': [('fraga', '<p>En bakteriekultur kan beskrivas med funktionen</p>', '<p>Antalet bakterier i en odling efter \\(t\\) timmar är</p>'),
                 ('fraga', 'Vilken procentuell ökning motsvarar tillväxtfaktorn?', 'Med hur många procent ökar antalet varje timme?'),
                 ('ledtrad', 'ökningen per tidsenhet', 'ökningen per timme')],
        '2.76': [('fraga', 'En population följer modellen \\(P(t)=Ce^{kt}\\).', 'En population följer modellen \\(P(t)=Ce^{kt}\\), där \\(t\\) är tiden i år.'),
                 ('fraga', 'individer per tidsenhet', 'individer per år'),
                 ('facit', 'cirka 5,55 tidsenheter', 'cirka 5,55 år')],
        '2.240': [('fraga', '\\(P(t)=1200\\cdot1{,}18^t\\).', '\\(P(t)=1200\\cdot1{,}18^t\\), där \\(t\\) är tiden i år.'),
                  ('fraga', 'individer per tidsenhet', 'individer per år'),
                  ('facit', 'cirka 2,5 tidsenheter', 'cirka 2,5 år')],
        '2.721': [('fraga', 'Mängden av ett radioaktivt ämne beskrivs av \\(N(t)=120e^{-0{,}05t}\\). Vid en viss tidpunkt är \\(N(t)=60\\).',
                   'Mängden av ett radioaktivt ämne är \\(N(t)=120e^{-0{,}05t}\\) mg efter \\(t\\) dygn. Vid en viss tidpunkt finns 60 mg kvar.'),
                  ('facit', '\\(-3\\) per tidsenhet', '\\(-3\\) mg per dygn')],
        '2.733': [('fraga', '\\(P(t)=200e^{0{,}1t}\\).', '\\(P(t)=200e^{0{,}1t}\\), där \\(t\\) är tiden i år.')],
        '2.734': [('fraga', '\\(P(t)=150e^{0{,}2t}\\).', '\\(P(t)=150e^{0{,}2t}\\), där \\(t\\) är tiden i år.'),
                  ('facit', '3,47 tidsenheter', '3,47 år')],
        '3.197': [('fraga', 'En populations storlek beskrivs av \\(P(t)=t^3-9t^2+24t+5\\) på intervallet \\(0\\le t\\le6\\).',
                   'En population består av \\(P(t)=t^3-9t^2+24t+5\\) tusen individer efter \\(t\\) år, där \\(0\\le t\\le6\\).'),
                  ('facit', 'Det största värdet är 41, för \\(t=6\\). Det minsta är 5, för \\(t=0\\).',
                   'Det största värdet är 41 tusen individer, för \\(t=6\\). Det minsta är 5 tusen, för \\(t=0\\).'),
                  ('ledtrad', 'Vilka ytterligare x-värden kan', 'Vilka fler värden på \\(t\\) kan')],
        '3.260': [('fraga', 'Hastigheten är 2 vid start, 5 vid \\(t=3\\) och 2 vid \\(t=6\\). Bestäm båtens medelhastighet under de 6 tidsenheterna.',
                   'Hastigheten är 2 m/s vid start, 5 m/s efter 3 sekunder och 2 m/s efter 6 sekunder. Bestäm båtens medelhastighet under de 6 sekunderna.'),
                  ('facit', '<strong>Svar:</strong> 3,5<', '<strong>Svar:</strong> 3,5 m/s<')],
        '3.270': [('fraga', 'Deras hastigheter är \\(v_1(t)=t+2\\) och \\(v_2(t)=t^2\\) för \\(0\\le t\\le2\\).',
                   'Deras hastigheter i m/s är \\(v_1(t)=t+2\\) och \\(v_2(t)=t^2\\) för \\(0\\le t\\le2\\), där \\(t\\) är tiden i sekunder.'),
                  ('facit', '<strong>Svar:</strong> 3,33<', '<strong>Svar:</strong> 3,33 m<')],
        '3.383': [('fraga', 'En behållares fyllnadsgrad modelleras av \\(F(t)=-2t^3+15t^2+12\\) för \\(0\\le t\\le 5\\).',
                   'Under en påfyllning innehåller en tank \\(F(t)=-2t^3+15t^2+12\\) liter vatten efter \\(t\\) minuter, där \\(0\\le t\\le 5\\).'),
                  ('facit', 'Det största värdet är 137, för \\(t=5\\).', 'Det största värdet är 137 liter, för \\(t=5\\).')],
        '3.454': [('fraga', '<p>En läkemedelskoncentration modelleras av</p>', '<p>Koncentrationen av ett läkemedel i blodet är \\(C(t)\\) mg/l efter \\(t\\) timmar, där</p>'),
                  ('fraga', '(1-0,4t)', '(1-0{,}4t)'),
                  ('facit', 'a) \\(t=2{,}5\\) &nbsp; b) 4,60<', 'a) efter 2,5 timmar &nbsp; b) 4,60 mg/l<')],
        '3.460': [('fraga', '<p>Temperaturen i en ugn modelleras under \\(0\\le t\\le 8\\) av \\(T(t)=-0{,}5t^3+4t^2+20\\).</p>',
                   '<p>Ett vattenbad värms upp och får sedan svalna. Temperaturen är \\(T(t)=-0{,}5t^3+4t^2+20\\) °C efter \\(t\\) timmar, där \\(0\\le t\\le 8\\).</p>'),
                  ('facit', 'a) 20, b) 57,93', 'a) 20 °C, b) 57,93 °C')],
        '3.522': [('fraga', 'Bollens höjd över marken kan modelleras med \\(h(t)=-4{,}9t^2+18{,}5t+1{,}8\\).',
                   'Bollens höjd över marken är \\(h(t)=-4{,}9t^2+18{,}5t+1{,}8\\) meter efter \\(t\\) sekunder.')],
    },
    'matf1': {
        '4.52': [('fraga', '<p>En kopp kaffe har temperaturen 80 °C när den ställs i ett rum som håller 20 °C. Temperaturen \\(T(t)\\) i kaffet följer modellen</p>',
                  '<p>En kopp kaffe har temperaturen 80 °C när den ställs i ett rum som håller 20 °C. Temperaturen \\(T(t)\\) °C efter \\(t\\) minuter följer modellen</p>'),
                 ('facit', 'Efter cirka 6,9 min.', 'Efter cirka 6,9 minuter.')],
        '4.661': [('fraga', '{1+11e^{-0{,}2t}}\\).', '{1+11e^{-0{,}2t}}\\), där \\(t\\) är tiden i år.')],
    },
    'ma1': {
        '6.07': [('fraga', 'En behållare innehåller 240 liter. Modellen \\(V(t)=240-12t\\) används', 'En behållare innehåller 240 liter och töms. Modellen \\(V(t)=240-12t\\), där \\(V\\) är volymen i liter efter \\(t\\) minuter, används')],
        '6.54': [('fraga', 'En tank modelleras med \\(V(t)=180-15t\\).', 'Volymen i en tank är \\(V(t)=180-15t\\) liter efter \\(t\\) minuter.')],
    },
}


def noder(q):
    yield q
    yield from q.get('spelDelar') or []


def main(skriv):
    for kurs, kort in BYTEN.items():
        k = Strangbyte(kurs)
        antal = 0
        for id_, byten in kort.items():
            q = k.kopia(id_)
            for falt, gammalt, nytt in byten:
                gjort = traffar = 0
                for nod in noder(q):
                    for f in FALT[falt]:
                        text = nod.get(f)
                        if not isinstance(text, str):
                            continue
                        if nytt in text:
                            gjort += 1
                        elif gammalt in text:
                            nod[f] = text.replace(gammalt, nytt)
                            traffar += 1
                assert traffar or gjort, (kurs, id_, falt, gammalt)
                antal += traffar
            kvar = [f for nod in noder(q) for f in ('t', 'spelIntro', 'fraga', 's', 'ledtrad')
                    if isinstance(nod.get(f), str) and ('tidsenhet' in nod[f] or 'längdenhet' in nod[f])]
            if kvar:
                print('  enhet kvar:', kurs, id_, kvar)
            k.byt(q)
        k.spara(skriv)
        print(kurs, len(kort), 'kort,', antal, 'fält')


if __name__ == '__main__':
    main('--skriv' in sys.argv)
