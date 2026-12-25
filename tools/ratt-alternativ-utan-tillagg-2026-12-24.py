r"""Kvalitetslyftet omgång 243: det rätta alternativet har inget tillägg som de felaktiga saknar.

"Från minuspolen mot pluspolen, alltså mot strömriktningen." stod bland alternativ utan förklarande tillägg. Förklaringen
hör hemma i kommentaren och facit. Alternativen har nu samma form.

    python -X utf8 tools/ratt-alternativ-utan-tillagg-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

ALT = {
    'fy1': {
        '4.836': [('Väggens kraft på Ali, bort från väggen', 'Väggens kraft på Ali')],
        '5.853': [('Inre energi (värme) i bromsarna, hjulen och omgivningen', 'Inre energi i bromsar, hjul och omgivning')],
        '5.783': [('Inget arbete, 0 J', 'Inget arbete')],
        '6.762': [('0 K, alltså −273 °C', '−273 °C'), ('Volymen kan aldrig bli noll vid någon tänkbar temperatur', 'Det finns ingen sådan temperatur')],
        '7.263': [('Den är oförändrad, 0 °C', 'Den är oförändrad')],
        '8.386': [('Från minuspolen mot pluspolen, alltså mot strömriktningen.', 'Från minuspolen mot pluspolen.')],
        '8.509': [('F, alltså oförändrad.', 'F.')],
    },
    'fy2': {
        '3.489': [('Farten ändras inte, bara riktningen', 'Farten ändras inte')],
        '5.54c': [('Den vita, heta stjärnan', 'Den vita stjärnan')],
        '5.381': [('Banan måste ligga nästan i vår siktlinje (vi ser den från kanten).', 'Banan måste ligga nästan i vår siktlinje.')],
        '6.345': [('Den växer utan gräns, så c kan aldrig nås', 'Den växer utan gräns')],
    },
    'mato1': {
        '2.1816': [('Föremålet rör sig åt motsatt håll, med farten 2 m/s', 'Föremålet rör sig åt motsatt håll')],
        '3.1398': [('Nej, rutschkanan har en knyck vid \\(x=4\\).', 'Rutschkanan har en knyck där \\(x=4\\).')],
        '3.1555': [('Den växer obegränsat, så \\(f^{\\prime}(1)\\) finns inte', 'Den växer obegränsat')],
        '4.868': [('Mitt emot varandra, speglade i origo', 'Mitt emot varandra')],
    },
    'mato2': {
        '2.826': [('Den hamnar allt längre bort längs strandvallen, utan någon gräns.', 'Den hamnar allt längre bort längs strandvallen.')],
    },
}


def exakt(objekt, par, id_):
    """Byter hela alternativtexten och håller rättSvar lika med det rätta alternativet."""
    for gammalt, nytt in par:
        a = next((a for a in objekt['alternativ'] if a['txt'] == gammalt), None)
        if a is None:
            assert any(a['txt'] == nytt for a in objekt['alternativ']), f'{id_}: saknar {gammalt}'
            continue
        a['txt'] = nytt
        if objekt.get('rättSvar') == gammalt:
            objekt['rättSvar'] = nytt


if __name__ == '__main__':
    for kurs, kort in ALT.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            del_ = id_[-1] if id_[-1].isalpha() else ''
            q = k.kopia(id_[:-1] if del_ else id_)
            exakt(next(d for d in q['spelDelar'] if d['etikett'][0] == del_) if del_ else q, par, id_)
            if del_ and isinstance(q.get('rättSvar'), list):  # listan på kortet följer delarna
                q['rättSvar'] = [dict(par).get(x, x) if isinstance(x, str) else x for x in q['rättSvar']]
            k.byt(q)
        k.spara('--skriv' in sys.argv)
