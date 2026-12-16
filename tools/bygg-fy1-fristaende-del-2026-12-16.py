# -*- coding: utf-8 -*-
"""Enskilda fristående delkort i Fy1 (användarens finslipning 2026-12-16, punkt 3, fortsättning på 8.5).

Begreppsfrågor som sist i en uppgift inte använder inledningens data ska i Kunskapsgymmet visas som egna kort
med bara sin egen korta text. Övriga delar bildar fortfarande kedjan a → b → …. Delen får `kgFristaende: true`
och en egen `t` utan inledningens tal. Flaggan läses av `kedjaSyskon` i Kunskapsgymmets index.html
(ändringen ligger i granskning/2026-12-16/kg-fristaende-del.patch och läggs in samtidigt).

Urvalet är gjort för hand ur granskning/2026-12-16/fristaende-delkort.md (34 Fy1-kandidater). Varje del nedan är
läst tillsammans med inledningen, facit, ledtråd och alternativ: frågan går att besvara utan inledningens tal och
figur, och inget i delens facit eller kommentarer avslöjar svaret på en annan del. Utelämnade, med skäl, står i
agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md (bl.a. 8.37c, som visar a- och b-svaren, och delar som
behöver inledningens tecken, figur eller situation).

Uppgiftslabbets text (`t`), `spelIntro`, `fraga`, facit, rättning och id:n är oförändrade.

    python tools/bygg-fy1-fristaende-del-2026-12-16.py          # kontrollera
    python tools/bygg-fy1-fristaende-del-2026-12-16.py --skriv  # skriv uppgifter.js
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

# Delar vars nuvarande t är spelIntro + en fristående fråga: den nya t är frågan utan inledningen.
SVANS = [
    ('8.8', 'd'), ('8.32', 'b'), ('8.54', 'd'), ('8.60', 'c'), ('8.69', 'c'), ('8.93', 'd'), ('8.95', 'c'),
    ('8.105', 'd'), ('8.162', 'c'), ('8.164', 'c'), ('8.168', 'b'),
    ('9.1', 'c'), ('9.15', 'c'), ('9.26', 'b'), ('9.49', 'b'), ('9.67', 'b'), ('9.72', 'c'), ('9.91', 'c'),
    ('9.92', 'c'), ('9.111', 'c'), ('KG-FY1-BP-04', 'b'),
]

# Delar som behöver en egen, kortare inledning.
EGEN = {
    # Ingen egen t i dag (kortet visar inledningen med 220 Ω, 330 Ω och 9,0 V). Frågan gäller alla parallellkopplingar.
    ('8.139', 'c'): (None,
                     '<p>Två resistorer är parallellkopplade.</p>'
                     '<p>Varför blir ersättningsresistansen mindre än den minsta enskilda resistorn?</p>'),
    # ”i stället” syftar på fluor-18. Halveringstiden och transporten behövs; aktiviteten 20 GBq och klockslaget inte.
    ('9.56', 'c'): ('<p>Anta att ett liknande PET-ämne i stället har halveringstiden 10 dygn. Vad blir skillnaden om '
                    'samma startaktivitet ges och allt annat är lika?</p>',
                    '<p>Fluor-18 för PET-undersökningar har halveringstiden 110 minuter. Det framställs i en '
                    'anläggning och transporteras sedan till sjukhuset.</p>'
                    '<p>Anta att ett liknande PET-ämne i stället har halveringstiden 10 dygn. Vad blir skillnaden om '
                    'samma startaktivitet ges och allt annat är lika?</p>'),
}


def med_nycklar(d, nyt):
    """Ny t (på samma plats som förut, annars efter fraga) och kgFristaende: true direkt efter t."""
    efter = 't' if 't' in d else 'fraga'
    ut = {}
    for k, v in d.items():
        ut[k] = nyt if k == 't' else v
        if k == efter:
            ut['t'] = nyt
            ut['kgFristaende'] = True
    assert ut['t'] == nyt and ut['kgFristaende'] is True
    return ut


def planer(bank):
    finns = {q['id']: q for q in bank}
    plan = {}
    for uid, et in SVANS:
        q = finns[uid]
        d = [x for x in q['spelDelar'] if x['etikett'] == et]
        assert len(d) == 1, (uid, et)
        intro = q['spelIntro']
        gammal = d[0].get('t', '')
        if d[0].get('kgFristaende') is True:
            plan.setdefault(uid, {})[et] = (gammal, gammal)
            continue
        assert gammal.startswith(intro), (uid, et, 'börjar inte med inledningen')
        svans = gammal[len(intro):]
        assert svans.startswith('<p>') and svans.endswith('</p>') and '<svg' not in svans, (uid, et, svans)
        plan.setdefault(uid, {})[et] = (gammal, svans)
    for (uid, et), (gammal_svans, nyt) in EGEN.items():
        q = finns[uid]
        d = [x for x in q['spelDelar'] if x['etikett'] == et][0]
        gammal = d.get('t')
        if d.get('kgFristaende') is True:
            plan.setdefault(uid, {})[et] = (gammal, gammal)
            continue
        if gammal_svans is None:
            assert gammal is None, (uid, et, gammal)
        else:
            assert gammal == q['spelIntro'] + gammal_svans, (uid, et, gammal)
        plan.setdefault(uid, {})[et] = (gammal, nyt)
    return plan


def main():
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    plan = planer(bank)
    antal = 0
    for uid, delar in plan.items():
        q = finns[uid]
        assert q.get('kgFristaendeDelar') is not True, uid
        a, b = forsta.span(src, uid)
        indrag = src[src.rindex('\n', 0, a) + 1:a]
        dump = lambda obj: json.dumps(obj, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag)
        assert dump(q) == src[a:b], f'{uid}: omformatering ändrar texten'
        ny = json.loads(json.dumps(q, ensure_ascii=False))
        for i, d in enumerate(ny['spelDelar']):
            if d['etikett'] not in delar or d.get('kgFristaende') is True:
                continue
            ny['spelDelar'][i] = med_nycklar(d, delar[d['etikett']][1])
            antal += 1
        # Minst två delar ska vara kvar i kedjan, annars blir alla kort fristående ändå (det går också bra).
        src = src[:a] + dump(ny) + src[b:]
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    for q0, q1 in zip(bank, ut):
        if q0['id'] not in plan:
            assert q0 == q1, q0['id']
            continue
        rensa = lambda q: {k: ([{kk: vv for kk, vv in d.items() if kk not in ('t', 'kgFristaende')} for d in v]
                               if k == 'spelDelar' else v) for k, v in q.items()}
        assert rensa(q0) == rensa(q1), q0['id']
        for d0, d1 in zip(q0['spelDelar'], q1['spelDelar']):
            if d0['etikett'] not in plan[q0['id']]:
                assert d0 == d1, (q0['id'], d0['etikett'])
    print(f'{len(plan)} uppgifter, {sum(len(v) for v in plan.values())} delar, {antal} ändringar')
    if '--skriv' in sys.argv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL.name)


if __name__ == '__main__':
    main()
