"""Specifika facitrubriker i fyra kort från omgång 30 (derivata_polynom 2026-12-09).

tools/facit-rubriker-2026-10-27.test.js godtar inte allmänna rubriker som ”Lös ekvationen”. Samma ändring finns i
byggskriptet tools/bygg-ma3-derivata-polynom-2026-12-09.py.

  python tools/fix-ma3-rubriker-2026-12-09.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import bankpatch  # noqa: E402

FIL = str(Path(__file__).parent.parent / 'uppgiftermato1.js')
GAMMAL = '<p class="facit-rubrik">Lös ekvationen</p>'
NY = {
    '2.1571': r'<p class="facit-rubrik">Sätt \(6x+12=0\) och lös ut \(x\)</p>',
    '2.1576': r'<p class="facit-rubrik">Sätt \(3x^2-12=0\) och lös ut \(x^2\)</p>',
    '2.1578': r'<p class="facit-rubrik">Sätt \(10x-20=0\) och lös ut \(x\)</p>',
    '2.1589': r'<p class="facit-rubrik">Sätt \(3x^2-3=24\) och lös ut \(x^2\)</p>',
}


def main():
    src = open(FIL, encoding='utf-8').read()
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    for uid in NY:
        traff = [q for q in bank if q['id'] == uid]
        assert len(traff) == 1 and traff[0]['tillagd'] == 'ma3 derivata_polynom 2026-12-09', uid

    def byt(uid):
        def fn(q):
            assert q['s'].count(GAMMAL) == 1, uid
            q['s'] = q['s'].replace(GAMMAL, NY[uid])
        return fn

    bankpatch.andra(FIL, {uid: byt(uid) for uid in NY})
    print('ändrat', list(NY))


if __name__ == '__main__':
    main()
