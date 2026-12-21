r"""Kvalitetslyft fas 5, Ma1: exponentialfunktioner, andra delen 2.401–2.547 (24 uppgifter, 2026-12-21).

Facit hade ”Nyckelidé:”, ”Steg 1:”, \Rightarrow-kedjor eller mallrubriken ”Exponentialfunktion: y = C · aˣ, där C är
startvärdet …”. 2.520–2.525 hade samma ledtråd (”I y = C · aˣ är C startvärdet och a förändringsfaktorn.”), och
delkorten i 2.420 hade samma ledtråd och facit utan uträkning. 2.453 och 2.547 hade avrundningskravet i uppgiften;
det ligger nu i kgInstruktion. 2.453 löses med två kvadratrötter i stället för fjärde roten, och 2.547 jämför tre
timmar i taget i stället för att räkna med \(2^{1/3}\), eftersom uppgifterna också finns i Ma1a. Svaren är
oförändrade.

Kör: python3 tools/bygg-fas5-ma1-exponentialfunktioner-b-2026-12-21.py [--skriv]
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
    """x = 3 och ensamma bokstäver x och y i löptext blir matematik."""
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


# ---------------------------------------------------------------- förändringsfaktorn

def u_2_402(g):
    return en(g, [
        li('En ökning med 8 % ger 108 % av föregående värde', mt(r'100\ \%+8\ \%=108\ \%')),
        li('Skriv 108 % som decimaltal', mt(r'108\ \%=1{,}08')),
    ], '1,08')


def u_2_403(g):
    return en(g, [
        li('Efter en minskning med 8 % finns 92 % kvar', mt(r'100\ \%-8\ \%=92\ \%')),
        li('Skriv 92 % som decimaltal', mt(r'92\ \%=0{,}92'), p('Faktorn är mindre än 1 eftersom värdet minskar.')),
    ], '0,92')


def u_2_449(g):
    return en(g, [
        li(r'Förändringsfaktorn är talet som upphöjs till \(t\)', mt(r'a=1{,}035')),
        li('Det som ligger över 1 är ökningen', mt(r'1{,}035=1+0{,}035'), p('0,035 = 3,5 %.')),
    ], '3,5 % per år')


def u_2_450(g):
    return en(g, [
        li('0,88 är andelen som finns kvar efter varje tidsenhet',
           p('Faktorn är mindre än 1, så värdet minskar. Efter varje tidsenhet finns 88 % av det förra värdet kvar.')),
        li('Minskningen är det som saknas upp till 1', mt(r'1-0{,}88=0{,}12'),
           p('0,12 = 12 %. Svarar man 88 % har man angett det som blir kvar, inte det som försvinner.')),
    ], 'En minskning med 12 % per tidsenhet.')


def u_2_451(g):
    return en(g, [
        li('Ökning med 30 % ger faktorn 1,30, minskning med 30 % faktorn 0,70', mt(r'1+0{,}30=1{,}30'),
           mt(r'1-0{,}30=0{,}70')),
        li('Förändringar efter varandra multipliceras', mt(r'1{,}30\cdot0{,}70=0{,}91')),
        li('Jämför den totala faktorn med 1', mt(r'1-0{,}91=0{,}09'), p('Värdet har minskat med 9 %.')),
        li('Varför tar de inte ut varandra?',
           p('Minskningen räknas på det högre värdet. Med 100 kr från början: 100 kr blir 130 kr, och 30 % av 130 kr '
             'är 39 kr, så det blir 91 kr kvar.')),
    ], 'Faktorn är 0,91, alltså en minskning med 9 %.',
        'Gör om varje procentförändring till en faktor och multiplicera faktorerna. Jämför produkten med 1; '
        'procenttalen ska inte adderas.')


def u_2_520(g):
    return en(g, [
        li('Förändringsfaktorn 1,06 betyder 106 % av förra årets värde', mt(r'1{,}06=1+0{,}06'),
           p('Värdet ökar med 0,06 = 6 % per år.')),
    ], '6 %', 'Vilket tal står under exponenten? Hur mycket större än 1 är det?',
        t=byt(g['t'], ('efter t år', r'efter \(t\) år')))


def u_2_521(g):
    return en(g, [
        li('Förändringsfaktorn 0,85 betyder att 85 % finns kvar efter en timme', mt(r'1-0{,}85=0{,}15'),
           p('Det som försvinner varje timme är 0,15 = 15 %.')),
    ], '15 %', 'Hur stor del av läkemedlet finns kvar efter en timme? Hur mycket har då försvunnit?',
        t=byt(g['t'], ('efter t timmar', r'efter \(t\) timmar')))


def u_2_522(g):
    return en(g, [
        li(r'Sätt in \(t=0\)', mt(r'P(0)=3\,500\cdot1{,}02^0'), mt(r'P(0)=3\,500\cdot1=3\,500'),
           p('3 500 är startvärdet, populationen från början.')),
    ], '3 500', r'Vad blir \(1{,}02^0\)?')


def u_2_525(g):
    return en(g, [
        li('En ökning med 3 % ger 103 % av förra årets invånarantal', mt(r'1+0{,}03=1{,}03'),
           p('Invånarantalet 40 000 är startvärdet och påverkar inte faktorn.')),
    ], '1,03', 'Hur många procent av förra årets invånarantal bor i staden året efter? Skriv det som decimaltal.')


def u_2_404(g):
    return en(g, [
        li(r'Startvärdet 300 står framför och faktorn 1,05 upphöjs till \(t\)', mt(r'300\cdot1{,}05^t'),
           p(r'Varje år multipliceras värdet med 1,05, och efter \(t\) år har det gjorts \(t\) gånger.')),
        li('Därför fungerar inte de andra',
           p(r'\(300+1{,}05t\) ökar bara med 1,05 per år, \(300\cdot0{,}95^t\) minskar med 5 % per år, och i '
             r'\(1{,}05\cdot300^t\) har startvärdet och faktorn bytt plats.')),
    ], r'\(300\cdot1{,}05^t\)')


# ---------------------------------------------------------------- beräkna värden

def u_2_401(g):
    return en(g, [
        li(r'Mängden från början är startvärdet', mt(r'f(0)=120')),
        li('Efter ett steg multipliceras mängden med 1,08', mt(r'f(1)=120\cdot1{,}08=129{,}6')),
        li('Ökningen är skillnaden', mt(r'129{,}6-120=9{,}6')),
    ], '9,6', r'Räkna ut \(f(0)\) och \(f(1)\) och ta skillnaden. Frågan gäller hur mycket mängden ökar, inte hur '
              r'många procent.')


def u_2_405(g):
    return en(g, [
        li('Startvärdet 200 multipliceras med 1,10 en gång per år', mt(r'200\cdot1{,}10^3')),
        li('Räkna potensen först', mt(r'1{,}10^3=1{,}331'), mt(r'200\cdot1{,}331=266{,}2')),
    ], '266,2')


def u_2_412(g):
    return en(g, [
        li('Två steg betyder att faktorn 0,92 används två gånger', mt(r'0{,}92^2=0{,}8464'),
           p('Startvärdet 1 200 behövs inte, eftersom frågan gäller andelen.')),
        li('Skriv andelen i procent', mt(r'0{,}8464=84{,}64\ \%')),
    ], '84,64 %')


def u_2_417(g):
    return en(g, [
        li(r'Sätt in \(x=4\)', mt(r'f(4)=3\cdot1{,}2^4')),
        li('Potensen räknas före multiplikationen', mt(r'1{,}2^4=2{,}0736'), mt(r'3\cdot2{,}0736\approx6{,}221')),
    ], '6,221')


def u_2_418(g):
    return en(g, [
        li(r'Sätt in \(x=3\)', mt(r'f(3)=80\cdot0{,}85^3')),
        li('Potensen räknas först', mt(r'0{,}85^3=0{,}614125'), mt(r'80\cdot0{,}614125\approx49{,}13')),
        li('Rimligt', p('Faktorn 0,85 är mindre än 1, så värdet ska bli mindre än startvärdet 80.')),
    ], '49,13')


def u_2_523(g):
    return en(g, [
        li(r'Sätt in \(x=3\): kontot växer med 4 % tre gånger', mt(r'y=5\,000\cdot1{,}04^3')),
        li('Räkna potensen först', mt(r'1{,}04^3=1{,}124864'), mt(r'5\,000\cdot1{,}124864\approx5\,624')),
    ], '5 624', r'Räkna ut \(1{,}04^3\) först och multiplicera sedan med 5 000.')


def u_2_524(g):
    return en(g, [
        li('Två år ger två minskningar med faktorn 0,8', mt(r'V(2)=180\,000\cdot0{,}8^2')),
        li('Räkna potensen först', mt(r'0{,}8^2=0{,}64'), mt(r'180\,000\cdot0{,}64=115\,200')),
    ], '115 200 kr', r'Vad blir \(0{,}8^2\)? Multiplicera sedan med bilens värde från början.')


def u_2_452(g):
    return en(g, [
        li('Räntan 2,5 % ger förändringsfaktorn 1,025', mt(r'1+0{,}025=1{,}025')),
        li('Räntan läggs till varje år i 8 år', mt(r'K=24\,000\cdot1{,}025^8'), mt(r'K\approx24\,000\cdot1{,}2184'),
           mt(r'K\approx29\,242')),
        li('Rimligt: lite mer än utan ränta på ränta', mt(r'24\,000\cdot0{,}025\cdot8=4\,800'),
           p('Utan ränta på räntan hade räntan blivit 4 800 kr. Nu blir den 5 242 kr, eftersom också tidigare års '
             'ränta ger ränta.')),
    ], 'Cirka 29 242 kr')


# ---------------------------------------------------------------- bestämma faktorn

def u_2_406(g):
    return en(g, [
        li(r'\(f(0)\) är startvärdet \(C\)', mt(r'C=50')),
        li(r'Sätt in \(f(2)=72\)', mt(r'50\cdot a^2=72'), mt(r'a^2=\dfrac{72}{50}=1{,}44')),
        li('Förändringsfaktorn är positiv', mt(r'a=\sqrt{1{,}44}=1{,}20')),
        li('Kontroll', mt(r'50\cdot1{,}20^2=50\cdot1{,}44=72')),
    ], r'\(a=1{,}20\)', r'Vad är \(f(0)\) i \(C\cdot a^x\)? Använd sedan \(f(2)=72\).')


def u_2_419(g):
    return en(g, [
        li(r'Sätt in \(x=2\) och \(f(2)=20\)', mt(r'5\cdot b^2=20'), mt(r'b^2=4')),
        li('En förändringsfaktor är positiv', mt(r'b=\sqrt{4}=2'), p('Värdet fördubblas för varje steg.')),
    ], r'\(b=2\)', r'Sätt in \(x=2\) och \(f(2)=20\). Dela sedan bort 5.')


def u_2_411(g):
    return en(g, [
        li(r'När \(x\) ökar med 2 används faktorn 1,08 två gånger', mt(r'1{,}08^2=1{,}1664'),
           p('Startvärdet 250 påverkar inte den procentuella förändringen.')),
        li('Jämför med 1', mt(r'1{,}1664=1+0{,}1664'), p('0,1664 = 16,64 %. Det är mer än 2 · 8 % = 16 %.')),
    ], '16,64 %')


def u_2_420(g):
    return delar(g, (
        [li(r'Sätt in \(x=3\) och \(f(3)=64\)', mt(r'100\cdot b^3=64'), mt(r'b^3=0{,}64')),
         li('Vilket tal upphöjt till 3 blir 0,64?', mt(r'b=\sqrt[3]{0{,}64}\approx0{,}862')),
         li('Kontroll', mt(r'100\cdot0{,}862^3\approx64'))],
        r'\(b\approx0{,}862\)', r'Dela med 100. Vilket tal blir 0,64 när det upphöjs till 3?'), (
        [li('Faktorn är mindre än 1, så funktionen minskar', mt(r'b=\sqrt[3]{0{,}64}\approx0{,}8618')),
         li('Minskningen är det som saknas upp till 1', mt(r'1-0{,}8618=0{,}1382'), p('0,1382 ≈ 13,8 %.'))],
        'Cirka 13,8 % minskning per steg.', 'Jämför faktorn med 1. Avrunda först när du har procenttalet.'))


def u_2_453(g):
    return en(g, [
        li(r'Startvärdet 400 och okänd faktor \(a\) per timme', mt(r'N(t)=400\cdot a^t')),
        li('Efter 4 timmar finns 2 500 celler', mt(r'400\cdot a^4=2\,500'), mt(r'a^4=6{,}25')),
        li(r'\(a^4\) är \(a^2\) i kvadrat, så dra roten ur två gånger', mt(r'a^2=\sqrt{6{,}25}=2{,}5'),
           mt(r'a=\sqrt{2{,}5}\approx1{,}581')),
        li('Kontroll', mt(r'400\cdot1{,}581^4\approx2\,500'), p('Antalet ökar alltså med cirka 58 % per timme.')),
    ], r'\(a\approx1{,}581\)', r'Skriv en ekvation med \(a^4\). Tänk på att \(a^4=(a^2)^2\).',
        t=byt(g['t'], (' med tre decimaler', '')), kgInstruktion='Avrunda till tre decimaler.')


# ---------------------------------------------------------------- två kulturer

def u_2_547(g):
    assert not g.get('kgInstruktion'), g['id']
    return en(g, [
        li('Jämför tre timmar i taget',
           p('Under tre timmar fördubblas kultur A. Kultur B multipliceras med'), mt(r'1{,}2^3=1{,}728'),
           p('A växer alltså snabbare och kommer till slut ikapp B, trots att B har fler bakterier från början.')),
        li('En formel för varje kultur',
           p(r'A fördubblas en gång var tredje timme, alltså \(\dfrac{t}{3}\) gånger på \(t\) timmar.'),
           mt(r'A(t)=500\cdot2^{t/3}'), mt(r'B(t)=4\,000\cdot1{,}2^t')),
        li('Pröva några tider',
           mt(r'A(42{,}6)\approx9{,}41\cdot10^6'), mt(r'B(42{,}6)\approx9{,}44\cdot10^6'),
           mt(r'A(42{,}7)\approx9{,}63\cdot10^6'), mt(r'B(42{,}7)\approx9{,}62\cdot10^6'),
           p('Vid 42,6 timmar har B fler bakterier och vid 42,7 timmar A. Kulturerna är lika stora vid ungefär 42,7 '
             'timmar.')),
        li('Alternativ: lös grafiskt',
           p(r'Rita \(y=500\cdot2^{x/3}\) och \(y=4\,000\cdot1{,}2^x\) i GeoGebra. Graferna skär varandra vid '
             r'\(x\approx42{,}7\).')),
    ], 'Efter cirka 42,7 timmar',
        r'Jämför tillväxten under tre timmar: A fördubblas, och B multipliceras med \(1{,}2^3\). Skriv sedan en formel '
        r'för varje kultur.',
        t=byt(g['t'], (' och svara i timmar med en decimal', '')), kgInstruktion='Svara i timmar med en decimal.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
