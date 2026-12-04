"""Fy1 stråldoser: viktfaktorer ur frågetexten till kgInstruktion (användarbeslut 2026-12-04).

Viktfaktorn för gamma-, beta- och röntgenstrålning (1), alfastrålning och tunga kärnor (20) är tabellvärden som eleven
slår upp, så de står bara i kgInstruktion (regeln om tabellvärden 2026-11-23). Där strålslaget inte stod i texten
skrivs det ut. Kvar i frågan står viktfaktorer som är uppgiftens egna data: neutroner (energiberoende, 9.181, 9.89),
protoner (9.366, 9.371, 9.385), kosmisk strålning (9.381), strålning utan angivet slag (9.386) och viktfaktorn som
söks (9.90 d, 9.176). python tools/sprak/fy1_viktfaktor_2026-12-04.py [--skriv]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from objektredigering import Andringar  # noqa: E402

G = 'Gammastrålning har viktfaktorn 1.'
A = 'Alfastrålning har viktfaktorn 20.'
GA = 'Viktfaktorn är 1 för gammastrålning och 20 för alfastrålning.'
# id: ([(gammal, ny)] i t, spelIntro och delkortens t/fraga, kgInstruktion, {etikett: kgInstruktion} eller 'alla')
R = {
    '9.159': ([(' Strålningens viktfaktor är 1.', '')], G, None),
    '9.170': ([(' Strålningens viktfaktor är 1.', '')], G, None),
    '9.174': ([(' Strålningens viktfaktor är 1.', '')], G, None),
    '9.160': ([(' Strålningens viktfaktor är 20.', '')], A, None),
    '9.172': ([(' Strålningens viktfaktor är 20.', '')], A, None),
    '9.177': ([(' Strålningens viktfaktor är 20.', '')], A, None),
    '9.161': ([('den ekvivalenta dosen 4,5 mSv. Strålningens viktfaktor är 1.', 'den ekvivalenta dosen 4,5 mSv från gammastrålning.')], G, None),
    '9.162': ([('den ekvivalenta dosen 10 mSv. Strålningens viktfaktor är 20.', 'den ekvivalenta dosen 10 mSv från alfastrålning.')], A, None),
    '9.15': ([(' Viktfaktorerna är 1 för gamma och 20 för alfa.', ''), (' Viktfaktorerna är 1 respektive 20.', '')], GA, {'a': GA}),
    '9.44': ([(' Strålningens viktfaktor är 1.', ''), (' Viktfaktorn är 1.', '')], G, {'b': G}),
    '9.89': ([('Viktfaktorerna är 1, 10 respektive 20.', 'Neutronstrålningen har viktfaktorn 10.'),
              ('Gamma, neutroner och alfa har viktfaktorerna 1, 10 respektive 20. Vilket strålslag ger',
               'Neutronstrålning har viktfaktorn 10. Vilket av strålslagen gamma, neutroner och alfa ger')], GA, {'a': GA, 'b': GA}),
    '9.90': ([('2,5 mGy gamma med viktfaktorn 1.', '2,5 mGy gammastrålning.'),
              ('8,0 mSv ekvivalent dos från beta med viktfaktorn 1.', '8,0 mSv ekvivalent dos från betastrålning.'),
              ('0,30 mGy alfa med viktfaktorn 20.', '0,30 mGy alfastrålning.')],
             'Viktfaktorn är 1 för gamma- och betastrålning och 20 för alfastrålning.',
             {'a': G, 'b': 'Betastrålning har viktfaktorn 1.', 'c': A}),
    '9.178': ([(' Viktfaktorn är 1.', '')], G, None),
    '9.180': ([('Alfastrålningens viktfaktor är 20. Vilken absorberad dos i mGy ger', 'Vilken absorberad dos i mGy av alfastrålning ger')], A, None),
    '9.182': ([(' Viktfaktorerna är 1 för gamma och 20 för alfa.', '')], GA, None),
    '9.95': ([(' Viktfaktorerna är 1 respektive 20.', ''), (' Viktfaktorn är 1.', ''), (' Viktfaktorn är 20.', '')], GA, {'a': G, 'b': A, 'c': GA}),
    '9.186': ([(' Viktfaktorerna är 20 för alfa och 1 för gamma.', '')], GA, None),
    '9.189': ([(' Viktfaktorerna är 20 för alfa och 1 för gamma.', '')], GA, None),
    '9.367': ([('Strålningens viktfaktor är 20 och varje sönderfall ger', 'Radon-222 är en alfastrålare, och varje sönderfall ger')], A, None),
    '9.384': ([('Strålningens viktfaktor är 20 och varje sönderfall ger', 'Radium-226 är en alfastrålare, och varje sönderfall ger')], A, None),
    '9.375': ([(' Viktfaktorn är 20.', '')], A, {'b': A}),
    '9.374': ([(' Viktfaktorn är 1.', '')], G, {'a': G}),
    '9.376': ([('Den ekvivalenta dosen är 2,00 Sv och viktfaktorn är 20.', 'Den ekvivalenta dosen är 2,00 Sv.')],
              'Tunga kärnor som kvävekärnor har viktfaktorn 20.', None),
    '9.377': ([(' Viktfaktorn är 1.', '')], 'Röntgenstrålning har viktfaktorn 1.', None),
    '9.378': ([(' Viktfaktorn är 1.', '')], G, {'b': G}),
    '9.379': ([(' Viktfaktorn är 1.', '')], G, None),
    '9.387': ([('Viktfaktorn är 1.', 'Strålningen består av beta- och gammastrålning.')],
              'Beta- och gammastrålning har viktfaktorn 1.', None),
}


def lagg_kg(o, text):
    g = o.get('kgInstruktion') or ''
    if text not in g:
        o['kgInstruktion'] = (g + ' ' + text).strip() if g else text


def main():
    a = Andringar('fy1')
    for id_, (ers, kg, dkg) in R.items():
        u = a.obj(id_)
        falt = [(u, 't'), (u, 'spelIntro')] + [(d, k) for d in u.get('spelDelar') or [] for k in ('t', 'fraga')]
        for gam, ny in ers:
            traff = 0
            for o, k in falt:
                if isinstance(o.get(k), str) and gam in o[k]:
                    o[k] = o[k].replace(gam, ny); traff += 1
            assert traff, (id_, gam)
        for o, k in falt:
            assert not (isinstance(o.get(k), str) and k != 'fraga' and False)
        lagg_kg(u, kg)
        for d in u.get('spelDelar') or []:
            if dkg and d.get('etikett') in dkg:
                lagg_kg(d, dkg[d['etikett']])
        a.satt(u)
    print(a.antal, 'uppgifter', a.spara('--skriv' in sys.argv), 'objekt' + (' skrivna' if '--skriv' in sys.argv else ' (torrkörning)'))


if __name__ == '__main__':
    main()
