"""Fy2: oavrundade rättSvar (felrapport Kunskapsgymmet 2026-12-01 14:51, Fy2 3.8, och användarens ”Ja, gör det”).

Fy2 rättar med tolerans kring rättSvar. När rättSvar är lagrat avrundat (1,2 med toleransen 0,018) underkänns korrekt
avrundade svar med en siffra till (1,18). Kunskapsgymmets friAvrundningRatt godtar däremot varje korrekt avrundning av
ett oavrundat facit. Här räknas varje kandidat (avrundat svar med högst två värdesiffror och tolerans under 3 %) om från
uppgiftens data, och rättSvar byts mot det oavrundade värdet. Toleransen står kvar och täcker svar räknade med andra
vanliga konstantvärden. Svar som redan är exakta (vågor, Bohrnivåer, transiter …) är kontrollräknade men oförändrade.

Kontroll: det beräknade värdet ska avrundas till exakt det lagrade värdet med det lagrade antalet decimaler/värdesiffror.

  python tools/fy2-oavrundade-svar-2026-12-01.py [--skriv]
"""
import json
import math
import re
import sys
from pathlib import Path

FIL = Path(__file__).resolve().parent.parent / 'uppgifter2.js'
g, c, e, h, k, G, u = 9.82, 2.998e8, 1.602e-19, 6.626e-34, 8.988e9, 6.674e-11, 1.66054e-27
me, mp, mu0 = 9.109e-31, 1.6726e-27, 4 * math.pi * 1e-7
sq, pi = math.sqrt, math.pi


def gam(b):
    return 1 / sq(1 - b * b)


def mass_spektro(U, B, m1, m2):
    """Avstånd mellan träffpunkterna efter halvcirklar: d = 2r, r = sqrt(2mU/e)/B."""
    return 2 / B * sq(2 * U / e) * (sq(m2 * u) - sq(m1 * u))


# id -> {index (None = skalärt): värde}
E = {
    # cirkel och kast
    '1.9': {None: 1450 * (g - 24 ** 2 / 85) / 1000},
    '1.10': {0: 65 * (g + 18 ** 2 / 24) / 1000, 1: (g + 18 ** 2 / 24) / g},
    '1.13': {None: 2 * pi * sq(400e3 ** 3 / (G * 8.0e20)) / 3600},
    '1.16': {0: sq(2 * 1.6 / g), 1: 4.2 * sq(2 * 1.6 / g)},
    '1.18': {None: 13 / g},
    '1.22': {0: 22 * math.cos(math.radians(36)) * 1.4,
             1: 22 * math.sin(math.radians(36)) * 1.4 - g / 2 * 1.4 ** 2},
    '1.34': {1: sq(6.4 ** 2 + 1.8 ** 2), 2: math.degrees(math.atan(1.8 / 6.4))},
    '1.59': {0: 2 * 25 * math.sin(math.radians(38)) / g, 1: 25 ** 2 * math.sin(math.radians(76)) / g},
    '1.61': {0: 9 * math.sin(math.radians(55)) / g,
             1: 1 + (9 * math.sin(math.radians(55))) ** 2 / (2 * g),
             2: 9 * math.cos(math.radians(55)) * 9 * math.sin(math.radians(55)) / g},
    '1.64': {0: 0.30 - g / 2 * (1.37 / 12) ** 2, 1: (0.30 - g / 2 * (1.37 / 12) ** 2 - 0.1525) * 100,
             2: 12 * sq(2 * 0.30 / g)},
    # fjädrar, svängningar, pendlar
    '2.4': {None: 95 * 0.075 / g},
    '2.13': {None: 3.0 * g * (1 / 100 + 1 / 200)},
    '2.20': {None: 2 * pi * 0.080 / 0.64},
    '2.21': {None: (2 * pi * 2.0) ** 2 * 0.050},
    '2.24': {None: 2 * pi * sq(0.075 / g)},
    '2.32': {None: g * (1.60 / (2 * pi)) ** 2},
    '2.36': {None: 2 * pi * sq(0.80 / 1.62)},
    '2.41': {None: sq(2 * g * 1.2 * (1 - math.cos(math.radians(25))))},
    '2.43': {None: 2 * pi * sq(0.75 * math.cos(math.radians(30)) / g)},
    '2.176': {None: sq(2 * g * 0.12)},
    # elektriska fält, magnetism, laddade partiklar
    '3.1': {None: e * 3.5e4},
    '3.10': {None: e * 2.0e6 * 0.35},
    '3.23': {0: 1 / (2 * pi * 50 * 47e-6), 1: 230 * 2 * pi * 50 * 47e-6},
    '3.29': {None: 2 * pi * 0.050 * 17e-6 * math.tan(math.radians(30)) / mu0},
    '3.31': {None: 350 * 2 * 0.18 * 3.2e-4 / (1 / 12)},
    '3.44': {None: 0.20 * 3.0 * 0.060 * 0.040},
    '3.54': {None: e * 0.80 * 0.12},
    '3.55': {None: mass_spektro(500, 0.30, 20, 22) * 1000},
    '3.72': {None: k * 3.0e-9 * 5.0e-9 / 0.040 ** 2},
    '3.101': {None: 15 / 4.5},
    '4.33': {None: 2 * e * 3.0e6 * 0.18},
    '4.39': {0: sq(2 * e * 1800 / mp), 1: mp * sq(2 * e * 1800 / mp) / (e * 0.22) * 100},
    '4.41': {None: mass_spektro(1500, 0.25, 20, 22) * 1000},
    '4.44': {None: e * (4.0e-3) ** 2 * 0.030 ** 2 / (2 * me) / 1000},
    '4.57': {None: 3.32e-26 * 1.5e5 / (e * 0.45) * 100},
    '3.304': {None: mu0 * 800 * 0.75 / 0.40 * 1000},
    # ljus, atomer, de Broglie, astronomi
    '4.14': {0: h * c / 400e-9 / e, 1: h * c / 400e-9 / e - 2.20},
    '4.36': {1: h / (me * 1.0e6) * 1e9},
    '5.5': {None: (125 / 365.25) ** (2 / 3)},
    # relativitet
    '6.4': {None: sq(1 - 1 / 25)},
    '6.5': {None: 6.0 * gam(0.50)},
    '6.10': {None: 2.0 / gam(0.75) * gam(0.94)},
    '6.13': {None: sq(1 - (35 / 49) ** 2)},
    '6.14': {None: sq(1 - 0.90 ** 2)},
    '6.16': {None: 8.6 / 0.95},
    '6.17': {None: 8.6 / 0.95 / gam(0.95)},
    '6.20': {None: sq(1 - (267 / 625) ** 2)},
    '6.25': {None: 5.0 / gam(0.70)},
    '6.27': {None: sq(1 - (9.2 / 12.0) ** 2) * 12.0},
    '6.28': {None: 4.3 / sq(1 - (2.5 / 4.3) ** 2)},
    '6.29': {None: 1.0 * sq(1 - 0.94 ** 2)},
    '6.34': {None: 1.0e6 * e / c ** 2},
    '6.35': {None: 1.0 * 4180 * 100 / c ** 2},
    '6.36': {None: 0.5 * 1000 * (150 / 3.6) ** 2 / c ** 2},
    '6.37': {None: 200e6 * e / c ** 2},
    '6.40': {None: 63e12 * 3600 / 0.30 / c ** 2},
    '6.45': {None: sq(1 - 1 / (1 + 3750 / 938.27) ** 2)},
    '6.303': {None: sq(1 - 1 / 4)},
}


def stammer(ny, gammal):
    """ny avrundat till gammals precision ska ge gammal. Ett heltal med avslutande nollor (590000) kan ha färre
    värdesiffror, så stegen 1, 10, 100 … prövas."""
    if gammal == 0 or (ny > 0) != (gammal > 0):
        return False
    s = '%.12g' % abs(gammal)
    mant, _, ex = s.partition('e')
    skala = 10 ** int(ex) if ex else 1
    if '.' in mant:
        steg_lista = [10 ** (-len(mant.split('.')[1]))]
    else:
        nollor = len(mant) - len(mant.rstrip('0'))
        steg_lista = [10 ** j for j in range(nollor + 1)]
    return any(abs(round(abs(ny) / skala / st) * st - abs(gammal) / skala) < st * 1e-6 for st in steg_lista)


def main():
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    B = {q['id']: q for q in bank}
    dec, pos, delar, sist, andrade = json.JSONDecoder(), src.index('[') + 1, [], 0, []
    while True:
        while src[pos] in ' \n\r\t,':
            pos += 1
        if src[pos] == ']':
            break
        obj, slut = dec.raw_decode(src, pos)
        uid = obj['id']
        if uid in E:
            span = src[pos:slut]
            ny_r = obj['rättSvar']
            for i, v in E[uid].items():
                gammal = ny_r if i is None else ny_r[i]
                assert stammer(v, gammal), (uid, i, gammal, v)
                if abs(v - gammal) > 1e-12 * abs(gammal):
                    ny_r = v if i is None else [v if j == i else x for j, x in enumerate(ny_r)]
            if ny_r != obj['rättSvar']:
                # byt bara värdet i "rättSvar": … (behåll filens format för resten av objektet)
                m = re.search(r'"rättSvar":\s*', span)
                start = m.end()
                _, slutv = dec.raw_decode(span, start)
                gammal_text = span[start:slutv]
                if isinstance(ny_r, list) and '\n' in gammal_text:
                    ind = re.search(r'\n(\s*)\S', gammal_text).group(1)
                    nytt = '[\n' + ',\n'.join(ind + json.dumps(x) for x in ny_r) + '\n' + ind[:-2] + ']'
                else:
                    nytt = json.dumps(ny_r) if not isinstance(ny_r, list) else '[' + ', '.join(json.dumps(x) for x in ny_r) + ']'
                span = span[:start] + nytt + span[slutv:]
                # delkort med egna rättSvar följer med
                andrade.append(uid)
            delar += [src[sist:pos], span]
            sist = slut
        pos = slut
    ny_src = ''.join(delar) + src[sist:]
    efter = {q['id']: q for q in json.loads(ny_src[ny_src.index('['):ny_src.rindex(']') + 1])}
    for uid in B:
        x, y = B[uid], efter[uid]
        if uid in andrade:
            assert {k: v for k, v in x.items() if k != 'rättSvar'} == {k: v for k, v in y.items() if k != 'rättSvar'}, uid
            assert not any('rättSvar' in d for d in x.get('spelDelar') or []), uid
        else:
            assert x == y, uid
    oforandrade = sorted(set(E) - set(andrade))
    print(len(andrade), 'uppgifter med nya oavrundade svar; redan exakta bland de räknade:', oforandrade)
    if '--skriv' in sys.argv:
        FIL.write_text(ny_src, encoding='utf-8', newline='')


if __name__ == '__main__':
    main()
