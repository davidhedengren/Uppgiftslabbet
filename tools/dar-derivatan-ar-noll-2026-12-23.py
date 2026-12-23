# -*- coding: utf-8 -*-
r"""Omgång 120: "funktionsvärdena i nollställena" blir "funktionsvärdena där derivatan är noll".

I ett nollställe är funktionsvärdet 0. Facit menade derivatans nollställen, men det stod inte.
Nio frågor om största och minsta värde hade funktionen sist, efter "för" eller kolon. Nu står den i meningen.
3.337 visade sig då vara samma uppgift som 3.141 och har fått en ny funktion, där derivatans ena nollställe
ligger utanför intervallet.

Kör:  python -X utf8 tools/dar-derivatan-ar-noll-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
RUBRIK = re.compile(r'(<p class="facit-rubrik">(?:Beräkna|Jämför) [^<]*?) i nollställe(?:t|na)(?= och i |</p>)')
FRAGOR = {
    '2.339': r'<p>Bestäm det största och det minsta värdet av \(f(x)=x^3-3x^2-9x+4\) i intervallet \(-4\le x\le5\).</p>',
    '2.340': r'<p>Bestäm det största och det minsta värdet av \(f(x)=x^4-4x^2+2\) i intervallet \(-3\le x\le3\).</p>',
    '2.341': r'<p>Bestäm det största och det minsta värdet av \(f(x)=-x^3+6x^2-9x+5\) i intervallet \(0\le x\le5\).</p>',
    '2.342': r'<p>Bestäm det största och det minsta värdet av \(f(x)=x^3-6x+2\) i intervallet \(-3\le x\le4\).</p>',
    '2.343': r'<p>Bestäm det största och det minsta värdet av \(f(x)=\dfrac{x^4}{4}-2x^2+x\) i intervallet \(-3\le x\le3\).</p>',
    '3.02': r'<p>Använd derivata för att bestämma det största och det minsta värdet av \(f(x)=x^3-3x^2+2\) då \(-1\le x\le3\).</p>',
    '3.08': r'<p>Använd derivata för att bestämma det största och det minsta värdet av \(f(x)=x^4-4x^2\) då \(-3\le x\le2\).</p>',
    '3.14': r'<p>Använd derivata för att bestämma det största och det minsta värdet av \(f(x)=-x^2+6x-5\) då \(0\le x\le5\).</p>',
    '3.337': r'<p>Bestäm det största och det minsta värdet av \(f(x)=x^3-27x\) då \(-2\le x\le6\).</p>',
}
RUBRIKER = {
    '3.706': ('Extrempunkterna ligger vid nollställena \\(-3\\) och \\(1\\)', 'Extrempunkterna ligger där derivatan är noll: \\(x=-3\\) och \\(x=1\\)'),
}

S337 = (
    '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
    r'<li><p class="facit-rubrik">Lös \(f\'(x)=0\)</p><div class="facit-matte">\[f\'(x)=3x^2-27\]</div>'
    r'<div class="facit-matte">\[3x^2-27=0\quad\Leftrightarrow\quad x=\pm3\]</div>'
    r'<p>Bara \(x=3\) ligger i intervallet \(-2\le x\le6\).</p></li>'
    r'<li><p class="facit-rubrik">Beräkna funktionsvärdet där derivatan är noll</p><div class="facit-matte">\[f(3)=27-81=-54\]</div></li>'
    r'<li><p class="facit-rubrik">Beräkna funktionsvärdena i ändpunkterna</p><div class="facit-matte">\[f(-2)=-8+54=46\]</div>'
    r'<div class="facit-matte">\[f(6)=216-162=54\]</div></li></ol>'
    r'<p class="facit-svar"><strong>Svar:</strong> Det största värdet är 54 och det minsta är \(-54\).</p></div>').replace("\\'", "'")


def rubriker(s):
    s = RUBRIK.sub(r'\1 där derivatan är noll', s)
    return s.replace('Beräkna funktionsvärdet där derivatan är noll</p><div class="facit-matte">\\[f(0)', 'Beräkna funktionsvärdena där derivatan är noll</p><div class="facit-matte">\\[f(0)') \
            .replace('Beräkna funktionsvärdet där derivatan är noll</p><div class="facit-matte">\\[f(-1)', 'Beräkna funktionsvärdena där derivatan är noll</p><div class="facit-matte">\\[f(-1)') \
            .replace('Beräkna funktionsvärdet i ändpunkterna', 'Beräkna funktionsvärdena i ändpunkterna') \
            .replace('Jämför funktionsvärden där', 'Jämför funktionsvärdena där')


if __name__ == '__main__':
    for kurs in ('mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in k.Q:
            q = k.kopia(uid)
            q['s'] = rubriker(q.get('s') or '')
            for d in q.get('spelDelar') or []:
                if d.get('s'):
                    d['s'] = rubriker(d['s'])
            if kurs == 'mato1' and uid in RUBRIKER:
                a, b = RUBRIKER[uid]
                assert a in q['s'] or b in q['s'], uid
                q['s'] = q['s'].replace(a, b)
            if kurs == 'mato1' and uid in FRAGOR:
                assert not q.get('spelDelar') and '<svg' not in q['t'], uid
                q['t'] = FRAGOR[uid]
            if kurs == 'mato1' and uid == '3.337':
                q['s'], q['rättSvar'] = S337, [54, -54]
            if q['s'] != (k.Q[uid].get('s') or '') or q['t'] != k.Q[uid]['t'] or q.get('spelDelar') != k.Q[uid].get('spelDelar'):
                k.byt(q)
        print(kurs, end=': ')
        print(*k.spara(SKRIV))
