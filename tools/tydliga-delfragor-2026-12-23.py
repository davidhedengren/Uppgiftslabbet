# -*- coding: utf-8 -*-
"""Omgång 102: delfrågor som går att förstå när de visas en i taget, och villkoret efter situationen.

"Hur många mol kvävgas är det?" kunde gälla före eller efter påfyllningen, och "Bestäm spännkraften" före eller efter att
kulan slog i golvet. Tio kort började med "Bortse från luftmotstånd." innan eleven visste vad uppgiften handlade om.
I Fy2 hette samma storhet både skenbar och apparent magnitud.

Kör:  python -X utf8 tools/tydliga-delfragor-2026-12-23.py [--skriv]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

LUFT = 'Bortse från luftmotståndet.'
# Kort där villkoret står först i en inledning som är gemensam för alla delar.
FLYTTA = ('3.394', '3.395', '3.397', '3.399', '3.400', '3.402', '3.409', '6.512')
BYT = {
    '3.395': [('Vilken fart (km/h) får den från dubbla höjden?', 'Vilken fart når den marken med om den släpps från dubbla höjden?')],
    '3.403': [('<p>Bortse från luftmotstånd.</p><p>', '<p>'), ('från samma ställe. Hur långt', 'från samma ställe. ' + LUFT + ' Hur långt')],
    '3.408': [('En boll skjuts upp med \\(u\\)', 'En boll skjuts rakt upp med farten \\(u\\)'), ('En pil skjuts upp med \\(u\\)', 'En pil skjuts rakt upp med farten \\(u\\)'),
              ('efter 8,00 s med 39,4 m/s', 'efter 8,00 s med farten 39,4 m/s')],
    '4.362': [('<p>Bortse från jordens rotation.</p><p>Bestäm tyngdaccelerationen på höjden 350 km över ytan.</p>',
               '<p>Bestäm tyngdaccelerationen på höjden 350 km över jordytan. Bortse från jordens rotation.</p>')],
    '4.695': [('<p>Anta att accelerationen är konstant. Vid', '<p>Vid'), ('på sträckan 0,41 m. Hur', 'på sträckan 0,41 m. Anta att accelerationen är konstant. Hur')],
    '4.656': [('Bestäm accelerationen.', 'Bestäm accelerationen innan B slår i golvet.'), ('Bestäm spännkraften.', 'Bestäm spännkraften innan B slår i golvet.')],
    '5.99': [('Vilken fart får vagnen?', 'Vilken fart ger fjädern den första vagnen?')],
    '5.583': [('<li>Hur stor effekt krävs?</li>', '<li>Hur stor effekt krävs när vagnen dras med den konstanta farten 2,20 m/s?</li>'),
              ('Effekt vid konstant fart: \\(P=Fv\\), störst', 'Effekt: \\(P=Fv\\), störst')],
    '6.202': [('Hur många mol kvävgas är det?', 'Hur många mol kvävgas finns i tanken från början?')],
    '7.166': [('Vilken sluttemperatur får ämnena?', 'Vilken sluttemperatur får blandningen?')],
}
KAST = 'Boll A kastas rakt upp från marken med 14,0 m/s. Samtidigt kastas boll B rakt upp från 22 m höjd med 3,5 m/s.'


def ga(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [ga(x, f) for x in o]
    return {k: ga(v, f) for k, v in o.items()} if isinstance(o, dict) else o


def flytta(s):
    return re.sub(r'^<p>Bortse från luftmotstånd(?:et)?\.</p><p>(.*?)</p>', lambda m: '<p>%s %s</p>' % (m[1], LUFT), s)


def magnitud(s):
    return re.sub(r'([Ss])kenbar(a?)(?=(?:\s|<br\s*/?>)*magnitud)', lambda m: ('A' if m[1] == 'S' else 'a') + 'pparent' + m[2], s)


if __name__ == '__main__':
    k = Kortbyte('fy1')
    for uid in dict.fromkeys([*FLYTTA, *BYT, '3.405']):
        q = k.kopia(uid)
        for a, b in BYT.get(uid, []):
            q = ga(q, lambda s: s if b in s and a in b else s.replace(a, b))
        if uid in FLYTTA:
            q = ga(q, flytta)
        if uid == '3.405' and KAST + ' ' + LUFT not in q['t']:
            a, b = 'När är bollarna på samma höjd?', 'Hur högt över marken är bollarna när de är på samma höjd?'
            q['spelIntro'] = '<p>%s %s</p>' % (KAST, LUFT)
            q['t'] = q['spelIntro'] + '<ol type="a"><li>%s</li><li>%s</li></ol>' % (a, b)
            for d, f in zip(q['spelDelar'], (a, b)):
                d.update(fraga=f, t=q['spelIntro'] + '<p>%s</p>' % f)
        if q != k.Q[uid]:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
    k = Kortbyte('fy2')
    for uid in list(k.Q):
        q = {n: ga(v, magnitud) if n in ('t', 's', 'ledtrad', 'spelIntro', 'spelDelar', 'alternativ', 'kgInstruktion', 'svarEtiketter') else v for n, v in k.kopia(uid).items()}
        if q != k.Q[uid]:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
