"""C–A, blad 4: Mönster, formler och problemlösning (8 uppgifter, nivå C–A).

Blad 4 uppgift 3 (två serviceavtal, 300 + 80x = 150 + 130x) är samma uppgift som grund ”Lösa problem med
ekvationer” 12 och läggs inte in en gång till.
"""
from fractions import Fraction as F

from .figurer import triangel_abc
from .hjalp import KQ, KV, D, Expr, Flera, M, Num, P, S, U

B = ('ca', 'Blad 4 – Mönster, formler och problemlösning')
C1, A1 = '0/1/0', '0/0/1'

UPPG = [
    U(B + (1,), 'monster_samband', 'Upptäcka och uttrycka generella samband', 'C', '0/3/0', None,
      formaga=('modellering', 'procedur'),
      intro='<p>Fyra isolerade rör med diametern 22 cm ligger på rad och bildar mönstret 22, 38, 54, … cm när de staplas '
            'ovanpå varandra (1 stapel, 2 staplade, …). Höjden ökar med 16 cm för varje nytt rör.</p>',
      ledtrad='Det första röret ger 22 cm och varje nytt rör ger 16 cm till.',
      delar=[
          D('a', 'Hur hög är en stapel med fem rör? <em>Endast svar krävs.</em>', Num(86, 'cm'),
            [S('Fortsätt mönstret med 16 cm per rör', M(r'22,\ 38,\ 54,\ 70,\ 86'))], '86 cm',
            'Lägg till 16 cm för varje nytt rör.', 3, poang=C1),
          D('b', r'Skriv en formel för stapelns höjd \(h\) cm med \(n\) rör.', Expr('h=16n+6'),
            [S(r'Det första röret ger 22 cm och de \(n-1\) andra ger 16 cm var', M(r'h=22+16(n-1)')),
             S(r'Multiplicera in 16 och räkna \(22-16=6\)', M(r'h=22+16n-16=16n+6')), S('Kontrollera med tre rör', M(r'16\cdot 3+6=54'))],
            r'\(h=16n+6\)', r'Hur många av de \(n\) rören ger 16 cm var?', 3, poang=C1),
          D('c', 'Rummet är 3 m högt. Hur många rör kan som mest staplas?', Num(18),
            [S('3 m = 300 cm. Höjden får vara högst 300 cm', M(r'16n+6\le 300')),
             S('Subtrahera 6 och dela med 16', M(r'n\le\frac{294}{16}=18{,}375')),
             S('Antalet rör är ett heltal', P(r'18 rör ger \(16\cdot 18+6=294\) cm, men 19 rör ger 310 cm.'))],
            '18 rör', 'Gör om 3 m till cm och använd formeln från b).', 3, poang=C1)]),
    U(B + (2,), 'monster_samband', 'Upptäcka och beskriva mönster', 'C', C1,
      r'<p>Talföljden \(5,\ 8,\ 13,\ 20,\ \_\_,\ 40\) följer ett mönster. Vilket tal är utelämnat?</p>', Num(29),
      [S('Titta på skillnaderna', M(r'8-5=3,\ \ 13-8=5,\ \ 20-13=7')),
       S('Skillnaderna ökar med 2: nästa är 9 och sedan 11', M(r'20+9=29\qquad 29+11=40'))], r'\(29\)',
      'Hur mycket ökar talen? Ser du ett mönster i ökningarna?', 3),
    U(B + (4,), 'formler', 'Beräkningar med formler', 'C', C1,
      '<p>En servicebil kör 12 km på 8 minuter. Beräkna medelfarten i km/h.</p>', Num(90, 'km/h'),
      [S('En timme är 60 minuter, alltså 7,5 gånger så lång tid som 8 minuter', M(r'\frac{60}{8}=7{,}5')),
       S('På en timme hinner bilen 7,5 gånger så långt', M(r'12\cdot 7{,}5=90'))], '90 km/h',
      'Hur långt kör bilen på en hel timme med samma fart?', 3),
    U(B + (5,), 'formler', 'Beräkningar med formler', 'C', '0/2/0', None,
      intro=r'<p>Celsius omvandlas exakt till Fahrenheit med \(F=1{,}8C+32\). En tumregel är \(F=2C+28\).</p>',
      ledtrad='Räkna ut \\(F\\) med båda formlerna. I b) ska formlerna ge samma \\(F\\).',
      delar=[
          D('a', 'Hur stort blir felet med tumregeln för 30 °C?', Num(2, '°F'),
            [S(r'Exakt formel med \(C=30\)', M(r'1{,}8\cdot 30+32=54+32=86')),
             S('Tumregeln', M(r'2\cdot 30+28=60+28=88')),
             S('Skillnaden', M(r'88-86=2'), P('Tumregeln ger 2 °F för mycket.'))], r'2 °F (tumregeln ger för mycket)',
            r'Sätt in \(C=30\) i båda formlerna och jämför.', 3, poang=C1),
          D('b', 'Vid vilken temperatur ger formlerna samma värde?', Num(20, '°C'),
            [S('Sätt formlerna lika med varandra', M(r'2C+28=1{,}8C+32')),
             S(r'Subtrahera \(1{,}8C\) och 28', M(r'0{,}2C=4')), S('Dela med 0,2', M(r'C=20'))], '20 °C',
            'Sätt de två uttrycken för \\(F\\) lika och lös ekvationen.', 3, poang=C1,
            kontroll=KQ('2C+28=1.8C+32', 20, 'C'))]),
    U(B + (6,), 'formler', 'Lösa ut ur formler', 'A', A1,
      r'<p>Arean av ett trapetsformat plåtstycke ges av \(A=\dfrac{(a+b)h}{2}\). Lös ut \(a\).</p>', Expr('2A/h-b'),
      [S('Multiplicera båda leden med 2', M(r'2A=(a+b)h')), S(r'Dela båda leden med \(h\)', M(r'\frac{2A}{h}=a+b')),
       S(r'Subtrahera \(b\)', M(r'a=\frac{2A}{h}-b'))], r'\(a=\dfrac{2A}{h}-b\)',
      r'Ta bort nämnaren 2 först, sedan faktorn \(h\) och till sist \(b\).', 4),
    U(B + (7,), 'ekv_problemlosning', 'Problemlösning i flera steg', 'A', '0/0/2',
      '<p>Till en kurs anmälde sig 18 personer. 12 betalade fullt pris, 3 fick 20 % rabatt och 3 betalade halvt pris. '
      'Tillsammans betalade de 15 900 kr. Hur mycket betalade var och en av dem som betalade halvt pris?</p>',
      Num(500, 'kr'),
      [S(r'Låt fullt pris vara \(x\) kr. 20 % rabatt ger \(0{,}8x\) och halvt pris \(0{,}5x\)',
         M(r'12x+3\cdot 0{,}8x+3\cdot 0{,}5x=15\,900')),
       S('Lägg ihop', M(r'12x+2{,}4x+1{,}5x=15{,}9x=15\,900')), S('Dela med 15,9', M(r'x=1000')),
       S('Halvt pris', M(r'0{,}5\cdot 1000=500'))], '500 kr',
      'Låt fullt pris vara \\(x\\) kr. Vad kostar det med 20 % rabatt och med halvt pris?', 4, raknare=True,
      formaga=('modellering', 'problemlösning'), kontroll=KQ('12x+3*0.8x+3*0.5x=15900', 1000)),
    U(B + (8,), 'ekv_problemlosning', 'Problemlösning i flera steg', 'A', '0/0/2',
      '<p>En plåt har formen av en triangel med vinklarna A, B och C. Vinkel B är 40 % mindre än vinkel A och vinkel C '
      'är 60 % större än vinkel A. Bestäm vinklarna.</p>{FIG}',
      Flera([Num(56.25), Num(33.75), Num(90)], ['Vinkel A (°)', 'Vinkel B (°)', 'Vinkel C (°)']),
      [S(r'Låt vinkel A vara \(x\). 40 % mindre ger \(0{,}6x\) och 60 % större ger \(1{,}6x\)',
         M(r'x+0{,}6x+1{,}6x=180')),
       S('Lägg ihop och dela med 3,2', M(r'3{,}2x=180'), M(r'x=56{,}25')),
       S('Räkna ut B och C', M(r'B=0{,}6\cdot 56{,}25=33{,}75'), M(r'C=1{,}6\cdot 56{,}25=90'))],
      'A = 56,25°, B = 33,75° och C = 90°',
      'Skriv B och C med förändringsfaktorer gånger A. Vinkelsumman är 180°.', 4, raknare=True,
      formaga=('modellering', 'problemlösning'), fig=triangel_abc(56.25, 33.75, 200),
      kontroll=KQ('x+0.6x+1.6x=180', F(225, 4))),
    U(B + (9,), 'formler', 'Beräkningar med formler', 'A', A1,
      r'<p>Antalet handskakningar när \(n\) personer hälsar på varandra är \(H=\dfrac{n(n-1)}{2}\). Hur många personer '
      r'hälsar om det blir 66 handskakningar?</p>', Num(12, 'personer'),
      [S(r'Sätt \(H=66\) och multiplicera med 2', M(r'\frac{n(n-1)}{2}=66\ \Rightarrow\ n(n-1)=132')),
       S('Sök två heltal som följer på varandra och har produkten 132', M(r'12\cdot 11=132'), P(r'Alltså är \(n=12\).')),
       S('Kontrollera att 12 personer ger 66 handskakningar', M(r'\frac{12\cdot 11}{2}=66'))], '12 personer',
      r'Multiplicera med 2. Vilka två tal som följer på varandra har produkten 132?', 4,
      formaga=('problemlösning',), kontroll=KV('n(n-1)/2', {'n': 12}, 66)),
]
