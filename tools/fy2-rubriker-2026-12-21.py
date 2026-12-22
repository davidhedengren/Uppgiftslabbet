r"""Fy2: rubriker med formler i facit som bara hade löptext (kvalitetslyftet fas 5, 2026-12-22).

Texten står i tools/fy2-rubriker-<område>-2026-12-21.txt, med samma format som tools/fy1-rubriker-2026-12-21.py.
TEXT byter i frågan och alla delkort, FIGUR i facits gamla figurer och VARDEN i övriga fält.

  python -X utf8 tools/fy2-rubriker-2026-12-21.py [område …] [--skriv] [--visa id …]
"""
import importlib.util
import os
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ma3rubriker', os.path.join(HÄR, 'ma3-rubriker-2026-12-21.py'))
ma3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma3)
ma3.KURS, ma3.NYCKEL = 'fy2', 'fy2'

FN = 'F<tspan baseline-shift="sub" font-size="75%">N</tspan>'
# id: [(gammalt, nytt)] i frågan, även i figuren. Nytt får inte innehålla gammalt.
TEXT = {
    # 8,0·10²⁰ kg gav densiteten 11 g/cm³. Vesta har radien 260 km och massan 2,6·10²⁰ kg.
    '1.13': [('140 km över ytan på en asteroid. Asteroidens radie är 260 km', '140 km över ytan på asteroiden Vesta. Asteroidens radie är 260 km'), (r'8{,}0\cdot10^{20}', r'2{,}6\cdot10^{20}')],
    '1.33': [('>N</text>', f'>{FN}</text>')],
    # Samma vinkel som i 1.84
    '1.83': [('farten 18 m/s i en kurva med radien 45 m', 'farten 15 m/s i en kurva med radien 50 m')],
    '1.103': [('Beräkna spännkraften i snöret där.', 'Beräkna snörkraften där.')],
    '1.104': [('Beräkna spännkraften när', 'Beräkna snörkraften när')],
    '1.107': [('som går av vid spännkraften 5,0 N', 'som går av när snörkraften är 5,0 N'),
              ('Bestäm det största varvtalet om banan är horisontell. Bortse då från tyngdkraften.', 'Bestäm den högsta frekvensen om banan är vågrät. Bortse då från tyngdkraften.'),
              ('Bestäm det största varvtalet om banan är vertikal.', 'Bestäm den högsta frekvensen om banan är lodrät.')],
}
FIGUR = {
    '1.9': [('>N</text>', f'>{FN}</text>')],
    '1.33': [('>N</text>', f'>{FN}</text>'), ('>N cos θ</text>', f'>{FN} cos θ</text>'), ('>N sin θ</text>', f'>{FN} sin θ</text>')],
}
# id: (gammalt, nytt) i andra fält än texterna
VARDEN = {
    # Månens tyngdacceleration är ett tabellvärde
    '1.69': [('"id": "1.69"', '"kgInstruktion": "Tyngdaccelerationen är 1,62 m/s² på månen och 9,82 m/s² på jorden.",\n    "id": "1.69"')],
    '1.13': [('"rättSvar": 1.910861718095857', '"rättSvar": 3.351873187285558')],
    '1.83': [('"rättSvar": 36.24877850747886', '"rättSvar": 24.61954656753544')],
}


def byt_text(uid, t, byten, funna):
    for gammal, ny in byten:
        assert gammal not in ny, uid
        if gammal in t or ny in t:
            funna.add(gammal)
        t = t.replace(gammal, ny)
    return t


def forbered(q):
    byten, funna = TEXT.get(q['id'], []), set()
    for d in [q] + (q.get('spelDelar') or []):
        for f in ('t', 'fraga', 'spelIntro'):
            if isinstance(d.get(f), str):
                d[f] = byt_text(q['id'], d[f], byten, funna)
    assert len(funna) == len(byten), (q['id'], [a for a, _ in byten if a not in funna])
    for gammal, ny in FIGUR.get(q['id'], []):
        assert gammal in q['s'] or ny in q['s'], (q['id'], gammal)
        q['s'] = q['s'].replace(gammal, ny)
    return q


# En del med bara ett svar bygger på stegen före a). Då behövs ingen egen steglista.
gammal_lista = ma3.fy.lista
ma3.fy.lista = lambda d, figurer: gammal_lista(d, figurer) if d['steg'] else ''
gammal_bygg = ma3.fy.bygg
ma3.fy.bygg = lambda q, k: gammal_bygg(forbered(q), k)

if __name__ == '__main__':
    ma3.main()
    ma3.fy.VARDEN = VARDEN
    ma3.fy.varden(os.path.join(os.path.dirname(HÄR), 'uppgifter2.js'), '--skriv' in sys.argv)
