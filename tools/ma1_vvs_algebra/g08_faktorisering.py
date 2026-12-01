"""Grund, blad 8: Faktorisering – bryta ut faktor och förkorta bråk (12 uppgifter)."""
from .figurer import rektangel
from .hjalp import KE, D, Fakt, M, Num, P, Poly, S, U

B = ('g', 'Faktorisering')
BU, PV, RP = ('Bryt ut största gemensamma faktor', 'Faktorisera uttryck med potenser och flera variabler',
              'Faktorisering i resonemang och problem')
BI = 'Bråk i uttryck'


def fakt(nr, familj, uttr, tex, svar, svartex, steg, ledtrad, tn=1, t='Faktorisera \\({}\\).'):
    return U(B + (nr,), 'faktorisering', familj, 'E', '1/0/0', f'<p>{t.format(tex)}</p>', Fakt(svar), steg,
             f'\\({svartex}\\)', ledtrad, tn, kontroll=KE(uttr, svar))


def brak(et, uttr, tex, svar, steg, ledtrad, tn=2):
    return D(et, f'\\(\\dfrac{{{tex[0]}}}{{{tex[1]}}}\\)', Poly(svar), steg, f'\\({svar}\\)', ledtrad, tn,
             kontroll=KE(uttr, svar))


UPPG = [
    fakt(1, BU, '2x+6', r'2x+6', '2(x+3)', r'2(x+3)',
         [S(r'Både \(2x\) och 6 är delbara med 2', M(r'2x=2\cdot x\qquad 6=2\cdot 3')),
          S('Bryt ut 2', M(r'2x+6=2(x+3)'))], 'Vilket tal går att dela både 2 och 6 med?',
         t='Faktorisera uttrycket \\({}\\) genom att bryta ut en faktor.'),
    fakt(2, PV, '10y+y^2', r'10y+y^2', 'y(y+10)', r'y(10+y)',
         [S(r'Båda termerna innehåller \(y\)', M(r'10y=y\cdot 10\qquad y^2=y\cdot y')),
          S(r'Bryt ut \(y\)', M(r'10y+y^2=y(10+y)'))], r'Vilken bokstav finns i båda termerna?'),
    fakt(3, PV, '3a^2-a', r'3a^2-a', 'a(3a-1)', r'a(3a-1)',
         [S(r'\(3a^2=3a\cdot a\) och \(a=1\cdot a\)', P(r'Faktorn \(a\) finns i båda termerna.')),
          S(r'Bryt ut \(a\); kvar blir \(3a\) och \(1\)', M(r'3a^2-a=a(3a-1)'))],
         r'Vad blir kvar av termen \(a\) när du bryter ut \(a\)?', 2),
    U(B + (4,), 'faktorisering', BU, 'E', '2/0/0', None, intro='<p>Bryt ut största möjliga faktor.</p>',
      ledtrad='Leta efter det största tal som delar båda koefficienterna.',
      delar=[
          D('a', r'\(6x+9\)', Fakt('3(2x+3)'),
            [S('Största gemensamma faktor till 6 och 9 är 3', M(r'6x=3\cdot 2x\qquad 9=3\cdot 3')),
             S('Bryt ut 3', M(r'6x+9=3(2x+3)'))], r'\(3(2x+3)\)', 'Vilket är det största tal som delar både 6 och 9?', 1,
            kontroll=KE('6x+9', '3(2x+3)')),
          D('b', r'\(12a-8\)', Fakt('4(3a-2)'),
            [S('Största gemensamma faktor till 12 och 8 är 4', M(r'12a=4\cdot 3a\qquad 8=4\cdot 2')),
             S('Bryt ut 4', M(r'12a-8=4(3a-2)'))], r'\(4(3a-2)\)',
            'Både 2 och 4 delar 12 och 8. Vilken är störst?', 2, kontroll=KE('12a-8', '4(3a-2)'))]),
    U(B + (5,), 'faktorisering', RP, 'E', '3/0/0', None, intro='<p>Vilket uttryck ska stå i rutan?</p>',
      ledtrad='Multiplicera ut högerledet i tanken och jämför med vänsterledet.',
      delar=[
          D('a', r'\(6x+12=6(\square)\)', Poly('x+2'),
            [S('Dela varje term med 6', M(r'6x:6=x\qquad 12:6=2')),
             S('Kontrollera genom att multiplicera in 6', M(r'6(x+2)=6x+12'))], r'\(x+2\)', 'Vad ska 6 multipliceras med för att bli \\(6x\\) och 12?', 1,
            kontroll=KE('6x+12', '6(x+2)')),
          D('b', r'\(5a+\square=5(a+4)\)', Num(20),
            [S('Multiplicera in 5 i högerledet', M(r'5(a+4)=5a+20')),
             S('Jämför med vänsterledet', P('Rutan ska vara 20.'))], r'\(20\)', 'Vad blir \\(5\\cdot 4\\)?', 1),
          D('c', r'\(9x^2-3x=3x(\square)\)', Poly('3x-1'),
            [S(r'Dela varje term med \(3x\)', M(r'9x^2:3x=3x\qquad 3x:3x=1')),
             S(r'Kontrollera genom att multiplicera in \(3x\)', M(r'3x(3x-1)=9x^2-3x'))], r'\(3x-1\)',
            r'Vad ska \(3x\) multipliceras med för att bli \(9x^2\)? Och för att bli \(3x\)?', 2,
            kontroll=KE('9x^2-3x', '3x(3x-1)'))]),
    U(B + (6,), 'ekv_brak', BI, 'E', '1/0/0', r'<p>Förenkla genom att bryta ut i täljaren och förkorta.</p>'
      r'<p>\[\frac{15a+3}{3}\]</p>', Poly('5a+1'),
      [S('Bryt ut 3 i täljaren', M(r'\frac{15a+3}{3}=\frac{3(5a+1)}{3}')),
       S('Förkorta med 3', M(r'5a+1'))], r'\(5a+1\)',
      'Vilken faktor finns i både \\(15a\\) och 3? Den går att förkorta bort.', 2, kontroll=KE('(15a+3)/3', '5a+1')),
    U(B + (7,), 'ekv_brak', BI, 'E', '1/0/0', r'<p>Förenkla uttrycket.</p><p>\[\frac{10a-20}{5}\]</p>', Poly('2a-4'),
      [S('Bryt ut 5 i täljaren', M(r'\frac{10a-20}{5}=\frac{5(2a-4)}{5}')),
       S('Förkorta med 5', M(r'2a-4'))], r'\(2a-4\)', 'Både \\(10a\\) och 20 är delbara med 5.', 2,
      kontroll=KE('(10a-20)/5', '2a-4')),
    U(B + (8,), 'ekv_brak', BI, 'E', '2/0/0', None, intro='<p>Förenkla uttrycken.</p>',
      ledtrad='Bryt ut nämnaren ur täljaren och förkorta.',
      delar=[
          brak('a', '(8x+4)/4', ('8x+4', '4'), '2x+1',
               [S('Bryt ut 4 i täljaren', M(r'\frac{4(2x+1)}{4}')), S('Förkorta med 4', M(r'2x+1'))],
               'Båda termerna i täljaren är delbara med 4.'),
          brak('b', '(6y-9)/3', ('6y-9', '3'), '2y-3',
               [S('Bryt ut 3 i täljaren', M(r'\frac{3(2y-3)}{3}')), S('Förkorta med 3', M(r'2y-3'))],
               'Båda termerna i täljaren är delbara med 3.')]),
    fakt(9, PV, '3x^2*y-9x*y', r'3x^2y-9xy', '3xy(x-3)', r'3xy(x-3)',
         [S(r'Gemensamma faktorer: talet 3, ett \(x\) och ett \(y\)', M(r'3x^2y=3xy\cdot x\qquad 9xy=3xy\cdot 3')),
          S(r'Bryt ut \(3xy\)', M(r'3x^2y-9xy=3xy(x-3)'))],
         'Leta efter det största tal och de variabler som finns i båda termerna.', 2,
         t='Faktorisera \\({}\\) så långt som möjligt.'),
    U(B + (10,), 'ekv_brak', BI, 'E', '2/0/0', None, intro=r'<p>Nämnaren innehåller \(x\). Förenkla.</p>',
      ledtrad=r'Bryt ut nämnaren ur täljaren och förkorta. \(x\) kan inte vara 0.',
      delar=[
          brak('a', '(3x+6x^2)/(3x)', ('3x+6x^2', '3x'), '1+2x',
               [S(r'Bryt ut \(3x\) i täljaren', M(r'\frac{3x(1+2x)}{3x}')),
                S(r'Förkorta med \(3x\) (\(x\neq 0\))', M(r'1+2x'))],
               r'Vad blir kvar av \(3x\) om du bryter ut \(3x\)?'),
          brak('b', '(4x^2+8x)/(2x)', ('4x^2+8x', '2x'), '2x+4',
               [S(r'Bryt ut \(2x\) i täljaren', M(r'\frac{2x(2x+4)}{2x}')),
                S(r'Förkorta med \(2x\) (\(x\neq 0\))', M(r'2x+4'))],
               r'Vad ska \(2x\) multipliceras med för att bli \(4x^2\) respektive \(8x\)?')]),
    U(B + (11,), 'ekv_brak', BI, 'E', '1/0/0', r'<p>Fyll i rutan så att likheten stämmer.</p>'
      r'<p>\[\frac{5x+\square}{5}=x+3\]</p>', Num(15),
      [S('Täljaren ska vara 5 gånger högerledet', M(r'5(x+3)=5x+15')),
       S('Jämför med täljaren', P('Rutan ska vara 15.'))], r'\(15\)',
      'Multiplicera båda leden med 5. Vad blir \\(5(x+3)\\)?', 2),
    U(B + (12,), 'faktorisering', RP, 'E', '1/0/0',
      r'<p>Arean av en rektangulär ventilationsplåt är \((6x+18)\) cm² och bredden är 6 cm. Faktorisera arean och '
      r'ange plåtens längd.</p>{FIG}', Poly('x+3', 'cm'),
      [S('Area = längd · bredd. Bryt ut bredden 6 ur arean', M(r'6x+18=6(x+3)')),
       S('Det som står kvar i parentesen är längden', P(r'Längden är \((x+3)\) cm.'))], r'\((x+3)\) cm',
      'Arean är längd gånger bredd. Bryt ut 6 ur uttrycket för arean.', 2, formaga=('procedur', 'begrepp'),
      fig=rektangel('6 cm', 'längd ?', 'En rektangulär ventilationsplåt med bredden 6 cm. Längden är okänd.'),
      kontroll=KE('6x+18', '6(x+3)')),
]
