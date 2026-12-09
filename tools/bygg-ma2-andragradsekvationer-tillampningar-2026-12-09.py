"""Påfyllnad Ma2 andragradsekvationer – tillämpningar (9 december 2026), omgång 15 i den löpande Ma2-påfyllnaden.

Området hade 43 kort, nästan alla om rektanglars area och omkrets eller ramar. Här läggs 32 handskrivna kort till
(nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2) med andra sammanhang: kvadratisk tomt, rund rabatt, kvadratens
diagonal, triangel och trapets, nollproduktmetoden, udda tal i följd, månghörningens diagonaler, summan 1 + 2 + … + n,
korsande gångar, öppen låda av kartong, tågresa, biljettpris och intäkt, pumpar, stege mot vägg, hage vid mur, rötter
där den ena är tre gånger den andra och en rektangel med samma form som sin rest. Alla svar räknas om här.
Logg: agent/MA2_ANDRAGRADSEKVATIONER_TILLAMPNINGAR_2026-12-09.md.

  python tools/bygg-ma2-andragradsekvationer-tillampningar-2026-12-09.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, svg, INK, BLA, ORA, GRA  # noqa: E402

G = Omgang('andragradsekvationer_tillampningar', 2, K2ABC, 'ma2 andragradsekvationer tillampningar 2026-12-09')
K = G.K
GEO, TAL = 'Andragradsekvationer i geometri', 'Talproblem och villkor'
PQ = r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'


def pq(p_, q_):
    d = (p_ / 2) ** 2 - q_
    assert d >= 0
    return sorted([-p_ / 2 - math.sqrt(d), -p_ / 2 + math.sqrt(d)])


def heltal(v):
    assert abs(v - round(v)) < 1e-9, v
    return int(round(v))


def t(x, y, s, size=14, anchor='middle', fill=INK, italic=False):
    st = ' font-style="italic"' if italic else ''
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}"{st}>'
            f'{s}</text>')


def fig_gangar():
    b = [f'<rect x="30" y="20" width="300" height="200" fill="#d9eed0" stroke="{INK}" stroke-width="2"/>',
         f'<rect x="168" y="20" width="24" height="200" fill="#efe3c6" stroke="{GRA}" stroke-width="1"/>',
         f'<rect x="30" y="108" width="300" height="24" fill="#efe3c6" stroke="{GRA}" stroke-width="1"/>',
         f'<rect x="168" y="108" width="24" height="24" fill="#efe3c6"/>',
         t(180, 244, '30 m'), t(340, 124, '20 m', anchor='start'),
         t(180, 14, 'x', italic=True), t(22, 125, 'x', anchor='end', italic=True)]
    return svg(390, 256, ''.join(b), 'En rektangulär gräsmatta med två lika breda gångar som korsar varandra mitt på')


def fig_hage():
    b = [f'<line x1="20" y1="34" x2="340" y2="34" stroke="{GRA}" stroke-width="8"/>',
         t(180, 22, 'mur', fill=GRA),
         f'<polyline points="80,38 80,150 280,150 280,38" fill="#eef6e9" stroke="{BLA}" stroke-width="3"/>',
         t(70, 99, 'x', anchor='end', italic=True), t(290, 99, 'x', anchor='start', italic=True),
         t(180, 172, '60 − 2<tspan font-style="italic">x</tspan>')]
    return svg(360, 190, ''.join(b), 'En rektangulär hage intill en mur med stängsel på tre sidor')


def fig_gyllene():
    b = [f'<rect x="30" y="30" width="291" height="180" fill="#fff" stroke="{INK}" stroke-width="2"/>',
         f'<rect x="30" y="30" width="180" height="180" fill="#e3eff7" stroke="{BLA}" stroke-width="2"/>',
         f'<rect x="210" y="30" width="111" height="180" fill="#fbeadb" stroke="{ORA}" stroke-width="2"/>',
         t(120, 125, 'kvadrat', fill=BLA), t(18, 125, '1', anchor='end'),
         t(175, 232, '<tspan font-style="italic">x</tspan>'), t(265, 22, '<tspan font-style="italic">x</tspan> − 1', fill=ORA),
         t(120, 22, '1')]
    return svg(350, 245, ''.join(b), 'En rektangel delad i en kvadrat och en mindre rektangel')


def bygg():
    # ================================================================== nivå 1
    K(GEO, 1, p('En kvadratisk tomt har arean 625 m². Hur lång är tomtens sida?'),
      [li(r'Kalla sidan \(x\) m: arean är \(x^2\)', mt(r'x^2=625')),
       li(r'Dra roten ur. En sida är positiv, så \(x=-25\) förkastas', mt(r'x=\sqrt{625}=25'))],
      'Tomtens sida är 25 m.', r'Kalla sidan \(x\) och ställ upp en ekvation för arean. Vilken lösning kan vara en längd?', 25, enhet='m')

    r = r'\(x(x+4)=45\)'
    K(TAL, 1, p(r'Ett tal multipliceras med ett tal som är 4 större. Produkten blir 45. Det första talet kallas \(x\). '
                r'Vilken ekvation beskriver situationen?'),
      [li(r'Det andra talet är \(x+4\)', p('Det är 4 större än det första talet.')),
       li(r'Produkten är \(x\cdot(x+4)\)', mt(r'x(x+4)=45'))],
      r, r'Skriv först det tal som är 4 större med hjälp av \(x\). Ska talen adderas eller multipliceras?', r, fmt='text',
      formaga=('modellering',),
      alt=[(r'\(x+(x+4)=45\)', 'Det är summan av talen. I uppgiften är det produkten som blir 45.'),
           (r'\(4x^2=45\)', r'Det betyder att \(x^2\) multipliceras med 4. Det andra talet är \(x+4\), inte \(4x\).'),
           (r, None),
           (r'\(x^2+4=45\)', r'Då adderas 4 efter kvadreringen. Hela talet \(x+4\) ska multipliceras med \(x\).')])

    K(GEO, 1, p(r'En rund rabatt har arean \(121\pi\) m². Bestäm rabattens radie.'),
      [li(r'Cirkelns area: \(A=\pi r^2\)', mt(r'\pi r^2=121\pi')),
       li(r'Dela med \(\pi\) och dra roten ur. Radien är positiv', mt(r'r^2=121\quad\Rightarrow\quad r=11'))],
      'Radien är 11 m.', r'Använd \(A=\pi r^2\). Vad händer om du delar båda leden med \(\pi\)?', 11, enhet='m')

    K(TAL, 1, p('Kvadraten av ett tal är lika med fem gånger talet. Vilka värden kan talet ha?'),
      [li('Ställ upp och samla allt i ett led', al(r'x^2=5x', r'x^2-5x=0')),
       li(r'Bryt ut \(x\)', mt(r'x(x-5)=0')),
       li(r'Nollproduktmetoden: en produkt är noll om en faktor är noll', mt(r'x=0\quad\text{eller}\quad x=5'))],
      r'Talet kan vara 0 eller 5.', r'Dela inte båda leden med \(x\), för då försvinner en lösning. Samla allt i ett led och bryt ut \(x\).',
      [0, 5], mangd='x', formaga=('procedur', 'begrepp'))

    K(GEO, 1, p('En rektangel är tre gånger så lång som den är bred. Arean är 108 cm². Hur lång är rektangeln?'),
      [li(r'Bredden \(x\) cm och längden \(3x\) cm: \(A=x\cdot3x\)', al(r'3x^2=108', r'x^2=36')),
       li('Bredden är positiv', mt(r'x=6')),
       li(r'Längden: \(3x\)', mt(r'3\cdot6=18'))],
      'Rektangeln är 18 cm lång.', r'Kalla bredden \(x\). Hur skrivs längden, och vad blir arean?', 18, enhet='cm')

    K(TAL, 1, p('Om man kvadrerar ett tal och adderar 7 får man 32. Vilka värden kan talet ha?'),
      [li('Ställ upp ekvationen', al(r'x^2+7=32', r'x^2=25')),
       li(r'Både \(5^2\) och \((-5)^2\) är 25', mt(r'x=\pm5'))],
      r'Talet kan vara 5 eller \(-5\).', r'Ställ upp ekvationen och få \(x^2\) ensamt. Vilka tal har kvadraten 25?', [-5, 5], mangd='x')

    K(GEO, 1, p('En kvadrat har diagonalen 10 cm. Hur lång är kvadratens sida?'),
      [li(r'Pythagoras sats: \(a^2+b^2=c^2\)', p(r'Diagonalen delar kvadraten i två rätvinkliga trianglar med kateterna \(x\) och \(x\).')
          + al(r'x^2+x^2=10^2', r'2x^2=100', r'x^2=50')),
       li('Sidan är positiv', mt(r'x=\sqrt{50}\approx7{,}07'))],
      r'Sidan är \(\sqrt{50}\approx7{,}07\) cm.', r'Diagonalen och två sidor bildar en rätvinklig triangel. Vilken sats gäller då?',
      math.sqrt(50), mr=True, enhet='cm')

    r = r'Lösningen \(x=-6\).'
    K(TAL, 1, p(r'Lisa löser ekvationen \(x^2=36\) och svarar \(x=6\). Vad har hon missat?'),
      [li(r'Kvadraten av ett negativt tal är positiv: \((-6)^2=(-6)(-6)\)', mt(r'(-6)^2=36')),
       li('Ekvationen har två lösningar', mt(r'x=6\quad\text{eller}\quad x=-6'))],
      r, r'Pröva att kvadrera \(-6\). Blir det också 36?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'Att dela 36 med 2.', r'\(x^2\) betyder \(x\cdot x\), inte \(2x\). Det är rätt att dra roten ur.'),
           (r, None),
           (r'Att svaret ska vara \(x=18\).', r'\(18^2=324\). Halva 36 är inte lösningen till \(x^2=36\).'),
           ('Ingenting. 6 är den enda lösningen.', r'\((-6)^2=36\), så även \(x=-6\) löser ekvationen.')])

    K(GEO, 1, p(r'En triangel har basen \(2x\) cm och höjden \(x\) cm. Arean är 121 cm². Hur lång är basen?'),
      [li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\)', mt(r'\frac{2x\cdot x}{2}=x^2=121')),
       li('Höjden är positiv', mt(r'x=11')),
       li(r'Basen: \(2x\)', mt(r'2\cdot11=22'))],
      'Basen är 22 cm.', r'Sätt in basen och höjden i \(A=\frac{b\cdot h}{2}\). Vad blir kvar när du förenklar?', 22, enhet='cm')

    K(TAL, 1, p(r'Produkten av \((x-3)\) och \((x+7)\) är noll. Vilka värden kan \(x\) ha?'),
      [li('Ställ upp ekvationen', mt(r'(x-3)(x+7)=0')),
       li(r'Nollproduktmetoden: \(x-3=0\) eller \(x+7=0\)', mt(r'x-3=0\Rightarrow x=3,\qquad x+7=0\Rightarrow x=-7'))],
      r'\(x=3\) eller \(x=-7\)', r'En produkt är noll när någon av faktorerna är noll. Behöver du multiplicera ihop parenteserna?',
      [3, -7], mangd='x', formaga=('procedur', 'begrepp'))

    K(GEO, 1, p('Ett kvadratiskt bord har arean 12,25 dm². Hur lång är bordets sida?'),
      [li(r'Kalla sidan \(x\) dm: \(x^2=12{,}25\)', p('Sidan är positiv, så bara den positiva roten gäller.')),
       li(r'Dra roten ur: \(x=\sqrt{12{,}25}\)', mt(r'x=\sqrt{12{,}25}=3{,}5'))],
      'Sidan är 3,5 dm.', r'Ställ upp en ekvation för arean. Vilket positivt tal har kvadraten \(12{,}25\)?', 3.5, enhet='dm')

    K(GEO, 1, p(r'En kvadrat har sidan \((x-1)\) cm och arean 144 cm². Bestäm \(x\).'),
      [li(r'Arean: \((x-1)^2=144\)', mt(r'x-1=12\quad\text{eller}\quad x-1=-12')),
       li(r'Sidan \(x-1\) måste vara positiv', mt(r'x-1=12\quad\Rightarrow\quad x=13'))],
      r'\(x=13\)', r'Vad måste sidan \(x-1\) vara för att arean ska bli 144? Glöm inte att sidan är positiv.', 13)

    # ================================================================== nivå 2
    v = pq(1, -12)
    K(TAL, 2, p('Summan av ett tal och talets kvadrat är 12. Vilka värden kan talet ha?'),
      [li('Ställ upp och skriv i normalform', al(r'x^2+x=12', r'x^2+x-12=0')),
       li(PQ, al(r'x=-0{,}5\pm\sqrt{0{,}25+12}', r'x=-0{,}5\pm3{,}5')),
       li(r'Lösningarna: \(x=-0{,}5\pm3{,}5\)', mt(r'x_1=3,\qquad x_2=-4'))],
      r'Talet kan vara 3 eller \(-4\).', r'Kalla talet \(x\) och ställ upp ekvationen. Skriv den i normalform innan du använder pq-formeln.',
      [heltal(v[1]), heltal(v[0])], mangd='x')

    v = pq(5, -104)
    q = K(GEO, 2, p('En rektangulär altan är 5 m längre än den är bred. Arean är 104 m². Bestäm altanens mått.'),
          [li(r'Bredden \(x\) m och längden \((x+5)\) m', al(r'x(x+5)=104', r'x^2+5x-104=0')),
           li(PQ, al(r'x=-2{,}5\pm\sqrt{6{,}25+104}', r'x=-2{,}5\pm10{,}5')),
           li(r'Bredden är positiv, så \(x=-13\) förkastas', mt(r'x=8,\qquad x+5=13'))],
          'Altanen är 8 m bred och 13 m lång.', r'Kalla bredden \(x\). Hur skrivs längden? Ställ upp en ekvation för arean och skriv den i normalform.',
          [8, 13])
    assert heltal(v[1]) == 8
    ordnad(q, [8, 13], ['bredden', 'längden'], enhet='m')

    v = pq(2, -143)
    q = K(TAL, 2, p('Två udda positiva heltal som följer direkt efter varandra har produkten 143. Vilka är talen?'),
          [li(r'Udda tal i följd skiljer sig med 2: \(x\) och \(x+2\)', al(r'x(x+2)=143', r'x^2+2x-143=0')),
           li(PQ, al(r'x=-1\pm\sqrt{1+143}', r'x=-1\pm12')),
           li(r'Talen är positiva, så \(x=-13\) förkastas', mt(r'x=11,\qquad x+2=13'))],
          'Talen är 11 och 13.', r'Hur mycket skiljer två udda tal i följd? Kalla det mindre talet \(x\).', [11, 13])
    assert heltal(v[1]) == 11
    ordnad(q, [11, 13], ['det mindre talet', 'det större talet'])

    v = pq(14, -240)
    q = K(GEO, 2, p('I en rätvinklig triangel är den ena kateten 14 cm längre än den andra. Hypotenusan är 26 cm. '
                    'Bestäm kateternas längder.'),
          [li(r'Pythagoras sats: \(a^2+b^2=c^2\)', al(r'x^2+(x+14)^2=26^2', r'2x^2+28x+196=676', r'x^2+14x-240=0')),
           li(PQ, al(r'x=-7\pm\sqrt{49+240}', r'x=-7\pm17')),
           li(r'En längd är positiv, så \(x=-24\) förkastas', mt(r'x=10,\qquad x+14=24'))],
          'Kateterna är 10 cm och 24 cm.', r'Kalla den kortare kateten \(x\). Använd Pythagoras sats och dela med 2 för att få normalform.', [10, 24])
    assert heltal(v[1]) == 10
    ordnad(q, [10, 24], ['den kortare kateten', 'den längre kateten'], enhet='cm')

    v = pq(-3, -180)
    K(TAL, 2, p(r'En månghörning med \(n\) hörn har \(\frac{n(n-3)}{2}\) diagonaler. Hur många hörn har en månghörning med 90 diagonaler?'),
      [li('Ställ upp och skriv i normalform', al(r'\frac{n(n-3)}{2}=90', r'n^2-3n=180', r'n^2-3n-180=0')),
       li(r'pq-formeln med \(n\) som obekant', al(r'n=1{,}5\pm\sqrt{2{,}25+180}', r'n=1{,}5\pm13{,}5')),
       li(r'Antalet hörn är positivt, så \(n=-12\) förkastas', mt(r'n=15'))],
      'Månghörningen har 15 hörn.', r'Multiplicera båda leden med 2 och skriv ekvationen i normalform. Vilken lösning kan vara ett antal hörn?',
      heltal(v[1]), formaga=('procedur', 'modellering'))

    v = pq(-50, 118.75)
    K(GEO, 2, p('En rektangulär gräsmatta är 30 m lång och 20 m bred. Två lika breda gångar korsar gräsmattan, en på längden '
                'och en på bredden. Gångarna täcker tillsammans 118,75 m². Hur breda är gångarna?') + fig_gangar(),
      [li(r'Gångarnas area: \(30x+20x-x^2\)', p(r'Kvadraten där gångarna korsar varandra räknas två gånger och dras bort en gång.')
          + al(r'50x-x^2=118{,}75', r'x^2-50x+118{,}75=0')),
       li(PQ, al(r'x=25\pm\sqrt{625-118{,}75}', r'x=25\pm22{,}5')),
       li(r'Gången kan inte vara bredare än gräsmattan, så \(x=47{,}5\) förkastas', mt(r'x=2{,}5'))],
      'Gångarna är 2,5 m breda.', r'Teckna arean av varje gång. Hur stor är rutan där de korsar varandra, och hur många gånger har du räknat den?',
      v[0], mr=True, enhet='m', formaga=('modellering', 'problemlösning'))

    v = pq(1, -210)
    K(TAL, 2, p(r'Summan \(1+2+3+\dots+n\) är lika med \(\frac{n(n+1)}{2}\). Hur många tal ska adderas för att summan ska bli 105?'),
      [li('Ställ upp och skriv i normalform', al(r'\frac{n(n+1)}{2}=105', r'n^2+n-210=0')),
       li(r'pq-formeln med \(n\) som obekant', al(r'n=-0{,}5\pm\sqrt{0{,}25+210}', r'n=-0{,}5\pm14{,}5')),
       li(r'Ett antal är positivt, så \(n=-15\) förkastas', mt(r'n=14'))],
      '14 tal ska adderas.', r'Sätt \(\frac{n(n+1)}{2}=105\) och multiplicera bort nämnaren. Vilken lösning kan vara ett antal tal?', heltal(v[1]))

    v = pq(-25, 66)
    q = K(GEO, 2, p('Av en kartongbit som är 30 cm × 20 cm görs en öppen låda. I varje hörn klipps en kvadrat med sidan '
                    r'\(x\) cm bort, och kanterna viks upp. Lådans botten ska ha arean 336 cm². Bestäm bottens längd och bredd.'),
          [li(r'Bottens mått blir \(30-2x\) och \(20-2x\)', al(r'(30-2x)(20-2x)=336', r'4x^2-100x+600=336', r'x^2-25x+66=0')),
           li(PQ, al(r'x=12{,}5\pm\sqrt{156{,}25-66}', r'x=12{,}5\pm9{,}5')),
           li(r'\(x=22\) går inte, eftersom \(20-2\cdot22\lt0\)', mt(r'x=3')),
           li(r'Bottens mått med \(x=3\)', mt(r'30-6=24,\qquad20-6=14'))],
          'Botten är 24 cm lång och 14 cm bred.', r'Varje sida av kartongen blir \(2x\) kortare. Dela ekvationen med 4 för att få normalform.', [24, 14],
          formaga=('modellering', 'problemlösning'))
    assert v == [3, 22]
    ordnad(q, [24, 14], ['längden', 'bredden'], enhet='cm')

    r = 'Bredden är 8 cm.'
    K(TAL, 2, p(r'Bredden \(x\) cm i en rektangel uppfyller ekvationen \(x^2+4x-96=0\). Ekvationen har lösningarna '
                r'\(x=8\) och \(x=-12\). Vilken slutsats stämmer?'),
      [li(r'Kontroll av \(x=8\)', mt(r'64+32-96=0')),
       li(r'En bredd är positiv, så \(x=-12\) förkastas', p(r'Bara \(x=8\) kan vara en bredd.'))],
      r, 'Kan en sida i en rektangel ha en negativ längd?', r, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[('Bredden är 8 cm eller −12 cm.', r'En längd kan inte vara negativ, så \(x=-12\) förkastas.'),
           ('Bredden är 12 cm.', r'\(x=12\) löser inte ekvationen: \(144+48-96\neq0\).'),
           (r, None),
           ('Rektangeln finns inte, eftersom en lösning är negativ.', r'Det räcker att en lösning är positiv. \(x=8\) ger en rektangel.')])

    K(GEO, 2, p(r'Ett parallelltrapets har de parallella sidorna \(x\) cm och \((x+4)\) cm och höjden \(x\) cm. Arean är 30 cm². Bestäm \(x\).'),
      [li(r'Trapetsets area: \(A=\frac{(a+b)\cdot h}{2}\)', al(r'\frac{(x+x+4)\cdot x}{2}=30', r'(x+2)x=30', r'x^2+2x-30=0')),
       li(PQ, mt(r'x=-1\pm\sqrt{1+30}=-1\pm\sqrt{31}')),
       li(r'\(x\) är en längd, så den negativa roten förkastas', mt(r'x=-1+\sqrt{31}\approx4{,}57'))],
      r'\(x=-1+\sqrt{31}\approx4{,}57\)', r'Använd \(A=\frac{(a+b)\cdot h}{2}\) och förenkla \(\frac{2x+4}{2}\) innan du multiplicerar med höjden.',
      -1 + math.sqrt(31), mr=True)

    # ================================================================== nivå 3
    v = pq(20, -4800)
    K(TAL, 3, p('Ett tåg kör 240 km. Om medelfarten hade varit 20 km/h högre hade resan tagit en timme kortare tid. '
                'Vilken medelfart hade tåget?'),
      [li(r'Tiden: \(t=\frac sv\)', p(r'Med farten \(v\) km/h tar resan \(\frac{240}{v}\) h och med \(v+20\) tar den \(\frac{240}{v+20}\) h.')),
       li('Skillnaden i tid är en timme', al(r'\frac{240}{v}-\frac{240}{v+20}=1', r'240(v+20)-240v=v(v+20)', r'v^2+20v-4800=0')),
       li(r'pq-formeln med \(v\) som obekant', al(r'v=-10\pm\sqrt{100+4800}', r'v=-10\pm70')),
       li(r'Farten är positiv, så \(v=-80\) förkastas', mt(r'v=60'))],
      'Tåget hade medelfarten 60 km/h.', r'Teckna restiden med båda farterna. Skillnaden är en timme. Multiplicera bort nämnarna.',
      heltal(v[1]), enhet='km/h', formaga=('modellering', 'problemlösning'))

    v = pq(-31, 168)
    q = K(GEO, 3, p('En rätvinklig triangel har omkretsen 56 cm och hypotenusan 25 cm. Bestäm kateternas längder.'),
          [li('Omkretsen ger summan av kateterna', mt(r'x+y=56-25=31\quad\Rightarrow\quad y=31-x')),
           li(r'Pythagoras sats: \(x^2+y^2=25^2\)', al(r'x^2+(31-x)^2=625', r'2x^2-62x+336=0', r'x^2-31x+168=0')),
           li(PQ, al(r'x=15{,}5\pm\sqrt{240{,}25-168}', r'x=15{,}5\pm8{,}5')),
           li('Båda rötterna ger samma triangel', mt(r'x=7\Rightarrow y=24,\qquad x=24\Rightarrow y=7'))],
          'Kateterna är 7 cm och 24 cm.', r'Omkretsen ger summan av kateterna. Uttryck den ena kateten med den andra och använd Pythagoras sats.',
          [7, 24], formaga=('problemlösning',))
    assert v == [7, 24]
    ordnad(q, [7, 24], ['den kortare kateten', 'den längre kateten'], enhet='cm')

    v = pq(-120, 3500)
    q = K(TAL, 3, p('En teater säljer 400 biljetter när priset är 80 kr. Teatern räknar med att varje krona som priset sänks '
                    'ger 10 sålda biljetter till. Vilket biljettpris ger intäkten 35 000 kr?'),
          [li(r'Priset \(x\) kr: antalet biljetter är \(400+10(80-x)=1200-10x\)', mt(r'x(1200-10x)=35\,000')),
           li(r'Normalform: dela med \(-10\)', mt(r'x^2-120x+3500=0')),
           li(PQ, al(r'x=60\pm\sqrt{3600-3500}', r'x=60\pm10')),
           li('Båda priserna går', mt(r'x=50\colon\ 50\cdot700=35\,000,\qquad x=70\colon\ 70\cdot500=35\,000'))],
          'Priset 50 kr eller 70 kr ger intäkten 35 000 kr.', r'Kalla priset \(x\). Hur många kronor har priset sänkts, och hur många biljetter säljs då?',
          [50, 70], mangd='priset', formaga=('modellering', 'problemlösning'))
    assert v == [50, 70]
    q['svarEnhet'] = ['kr', 'kr']

    v = pq(1, -110)
    q = K(GEO, 3, p(r'En kvadrat har sidan \(x\) cm. Den görs om till en rektangel genom att den ena sidan förlängs med 3 cm '
                    'och den andra förkortas med 2 cm. Rektangelns area är 104 cm². Bestäm rektangelns sidor.'),
          [li(r'Rektangelns sidor är \(x+3\) och \(x-2\)', al(r'(x+3)(x-2)=104', r'x^2+x-6=104', r'x^2+x-110=0')),
           li(PQ, al(r'x=-0{,}5\pm\sqrt{0{,}25+110}', r'x=-0{,}5\pm10{,}5')),
           li(r'Sidan är positiv, så \(x=-11\) förkastas', mt(r'x=10:\quad x+3=13,\qquad x-2=8'))],
          'Rektangelns sidor är 13 cm och 8 cm.', r'Skriv rektangelns sidor med \(x\). Multiplicera ihop parenteserna och skriv ekvationen i normalform.', [13, 8])
    assert heltal(v[1]) == 10
    ordnad(q, [13, 8], ['den förlängda sidan', 'den förkortade sidan'], enhet='cm')

    v = pq(4, -45)
    q = K(TAL, 3, p('Två positiva tal skiljer sig med 4. Summan av talens kvadrater är 106. Bestäm talen.'),
          [li(r'Talen \(x\) och \(x+4\)', al(r'x^2+(x+4)^2=106', r'2x^2+8x+16=106', r'x^2+4x-45=0')),
           li(PQ, al(r'x=-2\pm\sqrt{4+45}', r'x=-2\pm7')),
           li(r'Talen är positiva, så \(x=-9\) förkastas', mt(r'x=5,\qquad x+4=9'))],
          'Talen är 5 och 9.', r'Kalla det mindre talet \(x\). Kvadrera båda talen och utveckla \((x+4)^2\) med kvadreringsregeln.', [5, 9])
    assert heltal(v[1]) == 5
    ordnad(q, [5, 9], ['det mindre talet', 'det större talet'])

    # ================================================================== nivå 4
    v = pq(-30, 200)
    q = K(GEO, 4, p('En rektangulär hage ska byggas intill en mur. Muren bildar den ena sidan, så bara tre sidor behöver stängsel. '
                    'Det finns 60 m stängsel, och hagen ska ha arean 400 m². Hagen ska vara längre längs muren än ut från muren. '
                    'Bestäm hagens mått.') + fig_hage(),
          [li(r'Sidan ut från muren \(x\) m, sidan längs muren \((60-2x)\) m', al(r'x(60-2x)=400', r'-2x^2+60x-400=0', r'x^2-30x+200=0')),
           li(PQ, al(r'x=15\pm\sqrt{225-200}', r'x=15\pm5')),
           li('Pröva båda rötterna mot villkoret', mt(r'x=10\colon\ 60-20=40,\qquad x=20\colon\ 60-40=20')),
           li('Hagen ska vara längre längs muren', p(r'Bara \(x=10\) ger en längre sida längs muren, 40 m.'))],
          'Hagen ska vara 10 m ut från muren och 40 m längs muren.', r'Två av stängselsidorna går ut från muren. Hur lång blir då sidan längs muren? Pröva båda lösningarna mot villkoret.',
          [10, 40], formaga=('modellering', 'problemlösning'))
    assert v == [10, 20]
    ordnad(q, [10, 40], ['ut från muren', 'längs muren'], enhet='m')

    v = pq(-7, -30)
    q = K(TAL, 4, p('Två pumpar tömmer tillsammans en bassäng på 6 timmar. Ensam behöver den ena pumpen 5 timmar längre tid än den andra. '
                    'Hur lång tid behöver varje pump ensam?'),
          [li(r'Andel av bassängen per timme: \(\frac1x\) och \(\frac1{x+5}\)', mt(r'\frac1x+\frac1{x+5}=\frac16')),
           li(r'Multiplicera med \(6x(x+5)\)', al(r'6(x+5)+6x=x(x+5)', r'12x+30=x^2+5x', r'x^2-7x-30=0')),
           li(PQ, al(r'x=3{,}5\pm\sqrt{12{,}25+30}', r'x=3{,}5\pm6{,}5')),
           li(r'Tiden är positiv, så \(x=-3\) förkastas', mt(r'x=10,\qquad x+5=15')),
           li(r'Kontroll: \(\frac1{10}+\frac1{15}=\frac16\)', mt(r'\frac1{10}+\frac1{15}=\frac{3+2}{30}=\frac16'))],
          'Den ena pumpen behöver 10 timmar och den andra 15 timmar.', r'Hur stor del av bassängen tömmer varje pump på en timme? Tillsammans tömmer de \(\frac16\) per timme.',
          [10, 15], formaga=('modellering', 'problemlösning'))
    assert heltal(v[1]) == 10
    ordnad(q, [10, 15], ['den snabbare pumpen', 'den långsammare pumpen'], enhet='h')

    v = pq(1, -12)
    K(GEO, 4, p('En stege som är 5,0 m lång står lutad mot en vägg. Om stegens fot flyttas 1,0 m längre ut från väggen glider '
                'toppen 1,0 m nedåt. Hur långt från väggen står foten från början?'),
      [li(r'Pythagoras sats före och efter: \(x^2+y^2=5^2\)', p(r'Foten står \(x\) m från väggen och toppen når \(y\) m upp.')
          + al(r'x^2+y^2=25', r'(x+1)^2+(y-1)^2=25')),
       li('Utveckla den andra ekvationen och jämför', al(r'x^2+y^2+2x-2y+2=25', r'25+2x-2y+2=25', r'y=x+1')),
       li(r'Sätt in \(y=x+1\) i \(x^2+y^2=25\)', al(r'x^2+(x+1)^2=25', r'2x^2+2x-24=0', r'x^2+x-12=0')),
       li(PQ, mt(r'x=-0{,}5\pm\sqrt{0{,}25+12}=-0{,}5\pm3{,}5')),
       li('Avståndet är positivt', mt(r'x=3\quad(y=4)'))],
      'Foten står 3,0 m från väggen.', r'Ställ upp Pythagoras sats för båda lägena. Vad får du om du utvecklar den andra ekvationen och använder den första?',
      heltal(v[1]), enhet='m', formaga=('problemlösning', 'modellering'))

    # ================================================================== nivå 5
    for pp in (-8, 8):
        assert sorted(pq(pp, 12), key=abs)[1] == 3 * sorted(pq(pp, 12), key=abs)[0]
    K(TAL, 5, p(r'Ekvationen \(x^2+px+12=0\) har två lösningar, och den ena är tre gånger så stor som den andra. Bestäm alla möjliga värden på \(p\).'),
      [li(r'Kalla lösningarna \(r\) och \(3r\)', p(r'Då kan vänsterledet skrivas som en produkt av faktorer:') + mt(r'(x-r)(x-3r)=x^2-4rx+3r^2')),
       li('Jämför med ekvationen', mt(r'3r^2=12\quad\text{och}\quad -4r=p')),
       li(r'Lös \(3r^2=12\)', mt(r'r^2=4\quad\Rightarrow\quad r=\pm2\quad\Rightarrow\quad p=\mp8')),
       li(r'Kontroll: lösningarna när \(p=\pm8\)', mt(r'p=-8\colon\ x=2,\ 6\qquad p=8\colon\ x=-2,\ -6'))],
      r'\(p=-8\) eller \(p=8\)', r'Kalla lösningarna \(r\) och \(3r\). Skriv ekvationen som \((x-r)(x-3r)=0\) och jämför koefficienterna.',
      [-8, 8], mangd='p', formaga=('problemlösning', 'resonemang'))

    v = pq(-1, -1)
    K(GEO, 5, p(r'En rektangel har den korta sidan 1 dm och den långa sidan \(x\) dm. Om man klipper bort en kvadrat med sidan 1 dm '
                'blir det kvar en mindre rektangel med samma form som den stora, det vill säga förhållandet mellan långsida och '
                r'kortsida är detsamma. Bestäm \(x\).') + fig_gyllene(),
      [li(r'Den lilla rektangeln har sidorna \(1\) och \(x-1\)', p(r'Långsidan är 1 och kortsidan \(x-1\), eftersom \(x-1\lt1\).')),
       li('Samma förhållande mellan långsida och kortsida', al(r'\frac x1=\frac1{x-1}', r'x(x-1)=1', r'x^2-x-1=0')),
       li(PQ, mt(r'x=0{,}5\pm\sqrt{0{,}25+1}=0{,}5\pm\sqrt{1{,}25}')),
       li('Längden är positiv', mt(r'x=0{,}5+\sqrt{1{,}25}=\frac{1+\sqrt5}{2}\approx1{,}618'))],
      r'\(x=\frac{1+\sqrt5}{2}\approx1{,}618\)', r'Vilka sidor har den lilla rektangeln? Ställ upp förhållandet långsida delat med kortsida för båda rektanglarna.',
      v[1], mr=True, formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
