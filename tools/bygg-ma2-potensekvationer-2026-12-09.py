r"""Påfyllnad Ma2 potensekvationer (9 december 2026), omgång 18 i den löpande Ma2-påfyllnaden.

Området hade 45 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): jämn och
udda exponent, \(x^{1/2}\) och \(x^{2/3}\), skiftade potenser som \((2x-1)^2=81\), antal lösningar (flerval), kvadrat, kub och
klot ur area eller volym, förändringsfaktor och procent per år, \((x^2-13)^2=144\) med fyra lösningar, \(x^5=9x^3\), en kub
som växer med 50 %, ett klot med samma volym som en kub, \(x^6-9x^3+8=0\) och \(\left(x^2-2x\right)^2=9\). Inga svar upprepar
ett annat kort i området. Alla svar räknas om här. Logg: agent/MA2_POTENSEKVATIONER_2026-12-09.md.

  python tools/bygg-ma2-potensekvationer-2026-12-09.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402

G = Omgang('potensekvationer', 2, K2ABC, 'ma2 potensekvationer 2026-12-09')
K = G.K
S, I = 'Skiftade potensekvationer och två rötter', 'Isolera potensen och ta roten'
UDDA = r'Udda exponent: \(x^n=a\) har en lösning, \(x=\sqrt[n]{a}\)'
JAMN = r'Jämn exponent: \(x^n=a\) med \(a\gt0\) har två lösningar, \(x=\pm\sqrt[n]{a}\)'
FF = r'Förändringsfaktor: \(K=K_0\cdot a^n\)'
KLOT = r'Klotets volym: \(V=\frac{4\pi r^3}{3}\)'
KUB = r'Kubens volym: \(V=s^3\)'


def bygg():
    # ================================================================== nivå 1
    K(I, 1, p(r'Lös ekvationen \(x^2=121\).'),
      [li(JAMN, mt(r'x=\pm\sqrt{121}')),
       li(r'\(11^2=121\) och \((-11)^2=121\)', mt(r'x=-11\quad\text{eller}\quad x=11'))],
      r'\(x=-11\) eller \(x=11\)', 'Exponenten är jämn. Vilka två tal har kvadraten 121?', [-11, 11], mangd='x')

    K(I, 1, p(r'Lös ekvationen \(x^3=1\,000\).'),
      [li(UDDA, mt(r'x=\sqrt[3]{1\,000}')),
       li(r'\(10^3=1\,000\)', mt(r'x=10'))],
      r'\(x=10\)', 'Vilket tal multiplicerat med sig självt tre gånger blir 1 000?', 10)

    K(I, 1, p(r'Lös ekvationen \(x^3=0{,}001\).'),
      [li(UDDA, mt(r'x=\sqrt[3]{0{,}001}')),
       li(r'\(0{,}1^3=0{,}1\cdot0{,}1\cdot0{,}1=0{,}001\)', mt(r'x=0{,}1'))],
      r'\(x=0{,}1\)', 'Skriv 0,001 som en tusendel. Vilket tal i kubik blir en tusendel?', 0.1)

    K(I, 1, p(r'Lös ekvationen \(2x^3=-128\).'),
      [li('Dela båda leden med 2', mt(r'x^3=-64')),
       li(UDDA, mt(r'x=\sqrt[3]{-64}=-4'))],
      r'\(x=-4\)', 'Få potensen ensam först. Kan en udda potens vara negativ?', -4)

    K(I, 1, p(r'Lös ekvationen \(x^4=625\).'),
      [li(JAMN, mt(r'x=\pm\sqrt[4]{625}')),
       li(r'\(5^4=625\)', mt(r'x=-5\quad\text{eller}\quad x=5'))],
      r'\(x=-5\) eller \(x=5\)', 'Exponenten är jämn, så det finns två lösningar. Vilket positivt tal upphöjt till 4 blir 625?', [-5, 5],
      mangd='x')

    K(S, 1, p(r'Lös ekvationen \((x-5)^3=27\).'),
      [li(UDDA + r', med \(x-5\) som bas', mt(r'x-5=\sqrt[3]{27}=3')),
       li(r'Lös ut \(x\)', mt(r'x=8'))],
      r'\(x=8\)', r'Se parentesen \(x-5\) som en enda okänd. Vilket tal i kubik blir 27?', 8)

    K(I, 1, p('En kvadratisk matta har arean 2,25 m². Hur lång är mattans sida?'),
      [li(r'Kvadratens area: \(A=s^2\)', mt(r's^2=2{,}25')),
       li(r'Sidan är positiv, så bara den positiva roten gäller: \(1{,}5^2=2{,}25\)', mt(r's=\sqrt{2{,}25}=1{,}5'))],
      'Sidan är 1,5 m.', 'Ställ upp en ekvation för arean. Vilket positivt tal har kvadraten 2,25?', 1.5, enhet='m')

    r = '1'
    K(I, 1, p(r'Hur många reella lösningar har ekvationen \(x^3=-5\)?'),
      [li(UDDA, mt(r'x=\sqrt[3]{-5}')),
       li('En udda potens av ett negativt tal är negativ', p(r'Därför finns det precis en lösning, och den är negativ: \(x\approx-1{,}71\).'))],
      'Ekvationen har en reell lösning.', 'Är exponenten udda eller jämn? Kan ett tal i kubik bli negativt?', r, fmt='text', formaga=('begrepp',),
      alt=[('0', 'Ett negativt tal i kubik är negativt, till exempel \\((-2)^3=-8\\). Därför finns det en lösning.'),
           (r, None),
           ('2', 'Två lösningar får man vid jämn exponent och positivt högerled. Här är exponenten udda.'),
           ('3', 'Exponenten 3 betyder inte tre lösningar. En udda potensekvation har en lösning.')])

    K(I, 1, p(r'Lös ekvationen \(x^{1/2}=11\).'),
      [li(r'\(x^{1/2}=\sqrt{x}\). Kvadrera båda leden', mt(r'\left(x^{1/2}\right)^2=11^2')),
       li('Beräkna', mt(r'x=121'))],
      r'\(x=121\)', r'Exponenten \(\frac12\) betyder kvadratrot. Hur blir du av med en kvadratrot?', 121)

    K(I, 1, p('En kubformad låda har volymen 27 dm³. Hur lång är lådans kant?'),
      [li(KUB, mt(r's^3=27')),
       li(UDDA, mt(r's=\sqrt[3]{27}=3'))],
      'Kanten är 3 dm.', 'Ställ upp en ekvation för volymen. Vilket tal i kubik blir 27?', 3, enhet='dm')

    K(S, 1, p(r'Lös ekvationen \((x+1)^2=36\).'),
      [li(JAMN + r', med \(x+1\) som bas', mt(r'x+1=6\quad\text{eller}\quad x+1=-6')),
       li(r'Lös ut \(x\) i båda fallen', mt(r'x=5\quad\text{eller}\quad x=-7'))],
      r'\(x=5\) eller \(x=-7\)', r'Parentesen \(x+1\) kan vara antingen 6 eller \(-6\). Glöm inte den negativa roten.', [5, -7], mangd='x')

    K(I, 1, p(r'Lös ekvationen \(x^2=0{,}49\).'),
      [li(JAMN, mt(r'x=\pm\sqrt{0{,}49}')),
       li(r'\(0{,}7^2=0{,}49\)', mt(r'x=-0{,}7\quad\text{eller}\quad x=0{,}7'))],
      r'\(x=-0{,}7\) eller \(x=0{,}7\)', 'Vilket tal har kvadraten 49? Var hamnar decimalkommat?', [-0.7, 0.7], mangd='x')

    # ================================================================== nivå 2
    K(I, 2, p(r'Lös ekvationen \(5x^2=180\).'),
      [li('Dela båda leden med 5', mt(r'x^2=36')),
       li(JAMN, mt(r'x=-6\quad\text{eller}\quad x=6'))],
      r'\(x=-6\) eller \(x=6\)', 'Få potensen ensam genom att dela med 5. Hur många lösningar har en jämn potensekvation?', [-6, 6], mangd='x')

    K(I, 2, p(r'Lös ekvationen \(x^3=50\).'),
      [li(UDDA, mt(r'x=\sqrt[3]{50}=50^{1/3}')),
       li('Beräkna med räknare', mt(r'x\approx3{,}68'))],
      r'\(x\approx3{,}68\)', r'Exponenten är udda. Skriv lösningen som en rot eller som \(50^{1/3}\) och räkna ut den.', 50 ** (1 / 3), mr=True)

    K(I, 2, p(r'Lös ekvationen \(2x^5=400\).'),
      [li('Dela båda leden med 2', mt(r'x^5=200')),
       li(UDDA, mt(r'x=200^{1/5}\approx2{,}89'))],
      r'\(x\approx2{,}89\)', 'Få potensen ensam först. Vilken exponent ska du upphöja båda leden till?', 200 ** 0.2, mr=True)

    K(S, 2, p(r'Lös ekvationen \(2(x-3)^2=50\).'),
      [li('Dela båda leden med 2', mt(r'(x-3)^2=25')),
       li(JAMN + r', med \(x-3\) som bas', mt(r'x-3=5\quad\text{eller}\quad x-3=-5')),
       li(r'Lös ut \(x\)', mt(r'x=8\quad\text{eller}\quad x=-2'))],
      r'\(x=8\) eller \(x=-2\)', r'Dela med 2 först. Vilka två värden kan parentesen \(x-3\) ha?', [8, -2], mangd='x')

    K(I, 2, p(r'Lös ekvationen \(x^{2/3}=25\), där \(x\gt0\).'),
      [li(r'Upphöj båda leden till \(\frac32\), eftersom \(\frac23\cdot\frac32=1\)', mt(r'x=25^{3/2}')),
       li(r'\(25^{3/2}=\left(\sqrt{25}\right)^3\)', mt(r'x=5^3=125'))],
      r'\(x=125\)', r'Vilket tal ska exponenten \(\frac23\) multipliceras med för att bli 1?', 125)

    K(I, 2, p('Ett sparkonto växer från 10 000 kr till 14 641 kr på 4 år. Räntan är lika stor varje år. Bestäm den årliga förändringsfaktorn.'),
      [li(FF, mt(r'10\,000\cdot a^4=14\,641')),
       li('Dela med 10 000', mt(r'a^4=1{,}4641')),
       li(r'\(a\) är positiv: \(a=1{,}4641^{1/4}\)', mt(r'a=1{,}1'))],
      'Förändringsfaktorn är 1,1.', 'Ställ upp en ekvation med förändringsfaktorn a upphöjd till antalet år.', 1.1, mr=True,
      formaga=('procedur', 'modellering'))
    assert abs(1.1 ** 4 - 1.4641) < 1e-12

    K(I, 2, p(r'Ett klot har volymen \(288\pi\) cm³. Bestäm klotets radie.'),
      [li(KLOT, mt(r'\frac{4\pi r^3}{3}=288\pi')),
       li(r'Multiplicera med 3 och dela med \(4\pi\)', mt(r'r^3=\frac{3\cdot288}{4}=216')),
       li(UDDA, mt(r'r=\sqrt[3]{216}=6'))],
      'Radien är 6 cm.', r'Ställ upp formeln för klotets volym. Vad händer med \(\pi\) när du löser ut \(r^3\)?', 6, enhet='cm')

    K(S, 2, p(r'Lös ekvationen \((2x-1)^2=81\).'),
      [li(JAMN + r', med \(2x-1\) som bas', mt(r'2x-1=9\quad\text{eller}\quad 2x-1=-9')),
       li(r'Lös ut \(x\)', al(r'2x=10\quad\Rightarrow\quad x=5', r'2x=-8\quad\Rightarrow\quad x=-4'))],
      r'\(x=5\) eller \(x=-4\)', r'Parentesen kan vara 9 eller \(-9\). Lös två enkla ekvationer.', [5, -4], mangd='x')

    K(I, 2, p(r'Lös ekvationen \(x^3+10=-115\).'),
      [li('Subtrahera 10 från båda leden', mt(r'x^3=-125')),
       li(UDDA, mt(r'x=\sqrt[3]{-125}=-5'))],
      r'\(x=-5\)', 'Få potensen ensam först. Vilket tal i kubik blir −125?', -5)

    K(I, 2, p('En kubformad vattentank rymmer 3 liter. Hur lång är tankens kant i cm?'),
      [li(r'Samma enhet: \(3\text{ liter}=3\,000\text{ cm}^3\). ' + KUB, mt(r's^3=3\,000')),
       li(UDDA, mt(r's=3\,000^{1/3}\approx14{,}4'))],
      'Kanten är cirka 14,4 cm.', 'En liter är en kubikdecimeter, och det är 1 000 cm³. Ställ upp en ekvation för volymen.', 3000 ** (1 / 3), mr=True,
      enhet='cm', formaga=('procedur', 'modellering'))

    # ================================================================== nivå 3
    K(S, 3, p(r'Lös ekvationen \(\left(x^2-13\right)^2=144\).'),
      [li(JAMN + r', med \(x^2-13\) som bas', mt(r'x^2-13=12\quad\text{eller}\quad x^2-13=-12')),
       li(r'Lös ut \(x^2\)', mt(r'x^2=25\quad\text{eller}\quad x^2=1')),
       li('Båda har två lösningar', mt(r'x=\pm5\quad\text{eller}\quad x=\pm1'))],
      r'\(x=-5\), \(x=-1\), \(x=1\) eller \(x=5\)', r'Parentesen kan vara 12 eller \(-12\). Varje fall ger en ny ekvation med \(x^2\).',
      [-5, -1, 1, 5], mangd='x', formaga=('procedur', 'problemlösning'))

    K(I, 3, p(r'Lös ekvationen \(x^5=9x^3\).'),
      [li(r'Samla allt i ett led och bryt ut \(x^3\)', mt(r'x^5-9x^3=x^3\left(x^2-9\right)=0')),
       li(r'Nollproduktmetoden: \(x^3=0\) eller \(x^2=9\)', mt(r'x=0\quad\text{eller}\quad x=\pm3'))],
      r'\(x=-3\), \(x=0\) eller \(x=3\)', r'Dela inte med \(x^3\), för då försvinner en lösning. Bryt ut i stället.', [-3, 0, 3], mangd='x',
      formaga=('procedur', 'begrepp'))

    r25 = (3 * 500 / (4 * math.pi)) ** (1 / 3)
    K(I, 3, p('En klotformad vattenbehållare rymmer 500 m³. Bestäm behållarens radie.'),
      [li(KLOT, mt(r'\frac{4\pi r^3}{3}=500')),
       li(r'Lös ut \(r^3\)', mt(r'r^3=\frac{3\cdot500}{4\pi}\approx119{,}4')),
       li(UDDA, mt(r'r\approx119{,}4^{1/3}\approx4{,}92'))],
      'Radien är cirka 4,92 m.', r'Ställ upp formeln för klotets volym. Lös ut \(r^3\) innan du tar kubikroten.', r25, mr=True, enhet='m',
      formaga=('procedur', 'modellering'))

    a26 = 0.6 ** 0.2
    K(I, 3, p('Värdet på en maskin minskar från 200 000 kr till 120 000 kr på 5 år. Värdet minskar med lika många procent varje år. '
              'Med hur många procent minskar värdet per år?'),
      [li(FF, al(r'200\,000\cdot a^5=120\,000', r'a^5=0{,}6')),
       li(r'\(a\) är positiv', mt(r'a=0{,}6^{1/5}\approx0{,}9029')),
       li('Förändringsfaktorn är mindre än 1. Minskningen i procent', mt(r'1-0{,}9029=0{,}0971\approx9{,}7\,\%'))],
      'Värdet minskar med cirka 9,7 % per år.', 'Bestäm först förändringsfaktorn. Hur många procent minskning motsvarar den?', (1 - a26) * 100,
      mr=True, enhet='%', formaga=('procedur', 'modellering'))

    q = K(S, 3, p(r'Ekvationen \((x-a)^2=k\) har lösningarna \(x=-2\) och \(x=12\). Bestäm \(a\) och \(k\).'),
          [li(JAMN, p(r'Lösningarna är \(x=a\pm\sqrt{k}\). De ligger lika långt från \(a\) på var sin sida.')),
           li(r'\(a\) ligger mitt emellan lösningarna', mt(r'a=\frac{-2+12}{2}=5')),
           li(r'Avståndet till lösningarna är \(\sqrt k\)', mt(r'\sqrt k=12-5=7\quad\Rightarrow\quad k=49'))],
          r'\(a=5\) och \(k=49\)', r'Lösningarna är \(a+\sqrt k\) och \(a-\sqrt k\). Var ligger \(a\) i förhållande till dem?', [5, 49],
          formaga=('problemlösning', 'begrepp'))
    ordnad(q, [5, 49], ['a', 'k'])
    assert (-2 - 5) ** 2 == 49 and (12 - 5) ** 2 == 49

    # ================================================================== nivå 4
    f28 = 1.5 ** (1 / 3)
    K(I, 4, p('En kub görs större så att volymen ökar med 50 %. Med hur många procent ökar kantens längd?'),
      [li(r'Kalla den gamla kanten \(s\) och den nya \(ks\). ' + KUB, mt(r'(ks)^3=1{,}5\cdot s^3')),
       li(r'Dela med \(s^3\)', mt(r'k^3=1{,}5')),
       li(UDDA, mt(r'k=1{,}5^{1/3}\approx1{,}1447')),
       li(r'Kanten blir 1,1447 gånger så lång', p('Det är en ökning med cirka 14,5 %.'))],
      'Kanten ökar med cirka 14,5 %.', r'Kalla den nya kanten \(k\) gånger den gamla. Hur många gånger större blir då volymen?', (f28 - 1) * 100,
      mr=True, enhet='%', formaga=('problemlösning', 'modellering'))

    K(S, 4, p(r'Lös ekvationen \(2(x-1)^4-30=132\).'),
      [li('Få potensen ensam', al(r'2(x-1)^4=162', r'(x-1)^4=81')),
       li(JAMN + r', med \(x-1\) som bas', mt(r'x-1=3\quad\text{eller}\quad x-1=-3')),
       li(r'Lös ut \(x\)', mt(r'x=4\quad\text{eller}\quad x=-2'))],
      r'\(x=4\) eller \(x=-2\)', r'Få \((x-1)^4\) ensam steg för steg. Exponenten är jämn, så parentesen kan vara positiv eller negativ.',
      [4, -2], mangd='x', formaga=('procedur', 'problemlösning'))

    r30 = (3 * 8000 / (4 * math.pi)) ** (1 / 3)
    K(I, 4, p('En kub har kanten 20 cm. Ett klot har samma volym som kuben. Bestäm klotets radie.'),
      [li(KUB, mt(r'V=20^3=8\,000\text{ cm}^3')),
       li(KLOT, al(r'\frac{4\pi r^3}{3}=8\,000', r'r^3=\frac{3\cdot8\,000}{4\pi}\approx1\,909{,}9')),
       li(UDDA, mt(r'r\approx1\,909{,}9^{1/3}\approx12{,}4'))],
      'Radien är cirka 12,4 cm.', r'Räkna ut kubens volym. Sätt den lika med klotets volym och lös ut \(r^3\).', r30, mr=True, enhet='cm',
      formaga=('problemlösning', 'modellering'))

    # ================================================================== nivå 5
    K(S, 5, p(r'Lös ekvationen \(x^6-9x^3+8=0\).'),
      [li(r'Sätt \(t=x^3\). Då är \(x^6=t^2\)', mt(r't^2-9t+8=0')),
       li(r'pq-formeln: \(t=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)', al(r't=4{,}5\pm\sqrt{20{,}25-8}', r't=4{,}5\pm3{,}5')),
       li(r'Tillbaka till \(x\): ' + UDDA, mt(r'x^3=1\Rightarrow x=1,\qquad x^3=8\Rightarrow x=2'))],
      r'\(x=1\) eller \(x=2\)', r'Skriv \(x^6\) som \(\left(x^3\right)^2\). Vilken ekvation får du om du kallar \(x^3\) för \(t\)?', [1, 2], mangd='x',
      formaga=('problemlösning', 'procedur'))

    K(S, 5, p(r'Lös ekvationen \(\left(x^2-2x\right)^2=9\).'),
      [li(JAMN + r', med \(x^2-2x\) som bas', mt(r'x^2-2x=3\quad\text{eller}\quad x^2-2x=-3')),
       li(r'Första fallet med pq-formeln: \(x^2-2x-3=0\)', mt(r'x=1\pm\sqrt{1+3}=1\pm2\quad\Rightarrow\quad x=3\ \text{eller}\ x=-1')),
       li(r'Andra fallet: \(x^2-2x+3=0\)', mt(r'x=1\pm\sqrt{1-3}=1\pm\sqrt{-2}')),
       li('Roten ur ett negativt tal är inte reell', p('Det andra fallet ger inga reella lösningar.'))],
      r'\(x=-1\) eller \(x=3\)', r'Parentesen kan vara 3 eller \(-3\). Lös båda andragradsekvationerna och pröva om de har reella lösningar.',
      [3, -1], mangd='x', formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
