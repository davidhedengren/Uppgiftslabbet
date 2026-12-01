"""Manuell granskning av Fy1 kap 7 Värme (omgång 2), 2026-12-01.

Värme (128 uppgifter) och fasövergångar (104) är lästa och kontrollräknade med skript (svar som bara kan läsas av i en
figur är inte omräknade). Alla lagrade svar stämmer och är lagrade oavrundade. Ändringar (se
agent/FY1_GRANSKNING_2026-11-27.md):

- Rättning: uppgifter där g ingår är räknade med g = 9,82 m/s². Kunskapsgymmet underkände svar räknade med 9,81 eller
  9,8 m/s² vid vissa precisioner, till exempel 85,2 m i 7.42 b, 0,0554 K i 7.151 och 0,000727 kg i 7.214. Som i 3.72
  och 8.732 får uppgifterna svarTabell med svaret för g = 9,81 och 9,8 m/s². rättSvar och facit är oförändrade.
- Tabellvärden ur frågetexterna (beslut 2026-11-23 och 2026-11-27): vattnets och isens värden som stod i LaTeX eller som
  ”Materialdata: …” (7.8, 7.10, 7.20, 7.29, 7.32, 7.39, 7.47, 7.50, 7.53, 7.63, 7.118) och metallvärdena i 7.194
  (silver, guld), 7.196 (järn) och 7.206 (bly). De står i kgInstruktion. Kvar står värden som inte är tabellvärden i
  tabell_till_kg.py (luft, kvicksilver, glas, granit, metanol, terpentin, syre), uppgiftens egna antaganden (kaffe,
  soppa, dryck och läsk som vatten, kroppen) och tabellvärdena som 7.120 c ska jämföra med.
- Fel i texten: 7.63 angav värmarens effekt två gånger, 7.155 skrev ”ett aluminiumkärl med massorna 52 g och 20 g
  vatten”. ”Antag” → ”Anta”.

  python tools/fy1-granskning-kap7-2026-12-01.py [--skriv]
"""
import json
import os
import re
import sys

FIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uppgifter.js')

CV = 'Vattnets specifika värmekapacitet är 4,18 kJ/(kg·K).'
CV_J = 'Vattnets specifika värmekapacitet är 4180 J/(kg·K).'
CI = 'Isens specifika värmekapacitet är 2,10 kJ/(kg·K).'
LF = 'Isens smältvärme är 334 kJ/kg.'
LV = 'Vattnets ångbildningsvärme är 2260 kJ/kg.'
SILVER = 'Silver smälter vid 962 °C och har den specifika värmekapaciteten 0,235 kJ/(kg·K) och smältvärmet 105 kJ/kg.'
GULD = 'Guld smälter vid 1064 °C och har den specifika värmekapaciteten 0,13 kJ/(kg·K) och smältvärmet 64 kJ/kg.'
JARN = 'Järnets specifika värmekapacitet är 0,45 kJ/(kg·K), smältpunkten 1538 °C och smältvärmet 276 kJ/kg.'
BLY = 'Blyets specifika värmekapacitet är 0,13 kJ/(kg·K), smältpunkten 327 °C och smältvärmet 23 kJ/kg.'
MD_IS = (r' Materialdata: \(c_{is}=2{,}10\ \mathrm{kJ/(kg\,K)}\), \(c_v=4{,}18\ \mathrm{kJ/(kg\,K)}\) och '
         r'\(L_f=334\ \mathrm{kJ/kg}\).')

OPS = {
    '7.8': [('byt', r'Materialdata: \(\rho_{\mathrm{luft}}=1{,}0\ \mathrm{kg/m^3}\), \(c_{\mathrm{luft}}=1005\ '
             r'\mathrm{J/(kg\,K)}\) och \(c_{\mathrm{vatten}}=4180\ \mathrm{J/(kg\,K)}\).',
             r'Den heta luften har densiteten \(1{,}0\ \mathrm{kg/m^3}\) och den specifika värmekapaciteten '
             r'\(1005\ \mathrm{J/(kg\,K)}\).'),
            ('kg', [CV_J], 'uppgift')],
    '7.10': [('byt', r'Vatten har \(c=4180\ \mathrm{J/(kg\,K)}\) och densiteten \(1000\ \mathrm{kg/m^3}\). Luft har',
              'Luft har'),
             ('kg', [CV_J, 'Vattnets densitet är 1000 kg/m³.'], 'uppgift')],
    '7.20': [('byt', ' Vattnets värden är 1,0 kg/liter och 4,18 kJ/(kg·K).', ''), ('kg', [CV], 'uppgift')],
    '7.39': [('byt', r' Vattnets specifika värmekapacitet är \(4180\ \mathrm{J/(kg\,K)}\).', ''),
             ('kg', [CV_J], 'uppgift')],
    '7.63': [('byt', r' Vattnets specifika värmekapacitet är \(4180\ \mathrm{J/(kg\,K)}\). Rummet håller 20 °C. '
              'Värmarens effekt är 2000 W.', ' Rummet håller 20 °C.'),
             ('kg', [CV_J], 'uppgift')],
    '7.29': [('byt', MD_IS, ''), ('kg', [CI, CV, LF], 'uppgift')],
    '7.118': [('byt', MD_IS, ''), ('kg', [CI, CV, LF], 'uppgift')],
    '7.50': [('byt', r' Materialdata: \(c_v=4{,}18\ \mathrm{kJ/(kg\,K)}\), \(L_f=334\ \mathrm{kJ/kg}\) och '
              r'\(c_{is}=2{,}10\ \mathrm{kJ/(kg\,K)}\).', ''),
             ('kg', [CV, LF, CI], 'uppgift')],
    '7.32': [('byt', r' Materialdata: \(L_f=334\ \mathrm{kJ/kg}\).', ''), ('kg', [LF], 'uppgift')],
    '7.47': [('byt', r' Materialdata: \(c_{vatten}=4{,}18\ \mathrm{kJ/(kg\,K)}\).', ''), ('kg', [CV], 'uppgift')],
    '7.53': [('byt', r' Materialdata: \(c=4{,}18\ \mathrm{kJ/(kg\,K)}\) och \(L_v=2260\ \mathrm{kJ/kg}\).', ''),
             ('kg', [CV, LV], 'uppgift')],
    '7.194': [('byt', 'Metall vid 15 °C tillförs 100 kJ och smälter helt. Silver smälter vid 962 °C och har specifika '
               'värmekapaciteten 0,235 kJ/(kg·K) och smältvärmet 105 kJ/kg. Guld smälter vid 1064 °C och har '
               'motsvarande värden 0,13 kJ/(kg·K) och 64 kJ/kg.',
               'Energin 100 kJ tillförs en metall som har temperaturen 15 °C. Metallen värms till sin smältpunkt och '
               'smälter helt.'),
              ('kg', [SILVER, GULD], 'uppgift'), ('kg', [SILVER], 'a'), ('kg', [GULD], 'b')],
    '7.196': [('byt', ' ' + JARN, ''), ('kg', [JARN], 'uppgift')],
    '7.206': [('byt', ' ' + BLY, ''), ('kg', [BLY], 'uppgift')],
    '7.155': [('byt', 'till ett aluminiumkärl med massorna 52 g och 20 g vatten i 15 minuter.',
               'till ett aluminiumkärl med massan 52 g och till 20 g vatten i kärlet. Värmaren är på i 15 minuter.')],
}

# svarTabell: id -> {index (None = skalärt svar): funktion av g}; facit är räknat med g = 9,82 m/s²
GS = (9.81, 9.8)
TAB = {
    '7.42': {1: lambda g: 4 * 4180 * 60 / (1200 * g)},
    '7.146': {None: lambda g: g * 95 / 4180},
    '7.151': {None: lambda g: 0.3 * 0.25 * g * 29 / 385},
    '7.162': {None: lambda g: 0.65 * g * 55 / 130},
    '7.207': {None: lambda g: 334e3 / g},
    '7.214': {None: lambda g: 0.55 * 3 * g * 15 / 334e3},
    '7.217': {None: lambda g: 0.06 * g * 0.2 / 334e3},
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
        if q0.get('kap') == 7 and any(re.search(r'\bAntag(?= )', o[k]) for o, k in texter(q0)):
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
            assert abs(f(9.82) - facit) <= 1e-9 * abs(facit), (uid, i, facit, f(9.82))
            nyckel = '0' if i is None else str(i)
            tab[nyckel] = sorted(set(tab.get(nyckel, [])) | {f(g) for g in GS})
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
