"""Ma3c: raka nivå 1-kort i tangenter, primitiva och integralberakning (2026-12-17).

Användaren om gränsvärden 2026-12-17: ”Många nivå 1 är lite svåra och vi behöver några rakt på enkla”. Samma mönster
finns i tre områden med en grundfärdighet: tangenter hade 5 nivå 1-kort mot 122 på nivå 2, primitiva 6 mot 52 och
integralberakning 10 mot 128. Nivå 2 innehöll kort som är en enda tillämpning av regeln (en primitiv funktion till
4x³ + 2x, ∫₀³ x² dx, tangenten till x² där x = 2). De flyttas till nivå 1 med samma metadata som övriga nivå 1-kort
(E, 1/0/0, arbetsinsats 1). Korten är utvalda för hand: heltalskoefficienter, högst två steg, inga verktygskort.

Tvärtom går 2.27 och 2.35 (bestäm punkterna där tangenten har en given lutning: derivera, lös, sätt in) till nivå 2.

Tillämpningsområdena (integral_tillampningar, extremvarde_modellering, linjar_optimering) har också få nivå 1-kort,
men där gäller användarbeslutet att tillämpningar ligger på minst nivå 2.

  python -X utf8 tools/mato1-niva1-grundfardigheter-2026-12-17.py [--skriv]
"""
import os
import sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TILL_1 = {
    'tangenter': ['3.857', '3.1033', '2.83', '2.79', '2.11', '2.75', '2.59', '2.93', '2.774', '2.406'],
    'primitiva': ['3.283', '3.126', '3.305', '3.307', '3.357', '3.745', '3.551', '3.727'],
    'integralberakning': ['3.846', '3.764', '3.839', '3.847', '3.886', '3.942', '3.964', '3.286'],
}
TILL_2 = {'tangenter': ['2.27', '2.35']}


def main():
    k = Kortbyte('mato1')
    for omr, ids in TILL_1.items():
        for uid in ids:
            q = k.kopia(uid)
            assert q['omr'] == omr and q['traningsniva'] in (1, 2), (uid, q['omr'], q['traningsniva'])
            assert not q.get('geogebra') and q.get('niva') == 'E', uid
            q.update(traningsniva=1, niva='E', poang='1/0/0', arbetsinsats=1)
            k.byt(q)
    for omr, ids in TILL_2.items():
        for uid in ids:
            q = k.kopia(uid)
            assert q['omr'] == omr and q['traningsniva'] in (1, 2), uid
            q.update(traningsniva=2, arbetsinsats=2)
            k.byt(q)
    aktuell = [k.nya.get(q['id'], q) for q in k.bank]
    for o in TILL_1:
        print(o, sorted(Counter(q['traningsniva'] for q in aktuell if q.get('omr') == o).items()))
    k.spara('--skriv' in sys.argv)


main()
