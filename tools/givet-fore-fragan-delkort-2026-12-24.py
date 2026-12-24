# -*- coding: utf-8 -*-
r"""Omgång 191: det som är givet står före frågan även när en del visas ensam

Kunskapsgymmet visar en del i taget. I 50 delar i Ma1 stod det kända mellanresultatet i kursiv efter frågan
("Bestäm f(f(0)). Du kan använda att f(0)=2."), och i en del fysikkort kom frågan före själva situationen
("Beräkna rörelseenergin. En löpare med massan 65 kg springer …"). Hela kortets frågetext är oförändrad.

.txt-filen: "id+del | delens nya fråga", "id+i | ny gemensam inledning" (tom = ingen inledning).

Kör:  python -X utf8 tools/givet-fore-fragan-delkort-2026-12-24.py [--skriv]
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

EM = re.compile(r'<p><em>(?:(?!</em>).)*</em></p>', re.S)
BLOCK = re.compile(r'<p>(?:(?!</?p>).)*</p>|<div class="spel-en-del">(?:(?!</?div).)*</div>', re.S)


def ny_ma(t, ny):
    """Byt delens fråga (blocket före den kursiva raden, annars det sista blocket) och ta bort den kursiva raden."""
    if f'<p>{ny}</p>' in t:
        return t
    em = list(EM.finditer(t))
    slut = em[-1].start() if em else len(t)
    if em:
        t = t[:slut] + t[em[-1].end():]
    b = list(BLOCK.finditer(t[:slut]))
    if len(b) < 2:
        raise SystemExit('hittar inte frågan: ' + t[-200:])
    b = b[-1]
    ut = t[:b.start()] + f'<p>{ny}</p>' + t[b.end():]
    return ut


BORT = {'3.135', '7.29', '7.30', '7.72'}   # frågan stod i inledningen: hela delens text är den nya

# hela kortet börjar med samma inledning som delkorten; frågan får ett eget stycke
HELA = {
    '4.735': ('<p>Beräkna gravitationskraften. Avståndet mäts mellan tyngdpunkterna.</p>', '<p>Avståndet mäts mellan tyngdpunkterna.</p><p>Beräkna gravitationskraften.</p>'),
    '4.720': (' Hur stort är luftmotståndet?</p><ol', '</p><p>Hur stort är luftmotståndet?</p><ol'),
    '3.358': (' Beräkna kraften per meter ledare.</p><ol', '</p><p>Beräkna kraften per meter ledare.</p><ol'),
}

rader, kurs = {}, None
for rad in Path(__file__).with_suffix('.txt').read_text(encoding='utf-8').splitlines():
    if rad.startswith('# '):
        kurs = rad[2:].strip(); rader[kurs] = []
    elif rad.strip():
        uid, ny = rad.split(' |', 1)
        rader[kurs].append((uid[:-1], uid[-1], ny.strip()))

for kurs, lista in rader.items():
    k = Kortbyte(kurs)
    intro = {u: ny for u, d, ny in lista if d == 'i'}
    for uid, del_, ny in lista:
        q = k.kopia(uid)
        fore = repr(q)
        if del_ == 'i':
            q['spelIntro'] = f'<p>{ny}</p>' if ny else ''
            if kurs in ('fy1', 'fy2') and uid in HELA:
                q['t'] = q['t'].replace(*HELA[uid])
        else:
            d = next(x for x in q['spelDelar'] if x['etikett'] == del_)
            if kurs == 'ma1':
                d['t'] = f'<p>{ny}</p>' if uid in BORT else ny_ma(d['t'], ny)
            else:
                d['fraga'] = ny
                d['t'] = (q.get('spelIntro') or '') + f'<p>{ny}</p>'
        if repr(q) != fore:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
