"""Variera frågan i Ma3c-dubbletter med figur (lärarbeslut 2026-12-17, ”kör dina förslag” i
granskning/2026-12-16/fas5/ma3c-dubbletter.md, avsnitt 1). Figuren och måtten står kvar; kortet får en annan fråga
till samma figur, så att figuren fortfarande stämmer. Svaren kontrolleras numeriskt.

2.85/2.90 står kvar: figurerna visar olika grafer (topp och dal i omvänd ordning), så korten är inte samma uppgift.
I 4.03/4.248 ändras 4.248 i stället för 4.03, eftersom 4.248 bara frågade efter halva 4.03.

Användning: python -X utf8 tools/sprak/omskr/mato1_dubbletter_figurer.py [--skriv]
"""
import os, sys
from math import acos, asin, degrees, radians, sin, sqrt
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dubbletthjalp import facit, arbete, andra, k


def figur(uid):
    t = k.Q[uid]['t']
    i, j = t.index('<svg'), t.index('</svg>') + len('</svg>')
    return t[i:j]


def ny_t(uid, fore, efter, inramning='span class="fig"'):
    """Ny text med kortets egen figur mellan fore och efter."""
    tagg = inramning.split()[0]
    return f'{fore}<{inramning}>{figur(uid)}</{tagg}>{efter}'


# 4.125 (= 4.17): höjden mot sidan 11 cm
T = 8 * 11 * sin(radians(42)) / 2
assert abs(2 * T / 11 - 5.353) < 1e-3
gammal = k.Q['4.125']['t']
andra('4.125', gammal,
      t=ny_t('4.125', '<p>En triangel har sidorna 8 cm och 11 cm, och vinkeln mellan dem är 42°.</p>',
             '<p>Bestäm triangelns höjd mot sidan 11 cm genom att först beräkna arean.</p>'),
      s=facit([(r'Areasatsen: \(T=\dfrac{ab\sin C}{2}\) med vinkeln 42° mellan sidorna',
                r'T=\frac{8\cdot11\cdot\sin42^\circ}{2}\approx29{,}44\ \text{cm}^2'),
               (r'Arean är också \(\dfrac{\text{bas}\cdot\text{höjd}}{2}\) med basen 11 cm',
                r'\frac{11\cdot h}{2}=29{,}44\quad\Rightarrow\quad h=\frac{2\cdot29{,}44}{11}\approx5{,}35\ \text{cm}'),
               ('Kontroll', r'<p>Höjden är också \(8\sin42^\circ\approx5{,}35\) cm.</p>')],
              r'\(h\approx5{,}35\) cm'),
      ledtrad=r'<p>Beräkna arean med areasatsen. Sätt sedan arean lika med \(\tfrac{11\cdot h}{2}\) och lös ut \(h\).</p>',
      rättSvar=5.35) if 'Hur stor är arean?' in gammal else None

# 2.400, 2.402, 2.403 (= 2.11, 2.15, 2.23): andra frågor till samma graf
g = k.Q['2.400']['t']
if 'Bestäm en ekvation för tangenten till' in g or 'är tangent till grafen' in g:
    andra('2.400', g,
          t=('<p>Visa att linjen \\(y=2x\\) tangerar grafen till</p><p>\\[f(x)=x^{2} + 1\\]</p>'
             '<p>i punkten där \\(x=1\\).</p><div class="fig smal">' + figur('2.400') + '</div>'),
          s=arbete([r'Punkten på grafen är \((1,f(1))=(1,2)\). Linjen går genom punkten, eftersom \(2\cdot1=2\).',
                    r'Derivatan är \(f^{\prime}(x)=2x\), så grafens lutning i punkten är \(f^{\prime}(1)=2\).',
                    r'Linjen har samma lutning 2 och går genom tangeringspunkten. Alltså tangerar linjen grafen i '
                    r'punkten där \(x=1\).']),
          ledtrad='<p>En linje är tangent i en punkt om den går genom punkten på grafen och har samma lutning som grafen där.</p>')
g = k.Q['2.402']['t']
if 'Bestäm en ekvation för tangenten till' in g or 'är tangent till grafen' in g:
    andra('2.402', g,
          t=('<p>Linjen \\(y=-2x\\) tangerar grafen till</p><p>\\[f(x)=x^{3} - 2 x.\\]</p>'
             '<p>Bestäm tangeringspunkten.</p><div class="fig smal">' + figur('2.402') + '</div>'),
          s=arbete([r'Tangenten har lutningen \(-2\), så \(f^{\prime}(x)=3x^2-2=-2\). Det ger \(3x^2=0\), alltså \(x=0\).',
                    r'Punkten på grafen är \((0,f(0))=(0,0)\).',
                    r'Kontroll: linjen \(y=-2x\) går genom \((0,0)\). Tangeringspunkten är \((0,0)\).']),
          ledtrad=r'<p>I tangeringspunkten har grafen samma lutning som linjen. Lös \(f^{\prime}(x)=-2\).</p>')
g = k.Q['2.403']['t']
if 'Bestäm en ekvation för tangenten till' in g:
    andra('2.403', g,
          t=('<p>Tangenten till grafen till</p><p>\\[f(x)=x^{3} - 3 x^{2} + 2\\]</p>'
             '<p>i punkten där \\(x=1\\) skär \\(y\\)-axeln. Bestäm skärningspunkten.</p>'
             '<div class="fig smal">' + figur('2.403') + '</div>'),
          s=arbete([r'\(f(1)=0\) och \(f^{\prime}(x)=3x^2-6x\), så \(f^{\prime}(1)=-3\).',
                    r'Tangenten genom \((1,0)\) blir \(y=-3(x-1)=-3x+3\).',
                    r'På \(y\)-axeln är \(x=0\), så \(y=3\). Skärningspunkten är \((0,3)\).']),
          ledtrad=r'<p>Bestäm först tangentens ekvation. Sätt sedan \(x=0\).</p>')

# 3.204 (= 2.203): var skär tangenten x-axeln?
g = k.Q['3.204']['t']
if 'Bestäm tangentens ekvation i punkten' in g:
    andra('3.204', g,
          t=('<p>För funktionen \\(f\\) gäller att \\(f(x)=x^2-4x+5\\).</p><div class="fig smal">' + figur('3.204') +
             '</div><p>Tangenten i punkten där \\(x=1\\) skär \\(x\\)-axeln. Bestäm skärningspunktens \\(x\\)-koordinat.</p>'),
          s=facit([(r'Punkt och lutning i \(x=1\)', [r'f(1)=1-4+5=2', r"f'(x)=2x-4\ \Rightarrow\ f'(1)=-2"]),
                   (r'Enpunktsformen: \(y-y_1=k(x-x_1)\)', r'y-2=-2(x-1)\quad\Rightarrow\quad y=-2x+4'),
                   (r'På \(x\)-axeln är \(y=0\)', r'-2x+4=0\quad\Rightarrow\quad x=2')], r'\(x=2\)'),
          ledtrad=r'<p>Bestäm tangentens ekvation med punkten \((1,f(1))\) och lutningen \(f^{\prime}(1)\). Sätt sedan \(y=0\).</p>',
          svarstyp='numeriskt', svarFormat='numeriskt', rättSvar=2)

# 2.260 (= 2.218): triangeln som tangenterna bildar med x-axeln
g = k.Q['2.260']['t']
assert abs(0.9 * 4 / 2 - 1.8) < 1e-12
if 'Bestäm tangenternas skärningspunkt.' in g:
    q = k.kopia('2.260')
    for f in ('svarsstruktur', 'svarEtiketter'):
        q.pop(f, None)
    k.byt(q)
    andra('2.260', g,
          t=('<p>Två tangenter till kurvan</p><p>\\[y=3x^2-2x+3\\]</p><p>tangerar i punkter med \\(x\\)-koordinaterna '
             '\\(-1\\) respektive \\(2\\). Tangenterna och \\(x\\)-axeln begränsar en triangel. Bestäm triangelns area.</p>'
             '<span class="fig">' + figur('2.260') + '</span>'),
          s=facit([(r"Lutningar med \(f'(x)=6x-2\)", r"f'(-1)=-8,\qquad f'(2)=10"),
                   ('Tangeringspunkterna', r'f(-1)=3+2+3=8,\qquad f(2)=12-4+3=11'),
                   ('De två tangenterna', [r'y-8=-8(x+1)\Rightarrow y=-8x', r'y-11=10(x-2)\Rightarrow y=10x-9']),
                   (r'Triangelns hörn: skärningarna med \(x\)-axeln och med varandra',
                    [r'-8x=0\Rightarrow x=0,\qquad 10x-9=0\Rightarrow x=0{,}9',
                     r'-8x=10x-9\Rightarrow x=\tfrac12,\ y=-4']),
                   (r'Basen längs \(x\)-axeln är 0,9 och höjden är 4',
                    r'A=\frac{0{,}9\cdot4}{2}=1{,}8')], r'\(1{,}8\) areaenheter'),
          ledtrad=r'<p>Bestäm båda tangenternas ekvationer. Triangelns hörn är tangenternas nollställen och deras skärningspunkt.</p>',
          svarstyp='numeriskt', svarFormat='numeriskt', rättSvar=1.8, tolerans=0.01)

# 2.629 och 2.742 (= 2.764 och 3.1094): var skär tangenten y-axeln?
g = k.Q['2.629']['t']
if 'Vid vilket \\(x\\)-värde skär tangenten \\(x\\)-axeln?' in g:
    andra('2.629', g,
          t=('<p>Vi drar en tangent till kurvan \\(y=x^2\\) i den punkt där \\(x=3\\). Var skär tangenten \\(y\\)-axeln? '
             'Ange \\(y\\)-koordinaten.</p><div class="fig smal">' + figur('2.629') + '</div>'),
          s=facit([(r'Tangenten i \(x=3\)', [r'f(3)=9,\qquad f'+"'"+r'(3)=6', r'y-9=6(x-3)\ \Rightarrow\ y=6x-9']),
                   (r'På y-axeln är \(x=0\)', r'y=6\cdot0-9=-9')], r'\(y=-9\)'),
          ledtrad=r'<p>Bestäm först tangentens ekvation och sätt sedan \(x=0\).</p>', rättSvar=-9)
g = k.Q['2.742']['t']
if 'Var skär tangenten \\(x\\)-axeln?' in g:
    andra('2.742', g,
          t=('<p>Vi drar en tangent till kurvan \\(y=x^2\\) i den punkt där \\(x=2\\). Var skär tangenten \\(y\\)-axeln? '
             'Ange \\(y\\)-koordinaten.</p><div class="fig smal">' + figur('2.742') + '</div>'),
          s=facit([(r'Tangenten i \((2,\,4)\) med lutningen 4', r'y-4=4(x-2)\quad\Rightarrow\quad y=4x-4'),
                   ('På y-axeln är x = 0', r'y=4\cdot0-4=-4')], r'\(-4\)'),
          ledtrad=r'<p>Bestäm först tangentens ekvation. Sätt sedan \(x=0\).</p>', rättSvar=-4)

# 4.248 (⊂ 4.03): tornets avstånd till linjen AB
AT = 120 * sin(radians(67)) / sin(radians(65))
assert abs(AT * sin(radians(48)) - 90.57) < 0.01
g = k.Q['4.248']['t']
if 'Rita en figur och bestäm avståndet \\(AT\\).' in g:
    andra('4.248', g,
          t=g.replace('Rita en figur och bestäm avståndet \\(AT\\).',
                      'Hur långt är det från tornet till den raka linjen genom \\(A\\) och \\(B\\)?'),
          s=arbete([r'Triangelns tredje vinkel är \(180^\circ-48^\circ-67^\circ=65^\circ\).',
                    r'Sinussatsen ger \(\dfrac{AT}{\sin67^\circ}=\dfrac{120}{\sin65^\circ}\), så \(AT\approx121{,}9\) m.',
                    r'Det kortaste avståndet till linjen \(AB\) är höjden från \(T\). I den rätvinkliga triangeln vid \(A\) '
                    r'är \(AT\) hypotenusa: \(h=AT\sin48^\circ\approx121{,}9\cdot\sin48^\circ\approx90{,}6\) m.',
                    r'Svar: ungefär \(\boxed{90{,}6\text{ m}}\).']),
          ledtrad=r'<p>Bestäm först \(AT\) med sinussatsen. Avståndet till linjen är höjden från \(T\), som du får ur en rätvinklig triangel.</p>')

# 4.108 (= 4.23): riktningen från hamnen
d = sqrt(18**2 + 25**2 - 2 * 18 * 25 * (-0.5))
v = degrees(asin(25 * sin(radians(120)) / d))
assert abs(v - 35.37) < 0.01
g = k.Q['4.108']['t']
if 'Hur långt från hamnen är färjan då?' in g:
    andra('4.108', g,
          t=g.replace('Hur långt från hamnen är färjan då?',
                      'I vilken riktning ligger färjan då, sett från hamnen? Ange vinkeln norr om öst.'),
          s=facit([('Triangeln start–vändpunkt–slut: inre vinkeln vid vändpunkten',
                    [r'180^\circ-60^\circ=120^\circ', '<p>Vinkeln 60° i färdriktningen är inte triangelns inre vinkel.</p>']),
                   (r'Cosinussatsen ger avståndet \(d\) från hamnen',
                    r'd^2=18^2+25^2-2\cdot18\cdot25\cos120^\circ=1399,\qquad d\approx37{,}40\ \text{km}'),
                   (r'Sinussatsen ger vinkeln \(v\) vid hamnen, mittemot sidan 25 km',
                    r'\sin v=\frac{25\sin120^\circ}{37{,}40}\approx0{,}579\quad\Rightarrow\quad v\approx35{,}4^\circ'),
                   ('Vinkeln är spetsig', '<p>Vinkeln vid hamnen är mindre än 60°, eftersom den ligger mittemot den '
                    'näst längsta sidan i en triangel där vinkeln vid vändpunkten är 120°.</p>')],
                  'ungefär 35,4° norr om öst'),
          ledtrad='<p>Bestäm först avståndet från hamnen med cosinussatsen. Använd sedan sinussatsen för vinkeln vid hamnen.</p>',
          rättSvar=35.4)

# 4.106 (= 4.73): avståndet från Jonas till bojen
BP = 80 * sin(radians(51)) / sin(radians(61))
assert abs(BP - 71.08) < 0.01
g = k.Q['4.106']['t']
if 'Hur långt ut från stranden ligger bojen?' in g:
    andra('4.106', g,
          t=g.replace('Hur långt ut från stranden ligger bojen?', 'Hur långt är det från Jonas till bojen?'),
          s=facit([(r'Vinkelsumman i en triangel är \(180^\circ\)',
                    r'\text{vinkeln vid bojen}=180^\circ-51^\circ-68^\circ=61^\circ'),
                   (r'Sinussatsen: \(\dfrac{a}{\sin A}=\dfrac{b}{\sin B}\): BP ligger mittemot 51°',
                    r'BP=80\cdot\frac{\sin51^\circ}{\sin61^\circ}\approx71{,}1\ \text{m}')], 'ungefär 71,1 m'),
          ledtrad='<p>Börja med triangelns tredje vinkel. Sidan från Jonas till bojen ligger mittemot vinkeln vid Elin.</p>',
          rättSvar=71.1)

# 4.110 (= 4.83): avståndet från sidan 63 m till motsatt hörn
C = acos((42**2 + 55**2 - 63**2) / (2 * 42 * 55))
T = 0.5 * 42 * 55 * sin(C)
assert abs(2 * T / 63 - 36.08) < 0.01
g = k.Q['4.110']['t']
if 'Hur stor är tomtens area?' in g:
    andra('4.110', g,
          t=g.replace('Hur stor är tomtens area?',
                      'En väg går längs sidan 63 m. Hur långt är det från vägen till tomtens motsatta hörn?'),
          s=facit([('Tre sidor kända: cosinussatsen ger en vinkel',
                    [r'\cos C=\frac{42^2+55^2-63^2}{2\cdot42\cdot55}=\frac{820}{4620}\approx0{,}177', r'\Rightarrow C\approx79{,}8^\circ']),
                   (r'Areasatsen: \(T=\tfrac12ab\sin C\) med sidorna 42 och 55',
                    r'T=\frac12\cdot42\cdot55\cdot\sin79{,}8^\circ\approx1137\ \text{m}^2'),
                   ('Avståndet till vägen är höjden mot sidan 63 m',
                    r'\frac{63\cdot h}{2}=1137\quad\Rightarrow\quad h=\frac{2\cdot1137}{63}\approx36{,}1\ \text{m}')],
                  'ungefär 36,1 m'),
          ledtrad='<p>Bestäm först tomtens area. Arean är också basen 63 m gånger höjden delat med 2.</p>',
          rättSvar=36.1, tolerans=0.2)

k.spara('--skriv' in sys.argv)
