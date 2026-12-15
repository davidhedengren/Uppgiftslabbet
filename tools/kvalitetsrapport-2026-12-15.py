"""Kvalitetsrapporten i Kunskapsgymmet 2026-12-15 (agent/KVALITETSRAPPORT_2026-12-15.md).

1. Miniräknare i fysik: alla Fy1- och Fy2-kort från mängdträningen 2026-12-04 som hade "miniräknare": false får
   true (användarbeslut 2026-10-09: miniräknare är alltid tillåten i fysik). Byggskriptet sätter det nu själv.
2. Fy2 3.638: svarFormat "grader" bortser från svarVardesiffror, så 11° underkändes fast facit är 11,3°.
   Formatet blir "numeriskt", som i övriga fysikkort med enhet.
3. Enheter med flera ord som Kunskapsgymmets enhetsjämförelse inte läser: ett svar med enheten utskriven
   underkändes. "kr per år" -> "kr/år", "tusen kronor" -> "tkr" och "mg/l per timme" -> "mg/(l·h)". De nya formerna
   godtar också "kr per år", "tusen kronor" och "mg/l per timme" utskrivet (provat i Kunskapsgymmets rättning).

Bara de angivna fälten ändras, inom varje korts eget block i bankfilen.

  python tools/kvalitetsrapport-2026-12-15.py [--skriv]             (steg 1–3, redan körda)
  python tools/kvalitetsrapport-2026-12-15.py --figurer [--skriv]   (steg 4)
"""
import json
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
MARK = 'mängdträning 2026-12-04'


def las(fil):
    src = (ROT / fil).read_text(encoding='utf-8')
    return src, {q['id']: q for q in json.loads(src[src.index('['):src.rindex(']') + 1])}


def spann(src, uid):
    start = src.index(f'\n  {{\n    "id": "{uid}",') + 1
    slut = src.index('\n  }', start) + 4
    return start, slut


def byt(src, uid, gammal, ny):
    a, b = spann(src, uid)
    blk = src[a:b]
    assert blk.count(gammal) == 1, (uid, gammal, blk.count(gammal))
    return src[:a] + blk.replace(gammal, ny) + src[b:]


ENHETER = {
    'uppgiftermato1.js': {'2.1424': 'kr per år', '2.1440': 'kr per år', '2.1680': 'kr per år', '1.1262': 'tusen kronor'},
    'uppgiftermatf1.js': {'3.374': 'mg/l per timme', '4.693': 'mg/l per timme'},
}
NY_ENHET = {'kr per år': 'kr/år', 'tusen kronor': 'tkr', 'mg/l per timme': 'mg/(l·h)'}


def main(skriv):
    rapport = []
    for fil in ('uppgifter.js', 'uppgifter2.js'):
        src, bank = las(fil)
        ids = [i for i, q in bank.items() if q.get('miniräknare') is False]
        assert all(bank[i].get('tillagd') == MARK for i in ids), fil
        for i in ids:
            src = byt(src, i, '"miniräknare": false', '"miniräknare": true')
        if fil == 'uppgifter2.js':
            assert bank['3.638']['svarFormat'] == 'grader'
            src = byt(src, '3.638', '"svarFormat": "grader"', '"svarFormat": "numeriskt"')
        rapport.append((fil, f'miniräknare: {len(ids)} kort'))
        if skriv:
            (ROT / fil).write_text(src, encoding='utf-8', newline='')
    for fil, kort in ENHETER.items():
        src, bank = las(fil)
        for i, gammal in kort.items():
            assert bank[i]['svarEnhet'] == gammal, (i, bank[i]['svarEnhet'])
            src = byt(src, i, f'"svarEnhet": "{gammal}"', f'"svarEnhet": "{NY_ENHET[gammal]}"')
        rapport.append((fil, 'svarEnhet: ' + ', '.join(kort)))
        if skriv:
            (ROT / fil).write_text(src, encoding='utf-8', newline='')
    for r in rapport:
        print(*r)


# 4. Figurer där en linje eller kurva går genom en etikett: vit kant (figurer.kant, samma kant som
#    tools/svg-etikettkant-2026-11-27.py). Mängdkorten har samma kant i sina moduler, så en ombyggnad ger samma figur.
KANT = [
    ('uppgifter2.js', '2.643', ['12 m']),
    ('uppgiftermato1.js', '4.621', ['180°', '360°', '540°', '720°']),
    ('uppgiftermato1.js', '3.1032', ['x = 2']),
    ('uppgiftermato2.js', '1.725', ['90°', '180°', '270°', '360°']),
    ('uppgiftermato2.js', '4.656', ['gräs']),
    ('uppgiftermato2.js', '4.675', ['−i', 'i', '5i']),
    ('uppgiftermato2.js', '4.677', ['−2', '−2i']),
    ('uppgiftermato2.js', '4.697', ['−2i', '2i']),
]


def figurkant(skriv):
    import re
    sys.path.insert(0, str(ROT / 'tools'))
    from mangd_2026_12_04.figurer import kant
    for fil in sorted({k[0] for k in KANT}):
        src, bank = las(fil)
        for f, uid, et in KANT:
            if f != fil:
                continue
            a, b = spann(src, uid)
            blk = src[a:b]
            svgs = re.findall(r'<svg[\s\S]*?</svg>', bank[uid]['t'])
            assert len(svgs) == 1, uid
            gl = json.dumps(svgs[0], ensure_ascii=False)[1:-1]
            ny = json.dumps(kant(svgs[0], et), ensure_ascii=False)[1:-1]
            assert blk.count(gl) >= 1 and gl != ny, uid
            src = src[:a] + blk.replace(gl, ny) + src[b:]
            print(fil, uid, 'vit kant:', ', '.join(et))
        if skriv:
            (ROT / fil).write_text(src, encoding='utf-8', newline='')


if __name__ == '__main__':
    if '--figurer' in sys.argv:
        figurkant('--skriv' in sys.argv)
    else:
        main('--skriv' in sys.argv)
