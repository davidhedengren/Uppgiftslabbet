"""Bygger om redan inlagda mängdträningskort (tillagd = 'mängdträning 2026-12-04') och byter ut dem i banken
med samma id:n. Byggskriptet tools/bygg-mangdtraning-2026-12-04.py lägger bara till nya kort och stoppar moduler som
redan finns i banken, så rättelser i en modul förs in med det här skriptet (användarbeslut 2026-12-09: inga konstanter
eller tabellvärden i texten och inga uppgifter i figuren som redan står i texten).

Id-kartan tools/mangd_2026_12_04/idkarta.json anger vilket id varje kort i modulens UPPG har (i samma ordning).
Den skapades 2026-12-09 genom att varje moduls kort jämfördes med bankens text, och alla kort stämde exakt.
Nya moduler läggs till i kartan med --karta efter att de skrivits in med byggskriptet.

  python tools/bygg-mangdtraning-ersatt-2026-12-09.py <modul> [<modul> ...] [--skriv]
  python tools/bygg-mangdtraning-ersatt-2026-12-09.py --karta <modul>
"""
import importlib
import importlib.util
import json
import sys
from pathlib import Path

HAR = Path(__file__).resolve().parent
sys.path.insert(0, str(HAR))
spec = importlib.util.spec_from_file_location('bygg_mangd', HAR / 'bygg-mangdtraning-2026-12-04.py')
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
KARTA = HAR / 'mangd_2026_12_04' / 'idkarta.json'


def las(fil):
    src = fil.read_text(encoding='utf-8')
    return src, json.loads(src[src.index('['):src.rindex(']') + 1])


def spann(src, uid):
    """Kortets text i banken: byggskriptet skriver varje kort med två blankstegs indrag."""
    start = src.index(f'\n  {{\n    "id": "{uid}",') + 1
    slut = src.index('\n  }', start) + 4
    return start, slut


def karta_for(modul):
    m = importlib.import_module(f'mangd_2026_12_04.{modul}')
    src, bank = las(HAR.parent / m.BANK)
    pt = {}
    for q in bank:
        if q.get('tillagd') == B.MARK and q['omr'] == m.OMR:
            pt.setdefault(q['t'], []).append(q['id'])
    ids = []
    for u in m.UPPG:
        kand = pt.get(B.bygg(m, u, 'X')['t'], [])
        assert len(kand) == 1, (modul, u['t'][:80], kand)
        ids.append(kand[0])
    k = json.loads(KARTA.read_text(encoding='utf-8'))
    k[modul] = ids
    KARTA.write_text(json.dumps(k, indent=0, ensure_ascii=False) + '\n', encoding='utf-8', newline='')
    print(modul, ids[0], '–', ids[-1])


def ersatt(modul, skriv):
    m = importlib.import_module(f'mangd_2026_12_04.{modul}')
    ids = json.loads(KARTA.read_text(encoding='utf-8'))[modul]
    assert len(ids) == len(m.UPPG), (modul, 'antalet kort skiljer sig från id-kartan')
    fil = HAR.parent / m.BANK
    src, bank = las(fil)
    gamla = {q['id']: q for q in bank}
    andrade = []
    for uid, u in zip(ids, m.UPPG):
        ny = B.bygg(m, u, uid)
        gammal = gamla[uid]
        assert gammal.get('tillagd') == B.MARK and gammal['omr'] == m.OMR, uid
        if ny == gammal:
            continue
        a, b = spann(src, uid)
        assert json.loads(src[a:b]) == gammal, (uid, 'kortet är inte skrivet av byggskriptet')
        src = src[:a] + '  ' + json.dumps(ny, ensure_ascii=False, indent=2).replace('\n', '\n  ') + src[b:]
        andrade.append((uid, sorted(k for k in set(ny) | set(gammal) if ny.get(k) != gammal.get(k))))
    for uid, falt in andrade:
        print(modul, uid, ', '.join(falt))
    if skriv and andrade:
        fil.write_text(src, encoding='utf-8', newline='')
    return andrade


if __name__ == '__main__':
    arg = [a for a in sys.argv[1:] if not a.startswith('--')]
    if '--karta' in sys.argv:
        for mod in arg:
            karta_for(mod)
    else:
        for mod in arg:
            ersatt(mod, '--skriv' in sys.argv)
