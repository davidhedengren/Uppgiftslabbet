# -*- coding: utf-8 -*-
r"""Omgång 121: ett skrivsätt för förhållanden och derivator, och två svar utan förlorade decimaler.

1. Förhållanden mellan tal skrivs utan mellanslag, "2:3" och "1:50 000", som eleven själv ska svara.
   "saft : vatten" behåller mellanslagen.
2. Derivatan skrivs \(f'(x)\), inte \(f\,'(x)\) med ett tomrum före strecket.
3. Några klumpiga meningar (TEXT).
4. Fy1 2.308 b och Fy2 5.382 hade ett avrundat heltal som facit. Då underkändes 11 370 varv och 64,5 dygn.
   Nu ligger det oavrundade värdet i rättSvar. Toleranserna är oförändrade.

Kör:  python -X utf8 tools/ett-skrivsatt-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
FALT = ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'txt', 'kommentar', 'kgInstruktion')
KVOT = re.compile(r'(?<=\d)[ \u00a0]:[ \u00a0](?=\d)')
TEXT = {
    'fy2': {
        '2.154': [('Då möter vågtopp vågtopp, och', 'Då möts två vågtoppar, och')],
        '2.604': [('Då möter vågtopp vågtopp.', 'Då möts två vågtoppar.')],
        '2.428': [('Betrice', 'Beatrice')],
        '3.610': [('När \\(\\omega\\) fördubblas fördubblas \\(\\hat u\\).', 'Dubbelt så stort \\(\\omega\\) ger därför dubbelt så stort \\(\\hat u\\).')],
    },
    'matf1': {
        '4.123': [('Bestäm konstanta lösningarna.', 'Bestäm de konstanta lösningarna.'),
                  ('</strong> 0 och 400.</p>', r'</strong> \(P=0\) och \(P=400\).</p>'),
                  ('</strong> Växer mellan 0 och 400 och minskar över 400.</p>', r'</strong> Populationen växer när \(0\lt P\lt400\) och minskar när \(P\gt400\).</p>'),
                  ('</strong> 0 är instabil, 400 stabil. Från 50 växer', r'</strong> \(P=0\) är instabil och \(P=400\) är stabil. Från 50 växer')],
        '4.115': [('Saltlösning med koncentration 0,08 kg/l', 'Saltlösning med koncentrationen 0,08 kg/l')],
    },
    'mato1': {
        '3.594': [('Var var cyklisten från början?', 'Vilket läge hade cyklisten från början?')],
        '2.1161': [('När funktionsvärdet ändras ändras också derivatans värde.', 'Ett nytt funktionsvärde ger också ett nytt värde på derivatan.')],
        '2.1226': [('Båda positiva derivatatermerna ger en växande funktion', 'Derivatan är positiv, så funktionen växer')],
        '2.1237': [('Båda derivatatermerna minskar när', 'Båda termerna i derivatan minskar när'), ('gör att derivatatermerna minskar', 'gör att derivatans termer minskar')],
        '2.1207': [('så denna logaritm är inte definierad', 'så den logaritmen är inte definierad')],
    },
}
SVAR = {'fy1': {'2.308': (1, 11400, 11368)}, 'fy2': {'5.382': (None, 65, 64.53)}}


def ga(o, f, nyckel=None):
    if isinstance(o, str):
        return f(o) if nyckel in FALT else o
    if isinstance(o, list):
        return [ga(x, f, nyckel) for x in o]
    return {k: ga(v, f, k) for k, v in o.items()} if isinstance(o, dict) else o


def skrivsatt(h):
    bitar = re.split(r'(<svg[\s\S]*?</svg>|<[a-zA-Z/][^>]*>)', h)
    for i in range(0, len(bitar), 2):
        bitar[i] = KVOT.sub(':', bitar[i]).replace("\\,'", "'")
    return ''.join(bitar)


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in k.Q:
            q = ga(k.kopia(uid), skrivsatt)
            lista, sedda = TEXT.get(kurs, {}).get(uid, []), set()

            def byt(h):
                for a, b in lista:
                    if a in h or b in h:
                        sedda.add(a)
                        h = h if b in h else h.replace(a, b)
                return h
            if lista:
                q = ga(q, byt)
                assert len(sedda) == len(lista), (uid, [a for a, _ in lista if a not in sedda])
            # Ett rättSvar i ord ska vara detsamma som alternativets text.
            if q.get('alternativ') and isinstance(q.get('rättSvar'), str):
                q['rättSvar'] = skrivsatt(q['rättSvar'])
            if uid in SVAR.get(kurs, {}):
                i, gammalt, nytt = SVAR[kurs][uid]
                if i is None:
                    assert q['rättSvar'] in (gammalt, nytt), uid
                    q['rättSvar'] = nytt
                else:
                    assert q['rättSvar'][i] in (gammalt, nytt), uid
                    q['rättSvar'][i] = nytt
                    if 'rättSvar' in q['spelDelar'][i]:
                        q['spelDelar'][i]['rättSvar'] = nytt
            if q != k.Q[uid]:
                k.byt(q)
        print(kurs, end=': ')
        print(*k.spara(SKRIV))
    fil = Path(__file__).parent / 'ledtradar-mato1-fragor-formel-2026-12-22.txt'
    text = fil.read_bytes().decode('utf-8')
    ny = skrivsatt(text.replace(*TEXT['mato1']['3.594'][0]))
    if ny != text and SKRIV:
        fil.write_bytes(ny.encode('utf-8'))
