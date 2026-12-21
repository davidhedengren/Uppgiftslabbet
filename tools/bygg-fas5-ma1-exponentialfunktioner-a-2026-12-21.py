r"""Kvalitetslyft fas 5, Ma1: exponentialfunktioner, första delen 2.09–2.375 (28 uppgifter, 2026-12-21).

Mallrubrikerna ”Förändringsfaktor: a = 1 + ökning eller a = 1 − minskning i decimalform” och ”Exponentialfunktion:
y = C · aˣ, där C är startvärdet …” stod i många facit utan att säga något om just uppgiften. Delkorten i 2.38 och
2.193 hade samma metodtext och ledtråd om formelbladet, delkorten i 2.190 hade tomma rader, och 2.37, 2.189 och
2.192 hade facit utan rubriker. ”Första hela året”-frågorna (2.36, 2.38, 2.188, 2.237) prövar nu hela år och har en
grafisk lösning med GeoGebra som alternativ. 2.39, 2.188, 2.192 och 2.237 hade < och > eller &lt; och &gt; i
formlerna. I 2.193 stod svarsinstruktionen ”Svara avrundat till hela tusental kronor” i uppgiften; den ligger nu i
delkortets kgInstruktion. Flervalen 2.253, 2.368, 2.369, 2.371 och 2.372 förklarar i facit varför de andra
alternativen är fel. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-exponentialfunktioner-a-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'exponentialfunktioner'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)
LIKA = re.compile(r'(?<![\w\\-])([xyt]) ?= ?(−?\d+)(?![\d,])')


def mb(t):
    """x = 0 och ensamma bokstäver x och y i löptext blir matematik."""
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


def grafiskt(funktion, niva, skarning):
    return li('Alternativ: lös grafiskt',
              p(rf'Rita \(y={funktion}\) och \(y={niva}\) i GeoGebra. Graferna skär varandra vid \(x\approx{skarning}\).'))


# ---------------------------------------------------------------- startvärde och förändringsfaktor ur formeln

def u_2_09(g):
    return en(g, [
        li('Förändringsfaktorn 1,08 betyder 108 % av föregående värde', mt(r'1{,}08=1+0{,}08'),
           p('Ökningen är 0,08 = 8 % per steg.')),
    ], '8 %')


def u_2_37(g):
    return delar(g, (
        [li(r'I \(y=C\cdot a^x\) är \(C\) värdet när \(x=0\)', mt(r'y=400\cdot1{,}06^0=400'))],
        '400', r'Vad blir \(y\) när \(x=0\)?'), (
        [li(r'Förändringsfaktorn är talet som upphöjs till \(x\)', mt(r'a=1{,}06'),
            p('För varje steg multipliceras värdet med 1,06.'))],
        '1,06', 'Vilket tal multipliceras värdet med för varje steg?'), (
        [li('0,88 är mindre än 1, så värdet minskar', mt(r'0{,}88=1-0{,}12'),
            p('Det som försvinner varje steg är 0,12 = 12 %.'))],
        'Värdet minskar med 12 % per steg.', 'Hur stor del saknas från 0,88 upp till 1?'))


def u_2_39(g):
    return en(g, [
        li('Förändringsfaktorn 0,92 är mindre än 1', mt(r'0{,}92\lt1'),
           p('För varje steg blir värdet 92 % av det föregående, alltså mindre.')),
    ], 'Värdet minskar.')


def u_2_187(g):
    return en(g, [
        li('Förändringsfaktorn 0,82 betyder att 82 % av värdet finns kvar', mt(r'0{,}82=1-0{,}18'),
           p('Det som försvinner varje år är 0,18 = 18 %.')),
    ], '18 %')


def u_2_241(g):
    return en(g, [
        li(r'Startvärdet är \(y\) när \(x=0\)', mt(r'y=200\cdot1{,}05^0=200\cdot1=200')),
    ], '200')


def u_2_366(g):
    return en(g, [
        li('Förändringsfaktorn 1,04 betyder 104 % av föregående värde', mt(r'1{,}04=1+0{,}04'),
           p('Ökningen är 0,04 = 4 % per steg.')),
    ], '4 %')


def u_2_367(g):
    return en(g, [
        li('Förändringsfaktorn 0,92 betyder att 92 % finns kvar', mt(r'0{,}92=1-0{,}08'),
           p('Minskningen är 0,08 = 8 % per tidsenhet.')),
    ], '8 %')


def u_2_368(g):
    return en(g, [
        li(r'Sätt in \(t=0\)', mt(r'N(0)=35\cdot1{,}18^0=35\cdot1=35'),
           p('35 är alltså värdet från början, startvärdet. Ökningen i procent syns i faktorn 1,18, inte i 35.')),
    ], 'Startvärdet')


def u_2_369(g):
    return en(g, [
        li('Båda modellerna har startvärdet 500', p('Då avgör förändringsfaktorn vilken som växer snabbast.')),
        li('1,07 är större än 1,03', p('B ökar med 7 % per tidsenhet och A med 3 %.')),
    ], 'B')


def u_2_370(g):
    return en(g, [
        li('Förändringsfaktorn 0,85 är andelen som finns kvar', mt(r'0{,}85=85\ \%'),
           p('Varje år finns 85 % av förra årets mängd kvar. Mängden minskar alltså med 15 %.')),
    ], '85 %')


def u_2_36(g):
    return delar(g, (
        [li(r'480 är värdet när \(t=0\)', mt(r'P(0)=480\cdot1{,}06^0=480'), p('Populationen är 480 från början.')),
         li('1,06 är förändringsfaktorn per år', mt(r'1{,}06=1+0{,}06'), p('Populationen ökar med 6 % per år.'))],
        '480 är antalet från början, och 1,06 betyder att populationen ökar med 6 % per år.',
        r'Vad blir \(P(0)\)? Vad betyder det att antalet multipliceras med 1,06 varje år?'), (
        [li('Pröva hela år nära gränsen', mt(r'P(6)=480\cdot1{,}06^6\approx681'), mt(r'P(7)=480\cdot1{,}06^7\approx722')),
         li('Populationen växer hela tiden', p('Efter 6 år är den under 700, och efter 7 år är den över 700.')),
         grafiskt(r'480\cdot1{,}06^x', '700', r'6{,}5')],
        '7 hela år',
        r'Beräkna \(P(t)\) för några hela år nära gränsen.'))


def u_2_264(g):
    return delar(g, (
        [li('Förändringsfaktorn 1,035 betyder 103,5 % av förra årets belopp', mt(r'1{,}035=1+0{,}035'),
            p('0,035 = 3,5 %.'))],
        '3,5 %', 'Skriv 1,035 som 1 plus ett decimaltal. Hur många procent är decimaltalet?'), (
        [li(r'Sätt in \(x=4\)', mt(r'K(4)=15\,000\cdot1{,}035^4'), mt(r'K(4)\approx15\,000\cdot1{,}1475\approx17\,213'))],
        'Cirka 17 213 kr', r'Räkna ut \(1{,}035^4\) och multiplicera med 15 000.'))


# ---------------------------------------------------------------- skriva och använda modeller

def u_2_38(g):
    return delar(g, (
        [li(r'Minskning med 14 %: förändringsfaktorn \(1-0{,}14\)', mt(r'a=0{,}86')),
         li(r'Värdet efter 4 år: \(y=C\cdot a^x\)', mt(r'120\,000\cdot0{,}86^4\approx65\,641'))],
        '65 641 kr',
        'Vilket tal multipliceras värdet med varje år när det minskar med 14 %?'), (
        [li('Pröva hela år', mt(r'120\,000\cdot0{,}86^4\approx65\,641'), mt(r'120\,000\cdot0{,}86^5\approx56\,451')),
         li('Värdet minskar varje år', p('Efter 4 år är värdet över 60 000 kr och efter 5 år under.')),
         grafiskt(r'120\,000\cdot0{,}86^x', r'60\,000', r'4{,}6')],
        'Efter 5 år',
        'Beräkna värdet för några hela år. När hamnar det under 60 000 kr?'))


def u_2_188(g):
    return delar(g, (
        [li(r'Minskning med 25 %: förändringsfaktorn \(1-0{,}25\)', mt(r'1-0{,}25=0{,}75')),
         li('Startmängden 80 mg multipliceras med 0,75 varje timme', mt(r'M(t)=80\cdot0{,}75^t'))],
        r'\(M(t)=80\cdot0{,}75^t\)'), (
        [li(r'Sätt in \(t=4\) i \(M(t)=80\cdot0{,}75^t\)', mt(r'M(4)=80\cdot0{,}75^4=25{,}3125')),
         li('Avrundat till en decimal', mt(r'M(4)\approx25{,}3'))],
        '25,3 mg'), (
        [li('Pröva hela timmar nära gränsen', mt(r'M(4)\approx25{,}3\gt20'), mt(r'M(5)\approx19{,}0\lt20')),
         li('Mängden minskar varje timme',
            p('Faktorn 0,75 är mindre än 1. Efter 5 timmar är mängden under 20 mg för första gången.')),
         grafiskt(r'80\cdot0{,}75^x', '20', r'4{,}8')],
        'Efter 5 timmar.'))


def u_2_190(g):
    return delar(g, (
        [li(r'Startvärdet är \(y\) när \(x=0\)', mt(r'y=2\,000\cdot1{,}4^0=2\,000\cdot1=2\,000'))],
        '2 000 bakterier', r'Vad blir \(1{,}4^0\)?'), (
        [li('Förändringsfaktorn 1,4 betyder 140 % av antalet timmen före', mt(r'1{,}4=1+0{,}4'), p('0,4 = 40 %.'))],
        'Antalet ökar med 40 % per timme.', 'Vad betyder det att antalet multipliceras med 1,4 varje timme?'), (
        [li(r'Sätt in \(x=4\)', mt(r'y=2\,000\cdot1{,}4^4'), mt(r'y=2\,000\cdot3{,}8416=7\,683{,}2')),
         li('Avrunda till två värdesiffror', mt(r'7\,683{,}2\approx7\,700'))],
        'Cirka 7 700 bakterier', r'Räkna ut \(1{,}4^4\) först och multiplicera sedan med startvärdet.'))


def u_2_191(g):
    return en(g, [
        li(r'Ökning med 20 %: förändringsfaktorn \(1+0{,}20\)', mt(r'a=1{,}20')),
        li(r'Startvärdet 300 multipliceras med 1,20 varje timme: \(y=C\cdot a^x\)', mt(r'N(t)=300\cdot1{,}20^t')),
    ], r'\(N(t)=300\cdot1{,}20^t\)')


def u_2_192(g):
    ut = delar(g, (
        [li(r'1,8 är höjden när \(n=0\)', mt(r'h(0)=1{,}8\cdot0{,}62^0=1{,}8'), p('Bollen släpps från 1,8 m.')),
         li('0,62 är förändringsfaktorn per studs', mt(r'0{,}62=1-0{,}38'),
            p('Efter varje studs når bollen 62 % av förra höjden. Höjden minskar med 38 % per studs.'))],
        '1,8 m är starthöjden, och 0,62 betyder att studshöjden minskar med 38 % per studs.',
        r'Vad är \(h(0)\)? Hur stor del av höjden finns kvar efter en studs?'), (
        [li(r'\(h(4)\) och \(h(5)\) är höjderna efter studs 4 och studs 5',
            p('Skillnaden är hur mycket lägre bollen studsar efter den femte studsen än efter den fjärde.'))],
        'Hur mycket studshöjden minskar mellan den fjärde och den femte studsen.',
        r'Vad betyder \(h(4)\) och \(h(5)\) var för sig?'), (
        [li(r'\(h(n)\lt0{,}25\) betyder att höjden är under 0,25 m',
            p('Olikheten frågar från vilken studs bollen studsar lägre än 0,25 m, alltså 25 cm.'))],
        'Från vilken studs är studshöjden lägre än 0,25 m?',
        r'Läs olikheten med ord: höjden efter \(n\) studsar är …'))
    ut['t'] = byt(ut.get('t', g['t']), ('&lt;', r'\lt '))
    ut['delar'][2]['t'] = byt(ut['delar'][2].get('t', g['spelDelar'][2]['t']), ('&lt;', r'\lt '))
    return ut


def u_2_193(g):
    fras = ' Svara avrundat till hela tusental kronor.'
    ut = delar(g, (
        [li(r'Minskning med 15 %: förändringsfaktorn \(1-0{,}15\)', mt(r'a=0{,}85')),
         li('Startvärdet 240 000 kr multipliceras med 0,85 varje år', mt(r'V(t)=240\,000\cdot0{,}85^t'))],
        r'\(V(t)=240\,000\cdot0{,}85^t\)', 'Hur stor del av värdet finns kvar efter ett år?'), (
        [li(r'Sätt in \(t=3\)', mt(r'V(3)=240\,000\cdot0{,}85^3'), mt(r'V(3)=240\,000\cdot0{,}614125'), mt(r'V(3)=147\,390'))],
        '147 390 kr', r'Multiplicera startvärdet med \(0{,}85^3\).'), (
        [li(r'Sätt in \(t=10\)', mt(r'V(10)=240\,000\cdot0{,}85^{10}\approx47\,250')),
         li('Avrundat till hela tusental kronor', mt(r'47\,250\approx47\,000'))],
        'Cirka 47 000 kr', 'Hur många gånger ska 0,85 användas på tio år?'))
    assert not g['spelDelar'][2].get('kgInstruktion'), g['id']
    ut['t'] = byt(ut.get('t', g['t']), (fras, ''))
    ut['delar'][2]['t'] = byt(ut['delar'][2].get('t', g['spelDelar'][2]['t']), (fras, ''))
    ut['delar'][2]['kgInstruktion'] = 'Avrunda till hela tusental kronor.'
    return ut


def u_2_371(g):
    return en(g, [
        li(r'Startvärdet 300 står framför: \(y=C\cdot a^t\)', mt(r'C=300')),
        li('Ökning med 5 % ger förändringsfaktorn 1,05', mt(r'y=300\cdot1{,}05^t'),
           p(r'\(300+0{,}05t\) ökar bara med 0,05 per år, och i \(1{,}05\cdot300^t\) har startvärdet och faktorn '
             r'bytt plats.')),
    ], r'\(300\cdot1{,}05^t\)')


def u_2_372(g):
    return en(g, [
        li('Minskning med 12 % ger förändringsfaktorn 0,88', mt(r'1-0{,}12=0{,}88')),
        li('Startvärdet 80 000 kr står framför', mt(r'V(t)=80\,000\cdot0{,}88^t'),
           p(r'Faktorn 1,12 skulle betyda en ökning, och \(80\,000-0{,}12t\) minskar bara med 0,12 kr per år.')),
    ], r'\(80\,000\cdot0{,}88^t\)')


def u_2_375(g):
    return en(g, [
        li('Ökning med 25 % ger förändringsfaktorn 1,25', mt(r'y=640\cdot1{,}25^t')),
        li(r'Sätt in \(t=3\)', mt(r'640\cdot1{,}25^3=640\cdot1{,}953125'), mt(r'640\cdot1{,}953125=1\,250')),
    ], '1 250 bakterier')


def u_2_237(g):
    return en(g, [
        li(r'\(A\) ökar med 40 kr varje år', p(r'\(A(x)=100+40x\) är en rät linje.')),
        li(r'\(B\) ökar med 15 % av ett belopp som hela tiden växer',
           p(r'Ökningen i \(B\) blir större för varje år. När den är större än 40 kr per år och fortsätter att växa, '
             r'hinner \(B\) ikapp och går förbi \(A\).')),
        li('Pröva hela år nära skärningen', mt(r'A(13)=100+40\cdot13=620'), mt(r'B(13)=100\cdot1{,}15^{13}\approx615'),
           mt(r'A(14)=100+40\cdot14=660'), mt(r'B(14)=100\cdot1{,}15^{14}\approx708')),
        li(r'Efter 13 år är \(B\lt A\), efter 14 år är \(B\gt A\)', p(r'Första hela året då \(B\) ger mer är år 14.')),
        li('Alternativ: lös grafiskt',
           p(r'Rita \(y=100+40x\) och \(y=100\cdot1{,}15^x\) i GeoGebra. Efter starten skär graferna varandra vid '
             r'\(x\approx13{,}1\).')),
    ], 'Det minsta antalet hela år är 14.', t=mb(g['t']).replace('&gt;', r'\gt '))


# ---------------------------------------------------------------- bestämma förändringsfaktorn

def u_2_186(g):
    return en(g, [
        li(r'Dela \(f(5)\) med \(f(2)\) så att \(C\) försvinner', mt(r'\dfrac{f(5)}{f(2)}=\dfrac{C\cdot a^5}{C\cdot a^2}=a^3'),
           mt(r'a^3=\dfrac{486}{18}=27')),
        li('Vilket tal upphöjt till 3 blir 27?', mt(r'3^3=27'), mt(r'a=3')),
        li(r'Sätt in \(a=3\) i \(f(2)=18\)', mt(r'C\cdot3^2=18'), mt(r'9C=18'), mt(r'C=2')),
        li(r'Kontroll med \(f(5)\)', mt(r'2\cdot3^5=2\cdot243=486')),
    ], r'\(C=2\) och \(a=3\), alltså \(f(x)=2\cdot3^x\).')


def u_2_249(g):
    return en(g, [
        li(r'Startvärdet 500 och okänd faktor \(a\): \(y=C\cdot a^x\)', mt(r'y=500\cdot a^x')),
        li('Efter två år är populationen 720', mt(r'500\cdot a^2=720'), mt(r'a^2=\dfrac{720}{500}=1{,}44')),
        li('Förändringsfaktorn är positiv', mt(r'a=\sqrt{1{,}44}=1{,}2'), p('1,2 = 1 + 0,2, alltså 20 % ökning per år.')),
        li('Kontroll år för år', mt(r'500\cdot1{,}2=600'), mt(r'600\cdot1{,}2=720')),
    ], 'Förändringsfaktorn är 1,2, alltså en ökning med 20 % per år.',
        r'Skriv \(500a^2=720\). Jämför sedan \(a\) med 1 för att få procentsatsen.')


def u_2_373(g):
    return en(g, [
        li('Förändringsfaktorn är det nya värdet delat med det gamla', mt(r'\dfrac{550}{500}=1{,}10')),
        li('Kontroll med startvärdet', mt(r'500\cdot1{,}10=550')),
    ], '1,10')


def u_2_374(g):
    return en(g, [
        li('Procent över flera steg kan inte delas med antalet steg',
           p('Vid exponentiell förändring multipliceras värdet med samma faktor varje steg. 22 % två gånger blir inte '
             '44 %:'), mt(r'1{,}22\cdot1{,}22\approx1{,}49')),
        li(r'Två steg med faktorn \(a\)', mt(r'200\cdot a^2=288'), mt(r'a^2=1{,}44'), mt(r'a=1{,}2')),
        li('Kontroll steg för steg', mt(r'200\cdot1{,}2=240'), mt(r'240\cdot1{,}2=288')),
    ], 'Nils har fel. Ökningen är 20 % per steg.',
        t=byt(g['t'], ('varför han har fel', 'varför Nils har fel')))


# ---------------------------------------------------------------- grafer

def u_2_189(g):
    return delar(g, (
        [li(r'\(f(0)\) är där kurvan skär \(y\)-axeln', mt(r'f(0)=5'))],
        r'\(f(0)=5\)', r'Var skär kurvan \(y\)-axeln?'), (
        [li(r'Gå upp från \(x=3\) till kurvan', p(r'Kurvan går genom \((3,40)\).'), mt(r'f(3)=40'))],
        r'\(f(3)=40\)', r'Följ den lodräta linjen vid \(x=3\) upp till kurvan.'), (
        [li(r'Läs av värden vid hela \(x\)', p(r'\(f(0)=5\), \(f(1)=10\), \(f(2)=20\) och \(f(3)=40\).')),
         li('Förändringsfaktorn är kvoten mellan två värden i rad', mt(r'\dfrac{10}{5}=\dfrac{20}{10}=\dfrac{40}{20}=2'),
            p('Värdet fördubblas för varje steg åt höger.'), mt(r'f(x)=5\cdot2^x'))],
        'Förändringsfaktorn är 2, eftersom värdet fördubblas för varje steg åt höger.',
        'Dela ett värde med värdet ett steg till vänster. Blir kvoten densamma hela tiden?'))


def u_2_253(g):
    return en(g, [
        li(r'Grafen skär \(y\)-axeln vid 3', p(r'Alternativet \(y=3\cdot1{,}25^x\) har startvärdet 3.')),
        li('Grafen är böjd och blir brantare åt höger',
           p(r'Det passar en exponentialfunktion med förändringsfaktor större än 1. \(y=2x+3\) är en rät linje och '
             r'kan inte vara böjd.')),
    ], r'\(y=3\cdot1{,}25^x\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
