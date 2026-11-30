"""Manuell granskning av Fy1 kap 6 Tryck (omgång 2), 2026-11-30.

Tryck, vätsketryck, Arkimedes princip och gaslagen är lästa och kontrollräknade med skript (svar som bara kan läsas av
i en figur är inte omräknade). Alla lagrade svar stämmer. Ändringar (se agent/FY1_GRANSKNING_2026-11-27.md):

- Rättning: gaslagsuppgifterna har facit räknat med R = 8,31 J/(mol·K) eller k = 1,38·10⁻²³ J/K. Kunskapsgymmet
  underkände svar räknade med formelsamlingens 8,314 (eller k = 1,381·10⁻²³, R/N_A) vid fyra värdesiffror, till exempel
  1471 kg i 6.212 och 0,4009 mol i 6.347. Enligt beslutet 2026-10-25 ska vanliga konstantvärden godtas. Uppgifterna får
  därför svarTabell med svaret för R ∈ {8,31; 8,314; 8,3145}, k ∈ {1,38; 1,381; 1,3806}·10⁻²³ och 1 atm = 101,3 eller
  101,325 kPa, som 6.201 a, 6.337 och 6.338 redan hade. rättSvar och facit är oförändrade.
- Densiteter och tabellvärden ur frågetexterna (beslut 2026-11-27): vattnets, havsvattnets, blyets, volframets, stålets,
  aluminiumets, järnets och isens densitet samt g på Mars (6.439). Kvar står uppgiftens egna vätskor och material
  (oljor, sirap, bete, frigolit), gasernas densitet och listor där ämnen jämförs (6.5, 6.13, 6.43) och
  havsvattnet i 6.437 och 6.490, där ämnet annars inte framgår (beslut 2026-11-23, test rena-uppgifter-2026-11-23). Saknade värden läggs
  till i kgInstruktion (6.155, 6.436, 6.440 a, 6.439), och saltvatten som stod som ”Vattnets densitet” i
  kgInstruktion heter nu saltvattnet (6.273, 6.456, 6.480). Dubbletter i kgInstruktion är borttagna (6.458, 6.507).
- Hydraulik: ”Vätskan kan inte pressas ihop. Bortse från friktion, läckage och kolvarnas massa. Tryckökningen är
  densamma under båda kolvarna.” är modelljargong och dessutom lösningen (CLAUDE.md, felrapport om pumpkolven). Kvar
  står ”Bortse från friktion och läckage.” (som i 6.246). Där kolvens rörelse efterfrågas står ”Vätskan kan inte
  pressas ihop.” kvar (6.58, 6.367, 6.448).
- Fel i texten: 6.28 slutade med ”lägre än.”, 6.466 b och 6.483 b hade dubbla eller trasiga meningar i delkortet,
  6.362 frågade efter temperaturen utan att säga i kelvin, 6.87, 6.183, 6.181, 6.535 och 6.537 började en mening med
  verbet (”Används flaskan tills …”, ”Kan tuben användas tills …”) så att den lät som en fråga, 6.528 upprepade
  syltburken, 6.88 hade ”Trycken är absoluta.” efter ”Alla tryck är absoluta.”.
- Svarsinstruktioner bort: 2.20 (”Ange två decimaler.”, till kgInstruktion), 6.511 (”Svara i m.”), 6.98 (”med
  m = F/g”) och underförstådda enheter (6.56, 6.58, 6.99, 6.100, 6.356). ”Antag” → ”Anta”.

Molmassorna (4,00 g/mol för helium osv.) står kvar som uppgiftens data, som atommassor för en viss nuklid.

  python tools/fy1-granskning-kap6-2026-11-30.py [--skriv]
"""
import itertools
import json
import os
import re
import sys

FIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uppgifter.js')

HYDR = ('Vätskan kan inte pressas ihop. Bortse från friktion, läckage och kolvarnas massa. Tryckökningen är densamma '
        'under båda kolvarna.')
VATTEN = 'Vattnets densitet är 1000 kg/m³.'

OPS = {
    # tryck
    '6.10': [('byt', HYDR, 'Bortse från friktion och läckage.')],
    '6.57': [('byt', HYDR, 'Bortse från friktion och läckage.')],
    '6.102': [('byt', HYDR, 'Bortse från friktion och läckage.')],
    '6.449': [('byt', HYDR, 'Bortse från friktion och läckage.')],
    '6.58': [('byt', HYDR, 'Vätskan kan inte pressas ihop. Bortse från friktion och läckage.'),
             ('byt', 'Bestäm kraften uppåt från den stora kolven i N.', 'Bestäm kraften uppåt från den stora kolven.')],
    '6.367': [('byt', HYDR, 'Vätskan kan inte pressas ihop. Bortse från friktion och läckage.')],
    '6.448': [('byt', HYDR, 'Vätskan kan inte pressas ihop. Bortse från friktion och läckage.')],
    '6.28': [('byt', 'gränsmassan lägre än.', 'gränsmassan lägre än den beräknade.')],
    '6.98': [('byt', 'Bestäm lådans massa med m = F/g.', 'Bestäm lådans massa.')],
    '6.426': [('byt', ' Densiteten är 7870 kg/m³.', '')],
    '6.56': [('byt', 'Bestäm trycket mot golvet i Pa.', 'Bestäm trycket mot golvet.')],
    '6.99': [('byt', 'Bestäm tegelstenens tyngdkraft i N.', 'Bestäm tegelstenens tyngdkraft.')],
    '6.100': [('byt', 'Bestäm kraften på huvudkolven i N.', 'Bestäm kraften på huvudkolven.'),
              ('byt', 'Bestäm kraften från en bromskolv i N.', 'Bestäm kraften från en bromskolv.')],
    # vätsketryck
    '6.251': [('byt', '<p>I en stillastående vattenbassäng är densiteten 1000 kg/m³.</p>',
               '<p>Vattnet i en bassäng står stilla.</p>'), ('kg', [VATTEN], 'alla')],
    '6.256': [('byt', ' Densiteten är 1000 kg/m³.', '')],
    '6.61': [('byt', ' Densiteterna är 789 kg/m³ för etanol och 998 kg/m³ för vatten.', '')],
    '6.150': [('byt', 'Densiteterna är 1000 kg/m³ för vatten och 800 kg/m³ för olja.', 'Oljans densitet är 800 kg/m³.')],
    '6.262': [('byt', 'Densiteterna är 850 kg/m³ för olja och 1000 kg/m³ för vatten.', 'Oljans densitet är 850 kg/m³.')],
    '6.154': [('byt', 'Ett U-rör med vatten, ρ = 1000 kg/m³, har', 'Ett U-rör med vatten har')],
    '6.155': [('byt', 'Ett U-rör med vatten, ρ = 1000 kg/m³, har', 'Ett U-rör med vatten har'), ('kg', [VATTEN], 'alla')],
    '6.267': [('byt', 'Oljans densitet är 800 kg/m³ och vattnets 1000 kg/m³.', 'Oljans densitet är 800 kg/m³.')],
    '6.67': [('byt', '<p>Vattnets densitet i en sjö är 998 kg/m³.</p>', '<p>Figuren visar en punkt i en sjö.</p>')],
    '6.436': [('byt', '<p>Vattnet i en insjö har densiteten 998 kg/m³ och lufttrycket är 101,3 kPa.</p>',
               '<p>Lufttrycket vid en insjö är 101,3 kPa.</p>'), ('kg', ['Vattnets densitet är 998 kg/m³.'], 'alla')],
    '6.440': [('byt', 'i en sjö (1 000 kg/m³) för', 'i en sjö för'), ('kg', [VATTEN], 'a'), ('kg', [VATTEN], 'uppgift')],
    '6.458': [('byt', '<p>Densitet: vatten 1 000 kg/m³.</p>', ''),
              ('byt', 'Densiteten är 1000 kg/m³ för vatten och 850 kg/m³ för olja.', 'Oljans densitet är 850 kg/m³.'),
              ('byt', 'Densiteten är 1000 kg/m³ för vatten och 910 kg/m³ för matolja.', 'Matoljans densitet är 910 kg/m³.'),
              ('kgbyt', 'Vattnets densitet är 1 000 kg/m³. Vattnets densitet är 1000 kg/m³.', VATTEN)],
    '6.439': [('byt', ' Vattnets densitet var 998 kg/m³. På Mars är tyngdkraften per kilogram 3,71 N/kg.', ''),
              ('kg', ['Vattnets densitet är 998 kg/m³.', 'Tyngdaccelerationen är 3,71 m/s² på Mars.'], 'alla')],
    '6.356': [('byt', 'Bestäm djupet i meter.', 'Bestäm djupet.')],
    # Arkimedes
    '6.34': [('byt', 'Blysänken med densiteten 11 340 kg/m³ hänger', 'Blysänken hänger')],
    '6.35': [('byt', ' Blysänkets densitet är 11 340 kg/m³ och vattnets 998 kg/m³.', '')],
    '6.119': [('byt', ' Blyets densitet är 11340 kg/m³, volframets 19300 kg/m³ och vattnets 1000 kg/m³.', '')],
    '6.470': [('byt', 'Stålblocket har massan 18 ton och densiteten 7850 kg/m³.', 'Stålblocket har massan 18 ton.')],
    '6.473': [('byt', 'Aluminiumets densitet är 2700 kg/m³ och oljans är 850 kg/m³.', 'Oljans densitet är 850 kg/m³.')],
    '6.482': [('byt', 'Ett isberg (917 kg/m³) flyter', 'Ett isberg flyter'),
              ('byt', 'En järnbit (7870 kg/m³) flyter', 'En järnbit flyter'),
              ('byt', ' (vattnets densitet är 1000 kg/m³)', '')],
    '6.466': [('delbyt', 'b', 'En isbit (10 cm × 5,0 cm × 2,0 cm) flyter. ', '')],
    '6.483': [('delbyt', 'b', ' Vattnets är 1000 kg/m³.', '')],
    '6.511': [('byt', ' Svara i m.', '')],
    '6.273': [('kgbyt', 'Vattnets densitet är 1040 kg/m³.', 'Saltvattnets densitet är 1040 kg/m³.')],
    '6.480': [('kgbyt', 'Vattnets densitet är 1030 kg/m³.', 'Saltvattnets densitet är 1030 kg/m³.')],
    '6.456': [('kgbyt', 'Vattnets densitet är 1030 kg/m³.', 'Saltvattnets densitet är 1030 kg/m³.')],
    '6.507': [('kgbyt', 'Densitet: luft 1,29 kg/m³. Luftens densitet är 1,29 kg/m³.', 'Luftens densitet är 1,29 kg/m³.'),
              ('kgbyt', 'Densitet: luft 1,29 kg/m³.', 'Luftens densitet är 1,29 kg/m³.')],
    # gaslagen
    '2.20': [('byt', 'Omvandla mellan celsius och kelvin. Ange två decimaler.', 'Omvandla mellan celsius och kelvin.'),
             ('kg', ['Svara med två decimaler.'], 'alla')],
    '6.87': [('byt', 'Används flaskan tills', 'Flaskan används tills')],
    '6.183': [('byt', 'Används flaskan tills', 'Flaskan används tills')],
    '6.181': [('byt', 'Kan tuben användas tills', 'Tuben kan användas tills')],
    '6.535': [('byt', 'Kan flaskan användas tills', 'Flaskan kan användas tills')],
    '6.537': [('byt', 'Kan flaskan användas tills', 'Flaskan kan användas tills')],
    '6.88': [('tbyt', ' Trycken är absoluta. Vilket', ' Vilket'), ('tbyt', ' Trycken är absoluta. Vilken', ' Vilken')],
    '6.528': [('byt', 'Luften under locket på en syltburk hade', 'Luften under locket hade')],
    '6.362': [('byt', '<p>Bestäm temperaturen.</p>', '<p>Bestäm temperaturen i kelvin.</p>')],
}

# svarTabell: id -> {index (None = skalärt svar): funktion av (R, k, atm)}
RS = (8.31, 8.314, 8.3145)
KS = (1.38e-23, 1.381e-23, 1.3806e-23, 8.314 / 6.022e23)
ATM = (101300, 101325)
TAB = {
    '6.196': {None: lambda R, k, a: 3.2 + 1.6e6 * 2.52e-3 * 4e-3 / (R * 293.15)},
    '6.202': {1: lambda R, k, a: 28500 / 28 * R * 273.15 / 101300},
    '6.203': {None: lambda R, k, a: 440e3 * 15e-3 / (7.5 * R) - 273.15},
    '6.204': {None: lambda R, k, a: 3 * R * 153.15 / 2e-3 / 1e6},
    '6.205': {None: lambda R, k, a: 101300 * 0.029 / (R * 263.15)},
    '6.207': {None: lambda R, k, a: 532 / 32 * R * 273.15 / 1e5},
    '6.208': {None: lambda R, k, a: 101300 * 45 / (k * 295.15) / 1e27},
    '6.209': {None: lambda R, k, a: 1e6 * k * 3 / 1e-17},
    '6.210': {None: lambda R, k, a: 5 * a / (k * 273) / 1e26},
    '6.212': {None: lambda R, k, a: 101300 * 1200 * 0.029 / (R * 288.15)},
    '6.347': {None: lambda R, k, a: 1e5 * 0.010 / (R * 300)},
    '6.349': {None: lambda R, k, a: 1e5 * 0.028 / (R * 300)},
    '6.540': {None: lambda R, k, a: 2.8 + 2e6 * 3e-3 * 4e-3 / (R * 288.15)},
    '6.543': {0: lambda R, k, a: 12 * R * 288.15 / 40000},
    '6.544': {1: lambda R, k, a: 24000 / 28 * R * 283.15 / 101300},
    '6.545': {0: lambda R, k, a: 380e3 * 12e-3 / (6 * R) - 273.15, 1: lambda R, k, a: 3 * R * 153.15 / 2e-3,
              2: lambda R, k, a: 450 / 32 * R * 285.15 / 0.12e6},
    '6.546': {0: lambda R, k, a: 101300 * 0.029 / (R * 258.15), 1: lambda R, k, a: 101300 * 0.029 / (R * 303.15),
              2: lambda R, k, a: 101300 * 950 * 0.029 / (R * 293.15)},
    '6.547': {0: lambda R, k, a: 101300 * 45 / (k * 295.15), 1: lambda R, k, a: 1e6 * k * 3,
              2: lambda R, k, a: 5 * a / (k * 273)},
}


def kg_med(kg, meningar):
    kg = (kg or '').strip()
    for m in meningar:
        if m not in kg:
            kg = (kg + ' ' + m).strip()
    return kg


def texter(q):
    for k in ('t', 'spelIntro'):
        if isinstance(q.get(k), str):
            yield q, k
    for d in q.get('spelDelar') or []:
        for k in ('t', 'fraga'):
            if isinstance(d.get(k), str):
                yield d, k


def main():
    src = open(FIL, encoding='utf-8', newline='').read()
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    idx = {q['id']: q for q in bank}
    nya = {}

    def hamta(uid):
        if uid not in nya:
            nya[uid] = json.loads(json.dumps(idx[uid]))
        return nya[uid]

    antag = []
    for q0 in bank:
        if q0.get('kap') == 6 and any(re.search(r'\bAntag(?= )', o[k]) for o, k in texter(q0)):
            q = hamta(q0['id'])
            for o, k in texter(q):
                o[k] = re.sub(r'\bAntag(?= )', 'Anta', o[k])
            antag.append(q0['id'])
    for uid, ops in OPS.items():
        q = hamta(uid)
        for op in ops:
            if op[0] in ('byt', 'tbyt', 'delbyt', 'kgbyt'):
                if op[0] == 'delbyt':
                    _, et, gl, ny = op
                    falt = [(d, k) for d in q['spelDelar'] if d['etikett'] == et for k in ('t', 'fraga') if d.get(k)]
                else:
                    _, gl, ny = op
                    if op[0] == 'tbyt':
                        falt = [(q, 't')]
                    elif op[0] == 'kgbyt':
                        falt = [(o, 'kgInstruktion') for o in [q] + (q.get('spelDelar') or []) if o.get('kgInstruktion')]
                    else:
                        falt = list(texter(q))
                n = 0
                for o, k in falt:
                    n += o[k].count(gl)
                    o[k] = o[k].replace(gl, ny)
                assert n >= 1, (uid, gl)
            elif op[0] == 'kg':
                _, meningar, vem = op
                if vem in ('alla', 'uppgift'):
                    q['kgInstruktion'] = kg_med(q.get('kgInstruktion'), meningar)
                for d in q.get('spelDelar') or []:
                    if vem == 'alla' or vem == d['etikett']:
                        d['kgInstruktion'] = kg_med(d.get('kgInstruktion'), meningar)
    for uid, delar in TAB.items():
        q = hamta(uid)
        tab = dict(q.get('svarTabell') or {})
        for i, f in delar.items():
            facit = q['rättSvar'] if i is None else q['rättSvar'][i]
            varden = sorted({f(R, k, a) for R, k, a in itertools.product(RS, KS, ATM)})
            # facit ska vara ett av de räknade värdena (samma modell, bara annan konstant)
            assert min(abs(v - facit) for v in varden) <= 2e-4 * abs(facit), (uid, i, facit, varden)
            nyckel = '0' if i is None else str(i)
            tab[nyckel] = sorted(set(tab.get(nyckel, [])) | {v for v in varden if abs(v - facit) > 1e-12 * abs(facit)})
        q['svarTabell'] = tab

    ny_src = src
    for uid, q in nya.items():
        start = ny_src.index('"id": ' + json.dumps(uid))
        indrag = '  ' if ny_src.rfind('\n  {', 0, start) > ny_src.rfind('\n{', 0, start) else ''
        a = ny_src.rfind('\n' + indrag + '{', 0, start) + 1 + len(indrag)
        slut = ny_src.index('\n' + indrag + '}', start) + 2 + len(indrag)
        assert json.loads(ny_src[a:slut]) == idx[uid], uid
        ny_src = (ny_src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag)
                  + ny_src[slut:])
    efter = json.loads(ny_src[ny_src.index('['):ny_src.rindex(']') + 1])
    andr = {x['id']: sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k)) for x, y in zip(efter, bank) if x != y}
    assert set(andr) == set(nya), set(andr) ^ set(nya)
    for uid, k in andr.items():
        assert not ({'s', 'rättSvar', 'svarEnhet', 'tolerans'} & set(k)), (uid, k)
        x = next(e for e in efter if e['id'] == uid)
        fore = sum(o[kk].count('<p></p>') for o, kk in texter(idx[uid]))
        assert sum(o[kk].count('<p></p>') for o, kk in texter(x)) <= fore, uid
        for o, kk in texter(x):
            assert 'Antag ' not in o[kk], (uid, kk)
    print(len(andr), 'uppgifter; svarTabell i', len(TAB), '; Antag→Anta i', len(antag), ':', ' '.join(antag))
    if '--skriv' in sys.argv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(ny_src)


if __name__ == '__main__':
    main()
