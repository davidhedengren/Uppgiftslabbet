# -*- coding: utf-8 -*-
"""Fristående delkort utan överflödiga data i Kunskapsgymmet (användarens finslipning 2026-12-16, punkt 3).

Fy1 8.5 (kylskåpet): i kedjan a → b → c visade Kunskapsgymmet hela inledningen (effekt, drifttid och elpris)
överst, även i begreppsfrågan c, som inte använder några av talen. Uppgiften får `kgFristaendeDelar: true`
(samma mekanism som AI-bankens minimax): varje delkort visas för sig med sin egen text, och varje text har bara
de data som delen behöver. a: effekt och drifttid. b: årsenergin och elpriset. c: bara situationen, med
förutsättningen att ingen värme går ut ur rummet (överlämningen KVALITETSLYFT_ATERKOPPLING_UTAN_AI.md).

Uppgiftslabbets text (`t`), `spelIntro`, `fraga`, facit, rättning och id:n är oförändrade. Logg:
agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md.

    python tools/bygg-fy1-fristaende-delkort-2026-12-16.py          # kontrollera
    python tools/bygg-fy1-fristaende-delkort-2026-12-16.py --skriv  # skriv uppgifter.js
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('forsta_omgangen', HERE / 'bygg-fy1-aterkoppling-2026-12-16.py')
forsta = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(forsta)

FIL = HERE.parent / 'uppgifter.js'

INTRO = '<p>Ett kylskåp har effekten 120 W när kompressorn arbetar. Den arbetar 30 % av tiden. Elpriset är 2,5 kr/kWh.</p>'

# uppgifts-id → {etikett: (gammal t, ny t)}
DELTEXTER = {
    '8.5': {
        'a': (INTRO + '<p>Hur mycket elenergi används under 365 dagar?</p>',
              '<p>Ett kylskåp har effekten 120 W när kompressorn arbetar. Den arbetar 30 % av tiden.</p>'
              '<p>Hur mycket elenergi används under 365 dagar?</p>'),
        'b': (INTRO + '<p>Ett kylskåp använder 315,4 kWh under ett år. Vad kostar elen?</p>',
              '<p>Ett kylskåp använder 315,4 kWh under ett år. Elpriset är 2,5 kr/kWh.</p>'
              '<p>Vad kostar elen?</p>'),
        'c': (INTRO + '<p>Vad händer med rummets temperatur om ett kylskåp lämnas igång med dörren öppen?</p>',
              '<p>Ett kylskåp står igång i ett rum, och dörren har lämnats öppen. Anta att ingen värme går ut genom '
              'rummets väggar eller fönster.</p><p>Vad händer med rummets temperatur?</p>'),
    },
}


def med_flagga(q):
    """Lägg kgFristaendeDelar: true direkt efter spelIntro (samma plats som i AI-banken spelar ingen roll för
    Kunskapsgymmet, men en fast plats ger en liten och läsbar diff)."""
    ut = {}
    for k, v in q.items():
        ut[k] = v
        if k == 'spelIntro':
            ut['kgFristaendeDelar'] = True
    assert 'kgFristaendeDelar' in ut
    return ut


def main():
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    antal = 0
    for uid, delar in DELTEXTER.items():
        q = finns[uid]
        a, b = forsta.span(src, uid)
        indrag = src[src.rindex('\n', 0, a) + 1:a]
        dump = lambda obj: json.dumps(obj, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag)
        assert dump(q) == src[a:b], f'{uid}: omformatering ändrar texten'
        ny = json.loads(json.dumps(q, ensure_ascii=False))
        if ny.get('kgFristaendeDelar') is not True:
            assert 'kgFristaendeDelar' not in ny
            ny = med_flagga(ny)
            antal += 1
        for et, (gammal, nyt) in delar.items():
            d = [x for x in ny['spelDelar'] if x['etikett'] == et]
            assert len(d) == 1, (uid, et)
            d = d[0]
            if d['t'] == nyt:
                continue
            assert d['t'] == gammal, (uid, et, d['t'])
            d['t'] = nyt
            antal += 1
        src = src[:a] + dump(ny) + src[b:]
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    for q0, q1 in zip(bank, ut):
        if q0['id'] not in DELTEXTER:
            assert q0 == q1, q0['id']
            continue
        # Bara flaggan och delkortens t får skilja sig.
        rensa = lambda q: {k: ([{kk: vv for kk, vv in d.items() if kk != 't'} for d in v] if k == 'spelDelar' else v)
                           for k, v in q.items() if k != 'kgFristaendeDelar'}
        assert rensa(q0) == rensa(q1), q0['id']
    print(f'{len(DELTEXTER)} uppgifter, {antal} ändringar')
    if '--skriv' in sys.argv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL.name)


if __name__ == '__main__':
    main()
