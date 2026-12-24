r"""Kvalitetslyftet omgång 235: fysikfrågorna frågar direkt efter tid, sträcka och höjd.

"Bestäm accelerationsfasens tid." är nu "Hur länge accelererar löparen?". En kraft uträttar arbete, den "gör" det inte.

    python -X utf8 tools/fraga-direkt-efter-tiden-2026-12-24.py [--skriv]
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

KORT = {
    'fy1': {
        '2.10': [('Beräkna antalet sekunder under exakt 17 sådana år.', 'Hur många sekunder är exakt 17 sådana år?')],
        '3.30': [('Bestäm tiden till vattenytan.', 'Hur lång tid tar det innan stenen når vattenytan?')],
        '3.47': [('Bestäm höjdökningen från utkastpunkten till högsta punkten.', 'Hur långt över utkastpunkten når bollen?')],
        '3.66': [('Bestäm accelerationsfasens tid.', 'Hur länge accelererar löparen?'),
                 ('Bestäm sträckan under accelerationsfasen.', 'Hur långt springer löparen under accelerationen?'),
                 ('Bestäm hela loppets tid.', 'Hur lång tid tar hela loppet?')],
        '3.68': [('Bestäm accelerationsfasens tid.', 'Hur länge ökar hissens fart?'),
                 ('Bestäm sträckan under accelerationsfasen.', 'Hur långt åker hissen medan farten ökar?'),
                 ('Bestäm hela färdsträckan.', 'Hur långt åker hissen totalt?'),
                 ('Bestäm hela färdtiden.', 'Hur lång tid tar hela färden?')],
        '3.73': [('Bestäm tiden för att nå 65 m/s.', 'Hur lång tid tar det att nå 65 m/s?'),
                 ('Bestäm den sträcka som krävs för 65 m/s.', 'Hur lång sträcka behövs för att nå 65 m/s?'),
                 ('Bestäm farten vid 800 m.', 'Vilken fart har planet efter 800 m?')],
        '3.74': [('Bestäm tiden.', 'Hur länge accelererar motorcykeln?'), ('Bestäm slutfarten.', 'Vilken fart har motorcykeln efter accelerationen?')],
        '3.87': [('Bestäm höjdökningen över balkongen.', 'Hur högt över balkongen når bollen?'),
                 ('Bestäm största höjden över marken.', 'Hur högt över marken når bollen?')],
        '3.88': [('Bestäm tiden i kontakt med strängen i ms.', 'Hur många millisekunder har pilen kontakt med strängen?')],
        '3.234': [('Bestäm tiden för färden dit och tillbaka.', 'Hur lång tid tar det att gå dit och tillbaka?')],
        '3.106': [('Bestäm höjdökningen från starten till', 'Hur många meter stiger drönaren från starten till')],
        '3.118': [('Bestäm tiden till högsta punkten.', 'Hur lång tid tar det innan bollen når sin högsta punkt?'),
                  ('Bestäm högsta höjden över marken.', 'Hur högt över marken når bollen?'),
                  ('Bestäm tiden till marken.', 'Hur lång tid efter kastet når bollen marken?')],
        '3.149': [('Bestäm tiden för starten.', 'Hur lång tid tar det innan planet lyfter?'),
                  ('Bestäm nödvändig startsträcka.', 'Hur lång startsträcka behöver planet?')],
        '3.158': [('Bestäm tiden fram till 24 m/s.', 'Hur lång tid tar det innan bilen når 24 m/s?'),
                  ('Bestäm sträckan fram till 24 m/s.', 'Hur långt kör bilen innan den når 24 m/s?'),
                  ('Bestäm tiden för att färdas totalt 230 m från starten.', 'Hur lång tid tar de första 230 metrarna från starten?')],
        '3.170': [('Bestäm tiden tills bollarna möts.', 'Hur lång tid tar det innan bollarna möts?'),
                  ('Bestäm möteshöjden över marken.', 'Hur högt över marken möts bollarna?')],
        '3.193': [('Bestäm farten efter att accelerationsfasen är slut.', 'Vilken fart har sprintern under resten av loppet?')],
        '3.210': [('Bestäm tiden när vagnen vänder.', 'När vänder vagnen?')],
        '3.214': [('Bestäm kontakttiden.', 'Hur länge varar kontakten?')],
        '3.220': [('Bestäm tiden till högsta punkten.', 'Hur lång tid tar det innan bollen når sin högsta punkt?')],
        '3.225': [(r'Bestäm startskillnaden \(v_A-v_B\).', r'Hur stor var skillnaden \(v_A-v_B\) mellan farterna från början?')],
        '3.226': [(r'Bestäm startskillnaden \(v_B-v_A\).', r'Hur stor var skillnaden \(v_B-v_A\) mellan farterna från början?')],
        '4.168': [('Bestäm tiden till nedre kanten.', 'Hur lång tid tar det innan klossen når nedre kanten?')],
        '4.169': [('Bestäm höjdökningen under de första 3,0 s.', 'Hur högt har lasten lyfts efter 3,0 s?')],
        '4.240': [('Bestäm höjdökningen under hela rörelsen.', 'Hur högt lyfts lasten totalt?')],
        '4.284': [('Bestäm tiden tills vikten når golvet.', 'Hur lång tid tar det innan vikten når golvet?')],
        '7.50': [('Bestäm den totala energi som måste transporteras bort.', 'Hur mycket energi måste kylskåpet föra bort?'),
                 ('Bestäm tiden.', 'Hur lång tid tar det?')],
    },
    'fy2': {
        '1.63': [('Bestäm tiden till högsta punkten och raketens största höjd.',
                  'Efter hur lång tid är raketen som högst, och hur högt är det?')],
        '4.49': [('Bestäm tiden som elektronerna är mellan plattorna.', 'Hur länge är elektronerna mellan plattorna?')],
    },
}

ARBETE = [('Hur stort arbete gör ', 'Hur stort arbete uträttar '), ('Musklerna gör arbete', 'Musklerna uträttar arbete'),
          ('Tyngdkraften gör arbete', 'Tyngdkraften uträttar arbete')]

if __name__ == '__main__':
    for kurs, kort in KORT.items():
        k = Kortbyte(kurs)
        for id_ in [i for i, q in k.Q.items() if not q.get('historisk')]:
            par = [p for p in ARBETE if p[0] in json.dumps(k.Q[id_], ensure_ascii=False)]
            if par:
                q = k.kopia(id_)
                ersatt(q, par)
                k.byt(q)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ersatt(q, par)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
