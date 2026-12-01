"""C–A, blad 3: Ekvationer (9 uppgifter, nivå C–A)."""
from fractions import Fraction as F

from .hjalp import KQ, Alt, D, M, Num, P, S, U

B = ('ca', 'Blad 3 – Ekvationer')
LE, FE, EN = 'Lösa enkla ekvationer', 'Förstå ekvationer och lösningar', 'Ekvationer med nämnare'
C1, A1 = '0/1/0', '0/0/1'


def ekv(nr, omr, familj, niva, ekvation, tex, svar, steg, svartex, ledtrad, tn, t='Lös ekvationen.'):
    return U(B + (nr,), omr, familj, niva, C1 if niva == 'C' else A1, f'<p>{t}</p><p>\\[{tex}\\]</p>', Num(svar), steg,
             svartex, ledtrad, tn, kontroll=KQ(ekvation, svar))


UPPG = [
    U(B + (1,), 'linjara_ekvationer', LE, 'C', C1, r'<p>Lös ekvationen \(5x+3^2=4^3\).</p>', Num(11),
      [S(r'Räkna ut potenserna: \(3^2=9\) och \(4^3=64\)', M(r'5x+9=64')),
       S('Subtrahera 9 och dela med 5', M(r'5x=55'), M(r'x=11'))], r'\(x=11\)',
      r'Räkna ut \(3^2\) och \(4^3\) först. Sedan är det en vanlig ekvation.', 3, kontroll=KQ('5x+3^2=4^3', 11)),
    ekv(2, 'ekv_brak', EN, 'C', '(6x+4)/2=x+8', r'\frac{6x+4}{2}=x+8', 3,
        [S('Dela varje term i täljaren med 2', M(r'3x+2=x+8')),
         S(r'Subtrahera \(x\) och 2', M(r'2x=6')), S('Dela med 2', M(r'x=3'))], r'\(x=3\)',
        r'Båda termerna i täljaren är delbara med 2. Du kan också multiplicera båda leden med 2.', 3),
    U(B + (3,), 'ekv_brak', EN, 'C', '0/2/0', None, intro='<p>Lös ekvationerna.</p>',
      ledtrad='Multiplicera bort nämnaren. Har bråken samma nämnare kan du lägga ihop dem först.',
      delar=[
          D('a', r'\(\dfrac{x+2}{5}=6\)', Num(28),
            [S('Multiplicera båda leden med 5', M(r'x+2=30')), S('Subtrahera 2', M(r'x=28'))], r'\(x=28\)',
            r'Multiplicera båda leden med 5. Hela \(x+2\) blir kvar.', 3, poang=C1, kontroll=KQ('(x+2)/5=6', 28)),
          D('b', r'\(\dfrac{6}{x}+\dfrac{3}{x}=3\)', Num(3),
            [S(r'\(x\neq 0\). Samma nämnare: addera täljarna', M(r'\frac{9}{x}=3')),
             S(r'Multiplicera med \(x\) och dela med 3', M(r'9=3x'), M(r'x=3'))], r'\(x=3\)',
            'Bråken har samma nämnare. Lägg ihop dem först.', 3, poang=C1, kontroll=KQ('6/x+3/x=3', 3))]),
    ekv(4, 'ekv_brak', EN, 'C', '6/(3x)+1=5', r'\frac{6}{3x}+1=5', F(1, 2),
        [S('Förkorta bråket med 3', M(r'\frac{2}{x}+1=5')), S('Subtrahera 1', M(r'\frac{2}{x}=4')),
         S(r'Multiplicera med \(x\) och dela med 4 (\(x\neq 0\))', M(r'2=4x'), M(r'x=\frac{2}{4}=0{,}5'))],
        r'\(x=0{,}5\)', r'Förenkla \(\frac{6}{3x}\) först. Ta sedan bort 1 från båda leden.', 3),
    ekv(5, 'ekv_brak', EN, 'A', '8/(x+1)-3=1', r'\frac{8}{x+1}-3=1', 1,
        [S('Addera 3 till båda leden', M(r'\frac{8}{x+1}=4')),
         S(r'Multiplicera båda leden med \(x+1\) (\(x\neq -1\))', M(r'8=4(x+1)')),
         S('Dela med 4 och subtrahera 1', M(r'2=x+1'), M(r'x=1'))], r'\(x=1\)',
        r'Få bråket ensamt först. Multiplicera sedan med hela nämnaren \(x+1\).', 4),
    ekv(6, 'ekv_brak', EN, 'A', '0.6/(x-0.2)=3', r'\frac{0{,}6}{x-0{,}2}=3', F(2, 5),
        [S(r'Multiplicera båda leden med \(x-0{,}2\)', M(r'0{,}6=3(x-0{,}2)')),
         S('Multiplicera in 3', M(r'0{,}6=3x-0{,}6')), S('Addera 0,6 och dela med 3', M(r'1{,}2=3x'), M(r'x=0{,}4'))],
        r'\(x=0{,}4\)', r'Multiplicera med nämnaren \(x-0{,}2\) och behåll den som en parentes.', 4),
    ekv(7, 'ekv_brak', EN, 'A', '(2x+1)/3-(x+2)/4=1', r'\frac{2x+1}{3}-\frac{x+2}{4}=1', F(14, 5),
        [S('Multiplicera alla termer med den gemensamma nämnaren 12', M(r'4(2x+1)-3(x+2)=12')),
         S(r'Multiplicera in 4 och \(-3\)', M(r'8x+4-3x-6=12')),
         S(r'Samla termerna', M(r'5x-2=12')), S('Addera 2 och dela med 5', M(r'5x=14'), M(r'x=\frac{14}{5}=2{,}8'))],
        r'\(x=2{,}8\)', r'Multiplicera alla termer med 12. Glöm inte att \(-3\) ska multipliceras med båda termerna i \((x+2)\).',
        5, t='Lös ekvationen. Redovisa din lösning.'),
    U(B + (8,), 'linjara_ekvationer', FE, 'A', A1, '<p>En av ekvationerna nedan saknar lösning. Vilken?</p>',
      Alt([(r'\(x+3=7\)', False, r'Lösningen är \(x=4\).'),
           (r'\(x+1=0\)', False, r'Lösningen är \(x=-1\).'),
           (r'\(2+x=x-2\)', True, r'Subtrahera \(x\): \(2=-2\), vilket aldrig stämmer.'),
           (r'\(3=x\)', False, r'Lösningen är \(x=3\).'),
           (r'\(x-4=2x-8\)', False, r'Lösningen är \(x=4\).')]),
      [S(r'Subtrahera \(x\) från båda leden i \(2+x=x-2\)', M(r'2=-2'),
         P(r'Det stämmer aldrig, oavsett värdet på \(x\). Ekvationen saknar lösning.')),
       S('De andra ekvationerna har lösningar', M(r'x=4,\quad x=-1,\quad x=3,\quad x=4'))],
      r'\(2+x=x-2\)', r'Försök lösa varje ekvation. Vad händer när \(x\)-termerna tar ut varandra?', 4,
      formaga=('begrepp', 'resonemang')),
    U(B + (9,), 'linjara_ekvationer', FE, 'A', A1,
      r'<p>Vilket av talen är en lösning till ekvationen \(x^2-x-6=0\)?</p>',
      Alt([(r'\(-3\)', False, r'\((-3)^2-(-3)-6=9+3-6=6\neq 0\).'),
           (r'\(-1\)', False, r'\((-1)^2-(-1)-6=1+1-6=-4\neq 0\).'),
           (r'\(0\)', False, r'\(0-0-6=-6\neq 0\).'),
           (r'\(1\)', False, r'\(1-1-6=-6\neq 0\).'),
           (r'\(3\)', True, r'\(3^2-3-6=9-3-6=0\).')]),
      [S(r'Pröva \(x=3\) i vänster led', M(r'3^2-3-6=9-3-6=0')),
       S('Pröva de andra talen', M(r'x=-3:\ 6\qquad x=-1:\ -4'), M(r'x=0:\ -6\qquad x=1:\ -6'),
         P('Bara 3 ger värdet 0.'))],
      r'\(x=3\)', r'Sätt in varje tal i \(x^2-x-6\). Vilket ger 0?', 4, formaga=('begrepp',)),
]
