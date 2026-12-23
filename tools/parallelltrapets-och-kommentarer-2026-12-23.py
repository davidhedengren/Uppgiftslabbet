# -*- coding: utf-8 -*-
"""Omgång 108: "en parallelltrapets" och "en parallellogram" i alla kurser, och kommentarer som förklarar i stället för att bara neka.

Kör:  python -X utf8 tools/parallelltrapets-och-kommentarer-2026-12-23.py [--skriv]
"""
import json, os, re, sys
ROT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROT, 'tools', 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ')
ORD = [(re.compile(a), b) for a, b in [
    (r'\b([Ee])tt ((?:parallell)?trapets|parallellogram)\b', r'\1n \2'),
    (r'\b([Pp])arallelltrapetsets\b', r'\1arallelltrapetsens'),
    (r'\bde två parallelltrapetsen\b', 'de två parallelltrapetserna'),
    (r'\b([Pp])arallelltrapetset\b', r'\1arallelltrapetsen'),
    (r'\b([Tt]vå|[Tt]vå lika|fem|alla) ((?:parallell)?trapets)\b', r'\1 \2er'),
    (r'\b([Pp])arallellogrammet(s?)\b', r'\1arallellogrammen\2'),
    (r'\bett mol\b', 'en mol'),
    (r'\b([Tt])rapetsets\b', r'\1rapetsens'),
    (r'\bSummera trapetsen\b', 'Summera trapetserna'),
]]
SNABB = re.compile('rapets|arallellogram|ett mol')
KORT = {
    'ma1': {
        '1.32': [('En trapets har arean', 'En parallelltrapets har arean'), ('För en viss trapets', 'För en viss parallelltrapets')],
        '1.438': [('En trapets har positiva', 'En parallelltrapets har positiva')],
    },
    'fy1': {
        '8.195': [('→Tvärsnittsarean påverkar resistansen.', 'Resistansen beror på trådens längd, material och tvärsnittsarea.')],
        '8.260': [('Detta beskriver inte potentialskillnad.', 'Enligt \\(U=RI\\) är 1 V lika med 1 ampere gånger 1 ohm, inte 1 ampere per ohm.'),
                  ('Watt per sekund är inte enheten för potentialskillnad.', '1 V är 1 watt per ampere, inte 1 watt per sekund.')],
        '8.265': [('Det skulle beskriva ström och är dessutom 12 A.', '12 C per sekund är strömmen 12 A, inte en spänning.')],
        '8.361': [('Effekten kan vara olika.', 'Effekten är \\(P=RI^2\\). Samma ström ger olika effekt när resistanserna är olika.')],
        '8.218': [('→Strömmen beror på hela kretsen.', 'Strömmen beror på hela kretsen. Den blir större när resistansen utanför batteriet är liten.')],
        '4.479': [('Jämvikten avgör storleken.', 'Lådan står stilla, så krafterna på den måste vara lika stora.')],
        '9.272': [('Den håller inte ihop atomen.', 'Den verkar bara på mycket korta avstånd, till exempel vid betasönderfall i kärnan.')],
        '9.273': [('Den påverkar inte partikelomvandlingar.', 'Den är försumbar mellan så små partiklar och kan inte ändra en kvarks typ.')],
        '4.754': [('B påverkas av fjädern.', 'Fjädern påverkar B med en kraft åt höger, och den pilen finns i figuren.')],
        '4.811': [('→Bordets massa spelar ingen roll.', 'Bordets massa spelar ingen roll. Normalkraften blir så stor som behövs för att boken ska ligga stilla.')],
        '4.834': [('Föremålen ska byta plats.', 'Motkraften till Kims kraft på lådan kommer från lådan och verkar på Kim.'),
                  ('→Motkraften är motriktad.', 'Motkraften pekar åt vänster, motsatt \\(F\\).')],
        '4.835': [('Astronauten påverkas av en kraft under kastet.', 'Nyckeln trycker på astronauten under kastet, så astronauten får en fart.'),
                  ('Kraften ger en förflyttning.', 'Även om astronauten börjar snurra ger kraften från nyckeln en fart åt höger.')],
    },
    'fy2': {
        '5.443': [('→Pilen går uppåt.', 'Pilen går uppåt, och det betyder att luminositeten ökar.'),
                  ('Stjärnan flyttar sig i diagrammet.', 'Pilen går både åt höger och uppåt, så både temperaturen och luminositeten ändras.')],
        '3.498': [('Flödet ändras fortfarande.', 'Flödet genom spolen ändras när magneten rör sig, så det induceras en spänning.')],
    },
}
# "→" före den gamla texten: byt bara när hela strängen är just den texten.


def ga(o, par, sedda):
    if isinstance(o, str):
        for i, (a, b) in enumerate(par):
            if a.startswith('→'):
                if o in (a[1:], b):
                    sedda.add(i)
                    o = b
            elif b in o:
                sedda.add(i)
            elif a in o:
                sedda.add(i)
                o = o.replace(a, b)
        if '<svg' not in o and 'data:image' not in o:
            for m, b in ORD:
                o = m.sub(b, o)
        else:
            delar = re.split(r'(<svg[\s\S]*?</svg>|<img[^>]*>)', o)
            for j in range(0, len(delar), 2):
                for m, b in ORD:
                    delar[j] = m.sub(b, delar[j])
            o = ''.join(delar)
        return o
    if isinstance(o, list):
        return [ga(x, par, sedda) for x in o]
    return {k: (ga(v, par, sedda) if k in FALT else v) for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            par, sedda = KORT.get(kurs, {}).get(uid, []), set()
            if not par and not SNABB.search(json.dumps(k.Q[uid], ensure_ascii=False)):
                continue
            q = ga(k.kopia(uid), par, sedda)
            assert len(sedda) == len(par), (kurs, uid, sedda)
            if q != k.Q[uid]:
                print(kurs, uid)
                k.byt(q)
        k.spara('--skriv' in sys.argv)
