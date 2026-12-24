# -*- coding: utf-8 -*-
r"""Omgång 211: en kraft uträttar ett arbete, och några meningar som läste illa

1. Fysikkorten skrev "uträttar arbetet" på de flesta ställen men "utför arbetet" på ett tjugotal, ibland i samma kort. Nu står
   "uträttar" (eller "gör") överallt. Ma4 behåller "Utför polynomdivision".
2. Enstaka kort: ett snöre som var fäst i ett friktionsfritt bord, "ett föremål" som blir en fallskärmshoppare, kgm/s, "huruvida"
   och svarsrader med ≈ i löpande text.

Kör:  python -X utf8 tools/arbete-utrattas-2026-12-24.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from ersatt import ersatt       # noqa: E402
from kortbyte import Kortbyte   # noqa: E402

FALT = {'t', 's', 'ledtrad', 'spelIntro', 'fraga', 'txt', 'kommentar'}
MENING = re.compile(r'(?<!\w)([Uu])tför(t?)(?!\w)(?=[^.?!:<]*arbet)|(?<!\w)([Uu])tför(t?)(?!\w)(?<=arbete har motorn utfört)')


def byt(text):
    return MENING.sub(lambda m: ('U' if (m.group(1) or m.group(3)) == 'U' else 'u') + ('trättat' if (m.group(2) or m.group(4)) else 'trättar'), text)


def rek(o):
    andrad = False
    for k, v in (o.items() if isinstance(o, dict) else enumerate(o)):
        if isinstance(v, (dict, list)):
            andrad |= rek(v)
        elif isinstance(v, str) and k in FALT and 'tför' in v:
            n = byt(v)
            if n != v:
                o[k] = n
                andrad = True
    return andrad


EGNA = {
    'fy1': {
        '3.728': [('</strong> \\(R_x\\approx628{,}3\\) N, \\(R_y\\approx97{,}4\\) N och R ≈ 635,8 N.',
                   '</strong> \\(R_x\\) är cirka 628,3 N och \\(R_y\\) cirka 97,4 N. Resultanten är cirka 635,8 N.')],
        # arbetet står i meningen före
        '8.813': [('Vilket arbete utför fältet', 'Vilket arbete uträttar fältet')],
        '5.328': [('En maskin utför 18 kJ arbete på 30 s.', 'En maskin uträttar arbetet 18 kJ på 30 s.')],
    },
    'fy2': {
        '1.96': [('En puck med massan 0,30 kg är fäst i ett 80,0 cm långt snöre som är fäst i ett friktionsfritt bord. Snöret tål 25,0 N. Hur snabbt kan pucken röra sig utan att snöret går av?',
                  'En puck med massan 0,30 kg glider i en cirkel på ett bord. Den sitter i ett 80,0 cm långt snöre, och snörets andra ände är fäst i bordet. Snöret tål 25,0 N. '
                  'Bortse från friktionen. Vilken fart kan pucken högst ha utan att snöret går av?'),
                 ('Pucken kan röra sig med högst 8,2 m/s.', 'Pucken kan högst ha farten 8,2 m/s.')],
        '4.519': [('kgm/s', 'kg·m/s')],
        '3.74': [('Hur stort arbete utför det elektriska fältet', 'Hur stort arbete uträttar det elektriska fältet')],
    },
    'ma1': {
        '5.211': [('främst om huruvida en observerad skillnad rimligen kan förklaras av slumpvariation.', 'främst om ifall en observerad skillnad rimligen kan förklaras av slumpvariation.'),
                  ('Signifikans handlar om huruvida skillnaden', 'Signifikans handlar om ifall skillnaden')],
        '3.217': [('8 487,20 kr ≈ 8 487 kr', '8 487,20 kr, alltså cirka 8 487 kr')],
    },
    'matf1': {
        '4.685': [('Ett föremål faller med luftmotstånd. Farten', 'En fallskärmshoppare faller genom luften och har inte löst ut skärmen än. Farten'),
                  ('Föremålet startar med farten 0. Vilken fart närmar sig föremålet efter lång tid?', 'Hopparen startar med farten 0. Vilken fart närmar sig hopparen efter lång tid?')],
    },
    'mato1': {
        '4.480': [('</strong> \\(AT\\) ≈ 646,4 m, avståndet till linjen ≈ 570,8 m', '</strong> Avståndet \\(AT\\) är cirka 646,4 m, och tornet ligger som närmast cirka 570,8 m från linjen \\(AB\\).')],
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            egna = EGNA.get(kurs, {}).get(uid)
            fysik = kurs in ('fy1', 'fy2') and 'tför' in str(k.Q[uid])
            if not egna and not fysik:
                continue
            q = k.kopia(uid)
            andrad = bool(ersatt(q, egna)) if egna else False
            if fysik:
                andrad |= rek(q)
            if andrad:
                k.byt(q)
        k.spara(skriv)
