# -*- coding: utf-8 -*-
"""Omgång 105: facit säger inte samma sak två gånger, mellanleden går att slå på räknaren och ingenting "tar ut sig".

"Att ta ut sig" är att bli slutkörd. En faktor förkortas bort, en term försvinner och två krafter tar ut varandra.

Kör:  python -X utf8 tools/facit-utan-upprepning-2026-12-23.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TIDLOS = '<p>Formeln behöver inte tiden.</p>'
BYT = {
    'fy1': {
        '3.74': [(TIDLOS, '')], '3.93': [(TIDLOS, '')], '3.124': [(TIDLOS, '')],
        '2.48': [('ta ut sig i ett medelvärde', 'försvinna i ett medelvärde')],
        '2.49': [('ta ut sig i subtraktionen', 'försvinna i subtraktionen')],
        '6.105': [('Lufttrycket tar ut sig', 'Tryckskillnaden kommer från vattnet ovanför'),
                  ('Lufttrycket verkar både vid ytan och på djupet. Skillnaden på 700 kPa beror bara på vattnet ovanför.',
                   'Lufttrycket verkar både vid ytan och på djupet, så det påverkar inte skillnaden på 700 kPa.')],
        '4.1250': [('(g tar ut sig)', '(\\(g\\) förkortas bort)')],
        '4.1237': [('Vad tar ut sig?', 'Vad förkortas bort?')],
        '4.980': [('så den tar ut sig.', 'så de två krafterna tar ut varandra.')],
        '4.983': [('Snörkraften tar ut sig.', 'Snörkrafterna på klossarna tar ut varandra.')],
        '4.984': [('Snörkraften tar ut sig.', 'Snörkrafterna på klossarna tar ut varandra.')],
        '2.268': [('En större sträcka ökar kvoten, medan en kortare tid också ökar den. Måtten får variera oberoende.',
                   'Kvoten blir störst när sträckan är så lång och tiden så kort som mätintervallen tillåter.')],
        '5.639': [('1\\,500\\cdot19{,}44^2', '1\\,500\\cdot19{,}444^2'), ('11\\,200\\cdot8{,}44\\', '11\\,200\\cdot8{,}444\\'),
                  ('s_r=19{,}44\\cdot0{,}80\\approx15{,}6\\ \\mathrm m', 's_r=19{,}444\\cdot0{,}80\\approx15{,}556\\ \\mathrm m'),
                  ('Det återstår 24,0 − 15,6 = 8,4 m att bromsa på.', 'Det återstår 24,0 − 15,556 = 8,444 m att bromsa på.')],
    },
    'fy2': {'6.306': [('så det tar ut sig.', 'så de två effekterna tar ut varandra.')]},
    'ma1': {
        '1.403': [('Biljettpriset tar ut sig.', 'Biljettpriset försvinner i subtraktionen.')],
        '1.478': [('Strömmens fart tar ut sig vid addition:', 'Strömmens fart försvinner vid additionen:')],
        '2.436': [('tar ut sig i \\((a+10)-a\\)', 'försvinner i \\((a+10)-a\\)')],
        '4.586': [('Radien \\(r\\) tar ut sig,', 'Radien \\(r\\) försvinner i subtraktionen,')],
        '0.1228': [('<p>Glas B har störst andel saft.</p>', '<p>0,286 är störst, och det är glas B.</p>')],
        '2.645': [('<p>Graferna skär varandra i tre punkter: i \\(x=2\\), i \\(x=4\\) och nära \\(x=-0{,}8\\).</p>',
                   '<p>Två av dem har \\(x=2\\) och \\(x=4\\). Den tredje ligger nära \\(x=-0{,}8\\).</p>')],
        '5.678': [('I A ligger punkterna nästan på en stigande rät linje: \\(r=0{,}97\\).', 'Sambandet är starkt och positivt: \\(r=0{,}97\\).'),
                  ('I B faller punkterna, men med stor spridning: \\(r=-0{,}75\\).', 'Sambandet är negativt men svagare än i A: \\(r=-0{,}75\\).'),
                  ('I C syns ingen tydlig stigande eller fallande trend: \\(r=0{,}02\\).', 'Då ligger \\(r\\) nära 0: \\(r=0{,}02\\).')],
    },
    'mato1': {
        '1.38': [('Faktorn \\((x+1)\\) tar ut sig själv', 'Förkorta med \\((x+1)\\)')],
        '1.108': [('En faktor \\(x\\) tar ut sig', 'Förkorta med \\(x\\)')],
        '1.114': [('Faktorn \\((x-3)\\) tar ut sig', 'Förkorta med \\((x-3)\\)')],
        '1.442': [('Den gemensamma faktorn \\((x+8)\\) tar ut sig', 'Förkorta med \\((x+8)\\)')],
        '1.824': [('Faktorn \\(x\\) tar ut sig', 'Förkorta med \\(x\\)')],
        '1.855': [('Allt tar ut sig', 'Förkorta med \\((x+2)(x-2)\\)')],
        '2.236': [('\\(C\\) tar ut sig.', '\\(C\\) försvinner i subtraktionen.')],
        '2.348': [('\\(a\\) tar ut sig,', '\\(a\\) försvinner i subtraktionen,')],
        '2.1789': [('Konstanten \\(b\\) tar ut sig själv i täljaren.', 'Konstanten \\(b\\) försvinner i täljaren.')],
        '1.444': [('<p>Nämnaren får inte vara noll, så \\(x\\ne-3\\).</p>', '<p>Nämnaren är noll när \\(x+3=0\\). Därför är \\(x\\ne-3\\).</p>')],
        '2.1572': [('Derivatan är negativ, så grafen lutar nedåt där. Funktionen är avtagande.', 'Där grafen lutar nedåt är funktionen avtagande.')],
        '4.558': [('Alltså är \\(x^2=12\\). Cosinussatsen ger den tredje sidan \\(a\\).', 'Arean ger \\(x^2=12\\). Kalla den tredje sidan \\(a\\).')],
        '4.633': [('36{,}9^\\circ', '36{,}87^\\circ'), ('143{,}1^\\circ', '143{,}13^\\circ'), ('113{,}1^\\circ', '113{,}13^\\circ'), ('6{,}9^\\circ', '6{,}87^\\circ')],
    },
}

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'spelDelar', 'alternativ')


def ga(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [ga(x, f) for x in o]
    return {k: (ga(v, f) if k in FALT else v) for k, v in o.items()} if isinstance(o, dict) else o


def text(s, par):
    for a, b in par:
        s = s.replace(a, b)
    return s.replace(' tar ut sig själv', ' förkortas bort').replace(' tar ut sig', ' förkortas bort')


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'mato1'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = ga(k.kopia(uid), lambda s: text(s, BYT[kurs].get(uid, [])))
            if q != k.Q[uid]:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
