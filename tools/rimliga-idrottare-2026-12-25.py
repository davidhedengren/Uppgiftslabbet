r"""Kvalitetslyftet omgång 314: idrottskort jämförda med verkliga rekord och friktionstal.

- Fy1 3.128 och Ma3c 1.1641: tiderna klaras bara av de snabbaste herrarna, så "hon" blir "sprintern".
- Ma3c 3.331: 16 m/s är omöjligt för löpare, så korten handlar om cyklister.
- Fy1 4.442 och 4.578: glidande skidor har friktionstal under 0,1. Med 0,48 och 0,40 bromsar eller plogar åkaren.
- Ma1 4.812 och 4.186: två meningar som var svåra att läsa.

    python -X utf8 tools/rimliga-idrottare-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RADER = {
    'fy1': {
        '3.128': [('Vilken medelfart hade hon under loppet?', 'Vilken medelfart hade sprintern under loppet?'),
                  ('Hennes högsta fart under loppet var', 'Sprinterns högsta fart under loppet var'),
                  ('Hon håller inte toppfarten', 'Sprintern håller inte toppfarten')],
        '4.442': [('En skidåkare glider på horisontell snö med 14 m/s. Glidfriktionstalet är 0,48. '
                   'Hur långt glider åkaren innan den stannar?',
                   'En skidåkare åker med farten 14 m/s på horisontell snö och bromsar genom att ställa skidorna på tvären. '
                   'Glidfriktionstalet är då 0,48. Hur lång blir bromssträckan?')],
        '4.578': [('105 kg glider med konstant fart nedför', '105 kg plogar med konstant fart nedför')],
    },
    'ma1': {
        '4.186': [('Den kortaste kateten är 5, så den andra kateten är 12.', 'Om den kortaste kateten är 5 är den andra kateten 12.')],
        '4.812': [(r'På en karta bor två vänner i punkterna \((-4,\ 6)\) och \((8,\ 2)\) och vill mötas mitt emellan.',
                   r'Två vänner bor i punkterna \((-4,\ 6)\) och \((8,\ 2)\) på en karta. De vill mötas mitt emellan.')],
    },
    'mato1': {
        '1.1641': [('hur långt hon har sprungit', 'hur långt sprintern har sprungit'),
                   ('Uppskatta hennes hastighet', 'Uppskatta sprinterns hastighet')],
        '3.331': [('Två löpare startar', 'Två cyklister startar'),
                  ('Hur långt har var och en av löparna sprungit efter 6 s?', 'Hur långt har var och en av cyklisterna kört efter 6 s?'),
                  ('den första löparen', 'den första cyklisten'), ('den andra löparen', 'den andra cyklisten'),
                  ('Båda har sprungit 60 m.', 'Båda har kört 60 m.')],
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            andrat = ersatt(q, par)
            if (kurs, id_) == ('mato1', '3.331') and q['svarEtiketter'] != ['cyklist 1', 'cyklist 2']:
                q['svarEtiketter'] = ['cyklist 1', 'cyklist 2']
                andrat = True
            if andrat:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
