"""Sätter uttrycklig träningsnivå på Fy2-uppgifter som saknar den (2026-12-05).

Nivåerna är bedömda för hand per uppgift och delkort i
`tools/fy2_traningsniva_2026_12_05.py` (se metoden där och i
`agent/FY2_TRANINGSNIVA_2026-12-05.md`). Skriptet ändrar bara texten genom
att lägga till en rad `"traningsniva": N` sist i varje berört objekt, så att
resten av filens formatering lämnas orörd.

    python3 tools/bygg-fy2-traningsniva-2026-12-05.py           # kontroll
    python3 tools/bygg-fy2-traningsniva-2026-12-05.py --skriv   # skriv banken

Huvuduppgiftens nivå är den högsta av delkortens. Skriptet stoppar om en
uppgift som visas i Kunskapsgymmet (inte `spel: false`)
saknar nivå och saknas i tabellen, om en nyckel inte motsvarar ett delkort
eller om ett delkort redan har en annan nivå än tabellen.
"""
import importlib.util
import json
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
BANK = ROT / 'uppgifter2.js'

spec = importlib.util.spec_from_file_location('niva', ROT / 'tools' / 'fy2_traningsniva_2026_12_05.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
NIVA = mod.NIVA

dec = json.JSONDecoder()


def ws(s, i):
    while s[i] in ' \t\r\n':
        i += 1
    return i


def element_spann(s, i):
    """Spann (start, slut) för elementen i JSON-arrayen som börjar på s[i] == '['."""
    assert s[i] == '['
    i = ws(s, i + 1)
    ut = []
    while s[i] != ']':
        _, slut = dec.raw_decode(s, i)
        ut.append((i, slut))
        i = ws(s, slut)
        if s[i] == ',':
            i = ws(s, i + 1)
    return ut


def infoga(text, start, slut, rad_indrag, varde):
    """Lägg `"traningsniva": varde` sist i objektet text[start:slut]."""
    assert text[slut - 1] == '}'
    j = slut - 1
    while text[j - 1] in ' \t\n':
        j -= 1
    return text[:j] + f',\n{" " * rad_indrag}"traningsniva": {varde}' + text[j:]


def indrag(text, pos):
    rad = text.rfind('\n', 0, pos) + 1
    return pos - rad


def main():
    skriv = '--skriv' in sys.argv
    src = BANK.open(encoding='utf-8', newline='').read()
    a = src.index('[')
    spann = element_spann(src, a)
    data = [json.loads(src[s:e]) for s, e in spann]
    saknar = {q['id'] for q in data if 'traningsniva' not in q and q.get('spel') is not False}
    assert set(NIVA) == saknar, (sorted(set(NIVA) - saknar), sorted(saknar - set(NIVA)))

    andringar = []  # (start, slut, indrag, värde) bakifrån
    for (s, e), q in zip(spann, data):
        if q['id'] not in NIVA:
            continue
        v = NIVA[q['id']]
        delar = q.get('spelDelar') or []
        if isinstance(v, dict):
            etiketter = [p.get('etikett') for p in delar]
            assert sorted(v) == sorted(etiketter), (q['id'], v, etiketter)
            obj = src[s:e]
            k = obj.index('"spelDelar": [')
            dspann = element_spann(src, s + k + len('"spelDelar": '))
            for (ds, de), p in zip(dspann, delar):
                if 'traningsniva' in p:  # tidigare satt nivå ska stå kvar
                    assert p['traningsniva'] == v[p['etikett']], (q['id'], p['etikett'])
                    continue
                nyckel_pos = src.index('"', ds + 1)
                andringar.append((ds, de, indrag(src, nyckel_pos), v[p['etikett']]))
            huvud = max(v.values())
        else:
            for p in delar:
                assert 'traningsniva' in p, (q['id'], 'heltal men delkort utan nivå')
            huvud = v
        assert huvud in (1, 2, 3, 4, 5), q['id']
        nyckel_pos = src.index('"', s + 1)
        andringar.append((s, e, indrag(src, nyckel_pos), huvud))

    ut = src
    for s, e, ind, v in sorted(andringar, key=lambda x: (x[1], -x[0]), reverse=True):
        ut = infoga(ut, s, e, ind, v)

    nytt = json.loads(ut[ut.index('['):ut.rindex(']') + 1])
    assert len(nytt) == len(data)
    assert all('traningsniva' in q for q in nytt if q.get('spel') is not False)
    for q in nytt:
        if isinstance(NIVA.get(q['id']), dict):
            assert q['traningsniva'] == max(p['traningsniva'] for p in q['spelDelar']), q['id']
    print(f'{len(NIVA)} uppgifter, {len(andringar)} objekt får nivå')
    if skriv:
        BANK.write_text(ut, encoding='utf-8', newline='')
        print('skrev', BANK.name)


if __name__ == '__main__':
    main()
