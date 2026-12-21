r"""Kvalitetslyft fas 5, Ma1: jamfora_modeller, andra delen 2.532–2.544 och 6.06–6.41 (19 uppgifter, 2026-12-21).

2.532–2.537 hade samma ledtråd (”Ökar värdet med ett fast antal (linjärt) eller med en fast faktor
(exponentiellt)?”), och 2.538–2.540 och 2.541–2.543 hade också samma ledtråd tre och tre. I 2.538–2.540 stod ”k r”
inne i formeln, och facit hade metodetiketten ”A:”. 2.541–2.543 hade båda modellerna på en rad med \qquad. 6.07
saknade svarsrad, och 6.27 använde ordet extrapolera, som inte används i uppgifterna (användarbeslut 2026-10-22).
Flervalen förklarar nu varför de andra alternativen är fel. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-jamfora-modeller-b-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'jamfora_modeller'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)
LIKA = re.compile(r'(?<![\w\\-])([xy]) ?= ?(−?\d+)(?![\d,])')


def mb(t):
    """x = 4 och ensamma bokstäver x och y i löptext blir matematik."""
    def text(b):
        b = LIKA.sub(lambda m: r'\({}={}\)'.format(m[1], m[2].replace('−', '-')), b)
        return ''.join(c if BITAR.fullmatch(c) else re.sub(r'(?<![\w\\-])([xy])(?!\w)', r'\\(\1\\)', c)
                       for c in BITAR.split(b))
    return ''.join(b if BITAR.fullmatch(b) else text(b) for b in BITAR.split(t))


def texter(g, ledtrad=True):
    falt = ('t', 'spelIntro', 'ledtrad') if ledtrad else ('t', 'spelIntro')
    ut = {k: mb(g[k]) for k in falt if g.get(k) and mb(g[k]) != g[k]}
    if g.get('spelDelar'):
        ut['delar'] = [{'t': mb(d['t'])} if mb(d['t']) != d['t'] else {} for d in g['spelDelar']]
    return ut


def en(g, steg, svar, ledtrad=None, **ovr):
    tx = texter(g, ledtrad is None)
    if 't' in ovr:
        tx.pop('t', None)
    return sla_ihop(enkel(steg, svar, ledtrad=ledtrad, **ovr), tx)


def delar(g, *d):
    return sla_ihop(delf(g, *d), texter(g, not g.get('spelDelar')))


def byt(text, *par):
    for o, n in par:
        assert text.count(o) == 1, o
        text = text.replace(o, n)
    return text


# ---------------------------------------------------------------- välja modelltyp

def u_2_532(g):
    return en(g, [
        li(r'Lika många enheter varje år: \(x\) står bara i första graden', mt(r'y=200+30x'),
           p('Värdet ökar med 30 för varje år.')),
        li('Därför passar inte de andra',
           p(r'\(200\cdot1{,}3^x\) ökar med 30 % per år, \(200\cdot0{,}7^x\) minskar, och \(30x^2\) ökar olika mycket '
             r'varje år.')),
    ], r'\(y=200+30x\)', r'Vilken modell ökar med samma tal när \(x\) ökar med 1?')


def u_2_533(g):
    return en(g, [
        li('Lika många procent varje år: samma förändringsfaktor', mt(r'y=500\cdot1{,}08^x'),
           p('Värdet multipliceras med 1,08 varje år, alltså en ökning med 8 %.')),
        li('Därför passar inte de andra',
           p(r'\(500+8x\) och \(8x+500x\) ökar med lika många enheter varje år, och \(500-8x\) minskar.')),
    ], r'\(y=500\cdot1{,}08^x\)', 'Leta efter en modell där värdet multipliceras med samma tal varje år.')


def u_2_534(g):
    return en(g, [
        li('Lika stor ökning varje månad ger en linjär modell', p('Värdet ökar med 50 kr varje månad.')),
        li('Inte exponentiell och inte en potensfunktion',
           p('En exponentiell modell ökar med samma procent, och en modell med \\(x^2\\) ökar olika mycket varje '
             'gång.')),
    ], 'Linjär', 'Ökar värdet med lika många kronor eller med lika många procent varje månad?')


def u_2_535(g):
    return en(g, [
        li('Halvering betyder att värdet multipliceras med 0,5 varje vecka',
           p('Samma faktor varje vecka ger en exponentiell modell.')),
        li('Inte linjär', p('En linjär modell minskar med lika mycket varje vecka. Vid halvering blir minskningen '
                            'mindre och mindre.')),
    ], 'Exponentiell', 'Vilket tal multipliceras värdet med varje vecka?')


def u_2_536(g):
    return en(g, [
        li('Kvoten mellan intilliggande värden är densamma', mt(r'\dfrac{6}{3}=\dfrac{12}{6}=\dfrac{24}{12}=2'),
           p(r'Startvärdet är 3 och förändringsfaktorn 2, alltså \(y=3\cdot2^x\).')),
        li(r'Pröva de andra i \(x=2\)', p(r'\(3\cdot2+3=9\), \(3+2\cdot2=7\) och \(6\cdot2=12\), men \(6\cdot0=0\) '
                                          r'stämmer inte med 3 vid \(x=0\).')),
    ], r'\(y=3\cdot2^x\)', 'Dela varje värde med värdet före. Blir kvoten densamma?')


def u_2_537(g):
    return en(g, [
        li('Skillnaden mellan intilliggande värden är densamma', mt(r'16-10=22-16=28-22=6'),
           p(r'Startvärdet är 10 och ökningen 6 per steg, alltså \(y=10+6x\).')),
        li(r'Pröva de andra', p(r'\(10\cdot6^x\) ger 60 vid \(x=1\), \(16x\) ger 0 vid \(x=0\), och '
                                r'\(10\cdot1{,}6^x\) ger 25,6 vid \(x=2\).')),
    ], r'\(y=10+6x\)', 'Räkna ut skillnaden mellan värdena i tabellen. Är den densamma hela tiden?')


def u_2_544(g):
    return en(g, [
        li(r'Talet framför \(x\) är ökningen per år',
           p(r'När \(x\) ökar med 1 ökar \(y\) med 15. 200 är beståndet från början.')),
    ], 'Beståndet växer med 15 enheter per år.', r'Vad händer med \(y\) när \(x\) ökar med 1?',
        t=byt(g['t'], ('modellen y = 200 + 15x', r'modellen \(y=200+15x\)')))


# ---------------------------------------------------------------- jämföra två planer

def u_2_538(g):
    return en(g, [
        li('Plan A ökar med 50 kr per år', mt(r'1\,000+50\cdot3=1\,150')),
        li('Plan B ökar med 8 % per år', mt(r'1\,000\cdot1{,}08^3\approx1\,260')),
        li('Jämför', p('Redan efter 3 år är plan B värd mest, eftersom 8 % av 1 000 kr är mer än 50 kr.')),
    ], 'A: 1 150 kr, B: cirka 1 260 kr', 'Hur mycket är 8 % av 1 000 kr jämfört med 50 kr?')


def u_2_539(g):
    return en(g, [
        li('Plan A ökar med 400 kr per år', mt(r'5\,000+400\cdot5=7\,000')),
        li('Plan B ökar med 6 % per år', mt(r'5\,000\cdot1{,}06^5\approx6\,691')),
        li('Jämför', p('6 % av 5 000 kr är 300 kr, mindre än 400 kr. Efter 5 år har B inte hunnit ikapp A.')),
    ], 'A: 7 000 kr, B: cirka 6 691 kr', r'Skriv plan B som \(5\,000\cdot1{,}06^x\) och sätt in \(x=5\).')


def u_2_540(g):
    return en(g, [
        li('Plan A ökar med 150 kr per år', mt(r'2\,000+150\cdot10=3\,500')),
        li('Plan B ökar med 5 % per år', mt(r'2\,000\cdot1{,}05^{10}\approx3\,258')),
        li('Jämför', p('5 % av 2 000 kr är 100 kr, så B börjar långsammare. Efter 10 år ligger A fortfarande före.')),
    ], 'A: 3 500 kr, B: cirka 3 258 kr', 'Räkna ut båda planerna för 10 år. Plan B multipliceras med 1,05 varje år.')


def u_2_541(g):
    return en(g, [
        li(r'Sätt in \(x=4\) i båda modellerna', mt(r'A:\ 800+60\cdot4=1\,040'), mt(r'B:\ 800\cdot1{,}07^4\approx1\,048{,}6')),
        li('Jämför', p('B ger lite mer, eftersom 7 % av 800 är 56 och ökningen sedan växer.')),
    ], 'Modell B', r'Räkna ut \(1{,}07^4\) och jämför \(800\cdot1{,}07^4\) med \(800+240\).')


def u_2_542(g):
    return en(g, [
        li(r'Sätt in \(x=6\) i båda modellerna', mt(r'A:\ 1\,500-100\cdot6=900'), mt(r'B:\ 1\,500\cdot0{,}93^6\approx970{,}5')),
        li('Jämför', p('B minskar med 7 % av ett värde som blir mindre, så B tappar mindre och mindre för varje steg.')),
    ], 'Modell B', r'Hur mycket har A minskat efter 6 steg? Räkna sedan ut \(0{,}93^6\) för B.')


def u_2_543(g):
    return en(g, [
        li(r'Sätt in \(x=4\) i båda modellerna', mt(r'A:\ 300+45\cdot4=480'), mt(r'B:\ 300\cdot1{,}12^4\approx472{,}1')),
        li('Jämför', p('Efter 4 steg ligger A fortfarande lite före, men B ökar mer för varje steg.')),
    ], 'Modell A', r'Räkna ut \(300+45\cdot4\) och \(300\cdot1{,}12^4\).')


# ---------------------------------------------------------------- ställa upp och begränsa modeller

def u_6_06(g):
    return en(g, [
        li(r'Startvärdet är vattnet som finns vid \(t=0\)', mt(r'V(0)=30')),
        li(r'12 liter till varje minut, \(12t\) liter på \(t\) minuter', mt(r'V(t)=30+12t')),
    ], r'\(V(t)=30+12t\)')


def u_6_26(g):
    return en(g, [
        li('En minskning med 7 % lämnar 93 % kvar varje år', mt(r'1-0{,}07=0{,}93')),
        li(r'Startvärdet 8 500 kr multipliceras med 0,93 en gång per år', mt(r'V(n)=8\,500\cdot0{,}93^n')),
    ], r'\(V(n)=8\,500\cdot0{,}93^n\)')


def u_6_07(g):
    return en(g, [
        li('Modellen gäller tills 24 liter återstår', mt(r'240-12t=24'), mt(r'12t=216'), mt(r't=18')),
        li(r'Definitionsmängd: tiderna \(t\) som modellen används för', mt(r'0\le t\le18'),
           p('Tiden räknas i minuter från start.')),
        li(r'Värdemängd: volymerna \(V\) som modellen ger', mt(r'24\le V\le240'),
           p('Volymen minskar från 240 liter till 24 liter.')),
    ], r'Definitionsmängd \(0\le t\le18\) minuter och värdemängd \(24\le V\le240\) liter.')


def u_6_25(g):
    return delar(g, (
        [li('Startvärdet 300 liter minskar med 25 liter varje minut', mt(r'V(t)=300-25t'))],
        r'\(V(t)=300-25t\)'), (
        [li('Karet är tomt när modellen ger 0 liter', mt(r'300-25t=0'), mt(r't=12')),
         li('Modellen gäller från start tills karet är tomt', mt(r'0\le t\le12'),
            p('Efter 12 minuter rinner inget mer ut, men modellen skulle fortsätta minska.'))],
        r'\(0\le t\le12\) minuter. Efter 12 minuter är karet tomt.'), (
        [li('20 minuter ligger utanför definitionsmängden',
            p(r'Karet är tomt redan efter 12 minuter. \(V(20)=-200\) liter är ingen verklig vattenmängd, så Jonas '
              r'har använt modellen där den inte gäller.'))],
        'Jonas har satt in en tid efter att karet redan är tomt.'))


def u_6_27(g):
    return en(g, [
        li('Modellen säger att trädet växer 0,35 m varje år, hur länge som helst',
           mt(r'H(100)=1{,}2+0{,}35\cdot100=36{,}2'), mt(r'H(300)=1{,}2+0{,}35\cdot300=106{,}2'),
           p('Ett träd som är över 100 meter högt är inte rimligt. Träd växer långsammare när de blir äldre.')),
        li('Därför passar inte de andra alternativen',
           p('Lutningen 0,35 är positiv, så modellen ger aldrig minskande höjd. Linjära modeller kan fungera för höjd '
             'under en begränsad tid, och 1,2 m är en rimlig starthöjd.')),
    ], 'Träd kan inte fortsätta öka exakt 0,35 m per år hur länge som helst; biologisk tillväxt förändras och '
       'begränsas.', r'Vad säger modellen om trädets höjd efter 100 år?')


def u_6_41(g):
    return delar(g, (
        [li('Startvärdet 100 minskar med 8 procentenheter varje timme', mt(r'B(t)=100-8t'),
            p('Procentenheter är en fast mängd, så modellen är linjär.'))],
        r'\(B(t)=100-8t\)', 'Vad är laddningen från början, och hur mycket försvinner varje timme?'), (
        [li('Sätt laddningen till 0', mt(r'100-8t=0'), mt(r'8t=100'), mt(r't=12{,}5'))],
        'Efter 12,5 timmar', r'Lös \(100-8t=0\).'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
