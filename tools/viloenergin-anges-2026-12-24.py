r"""Kvalitetslyftet omgång 269: relativitetskorten anger den viloenergi som facit räknar med.

Elva kort i Fy2 krävde att eleven visste att protonens viloenergi är 938 MeV eller elektronens 0,511 MeV, fast det inte
är det kortet övar. Värdet står nu i instruktionen, på kortet och på de delkort som använder det. 6.31 och 6.41 frågar
efter viloenergin och 6.349 har den som svar, så de är orörda. Två ledtrådar som frågade efter det givna är omskrivna.
Dessutom har stegen i Fy1 2.45 fått rubriker som säger vilka mått som väljs.

    python -X utf8 tools/viloenergin-anges-2026-12-24.py [--skriv]
"""
import glob
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

P, E = 'Protonens viloenergi är 938 MeV.', 'Elektronens viloenergi är 0,511 MeV.'
PAR = 'Elektronen och positronen har viloenergin 0,511 MeV vardera.'
VILO = {'6.42': (P, ''), '6.43': (P, ''), '6.45': (P, ''), '6.46': (E, ''), '6.50': (E, ''), '6.53': (E, 'abc'),
        '6.56': (P, 'abc'), '6.58': (PAR, 'ab'), '6.66': (E, ''), '6.361': (P.replace('938', '938,3'), ''),
        '6.362': (P.replace('938', '938,3'), '')}
LED = {
    '6.42': ('Hur stor är gammafaktorn vid den farten? Vad har protonen för viloenergi?',
             'Hur stor är gammafaktorn vid den farten? Vad säger den om totalenergin jämfört med viloenergin?'),
    '6.66': ('Vilken viloenergi har elektronen? Hur många gånger så stor är den totala energin?',
             'Hur många gånger så stor som viloenergin är den totala energin? Vilken del av den är rörelseenergi?'),
}
MATT = [
    (r'Måttens mittvärden</p><p>Använd måttens mittvärden: \(C=1{,}45\) m och \(h=12{,}0\) m.', r'Måttens mittvärden</p><p>Omkretsen är \(C=1{,}45\) m och längden \(h=12{,}0\) m.'),
    (r'både omkrets och längd. Välj därför båda minsta måtten: \(C', r'både omkrets och längd: \(C'),
    (r'<p>För högsta volym väljs båda största måtten: \(C', r'<p>Omkretsen är \(C'),
    (r'1{,}47\) m och \(h=', r'1{,}47\) m och längden \(h='),
    (r'Cylindervolym: \(V=\pi r^2h\)', r'Cylinderns volym med \(r=\dfrac{C}{2\pi}\): \(V=\pi r^2h\)'),
]
RUBRIK = r'<p class="facit-rubrik">Omkrets: \(C=2\pi r\Rightarrow r=\dfrac{C}{2\pi}\)</p>'
NY_RUBRIK = [('Använd måttens mittvärden', 'Måttens mittvärden'), ('Volymen ökar med både', 'Minsta volymen: båda minsta måtten'),
             ('För högsta volym', 'Största volymen: båda största måtten')]
# 6.58: konstanten 1240 eV nm förklarades aldrig
FOTON = (r'\frac{1240\ \mathrm{eV\,nm}}{1{,}022\cdot10^6\ \mathrm{eV}}\\&\approx0{,}00121\ \mathrm{nm}=1{,}21\ \mathrm{pm}',
         r'\frac{6{,}63\cdot10^{-34}\cdot3{,}00\cdot10^8}{1{,}022\cdot10^6\cdot1{,}602\cdot10^{-19}}\\&\approx1{,}21\cdot10^{-12}\ \mathrm{m}=1{,}21\ \mathrm{pm}')

def lagg(obj, text):
    if text not in (obj.get('kgInstruktion') or ''):
        obj['kgInstruktion'] = f"{text} {obj.get('kgInstruktion') or ''}".strip()


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Kortbyte('fy2')
    for id_, (text, delar) in VILO.items():
        q = k.kopia(id_)
        lagg(q, text)
        for d in q.get('spelDelar') or []:
            if d['etikett'] in delar:
                lagg(d, text)
        for obj in [q, *(q.get('spelDelar') or [])]:
            if id_ == '6.58' and obj.get('s'):
                obj['s'] = obj['s'].replace(*FOTON)
        if id_ in LED:
            q['ledtrad'] = q['ledtrad'].replace(*LED[id_])
            assert LED[id_][1] in q['ledtrad'], id_
        k.byt(q)
    k.spara(skriv)
    for namn in glob.glob(os.path.join(HAR, 'ledtradar-fy2-*.txt')) + glob.glob(os.path.join(HAR, 'fy2-rubriker-relativistisk_energi-*.txt')):
        with open(namn, encoding='utf-8', newline='') as f:
            text = f.read()
        ny = text
        for par in LED.values():
            ny = ny.replace(*par)
        if ny != text:
            print('  lista:', os.path.basename(namn))
            if skriv:
                with open(namn, 'w', encoding='utf-8', newline='') as f:
                    f.write(ny)
    k = Kortbyte('fy1')
    q = k.kopia('2.45')
    for obj in [q, *(q.get('spelDelar') or [])]:
        for borjan, rubrik in NY_RUBRIK:
            obj['s'] = (obj.get('s') or '').replace(f'{RUBRIK}<p>{borjan}', f'<p class="facit-rubrik">{rubrik}</p><p>{borjan}')
        for gammalt, nytt in MATT:
            obj['s'] = obj['s'].replace(gammalt, nytt)
    k.byt(q)
    k.spara(skriv)
