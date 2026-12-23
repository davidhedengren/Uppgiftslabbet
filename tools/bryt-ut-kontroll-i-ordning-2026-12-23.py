"""Omgång 159: faktoriseringskort i Ma1 där förklaringen hade hamnat mitt i kontrollräkningen.

I sex kontroller stod stycket "Termerna i parentesen …" mellan vänster- och högerledet. Det flyttas till efter
uträkningen. Steget om potensen säger i rubriken vad som finns i alla termer och i stycket varför det går att bryta ut.

Kör:  python -X utf8 tools/bryt-ut-kontroll-i-ordning-2026-12-23.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).with_name('sprak')))
from kortbyte import Kortbyte

KLART = '<p>Termerna i parentesen har ingen gemensam faktor kvar, så det finns inget mer att bryta ut.</p>'
MITT = re.compile(re.escape(KLART) + r'(<div class="facit-matte">\\\[=[^<]*</div>)(?=</li>)')
POTENS = re.compile(r'Bryt ut den lägsta potensen som finns i alla termer</p><p>(Alla termer innehåller [^<]*?)\.</p>')


def rad(text):
    text = MITT.sub(lambda m: m.group(1) + KLART, text)
    return POTENS.sub(lambda m: m.group(1) + '</p><p>Den lägsta potensen som finns i alla termer kan brytas ut.</p>', text)


def alla(o):
    if isinstance(o, str):
        return rad(o)
    if isinstance(o, list):
        return [alla(x) for x in o]
    if isinstance(o, dict):
        return {k: alla(v) for k, v in o.items()}
    return o


k = Kortbyte('ma1')
for uid, q in list(k.Q.items()):
    if 'lägsta potensen' in str(q.get('s')) or 'inget mer att bryta ut' in str(q.get('s')):
        ny = alla(k.kopia(uid))
        if ny != q:
            k.byt(ny)
print(*k.spara('--skriv' in sys.argv))
