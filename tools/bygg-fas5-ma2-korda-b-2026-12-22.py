r"""Kvalitetslyft fas 5, Ma2c: kordasatsen_biskarningssatsen, andra delen 3.299–3.529 (24 uppgifter, 2026-12-22).

Kordasatsen (3.299–3.510):
- Bevisen 3.447 och 3.448 var punktlistor med ⟹. Nu har de ett steg för varje vinkelpar, ett för likformigheten och
  ett för förhållandet.
- Tillämpningarna 3.449, 3.450 och 3.453 (tallrik, cirkel och bro) var löpande text. Nu får diametern genom
  kordans mittpunkt ett eget steg.
- Andragradsekvationerna i 3.451, 3.453 och 3.510 löses med pq-formeln i egna steg.
- 3.299 har fått en figur.

Bisektrissatsen (3.514–3.529):
- Satsen står i rubriken som \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\), och varje räkning står på en egen rad.
- 3.525 jämför de två kvoterna i stället för att räkna fram bisektrisens punkt.
- 3.527 löses med pq-formeln.

Ledtrådarna har bokstäverna i matematikläge. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-korda-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_kordor, ORA  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'kordasatsen_biskarningssatsen'
KS_ORD = r'Kordasatsen: produkterna av delarna är lika, \(a\cdot b=c\cdot d\)'
BS = r'Bisektrissatsen: \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\)'
BS_OMV = r'Bisektrissatsen: \(\dfrac{AB}{AC}=\dfrac{BD}{DC}\)'
KOMM = ('<p><strong>Kommunikation (1 C-poäng).</strong> Lösningen använder tydliga beteckningar och redovisar hur de '
        'avgörande leden leder fram till slutsatsen.</p>')


def pq(v, pp, qq):
    return li(rf'Pq-formeln: \({v}=-\frac p2\pm\sqrt{{\left(\frac p2\right)^2-q}}\)',
              p(rf'Ekvationen har formen \({v}^2+p{v}+q=0\). Här är \(p={pp}\) och \(q={qq}\).'))


def u_3_299(g):
    fig = fig_kordor('2', '9', '3', 'x', farg={'PD': ORA}, namn=False,
                     label='Två kordor som skär varandra. Den ena delas i 2 och 9, den andra i 3 och x.')
    t = g['t'].replace(r' Bestäm \(x\).</p>', '</p>' + fig + r'<p>Bestäm \(x\).</p>')
    assert t != g['t']
    return enkel([li(KS_ORD, mt(r'2\cdot9=3x'), mt(r'18=3x')), li(r'Dela med \(3\)', mt(r'x=6'))],
                 r'\(x=6\).', ledtrad='Multiplicera de två delarna på varje korda. Vad gäller för produkterna?', t=t)


def u_3_315(g):
    return enkel([li(r'Kordasatsen för spröjsarna: \(4\cdot6=3\cdot x\)',
                     p('Fönstret är en cirkel och spröjsarna går från kant till kant, så de är kordor.'), mt(r'24=3x')),
                  li(r'Dela med \(3\)', mt(r'x=8'))],
                 '8 dm', ledtrad='Spröjsarna är kordor i en cirkel. Vilket samband gäller för delarna?')


def u_3_340(g):
    return enkel([li(r'Kordasatsen gäller produkter, inte summor: \(5\cdot12=6\cdot x\)',
                     p('Sara har adderat delarna. Det är produkterna av delarna på varje korda som är lika.'),
                     mt(r'60=6x')),
                  li(r'Dela med \(6\)', mt(r'x=10'))],
                 r'\(x=10\) cm. Sara använde summor i stället för produkter.')


def u_3_447(g):
    steg = [li(r'Randvinklar på samma båge \(CB\): \(\angle PAC=\angle PDB\)',
               p(r'\(\angle CAB\) och \(\angle CDB\) står båda på bågen \(CB\). Enligt randvinkelsatsen är de lika '
                 r'stora.')),
            li(r'Vertikalvinklar vid \(P\): \(\angle APC=\angle DPB\)'),
            li(r'Två par lika vinklar: \(\triangle APC\sim\triangle DPB\)',
               p(r'Hörnen motsvarar varandra så här: \(A\) och \(D\), \(P\) och \(P\), \(C\) och \(B\).')),
            li(r'Motsvarande sidor har samma förhållande: \(\dfrac{PA}{PD}=\dfrac{PC}{PB}\)',
               p(r'Multiplicera båda leden med \(PD\cdot PB\).'), mt(r'PA\cdot PB=PC\cdot PD'))]
    return dict(s=facit(steg, r'\(PA\cdot PB=PC\cdot PD\), eftersom trianglarna \(APC\) och \(DPB\) är likformiga.')
                + KOMM,
                ledtrad=p(r'Vilka randvinklar står på samma båge? Vad vet du om vinklarna vid \(P\)?'))


def u_3_448(g):
    a = [li(r'Gemensam vinkel vid \(P\)',
            p(r'Trianglarna \(PAD\) och \(PCB\) har båda vinkeln mellan de två sekanterna vid \(P\).')),
         li(r'Randvinklar på samma båge \(AC\): \(\angle PDA=\angle PBC\)',
            p(r'\(\angle ADC\) och \(\angle ABC\) står båda på bågen \(AC\). Enligt randvinkelsatsen är de lika stora.')),
         li(r'Två par lika vinklar: \(\triangle PAD\sim\triangle PCB\)',
            p(r'Hörnen motsvarar varandra så här: \(P\) och \(P\), \(A\) och \(C\), \(D\) och \(B\).')),
         li(r'Motsvarande sidor har samma förhållande: \(\dfrac{PA}{PC}=\dfrac{PD}{PB}\)',
            p(r'Multiplicera båda leden med \(PC\cdot PB\).'), mt(r'PA\cdot PB=PC\cdot PD'))]
    b = [li(r'Hela sekanten: \(PB=PA+AB\)', mt(r'PB=4+5=9\text{ cm}')),
         li(r'Sambandet \(PA\cdot PB=PC\cdot PD\)', mt(r'4\cdot9=3\cdot PD'), mt(r'36=3\cdot PD'),
            mt(r'PD=12\text{ cm}')),
         li(r'Kordan: \(CD=PD-PC\)', mt(r'CD=12-3=9\text{ cm}'))]
    return delf(g,
                (a, r'Trianglarna \(PAD\) och \(PCB\) är likformiga, vilket ger \(PA\cdot PB=PC\cdot PD\).',
                 r'Vilken vinkel har trianglarna \(PAD\) och \(PCB\) gemensam? Vilka randvinklar står på samma båge?'),
                (b, r'\(CD=9\) cm.', r'\(PB\) är hela sträckan från \(P\) till \(B\), inte bara \(AB\).'))


def u_3_449(g):
    return enkel([li(r'Förläng sträckan genom \(M\) till en diameter \(d\)',
                     p('Sträckan är vinkelrät mot kordan och går genom kordans mittpunkt. Då går den genom '
                       'tallrikens medelpunkt, så förlängningen är en diameter.')),
                  li(r'Delarna i \(M\)',
                     p(r'Kordan \(AB\) delas i \(12\) cm och \(12\) cm. Diametern delas i \(8\) cm och \(d-8\) cm.')),
                  li(r'Kordasatsen i \(M\): \(12\cdot12=8(d-8)\)', mt(r'144=8(d-8)'), mt(r'18=d-8'), mt(r'd=26'))],
                 'Tallrikens diameter är 26 cm.',
                 ledtrad=r'Förläng sträckan på 8 cm genom \(M\) till andra sidan av tallriken. Vilken sträcka blir det, '
                         r'och vilken sats kan du använda i \(M\)?')


def u_3_450(g):
    a = [li(r'Alla kordor genom \(P\) ger samma produkt \(PA\cdot PB\)',
            p(r'Kordasatsen säger att produkten av delarna är lika för två kordor som skär varandra i \(P\). '
              r'Därför är produkten densamma för alla kordor genom \(P\).')),
         li(r'Räkna på diametern genom \(P\)', p('Diametern är också en korda genom \\(P\\). Den delas i två delar:'),
            mt(r'10-6=4\text{ cm}'), mt(r'10+6=16\text{ cm}')),
         li(r'Produkten: \(PA\cdot PB=4\cdot16\)', mt(r'PA\cdot PB=64\text{ cm}^2'))]
    b = [li(r'Kordan är kortast när \(PA=PB\)',
            p(r'Produkten är alltid \(64\). Summan \(PA+PB\) blir minst när de två delarna är lika långa. Jämför: '
              r'\(4+16=20\) men \(8+8=16\).')),
         li(r'Båda delarna: \(PA=PB=\sqrt{64}\)', mt(r'PA=PB=8\text{ cm}'), mt(r'AB=8+8=16\text{ cm}')),
         li(r'Kontroll med Pythagoras sats: \(\sqrt{10^2-6^2}=8\)',
            p(r'Den kortaste kordan är vinkelrät mot \(OP\). Halva kordan, \(OP\) och radien bildar en rätvinklig '
              r'triangel, och halva kordan blir \(8\) cm.'))]
    c = [li(r'Samma produkt: \(PA\cdot PB=64\)', mt(r'5\cdot PB=64'), mt(r'PB=12{,}8\text{ cm}')),
         li(r'Hela kordan: \(AB=PA+PB\)', mt(r'AB=5+12{,}8=17{,}8\text{ cm}'))]
    return delf(g,
                (a, '64 cm².', r'Kordasatsen gäller för alla kordor genom \(P\). Vilken korda genom \(P\) är lättast '
                               r'att räkna på?'),
                (b, '16 cm.', r'Produkten \(PA\cdot PB\) är fast. När blir summan \(PA+PB\) minst?'),
                (c, '17,8 cm.', r'Bestäm först \(PB\).'))


def u_3_451(g):
    return enkel([li(r'Kalla den ena delen \(x\): \(PA=x\) och \(PB=14-x\)'),
                  li(r'Kordasatsen: \(PA\cdot PB=PC\cdot PD\)', mt(r'x(14-x)=3\cdot15'), mt(r'14x-x^2=45')),
                  li('Samla termerna i normalform', mt(r'x^2-14x+45=0')),
                  pq('x', -14, 45),
                  li(r'Sätt in p och q: \(-\frac p2=7\)', mt(r'x=7\pm\sqrt{49-45}'), mt(r'x=7\pm2'), mt(r'x_1=9'),
                     mt(r'x_2=5')),
                  li('Båda rötterna ger samma uppdelning',
                     p(r'Om \(PA=5\) är \(PB=9\), och om \(PA=9\) är \(PB=5\).'))],
                 'Kordan delas i 5 cm och 9 cm.',
                 ledtrad=r'Kalla den ena delen \(x\). Hur lång är då den andra delen, om hela kordan är 14 cm?')


def u_3_452(g):
    a = [li(r'Kordasatsen: \(PA\cdot PB=PC\cdot PD\)', mt(r'PA\cdot PB=2\cdot6=12'), mt(r'PC\cdot PD=3\cdot4=12')),
         li('Produkterna är lika', p('Båda produkterna är 12, så längderna stämmer med kordasatsen.'))]
    b = [li(r'Kordornas längder: \(AB=8\) och \(CD=7\)', mt(r'AB=2+6=8'), mt(r'CD=3+4=7')),
         li(r'Medelpunkten \(O\) ligger på mittpunktsnormalen till varje korda',
            p(r'Mittpunkten \(M_1\) på \(AB\) ligger \(4\) från \(A\), och mittpunkten \(M_2\) på \(CD\) ligger '
              r'\(3{,}5\) från \(C\).')),
         li(r'Avståndet från \(O\) till \(AB\): \(OM_1=PM_2\)',
            p(r'Kordorna är vinkelräta, så \(P\), \(M_1\), \(O\) och \(M_2\) bildar en rektangel.'),
            mt(r'PM_2=3{,}5-3=0{,}5')),
         li(r'Pythagoras sats i triangeln \(OM_1A\)', mt(r'r^2=4^2+0{,}5^2'), mt(r'r^2=16{,}25=\frac{65}{4}'),
            mt(r'r=\frac{\sqrt{65}}{2}\approx4{,}03'))]
    return delf(g,
                (a, r'\(2\cdot6=3\cdot4=12\).', 'Multiplicera delarna på varje korda.'),
                (b, r'\(r=\frac{\sqrt{65}}{2}\approx4{,}03\).',
                 r'Medelpunkten ligger på mittpunktsnormalen till varje korda. Hur långt från \(P\) ligger '
                 r'mittpunkterna på \(AB\) och \(CD\)?'))


def u_3_453(g):
    return enkel([li(r'Förläng höjden till en diameter på \(50\) m',
                     p(r'Höjden står vinkelrätt på \(AB\) i kordans mittpunkt \(M\). Förlängd genom \(M\) går den '
                       r'genom medelpunkten och blir en diameter.')),
                  li(r'Delarna i \(M\)',
                     p(r'Diametern delas i \(h\) och \(50-h\). Kordan \(AB\) delas i \(20\) m och \(20\) m.')),
                  li(r'Kordasatsen i \(M\): \(h(50-h)=20\cdot20\)', mt(r'50h-h^2=400'), mt(r'h^2-50h+400=0')),
                  pq('h', -50, 400),
                  li(r'Sätt in p och q: \(-\frac p2=25\)', mt(r'h=25\pm\sqrt{625-400}'), mt(r'h=25\pm\sqrt{225}'),
                     mt(r'h=25\pm15'), mt(r'h_1=10'), mt(r'h_2=40')),
                  li(r'Bron är mindre än en halvcirkel: \(h\lt25\)',
                     p(r'Lösningen \(h=40\) är höjden av den större bågen, som går runt cirkelns andra sida. Den bågen '
                       r'är större än en halvcirkel.'))],
                 r'\(h=10\) m. Lösningen \(h=40\) m hör till den större bågen på cirkelns andra sida.',
                 ledtrad=r'Förläng höjden genom kordans mittpunkt så att den blir en diameter. Hur långa blir de två '
                         r'delarna av diametern, uttryckta i \(h\)?')


def u_3_454(g):
    a = [li(r'Tangenten är vinkelrät mot radien: \(\angle PTO=90^\circ\)'),
         li(r'Sträckorna uttryckta i radien \(r\)', mt(r'OT=r'), mt(r'PO=PA+AO=8+r')),
         li(r'Pythagoras sats: \(PO^2=PT^2+OT^2\)', mt(r'(8+r)^2=12^2+r^2'), mt(r'64+16r+r^2=144+r^2'),
            mt(r'16r=80'), mt(r'r=5'))]
    b = [li(r'Beteckna \(PO=p\) och radien \(r\)', mt(r'PA=p-r'), mt(r'PB=p+r')),
         li(r'Pythagoras sats i triangeln \(PTO\)', p(r'Triangeln är rätvinklig vid \(T\).'), mt(r'PT^2=p^2-r^2')),
         li(r'Konjugatregeln: \((p-r)(p+r)=p^2-r^2\)', mt(r'PA\cdot PB=(p-r)(p+r)'), mt(r'PA\cdot PB=p^2-r^2')),
         li(r'Kontroll med värdena i a): \(PT^2=PA\cdot PB\)', mt(r'12^2=144'), mt(r'8\cdot(8+10)=144'))]
    return delf(g,
                (a, '5 cm.', r'Vilken vinkel bildar en tangent med radien i tangeringspunkten? Uttryck \(PO\) med '
                             r'radien \(r\).'),
                (b, r'Både \(PT^2\) och \(PA\cdot PB\) är lika med \(p^2-r^2\), så \(PT^2=PA\cdot PB\).',
                 r'Sätt \(PO=p\) och radien \(r\). Uttryck både \(PT^2\) och \(PA\cdot PB\) i \(p\) och \(r\).'))


def u_3_510(g):
    return enkel([li(r'Kordasatsen: \(AS\cdot SB=CS\cdot SD\)', mt(r'x(x+4)=3\cdot7')),
                  li('Multiplicera ut och samla termerna i normalform', mt(r'x^2+4x=21'), mt(r'x^2+4x-21=0')),
                  pq('x', 4, -21),
                  li(r'Sätt in p och q: \(-\frac p2=-2\)', mt(r'x=-2\pm\sqrt{4+21}'), mt(r'x=-2\pm5'), mt(r'x_1=3'),
                     mt(r'x_2=-7')),
                  li(r'Delarna måste vara positiva: \(x\gt0\)', p(r'Kvar blir \(x=3\).')),
                  li(r'Hela bron: \(AB=x+(x+4)\)', p('Frågan gäller hela bron, inte bara delen \\(x\\).'),
                     mt(r'AB=3+7=10\text{ m}'))],
                 r'Bron \(AB\) är 10 m lång.')


def u_3_514(g):
    return enkel([li(BS, mt(r'\dfrac{x}{x+3}=\dfrac{10}{16}')),
                  li('Multiplicera korsvis', mt(r'16x=10(x+3)'), mt(r'16x=10x+30'), mt(r'6x=30'), mt(r'x=5'))],
                 r'\(x=5\).')


def u_3_519(g):
    return enkel([li(BS, mt(r'\dfrac{x}{4}=\dfrac{12}{8}'), mt(r'\dfrac{x}{4}=1{,}5')),
                  li(r'Multiplicera med \(4\)', mt(r'x=6'))],
                 r'\(x=6\) cm.')


def u_3_520(g):
    return enkel([li(BS, mt(r'\dfrac{BD}{DC}=\dfrac{15}{10}=\dfrac32')),
                  li(r'\(BC\) delas i \(3+2=5\) lika delar', mt(r'\dfrac{20}{5}=4\text{ cm}')),
                  li(r'Delarna: \(BD=3\cdot4\) och \(DC=2\cdot4\)', mt(r'BD=12\text{ cm}'), mt(r'DC=8\text{ cm}'))],
                 r'\(BD=12\) cm, \(DC=8\) cm.')


def u_3_521(g):
    return enkel([li(BS, mt(r'\dfrac{BD}{DC}=\dfrac77=1')),
                  li(r'\(BD=DC\): bisektrisen träffar mitten av \(BC\)', mt(r'BD=\dfrac92=4{,}5\text{ cm}'))],
                 r'\(BD=4{,}5\) cm.')


def u_3_522(g):
    return enkel([li(BS_OMV, p(r'Kalla \(AB=x\).'), mt(r'\dfrac{x}{9{,}0}=\dfrac{3{,}0}{4{,}5}')),
                  li(r'Multiplicera med \(9{,}0\)', mt(r'x=9{,}0\cdot\dfrac{3{,}0}{4{,}5}'), mt(r'x=6{,}0'))],
                 r'\(AB=6{,}0\) cm.')


def u_3_523(g):
    return enkel([li(BS, mt(r'\dfrac{BD}{DC}=\dfrac{AB}{AC}=2'),
                     p(r'Längderna \(AB\) och \(AC\) behövs inte, bara förhållandet mellan dem.')),
                  li(r'\(BD\) är dubbelt så lång som \(DC\)', p(r'Kalla \(DC=x\). Då är \(BD=2x\).'),
                     mt(r'x+2x=15'), mt(r'3x=15'), mt(r'x=5')),
                  li(r'Delen \(BD=2x\)', mt(r'BD=10\text{ cm}'))],
                 r'\(BD=10\) cm.')


def u_3_524(g):
    return enkel([li(r'Pythagoras sats: \(BC^2=AB^2+AC^2\)', mt(r'BC=\sqrt{30^2+40^2}'), mt(r'BC=50\text{ m}')),
                  li(r'Stigen är bisektris: \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\)', mt(r'\dfrac{BD}{DC}=\dfrac{30}{40}=\dfrac34')),
                  li(r'\(BC\) delas i \(3+4=7\) lika delar', mt(r'BD=\dfrac37\cdot50'),
                     mt(r'BD=\dfrac{150}{7}\approx21{,}4\text{ m}'))],
                 'Cirka 21,4 m.')


def u_3_525(g):
    return enkel([li(r'Bisektrissatsen: en bisektris ger \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\)',
                     p(r'Bisektrisen till vinkeln \(A\) träffar \(BC\) i den enda punkt där kvoterna är lika.')),
                  li(r'Kvoten för punkten \(D\): \(DC=10-6=4\)', mt(r'\dfrac{BD}{DC}=\dfrac64=\dfrac32')),
                  li(r'Kvoten för sidorna', mt(r'\dfrac{AB}{AC}=\dfrac96=\dfrac32')),
                  li('Kvoterna är lika', p(r'\(D\) är punkten där bisektrisen träffar \(BC\), så \(AD\) är bisektris.'))],
                 'Ja.')


def u_3_526(g):
    return enkel([li(BS, p(r'Kalla \(DC=x\). Då är \(BD=x+2\).'), mt(r'\dfrac{x+2}{x}=\dfrac{10}{6}')),
                  li(r'Multiplicera båda leden med \(6x\)', mt(r'6(x+2)=10x'), mt(r'6x+12=10x'), mt(r'12=4x'),
                     mt(r'x=3')),
                  li(r'Hela sidan: \(BC=x+(x+2)\)', mt(r'BC=3+5=8\text{ cm}'))],
                 r'\(BC=8\) cm.')


def u_3_527(g):
    return enkel([li(BS, mt(r'\dfrac{x}{4}=\dfrac{x+4}{x-2}')),
                  li('Multiplicera korsvis och samla termerna', mt(r'x(x-2)=4(x+4)'), mt(r'x^2-2x=4x+16'),
                     mt(r'x^2-6x-16=0')),
                  pq('x', -6, -16),
                  li(r'Sätt in p och q: \(-\frac p2=3\)', mt(r'x=3\pm\sqrt{9+16}'), mt(r'x=3\pm5'), mt(r'x_1=8'),
                     mt(r'x_2=-2')),
                  li(r'Längderna måste vara positiva: \(x-2\gt0\)', p(r'Roten \(-2\) ger negativa längder. Kvar blir '
                                                                     r'\(x=8\).')),
                  li(r'Kontroll: \(\dfrac{8}{4}=\dfrac{12}{6}=2\)',
                     p(r'Med \(x=8\) är \(BD=8\), \(DC=4\), \(AB=12\) och \(AC=6\).'))],
                 r'\(x=8\).',
                 ledtrad='Ställ upp bisektrissatsen och multiplicera korsvis. Du får en andragradsekvation. Vilka '
                         'lösningar är möjliga som längder?')


def u_3_528(g):
    return enkel([li(BS_OMV, mt(r'\dfrac{AB}{AC}=\dfrac57')),
                  li(r'Sätt \(AB=5k\) och \(AC=7k\)', p(r'Då har sidorna rätt förhållande för varje positivt \(k\).')),
                  li(r'Omkretsen: \(AB+AC+BC=36\)', mt(r'5k+7k+12=36'), mt(r'12k=24'), mt(r'k=2')),
                  li(r'Sidorna: \(AB=5k\) och \(AC=7k\)', mt(r'AB=10\text{ m}'), mt(r'AC=14\text{ m}'),
                     p(r'Kontroll: \(10+14+12=36\).'))],
                 r'\(AB=10\) m, \(AC=14\) m.')


def u_3_529(g):
    a = [li(BS, mt(r'\dfrac{BD}{DC}=\dfrac{24}{16}=\dfrac32')),
         li(r'\(BC\) delas i \(3+2=5\) delar', mt(r'BD=\dfrac35\cdot20=12\text{ cm}'), mt(r'DC=8\text{ cm}')),
         li(r'Samma höjd från \(A\): areorna förhåller sig som baserna',
            p(r'Bitarna \(ABD\) och \(ADC\) har samma höjd mot \(BC\).'), mt(r'\dfrac{BD}{BC}=\dfrac{12}{20}=0{,}60'))]
    b = [li(r'Areorna förhåller sig som \(BD:DC\)',
            p(r'Bitarna har samma höjd från \(A\), så andelen för \(ABD\) är \(\dfrac{BD}{BD+DC}\).')),
         li(r'Bisektrissatsen: \(BD:DC=AB:AC\)', mt(r'\dfrac{BD}{BD+DC}=\dfrac{AB}{AB+AC}')),
         li(r'Kontroll med a): \(\dfrac{24}{24+16}=0{,}60\)')]
    return delf(g, (a, '60 % av kakan.'),
                (b, r'Andelen är \(\dfrac{AB}{AB+AC}\), som inte innehåller \(BC\).'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
