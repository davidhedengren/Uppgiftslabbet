"""Kvalitetslyftet omgång 53: serier där rätt svar alltid var av samma sort får blandade svar.

    python -X utf8 tools/serier-variation-2026-12-23.py [--skriv]

Ma3c: fem kort om f'(x)=(x−a)² hade alla svaret terrasspunkt, sex kort om var f avtar hade alla svaret "mellan nollställena"
och fyra värdemängder var alla y ≤ ett tal. Fy1: fyra vågräta resultanter pekade alla åt höger.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def facit(steg, svar):
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
            + ''.join(f'<li><p class="facit-rubrik">{r}</p>' + ''.join(f'<div class="facit-matte">{d}</div>' if d.startswith(r'\[') else f'<p>{d}</p>' for d in delar) + '</li>' for r, *delar in steg)
            + f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


def alt(*rader):
    return [{'txt': t, 'ratt': k is None, **({'kommentar': k} if k else {})} for t, k in rader]


def tabell(x, sorter):
    """Teckentabell. sorter: följd av '+'/'-' runt nollställena x."""
    pil = {'+': r'\nearrow', '-': r'\searrow'}
    typ = {('+', '-'): r'\text{max}', ('-', '+'): r'\text{min}'}
    rad1 = ' & '.join(f'& {v}' for v in x)
    rad2 = sorter[0] + ''.join(f' & 0 & {s}' for s in sorter[1:])
    rad3 = pil[sorter[0]] + ''.join(f' & {typ[(a, b)]} & {pil[b]}' for a, b in zip(sorter, sorter[1:]))
    return r'\[\begin{array}{c|' + 'c' * (2 * len(x) + 1) + '}x & ' + rad1 + r' & \\ \hline ' + "f'(x) & " + rad2 + r'\\ f(x) & ' + rad3 + r'\end{array}\]'


def main(skriv):
    k = Kortbyte('mato1')

    def kort(uid, t, s, a, led=None):
        q = k.kopia(uid)
        q['t'], q['s'], q['alternativ'] = t, s, a
        if led:
            q['ledtrad'] = led
        k.byt(q)

    kort('3.979', r"<p>För en funktion \(f\) gäller \(f'(x)=(x+4)^3\). Vilken sorts punkt har grafen där \(x=-4\)?</p>",
         facit([(r'En udda exponent behåller tecknet', r'\((x+4)^3\) är negativ när \(x\lt-4\) och positiv när \(x\gt-4\).', tabell([-4], '-+')),
                (r'Derivatan går från − till +', r'Funktionen avtar före \(x=-4\) och växer efter, så punkten är en minimipunkt.')], 'En minimipunkt'),
         alt(('En minimipunkt', None), ('En maximipunkt', r'Derivatan går från − till +, inte från + till −.'),
             ('En terrasspunkt', r'Med udda exponent byter derivatan tecken i \(x=-4\). I en terrasspunkt gör den inte det.')))
    kort('3.1112', r"<p>För en funktion \(f\) gäller \(f'(x)=-(x+2)^3\). Vilken sorts punkt har grafen där \(x=-2\)?</p>",
         facit([(r'Tecknet på \(-(x+2)^3\)', r'\((x+2)^3\) är negativ när \(x\lt-2\) och positiv när \(x\gt-2\). Minustecknet framför vänder på tecknen.', tabell([-2], '+-')),
                (r'Derivatan går från + till −', r'Funktionen växer före \(x=-2\) och avtar efter, så punkten är en maximipunkt.')], 'En maximipunkt'),
         alt(('En maximipunkt', None), ('En minimipunkt', r'Minustecknet framför parentesen gör att derivatan går från + till −.'),
             ('En terrasspunkt', r'Med udda exponent byter derivatan tecken i \(x=-2\). I en terrasspunkt gör den inte det.')))

    kort('3.930', r"<p>Funktionen \(f\) har derivatan \(f'(x)=-(x+4)(x+2)\). För vilka \(x\) är \(f\) avtagande?</p>",
         facit([(r"\(f\) är avtagande där \(f'(x)\lt0\)", tabell([-4, -2], '-+-')),
                (r'Minustecknet ger negativ derivata utanför nollställena', r'\[x\lt-4\quad\text{eller}\quad x\gt-2\]')], r'\(x\lt -4\) eller \(x\gt -2\)'),
         alt((r'\(x\lt -4\) eller \(x\gt -2\)', None), (r'\(-4\lt x\lt -2\)', r'Mellan nollställena är derivatan positiv, eftersom det står ett minustecken framför parenteserna.'),
             (r'\(x\gt -2\)', r'Där avtar \(f\), men även för \(x\lt-4\) är derivatan negativ.'), (r'\(x\lt -4\)', r'Där avtar \(f\), men även för \(x\gt-2\) är derivatan negativ.')),
         r'<p>Vilket tecken har derivatan där funktionen avtar? Hur påverkar minustecknet framför parenteserna?</p>')
    kort('3.1000', r"<p>Funktionen \(f\) har derivatan \(f'(x)=(x-3)(x-5)\). För vilka \(x\) är \(f\) växande?</p>",
         facit([(r"\(f\) är växande där \(f'(x)\gt0\)", tabell([3, 5], '+-+')),
                ('Positiv derivata utanför nollställena', r'\[x\lt3\quad\text{eller}\quad x\gt5\]')], r'\(x\lt 3\) eller \(x\gt 5\)'),
         alt((r'\(x\lt 3\) eller \(x\gt 5\)', None), (r'\(3\lt x\lt 5\)', r'Mellan nollställena är derivatan negativ, så \(f\) avtar där.'),
             (r'\(x\gt 5\)', r'Där växer \(f\), men även för \(x\lt3\) är derivatan positiv.'), (r'\(x\lt 3\)', r'Där växer \(f\), men även för \(x\gt5\) är derivatan positiv.')),
         r'<p>Vilket tecken har derivatan där funktionen växer? Hur ser teckentabellen ut kring de två nollställena?</p>')
    kort('3.1111', r"<p>Funktionen \(f\) har derivatan \(f'(x)=(5-x)(x-6)\). För vilka \(x\) är \(f\) växande?</p>",
         facit([(r"\(f\) är växande där \(f'(x)\gt0\)", tabell([5, 6], '-+-')),
                ('Positiv derivata mellan nollställena', r"Pröva till exempel \(x=5{,}5\): \(f'(5{,}5)=(-0{,}5)\cdot(-0{,}5)=0{,}25\gt0\).", r'\[5\lt x\lt6\]')], r'\(5\lt x\lt 6\)'),
         alt((r'\(5\lt x\lt 6\)', None), (r'\(x\lt 5\) eller \(x\gt 6\)', r'Där är derivatan negativ, så \(f\) avtar. Tänk på tecknet på \(5-x\).'),
             (r'\(x\gt 6\)', r'För \(x\gt6\) är \(5-x\) negativ och \(x-6\) positiv, så derivatan är negativ.'), (r'\(x\lt 5\)', r'För \(x\lt5\) är \(5-x\) positiv och \(x-6\) negativ, så derivatan är negativ.')),
         r'<p>Vilka tecken har \(5-x\) och \(x-6\) i de tre intervallen? Vad blir då tecknet på produkten?</p>')

    for uid, a, b in (('3.916', 5, 3), ('3.1113', 6, 8)):
        kort(uid, rf'<p>Ange värdemängden till \(f(x)=(x-{a})^2+{b}\).</p>',
             facit([(rf'Minsta värdet {b} vid \(x={a}\)', rf'\((x-{a})^2\ge0\), så \(f(x)\ge{b}\).'), ('Inget största värde', rf'När \(x\) går långt från {a} blir \(f\) hur stor som helst.')], rf'\(y\ge {b}\)'),
             alt((rf'\(y\ge {b}\)', None), (rf'\(y\le {b}\)', f'Parabeln vänder uppåt, så {b} är det minsta värdet, inte det största.'),
                 (rf'\(y\ge {a}\)', rf'{a} är \(x\)-värdet för den lägsta punkten, inte funktionsvärdet.'), ('Alla reella tal', rf'\(f\) kan aldrig bli mindre än {b}.')),
             '<p>Vilket är det minsta värdet? Finns något största värde?</p>')
    k.spara(skriv)

    f = Kortbyte('fy1')
    q = f.kopia('4.918')
    if '100 N' not in q['t']:
        for gammal, ny, antal in (
                ('Ali 120 N åt höger, Bea 50 N åt vänster', 'Ali 100 N åt höger, Bea 80 N åt vänster', 2),
                ('>Ali 120 N<', '>Ali 100 N<', 1), ('>Bea 50 N<', '>Bea 80 N<', 1),
                ('M169 102 L250.0 102', 'M169 102 L235 102', 1), ('M259.0 102 L250.0 97 L250.0 107 Z', 'M244 102 L235 97 L235 107 Z', 1), ('x1="169" y1="102" x2="250.0"', 'x1="169" y1="102" x2="235"', 1),
                ('M311 102 L282.5 102', 'M311 102 L260 102', 1), ('M273.5 102 L282.5 97 L282.5 107 Z', 'M251 102 L260 97 L260 107 Z', 1), ('x1="311" y1="102" x2="282.5"', 'x1="311" y1="102" x2="260"', 1)):
            assert q['t'].count(gammal) == antal, gammal
            q['t'] = q['t'].replace(gammal, ny)
    q['s'] = facit([('Välj höger som positiv riktning', r'\[\begin{aligned}&F_{1}=100\ \mathrm N\quad(\text{Ali, åt höger})\\&F_{2}=-80\ \mathrm N\quad(\text{Bea, åt vänster})\\&F_{3}=-45\ \mathrm N\quad(\text{friktion, åt vänster})\end{aligned}\]', 'Krafter åt vänster får minustecken.'),
                    (r'Resulterande kraft: \(F_R=F_1+F_2+\dots\)', r'\[F_R=100+(-80)+(-45)=-25\ \mathrm N\]'),
                    ('Tecknet ger riktningen', 'Negativt tecken betyder att resultanten pekar åt vänster. Lådan glider åt höger, så den bromsas.')], '25 N åt vänster.')
    q['alternativ'] = alt(('25 N åt vänster', None), ('25 N åt höger', 'Storleken stämmer men inte riktningen. Krafterna åt vänster är störst tillsammans (125 N mot 100 N). Att lådan glider åt höger betyder inte att resultanten pekar dit.'),
                          ('20 N åt höger', 'Du har glömt friktionen. Den verkar också åt vänster.'), ('0 N, krafterna tar ut varandra', 'Krafterna åt höger (100 N) och åt vänster (125 N) är inte lika stora, så resultanten är inte noll.'))
    q['alternativ'][0]['kommentar'] = r'Med höger som positiv riktning blir \(F_R=100+(-80)+(-45)=-25\ \mathrm N\). Minustecknet betyder åt vänster.'
    q['ledtrad'] = '<p>Vilka krafter är riktade åt vänster? Hur stora är de tillsammans jämfört med Alis kraft?</p>'
    f.byt(q)
    f.spara(skriv)

    m = Kortbyte('ma1')
    q = m.kopia('0.823')
    q['t'] = '<p>Blandning A har förhållandet koncentrat : vatten = 2:5. Blandning B har förhållandet 3:7. Vilken blandning har störst andel koncentrat?</p>'
    q['s'] = facit([('Andel koncentrat i A: 2 av 7 delar', r'\[\frac{2}{2+5}=\frac27\approx28{,}6\,\%\]'), ('Andel koncentrat i B: 3 av 10 delar', r'\[\frac{3}{3+7}=\frac3{10}=30\,\%\]')], 'Blandning B')
    q['alternativ'] = alt(('Blandning A', r'A har andelen \(\frac{2}{7}\approx29\,\%\), och B har andelen \(\frac{3}{10}=30\,\%\).'), ('Blandning B', None))
    m.byt(q)
    m.spara(skriv)

    # ordet "i" hade hamnat inne i formeln
    n = Kortbyte('mato2')
    q = n.kopia('1.290')
    q['s'] = q['s'].replace(r'andragradsekvation \(i\cos x\)', r'andragradsekvation i \(\cos x\)')
    n.byt(q)
    q = n.kopia('2.699')
    q['ledtrad'] = q['ledtrad'].replace(r'ingår \(i\tan v\)', r'ingår i \(\tan v\)')
    n.byt(q)
    n.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
