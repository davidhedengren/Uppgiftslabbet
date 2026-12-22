"""Omgång 28: två par i Ma3c frågade samma sak, och några frågor saknade ett villkor.

2.243 (samma som 2.533) handlar nu om en funktion med ett teckenbyte. 3.239 (samma som 2.278) har en
avtagande funktion. 3.824 och 2.383 säger att derivatan är noll respektive att funktionen är deriverbar.
Fy1 9.329 och 2.75 b upprepar inte inledningen.

    python -X utf8 tools/derivatans-tecken-2026-12-22.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

skriv = '--skriv' in sys.argv


def steg(*lista):
    ut = '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
    for rubrik, kropp in lista:
        ut += '<li><p class="facit-rubrik">' + rubrik + '</p>' + kropp + '</li>'
    return ut + '</ol>'


def svar(s):
    return '<p class="facit-svar"><strong>Svar:</strong> ' + s + '</p></div>'


def m(s):
    return '<div class="facit-matte">\\[' + s + '\\]</div>'


k = Kortbyte('mato1')
q = k.kopia('2.243')
q['t'] = ('<p>För en polynomfunktion \\(f\\) gäller att \\(f^{\\prime}(x)&lt;0\\) när \\(x&lt;3\\) och \\(f^{\\prime}(x)&gt;0\\) när \\(x&gt;3\\).</p>'
          '<p>Undersök hur många reella lösningar ekvationen \\(f(x)=0\\) kan ha.</p>')
q['s'] = steg(
    ('Derivatan byter tecken vid \\(x=3\\)',
     m('\\begin{array}{c|ccc}x &  & 3 & \\\\ \\hline f\'(x) & - & 0 & +\\\\ f(x) & \\searrow & \\text{min} & \\nearrow\\end{array}')
     + '<p>Funktionens minsta värde är alltså \\(f(3)\\).</p>'),
    ('Långt från \\(x=3\\) är värdena stora',
     '<p>Funktionen är ett polynom som växer åt båda hållen från \\(x=3\\).</p>'
     + m('f(x)\\to\\infty\\ \\text{ när }\\ x\\to\\pm\\infty')),
    ('Minsta värdet avgör antalet skärningar med \\(x\\)-axeln',
     '<p>Om \\(f(3)\\gt0\\) ligger hela grafen över \\(x\\)-axeln.</p>'
     '<p>Om \\(f(3)=0\\) når grafen \\(x\\)-axeln bara i minimipunkten.</p>'
     '<p>Om \\(f(3)\\lt0\\) skär grafen \\(x\\)-axeln en gång på var sida om \\(x=3\\).</p>'),
) + svar('Ingen lösning om \\(f(3)\\gt0\\), en lösning om \\(f(3)=0\\) och två lösningar om \\(f(3)\\lt0\\).')
q['ledtrad'] = '<p>Vilken sorts punkt har grafen vid \\(x=3\\)? Vad händer med antalet skärningar om grafen flyttas uppåt eller nedåt?</p>'
k.byt(q)

q = k.kopia('3.239')
q['t'] = ('<p>För en funktion gäller att \\(f^{\\prime}(x)&lt;0\\) för alla \\(x\\neq-1\\), medan \\(f^{\\prime}(-1)=0\\).</p>'
          '<p>Är funktionen växande eller avtagande, och vad kan du säga om punkten vid \\(x=-1\\)? Ge ett exempel på en sådan funktion.</p>')
q['s'] = steg(
    ('Funktionen avtar på båda sidor om \\(x=-1\\)',
     '<p>Eftersom \\(f\'(x)\\lt0\\) både före och efter \\(x=-1\\) är funktionen avtagande för alla \\(x\\).</p>'),
    ('Horisontell tangent utan teckenbyte',
     m('\\begin{array}{c|ccc}x &  & -1 & \\\\ \\hline f\'(x) & - & 0 & -\\\\ f(x) & \\searrow & \\text{terrass} & \\searrow\\end{array}')
     + '<p>Punkten är en terrasspunkt.</p>'),
    ('Ett exempel: \\(f(x)=-(x+1)^3\\)',
     m('f\'(x)=-3(x+1)^2') + '<p>Derivatan är noll vid \\(x=-1\\) och negativ för alla andra \\(x\\).</p>'),
) + svar('\\(f\\) är avtagande för alla \\(x\\). Punkten vid \\(x=-1\\) är ingen extrempunkt utan en terrasspunkt. Ett exempel är \\(f(x)=-(x+1)^3\\).')
q['ledtrad'] = '<p>Byter derivatan tecken vid \\(x=-1\\)? Hur kan en tredjegradsfunktion se ut som hela tiden avtar?</p>'
k.byt(q)

q = k.kopia('3.824')
q['t'] = ('<p>För en deriverbar funktion gäller att \\(f\'(1)=0\\) och \\(f\'(4)=0\\). Derivatan är positiv när \\(x&lt;1\\) och när \\(1&lt;x&lt;4\\). '
          'Den är negativ när \\(x&gt;4\\). Hur många extrempunkter har \\(f\\)?</p>')
k.byt(q)
q = k.kopia('2.383')
if '<p>För en funktion gäller' in q['t']:
    q['t'] = q['t'].replace('<p>För en funktion gäller', '<p>För en deriverbar funktion gäller')
assert 'deriverbar funktion' in q['t']
k.byt(q)
k.spara(skriv)

k = Kortbyte('fy1')
q = k.kopia('9.329')
intro = '<p>En baryon består av tre kvarkar av typerna u och d.</p>'
fr = ['Hur många u-kvarkar har baryonen om laddningen är +2 e?', 'Hur många u-kvarkar har baryonen om laddningen är −1 e?']
q['t'] = intro + '<ol type="a">' + ''.join('<li>' + f + '</li>' for f in fr) + '</ol>'
q['spelIntro'] = intro
for d, f in zip(q['spelDelar'], fr):
    d['t'] = intro + '<p>' + f + '</p>'
    d['fraga'] = f
k.byt(q)
q = k.kopia('2.75')
q['t'] = q['t'].replace('Ange volymen i m³ för en kub med sidan x centimeter, där x &gt; 0.', 'Ange volymen i m³ för en kub med samma sida.')
assert 'samma sida' in q['t']
k.byt(q)
k.spara(skriv)
