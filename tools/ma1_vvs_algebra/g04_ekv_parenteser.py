"""Grund, blad 4: Ekvationer med parenteser (11 uppgifter)."""
from .figurer import rektangel
from .hjalp import KQ, KV, D, Flera, M, Num, P, S, U

B = ('g', 'Ekvationer med parenteser')
EP, MP, SU = 'Ekvationer med parenteser', 'Minustecken framför parentes', 'Ställa upp ekvationer med parenteser'


def ekv(nr, familj, ekvation, tex, svar, steg, ledtrad, tn=2, t_extra=''):
    return U(B + (nr,), 'ekv_parenteser', familj, 'E', '1/0/0', f'<p>Lös ekvationen \\({tex}\\).{t_extra}</p>',
             Num(svar), steg, f'\\(x={svar}\\)'.replace('-', '-'), ledtrad, tn, kontroll=KQ(ekvation, svar))


UPPG = [
    ekv(1, EP, '3(2x-8)=0', r'3(2x-8)=0', 4,
        [S(r'Multiplicera in 3: \(3\cdot 2x=6x\) och \(3\cdot(-8)=-24\)', M(r'6x-24=0')),
         S('Addera 24 till båda leden', M(r'6x=24')), S('Dela med 6', M(r'x=4'))],
        'Multiplicera in trean, eller tänk: vad måste parentesen vara för att produkten ska bli 0?', 1),
    ekv(2, EP, '4(x+1)=60', r'4(x+1)=60', 14,
        [S('Dela båda leden med 4, så försvinner fyran framför parentesen', M(r'x+1=15')),
         S('Subtrahera 1', M(r'x=14')),
         S('Alternativ: multiplicera in 4 först', M(r'4x+4=60\ \Rightarrow\ 4x=56\ \Rightarrow\ x=14'))],
        'Du kan dela båda leden med 4 direkt, eller multiplicera in fyran först.', 1),
    ekv(3, EP, '5(x-3)=40', r'5(x-3)=40', 11,
        [S('Dela båda leden med 5', M(r'x-3=8')), S('Addera 3', M(r'x=11'))],
        'Vad blir kvar om du delar båda leden med 5?', 1),
    ekv(4, EP, '6(x-4)=54', r'6(x-4)=54', 13,
        [S('Dela båda leden med 6', M(r'x-4=9')), S('Addera 4', M(r'x=13'))],
        r'54 är delbart med 6. Vad blir parentesen \((x-4)\) lika med?', 1),
    U(B + (5,), 'ekv_parenteser', MP, 'E', '2/0/0', None,
      intro=r'<p>Utgå från uttrycket \(3(x+2)-2(2x-3)\).</p>',
      ledtrad='Förenkla uttrycket först. Tänk på att \\(-2\\) ska multipliceras med båda termerna i den andra parentesen.',
      delar=[
          D('a', r'Beräkna uttryckets värde om \(x=2\).', Num(10),
            [S(r'Sätt in \(x=2\) i båda parenteserna', M(r'3(2+2)-2(2\cdot 2-3)')),
             S('Räkna parenteserna först', M(r'3\cdot 4-2\cdot 1=12-2=10'))], r'\(10\)',
            r'Byt ut varje \(x\) mot 2 och räkna parenteserna först.', 1,
            kontroll=KV('3(x+2)-2(2x-3)', {'x': 2}, 10)),
          D('b', r'Bestäm \(x\) så att uttryckets värde blir 15. Redovisa din lösning.', Num(-3),
            [S(r'Förenkla uttrycket: multiplicera in 3 och \(-2\); \(-2\cdot(-3)=+6\)', M(r'3x+6-4x+6=-x+12')),
             S('Sätt uttrycket lika med 15', M(r'-x+12=15')),
             S(r'Subtrahera 12; \(-x=3\) ger \(x=-3\)', M(r'-x=3'), M(r'x=-3'))], r'\(x=-3\)',
            r'Förenkla uttrycket och sätt det lika med 15. Vad blir \(-2\cdot(-3)\)?', 2,
            kontroll=KQ('3(x+2)-2(2x-3)=15', -3))]),
    ekv(6, EP, '2(x+5)=x+14', r'2(x+5)=x+14', 4,
        [S('Multiplicera in 2', M(r'2x+10=x+14')), S(r'Subtrahera \(x\) och 10 från båda leden', M(r'x=4'))],
        r'Multiplicera in tvåan. Samla sedan \(x\)-termerna i vänster led.'),
    ekv(7, EP, '3(x-2)=2(x+1)', r'3(x-2)=2(x+1)', 8,
        [S('Multiplicera in i båda leden', M(r'3x-6=2x+2')), S(r'Subtrahera \(2x\) och addera 6', M(r'x=8'))],
        'Multiplicera in både trean och tvåan innan du flyttar termer.'),
    U(B + (8,), 'ekv_parenteser', SU, 'E', '2/0/0',
      r'<p>En rektangulär plåt är \(x\) cm bred och \((x+12)\) cm lång. Omkretsen är 96 cm. Ställ upp en ekvation '
      r'med parentes och bestäm plåtens mått.</p>{FIG}',
      Flera([Num(18), Num(30)], ['Bredd (cm)', 'Längd (cm)']),
      [S('Omkretsen är två gånger summan av bredden och längden', M(r'2(x+x+12)=96')),
       S('Dela båda leden med 2', M(r'2x+12=48')), S('Subtrahera 12 och dela med 2', M(r'2x=36'), M(r'x=18')),
       S(r'Längden är \(x+12\)', M(r'18+12=30'), P(r'Kontroll: \(2\cdot(18+30)=96\).'))],
      'Bredden är 18 cm och längden 30 cm.',
      r'Omkretsen är bredd + längd + bredd + längd. Skriv det som 2 gånger en parentes.', 2,
      formaga=('modellering', 'procedur'), fig=rektangel('<tspan font-style="italic">x</tspan>',
                                                         '<tspan font-style="italic">x</tspan> + 12',
                                                         'En rektangulär plåt med bredden x centimeter och längden x plus 12 centimeter.'),
      kontroll=KQ('2(x+x+12)=96', 18)),
    ekv(9, MP, '5(2x-1)-3(x+4)=11', r'5(2x-1)-3(x+4)=11', 4,
        [S(r'Multiplicera in 5 och \(-3\)', M(r'10x-5-3x-12=11')),
         S(r'Samla: \(10x-3x=7x\) och \(-5-12=-17\)', M(r'7x-17=11')),
         S('Addera 17 och dela med 7', M(r'7x=28'), M(r'x=4'))],
        r'Multiplicera in \(-3\) i den andra parentesen. Både \(x\) och 4 får minustecken.'),
    ekv(10, EP, '7(x-2)=5(x+4)', r'7(x-2)=5(x+4)', 17,
        [S('Multiplicera in i båda leden', M(r'7x-14=5x+20')),
         S(r'Subtrahera \(5x\) och addera 14', M(r'2x=34')), S('Dela med 2', M(r'x=17'))],
        r'Multiplicera in sjuan och femman. Samla sedan \(x\)-termerna i vänster led.'),
    ekv(11, EP, '2(x+3)+4=20', r'2(x+3)+4=20', 5,
        [S('Multiplicera in 2', M(r'2x+6+4=20')), S(r'\(6+4=10\); subtrahera 10', M(r'2x=10')),
         S('Dela med 2', M(r'x=5'))], r'Multiplicera in tvåan och räkna ihop talen i vänster led.'),
]
