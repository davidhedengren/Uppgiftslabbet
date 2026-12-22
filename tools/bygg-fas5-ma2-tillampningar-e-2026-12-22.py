r"""Kvalitetslyft fas 5, Ma2c: andragradsekvationer_tillampningar, femte delen 2.1758–2.1773 (16 uppgifter, 2026-12-22).

Samma brister som i 2.1742–2.1757: aligned-block med flera led i samma ruta, ⇒ och \quad i raderna och
rubriker som ”Ställ upp och skriv i normalform”. Nu står en räkning per rad och roten som inte passar prövas
i ett eget steg. Metoderna varierar: 2.1760 och 2.1767 faktoriseras, 2.1763 löses med kvadratkomplettering
och 2.1765 med summa och produkt av kateterna. Svaren är omräknade och oförändrade. Med det är området klart.

Kör: python3 tools/bygg-fas5-ma2-tillampningar-e-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsekvationer_tillampningar'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1758(g):
    return en(
        [li(r'Antal diagonaler: \(\frac{n(n-3)}{2}=90\)', mt(r'n(n-3)=180'), mt(r'n^2-3n-180=0')),
         li(r'Pq-formeln med \(n\) som obekant, \(p=-3\) och \(q=-180\)', mt(r'n=1{,}5\pm\sqrt{2{,}25+180}'),
            mt(r'n=1{,}5\pm\sqrt{182{,}25}'), mt(r'n=1{,}5\pm13{,}5')),
         li(r'Två fall: \(n=15\) och \(n=-12\)',
            p(r'Ett antal hörn kan inte vara negativt. Kontroll: \(\frac{15\cdot12}{2}=90\).'))],
        'Månghörningen har 15 hörn.')


def u_2_1759(g):
    return en(
        [li(r'Gångarnas area: \(30x+20x-x^2\)',
            p('Rutan där gångarna korsar varandra ingår i båda gångarna och dras bort en gång.'),
            mt(r'50x-x^2=118{,}75'), mt(r'x^2-50x+118{,}75=0')),
         li(PQR, p(r'Här är \(p=-50\) och \(q=118{,}75\).'), mt(r'x=25\pm\sqrt{625-118{,}75}'),
            mt(r'x=25\pm\sqrt{506{,}25}'), mt(r'x=25\pm22{,}5')),
         li(r'Två fall: \(x=2{,}5\) och \(x=47{,}5\)',
            p(r'En gång kan inte vara 47,5 m bred när gräsmattan är 20 m bred. Kontroll: \(50\cdot2{,}5-2{,}5^2=118{,}75\).'))],
        'Gångarna är 2,5 m breda.')


def u_2_1760(g):
    return en(
        [li(r'Summan av talen 1 till \(n\): \(\frac{n(n+1)}{2}=105\)', mt(r'n(n+1)=210'), mt(r'n^2+n-210=0')),
         li(r'Faktorisera: två tal med summan \(1\) och produkten \(-210\)', p(r'Talen 15 och \(-14\) fungerar.'),
            mt(r'(n+15)(n-14)=0')),
         li(r'Nollproduktmetoden: \(n=14\) eller \(n=-15\)',
            p(r'Ett antal tal är positivt. Kontroll: \(\frac{14\cdot15}{2}=105\).'))],
        '14 tal ska adderas.',
        ledtrad=r'Sätt \(\frac{n(n+1)}{2}=105\) och multiplicera båda leden med 2. Vilka två heltal i följd har produkten 210?')


def u_2_1761(g):
    return en(
        [li(r'Bottens mått: \(30-2x\) och \(20-2x\)', p(r'En kvadrat med sidan \(x\) klipps bort i båda ändarna av varje sida.')),
         li(r'Bottens area: \((30-2x)(20-2x)=336\)', mt(r'600-100x+4x^2=336'), mt(r'4x^2-100x+264=0'),
            mt(r'x^2-25x+66=0')),
         li(PQR, p(r'Här är \(p=-25\) och \(q=66\).'), mt(r'x=12{,}5\pm\sqrt{156{,}25-66}'),
            mt(r'x=12{,}5\pm\sqrt{90{,}25}'), mt(r'x=12{,}5\pm9{,}5')),
         li(r'\(x=22\) går inte, eftersom \(20-2\cdot22\lt0\)',
            p(r'Med \(x=3\) blir botten \(30-6=24\) cm lång och \(20-6=14\) cm bred.'), mt(r'24\cdot14=336'))],
        'Botten är 24 cm lång och 14 cm bred.')


def u_2_1762(g):
    return en(
        [li(r'Båda rötterna löser \(x^2+4x-96=0\)', mt(r'8^2+4\cdot8-96=0'), mt(r'(-12)^2+4\cdot(-12)-96=0')),
         li(r'En bredd är positiv, så \(x=-12\) passar inte',
            p(r'Bara \(x=8\) kan vara en bredd. Ekvationen har två lösningar, men situationen har en.'))],
        'Bredden är 8 cm.')


def u_2_1763(g):
    return en(
        [li(r'Parallelltrapetsets area: \(A=\frac{(a+b)\cdot h}{2}\)', mt(r'\frac{(x+x+4)\cdot x}{2}=30'),
            mt(r'(x+2)x=30'), mt(r'x^2+2x=30')),
         li(r'Kvadratkomplettering: lägg till \(1\) i båda leden', mt(r'x^2+2x+1=31'), mt(r'(x+1)^2=31')),
         li(r'Två fall: \(x+1=\sqrt{31}\) eller \(x+1=-\sqrt{31}\)',
            p(r'\(x=-1-\sqrt{31}\) är negativ och kan inte vara en längd.'), mt(r'x=-1+\sqrt{31}'),
            mt(r'x\approx4{,}57'))],
        r'\(x=-1+\sqrt{31}\approx4{,}57\)',
        ledtrad=r'Använd \(A=\frac{(a+b)\cdot h}{2}\). Förenkla \(\frac{2x+4}{2}\) innan du multiplicerar med höjden.')


def u_2_1764(g):
    return en(
        [li(r'Restiden: \(t=\frac{s}{v}\)',
            p(r'Med farten \(v\) km/h tar resan \(\frac{240}{v}\) h, och med \(v+20\) km/h tar den \(\frac{240}{v+20}\) h.')),
         li('Den snabbare resan tar en timme kortare tid', mt(r'\frac{240}{v}-\frac{240}{v+20}=1')),
         li(r'Multiplicera båda leden med \(v(v+20)\)', mt(r'240(v+20)-240v'), mt(r'=v(v+20)'),
            mt(r'4800=v^2+20v'), mt(r'v^2+20v-4800=0')),
         li(r'Pq-formeln med \(v\) som obekant, \(p=20\) och \(q=-4800\)', mt(r'v=-10\pm\sqrt{100+4800}'),
            mt(r'v=-10\pm70')),
         li(r'Två fall: \(v=60\) och \(v=-80\)',
            p(r'En fart är positiv. Kontroll: \(\frac{240}{60}-\frac{240}{80}=4-3=1\).'))],
        'Tåget hade medelfarten 60 km/h.')


def u_2_1765(g):
    return en(
        [li(r'Kateternas summa: \(x+y=56-25=31\)', p(r'Kalla kateterna \(x\) och \(y\).')),
         li(r'Pythagoras sats: \(x^2+y^2=625\)', p(r'Kvadrera summan: \((x+y)^2=x^2+y^2+2xy\).'),
            mt(r'31^2=625+2xy'), mt(r'961=625+2xy'), mt(r'xy=168')),
         li(r'Kateterna är rötterna till \(t^2-31t+168=0\)',
            p('Summan av rötterna är 31 och produkten 168.'), mt(r't=15{,}5\pm\sqrt{240{,}25-168}'),
            mt(r't=15{,}5\pm8{,}5')),
         li(r'Kateterna 7 och 24', mt(r'7+24+25=56'), mt(r'7^2+24^2=49+576=625'))],
        'Kateterna är 7 cm och 24 cm.',
        ledtrad=r'Omkretsen ger \(x+y\). Kvadrera summan och använd Pythagoras sats för att få produkten \(xy\).')


def u_2_1766(g):
    return en(
        [li(r'Antal biljetter vid priset \(x\) kr: \(400+10(80-x)\)', mt(r'400+800-10x=1200-10x')),
         li(r'Intäkten: \(x(1200-10x)=35\,000\)', mt(r'1200x-10x^2=35\,000'), mt(r'-10x^2+1200x-35\,000=0')),
         li(r'Dela med \(-10\) så att \(x^2\) får koefficienten 1', mt(r'x^2-120x+3500=0')),
         li(PQR, p(r'Här är \(p=-120\) och \(q=3500\).'), mt(r'x=60\pm\sqrt{3600-3500}'), mt(r'x=60\pm10')),
         li(r'Båda priserna fungerar', mt(r'50\cdot700=35\,000'), mt(r'70\cdot500=35\,000'))],
        'Priset 50 kr eller 70 kr ger intäkten 35 000 kr.')


def u_2_1767(g):
    return en(
        [li(r'Rektangelns sidor: \(x+3\) och \(x-2\)', mt(r'(x+3)(x-2)=104'), mt(r'x^2+x-6=104'),
            mt(r'x^2+x-110=0')),
         li(r'Faktorisera: två tal med summan \(1\) och produkten \(-110\)', p(r'Talen 11 och \(-10\) fungerar.'),
            mt(r'(x+11)(x-10)=0')),
         li(r'Nollproduktmetoden: \(x=10\) eller \(x=-11\)',
            p(r'Kvadratens sida är positiv, så \(x=10\). Sidorna blir \(10+3=13\) cm och \(10-2=8\) cm.'),
            mt(r'13\cdot8=104'))],
        'Rektangelns sidor är 13 cm och 8 cm.',
        ledtrad=r'Rektangelns sidor är \(x+3\) och \(x-2\). Multiplicera ut och skriv ekvationen som \(x^2+px+q=0\).')


def u_2_1768(g):
    return en(
        [li(r'Talen \(x\) och \(x+4\): \(x^2+(x+4)^2=106\)', mt(r'x^2+x^2+8x+16=106'), mt(r'2x^2+8x-90=0')),
         li(r'Dela med 2 så att \(x^2\) får koefficienten 1', mt(r'x^2+4x-45=0')),
         li(PQR, p(r'Här är \(p=4\) och \(q=-45\).'), mt(r'x=-2\pm\sqrt{4+45}'), mt(r'x=-2\pm7')),
         li(r'Två fall: \(x=5\) och \(x=-9\)',
            p(r'Talen ska vara positiva. Talen är 5 och 9, och \(25+81=106\).'))],
        'Talen är 5 och 9.')


def u_2_1769(g):
    return en(
        [li(r'Ut från muren \(x\) m, längs muren \(60-2x\) m',
            p(r'Två stängselsidor går ut från muren.'), mt(r'x(60-2x)=400'), mt(r'-2x^2+60x-400=0')),
         li(r'Dela med \(-2\) så att \(x^2\) får koefficienten 1', mt(r'x^2-30x+200=0')),
         li(PQR, p(r'Här är \(p=-30\) och \(q=200\).'), mt(r'x=15\pm\sqrt{225-200}'), mt(r'x=15\pm5')),
         li(r'Pröva \(x=10\) och \(x=20\) mot villkoret',
            p(r'\(x=10\) ger 40 m längs muren, och \(x=20\) ger 20 m. Bara \(x=10\) ger en längre sida längs muren.'),
            mt(r'10\cdot40=400'))],
        'Hagen ska vara 10 m ut från muren och 40 m längs muren.')


def u_2_1770(g):
    return en(
        [li(r'Andel av bassängen per timme: \(\frac{1}{x}\) och \(\frac{1}{x+5}\)',
            p(r'Den snabbare pumpen behöver \(x\) timmar.'), mt(r'\frac{1}{x}+\frac{1}{x+5}=\frac{1}{6}')),
         li(r'Multiplicera båda leden med \(6x(x+5)\)', mt(r'6(x+5)+6x=x(x+5)'), mt(r'12x+30=x^2+5x'),
            mt(r'x^2-7x-30=0')),
         li(PQR, p(r'Här är \(p=-7\) och \(q=-30\).'), mt(r'x=3{,}5\pm\sqrt{12{,}25+30}'), mt(r'x=3{,}5\pm6{,}5')),
         li(r'Två fall: \(x=10\) och \(x=-3\)', p('En tid är positiv. Den andra pumpen behöver 15 timmar.'),
            mt(r'\frac{1}{10}+\frac{1}{15}=\frac{3+2}{30}=\frac{1}{6}'))],
        'Den ena pumpen behöver 10 timmar och den andra 15 timmar.')


def u_2_1771(g):
    return en(
        [li(r'Pythagoras sats före och efter flytten: \(x^2+y^2=5^2\)',
            p(r'Foten står \(x\) m från väggen och toppen når \(y\) m upp.'), mt(r'x^2+y^2=25'),
            mt(r'(x+1)^2+(y-1)^2=25')),
         li('Utveckla den andra ekvationen och ersätt \\(x^2+y^2\\) med 25', mt(r'x^2+y^2+2x-2y+2=25'),
            mt(r'25+2x-2y+2=25'), mt(r'y=x+1')),
         li(r'Sätt in \(y=x+1\) i \(x^2+y^2=25\)', mt(r'x^2+(x+1)^2=25'), mt(r'2x^2+2x-24=0'), mt(r'x^2+x-12=0')),
         li(PQR, p(r'Här är \(p=1\) och \(q=-12\).'), mt(r'x=-0{,}5\pm\sqrt{0{,}25+12}'), mt(r'x=-0{,}5\pm3{,}5')),
         li(r'Avståndet är positivt: \(x=3\) och \(y=4\)', mt(r'3^2+4^2=25'), mt(r'4^2+3^2=25'))],
        'Foten står 3,0 m från väggen.')


def u_2_1772(g):
    return en(
        [li(r'Lösningarna \(r\) och \(3r\) ger faktorerna \((x-r)(x-3r)\)', mt(r'(x-r)(x-3r)=x^2-4rx+3r^2')),
         li(r'Jämför med \(x^2+px+12\)', mt(r'3r^2=12'), mt(r'p=-4r')),
         li(r'Kvadratrotsmetoden: \(r^2=4\) ger \(r=\pm2\)',
            p(r'\(r=2\) ger \(p=-8\), och \(r=-2\) ger \(p=8\).')),
         li(r'Lösningarna för \(p=-8\) och \(p=8\)',
            p(r'\(x^2-8x+12=0\) har lösningarna 2 och 6. \(x^2+8x+12=0\) har lösningarna \(-2\) och \(-6\).'))],
        r'\(p=-8\) eller \(p=8\)')


def u_2_1773(g):
    return en(
        [li(r'Den lilla rektangeln har sidorna \(1\) och \(x-1\)',
            p(r'Långsidan är 1 och kortsidan \(x-1\), eftersom \(x-1\lt1\).')),
         li('Samma förhållande mellan långsida och kortsida', mt(r'\frac{x}{1}=\frac{1}{x-1}'), mt(r'x(x-1)=1'),
            mt(r'x^2-x-1=0')),
         li(PQR, p(r'Här är \(p=-1\) och \(q=-1\).'), mt(r'x=0{,}5\pm\sqrt{0{,}25+1}'),
            mt(r'x=0{,}5\pm\sqrt{1{,}25}')),
         li(r'Längden är den positiva roten', mt(r'\sqrt{1{,}25}=\frac{\sqrt5}{2}'), mt(r'x=\frac{1+\sqrt5}{2}'),
            mt(r'x\approx1{,}618'))],
        r'\(x=\frac{1+\sqrt5}{2}\approx1{,}618\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
