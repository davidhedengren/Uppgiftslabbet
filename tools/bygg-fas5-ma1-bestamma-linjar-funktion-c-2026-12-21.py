r"""Kvalitetslyft fas 5, Ma1: bestamma_linjar_funktion, tredje delen 2.549–2.763 och 8.15 (41 uppgifter, 2026-12-21).

Ma1a-tabellerna 2.665, 2.673, 2.678, 2.684, 2.687, 2.737 och 2.742 hade samma två rubriker (”Jämför två kolumner”,
”Bestäm värdet då x = 0”) och samma ledtråd. Flera av dem har samma tabell som en uppgift för 1b/1c (2.673 som 2.240,
2.684 som 2.338, 2.687 som 2.444), så de får nu andra lösningsvägar: gå bakåt till x = 0, ta mitten mellan två
kolumner eller se att x + y är konstant. 2.651–2.655 hade allmänna rubriker, räkningar i löptext och ”Svar” utan kolon.
2.620–2.631 hade mallrubriken ”Räta linjens ekvation: y = kx + m, där …” och \Rightarrow-kedjor. 2.549 hade en lång
rad med \Leftrightarrow, och 8.15 saknade steglista. Nu är alla facit steglistor enligt agent/FACITMALL.md med
räkningarna som formler, och avläsningarna är kontrollerade mot figurerna. 2.630 förklarar varför B och C är fel, och
i 2.653 heter det ”Vandraren” i stället för ”Hon”. Ma1a-uppgifterna har ingen funktionsnotation (ma1-xy-testet).
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-bestamma-linjar-funktion-c-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'bestamma_linjar_funktion'
KFORMEL = r'\(k=\dfrac{\Delta y}{\Delta x}\)'
K2P = r'\(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)
LIKA = re.compile(r'(?<![\w\\-])([kmxy]) ?= ?(−?\d+)(?![\d,])')


def mb(t):
    """x = 7 och ensamma bokstäver k, m, x och y i löptext blir matematik."""
    def text(b):
        b = LIKA.sub(lambda m: r'\({}={}\)'.format(m[1], m[2].replace('−', '-')), b)
        return ''.join(c if BITAR.fullmatch(c) else re.sub(r'(?<![\w\\-])([kmxy])(?!\w)', r'\\(\1\\)', c)
                       for c in BITAR.split(b))
    return ''.join(b if BITAR.fullmatch(b) else text(b) for b in BITAR.split(t))


def en(g, steg, svar, ledtrad=None, **ovr):
    falt = ('t', 'ledtrad') if ledtrad is None else ('t',)
    tx = {k: mb(g[k]) for k in falt if g.get(k) and mb(g[k]) != g[k]}
    if 't' in ovr:
        tx.pop('t', None)
    return sla_ihop(enkel(steg, svar, ledtrad=ledtrad, **ovr), tx)


def tabell(xs, ys):
    rad = lambda r: ''.join(f'<td>{v}</td>' for v in r)
    return (f'<table class="data"><tbody><tr><th scope="row">\\(x\\)</th>{rad(xs)}</tr>'
            f'<tr><th scope="row">\\(y\\)</th>{rad(ys)}</tr></tbody></table>')


# ---------------------------------------------------------------- sammanhang med två företag eller mätningar

def u_2_549(g):
    return en(g, [
        li('Bolag A: priset ökar 54 kr på 3 km', mt(r'k=\dfrac{172-118}{5-2}=\dfrac{54}{3}=18'),
           p(r'Sätt in \((2,118)\) i \(y=18x+m\):'), mt(r'118=18\cdot2+m'), mt(r'm=82'), mt(r'y=18x+82')),
        li('Bolag B: priset ökar 75 kr på 6 km', mt(r'k=\dfrac{235-160}{10-4}=\dfrac{75}{6}=12{,}5'),
           mt(r'160=12{,}5\cdot4+m'), mt(r'm=110'), mt(r'y=12{,}5x+110')),
        li('Samma pris: sätt uttrycken lika', mt(r'18x+82=12{,}5x+110'), mt(r'5{,}5x=28'),
           mt(r'x=\dfrac{28}{5{,}5}\approx5{,}1')),
        li('Vilket bolag är billigast före och efter 5,1 km?',
           p('För kortare resor är A billigast, eftersom startavgiften är lägre. För längre resor är B billigast, '
             'eftersom kilometerpriset är lägre.')),
    ], 'Vid cirka 5,1 km.')


def u_8_15(g):
    return en(g, [
        li('Den fasta avgiften är lika stor i båda bokningarna',
           p('Prisskillnaden beror bara på de tre extra deltagarna.'), mt(r'935-620=315')),
        li('Dela med antalet extra deltagare', mt(r'\dfrac{315}{3}=105')),
    ], '105 kr per deltagare.')


def u_2_631(g):
    return en(g, [
        li(r'Två punkter på linjen: \((0,32)\) och \((100,212)\)', p('Riktningskoefficienten: ' + K2P),
           mt(r'k=\dfrac{212-32}{100-0}=\dfrac{180}{100}=1{,}8')),
        li('0 °C motsvarar 32 °F', mt(r'F=1{,}8C+32')),
        li(r'Sätt in \(C=25\)', mt(r'F=1{,}8\cdot25+32=45+32=77')),
    ], '77 °F')


def u_2_651(g):
    return en(g, [
        li('Sex mellanrum från hål 4 till hål 10', mt(r'\dfrac{74-32}{6}=\dfrac{42}{6}=7'),
           p('Avståndet mellan två hål är 7 mm.')),
        li('Tre mellanrum tillbaka från hål 4 till hål 1', mt(r'32-3\cdot7=11'), p('Hål 1 ligger 11 mm från kanten.')),
        li('Mitt emellan hål 1 och hål 2 ligger ett halvt mellanrum till', mt(r'11+\dfrac72=14{,}5')),
    ], '14,5 mm')


def u_2_652(g):
    return en(g, [
        li('Tio extra meter kostar 700 kr', mt(r'1940-1240=700'), mt(r'\dfrac{700}{10}=70'),
           p('Meterpriset är 70 kr.')),
        li('Startavgiften: dra bort priset för åtta meter', mt(r'1240-8\cdot70=680')),
        li('Det som finns kvar till själva kabeln', mt(r'2520-680=1840'), mt(r'\dfrac{1840}{70}\approx26{,}3')),
        li('Bara hela meter kan beställas',
           p(r'26 m kostar \(680+26\cdot70=2500\) kr. 27 m skulle kosta 2 570 kr, vilket är för mycket.')),
    ], '26 m')


def u_2_653(g):
    t = g['t']
    for o, n in (('Hon går i jämn fart.', 'Vandraren går i jämn fart.'), ('om t räknas', r'om \(t\) räknas')):
        assert t.count(o) == 1, (g['id'], o)
        t = t.replace(o, n)
    return en(g, [
        li('Sträckan minskar 2,4 km på 30 minuter', mt(r'\dfrac{8{,}4-6{,}0}{50-20}=\dfrac{2{,}4}{30}=0{,}08'),
           p(r'Vandraren går 0,08 km per minut. Sträckan som är kvar minskar, så lutningen är \(-0{,}08\).')),
        li('Den nya tiden börjar vid den andra avläsningen', p(r'När \(t=0\) är det 6,0 km kvar.'),
           mt(r's=6{,}0-0{,}08t')),
    ], r'\(s=6{,}0-0{,}08t\)', r'Vilken avläsning hör till \(t=0\)?', t=t)


def u_2_654(g):
    return en(g, [
        li('Hos B kostar fyra extra timmar 80 kr', mt(r'\dfrac{250-170}{6-2}=\dfrac{80}{4}=20'),
           p('Timpriset hos B är 20 kr.')),
        li('Grundavgiften hos B', mt(r'170-2\cdot20=130')),
        li(r'Sätt priserna lika efter \(x\) timmar', mt(r'90+30x=130+20x'), mt(r'10x=40'), mt(r'x=4')),
        li('Båda kostar 210 kr efter 4 timmar', mt(r'90+30\cdot4=210'), mt(r'130+20\cdot4=210')),
    ], '4 timmar')


def u_2_655(g):
    return en(g, [
        li('Två extra sektioner gör räcket 90 cm längre', mt(r'240-150=90'), mt(r'\dfrac{90}{2}=45'),
           p('Varje sektion är 45 cm.')),
        li('Från fem till sju sektioner', mt(r'240+2\cdot45=330')),
        li('Båda ändstyckena blir 5 cm längre', mt(r'330+2\cdot5=340')),
    ], '340 cm')


def u_2_763(g):
    return en(g, [
        li('Efter 7 minuter: mitt emellan 3 och 11 minuter', mt(r'\dfrac{86}{2}=43'),
           p('Grafen är en rät linje, så vattenmängden efter 7 minuter ligger mitt emellan de två avläsningarna.')),
        li('Från minut 5 till minut 7 ökar volymen med 8 liter', mt(r'43-35=8'), mt(r'\dfrac82=4'),
           p('Det rinner in 4 liter per minut.')),
        li('Räkna tillbaka fem minuter till starten', mt(r'35-5\cdot4=15')),
    ], '15 liter')


# ---------------------------------------------------------------- grafer

def u_2_620(g):
    return en(g, [
        li(r'\(m\) är \(y\)-värdet där linjen skär \(y\)-axeln', p(r'På \(y\)-axeln är \(x=0\), så \(y=k\cdot0+m=m\).')),
        li(r'Linjen skär \(y\)-axeln i \((0,1)\)', mt(r'm=1')),
    ], r'\(m=1\)')


def u_2_621(g):
    return en(g, [
        li(r'Linjen går genom \((0,4)\) och \((8,0)\)', p('Riktningskoefficienten: ' + K2P),
           mt(r'k=\dfrac{0-4}{8-0}=\dfrac{-4}{8}=-0{,}5')),
        li('Rimlighet: linjen lutar nedåt', p(r'\(y\) minskar med 1 när \(x\) ökar med 2.')),
    ], r'\(k=-0{,}5\)')


def u_2_622(g):
    return en(g, [
        li('Riktningskoefficienten: ' + K2P, mt(r'k=\dfrac{9-3}{4-1}=\dfrac63=2')),
        li(r'Sätt in \((1,3)\) i \(y=2x+m\)', mt(r'3=2\cdot1+m'), mt(r'm=1')),
        li('Kontroll i grafen', p(r'Linjen skär \(y\)-axeln i \((0,1)\).')),
    ], r'\(y=2x+1\)',
        r'Läs av de markerade punkterna. Hur mycket ökar \(y\) för varje steg åt höger?')


def u_2_623(g):
    return en(g, [
        li('Startavgiften är priset för 0 km', p(r'Linjen skär \(y\)-axeln vid 40 kr.'), mt(r'm=40')),
        li('Priset ökar 80 kr på 5 km: ' + KFORMEL, mt(r'k=\dfrac{120-40}{5-0}=\dfrac{80}{5}=16'),
           p('Kilometerpriset är 16 kr.')),
    ], r'\(y=16x+40\)')


def u_2_624(g):
    return en(g, [
        li(r'Linjen går genom \((0,300)\) och \((5,200)\)', mt(r'k=\dfrac{200-300}{5-0}=\dfrac{-100}{5}=-20'),
           p('Tanken töms med 20 liter per minut.')),
        li(r'Vattenmängden \(y\) liter efter \(x\) minuter', mt(r'y=300-20x')),
        li(r'Tanken är tom när \(y=0\)', mt(r'300-20x=0'), mt(r'20x=300'), mt(r'x=15')),
        li('Kontroll i grafen', p(r'Linjen når \(x\)-axeln vid 15 minuter.')),
    ], 'Efter 15 minuter')


def u_2_626(g):
    return en(g, [
        li(r'Parallella linjer har samma \(k\)',
           p(r'Den streckade linjen har \(k=3\), så den nya linjen kan skrivas \(y=3x+m\).')),
        li(r'Sätt in \((2,1)\) i \(y=3x+m\)', mt(r'1=3\cdot2+m'), mt(r'm=1-6=-5')),
    ], r'\(y=3x-5\)')


def u_2_627(g):
    return en(g, [
        li('Startavgiften är kostnaden vid 0 månader', p('Linjen skär den lodräta axeln vid 300 kr.')),
    ], '300 kr')


def u_2_628(g):
    return en(g, [
        li(r'Ändringarna från \((-2,7)\) till \((4,-2)\)', mt(r'\Delta y=-2-7=-9'), mt(r'\Delta x=4-(-2)=6')),
        li('Riktningskoefficienten: ' + KFORMEL, mt(r'k=\dfrac{-9}{6}=-1{,}5')),
    ], r'\(k=-1{,}5\)')


def u_2_629(g):
    return en(g, [
        li('Ljuset blir 6 cm kortare på 3 timmar', mt(r'k=\dfrac{18-24}{3-0}=\dfrac{-6}{3}=-2'),
           p('Ljuset brinner ned 2 cm per timme.')),
        li(r'Längden \(y\) cm efter \(x\) timmar', mt(r'y=24-2x')),
        li(r'Ljuset är slut när \(y=0\)', mt(r'24-2x=0'), mt(r'2x=24'), mt(r'x=12')),
    ], '12 timmar')


def u_2_630(g):
    return en(g, [
        li(r'\(m=3\): linjen skär \(y\)-axeln i \((0,3)\)', p(r'A och B gör det. C skär \(y\)-axeln i \((0,-3)\).')),
        li(r'\(k=-1\): linjen lutar nedåt', p(r'A lutar nedåt och går genom \((3,0)\). B lutar uppåt och har \(k=1\).')),
    ], 'A')


def u_2_743(g):
    return en(g, [
        li(r'Linjen i figuren skär \(y\)-axeln i \((0,-2)\)', mt(r'b=-2'),
           p(r'Grafen till \(y=3x+b\) går genom samma punkt.')),
        li(r'Sätt in \(x=4\) i \(y=3x-2\)', mt(r'y=3\cdot4-2=10')),
    ], r'\(y=10\)')


def u_2_758(g):
    return en(g, [
        li(r'Läs av linjen i figuren vid \(x=2\)', p(r'Grafen går genom \((2,3)\), så båda linjerna går genom den punkten.')),
        li(r'Sätt in \((2,3)\) i \(y=kx-3\)', mt(r'3=2k-3'), mt(r'2k=6'), mt(r'k=3')),
    ], r'\(k=3\)')


def u_2_761(g):
    return en(g, [
        li(r'Graferna skär varandra i \((2,4)\)', p(r'Kontroll: \(2\cdot2=4\) och \(-2+6=4\).')),
        li(r'Från \((2,4)\) till \((6,-2)\)', mt(r'k=\dfrac{-2-4}{6-2}=\dfrac{-6}{4}=-1{,}5')),
        li(r'Sätt in \((6,-2)\) i \(y=-1{,}5x+m\)', mt(r'-2=-1{,}5\cdot6+m'), mt(r'-2=-9+m'), mt(r'm=7')),
    ], r'\(y=7-1{,}5x\)')


# ---------------------------------------------------------------- tabeller

def u_2_625(g):
    return en(g, [
        li(r'I kolumnen \(x=0\) står \(y=-3\)', mt(r'm=-3')),
        li(r'\(y\) ökar med 4 för varje steg i \(x\)', mt(r'k=4')),
    ], r'\(y=4x-3\)')


def u_2_665(g):
    return en(g, [
        li(r'\(y\) ökar med 6 när \(x\) ökar med 2', mt(r'k=\dfrac62=3')),
        li(r'I kolumnen \(x=0\) står \(y=1\)', mt(r'm=1')),
        li(r'Kontroll med \(x=4\)', mt(r'3\cdot4+1=13')),
    ], r'\(y=3x+1\)', r'Vad händer med \(y\) när \(x\) ökar från 0 till 2?')


def u_2_673(g):
    return en(g, [
        li(r'Från \(x=1\) till \(x=5\) minskar \(y\) med 8', mt(r'k=\dfrac{-1-7}{5-1}=\dfrac{-8}{4}=-2')),
        li(r'Gå ett steg åt vänster från \(x=1\) till \(x=0\)', p(r'Då ökar \(y\) med 2.'), mt(r'm=7+2=9')),
    ], r'\(y=-2x+9\)', r'Välj två kolumner. Ökar eller minskar \(y\) när \(x\) ökar?')


def u_2_678(g):
    return en(g, [
        li(r'\(y\) ökar med 6 när \(x\) ökar med 2', mt(r'k=\dfrac{11-5}{3-1}=3')),
        li(r'Sätt in \((1,5)\) i \(y=3x+m\)', mt(r'5=3\cdot1+m'), mt(r'm=2')),
        li(r'Kontroll med \((5,17)\)', mt(r'3\cdot5+2=17')),
    ], r'\(y=3x+2\)', r'Tabellen börjar vid \(x=1\). Hur mycket ökar \(y\) för varje steg i \(x\)?')


def u_2_684(g):
    return en(g, [
        li(r'Tabellen har kolumnen \(x=0\)', mt(r'm=4')),
        li(r'Från \(x=-2\) till \(x=0\) ökar \(y\) med 3', mt(r'k=\dfrac{4-1}{0-(-2)}=\dfrac32=1{,}5')),
        li(r'Kontroll med \(x=4\)', mt(r'1{,}5\cdot4+4=10')),
    ], r'\(y=1{,}5x+4\)', r'Vilket \(y\)-värde hör till \(x=0\)? Det ger \(m\) direkt.')


def u_2_687(g):
    return en(g, [
        li(r'\(y\) ökar med 9 för varje 3 steg i \(x\)', mt(r'k=\dfrac93=3')),
        li(r'Gå två steg åt vänster från \(x=2\) till \(x=0\)', mt(r'm=13-2\cdot3=7')),
        li(r'Kontroll med \(x=8\)', mt(r'3\cdot8+7=31')),
    ], r'\(y=3x+7\)', r'Hur mycket ändras \(y\) för varje steg i \(x\)? Räkna sedan bakåt till \(x=0\).')


def u_2_708(g):
    return en(g, [
        li(r'Sätt in \(x=5\) och \(y=28\) i \(y=2x+b\)', mt(r'28=2\cdot5+b'), mt(r'b=28-10=18')),
        li(r'Kontroll med \(x=15\)', mt(r'2\cdot15+18=48')),
    ], r'\(b=18\)')


def u_2_737(g):
    return en(g, [
        li(r'\(y\) minskar lika mycket som \(x\) ökar', mt(r'k=\dfrac{3-5}{4-2}=\dfrac{-2}{2}=-1')),
        li(r'Linjen skär \(x\)-axeln i \((7,0)\)', p(r'Sju steg åt vänster till \(x=0\) ökar \(y\) med 7.'), mt(r'm=7')),
        li(r'Kontroll: \(x+y=7\) i varje kolumn', p(r'\(2+5\), \(4+3\), \(7+0\) och \(9+(-2)\) blir alla 7.')),
    ], r'\(y=-x+7\)', r'Räkna ut \(x+y\) i varje kolumn. Vad märker du?')


def u_2_742(g):
    return en(g, [
        li(r'\(y\) minskar med 6 när \(x\) ökar med 4', mt(r'k=\dfrac{5-11}{2-(-2)}=\dfrac{-6}{4}=-1{,}5')),
        li(r'\(x=0\) ligger mitt emellan \(x=-2\) och \(x=2\)', p(r'Då ligger \(y\) mitt emellan 11 och 5.'),
           mt(r'm=\dfrac{11+5}{2}=8')),
    ], r'\(y=-1{,}5x+8\)', r'Vilket \(x\)-värde ligger mitt emellan de två första kolumnerna?')


def u_2_744(g):
    return en(g, [
        li(r'Sätt in \((-2,-1)\) i \(y=ax+5\)', mt(r'-1=-2a+5'), mt(r'-6=-2a'), mt(r'a=3')),
        li(r'Sätt in \(x=3\) i \(y=3x+5\)', mt(r'y=3\cdot3+5=14')),
    ], '14')


def u_2_746(g):
    return en(g, [
        li(r'Skärningspunkterna är \((6,0)\) och \((0,3)\)', mt(r'm=3')),
        li(r'\(y\) minskar med 3 när \(x\) ökar med 6', mt(r'k=\dfrac{0-3}{6-0}=\dfrac{-3}{6}=-0{,}5')),
    ], r'\(y=-0{,}5x+3\)')


def u_2_748(g):
    return en(g, [
        li(r'\(y\) minskar med 6 när \(x\) ökar med 3', p(r'Det syns i kolumnerna \(x=2\) och \(x=5\).')),
        li(r'Från \(y=8\) till \(y=14\) ökar \(y\) med 6', p(r'Då har \(x\) minskat med 3.'), mt(r'x=2-3=-1')),
        li(r'Från \(x=5\) till \(x=8\) minskar \(y\) med 6', mt(r'y=2-6=-4'),
           tabell(['−1', '2', '5', '8'], ['14', '8', '2', '−4'])),
    ], r'\(x=-1\) och \(y=-4\)')


def u_2_751(g):
    return en(g, [
        li(r'Skärningspunkten ligger på \(y=2x+1\)', mt(r'y=2\cdot3+1=7'), p(r'Båda graferna går genom \((3,7)\).')),
        li(r'Sätt in \((3,7)\) i \(y=kx-5\)', mt(r'7=3k-5'), mt(r'12=3k'), mt(r'k=4')),
    ], r'\(k=4\)')


def u_2_753(g):
    return en(g, [
        li(r'Linje A: \(y\) ökar med 6 när \(x\) ökar med 3', mt(r'k=\dfrac{5-(-1)}{1-(-2)}=\dfrac63=2'),
           p(r'Ett steg åt vänster från \((1,5)\) ger \((0,3)\).'), mt(r'y=2x+3')),
        li(r'Linje B: \(y\) minskar med 6 när \(x\) ökar med 6', mt(r'k=\dfrac{6-12}{6-0}=-1'), mt(r'y=-x+12')),
        li(r'I skärningspunkten är \(y\)-värdena lika', mt(r'2x+3=-x+12'), mt(r'3x=9'), mt(r'x=3')),
        li(r'Sätt in \(x=3\) i \(y=-x+12\)', mt(r'y=-3+12=9')),
    ], r'\((3,9)\)')


def u_2_755(g):
    return en(g, [
        li('20 °C mer ger 36 °F mer', mt(r'k=\dfrac{68-32}{20-0}=\dfrac{36}{20}=1{,}8'),
           p(r'0 °C är 32 °F. Med \(x\) i grader Celsius och \(y\) i grader Fahrenheit blir'), mt(r'y=1{,}8x+32')),
        li(r'Samma tal på båda skalorna: \(y=x\)', mt(r'x=1{,}8x+32'), mt(r'-0{,}8x=32'),
           mt(r'x=\dfrac{32}{-0{,}8}=-40')),
        li(r'Kontroll med \(x=-40\)', mt(r'1{,}8\cdot(-40)+32=-72+32'), mt(r'-72+32=-40')),
    ], '−40 °C')


def u_2_756(g):
    return en(g, [
        li(r'De tre första kolumnerna har lika stora steg i \(x\)',
           p(r'\(y\) minskar med 3 när \(x\) ökar med 2, och \(y=5\) när \(x=0\).'),
           mt(r'k=\dfrac{-3}{2}=-1{,}5'), mt(r'y=5-1{,}5x')),
        li(r'Pröva formeln för \(x=4\) och \(x=8\)', mt(r'5-1{,}5\cdot4=-1'), mt(r'5-1{,}5\cdot8=-7'),
           p(r'Värdet vid \(x=8\) stämmer, men tabellen har 0 vid \(x=4\). Det är nollan som är fel.')),
    ], r'\(y=5-1{,}5x\)')


def u_2_757(g):
    return en(g, [
        li(r'De gamla \(y\)-värdena blir nya \(x\)-värden', p(r'Nu är till exempel \((2,4)\) en punkt på den nya grafen.'),
           tabell(['−8', '−4', '2'], ['−1', '1', '4'])),
        li(r'\(y\) ökar med 2 när \(x\) ökar med 4', mt(r'k=\dfrac{1-(-1)}{-4-(-8)}=\dfrac24=0{,}5')),
        li(r'Gå två steg åt vänster från \((2,4)\)', p(r'Då minskar \(y\) med 1.'), mt(r'm=4-1=3')),
    ], r'\(y=0{,}5x+3\)')


def u_2_760(g):
    return en(g, [
        li(r'\(y\) ökar med 20 när \(x\) ökar med 8', mt(r'k=\dfrac{26-6}{10-2}=\dfrac{20}{8}=2{,}5')),
        li(r'Sätt in \((2,6)\) i \(y=2{,}5x+m\)', mt(r'6=2{,}5\cdot2+m'), mt(r'm=1'), mt(r'y=2{,}5x+1')),
        li(r'I mittkolumnen är \(y=x+13\)', mt(r'2{,}5x+1=x+13'), mt(r'1{,}5x=12'), mt(r'x=8'), mt(r'y=8+13=21')),
        li(r'Kontroll med \(x=8\)', mt(r'2{,}5\cdot8+1=21')),
    ], r'\(x=8\) och \(y=21\)')


def u_2_762(g):
    return en(g, [
        li(r'Ordna \(y\)-värdena från störst till minst',
           p(r'Eftersom \(x\) ökar måste \(y\) antingen öka hela tiden eller minska hela tiden. För stigande ordning '
             r'måste alla fyra värdena flyttas. Fallande ordning får vi genom att byta plats på \(-5\) och 7.'),
           tabell(['−3', '−1', '2', '5'], ['11', '7', '1', '−5'])),
        li(r'Kontrollera att \(y\) minskar med 2 per steg',
           p(r'Från \(x=-3\) till \(x=-1\) minskar \(y\) med 4 på två steg. Sedan minskar \(y\) med 6 på tre steg, två '
             r'gånger.')),
        li(r'Ett steg åt höger från \(x=-1\) till \(x=0\)', mt(r'y=7-2=5')),
    ], '5')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
