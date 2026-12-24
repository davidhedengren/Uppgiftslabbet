"""”Tar girig bäst först ut först” blir ”tar girig bäst först ut härnäst” (språkgranskning 2026-12-23).

Det dubbla ”först” låter klumpigt. Tio uppgifter (2.14, 2.27 och de jämna 2.174–2.188) frågar vilken ruta eller nod girig bäst först
och A* tar ut ur öppna listan. Båda frågorna skrivs med ”härnäst”, som 2.173–2.187 redan gör. Ändrar t och delkortens
fråga; svaren är desamma. Idempotent; torrkörning utan --skriv.
"""
import json
import os
import re
import sys

BANK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'uppgifterai.js')
IDS = ['2.14', '2.27'] + [f'2.{n}' for n in range(174, 189, 2)]
PAR = [(r'tar girig bäst först ut först\?', 'tar girig bäst först ut härnäst?'), (r'tar A\* ut först\?', 'tar A* ut härnäst?')]


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    U = {u['id']: u for u in bank}
    for id_ in IDS:
        u = U[id_]
        for o in [u] + u.get('spelDelar', []):
            for f in ('t', 'fraga'):
                if isinstance(o.get(f), str):
                    for g, n in PAR:
                        o[f] = re.sub(g, n, o[f])
        allt = json.dumps(u, ensure_ascii=False)
        assert 'ut först?' not in allt and 'girig bäst först ut härnäst?' in allt, id_
    rest = [u['id'] for u in bank if 'girig bäst först ut först' in json.dumps(u, ensure_ascii=False)]
    assert not rest, rest
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    print(f'{len(IDS)} uppgifter. Ändrad: {ut != src}')
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
