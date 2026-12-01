"""Grund, blad 10: Mönster och talföljder (5 uppgifter)."""
from .figurer import rorstall, upphangning
from .hjalp import KQ, KV, Alt, D, Expr, Flera, M, Num, P, S, U

B = ('g', 'Mönster och talföljder')
BM, FB, GS = 'Upptäcka och beskriva mönster', 'Figurmönster i bilder', 'Upptäcka och uttrycka generella samband'
MS = 'monster_samband'

UPPG = [
    U(B + (1,), MS, BM, 'E', '1/0/0',
      r'<p>Undersök mönstret och ange det tal som är utelämnat.</p><p>\(4\quad 7\quad 12\quad 19\quad \_\_\quad 39\)</p>',
      Num(28), [S('Titta på skillnaderna mellan talen', M(r'7-4=3,\ \ 12-7=5,\ \ 19-12=7')),
                S('Skillnaderna ökar med 2 varje gång: nästa är 9 och sedan 11', M(r'19+9=28\qquad 28+11=39'))],
      r'\(28\)', 'Hur mycket ökar talen från ett tal till nästa? Ser du ett mönster i ökningarna?', 2),
    U(B + (2,), MS, FB, 'E', '3/0/0', None, fig=rorstall(), formaga=('begrepp', 'resonemang'),
      intro='<p>I ett rörställ ligger rören i rader. Figurerna visar hur antalet rör ökar. Figur 1 har 1 rad med 4 rör, '
            'figur 2 har 2 rader med 5 rör och figur 3 har 3 rader med 6 rör.</p>',
      ledtrad=r'Figur \(n\) har \(n\) rader. Hur många rör finns i varje rad?',
      delar=[
          D('a', 'Hur många rör finns det i figur 5? <em>Endast svar krävs.</em>', Num(40),
            [S(r'Figur \(n\) har \(n\) rader med \(n+3\) rör, alltså \(n(n+3)\) rör', M(r'5\cdot(5+3)=5\cdot 8=40'))],
            '40 rör', 'Figur 5 har 5 rader. Hur många rör har varje rad?', 1, kontroll=KV('n(n+3)', {'n': 5}, 40)),
          D('b', 'I figur 12 finns det 180 rör. Hur många rör finns det i figur 13? Motivera ditt svar.', Num(208),
            [S('Kontrollera regeln för figur 12', M(r'12\cdot 15=180')),
             S('Figur 13 har 13 rader med 16 rör', M(r'13\cdot 16=208'))], '208 rör',
            'Figur 13 har en rad till, och varje rad har ett rör till.', 2, kgfraga='I figur 12 finns det 180 rör. '
            'Hur många rör finns det i figur 13?'),
          D('c', 'Finns det någon figur i mönstret som består av exakt 300 rör? Motivera ditt svar.',
            Alt([('Nej. Figur 15 har 270 rör och figur 16 har 304 rör, så 300 hoppas över.', True,
                  r'\(15\cdot 18=270\) och \(16\cdot 19=304\). Ingen figur ligger mellan.'),
                 ('Ja, figur 15 har 300 rör.', False, r'Figur 15 har \(15\cdot 18=270\) rör.'),
                 ('Ja, antalet rör ökar hela tiden och måste någon gång bli 300.', False,
                  'Antalet ökar i hopp, och hoppen kan gå förbi 300.'),
                 ('Nej, eftersom 300 inte är delbart med 4.', False,
                  r'Antalet är \(n(n+3)\), och det behöver inte vara delbart med 4 (figur 2 har 10 rör).')]),
            [S('Pröva figurerna nära 300', M(r'15\cdot 18=270\qquad 16\cdot 19=304')),
             S('Antalet ökar för varje figur och hoppar från 270 till 304',
               P('Därför finns ingen figur med exakt 300 rör.'))],
            'Nej. Figur 15 har 270 rör och figur 16 har 304 rör.', r'Räkna ut \(n(n+3)\) för några \(n\) nära 15.', 2,
            kgfraga='Finns det någon figur i mönstret som består av exakt 300 rör?')]),
    U(B + (3,), MS, FB, 'E', '3/0/0', None, fig=upphangning(), formaga=('begrepp', 'procedur'),
      intro='<p>Rörledningar hängs upp med upphängningar. Vid 1 rörlängd behövs 3 upphängningar, vid 2 rörlängder '
            '5 stycken och vid 3 rörlängder 7 stycken.</p>',
      ledtrad='Varje ny rörlängd ger 2 nya upphängningar. Hur många finns det från början?',
      delar=[
          D('a', 'Hur många upphängningar behövs för 6 rörlängder? <em>Endast svar krävs.</em>', Num(13),
            [S('Antalet ökar med 2 för varje rörlängd: 3, 5, 7, …', M(r'2\cdot 6+1=13'))], '13 upphängningar',
            'Fortsätt räkna: 3, 5, 7, … eller använd regeln.', 1, kontroll=KV('2n+1', {'n': 6}, 13)),
          D('b', 'Hur många rörlängder kan hängas upp med 37 upphängningar?', Num(18),
            [S(r'Sätt \(2n+1=37\)', M(r'2n+1=37')), S('Subtrahera 1 och dela med 2', M(r'2n=36'), M(r'n=18'))],
            '18 rörlängder', 'Använd regeln för antalet upphängningar och lös en ekvation.', 2,
            kontroll=KQ('2n+1=37', 18, 'n')),
          D('c', r'Ange ett samband mellan antalet upphängningar \(U\) och antalet rörlängder \(n\). '
                 r'<em>Endast svar krävs.</em>', Expr('U=2n+1'),
            [S('Två upphängningar per rörlängd och en extra i ena änden', M(r'U=2n+1')),
             S('Kontrollera med figuren', M(r'n=3:\ 2\cdot 3+1=7'))], r'\(U=2n+1\)',
            'Hur många upphängningar tillkommer för varje rörlängd? Hur många blir över?', 2)]),
    U(B + (4,), MS, GS, 'E', '3/0/0', None, intro=r'<p>Talföljden \(7,\ 11,\ 15,\ 19,\ \ldots\) fortsätter på samma sätt.</p>',
      ledtrad='Talen ökar med 4 varje gång.',
      delar=[
          D('a', 'Ange de tre följande talen. <em>Endast svar krävs.</em>',
            Flera([Num(23), Num(27), Num(31)], ['Femte talet', 'Sjätte talet', 'Sjunde talet']),
            [S('Talen ökar med 4 varje gång', M(r'19+4=23'), M(r'23+4=27'), M(r'27+4=31'))], '23, 27 och 31',
            'Hur mycket ökar talen från ett tal till nästa?', 1),
          D('b', r'Ange en formel för tal nummer \(n\) i följden. <em>Endast svar krävs.</em>', Expr('4n+3'),
            [S(r'Ökningen 4 per steg ger \(4n\). Tal nummer 1 är \(7=4\cdot 1+3\)', M(r'4n+3')),
             S('Kontrollera med tal nummer 2', M(r'4\cdot 2+3=11'))], r'\(4n+3\)',
            r'Jämför talen med 4-gångertabellen: 4, 8, 12, … Vad ska läggas till?', 2),
          D('c', 'Vilket nummer har talet 63 i följden?', Num(15),
            [S(r'Sätt \(4n+3=63\)', M(r'4n+3=63')), S('Subtrahera 3 och dela med 4', M(r'4n=60'), M(r'n=15'))],
            'Tal nummer 15', 'Använd formeln från b) och lös en ekvation.', 2, kontroll=KQ('4n+3=63', 15, 'n'))]),
    U(B + (5,), MS, GS, 'E', '3/0/0', None, intro=r'<p>Tal nummer \(n\) i en talföljd ges av formeln \(3n-1\).</p>',
      ledtrad=r'Sätt in \(n\) i formeln, eller sätt formeln lika med talet och lös ut \(n\).',
      delar=[
          D('a', 'Bestäm tal nummer 10. <em>Endast svar krävs.</em>', Num(29),
            [S(r'Sätt in \(n=10\)', M(r'3\cdot 10-1=29'))], r'\(29\)', r'Byt ut \(n\) mot 10.', 1,
            kontroll=KV('3n-1', {'n': 10}, 29)),
          D('b', 'Vilket nummer har talet 62?', Num(21),
            [S(r'Sätt \(3n-1=62\)', M(r'3n=63')), S('Dela med 3', M(r'n=21'))], 'Nummer 21',
            r'Sätt \(3n-1=62\) och lös ekvationen.', 2, kontroll=KQ('3n-1=62', 21, 'n')),
          D('c', 'Är 100 ett tal i talföljden? Motivera ditt svar.',
            Alt([(r'Nej, \(3n-1=100\) ger \(n=\frac{101}{3}\), som inte är ett heltal.', True,
                  'Numret i följden måste vara ett positivt heltal.'),
                 ('Ja, tal nummer 33 är 100.', False, r'\(3\cdot 33-1=98\).'),
                 ('Ja, tal nummer 34 är 100.', False, r'\(3\cdot 34-1=101\).'),
                 ('Nej, eftersom 100 är ett jämnt tal.', False, r'Följden innehåller jämna tal, till exempel \(3\cdot 3-1=8\).')]),
            [S(r'Sätt \(3n-1=100\)', M(r'3n=101\ \Rightarrow\ n=\frac{101}{3}\approx 33{,}7')),
             S('Numret måste vara ett heltal', P(r'Tal nummer 33 är 98 och tal nummer 34 är 101. 100 finns inte i följden.'))],
            r'Nej, \(n=\frac{101}{3}\) är inte ett heltal.', r'Lös \(3n-1=100\). Blir \(n\) ett heltal?', 2,
            kgfraga='Är 100 ett tal i talföljden?')]),
]
