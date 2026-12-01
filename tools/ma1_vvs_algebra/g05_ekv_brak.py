"""Grund, blad 5: Ekvationer med bråk (10 uppgifter)."""
from .hjalp import KQ, D, M, Num, P, S, U

B = ('g', 'Ekvationer med bråk')
EN, SL = 'Ekvationer med nämnare', 'Ställa upp och lösa ekvationer'


def ekv(nr, ekvation, tex, svar, steg, ledtrad, tn=2):
    return U(B + (nr,), 'ekv_brak', EN, 'E', '1/0/0', f'<p>Lös ekvationen.</p><p>\\[{tex}\\]</p>', Num(svar), steg,
             f'\\(x={svar}\\)', ledtrad, tn, kontroll=KQ(ekvation, svar))


UPPG = [
    ekv(1, 'x/5+2=6', r'\frac{x}{5}+2=6', 20,
        [S('Subtrahera 2 från båda leden', M(r'\frac{x}{5}=4')), S('Multiplicera båda leden med 5', M(r'x=20'))],
        r'Ta bort 2 först. Om en femtedel av \(x\) är 4, hur stort är då \(x\)?', 1),
    U(B + (2,), 'ekv_brak', EN, 'E', '2/0/0', None, intro='<p>Lös ekvationerna.</p>',
      ledtrad=r'Samla \(x\)-termerna i det ena ledet. Bråk med samma nämnare dras ifrån varandra i täljaren.',
      delar=[
          D('a', r'\(\dfrac{x}{3}+4=\dfrac{2x}{3}\)', Num(12),
            [S(r'Subtrahera \(\frac{x}{3}\) från båda leden', M(r'4=\frac{2x}{3}-\frac{x}{3}')),
             S(r'Samma nämnare: \(\frac{2x}{3}-\frac{x}{3}=\frac{x}{3}\)', M(r'4=\frac{x}{3}')),
             S('Multiplicera båda leden med 3', M(r'x=12'))], r'\(x=12\)',
            r'Dra bort \(\frac{x}{3}\) från båda leden. Hur mycket är \(\frac{2x}{3}-\frac{x}{3}\)?', 2,
            kontroll=KQ('x/3+4=2x/3', 12)),
          D('b', r'\(-3x=-4x+2\)', Num(2),
            [S(r'Addera \(4x\) till båda leden', M(r'-3x+4x=2'), M(r'x=2'))], r'\(x=2\)',
            r'Lägg till \(4x\) i båda leden så att \(x\)-termen bara finns till vänster.', 1,
            kontroll=KQ('-3x=-4x+2', 2))]),
    U(B + (3,), 'ekv_brak', EN, 'E', '1/0/0',
      r'<p>Måns har fått ekvationen \(\dfrac{18}{x}=6\) av sin lärare. Han tittar några sekunder på den och säger: '
      r'”Svaret är 3, det ser man ju.”</p><p>Läraren ber nu Måns att visa steg för steg med balansmetoden hur man '
      r'räknar fram lösningen. Hur ska han göra då?</p>', Num(3),
      [S(r'\(x\) står i nämnaren och kan därför inte vara 0',
         P(r'Då går det att multiplicera båda leden med \(x\).')),
       S(r'Multiplicera båda leden med \(x\)', M(r'\frac{18}{x}\cdot x=6\cdot x'), M(r'18=6x')),
       S('Dela båda leden med 6', M(r'x=3')), S('Kontrollera i den ursprungliga ekvationen', M(r'\frac{18}{3}=6'))],
      r'Multiplicera båda leden med \(x\) och dela sedan med 6. Då blir \(x=3\).',
      r'Hur får man bort \(x\) ur nämnaren? Gör samma sak med båda leden.', 2, formaga=('procedur', 'resonemang'),
      kg=r'Lös ekvationen med balansmetoden och skriv värdet på \(x\).', kontroll=KQ('18/x=6', 3)),
    ekv(4, '2x/5=8', r'\frac{2x}{5}=8', 20,
        [S('Multiplicera båda leden med 5', M(r'2x=40')), S('Dela båda leden med 2', M(r'x=20'))],
        'Multiplicera först bort nämnaren 5.', 1),
    ekv(5, '(x+3)/2=7', r'\frac{x+3}{2}=7', 11,
        [S(r'Multiplicera båda leden med 2; hela täljaren \(x+3\) blir kvar', M(r'x+3=14')),
         S('Subtrahera 3', M(r'x=11'))],
        r'Multiplicera båda leden med 2. Kom ihåg att hela \(x+3\) står i täljaren.'),
    ekv(6, '3-x/2=1', r'3-\frac{x}{2}=1', 4,
        [S('Subtrahera 3 från båda leden', M(r'-\frac{x}{2}=-2')),
         S(r'Multiplicera båda leden med \(-2\)', M(r'x=4'))],
        r'Ta bort 3 från båda leden. Tänk på minustecknet framför \(\frac{x}{2}\).'),
    U(B + (7,), 'ekv_problemlosning', SL, 'E', '1/0/0',
      r'<p>En fjärdedel av ett rörs längd plus 15 cm är 40 cm. Låt \(x\) vara rörets längd i cm. Ställ upp en '
      r'ekvation och lös den.</p>', Num(100, 'cm'),
      [S(r'En fjärdedel av längden \(x\) plus 15 cm är 40 cm', M(r'\frac{x}{4}+15=40')),
       S('Subtrahera 15 från båda leden', M(r'\frac{x}{4}=25')), S('Multiplicera båda leden med 4', M(r'x=100'))],
      'Röret är 100 cm långt.', r'Hur skriver man en fjärdedel av \(x\)? Lägg sedan till 15.', 2,
      formaga=('modellering', 'procedur'), kontroll=KQ('x/4+15=40', 100)),
    U(B + (8,), 'ekv_problemlosning', SL, 'E', '1/0/0',
      '<p>En tank fylls med vatten. På förmiddagen fylls hälften av tanken och på eftermiddagen en fjärdedel. '
      'Tillsammans är det 60 liter. Hur stor är tanken?</p>', Num(80, 'liter'),
      [S(r'Låt tanken rymma \(x\) liter. Hälften plus en fjärdedel är 60 liter', M(r'\frac{x}{2}+\frac{x}{4}=60')),
       S(r'Skriv med gemensam nämnare 4: \(\frac{x}{2}=\frac{2x}{4}\)', M(r'\frac{2x}{4}+\frac{x}{4}=\frac{3x}{4}=60')),
       S('Multiplicera med 4 och dela med 3', M(r'3x=240'), M(r'x=80'))], 'Tanken rymmer 80 liter.',
      'Låt tankens volym vara \\(x\\) liter. Hur stor del av tanken har fyllts sammanlagt?', 2,
      formaga=('modellering', 'procedur'), kontroll=KQ('x/2+x/4=60', 80)),
    ekv(9, '3x/4-2=7', r'\frac{3x}{4}-2=7', 12,
        [S('Addera 2 till båda leden', M(r'\frac{3x}{4}=9')), S('Multiplicera med 4', M(r'3x=36')),
         S('Dela med 3', M(r'x=12'))], 'Lägg till 2 först. Multiplicera sedan bort nämnaren 4.'),
    ekv(10, 'x/2=x/3+1', r'\frac{x}{2}=\frac{x}{3}+1', 6,
        [S(r'Subtrahera \(\frac{x}{3}\) från båda leden', M(r'\frac{x}{2}-\frac{x}{3}=1')),
         S('Gemensam nämnare 6', M(r'\frac{3x}{6}-\frac{2x}{6}=\frac{x}{6}=1')),
         S('Multiplicera båda leden med 6', M(r'x=6'))],
        r'Samla \(x\)-termerna i vänster led. Vilken gemensam nämnare har 2 och 3?'),
]
