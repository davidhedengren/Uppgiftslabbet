# -*- coding: utf-8 -*-
"""Omgång 339 (2026-12-25): sexton triangelfacit i Ma3c räknas i den ordning eleven räknar.

Facit satte in vinklar innan de var bestämda (4.543) eller hoppade över vinkelsumman och
uppställningen i sinussatsen. Nu står satsen som rubrik, uppställningen först och sedan talen.
Körs: python -X utf8 tools/triangelfacit-i-ratt-ordning-2026-12-25.py [--skriv]
"""
import os, sys
HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte
from ersatt import ersatt

VS = r'Vinkelsumman i en triangel är \(180^\circ\)'
SS = r'Sinussatsen: \(\dfrac{a}{\sin A}=\dfrac{b}{\sin B}\)'
SI = r'Sinussatsen med sinus i täljaren: \(\dfrac{\sin A}{a}=\dfrac{\sin B}{b}\)'
AS = r'Areasatsen: \(T=\dfrac{ab\sin C}{2}\)'

# '#' rubrik, '$' uträkning, '=' svar, annars förklaring
FACIT = {
'4.533': [
 '# ' + VS, r'$ C=180^\circ-55^\circ-75^\circ=50^\circ',
 '# ' + SS, r'\(AC\) ligger mitt emot \(B\), och \(AB\) ligger mitt emot \(C\).',
 r'$ \frac{AC}{\sin75^\circ}=\frac{60}{\sin50^\circ}',
 r'$ AC=\frac{60\sin75^\circ}{\sin50^\circ}\approx75{,}6556\ \text{m}',
 '# ' + AS, r'Vinkeln \(A\) ligger mellan \(AB\) och \(AC\).',
 r'$ T=\frac{60\cdot75{,}6556\cdot\sin55^\circ}{2}\approx1859{,}20\ \text{m}^2',
 '= Arean är 1859,20 m².'],
'4.535': [
 '# Den längsta sidan ligger mitt emot den största vinkeln', 'Det är alltså sidan mitt emot 75° som söks.',
 r'# Sinussatsen: sidan delad med sinus för motstående vinkel är alltid lika stor',
 r'Kalla kvoten \(k\). Då är sidorna \(k\sin45^\circ\), \(k\sin60^\circ\) och \(k\sin75^\circ\).',
 '# Omkretsen är 36 cm', r'$ k(\sin45^\circ+\sin60^\circ+\sin75^\circ)=36',
 r'$ k=\frac{36}{\sin45^\circ+\sin60^\circ+\sin75^\circ}\approx14{,}1785',
 '# Sidan mitt emot 75°', r'$ 14{,}1785\cdot\sin75^\circ\approx13{,}70\ \text{cm}',
 '= 13,70 cm.'],
'4.538': [
 '# ' + SI, r'$ \frac{\sin B}{10}=\frac{\sin30^\circ}{7}', r'$ \sin B=\frac{10\sin30^\circ}{7}=\frac57',
 '# Två vinklar har samma sinusvärde', 'Räknaren ger den spetsiga vinkeln. Den trubbiga är 180° minus den.',
 r'$ B_1\approx45{,}58^\circ', r'$ B_2\approx180^\circ-45{,}58^\circ=134{,}42^\circ',
 '# ' + VS, r'$ C_1\approx180^\circ-30^\circ-45{,}58^\circ=104{,}42^\circ',
 r'$ C_2\approx180^\circ-30^\circ-134{,}42^\circ=15{,}58^\circ',
 r'# Areasatsen: \(T=\dfrac{ab\sin C}{2}\) för båda trianglarna',
 r'$ T_1=\frac{7\cdot10\cdot\sin104{,}42^\circ}{2}\approx33{,}90\ \text{cm}^2',
 r'$ T_2=\frac{7\cdot10\cdot\sin15{,}58^\circ}{2}\approx9{,}40\ \text{cm}^2',
 '= Den största arean är 33,90 cm².'],
'4.539': [
 '# Basvinklarna i en likbent triangel är lika stora', r'$ \frac{180^\circ-40^\circ}{2}=70^\circ',
 '# ' + SS, r'Kalla de lika långa sidorna \(x\). Basen \(a\) ligger mitt emot toppvinkeln.',
 r'$ \frac{a}{\sin40^\circ}=\frac{x}{\sin70^\circ}', r'$ a=\frac{x\sin40^\circ}{\sin70^\circ}\approx0{,}684040x',
 '# Omkretsen är 40 cm', r'$ 2x+0{,}684040x=40', r'$ x=\frac{40}{2{,}684040}\approx14{,}9029',
 '# ' + AS, 'Toppvinkeln ligger mellan de två lika långa sidorna.',
 r'$ T=\frac{14{,}9029^2\cdot\sin40^\circ}{2}\approx71{,}38\ \text{cm}^2',
 '= Arean är 71,38 cm².'],
'4.540': [
 r'# Vinkeln \(B\) i triangeln och 65° är tillsammans 180°', r'$ B=180^\circ-65^\circ=115^\circ',
 '# ' + VS, r'$ C=180^\circ-40^\circ-115^\circ=25^\circ',
 '# ' + SS, r'\(AC\) ligger mitt emot \(B\), och \(AB\) ligger mitt emot \(C\).',
 r'$ \frac{AC}{\sin115^\circ}=\frac{30}{\sin25^\circ}', r'$ AC=\frac{30\sin115^\circ}{\sin25^\circ}\approx64{,}3352\ \text{m}',
 r'# Sinus: \(\sin v=\dfrac{\text{motstående katet}}{\text{hypotenusan}}\)',
 r'Kalla höjden \(h\). Den ligger mitt emot 40° i den rätvinkliga triangel som har hypotenusan \(AC\).',
 r'$ h=64{,}3352\cdot\sin40^\circ\approx41{,}35\ \text{m}',
 r'= \(C\) ligger 41,35 m över marken.'],
'4.541': [
 '# ' + VS, r'$ C=180^\circ-60^\circ-80^\circ=40^\circ',
 r'# Sinussatsen i triangeln \(ABC\)', r'\(AC\) ligger mitt emot \(B\), och \(AB\) ligger mitt emot \(C\).',
 r'$ AC=\frac{10\sin80^\circ}{\sin40^\circ}\approx15{,}3209\ \text{cm}',
 r'# Vinklarna i triangeln \(ACD\)', r'\(CD\) halverar vinkeln \(C\), så vinkeln vid \(C\) är 20°. Då är vinkeln vid \(D\)',
 r'$ 180^\circ-60^\circ-20^\circ=100^\circ',
 r'# Sinussatsen i triangeln \(ACD\)', r'\(CD\) ligger mitt emot 60°, och \(AC\) ligger mitt emot 100°.',
 r'$ CD=\frac{15{,}3209\cdot\sin60^\circ}{\sin100^\circ}\approx13{,}47\ \text{cm}',
 r'= \(CD\approx13{,}47\) cm.'],
'4.543': [
 '# ' + SI, r'$ \frac{\sin B}{14}=\frac{\sin35^\circ}{10}', r'$ \sin B=\frac{14\sin35^\circ}{10}\approx0{,}8030',
 r'# Vinkeln \(B\) är trubbig', 'Räknaren ger den spetsiga vinkeln, 53,42°. Den trubbiga är 180° minus den.',
 r'$ B\approx180^\circ-53{,}42^\circ=126{,}58^\circ',
 '# ' + VS, r'$ C\approx180^\circ-35^\circ-126{,}58^\circ=18{,}42^\circ',
 '# ' + SS, r'Sidan \(c\) ligger mitt emot \(C\).', r'$ \frac{c}{\sin18{,}42^\circ}=\frac{10}{\sin35^\circ}',
 r'$ c=\frac{10\sin18{,}42^\circ}{\sin35^\circ}\approx5{,}51\ \text{cm}',
 '= 5,51 cm.'],
'4.544': [
 '# ' + SI, r'Sidan \(b\) är hälften av \(a\).', r'$ \sin B=\frac{b}{a}\cdot\sin50^\circ=\frac{\sin50^\circ}{2}\approx0{,}3830',
 '# Bara den spetsiga vinkeln får plats', r'Räknaren ger \(B\approx22{,}52^\circ\). Den trubbiga vinkeln, cirka 157,5°, skulle tillsammans med \(A=50^\circ\) bli mer än 180°.',
 '# ' + VS, r'$ C\approx180^\circ-50^\circ-22{,}52^\circ\approx107{,}5^\circ',
 r'= \(C\approx107{,}5^\circ\).'],
'4.547': [
 '# ' + SS, r'$ \frac{x+2}{\sin30^\circ}=\frac{2x}{\sin80^\circ}',
 r'# Multiplicera korsvis och använd \(\sin30^\circ=\dfrac12\)', r'$ (x+2)\sin80^\circ=2x\cdot\frac12=x',
 r'# Samla termerna med \(x\) i högra ledet', r'$ 2\sin80^\circ=x-x\sin80^\circ', r'$ 2\sin80^\circ=x(1-\sin80^\circ)',
 '# Dividera med parentesen', r'$ x=\frac{2\sin80^\circ}{1-\sin80^\circ}\approx129{,}65',
 r'= \(x\approx129{,}65\).'],
'4.548': [
 '# ' + SS, r'Skriv \(b\) med hjälp av \(a\).', r'$ \frac{b}{\sin70^\circ}=\frac{a}{\sin35^\circ}', r'$ b=\frac{a\sin70^\circ}{\sin35^\circ}',
 '# ' + VS, r'Vinkeln \(C\) ligger mellan \(a\) och \(b\).', r'$ C=180^\circ-35^\circ-70^\circ=75^\circ',
 '# ' + AS, r'$ 60=\frac{a^2\sin70^\circ\sin75^\circ}{2\sin35^\circ}',
 r'# Lös ut \(a\)', r'$ a^2=\frac{120\sin35^\circ}{\sin70^\circ\sin75^\circ}\approx75{,}83', r'$ a\approx\sqrt{75{,}83}\approx8{,}71\ \text{cm}',
 '= 8,71 cm.'],
'4.556': [
 '# Pythagoras sats: sidan 11 cm är hypotenusa', r'Kalla den förlängda sidan \(x\).', r'$ x^2+8^2=11^2', r'$ x^2=121-64=57',
 r'$ x=\sqrt{57}\approx7{,}55\ \text{cm}',
 '# Förlängningen är den nya längden minus den gamla', r'$ \sqrt{57}-6\approx1{,}55\ \text{cm}',
 '= 1,55 cm.'],
'4.560': [
 r'# Cosinussatsen löst för vinkeln: \(\cos C=\dfrac{a^2+b^2-c^2}{2ab}\)',
 'Börja med gränsfallet, där den tredje sidan är precis 9 cm.', r'$ \cos v=\frac{5^2+7^2-9^2}{2\cdot5\cdot7}=-0{,}1',
 r'$ v=\cos^{-1}(-0{,}1)\approx95{,}74^\circ',
 '# Större vinkel ger längre motstående sida', 'Vinkeln måste vara större än 95,74°. Det minsta hela gradtalet är 96°.',
 '= 96°.'],
}
LEDTRAD = {'4.540': (r'Hur lång är sedan \(BC\)?', r'Hur lång är sedan \(AC\)?')}

BYT = {
'4.557': [(r'D=\arccos\left(\frac{11}{35}\right)', r'D=\cos^{-1}\left(\frac{11}{35}\right)')],
'4.596': [(r'\[C\approx95{,}4^\circ\quad\text{eller}\quad C\approx20{,}6^\circ\]', r'\[180^\circ-32^\circ-52{,}6^\circ=95{,}4^\circ\]</div><div class="facit-matte">\[180^\circ-32^\circ-127{,}4^\circ=20{,}6^\circ\]')],
'4.739': [(r'\(BC\) = 11 m ligger', r'\(BC=11\) m ligger')],
'4.820': [(r'<div class="facit-matte">\[B\approx130{,}1^\circ\quad\Rightarrow\quad C\approx14{,}9^\circ\]</div>', r'<p>Räknaren ger den spetsiga vinkeln, 49,9°. Den trubbiga är 180° minus den.</p><div class="facit-matte">\[B\approx180^\circ-49{,}9^\circ=130{,}1^\circ\]</div><div class="facit-matte">\[C\approx180^\circ-35^\circ-130{,}1^\circ=14{,}9^\circ\]</div>')],
}

def bygg(rader):
    ut, svar = [], ''
    for r in rader:
        if r.startswith('# '): ut.append(['<p class="facit-rubrik">%s</p>' % r[2:]])
        elif r.startswith('$ '): ut[-1].append(r'<div class="facit-matte">\[%s\]</div>' % r[2:])
        elif r.startswith('= '): svar = '<p class="facit-svar"><strong>Svar:</strong> %s</p>' % r[2:]
        else: ut[-1].append('<p>%s</p>' % r)
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
            + ''.join('<li>%s</li>' % ''.join(s) for s in ut) + '</ol>' + svar + '</div>')

k = Kortbyte('mato1')
n = 0
for i, rader in FACIT.items():
    q = k.kopia(i); fore = (q['s'], q['ledtrad'])
    q['s'] = bygg(rader)
    if i in LEDTRAD: q['ledtrad'] = q['ledtrad'].replace(*LEDTRAD[i])
    if (q['s'], q['ledtrad']) != fore: k.byt(q); n += 1
for i, par in BYT.items():
    q = k.kopia(i)
    if ersatt(q, par) is True: k.byt(q); n += 1
    else: assert all(ny in q['s'] for _, ny in par), i
print('%d kort ändrade' % n if n else 'inga ändringar')
k.spara('--skriv' in sys.argv)
