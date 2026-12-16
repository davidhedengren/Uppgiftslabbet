r"""Kvalitetslyftet fas 5, Ma1a (2026-12-16): efterjustering av lösningar som redan är inskrivna.

Byggskripten i fas 5 hoppar över uppgifter som redan har markeringen `ändrad`, så en rättelse i ett byggskript når inte
banken av sig själv. Här räknas lösningen (`s`, även delkortens) om med byggskriptets nuvarande funktion och skrivs in.
Övriga fält rörs inte.

- 3.152 (förändringsfaktor): tre formelrader var bredare än mobilskärmen och har brutits.

  python tools/bygg-fas5-ma1-efterjustering-2026-12-16.py [--skriv]
"""
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from fas5_hjalp import span, hart_mellanslag  # noqa: E402

FIL = 'uppgifterma1.js'
JUSTERA = {'bygg-fas5-ma1-forandringsfaktor-2026-12-16.py': ['3.152']}


def modul(namn):
    spec = importlib.util.spec_from_file_location(namn.replace('-', '_')[:-3], HERE / namn)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    path = HERE.parent / FIL
    src = path.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    andrade = set()
    for skript, ids in JUSTERA.items():
        m = modul(skript)
        for uid in ids:
            g = finns[uid]
            ny = m.ANDRINGAR[uid](g)
            q = json.loads(json.dumps(g))
            q['s'] = hart_mellanslag(ny['s'])
            for dq, dd in zip(q.get('spelDelar') or [], ny.get('delar') or []):
                if 's' in dd:
                    dq['s'] = hart_mellanslag(dd['s'])
            if q == g:
                continue
            a, b = span(src, uid)
            indrag = src[src.rindex('\n', 0, a) + 1:a]
            src = src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]
            andrade.add(uid)
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    for q0, q1 in zip(bank, ut):
        if q0['id'] not in andrade:
            assert q0 == q1, q0['id']
        else:
            assert {k: v for k, v in q0.items() if k not in ('s', 'spelDelar')} == \
                   {k: v for k, v in q1.items() if k not in ('s', 'spelDelar')}, q0['id']
    print('justerade:', sorted(andrade))
    if '--skriv' in sys.argv:
        with open(path, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL)


if __name__ == '__main__':
    main()
