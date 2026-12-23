# -*- coding: utf-8 -*-
"""Omgång 94: grundekvationerna i Ma4. Kort som hade exakt samma ekvation i samma intervall som ett annat kort får en egen.

Kör:  python -X utf8 tools/grundekvationer-utan-dubbletter-ma4-2026-12-23.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def facit(steg, svar):
    ut = ''
    for rubrik, *resten in steg:
        ut += f'<li><p class="facit-rubrik">{rubrik}</p>'
        for x in resten:
            ut += f'<div class="facit-matte">{x}</div>' if x.startswith(r'\[') else f'<p>{x}</p>'
        ut += '</li>'
    return f'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">{ut}</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>'


OMSLAG = '<div class="facit-v2 facit-stegvis">'
N = r', där \(n\in\mathbb Z\)'

KORT = {
    '1.191': dict(
        t=r'<p>Lös ekvationen \(\tan x=\sqrt3\) för \(-180^\circ\le x&lt;180^\circ\).</p>',
        s=facit([(r'Grundlösning: \(\tan60^\circ=\sqrt3\)', 'Tangens är positiv i första och tredje kvadranten.'),
                 (r'Tangens har perioden \(180^\circ\)', r'Gå ett halvt varv bakåt för att hamna i tredje kvadranten.', r'\[x=60^\circ,\quad x=60^\circ-180^\circ=-120^\circ\]')],
                r'\(x=-120^\circ\) eller \(x=60^\circ\)')),
    '1.582': dict(
        t=r'<p>Lös ekvationen \(\sin x=0\) för \(180^\circ\le x\lt540^\circ\).</p>',
        s=facit([(r'Sinus är \(y\)-koordinaten på enhetscirkeln, och den är 0 på \(x\)-axeln', r'\[x=180^\circ\quad\text{och}\quad x=360^\circ\]', r'\(540^\circ\) ingår inte i intervallet.')],
                r'\(x=180^\circ\) och \(x=360^\circ\)'),
        ledtrad=r'<p>Var på enhetscirkeln är \(y\)-koordinaten 0? Vilka av de vinklarna ligger i intervallet?</p>', rättSvar=[180, 360]),
    '1.630': dict(
        t=r'<p>Hur många lösningar har ekvationen \(\sin x=1{,}4\) i intervallet \(0^\circ\le x\lt 360^\circ\)?</p>',
        s=facit([(r'Rita \(y=\sin x\) och linjen \(y=1{,}4\)', r'Sinuskurvan ligger hela tiden mellan \(-1\) och 1.'),
                 ('Linjen ligger ovanför hela kurvan', r'Den skär aldrig kurvan, så ingen vinkel har sinusvärdet 1,4.')], '0 lösningar'),
        ledtrad=r'<p>Hur ligger linjen \(y=1{,}4\) jämfört med kurvan \(y=\sin x\)? Vilket är det största värde som sinus kan ha?</p>', rättSvar=0),
    '1.699': dict(
        t=r'<p>Lös ekvationen \(2\sin x+\sqrt3=0\) för alla reella vinklar \(x\), angivna i grader.</p>',
        s=facit([(r'Exakt värde: \(\sin60^\circ=\frac{\sqrt3}{2}\)', r'\[\sin x=-\frac{\sqrt3}{2}\]', 'Sinus är negativ i tredje och fjärde kvadranten.'),
                 (r'Vinklar med samma avstånd till \(x\)-axeln: \(180^\circ+v\) och \(360^\circ-v\)', r'\[\begin{aligned}&x=180^\circ+60^\circ=240^\circ\\&x=360^\circ-60^\circ=300^\circ\end{aligned}\]'),
                 ('Lägg till hela varv', r'\[x=240^\circ+n\cdot360^\circ\quad\text{eller}\quad x=300^\circ+n\cdot360^\circ\]')],
                r'\(x=240^\circ+n\cdot360^\circ\) eller \(x=300^\circ+n\cdot360^\circ\), där \(n\) är ett heltal.'),
        ledtrad=r'<p>Vad blir \(\sin x\) när det står ensamt? I vilka kvadranter är sinus negativ, och hur får du med alla varv?</p>'),
}

DELAR = {
    ('1.316', 'b'): dict(
        fraga=(r'\(\cos x=0\)', r'\(\sqrt2\cos x=1\)'), ratt=['45', '315'],
        s=facit([(r'Exakt värde: \(\cos45^\circ=\frac1{\sqrt2}\)', r'\[\cos x=\frac1{\sqrt2}\]', 'Cosinus är positiv i första och fjärde kvadranten.'),
                 (r'Cosinus: \(v\) och \(360^\circ-v\)', r'\[x=45^\circ,\quad x=360^\circ-45^\circ=315^\circ\]')],
                r'\(x=45^\circ\) eller \(x=315^\circ\)'),
        ledtrad=r'<p>Vad blir \(\cos x\) när det står ensamt? Vilken standardvinkel har det cosinusvärdet?</p>'),
    ('1.316', 'c'): dict(
        fraga=(r'\(\tan x=\sqrt3\)', r'\(3\tan x=\sqrt3\)'), ratt=['30', '210'],
        s=facit([(r'Exakt värde: \(\tan30^\circ=\frac{\sqrt3}{3}\)', r'\[\tan x=\frac{\sqrt3}{3}\]', 'Tangens är positiv i första och tredje kvadranten.'),
                 (r'Tangens har perioden \(180^\circ\)', r'\[x=30^\circ,\quad x=30^\circ+180^\circ=210^\circ\]')],
                r'\(x=30^\circ\) eller \(x=210^\circ\)'),
        ledtrad=r'<p>Vad blir \(\tan x\) när det står ensamt? Hur långt är det från den ena lösningen till nästa?</p>'),
    ('1.69', 'a'): dict(
        fraga=(r'\(\sin x=0\)', r'\(\sin x=-1\)'), ratt=None,
        s=facit([(r'Sinus (\(y\)-koordinaten) är \(-1\) bara längst ned på enhetscirkeln', r'Där är vinkeln \(270^\circ\).'),
                 (r'Sinus har perioden \(360^\circ\)', r'\[x=270^\circ+360^\circ n\]')], r'\(x=270^\circ+360^\circ n\)' + N),
        ledtrad=r'<p>Var på enhetscirkeln är \(y\)-koordinaten \(-1\)? Hur långt är det tills du är där igen?</p>'),
    ('1.69', 'c'): dict(
        fraga=(r'\(\tan x=\sqrt3\)', r'\(\tan x=-1\)'), ratt=None,
        s=facit([(r'Grundlösning: \(\tan135^\circ=-1\)', r'Tangens är \(-1\) där \(y\)-koordinaten och \(x\)-koordinaten är lika stora men har olika tecken.'),
                 (r'Tangens har perioden \(180^\circ\)', r'\[x=135^\circ+180^\circ n\]')], r'\(x=135^\circ+180^\circ n\)' + N),
        ledtrad=r'<p>Vad gäller för punktens koordinater när kvoten är \(-1\)? Hur lång är perioden för tangens?</p>'),
    ('1.16', 'd'): dict(
        fraga=(r'\(\sin x=\frac12\)', r'\(\sin x=\frac{\sqrt2}{2}\)'), ratt=None,
        s=facit([(r'Referensvinkel: \(\sin45^\circ=\frac{\sqrt2}{2}\)', r'Sinus är positiv i första och andra kvadranten: \(45^\circ\) och \(180^\circ-45^\circ=135^\circ\).'),
                 (r'Sinus har perioden \(360^\circ\)', r'\[x=45^\circ+360^\circ n\quad\text{eller}\quad x=135^\circ+360^\circ n\]')],
                r'\(x=45^\circ+360^\circ n\) eller \(x=135^\circ+360^\circ n\)' + N)),
}


def inre(s):
    assert s.startswith(OMSLAG) and s.endswith('</div>')
    return s[len(OMSLAG):-len('</div>')]


if __name__ == '__main__':
    k = Kortbyte('mato2')
    for uid, ny in KORT.items():
        q = k.kopia(uid)
        q.update(ny)
        if q != k.kopia(uid):
            k.byt(q)
    kort = {}
    for (uid, et), ny in DELAR.items():
        q = kort.setdefault(uid, k.kopia(uid))
        i = next(i for i, d in enumerate(q['spelDelar']) if d['etikett'][0] == et)
        d = q['spelDelar'][i]
        if d['s'] == ny['s']:
            continue
        gammal, ersatt = ny['fraga']
        assert d['fraga'].count(gammal) == 1 and q['t'].count(gammal) == 1 and q['s'].count(inre(d['s'])) == 1, (uid, et)
        d['fraga'] = d['fraga'].replace(gammal, ersatt)
        q['t'] = q['t'].replace(gammal, ersatt)
        q['s'] = q['s'].replace(inre(d['s']), inre(ny['s']))
        d['s'] = ny['s']
        if 'ledtrad' in ny:
            d['ledtrad'] = ny['ledtrad']
        if ny['ratt'] is not None:
            q['rättSvar'][i] = ny['ratt']
    if '1.69' in kort:
        kort['1.69']['ledtrad'] = kort['1.69']['ledtrad'].replace(r'var är \(y\)-koordinaten 0, \(x\)-koordinaten 0', r'var är \(y\)-koordinaten \(-1\), \(x\)-koordinaten 0')
    for uid, q in kort.items():
        if q != k.kopia(uid):
            k.byt(q)
    k.spara('--skriv' in sys.argv)
