r"""Påfyllnad Ma2c rotekvationer (9 december 2026), omgång 20 i den löpande Ma2-påfyllnaden.

Området hade 46 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): kvadrera
båda leden, isolera roten först, negativa svar, rötter i båda leden, första steget och antal lösningar (flerval), pröva
lösningar, fallhöjd, bromsspår, kvadratens diagonal, horisontavstånd, falska rötter via pq-formeln, \(\sqrt{x+1}=\sqrt x+1\),
avstånd till en punkt, substitutionen \(t=\sqrt x\), två rötter i samma led och \(\sqrt{x+3}+\sqrt{2x-1}=\sqrt{7x+2}\). Inga
svar upprepar ett annat kort i området. Alla svar räknas om här. Logg: agent/MA2_ROTEKVATIONER_2026-12-09.md.

  python tools/bygg-ma2-rotekvationer-2026-12-09.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402

G = Omgang('rotekvationer', 2, ['2c'], 'ma2 rotekvationer 2026-12-09')
K = G.K
I, F = 'Isolera roten och kvadrera', 'Falska rötter och kontroll'
KV = r'Kvadrera båda leden: \(\sqrt{A}=B\ \Rightarrow\ A=B^2\)'
PQ = r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'
PROVA = r'Pröva i den ursprungliga ekvationen. Eftersom \(\sqrt{A}\ge0\) kan en kvadrering ge falska rötter'


def ok(f, *xs):
    for x in xs:
        assert abs(f(x)) < 1e-9, (f, x)


def bygg():
    # ================================================================== nivå 1
    K(I, 1, p(r'Lös ekvationen \(\sqrt{x+2}=6\).'),
      [li(KV, mt(r'x+2=36')),
       li(r'Lös ut \(x\) och pröva: \(\sqrt{34+2}=\sqrt{36}=6\)', mt(r'x=34'))],
      r'\(x=34\)', 'Hur blir du av med rottecknet? Gör samma sak med båda leden.', 34)
    ok(lambda x: math.sqrt(x + 2) - 6, 34)

    K(I, 1, p(r'Lös ekvationen \(\sqrt{3x}=9\).'),
      [li(KV, mt(r'3x=81')),
       li(r'Dela med 3 och pröva: \(\sqrt{3\cdot27}=\sqrt{81}=9\)', mt(r'x=27'))],
      r'\(x=27\)', 'Kvadrera båda leden. Vad blir 9 i kvadrat?', 27)

    K(I, 1, p(r'Lös rotekvationen \(\sqrt{x-6}=5\).'),
      [li(KV, mt(r'x-6=25')),
       li(r'Lös ut \(x\) och pröva: \(\sqrt{31-6}=\sqrt{25}=5\)', mt(r'x=31'))],
      r'\(x=31\)', 'Kvadrera båda leden och lös den ekvation du får.', 31)

    K(I, 1, p('Kvadratroten ur ett tal är 1,5. Vilket är talet?'),
      [li(r'Kalla talet \(x\). Då gäller \(\sqrt{x}=1{,}5\). ' + KV, mt(r'x=1{,}5^2')),
       li(r'Beräkna: \(1{,}5\cdot1{,}5\)', mt(r'x=2{,}25'))],
      'Talet är 2,25.', 'Skriv en ekvation med talet x. Hur blir du av med kvadratroten?', 2.25)

    K(I, 1, p(r'Lös ekvationen \(\sqrt{4x-3}=9\).'),
      [li(KV, mt(r'4x-3=81')),
       li(r'Lös ut \(x\)', al(r'4x=84', r'x=21')),
       li(r'Pröva: \(\sqrt{4\cdot21-3}=\sqrt{81}=9\)', p('Lösningen stämmer.'))],
      r'\(x=21\)', 'Kvadrera båda leden. Lös sedan en vanlig förstagradsekvation.', 21)

    r = 'Kvadrera båda leden'
    K(F, 1, p(r'Vilket är det första steget när du ska lösa ekvationen \(\sqrt{x-1}=4\)?'),
      [li(KV, mt(r'\sqrt{x-1}=4\quad\Rightarrow\quad x-1=16')),
       li(r'Därefter: lös ut \(x\)', mt(r'x=17'))],
      'Det första steget är att kvadrera båda leden.', 'Vad tar bort ett rottecken?', r, fmt='text', formaga=('begrepp',),
      alt=[('Subtrahera 1 från båda leden', 'Talet 1 står under rottecknet. Det går inte att flytta förrän roten är borta.'),
           (r, None),
           ('Dela båda leden med 4', 'Då får du fortfarande en rot kvar. Roten försvinner först när du kvadrerar.'),
           ('Ta kvadratroten ur båda leden', 'Då får du ännu en rot. Det motsatta till att ta roten är att kvadrera.')])

    K(I, 1, p(r'Lös ekvationen \(\sqrt{1-x}=3\).'),
      [li(KV, mt(r'1-x=9')),
       li(r'Lös ut \(x\)', mt(r'x=-8')),
       li(r'Pröva: \(\sqrt{1-(-8)}=\sqrt{9}=3\)', p('Lösningen stämmer, fast den är negativ.'))],
      r'\(x=-8\)', r'Kvadrera båda leden. Var noga med tecknet när du löser ut \(x\).', -8)

    K(I, 1, p(r'Tiden \(t\) sekunder det tar för en sten att falla \(h\) meter är ungefär \(t=\sqrt{\dfrac{h}{5}}\). '
              'Stenen faller i 3 s. Från vilken höjd släpptes den?'),
      [li(r'Sätt in \(t=3\)', mt(r'\sqrt{\frac{h}{5}}=3')),
       li(KV, mt(r'\frac{h}{5}=9')),
       li(r'Multiplicera med 5', mt(r'h=45'))],
      'Stenen släpptes från 45 m höjd.', 'Sätt in tiden i formeln och kvadrera båda leden.', 45, enhet='m',
      formaga=('procedur', 'modellering'))

    r = r'\(x=5\)'
    K(F, 1, p(r'Vilket av alternativen är lösningen till \(\sqrt{2x+6}=x-1\)?'),
      [li(r'Pröva \(x=5\): \(\sqrt{2\cdot5+6}=\sqrt{16}=4\) och \(5-1=4\)', p(r'Båda leden är 4, så \(x=5\) är en lösning.')),
       li(r'Pröva \(x=-1\): \(\sqrt{2\cdot(-1)+6}=\sqrt{4}=2\) men \(-1-1=-2\)', p(r'Leden är olika, så \(x=-1\) är ingen lösning.'))],
      r'Lösningen är \(x=5\).', 'Sätt in varje alternativ i båda leden och se om de blir lika.', r, fmt='text',
      formaga=('begrepp', 'procedur'),
      alt=[(r'\(x=-1\)', r'Vänsterledet blir \(\sqrt4=2\) men högerledet \(-2\). En kvadratrot kan inte vara negativ.'),
           (r, None),
           (r'\(x=3\)', r'Vänsterledet blir \(\sqrt{12}\approx3{,}46\) men högerledet 2.'),
           (r'Både \(x=5\) och \(x=-1\)', r'\(x=-1\) ger högerledet \(-2\), men en kvadratrot är aldrig negativ. Det är en falsk rot.')])

    K(I, 1, p(r'Bestäm \(x\) så att \(\sqrt{2x-7}\) och \(\sqrt{x+5}\) blir lika stora.'),
      [li(r'Ställ upp ekvationen och kvadrera: \(\sqrt{A}=\sqrt{B}\ \Rightarrow\ A=B\)', mt(r'2x-7=x+5')),
       li(r'Lös ut \(x\)', mt(r'x=12')),
       li(r'Pröva: \(\sqrt{2\cdot12-7}=\sqrt{17}\) och \(\sqrt{12+5}=\sqrt{17}\)', p('Båda rötterna är lika.'))],
      r'\(x=12\)', 'Två kvadratrötter är lika när talen under rottecknen är lika.', 12)

    K(I, 1, p(r'För vilket \(x\) är \(2\sqrt{x}=14\)?'),
      [li(r'Dela med 2 så att roten står ensam', mt(r'\sqrt{x}=7')),
       li(KV, mt(r'x=49'))],
      r'\(x=49\)', 'Få roten ensam först. Kvadrera sedan.', 49)

    r = 'Ingen lösning'
    K(F, 1, p(r'Hur många lösningar har ekvationen \(\sqrt{x+2}=-3\)?'),
      [li(r'En kvadratrot är aldrig negativ: \(\sqrt{A}\ge0\)', p(r'Vänsterledet kan inte bli \(-3\).')),
       li(r'Kvadrering ger \(x+2=9\) och \(x=7\). Pröva: \(\sqrt{9}=3\ne-3\)',
          p('Det är en falsk rot. Ekvationen saknar lösning.'))],
      'Ekvationen har ingen lösning.', 'Kan en kvadratrot vara negativ?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'En lösning, \(x=7\)', r'Kvadrering ger \(x=7\), men \(\sqrt{9}=3\), inte \(-3\). Det är en falsk rot.'),
           (r, None),
           (r'En lösning, \(x=-11\)', r'\(\sqrt{-11+2}=\sqrt{-9}\) är inte ett reellt tal.'),
           ('Två lösningar', 'Kvadrering ger högst en kandidat här, och den stämmer inte.')])

    # ================================================================== nivå 2
    K(I, 2, p(r'Lös ekvationen \(\sqrt{4x+9}-2=7\).'),
      [li('Addera 2 så att roten står ensam', mt(r'\sqrt{4x+9}=9')),
       li(KV, al(r'4x+9=81', r'4x=72')),
       li(r'Dela med 4', mt(r'x=18'))],
      r'\(x=18\)', 'Få roten ensam innan du kvadrerar.', 18)
    ok(lambda x: math.sqrt(4 * x + 9) - 2 - 7, 18)

    K(I, 2, p(r'Lös ekvationen \(4\sqrt{x+3}=20\).'),
      [li('Dela med 4', mt(r'\sqrt{x+3}=5')),
       li(KV, mt(r'x+3=25')),
       li(r'Lös ut \(x\)', mt(r'x=22'))],
      r'\(x=22\)', 'Vad ska du göra med 4 framför roten innan du kvadrerar?', 22)

    K(I, 2, p(r'Bestäm alla \(x\) som uppfyller \(\sqrt{x^2+7}=4\).'),
      [li(KV, al(r'x^2+7=16', r'x^2=9')),
       li(r'Båda tecknen ger \(x^2=9\)', mt(r'x=-3\quad\text{eller}\quad x=3')),
       li(r'Pröva: \(\sqrt{9+7}=\sqrt{16}=4\) för båda', p('Båda lösningarna stämmer.'))],
      r'\(x=-3\) eller \(x=3\)', r'Efter kvadreringen får du en ekvation med \(x^2\). Hur många tal har kvadraten 9?', [-3, 3],
      mangd='x')

    K(I, 2, p(r'Lös ekvationen \(10-\sqrt{x+1}=4\).'),
      [li('Flytta över så att roten står ensam', mt(r'\sqrt{x+1}=6')),
       li(KV, mt(r'x+1=36')),
       li(r'Lös ut \(x\)', mt(r'x=35'))],
      r'\(x=35\)', 'Roten har ett minustecken framför sig. Få den ensam och positiv först.', 35)

    K(I, 2, p(r'Lös ekvationen \(\sqrt{\dfrac{x}{3}}=4\).'),
      [li(KV, mt(r'\frac{x}{3}=16')),
       li(r'Multiplicera med 3', mt(r'x=48'))],
      r'\(x=48\)', 'Kvadrera båda leden. Bråket under rottecknet blir kvar som ett bråk.', 48)

    K(I, 2, p(r'Polisen kan uppskatta en bils fart före en inbromsning med formeln \(v=\sqrt{150s}\), där \(v\) är farten i km/h och '
              r'\(s\) är bromsspårets längd i meter. Hur långt bromsspår lämnar en bil som körde i 90 km/h?'),
      [li(r'Sätt in \(v=90\)', mt(r'\sqrt{150s}=90')),
       li(KV, mt(r'150s=8\,100')),
       li(r'Dela med 150', mt(r's=54'))],
      'Bromsspåret är 54 m.', 'Sätt in farten i formeln. Vad ska du göra för att få bort roten?', 54, enhet='m',
      formaga=('procedur', 'modellering'))

    K(I, 2, p(r'Lös ekvationen \(\sqrt{x+45}=2\sqrt{x}\).'),
      [li(KV + r'. Kom ihåg att \(\left(2\sqrt x\right)^2=4x\)', mt(r'x+45=4x')),
       li(r'Lös ut \(x\)', al(r'45=3x', r'x=15')),
       li(r'Pröva: \(\sqrt{60}\) och \(2\sqrt{15}=\sqrt{4\cdot15}=\sqrt{60}\)', p('Leden är lika.'))],
      r'\(x=15\)', r'Kvadrera båda leden. Vad blir \(\left(2\sqrt x\right)^2\)?', 15)

    K(I, 2, p(r'Lös ekvationen \(\sqrt{x-3}=0{,}5\).'),
      [li(KV, mt(r'x-3=0{,}25')),
       li(r'Lös ut \(x\)', mt(r'x=3{,}25'))],
      r'\(x=3{,}25\)', 'Kvadrera båda leden. Vad blir 0,5 i kvadrat?', 3.25)

    K(I, 2, p(r'Diagonalen \(d\) i en kvadrat med arean \(A\) är \(d=\sqrt{2A}\). En kvadrat har diagonalen 10 cm. Bestäm kvadratens area.'),
      [li(r'Sätt in \(d=10\)', mt(r'\sqrt{2A}=10')),
       li(KV, mt(r'2A=100')),
       li(r'Dela med 2', mt(r'A=50'))],
      'Arean är 50 cm².', 'Sätt in diagonalen i formeln och få bort roten.', 50, enhet='cm²', formaga=('procedur', 'modellering'))

    K(I, 2, p(r'Lös ekvationen \(2\sqrt{x+4}=\sqrt{x+4}+6\).'),
      [li(r'Samla rötterna i vänsterledet: \(2\sqrt{x+4}-\sqrt{x+4}=\sqrt{x+4}\)', mt(r'\sqrt{x+4}=6')),
       li(KV, mt(r'x+4=36')),
       li(r'Lös ut \(x\)', mt(r'x=32'))],
      r'\(x=32\)', r'Se \(\sqrt{x+4}\) som en enda okänd. Samla den i ett led först.', 32)

    # ================================================================== nivå 3
    K(F, 3, p(r'Lös ekvationen \(\sqrt{4x+21}=x\).'),
      [li(KV, al(r'4x+21=x^2', r'x^2-4x-21=0')),
       li(PQ, al(r'x=2\pm\sqrt{4+21}=2\pm5', r'x_1=7,\quad x_2=-3')),
       li(PROVA, al(r'x=7:\quad \sqrt{49}=7', r'x=-3:\quad \sqrt{9}=3\ne-3'))],
      r'\(x=7\)', r'Kvadrera och skriv andragradsekvationen på normalform. Pröva sedan båda rötterna.', 7,
      formaga=('procedur', 'resonemang'))
    ok(lambda x: math.sqrt(4 * x + 21) - x, 7)

    K(F, 3, p(r'Lös ekvationen \(\sqrt{12x+1}+1=x\).'),
      [li('Få roten ensam', mt(r'\sqrt{12x+1}=x-1')),
       li(KV + r'. Kvadreringsregeln i högerledet', al(r'12x+1=x^2-2x+1', r'x^2-14x=0')),
       li(r'Bryt ut \(x\): \(x(x-14)=0\)', mt(r'x=0\quad\text{eller}\quad x=14')),
       li(PROVA, al(r'x=14:\quad \sqrt{169}+1=14', r'x=0:\quad \sqrt{1}+1=2\ne0'))],
      r'\(x=14\)', 'Få roten ensam innan du kvadrerar. Glöm inte att pröva båda svaren.', 14, formaga=('procedur', 'resonemang'))
    ok(lambda x: math.sqrt(12 * x + 1) + 1 - x, 14)

    K(F, 3, p(r'Lös ekvationen \(\sqrt{x+1}=\sqrt{x}+1\).'),
      [li(KV + r'. Högerledet med kvadreringsregeln: \(\left(\sqrt x+1\right)^2=x+2\sqrt x+1\)', mt(r'x+1=x+2\sqrt{x}+1')),
       li(r'\(x+1\) tar ut varandra', al(r'2\sqrt{x}=0', r'x=0')),
       li(r'Pröva: \(\sqrt{0+1}=1\) och \(\sqrt0+1=1\)', p('Lösningen stämmer.'))],
      r'\(x=0\)', r'Kvadrera båda leden. Kvadrera högerledet med kvadreringsregeln, inte term för term.', 0,
      formaga=('procedur', 'resonemang'))

    K(I, 3, p(r'Hur långt man ser till horisonten från höjden \(h\) meter är ungefär \(d=3{,}6\sqrt{h}\) km. '
              'Från vilken höjd ser man dubbelt så långt som från 25 meters höjd?'),
      [li(r'Från 25 m: \(d=3{,}6\sqrt{25}\)', mt(r'd=3{,}6\cdot5=18')),
       li('Dubbelt så långt är 36 km', al(r'3{,}6\sqrt{h}=36', r'\sqrt{h}=10')),
       li(KV, mt(r'h=100'))],
      'Man måste stå på 100 m höjd.', 'Räkna först ut hur långt man ser från 25 m. Ställ sedan upp en ekvation för dubbla avståndet.', 100,
      enhet='m', formaga=('problemlösning', 'modellering'))

    K(F, 3, p(r'Ekvationen \(\sqrt{x+a}=x-1\) har lösningen \(x=6\). Bestäm konstanten \(a\).'),
      [li(r'Sätt in \(x=6\)', mt(r'\sqrt{6+a}=5')),
       li(KV, al(r'6+a=25', r'a=19')),
       li(r'Med \(a=19\) ger kvadreringen \(x^2-3x-18=0\), som också har roten \(x=-3\)',
          p(r'Men \(\sqrt{16}=4\ne-4\), så \(x=-3\) är en falsk rot. Lösningen \(x=6\) är den enda.'))],
      r'\(a=19\)', r'Sätt in den kända lösningen i ekvationen och lös ut \(a\).', 19, formaga=('problemlösning', 'begrepp'))
    ok(lambda x: math.sqrt(x + 19) - (x - 1), 6)

    # ================================================================== nivå 4
    K(F, 4, p(r'Lös ekvationen \(\sqrt{2x+3}-\sqrt{x+1}=1\).'),
      [li(r'Isolera den ena roten: \(\sqrt{2x+3}=1+\sqrt{x+1}\). ' + KV, mt(r'2x+3=1+2\sqrt{x+1}+x+1')),
       li('Få den kvarvarande roten ensam', mt(r'x+1=2\sqrt{x+1}')),
       li(r'Sätt \(u=\sqrt{x+1}\ge0\). Då är \(u^2=x+1\)', al(r'u^2=2u\quad\Rightarrow\quad u(u-2)=0', r'u=0\ \text{ eller }\ u=2')),
       li(r'Tillbaka till \(x\): \(\sqrt{x+1}=0\) eller \(\sqrt{x+1}=2\)', mt(r'x=-1\quad\text{eller}\quad x=3')),
       li(PROVA, al(r'x=-1:\quad \sqrt1-\sqrt0=1', r'x=3:\quad \sqrt9-\sqrt4=1'))],
      r'\(x=-1\) eller \(x=3\)', 'Isolera en av rötterna och kvadrera. Då blir det en rot kvar. Isolera den och kvadrera igen.',
      [-1, 3], mangd='x', formaga=('procedur', 'problemlösning'))
    ok(lambda x: math.sqrt(2 * x + 3) - math.sqrt(x + 1) - 1, -1, 3)

    K(I, 4, p(r'Punkten \(P=(x,0)\) ligger på \(x\)-axeln och har avståndet 10 till punkten \((6,8)\). Bestäm \(x\).'),
      [li(r'Avståndsformeln: \(d=\sqrt{\left(x_2-x_1\right)^2+\left(y_2-y_1\right)^2}\)', mt(r'\sqrt{(x-6)^2+(0-8)^2}=10')),
       li(KV, al(r'(x-6)^2+64=100', r'(x-6)^2=36')),
       li(r'\(x-6=6\) eller \(x-6=-6\)', mt(r'x=12\quad\text{eller}\quad x=0'))],
      r'\(x=0\) eller \(x=12\)', 'Ställ upp avståndet med avståndsformeln. Det blir en rotekvation.', [0, 12], mangd='x',
      formaga=('problemlösning', 'modellering'))
    ok(lambda x: math.hypot(x - 6, 8) - 10, 0, 12)

    K(F, 4, p(r'Lös ekvationen \(x-5\sqrt{x}+6=0\).'),
      [li(r'Sätt \(t=\sqrt{x}\ge0\). Då är \(x=t^2\)', mt(r't^2-5t+6=0')),
       li(PQ, al(r't=2{,}5\pm\sqrt{6{,}25-6}=2{,}5\pm0{,}5', r't=3\quad\text{eller}\quad t=2')),
       li(r'Tillbaka till \(x=t^2\)', mt(r'x=9\quad\text{eller}\quad x=4')),
       li(r'Pröva: \(9-5\cdot3+6=0\) och \(4-5\cdot2+6=0\)', p('Båda lösningarna stämmer.'))],
      r'\(x=4\) eller \(x=9\)', r'Ekvationen innehåller både \(x\) och \(\sqrt x\). Vad händer om du kallar \(\sqrt x\) för \(t\)?', [4, 9],
      mangd='x', formaga=('problemlösning', 'procedur'))
    ok(lambda x: x - 5 * math.sqrt(x) + 6, 4, 9)

    # ================================================================== nivå 5
    K(F, 5, p(r'Lös ekvationen \(\sqrt{x+13}+\sqrt{x}=13\).'),
      [li(r'Isolera den ena roten: \(\sqrt{x+13}=13-\sqrt{x}\). ' + KV, mt(r'x+13=169-26\sqrt{x}+x')),
       li('Få roten ensam', al(r'26\sqrt{x}=156', r'\sqrt{x}=6')),
       li(KV, mt(r'x=36')),
       li(r'Pröva: \(\sqrt{49}+\sqrt{36}=7+6=13\)', p('Lösningen stämmer.'))],
      r'\(x=36\)', r'Låt en rot stå ensam i ett led och kvadrera. Vad händer med \(x\) i båda leden?', 36,
      formaga=('problemlösning', 'procedur'))
    ok(lambda x: math.sqrt(x + 13) + math.sqrt(x) - 13, 36)

    K(F, 5, p(r'Lös ekvationen \(\sqrt{x+3}+\sqrt{2x-1}=\sqrt{7x+2}\).'),
      [li(KV + r'. Vänsterledet med kvadreringsregeln', mt(r'x+3+2\sqrt{(x+3)(2x-1)}+2x-1=7x+2')),
       li('Få roten ensam', al(r'2\sqrt{(x+3)(2x-1)}=4x', r'\sqrt{2x^2+5x-3}=2x')),
       li(KV + ' igen och skriv på normalform', al(r'2x^2+5x-3=4x^2', r'x^2-2{,}5x+1{,}5=0')),
       li(PQ, al(r'x=1{,}25\pm\sqrt{1{,}5625-1{,}5}=1{,}25\pm0{,}25', r'x=1{,}5\quad\text{eller}\quad x=1')),
       li(PROVA, al(r'x=1:\quad \sqrt4+\sqrt1=3=\sqrt9',
                    r'x=1{,}5:\quad \sqrt{4{,}5}+\sqrt2=\sqrt{12{,}5}\ \text{ eftersom }\ 4{,}5+2+2\sqrt{9}=12{,}5')),
      ],
      r'\(x=1\) eller \(x=1{,}5\)', 'Kvadrera båda leden. Få den rot som blir kvar ensam och kvadrera igen. Pröva båda svaren.', [1, 1.5],
      mangd='x', formaga=('problemlösning', 'resonemang'))
    ok(lambda x: math.sqrt(x + 3) + math.sqrt(2 * x - 1) - math.sqrt(7 * x + 2), 1, 1.5)
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
