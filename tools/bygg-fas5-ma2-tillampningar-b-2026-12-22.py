r"""Kvalitetslyft fas 5, Ma2c: andragradsekvationer_tillampningar, andra delen 2.289–6.19 (16 uppgifter, 2026-12-22).

Faciten i 2.292, 2.501, 2.503 och 2.704 var löpande stycken med pq-formeln i fet stil och ⇒. Delkortsuppgifterna
2.706, 2.709, 2.716 och 2.717 hade stycken utan rubriker, ”ungefär” i svaren och x i ledtrådarna utan
matematikläge. Pq-uppgifterna hade aligned-block och rubriker som ”Beräkna båda rötterna”. Nu har varje modell
ett eget steg, och den förkastade roten prövas mot situationen. 2.292 löses med kvadratkomplettering och 2.503
med sambandet mellan rötter och koefficienter, så att uppgifterna med samma ekvation inte får samma facit. 2.569
är redan skriven enligt mallen och ingår inte. Svaren är omräknade; 2.717 a anger nu två decimaler som
kgInstruktion kräver.

Kör: python3 tools/bygg-fas5-ma2-tillampningar-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsekvationer_tillampningar'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def pq(p_, q_, halv, *rader):
    """Två steg som de äldre pq-testerna kräver: formeln med p och q, sedan insättningen."""
    return [li(PQR, p(rf'Här är \(p={p_}\) och \(q={q_}\).')),
            li(rf'Sätt in p och q: \(-\frac{{p}}{{2}}={halv}\)', *[mt(r) for r in rader])]


def u_2_289(g):
    return en(
        [li(r'Halva omkretsen: \(x+y=15\)', p(r'Låt sidorna vara \(x\) och \(15-x\) cm.')),
         li(r'Rektangelns area: \(x(15-x)=44\)', mt(r'15x-x^2=44'), mt(r'x^2-15x+44=0')),
         *pq('-15', '44', r'7{,}5', r'x=7{,}5\pm\sqrt{56{,}25-44}', r'x=7{,}5\pm\sqrt{12{,}25}', r'x=7{,}5\pm3{,}5'),
         li(r'Rötterna 11 och 4 är rektangelns två sidor', p(r'\(x=11\) ger den andra sidan 4 cm, och \(x=4\) ger 11 cm.'),
            mt(r'4\cdot11=44'), mt(r'2\cdot(4+11)=30'))],
        'Sidorna är 4 cm och 11 cm.',
        ledtrad=r'Två olika sidor tillsammans är halva omkretsen. Kalla den ena \(x\).')


def u_2_290(g):
    return en(
        [li(r'Halva omkretsen: måtten är \(x\) och \(23-x\)', p('Två olika sidor tillsammans är 23 cm.')),
         li(r'Den minskade arean: \((x-2)(23-x-2)=78\)', mt(r'(x-2)(21-x)=78'), mt(r'-x^2+23x-42=78'),
            mt(r'x^2-23x+120=0')),
         *pq('-23', '120', r'11{,}5', r'x=11{,}5\pm\sqrt{132{,}25-120}', r'x=11{,}5\pm\sqrt{12{,}25}',
             r'x=11{,}5\pm3{,}5'),
         li(r'Rötterna 15 och 8 är fotografiets mått',
            p(r'Båda är större än 2, så de minskade måtten 13 cm och 6 cm är positiva.'), mt(r'13\cdot6=78'),
            mt(r'2\cdot(8+15)=46'))],
        'Fotografiet är 8 cm × 15 cm.',
        ledtrad=r'Omkretsen ger \(x+y=23\). Ersätt \(y\) med \(23-x\) i uttrycket för den minskade arean.')


def u_2_291(g):
    return en(
        [li(r'Summan 17: talen är \(x\) och \(17-x\)', p(r'Låt det ena talet vara \(x\).')),
         li(r'Produkten 60: \(x(17-x)=60\)', mt(r'17x-x^2=60'), mt(r'x^2-17x+60=0')),
         *pq('-17', '60', r'8{,}5', r'x=8{,}5\pm\sqrt{72{,}25-60}', r'x=8{,}5\pm\sqrt{12{,}25}', r'x=8{,}5\pm3{,}5'),
         li(r'Rötterna 12 och 5 ger samma talpar', p(r'Är det ena talet 12 är det andra \(17-12=5\), och tvärtom.'),
            mt(r'5+12=17'), mt(r'5\cdot12=60'))],
        'Talen är 5 och 12.')


def u_2_292(g):
    return en(
        [li(r'Skyltens area: \((x-1)(x+3)=77\)', mt(r'x^2+3x-x-3=77'), mt(r'x^2+2x=80')),
         li(r'Kvadratkomplettering: lägg till \(1\) i båda leden', mt(r'x^2+2x+1=81'), mt(r'(x+1)^2=81')),
         li(r'Två fall: \(x+1=9\) eller \(x+1=-9\)', mt(r'x=8'), mt(r'x=-10'),
            p(r'\(x=-10\) ger bredden \(-11\) cm, som är omöjlig.')),
         li(r'Måtten med \(x=8\)', p(r'Bredden är \(8-1=7\) cm och längden \(8+3=11\) cm.'), mt(r'7\cdot11=77'))],
        'Skylten är 7 cm × 11 cm.',
        ledtrad=r'Multiplicera ut \((x-1)(x+3)=77\). Kvadratkomplettera eller använd pq-formeln.')


def u_2_342(g):
    return en(
        [li(r'Bredden är \(x\) cm och längden \(x+2\) cm', mt(r'x(x+2)=48'), mt(r'x^2+2x-48=0')),
         *pq('2', '-48', '-1', r'x=-1\pm\sqrt{1+48}', r'x=-1\pm7'),
         li(r'Två fall: \(x=6\) och \(x=-8\)', p(r'En sida kan inte vara negativ. Bredden är 6 cm och längden 8 cm.'),
            mt(r'6\cdot8=48'))],
        'Sidorna är 6 cm och 8 cm.',
        ledtrad=r'Kalla bredden \(x\). Längden är då \(x+2\). Lös areaekvationen och pröva vilken rot som kan vara en längd.')


def u_2_488(g):
    return en(
        [li(r'Figuren: den längre sidan är \(x\) cm och den kortare \(x-2\) cm',
            p(r'Den längre sidan är \(x\), så den kortare är 2 cm mindre.')),
         li(r'Rektangelns area: \(x(x-2)=48\)', mt(r'x^2-2x-48=0')),
         *pq('-2', '-48', '1', r'x=1\pm\sqrt{1+48}', r'x=1\pm7'),
         li(r'Två fall: \(x=8\) och \(x=-6\)',
            p(r'En sida kan inte vara negativ. Den längre sidan är 8 cm och den kortare \(8-2=6\) cm.'),
            mt(r'8\cdot6=48'))],
        'Sidorna är 6 cm och 8 cm.',
        ledtrad=r'I figuren är den längre sidan \(x\). Uttryck den kortare sidan med \(x\) och ställ upp areaekvationen.')


def u_2_501(g):
    return en(
        [li(r'Summan 18: talen är \(x\) och \(18-x\)', mt(r'x(18-x)=65'), mt(r'x^2-18x+65=0')),
         li(r'Pq-formeln med \(p=-18\) och \(q=65\)', mt(r'x=9\pm\sqrt{81-65}'), mt(r'x=9\pm4')),
         li(r'Rötterna 13 och 5 ger samma talpar', mt(r'5+13=18'), mt(r'5\cdot13=65'))],
        'Talen är 5 och 13.',
        ledtrad=r'Låt det ena talet vara \(x\) och det andra \(18-x\). Använd produkten.')


def u_2_502(g):
    return en(
        [li(r'Summan 13: talen är \(x\) och \(13-x\)', mt(r'x(13-x)=30'), mt(r'x^2-13x+30=0')),
         *pq('-13', '30', r'6{,}5', r'x=6{,}5\pm\sqrt{42{,}25-30}', r'x=6{,}5\pm\sqrt{12{,}25}', r'x=6{,}5\pm3{,}5'),
         li(r'Rötterna 10 och 3 ger samma talpar', mt(r'3+10=13'), mt(r'3\cdot10=30'))],
        'Talen är 3 och 10.',
        ledtrad=r'Låt det ena talet vara \(x\) och det andra \(13-x\).')


def u_2_503(g):
    return en(
        [li(r'Summa och produkt av sidorna: \(x+y=13\) och \(xy=36\)',
            p('Halva omkretsen är 13 cm och arean 36 cm².')),
         li(r'Sidorna är rötterna till \(t^2-13t+36=0\)',
            p(r'En ekvation \(t^2+pt+q=0\) med rötterna \(x\) och \(y\) har \(p=-(x+y)\) och \(q=xy\).')),
         li(r'Pq-formeln med \(p=-13\) och \(q=36\)', mt(r't=6{,}5\pm\sqrt{42{,}25-36}'), mt(r't=6{,}5\pm\sqrt{6{,}25}'),
            mt(r't=6{,}5\pm2{,}5')),
         li(r'Rötterna 9 och 4 är sidorna', mt(r'4\cdot9=36'), mt(r'2\cdot(4+9)=26'))],
        'Sidorna är 4 cm och 9 cm.',
        ledtrad=r'Omkretsen ger \(x+y=13\) och arean \(xy=36\). Vilken andragradsekvation har rötterna \(x\) och \(y\)?')


def u_2_570(g):
    return en(
        [li(r'Rektangelns area: \(x(x+3)=40\)', mt(r'x^2+3x-40=0')),
         *pq('3', '-40', r'-1{,}5', r'x=-1{,}5\pm\sqrt{2{,}25+40}', r'x=-1{,}5\pm\sqrt{42{,}25}', r'x=-1{,}5\pm6{,}5'),
         li(r'Två fall: \(x=5\) och \(x=-8\)',
            p(r'En sida kan inte vara negativ. Den kortare sidan är 5 cm och den längre \(5+3=8\) cm.'), mt(r'5\cdot8=40'))],
        'Den kortare sidan är 5 cm.',
        ledtrad=r'Sätt \(x(x+3)\) lika med 40 och pröva vilken rot som kan vara en längd.')


def u_2_704(g):
    return en(
        [li(r'Gången ökar båda måtten med \(2x\)', p(r'Yttermåtten blir \(14+2x\) och \(8+2x\) m.')),
         li(r'Hela ytan: \((14+2x)(8+2x)=180\)', mt(r'112+28x+16x+4x^2=180'), mt(r'4x^2+44x-68=0')),
         li(r'Dela med 4 så att \(x^2\) får koefficienten 1', mt(r'x^2+11x-17=0')),
         li(r'Pq-formeln med \(p=11\) och \(q=-17\)', mt(r'x=-5{,}5\pm\sqrt{30{,}25+17}'), mt(r'x=-5{,}5\pm\sqrt{47{,}25}'),
            mt(r'x\approx-5{,}5\pm6{,}874')),
         li(r'Den positiva roten \(x\approx1{,}37\)',
            p(r'Den andra roten är negativ. I GeoGebra skär \(y=(14+2x)(8+2x)\) linjen \(y=180\) i \(x\approx1{,}37\).'),
            mt(r'16{,}74\cdot10{,}74\approx180'))],
        'Gången är cirka 1,37 m bred.',
        ledtrad=r'Gången ligger på båda sidor, så yttermåtten blir \(14+2x\) och \(8+2x\).')


def u_6_19(g):
    return en(
        [li(r'Gången minskar båda innermåtten med \(2x\)',
            p(r'Innermåtten blir \(24-2x\) och \(18-2x\) m. De måste vara positiva, så \(0\lt x\lt9\).')),
         li(r'Inre ytan: \((24-2x)(18-2x)=280\)', mt(r'432-84x+4x^2=280'), mt(r'4x^2-84x+152=0'),
            mt(r'x^2-21x+38=0')),
         *pq('-21', '38', r'10{,}5', r'x=10{,}5\pm\sqrt{110{,}25-38}', r'x=10{,}5\pm\sqrt{72{,}25}',
             r'x=10{,}5\pm8{,}5'),
         li(r'Två fall: \(x=19\) och \(x=2\)',
            p(r'\(x=19\) är större än 9 och ryms inte. Med \(x=2\) blir innermåtten 20 m och 14 m.'), mt(r'20\cdot14=280'))],
        'Gången är 2 m bred.',
        ledtrad=r'Den inre rektangeln har måtten \(24-2x\) och \(18-2x\).')


def u_2_706(g):
    a = [li(r'Den synliga delen: \(20-2x\) och \(14-2x\)', p(r'Ramen täcker \(x\) cm vid varje kant.')),
         li(r'Synlig area: \((20-2x)(14-2x)=160\)', mt(r'280-68x+4x^2=160'), mt(r'4x^2-68x+120=0'), mt(r'x^2-17x+30=0')),
         li(r'Pq-formeln med \(p=-17\) och \(q=30\)', mt(r'x=8{,}5\pm\sqrt{72{,}25-30}'), mt(r'x=8{,}5\pm6{,}5')),
         li(r'Ramen måste vara smalare än \(7\) cm',
            p(r'Affischen är 14 cm hög, så \(14-2x\gt0\). Det ger \(x\lt7\), och bara \(x=2\) uppfyller villkoret.'),
            mt(r'16\cdot10=160'))]
    b = [li(r'Den större roten \(x=15\) i siduttrycken', mt(r'20-2\cdot15=-10'), mt(r'14-2\cdot15=-16')),
         li(r'Produkten blir rätt men sidorna är negativa',
            p(r'\((-10)\cdot(-16)=160\), så \(x=15\) löser ekvationen. En sida kan inte vara \(-10\) cm.')),
         li(r'Modellen gäller bara för \(0\lt x\lt7\)', p('En lösning till ekvationen måste också passa situationen.'))]
    return delf(g, (a, 'Ramens bredd är 2 cm.',
                    r'Varje synlig sida minskar med \(2x\). Ställ upp ekvationen för den synliga arean.'),
                (b, 'Den större lösningen ger negativa sidlängder.',
                 r'Sätt in den större roten i \(20-2x\) och \(14-2x\).'))


def u_2_709(g):
    a = [li(r'Kalla kateterna \(a\) och \(b\) och hypotenusan \(c\)', mt(r'\frac{ab}{2}=30'), mt(r'ab=60'),
            mt(r'a+b+c=30')),
         li(r'Pythagoras sats: \(a^2+b^2=c^2\)', p(r'Sätt \(s=a+b\). Då är \(c=30-s\).'),
            mt(r'a^2+b^2=(a+b)^2-2ab'), mt(r'c^2=s^2-120')),
         li(r'Sätt in \(c=30-s\)', mt(r'(30-s)^2=s^2-120'), mt(r'900-60s=-120'), mt(r's=17')),
         li(r'Kateterna har summan 17 och produkten 60', mt(r'u^2-17u+60=0'), mt(r'u=8{,}5\pm\sqrt{72{,}25-60}'),
            mt(r'u=8{,}5\pm3{,}5')),
         li(r'Hypotenusan \(c=30-17=13\)', mt(r'5^2+12^2=169=13^2'), mt(r'\frac{5\cdot12}{2}=30'))]
    b = [li(r'Areaskala \(=\) längdskala\(^2\)', mt(r'\frac{45}{30}=1{,}5'), p(r'Längdskalan är \(\sqrt{1{,}5}\).')),
         li('Bandet växer med längdskalan', mt(r'30\cdot\sqrt{1{,}5}\approx36{,}74'),
            p('Att multiplicera bandet med 1,5 ger för mycket, eftersom 1,5 är areaskalan.'))]
    return delf(g, (a, '5 m, 12 m och 13 m.',
                    r'Arean ger \(ab=60\). Kalla \(a+b=s\) och använd \(a^2+b^2=(a+b)^2-2ab\) i Pythagoras sats.'),
                (b, 'Det behövs cirka 36,74 m band.',
                 'Areaskalan är längdskalan i kvadrat. Bandet växer med längdskalan.'))


def u_2_716(g):
    a = [li(r'Pris per person före och efter: \(\frac{3000}{n}\) och \(\frac{3000}{n-4}\)',
            p(r'Låt \(n\) vara antalet anmälda från början, \(n\gt4\).'), mt(r'\frac{3000}{n-4}-\frac{3000}{n}=25')),
         li(r'Multiplicera båda leden med \(n(n-4)\)', mt(r'3000n-3000(n-4)'), mt(r'=25n(n-4)'), mt(r'12000=25n(n-4)'),
            mt(r'n^2-4n-480=0')),
         li(r'Pq-formeln med \(p=-4\) och \(q=-480\)', mt(r'n=2\pm\sqrt{4+480}'), mt(r'n=2\pm22')),
         li(r'Antalet måste vara positivt: \(n=24\)', p(r'\(n=-20\) kan inte vara ett antal personer.'),
            mt(r'\frac{3000}{24}=125'), mt(r'\frac{3000}{20}=150'))]
    b = [li(r'Högsta pris: \(125+20=145\) kr', p('Med alla 24 anmälda kostar middagen 125 kr per person.')),
         li(r'Antal som behövs: \(\frac{3000}{145}\approx20{,}7\)',
            p('Med 20 personer blir priset 150 kr, för mycket. Det krävs minst 21 personer.'),
            mt(r'\frac{3000}{21}\approx142{,}86')),
         li(r'Avhopp: \(24-21=3\)', p('Fyra avhopp ger 150 kr, som är 25 kr mer.'))]
    return delf(g, (a, '24 personer.',
                    r'Med \(n\) anmälda kostar middagen \(\frac{3000}{n}\) kr per person. Hur mycket blir det efter fyra avhopp?'),
                (b, 'Högst 3 personer.',
                 'Räkna ut det högsta tillåtna priset. Hur många måste vara kvar för att priset inte ska bli högre?'))


def u_2_717(g):
    a = [li(r'Lika area: \(a^2=\pi r^2\)', p(r'Kvadratens sida är \(a\) och cirkelns radie \(r\). Båda är positiva.'),
            mt(r'a=\sqrt{\pi}\,r')),
         li(r'Trådlängden: \(4a+2\pi r=40\)', mt(r'4\sqrt{\pi}\,r+2\pi r=40'), mt(r'r=\frac{40}{4\sqrt{\pi}+2\pi}'),
            mt(r'r\approx2{,}99')),
         li(r'Kvadratens sida: \(a=\sqrt{\pi}\,r\)', mt(r'a\approx1{,}7725\cdot2{,}9911'), mt(r'a\approx5{,}30'),
            p(r'Kontroll: \(4\cdot5{,}30+2\pi\cdot2{,}99\approx40\).'))]
    b = [li(r'Kvadraten av 20 cm tråd: \(a=5\)', mt(r'A=5^2=25')),
         li(r'Cirkeln av 20 cm tråd: \(2\pi r=20\)', mt(r'r=\frac{10}{\pi}'), mt(r'A=\pi\left(\frac{10}{\pi}\right)^2'),
            mt(r'A=\frac{100}{\pi}\approx31{,}83')),
         li(r'Procentuell skillnad mot kvadratens area', mt(r'\frac{31{,}83}{25}\approx1{,}273'),
            p('Lika lång tråd ger inte lika stor area. Cirkeln får störst area.'))]
    return delf(g, (a, 'Kvadratens sida är cirka 5,30 cm och cirkelns radie cirka 2,99 cm.',
                    r'Lika area ger ett samband mellan \(a\) och \(r\). Sätt in det i \(4a+2\pi r=40\).'),
                (b, 'Cirkelns area är cirka 27,3 % större än kvadratens.',
                 'Beräkna båda areorna när varje form får 20 cm tråd. Jämför med den mindre arean.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
