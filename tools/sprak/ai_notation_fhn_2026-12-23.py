"""1.98: alternativen ”En prioritetskö sorterad efter h/f” och kommentarerna ”inga h-värden/f-värden” skrivs med h(n) och
f(n), enligt notationsbeslutet 2026-11-24 (språkgranskning 2026-12-23). Gäller både alternativ och delkortets facit.
Idempotent; torrkörning utan --skriv."""
import json
import os
import sys

BANK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'uppgifterai.js')
PAR = [('En prioritetskö sorterad efter h<', 'En prioritetskö sorterad efter h(n)<'),
       ('En prioritetskö sorterad efter f<', 'En prioritetskö sorterad efter f(n)<'),
       ('En prioritetskö sorterad efter h:', 'En prioritetskö sorterad efter h(n):'),
       ('En prioritetskö sorterad efter f:', 'En prioritetskö sorterad efter f(n):'),
       ('Trädet har inga h-värden, och ordningen är ren nivåordning.', 'Noderna har inga h(n), och ordningen är ren nivåordning.'),
       ('Det finns inga f-värden i trädet.', 'Noderna i trädet har inga f(n).')]
ALT = {'En prioritetskö sorterad efter h': 'En prioritetskö sorterad efter h(n)',
       'En prioritetskö sorterad efter f': 'En prioritetskö sorterad efter f(n)'}

src = open(BANK, encoding='utf-8', newline='').read()
i, j = src.index('['), src.rindex(']') + 1
bank = json.loads(src[i:j])
u = next(x for x in bank if x['id'] == '1.98')
for obj in [u] + u['spelDelar']:
    for gammal, ny in PAR:
        obj['s'] = obj['s'].replace(gammal, ny)
    for a in obj.get('alternativ') or []:
        a['txt'] = ALT.get(a['txt'], a['txt'])
        for gammal, ny in PAR[4:]:
            a['kommentar'] = a['kommentar'].replace(gammal, ny)
assert '-värde' not in json.dumps(u, ensure_ascii=False)
ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
print('Ändrad:', ut != src)
if '--skriv' in sys.argv and ut != src:
    open(BANK, 'w', encoding='utf-8', newline='').write(ut)
