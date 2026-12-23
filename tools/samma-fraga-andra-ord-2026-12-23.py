# -*- coding: utf-8 -*-
"""Omgång 91: kort som ställde samma fråga med samma tal som ett annat kort, fast med andra ord, får egna tal.

Kör:  python -X utf8 tools/samma-fraga-andra-ord-2026-12-23.py [--skriv]
"""
import math, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from nyatal import Nyatal  # noqa: E402

SKRIV = '--skriv' in sys.argv

# Fy1: 5.542 c var samma plan och samma fart som 5.223
n = Nyatal('fy1')
n.del_('5.542', 'c', (r'\(\tan\alpha=\dfrac{4}{3}\). Efter 10 m är farten 7,0 m/s',
                      r'\(\tan\alpha=\dfrac{3}{4}\). Efter 10 m är farten 8,0 m/s'),
       [(r'\(\tan\alpha=\dfrac43\Rightarrow\sin\alpha=0{,}8,\ \cos\alpha=0{,}6\)',
         r'\(\tan\alpha=\dfrac34\Rightarrow\sin\alpha=0{,}6,\ \cos\alpha=0{,}8\)'),
        (r'\mu=\frac{0{,}8-\dfrac{7{,}0^2}{2\cdot9{,}82\cdot10}}{0{,}6}\approx0{,}918',
         r'\mu=\frac{0{,}6-\dfrac{8{,}0^2}{2\cdot9{,}82\cdot10}}{0{,}8}\approx0{,}343'),
        ('0,918', '0,343'), (r'\frac{4}{3}\)?', r'\frac{3}{4}\)?')],
       ratt=(0.6 - 64 / (2 * 9.82 * 10)) / 0.8)
n.spara(SKRIV)

n = Nyatal('fy2')
q = n.kopia('6.30')
q['s'] = q['s'].replace('Pionens fart var cirka 0,967c.', 'Pionen har farten 0,967c.')
if q != n.Q['6.30']:
    n.byt(q)
n.spara(SKRIV)

n = Nyatal('ma1')
n.del_('1.1650', 'a', (r'3(x+2)+2(x-1)', r'4(x+1)+2(x-3)'),
       [(r'multiplicera in \(3\) och', r'multiplicera in \(4\) och'), ('3(x+2)=3x+6', '4(x+1)=4x+4'), ('2(x-1)=2x-2', '2(x-3)=2x-6'),
        ('3x+6+2x-2', '4x+4+2x-6'), (r'3x+2x=5x\) och talen: \(6-2=4', r'4x+2x=6x\) och talen: \(4-6=-2'),
        ('=5x+4', '=6x-2'), (r'\(5x+4\)', r'\(6x-2\)'), (r'\(3(x+2)\)?', r'\(4(x+1)\)?'), (r'\(2(x-1)\)?', r'\(2(x-3)\)?')], ratt='6x-2')
q = n.kopia('1.1650')
q['ledtrad'] = q['ledtrad'].replace('Multiplicera in 3 och 2 i sina', 'Multiplicera in 4 och 2 i sina')
if q != n.Q['1.1650']:
    n.byt(q)
n.del_('1.1689', 'c', (r'14x^{2}-21x', r'22x^{2}-33x'),
       [('14 och 21 är 7', '22 och 33 är 11'), (r'14=7\cdot 2', r'22=11\cdot 2'), (r'21=7\cdot 3', r'33=11\cdot 3'),
        (r'\(7x\)', r'\(11x\)'), (r'\frac{14x^{2}}{7x}', r'\frac{22x^{2}}{11x}'), (r'\frac{-21x}{7x}', r'\frac{-33x}{11x}'),
        ('7x(2x-3)', '11x(2x-3)'), ('både 14 och 21', 'både 22 och 33')], ratt='11x(2x-3)')
n.del_('1.1808', 'a', ('10x+15', '14x+35'),
       [('10 och 15 är 5', '14 och 35 är 7'), (r'10x=5\cdot 2x', r'14x=7\cdot 2x'), (r'15=5\cdot 3', r'35=7\cdot 5'),
        ('Bryt ut 5', 'Bryt ut 7'), ('5(2x+3)', '7(2x+5)'), ('både 10 och 15', 'både 14 och 35')], ratt='7(2x+5)')
n.del_('0.1268', 'b', (r'\frac{2}{3}+\frac{1}{6}', r'\frac{2}{3}+\frac{1}{9}'),
       [('med 2 till sjättedelar', 'med 3 till niondelar'), ('sjättedelar', 'niondelar'),
        (r'\frac{2\cdot2}{3\cdot2}=\frac{4}{6}', r'\frac{2\cdot3}{3\cdot3}=\frac{6}{9}'),
        (r'\frac{4+1}{6}=\frac{5}{6}', r'\frac{6+1}{9}=\frac{7}{9}'), (r'\(\frac{5}{6}\)', r'\(\frac{7}{9}\)')], ratt='7/9')
n.del_('0.1276', 'c', (r'\frac{5}{6}-\frac{1}{4}', r'\frac{7}{10}-\frac{1}{4}'),
       [('för 6 och 4 är 12', 'för 10 och 4 är 20'), ('tolftedelar', 'tjugondelar'),
        (r'\frac{5}{6}=\frac{5\cdot2}{6\cdot2}=\frac{10}{12}', r'\frac{7}{10}=\frac{7\cdot2}{10\cdot2}=\frac{14}{20}'),
        (r'\frac{1}{4}=\frac{1\cdot3}{4\cdot3}=\frac{3}{12}', r'\frac{1}{4}=\frac{1\cdot5}{4\cdot5}=\frac{5}{20}'),
        (r'\frac{10-3}{12}=\frac{7}{12}', r'\frac{14-5}{20}=\frac{9}{20}'), (r'\(\frac{7}{12}\)', r'\(\frac{9}{20}\)'),
        ('både 6 och 4', 'både 10 och 4')], ratt='9/20')
n.del_('1.1649', 'c', ('10-(4-x)', '9-(2-x)'),
       [('-(4-x)=-4+x', '-(2-x)=-2+x'), ('10-4+x', '9-2+x'), ('10-4=6', '9-2=7'), ('=x+6', '=x+7'), (r'\(x+6\)', r'\(x+7\)')], ratt='x+7')
q = n.kopia('1.1613')
q['s'] = q['s'].replace(r'Nämnarna tas bort med \(12\)', r'Multiplicera båda leden med \(12\)')
if q != n.Q['1.1613']:
    n.byt(q)
n.spara(SKRIV)

# Matf1: 2.682 a och b var samma som 2.563 och 2.564
n = Nyatal('matf1')
n.kort('2.682', [
    (r'a\equiv2\pmod 7', r'a\equiv4\pmod{11}'), (r'b\equiv3\pmod 7', r'b\equiv6\pmod{11}'), ('vid division med 7', 'vid division med 11'),
    (r'\(2+3\)', r'\(4+6\)'), (r'\(5\lt7\) är 5 redan', r'\(10\lt11\) är 10 redan'), ('</strong> 5.', '</strong> 10.'),
    (r'\(2\cdot3=6\) vid division med 7. Talet 6 är mindre än 7 och är därför den sökta resten.',
     r'\(4\cdot6=24\) vid division med 11. Eftersom \(24=2\cdot11+2\) är resten 2.'), ('</strong> 6.', '</strong> 2.'),
    (r'3\cdot2+3^2=15\pmod 7', r'3\cdot4+6^2=48\pmod{11}'), ('resten av 15', 'resten av 48'),
    (r'15=2\cdot7+1\ \Rightarrow\ 15\equiv1\pmod 7', r'48=4\cdot11+4\ \Rightarrow\ 48\equiv4\pmod{11}'),
    ('</strong> 1<', '</strong> 4<'), ('potens av 2 som', 'potens av 4 som'),
    (r'2^3=8\equiv1\pmod 7', r'4^5=1\,024=93\cdot11+1\equiv1\pmod{11}'),
    (r'\(10=3\cdot3+1\)', r'\(12=2\cdot5+2\)'),
    (r'2^{10}=\left(2^3\right)^3\cdot2\equiv1^3\cdot2=2\pmod 7', r'4^{12}=\left(4^5\right)^2\cdot4^2\equiv1^2\cdot16\equiv5\pmod{11}'),
    ('</strong> 2<', '</strong> 5<'), (r'\(a^{10}\)', r'\(a^{12}\)')], ratt=[10, 2, 4, 5])
q = n.kopia('2.682')
for d in q['spelDelar']:
    for a, b in ((r'a\equiv2\pmod 7', r'a\equiv4\pmod{11}'), (r'b\equiv3\pmod 7', r'b\equiv6\pmod{11}'), ('vid division med 7', 'vid division med 11'),
                 (r'\(a^{10}\)', r'\(a^{12}\)')):
        for f in ('t', 'fraga'):
            d[f] = d[f].replace(a, b)
    d['ledtrad'] = {'a': d['ledtrad'], 'b': '<p>Vad blir produkten av resterna? Är den mindre än 11?</p>', 'c': d['ledtrad'],
                    'd': '<p>Vilken potens av 4 ger resten 1 vid division med 11?</p>'}[d['etikett'].rstrip(')')]
delar = q['s'].split('<div class="facit-arbete">')[1:]
for d, ny in zip(q['spelDelar'], delar):
    d['s'] = ny[:ny.index('</p></div>') + len('</p></div>')]
if q != n.Q['2.682']:
    n.byt(q)
n.spara(SKRIV)

n = Nyatal('mato1')
n.kort('2.684', [('x^3-3x^2-9x', 'x^3-6x^2-15x'), ('3x^2-6x-9', '3x^2-12x-15'), (r'x=-1\ \text{eller}\ x=3', r'x=-1\ \text{eller}\ x=5'),
                 (r'\(x=3\)', r'\(x=5\)')], ratt=[-1, 5])
n.kort('2.515', [('x^4-8x^2', 'x^4-32x^2'), ('4x^3-16x=4x(x^2-4)=4x(x-2)(x+2)', '4x^3-64x=4x(x^2-16)=4x(x-4)(x+4)'),
                 (r'x=-2,\quad x=0,\quad x=2', r'x=-4,\quad x=0,\quad x=4'), (r'\(x=-2\)', r'\(x=-4\)'), (r'\(x=2\)', r'\(x=4\)')], ratt=[-4, 0, 4])
n.kort('2.390', [('3 x^{4} - 5 x^{2} + 7', '5 x^{4} - 2 x^{2} + 9'), (r"(3x^4)'=12x^3,\qquad (-5x^2)'=-10x", r"(5x^4)'=20x^3,\qquad (-2x^2)'=-4x"),
                 ('Konstanten 7', 'Konstanten 9'), ('12x^3-10x', '20x^3-4x'), (r'\(-5x^2\)', r'\(-2x^2\)')], ratt='20x^(3)-4x')
n.del_('2.309', 'a', ('x^3-3x', 'x^3-5x'), [('3x^2-3', '3x^2-5'), (r'3\cdot4-3=9', r'3\cdot4-5=7'), ('</strong> 9', '</strong> 7')], ratt=7)
n.del_('2.309', 'b', (r'\(x=2\)', r'\(x=2\)'),
       [('(2,2)', '(2,-2)'), ('lutningen 9', 'lutningen 7'), ('lutningen är 9', 'lutningen är 7'), ('y-2=9(x-2)', 'y+2=7(x-2)'),
        ('y=9x-18+2=9x-16', 'y=7x-14-2=7x-16'), (r'\(y=9x-16\)', r'\(y=7x-16\)')], ratt='y=7x-16')
n.del_('1.1078', 'a', (r'\dfrac{x^2-9}{x+3}', r'\dfrac{x^2-36}{x-6}'),
       [('x^2-9=(x+3)(x-3)', 'x^2-36=(x+6)(x-6)'), (r'faktorn \((x+3)\)', r'faktorn \((x-6)\)'),
        (r'\dfrac{(x+3)(x-3)}{x+3}', r'\dfrac{(x+6)(x-6)}{x-6}'), ('&=x-3', '&=x+6'), (r'\(x-3\)', r'\(x+6\)')], ratt='x+6')
n.del_('4.901', 'a', (r'\sin x=\dfrac12', r'\sin x=\dfrac{\sqrt2}{2}'),
       [(r'\sin30^\circ=\frac12', r'\sin45^\circ=\frac{\sqrt2}{2}'), (r'\(30^\circ\) ligger', r'\(45^\circ\) ligger'),
        (r'180^\circ-30^\circ=150^\circ', r'180^\circ-45^\circ=135^\circ'), (r'\(x=150^\circ\)', r'\(x=135^\circ\)'),
        (r'\(\frac{1}{2}\)', r'\(\frac{\sqrt2}{2}\)')], ratt=135)
n.kort('1.131', [('x^{4} - 13 x^{2} + 36', 'x^{4} - 26 x^{2} + 25'), ('u^2-13u+36', 'u^2-26u+25'),
                 (r'produkten 36 och summan \(-13\): \(-4\) och \(-9\)', r'produkten 25 och summan \(-26\): \(-1\) och \(-25\)'),
                 (r'(u-4)(u-9)=0\quad\Rightarrow\quad u=4\ \text{eller}\ u=9', r'(u-1)(u-25)=0\quad\Rightarrow\quad u=1\ \text{eller}\ u=25'),
                 (r'x^2=4\Rightarrow x=\pm2,\qquad x^2=9\Rightarrow x=\pm3', r'x^2=1\Rightarrow x=\pm1,\qquad x^2=25\Rightarrow x=\pm5'),
                 (r'x=-3,\ -2,\ 2,\ 3', r'x=-5,\ -1,\ 1,\ 5')], ratt=[-5, -1, 1, 5])
n.kort('3.1338', [('20t-5t^2', '15t-5t^2'), ('20-10t', '15-10t'), ('&t=2', '&t=1{,}5'), ('Efter 2 s', 'Efter 1,5 s')], ratt=1.5)
n.kort('2.1897', [('0{,}5', '5'), (r'-\frac{2}{0{,}125}=-16', r'-\frac{2}{125}=-0{,}016'), ('=-16\\)', '=-0{,}016\\)')], ratt=-0.016)
n.kort('2.1888', [(r'(1,\,-3)', r'(2,\,-5)'), ('(1,-3)', '(2,-5)'), ('&-3=a^2+2a(1-a)', '&-5=a^2+2a(2-a)'), ('&-3=2a-a^2', '&-5=4a-a^2'),
                  ('a^2-2a-3=0', 'a^2-4a-5=0'), (r'a=1\pm\sqrt{1+3}=1\pm2', r'a=2\pm\sqrt{4+5}=2\pm3'), (r'a=-1\ \text{eller}\ a=3', r'a=-1\ \text{eller}\ a=5'),
                  (r'\(k=6\)', r'\(k=10\)'), (r'\(6\)', r'\(10\)')], ratt=[-2, 10])
n.kort('1.1660', [(r'(1,\,-3)', r'(3,\,5)'), (r'&-3=2a\cdot1-a^2', r'&5=2a\cdot3-a^2'), ('a^2-2a-3=0', 'a^2-6a+5=0'),
                  (r'a=1\pm\sqrt{1+3}=1\pm2', r'a=3\pm\sqrt{9-5}=3\pm2'), (r'\(a=3\) eller \(a=-1\)', r'\(a=5\) eller \(a=1\)'),
                  (r'2\cdot3=6\qquad2\cdot(-1)=-2', r'2\cdot5=10\qquad2\cdot1=2'), ('lutningar är 6 och −2', 'lutningar är 10 och 2')], ratt=[2, 10])
n.kort('3.586', [(r'\int_{-2}^{2}\sqrt{4-x^2}', r'\int_{-3}^{3}\sqrt{9-x^2}'), (r'y^2=4-x^2\), alltså \(x^2+y^2=4', r'y^2=9-x^2\), alltså \(x^2+y^2=9'),
                 ('med radien 2', 'med radien 3'), (r'\frac{\pi\cdot2^2}{2}=2\pi', r'\frac{\pi\cdot3^2}{2}=\frac{9\pi}{2}'), (r'\(2\pi\)', r'\(\dfrac{9\pi}{2}\)'),
                 (r'y=\sqrt{4-x^2}', r'y=\sqrt{9-x^2}')], ratt='9*pi/2')
n.kort('3.1440', [('efter 2 sekunder', 'efter 3 sekunder'), (r'\(t=2\)', r'\(t=3\)'), (r'(2)=9{,}8\cdot2=19{,}6', r'(3)=9{,}8\cdot3=29{,}4'), ('19,6 m/s', '29,4 m/s')], ratt=29.4)
n.kort('3.472', [('(2,4)', '(3,6)'), ('(5,4)', '(5,6)'), ('från 0 till 2', 'från 0 till 3'), (r'\frac{2\cdot4}{2}=4', r'\frac{3\cdot6}{2}=9'), ('från 2 till 5', 'från 3 till 5'),
                 (r'3\cdot4=12', r'2\cdot6=12'), ('4+12=16', '9+12=21'), ('</strong> 16', '</strong> 21')], ratt=21)
n.kort('3.202', [('x^2+3x', 'x^2+7x'), ('(2)', '(8)'), ('2x+3', '2x+7'), (r'\(x=2\)', r'\(x=8\)'), ('4+3=7', '16+7=23'), ('</strong> 7', '</strong> 23')], ratt=23)
n.kort('2.1836', [('(4)', '(16)'), (r'\sqrt{4{,}01}-\sqrt{3{,}99}', r'\sqrt{16{,}01}-\sqrt{15{,}99}'), (r'\approx0{,}25', r'\approx0{,}125'), ('=0{,}25', '=0{,}125'), (r'\(x=4\)', r'\(x=16\)')], ratt=0.125)
n.kort('4.281', [(r'\cos 135^\circ', r'\sin 135^\circ'), ('Cosinus (x-koordinaten) är negativ.', r'Sinus (\(y\)-koordinaten) är positiv.'), (r'Cosinus för \(45^\circ\) med minustecken', r'Sinus för \(135^\circ\) är lika med sinus för \(45^\circ\)'),
                 (r'\cos135^\circ=-\frac{\sqrt2}{2}', r'\sin135^\circ=\frac{\sqrt2}{2}'), (r'\(-\dfrac{\sqrt2}{2}\)', r'\(\dfrac{\sqrt2}{2}\)'), (r'\(x\)-koordinaten i andra', r'\(y\)-koordinaten i andra')], ratt='sqrt(2)/2')


def vinkelfigur(svg, gammal, ny):
    # samma enhetscirkel, men med en annan vinkel: strålen, punkten, bågen och gradtalet flyttas
    def p(r, v):
        return 175 + r * math.cos(math.radians(v)), 155 - r * math.sin(math.radians(v))
    x, y = p(105, ny)
    svg = re.sub(r'(<line x1="175" y1="155") x2="[\d.]+" y2="[\d.]+"', rf'\1 x2="{x:.1f}" y2="{y:.1f}"', svg, count=1)
    svg = re.sub(r'<circle cx="[\d.]+" cy="[\d.]+" r="5"', f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5"', svg, count=1)
    svg = re.sub(r'<path d="[^"]*"', '<path d="' + ' '.join(('M' if v == 0 else 'L') + ' %.1f %.1f' % p(38, v) for v in range(0, ny + 1, 5)) + '"', svg, count=1)
    x, y = p(58, ny / 2)
    svg = re.sub(rf'<text x="[\d.]+" y="[\d.]+"([^>]*)>{gammal}°', rf'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle"\1>{ny}°', svg, count=1)
    return svg.replace(f'vinkeln {gammal} grader', f'vinkeln {ny} grader')


for uid, gammal, ny, byten, ratt in (
    ('4.278', 225, 240, [('225^', '240^'), (r'referensvinkel \(45^', r'referensvinkel \(60^'), (r'för \(45^', r'för \(60^'),
                         (r'\cos225^\circ=\sin225^\circ=-\frac{\sqrt2}{2}', r'\cos240^\circ=-\frac12,\qquad\sin240^\circ=-\frac{\sqrt3}{2}'),
                         (r'\(\cos225^\circ=-\tfrac{\sqrt2}{2}\), \(\sin225^\circ=-\tfrac{\sqrt2}{2}\)', r'\(\cos240^\circ=-\tfrac12\), \(\sin240^\circ=-\tfrac{\sqrt3}{2}\)')], ['-1/2', '-sqrt(3)/2']),
    ('4.279', 330, 300, [('330^', '300^'), (r'referensvinkel \(30^', r'referensvinkel \(60^'), (r'för \(30^', r'för \(60^'),
                         (r'\cos330^\circ=\frac{\sqrt3}{2},\qquad\sin330^\circ=-\frac12', r'\cos300^\circ=\frac12,\qquad\sin300^\circ=-\frac{\sqrt3}{2}'),
                         (r'\(\cos330^\circ=\tfrac{\sqrt3}{2}\), \(\sin330^\circ=-\tfrac12\)', r'\(\cos300^\circ=\tfrac12\), \(\sin300^\circ=-\tfrac{\sqrt3}{2}\)')], ['1/2', '-sqrt(3)/2'])):
    if n.Q[uid]['rättSvar'] != ratt:
        n.kort(uid, byten, ratt=ratt)
        q = n.kopia(uid)
        q['t'] = vinkelfigur(q['t'], gammal, ny)
        n.byt(q)
n.kort('3.1337', [('-2x^2+80x-300', '-2x^2+100x-400'), ('-4x+80', '-4x+100'), ('&4x=80', '&4x=100'), ('&x=20', '&x=25'), (r'\(x=20\)', r'\(x=25\)'),
                  ('20 varor', '25 varor')], ratt=25)
n.spara(SKRIV)

# Ma4: derivator, integraler och komplexa tal. Trigonometrin tas i omgång 92.
n = Nyatal('mato2')
D = n.del_
D('2.93', 'c', (r'\(\sin^3x\)', r'\(\cos^3x\)'),
  [(r'\(\sin^3x=(\sin x)^3\)', r'\(\cos^3x=(\cos x)^3\)'), (r"3(\sin x)^2\cdot(\sin x)'=3\sin^2x\cos x", r"3(\cos x)^2\cdot(\cos x)'=-3\cos^2x\sin x"),
   (r'\(3\sin^2x\cos x\)', r'\(-3\cos^2x\sin x\)')], ratt='-3*cos(x)^2*sin(x)')
D('2.215', 'c', (r'\sin5x', r'\sin7x'), [(r'5\cos5x', r'7\cos7x'), (r'\(5x\)', r'\(7x\)')], ratt='7*cos(7x)')
D('2.191', 'a', (r'\sin(3x)', r'\sin(8x)'), [(r'\cos(3x)\cdot3=3\cos(3x)', r'\cos(8x)\cdot8=8\cos(8x)'), (r'3\cos 3x', r'8\cos 8x')], ratt='8*cos(8x)')
D('2.191', 'c', (r'e^{2x}', r'e^{7x}'), [(r'2e^{2x}', r'7e^{7x}')], ratt='7*e^(7x)')
D('2.191', 'd', (r'\ln(4x)', r'\ln(5x+2)'), [(r"\frac{(4x)'}{4x}=\frac{4}{4x}=\frac1x", r"\frac{(5x+2)'}{5x+2}=\frac{5}{5x+2}"), (r'\(\frac1x\)', r'\(\frac{5}{5x+2}\)')],
  ratt='5/(5x+2)')
D('2.586', 'a', (r'\dfrac{x+1}{x-1}', r'\dfrac{3x+2}{x-4}'),
  [(r'\frac{1\cdot(x-1)-(x+1)\cdot1}{(x-1)^2}', r'\frac{3\cdot(x-4)-(3x+2)\cdot1}{(x-4)^2}'), ('x-1-x-1=-2', '3x-12-3x-2=-14'),
   (r'-\dfrac{2}{(x-1)^2}', r'-\dfrac{14}{(x-4)^2}')], ratt='-14/(x-4)^2')
D('2.85', 'b', (r'\(e^{x^2}\)', r'\(e^{x^4}\)'), [(r'e^{x^2}\cdot2x=2xe^{x^2}', r'e^{x^4}\cdot4x^3=4x^3e^{x^4}'), (r'\(2xe^{x^2}\)', r'\(4x^3e^{x^4}\)')], ratt='4x^3*e^(x^4)')
n.kort('2.449', [(r'\(f(x)=e^{\sin x}\)', r'\(f(x)=e^{\cos x}\)'), (r"h(x)=\sin x,\ h'(x)=\cos x", r"h(x)=\cos x,\ h'(x)=-\sin x"),
                 (r'e^{\sin x}\cdot\cos x', r'e^{\cos x}\cdot(-\sin x)'), (r'e^{\sin x}\cos x', r'-e^{\cos x}\sin x')], ratt='-e^(cos(x))*sin(x)')
n.kort('2.409', [('e^{2x+1}', 'e^{3x+1}'), (r'e^{2x+1}\cdot2=2e^{2x+1}', r'e^{3x+1}\cdot3=3e^{3x+1}'), ('2e^{1}=2e', '3e^{1}=3e'), (r'\(2e\)', r'\(3e\)')], ratt='3*e')
n.kort('2.426', [('5e^{2x}', '4e^{3x}'), (r'\frac{d}{dx}e^{2x}=2e^{2x}', r'\frac{d}{dx}e^{3x}=3e^{3x}'), ('Konstanten 5', 'Konstanten 4'),
                 (r'5\cdot2e^{2x}=10e^{2x}', r'4\cdot3e^{3x}=12e^{3x}'), ('=10e^{2x}\\)', '=12e^{3x}\\)')], ratt='12*e^(3x)')
n.kort('2.427', [(r'\ln(3x)', r'\ln\dfrac{x}{3}'), (r'\(\ln(ab)=\ln a+\ln b\)', r'\(\ln\frac{a}{b}=\ln a-\ln b\)'), (r'\ln3+\ln x', r'\ln x-\ln3'),
                 (r'0+\frac1x=\frac1x', r'\frac1x-0=\frac1x'), ('för en produkt', 'för en kvot')])
n.kort('2.429', [('x^2+1', 'x^3+2'), (r"h(x)=x^2+1,\ h'(x)=2x", r"h(x)=x^3+2,\ h'(x)=3x^2"), (r'\frac{1}{x^2+1}\cdot2x=\frac{2x}{x^2+1}', r'\frac{1}{x^3+2}\cdot3x^2=\frac{3x^2}{x^3+2}'),
                 (r'\(f' + r"'(x)=\frac{2x}{x^2+1}", r'\(f' + r"'(x)=\frac{3x^2}{x^3+2}")], ratt='3*x^2/(x^3+2)')
n.kort('2.428', [(r'e^{x}\sin x', r'e^{x}\sin2x'), (r"v=\sin x,\ v'=\cos x", r"v=\sin2x,\ v'=2\cos2x"), (r'e^x\sin x+e^x\cos x', r'e^x\sin2x+e^x\cdot2\cos2x'),
                 (r'e^x(\sin x+\cos x)', r'e^x(\sin2x+2\cos2x)')], ratt='e^x*(sin(2x)+2*cos(2x))')
n.kort('2.648', [(r'\dfrac9x', r'\dfrac{16}x'), (r'\frac{9}{x^2}', r'\frac{16}{x^2}'), ('x^2=9', 'x^2=16'), (r'är \(x=3\)', r'är \(x=4\)'), ('&  & 3 &', '&  & 4 &'),
                 (r'f(3)=3+\frac93=6', r'f(4)=4+\frac{16}4=8'), ('värdet är 6', 'värdet är 8')], ratt=8)
D('3.38', 'a', ('6x^2-4x+3', '12x^2+2x-7'), [(r'\frac{6x^3}{3}-\frac{4x^2}{2}+3x=2x^3-2x^2+3x', r'\frac{12x^3}{3}+\frac{2x^2}{2}-7x=4x^3+x^2-7x'),
  (r'\(F(x)=2x^3-2x^2+3x\)', r'\(F(x)=4x^3+x^2-7x\)'), (r'\(6x^2\), \(-4x\) och 3', r'\(12x^2\), \(2x\) och \(-7\)')], ratt='4x^3+x^2-7x')
D('3.38', 'd', (r'f(x)=\dfrac3x', r'f(x)=\dfrac{10}x'), [('Faktorn 3', 'Faktorn 10'), (r'3\ln x', r'10\ln x')], ratt='10\\ln x')
D('3.205', 'a', (r'\int_0^2(3x^2+1)', r'\int_0^3(x^2+2)'), [(r'\left[x^3+x\right]_0^2=(8+2)-0=10', r'\left[\frac{x^3}{3}+2x\right]_0^3=(9+6)-0=15'), ('</strong> 10', '</strong> 15'),
  (r'\(3x^2+1\)', r'\(x^2+2\)')], ratt=15)
D('3.29', 'a', (r'\int_0^1 e^x', r'\int_1^3 e^x'), [(r'\int_0^1e^x\,dx=\left[e^x\right]_0^1=e^1-e^0=e-1', r'\int_1^3e^x\,dx=\left[e^x\right]_1^3=e^3-e^1=e^3-e'), (r'\(e-1\)', r'\(e^3-e\)'), (r'Vad är \(e^0\)?', r'Vad är \(e^1\)?')], ratt='e^3-e')
D('3.29', 'b', (r'\int_1^e\frac{1}{x}', r'\int_1^{e^5}\frac{1}{x}'), [(r'\int_1^e\frac1x\,dx=\left[\ln x\right]_1^e=\ln e-\ln1=1-0=1', r'\int_1^{e^5}\frac1x\,dx=\left[\ln x\right]_1^{e^5}=\ln e^5-\ln1=5-0=5'),
  ('</strong> 1', '</strong> 5'), (r'\(\ln e\)', r'\(\ln e^5\)')], ratt=5)
D('3.29', 'c', (r'\int_0^{\pi/2}\cos x', r'\int_0^{\pi/6}\cos x'), [(r'\right]_0^{\pi/2}=1-0=1', r'\right]_0^{\pi/6}=\frac12-0=\frac12'), ('</strong> 1.', r'</strong> \(\frac12\).')], ratt='1/2')
D('3.85', 'a', (r'\int_{-1}^{1}x^2', r'\int_{-2}^{2}x^2'), [(r'\right]_{-1}^{1}=\frac13-\left(-\frac13\right)=\frac23', r'\right]_{-2}^{2}=\frac83-\left(-\frac83\right)=\frac{16}3'),
  (r'\(\frac23\)', r'\(\frac{16}3\)'), ('(-1)^3', '(-2)^3')], ratt='16/3')
D('3.85', 'd', (r'\int_1^e\frac{3}{x}', r'\int_e^{e^3}\frac{2}{x}'), [(r'\int_1^e\frac3x\,dx=\left[3\ln x\right]_1^e=3-0=3', r'\int_e^{e^3}\frac2x\,dx=\left[2\ln x\right]_e^{e^3}=2\cdot3-2\cdot1=4'),
  ('</strong> 3', '</strong> 4'), (r'\(\ln e\) och \(\ln1\)', r'\(\ln e^3\) och \(\ln e\)')], ratt=4)
D('3.60', 'a', (r'\int_0^1 e^{2x}', r'\int_0^1 e^{3x}'), [(r'\int_0^1e^{2x}\,dx=\left[\frac{e^{2x}}{2}\right]_0^1=\frac{e^2}{2}-\frac12=\frac{e^2-1}{2}', r'\int_0^1e^{3x}\,dx=\left[\frac{e^{3x}}{3}\right]_0^1=\frac{e^3}{3}-\frac13=\frac{e^3-1}{3}'),
  (r'\(\frac{e^2-1}{2}\)', r'\(\frac{e^3-1}{3}\)'), (r'\(e^{2x}\)', r'\(e^{3x}\)')], ratt='(e^3-1)/(3)')
D('3.204', 'b', (r'\dfrac{3}{x}', r'\dfrac{8}{x}'), [('Faktorn 3', 'Faktorn 8'), (r'3\ln x', r'8\ln x')], ratt='8\\ln x')
D('3.204', 'c', ('5e^{2x}', '6e^{3x}'), [(r'5\cdot\frac{e^{2x}}{2}=\frac52e^{2x}', r'6\cdot\frac{e^{3x}}{3}=2e^{3x}'), (r'\(H(x)=\frac52e^{2x}\)', r'\(H(x)=2e^{3x}\)'), (r'\(e^{2x}\)', r'\(e^{3x}\)')], ratt='2e^{3x}')
D('3.204', 'd', (r'4\cos x-2\sin x', r'5\cos x+3\sin x'), [(r'4\sin x-2\cdot(-\cos x)=4\sin x+2\cos x', r'5\sin x+3\cdot(-\cos x)=5\sin x-3\cos x'),
  (r'\(P(x)=4\sin x+2\cos x\)', r'\(P(x)=5\sin x-3\cos x\)'), (r'\(-\sin x\)?', r'\(\sin x\)?')], ratt='5\\sin x-3\\cos x')
D('3.88', 'b', (r'\(e^{2x}\)', r'\(e^{4x}\)'), [(r'\frac{e^{2x}}{2}=\frac12e^{2x}', r'\frac{e^{4x}}{4}=\frac14e^{4x}'), (r'\(F(x)=\frac12e^{2x}\)', r'\(F(x)=\frac14e^{4x}\)')], ratt='\\frac14e^{4x}')
D('3.88', 'd', (r'\dfrac{1}{x}', r'\dfrac{2}{3x}'), [(r'\(F(x)=\ln x\)', r'\(F(x)=\frac23\ln x\)'), (r'\(\ln x\)</p>', r'\(\ln x\)</p><p>Faktorn \(\frac23\) följer med.</p>'),
  ('<p>Vilken funktion har derivatan', '<p>Vilken faktor kan du skriva framför \\(\\frac1x\\)? Vilken funktion har derivatan')], ratt='\\frac23\\ln x')
D('3.170', 'd', (r'\frac5x', r'\frac9x'), [('Faktorn 5', 'Faktorn 9'), (r'5\ln x', r'9\ln x')], ratt='9\\ln x')
D('3.72', 'd', (r'\dfrac{5}{x}', r'\dfrac{12}{x}'), [('Faktorn 5', 'Faktorn 12'), (r'5\ln x', r'12\ln x')], ratt='12\\ln x')
D('3.82', 'c', (r'4\cos x', r'7\cos x'), [('Faktorn 4', 'Faktorn 7'), (r'4\sin x', r'7\sin x')], ratt='7\\sin x')
D('3.82', 'd', (r'\dfrac{3}{x}', r'\dfrac{6}{x}'), [('Faktorn 3', 'Faktorn 6'), (r'3\ln x', r'6\ln x')], ratt='6\\ln x')
D('3.45', 'd', (r'F\left(\dfrac{\pi}{2}\right)=4', r'F(\pi)=2'), [(r'F\left(\frac\pi2\right)=4', r'F(\pi)=2'), (r'\sin\frac\pi2+C=4\quad\Leftrightarrow\quad C=3', r'\sin\pi+C=2\quad\Leftrightarrow\quad C=2'),
  (r'\sin x+3', r'\sin x+2'), (r'för \(\frac\pi2\)', r'för \(\pi\)')], ratt='sin(x)+2')
D('3.172', 'b', (r'\(e^{2x}\)', r'\(e^{-5x}\)'), [(r'\(k=2\)', r'\(k=-5\)'), (r'\(F(x)=\frac12e^{2x}\)', r'\(F(x)=-\frac15e^{-5x}\)')], ratt='-\\frac15e^{-5x}')
n.kort('4.621', [(r'\int_0^{\pi}', r'\int_{\pi/3}^{\pi}'), (r'\right]_0^{\pi}', r'\right]_{\pi/3}^{\pi}'), (r'-\cos\pi-(-\cos0)=1-(-1)=2', r'-\cos\pi-\left(-\cos\frac\pi3\right)=1+\frac12=\frac32'),
                 ('</strong> 2', r'</strong> \(\frac32\)')], ratt=1.5)
D('3.167', 'c', (r'2\cos x', r'6\cos x'), [('Faktorn 2', 'Faktorn 6'), (r'2\sin x', r'6\sin x'), ('tvåan', 'sexan')], ratt='6\\sin x')
D('3.175', 'd', (r'\frac4x', r'\frac{1}{2x}'), [('Faktorn 4', r'Faktorn \(\frac12\)'), (r'4\ln x', r'\frac12\ln x')], ratt='\\frac12\\ln x')
n.kort('3.501', [(r'0\le x\le3', r'1\le x\le4'), (r'\int_0^3x^2', r'\int_1^4x^2'), (r'\Big]_0^3=\frac13\cdot9=3', r'\Big]_1^4=\frac13\cdot21=7'), ('</strong> 3', '</strong> 7')], ratt=7)
n.kort('3.476', [('200+50t', '300+20t'), (r'0\le t\le4', r'0\le t\le5'), (r'\int_0^4', r'\int_0^5'), (r'\left[200t+25t^2\right]_0^4', r'\left[300t+10t^2\right]_0^5'),
                 ('800+400-0=1200', r'1\,500+250-0=1\,750'), ('1200 J', '1\u00a0750 J')], ratt=1750)
D('4.186', 'a', ('(3+2i)+(5-7i)', '(4-3i)+(2+5i)'), [('(3+5)+(2-7)i=8-5i', '(4+2)+(-3+5)i=6+2i'), (r'\(8-5i\)', r'\(6+2i\)')], ratt='6+2*i')
D('4.83', 'a', ('(3+2i)+(5-7i)', '(-1+6i)+(4-2i)'), [('(3+5)+(2-7)i=8-5i', '(-1+4)+(6-2)i=3+4i'), (r'\(8-5i\)', r'\(3+4i\)')], ratt='3+4*i')
D('4.83', 'd', ('(1+i)^2', '(3+i)^2'), [(r'1^2+2\cdot 1\cdot i+i^2', r'3^2+2\cdot 3\cdot i+i^2'), ('1+2i-1=2i', '9+6i-1=8+6i'), (r'\(2i\)', r'\(8+6i\)')], ratt='8+6*i')
n.kort('4.501', [('x^2-1', 'x^2-9'), (r'{x-1}', r'{x+3}'), (r'\frac{(x+1)(x-1)}{x-1}=x+1', r'\frac{(x+3)(x-3)}{x+3}=x-3'), (r'\(x+1\)', r'\(x-3\)')], ratt='x-3')
D('4.57', 'a', ('i^{18}', 'i^{29}'), [(r'18=4\cdot4+2', r'29=4\cdot7+1'), ('=i^2=-1', '=i^1=i'), (r'</strong> \(-1\)', r'</strong> \(i\)')], ratt='i')
D('4.189', 'a', (r'\frac{3+i}{1-i}', r'\frac{1+5i}{1-i}'), [('(3+i)(1+i)', '(1+5i)(1+i)'), ('3+3i+i+i^2', '1+i+5i+5i^2'), (r'\frac{2+4i}{2}=1+2i', r'\frac{-4+6i}{2}=-2+3i'), (r'\(1+2i\)', r'\(-2+3i\)')], ratt='-2+3*i')
D('4.287', 'd', (r'\frac{5+i}{1-i}', r'\frac{9+i}{1+i}'), [(r'konjugat \(1+i\)', r'konjugat \(1-i\)'), (r'\frac{(5+i)(1+i)}{(1-i)(1+i)}', r'\frac{(9+i)(1-i)}{(1+i)(1-i)}'), ('5+5i+i+i^2', '9-9i+i-i^2'),
  (r'\frac{4+6i}{2}=2+3i', r'\frac{10-8i}{2}=5-4i'), (r'\(2+3i\)', r'\(5-4i\)')], ratt='5-4*i')
D('4.191', 'c', ('2z=6-8i', '3z=12-6i'), [(r'med \(2\)', r'med \(3\)'), (r'\frac{6-8i}{2}=3-4i', r'\frac{12-6i}{3}=4-2i'), (r'\(z=3-4i\)', r'\(z=4-2i\)')], ratt='4-2*i')
D('4.99', 'c', ('(1+i)z=4', '(1+i)z=6'), [(r'\frac{4}{1+i}', r'\frac{6}{1+i}'), ('4(1-i)', '6(1-i)'), ('4-4i', '6-6i'), ('2-2i', '3-3i')], ratt='3-3*i')
D('4.190', 'c', ('(1+i)^2', '(1+4i)^2'), [('1+2i+i^2=1+2i-1=2i', '1+8i+16i^2=1+8i-16=-15+8i'), (r'\(2i\)', r'\(-15+8i\)'), ('Vilka termer tar ut varandra?', r'Vad blir \((4i)^2\)?')], ratt='-15+8*i')
D('4.300', 'c', ('(2-i)^2', '(5-i)^2'), [(r'2^2-2\cdot 2\cdot i+i^2', r'5^2-2\cdot 5\cdot i+i^2'), ('4-4i-1=3-4i', '25-10i-1=24-10i'), (r'\(3-4i\)', r'\(24-10i\)')], ratt='24-10*i')
D('4.187', 'a', ('(2+i)(3-2i)', '(1+4i)(2-i)'), [('6-4i+3i-2i^2', '2-i+8i-4i^2'), ('6-i+2=8-i', '2+7i+4=6+7i'), (r'\(8-i\)', r'\(6+7i\)')], ratt='6+7*i')
D('4.307', 'c', ('(1-i)(1+i)', '(3-i)(3+i)'), [('1^2+1^2=2', '3^2+1^2=10'), ('</strong> 2', '</strong> 10')], ratt=10)
n.kort('4.488', [(r'\(e^{i\pi}\)', r'\(e^{i\frac{3\pi}{2}}\)'), (r'e^{i\pi}=\cos\pi+i\sin\pi=-1+0i=-1', r'e^{i\frac{3\pi}{2}}=\cos\frac{3\pi}{2}+i\sin\frac{3\pi}{2}=0+i\cdot(-1)=-i'),
                 (r'</strong> \(-1\)', r'</strong> \(-i\)'), (r'är \(\pi\)', r'är \(\frac{3\pi}{2}\)')], ratt='-i')
n.kort('4.502', [(r'\frac{x^3-8}{x-2}', r'\frac{x^3+64}{x+4}'), (r'x^2(x-2)=x^3-2x^2\quad\Rightarrow\quad\text{kvar: }2x^2-8', r'x^2(x+4)=x^3+4x^2\quad\Rightarrow\quad\text{kvar: }-4x^2+64'),
                 (r'är \(2x\)', r'är \(-4x\)'), (r'2x(x-2)=2x^2-4x\quad\Rightarrow\quad\text{kvar: }4x-8', r'-4x(x+4)=-4x^2-16x\quad\Rightarrow\quad\text{kvar: }16x+64'),
                 (r'är \(4\)', r'är \(16\)'), (r'4(x-2)=4x-8', r'16(x+4)=16x+64'), ('x^2+2x+4', 'x^2-4x+16'), (r'\(x-2\)', r'\(x+4\)')], ratt='x^2-4x+16')
D('4.145', 'd', ('x^2+6x+25=0', 'x^2+8x+25=0'), [(r'x=-3\pm\sqrt{9-25}', r'x=-4\pm\sqrt{16-25}'), (r'x=-3\pm\sqrt{-16}=-3\pm4i', r'x=-4\pm\sqrt{-9}=-4\pm3i'), (r'\(x=-3\pm4i\)', r'\(x=-4\pm3i\)')],
  ratt=['-4+3*i', '-4-3*i'])
# Svar som gått från heltal till bråk eller komplext tal rättas som uttryck.
for uid, i in (('3.29', 2), ('4.57', 0)):
    q = n.kopia(uid)
    q['svarFormat'][i] = 'uttryck'
    if q != n.Q[uid]:
        n.byt(q)
# Polynomdivision: det första steget gäller kvotens första term, inte "nästa".
for uid in ('4.49', '4.172', '4.279', '4.312', '4.502'):
    q = n.kopia(uid)
    q['s'] = re.sub(r'(<ol class="facit-steglista"[^>]*><li><p class="facit-rubrik">)Nästa term i kvoten', r'\1Första termen i kvoten', q['s'])
    for d in q.get('spelDelar') or []:
        d['s'] = re.sub(r'(<ol class="facit-steglista"[^>]*><li><p class="facit-rubrik">)Nästa term i kvoten', r'\1Första termen i kvoten', d['s'])
    if q != n.Q[uid]:
        n.byt(q)
n.spara(SKRIV)
