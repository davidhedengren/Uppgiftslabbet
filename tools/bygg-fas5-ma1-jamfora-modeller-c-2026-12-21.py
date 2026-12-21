r"""Kvalitetslyft fas 5, Ma1: jamfora_modeller, tredje delen 6.53–6.140 och 8.19 (23 uppgifter, 2026-12-21).

Facit saknade rubriker och ofta svarsrad, och flera hade svaret i fetstil i stället för ”Svar:”. 6.59, 6.60 och
6.84 använde ordet extrapolation (i facit, ledtråd och ett flervalsalternativ), som inte används i uppgifterna
(användarbeslut 2026-10-22). Olikheten i 6.88 är en andragradsolikhet; den löses nu grafiskt med en SVG-graf och
pq-formeln som alternativ. Flervalen förklarar varför de andra alternativen är fel, och tabellen i 8.19 har fått
samma utseende som bankens övriga tabeller. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-jamfora-modeller-c-2026-12-21.py [--skriv]
"""
import copy
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, Plot, ORA  # noqa: E402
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


def delar(g, *d, ledtrad=None):
    ut = sla_ihop(delf(g, *d), texter(g, not g.get('spelDelar') and ledtrad is None))
    if ledtrad is not None:
        ut['ledtrad'] = p(ledtrad)
    return ut


# ---------------------------------------------------------------- flerval om begränsningar

def u_6_53(g):
    return en(g, [
        li('Modellen lägger till 40 cm varje år, hur länge som helst',
           p('Efter 50 år skulle trädet ha vuxit 20 m till, och efter 100 år 40 m. Träd växer långsammare när de '
             'blir äldre och slutar till slut att växa på höjden.')),
        li('Därför passar inte de andra alternativen',
           p('En linjär modell kan ha positiv lutning, 40 cm är 0,4 m, och en konstant modell skulle betyda att '
             'trädet inte växer alls.')),
    ], 'Modellen förutsätter samma tillväxt varje år och blir orimlig när trädet mognar eller når biologiska gränser.')


def u_6_54(g):
    return en(g, [
        li('Tanken är tom när modellen ger 0', mt(r'180-15t=0'), mt(r't=12')),
        li(r'Sätt in \(t=20\)', mt(r'V(20)=180-15\cdot20=-120'),
           p('En tank kan inte innehålla −120 liter. Modellen gäller bara fram till att tanken är tom.')),
    ], r'Modellen ger \(V(20)=180-300=-120\) liter, vilket saknar fysisk mening eftersom tanken redan blivit tom.',
        r'Beräkna \(V(20)\). Kan en tank innehålla så mycket vatten?')


def u_6_56(g):
    return en(g, [
        li(r'\(x\) är körsträckan i kilometer', p('Resan börjar vid 0 km, och sträckan blir längre för varje '
                                                   'kilometer. En sträcka kan inte vara negativ.')),
        li('Därför passar inte de andra alternativen',
           p('65 kr är startavgiften och har inget med sträckan att göra. Linjära modeller kan ha negativa \\(x\\) i '
             'andra sammanhang, och kostnaden ökar lika mycket för varje kilometer, så modellen är linjär.')),
    ], r'\(x\) beskriver en körsträcka och kan därför inte vara negativ i den här modellen.')


def u_6_59(g):
    rätt = 'Temperaturen kan följa ett annat mönster senare på dagen, så modellen är osäker långt utanför de tre ' \
           'timmar då den mättes.'
    alt = copy.deepcopy(g['alternativ'])
    nr = [i for i, a in enumerate(alt) if a.get('ratt')]
    assert len(nr) == 1 and 'extrapolation' in alt[nr[0]]['txt'], g['id']
    alt[nr[0]]['txt'] = rätt
    return en(g, [
        li('Modellen bygger på tre morgontimmar', p('Ett dygn framåt ger modellen'), mt(r'T(24)=8+2{,}5\cdot24=68'),
           p('68 °C är inte rimligt. Temperaturen stiger på förmiddagen men sjunker igen på kvällen och natten.')),
        li('Därför passar inte de andra alternativen',
           p('Tre timmar säger inget säkert om resten av dygnet, temperaturen får gärna vara positiv, och antalet '
             'mätningar avgör inte vilken typ av modell som passar.')),
    ], rätt, r'Vad säger modellen om temperaturen 24 timmar senare, alltså \(T(24)\)?', alternativ=alt)


def u_6_61(g):
    return en(g, [
        li('Samma minskning i kronor varje år leder till noll och sedan minus',
           p('Fortsätter man modellen tillräckligt många år blir värdet noll och sedan negativt, vilket är orimligt.')),
        li('Verkliga bilar tappar mest i början', p('En ny bil tappar ofta mer i värde de första åren än senare.')),
        li('Därför passar inte de andra alternativen',
           p('Bilar minskar i värde, en minskning kan anges i kronor per år, och modellen fungerar inte för alla år.')),
    ], 'Efter tillräckligt många år ger modellen värdet noll och sedan negativa värden. Dessutom minskar en bils '
       'värde oftast mest de första åren.')


def u_6_62(g):
    return en(g, [
        li('Faktorn 1,04 betyder 104 % av föregående värde', mt(r'1{,}04=1+0{,}04'),
           p('Modellen antar att befolkningen ökar med 4 % varje tidsenhet, hela tiden.')),
        li('Därför passar inte de andra alternativen',
           p('4 % av 5 000 är 200 bara första gången, sedan blir ökningen större. Faktorn är större än 1, så '
             'befolkningen växer och minskar inte.')),
    ], 'Befolkningen förändras med samma relativa faktor 1,04, alltså 4 % per tidsenhet.')


def u_8_19(g):
    tabell = ('<table class="data"><thead><tr><th>Vecka</th><th>Modell A (ton)</th><th>Modell B (ton)</th></tr></thead>'
              '<tbody><tr><td>0</td><td>100</td><td>100</td></tr><tr><td>1</td><td>90</td><td>90</td></tr>'
              '<tr><td>2</td><td>80</td><td>81</td></tr><tr><td>3</td><td>70</td><td>72,9</td></tr></tbody></table>')
    t = re.sub(r'<table.*?</table>', lambda m: tabell, g['t'], flags=re.S)
    assert t.count('<table') == 1 and t != g['t']
    return en(g, [
        li('A minskar med lika många ton varje vecka', mt(r'100-90=10'), mt(r'90-80=10'), mt(r'80-70=10'), p('A är linjär.')),
        li('B minskar med lika många procent varje vecka',
           mt(r'\dfrac{90}{100}=\dfrac{81}{90}=\dfrac{72{,}9}{81}=0{,}9'), p('B multipliceras med 0,9, så B är '
                                                                              'exponentiell.')),
    ], 'A är linjär och B är exponentiell.', t=t)


# ---------------------------------------------------------------- skriva modeller

def u_6_83(g):
    return en(g, [
        li(r'120 detaljer finns redan vid \(t=0\)', mt(r'P(0)=120')),
        li(r'35 detaljer till varje timme, \(35t\) på \(t\) timmar', mt(r'P(t)=120+35t')),
    ], r'\(P(t)=120+35t\)')


def u_6_85(g):
    return en(g, [
        li('En ökning med 18 % ger förändringsfaktorn 1,18', mt(r'1+0{,}18=1{,}18')),
        li('Startvärdet 240 multipliceras med 1,18 varje timme', mt(r'N(t)=240\cdot1{,}18^t')),
    ], r'\(N(t)=240\cdot1{,}18^t\)')


def u_6_87(g):
    return en(g, [
        li(r'14 kr per kilometer blir \(14x\) kr för \(x\) kilometer', mt(r'14\cdot x=14x')),
        li('Startavgiften 75 kr läggs till', mt(r'y=14x+75')),
    ], r'\(y=14x+75\)')


def u_6_91(g):
    return en(g, [
        li(r'0,60 kr per extra minut blir \(0{,}60x\) kr', mt(r'0{,}60\cdot x=0{,}60x')),
        li('Månadsavgiften 129 kr betalas alltid', mt(r'y=129+0{,}60x')),
    ], r'\(y=129+0{,}60x\)')


def u_6_133(g):
    return en(g, [
        li(r'Vid \(t=0\) finns 300 liter', mt(r'V(0)=300')),
        li('Tanken töms med 18 liter per minut, så riktningskoefficienten är negativ', mt(r'V(t)=300-18t')),
    ], r'\(V(t)=300-18t\)')


def u_6_86(g):
    return delar(g, (
        [li('Förändringsfaktorn över två steg', mt(r'\dfrac{605}{500}=1{,}21')),
         li(r'Två steg med faktorn \(a\)', mt(r'a^2=1{,}21'), mt(r'a=\sqrt{1{,}21}=1{,}1')),
         li('Startvärdet 500', mt(r'P(t)=500\cdot1{,}1^t'))],
        r'\(P(t)=500\cdot1{,}1^t\)', 'Hur många gånger större är 605 än 500? Det är faktorn för två steg.'), (
        [li(r'Sätt in \(t=5\)', mt(r'P(5)=500\cdot1{,}1^5'), mt(r'P(5)=500\cdot1{,}61051\approx805'))],
        'Cirka 805', r'Sätt in \(t=5\) i modellen.'))


def u_6_89(g):
    return delar(g, (
        [li(r'Lutningen: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\dfrac{42-18}{8-2}=\dfrac{24}{6}=4'),
            p('Plantan växer 4 cm per dag.')),
         li(r'Sätt in punkten \((2,\ 18)\)', mt(r'18=4\cdot2+m'), mt(r'm=10'), mt(r'H(t)=4t+10'))],
        r'\(H(t)=4t+10\)', 'Hur mycket växer plantan per dag mellan dag 2 och dag 8?'), (
        [li(r'Sätt in \(t=15\)', mt(r'H(15)=4\cdot15+10=70'))],
        '70 cm', r'Sätt in \(t=15\) i modellen.'))


def u_6_140(g):
    return delar(g, (
        [li('Samma pris: sätt uttrycken lika', mt(r'129+0{,}80x=189+0{,}30x')),
         li('A är 60 kr billigare från början men 50 öre dyrare per minut', mt(r'0{,}50x=60'), mt(r'x=120'))],
        '120 extra minuter'), (
        [li('A har den lägre fasta avgiften', p('Utan extra minuter kostar A 129 kr och B 189 kr. A är billigare ända '
                                                'tills priserna är lika vid 120 minuter.'))],
        'A'), (
        [li('B har det lägre minutpriset', p('A ökar med 80 öre per minut och B med 30 öre. Efter 120 minuter är B '
                                             'billigare.'))],
        'B'))


# ---------------------------------------------------------------- längre uppgifter

def u_6_55(g):
    return delar(g, (
        [li(r'Sätt in \(t=5\)', mt(r'V(5)=320\,000\cdot0{,}80^5'), mt(r'V(5)\approx104\,858')),
         li(r'Sätt in \(t=20\)', mt(r'V(20)=320\,000\cdot0{,}80^{20}'), mt(r'V(20)\approx3\,689'))],
        'Cirka 104 858 kr efter 5 år och cirka 3 689 kr efter 20 år'), (
        [li('Modellen tar 20 % av det som är kvar varje år',
            p('Efter 20 år skulle bilen vara värd under 4 000 kr. I verkligheten beror värdet också på skick, '
              'efterfrågan och att en fungerande bil sällan blir nästan värdelös.'))],
        'Värdeminskningen beror på mer än bilens ålder, så samma faktor i 20 år är inte självklar.'))


def u_6_57(g):
    return delar(g, (
        [li(r'Sätt in \(v=60\) och \(v=120\)', mt(r'T(60)=\dfrac{180}{60}=3'), mt(r'T(120)=\dfrac{180}{120}=1{,}5'))],
        '3 h vid 60 km/h och 1,5 h vid 120 km/h'), (
        [li('Modellen räknar med en enda medelhastighet',
            p('Stopp, köer, pauser och att bilen måste accelerera syns inte i modellen.')),
         li('Alla hastigheter är inte möjliga', p('Mycket låga eller mycket höga hastigheter är inte rimliga, och '
                                                  r'\(v=0\) går inte att sätta in.'))],
        'Till exempel: modellen tar inte hänsyn till stopp och köer, och mycket låga eller höga hastigheter är '
        'orimliga.'))


def u_6_58(g):
    return delar(g, (
        [li('Planeringsmålet i antal invånare', mt(r'3\,500\cdot45=157\,500')),
         li('Pröva hela år', mt(r'P(13)=100\,000\cdot1{,}035^{13}'), mt(r'P(13)\approx156\,396'),
            mt(r'P(14)=100\,000\cdot1{,}035^{14}'), mt(r'P(14)\approx161\,869')),
         li('Alternativ: lös grafiskt', p(r'Rita \(y=100\,000\cdot1{,}035^x\) och \(y=157\,500\) i GeoGebra. Graferna '
                                          r'skär varandra vid \(x\approx13{,}2\).'))],
        'Efter 14 år'), (
        [li('En planeringsgräns säger inget om att modellen är fel',
            p('Modellen beskriver hur staden kan växa. Om den stämmer avgörs av verkliga befolkningssiffror och om '
              'tillväxten fortsätter att vara 3,5 % per år, inte av när staden passerar planeringsmålet.'))],
        'Att prognosen passerar målet betyder bara att staden växer förbi planeringen, inte att modellen är fel.'))


def u_6_60(g):
    return delar(g, (
        [li(r'Sätt in \(t=30\)', mt(r'L(30)=100+10\cdot30=400'), mt(r'E(30)=100\cdot1{,}095^{30}\approx1\,522'))],
        r'\(L(30)=400\) och \(E(30)\approx1\,522\), nästan fyra gånger så mycket.'), (
        [li(r'Jämför \(E(t)\) med \(2\cdot L(t)\) vecka för vecka', mt(r'E(19)\approx561'), mt(r'2\cdot L(19)=580'),
            mt(r'E(20)\approx614'), mt(r'2\cdot L(20)=600')),
         li('Vecka 19 räcker inte, vecka 20 räcker', mt(r'614\ge600'))],
        'Vecka 20'), (
        [li('Båda modellerna stämmer bra med de fyra mätningarna',
            p('Mätningarna gäller bara de fyra första veckorna. Att en modell passar där säger inte vilken som '
              'stämmer vid vecka 30, långt utanför mätvärdena.'))],
        'Påståendet stämmer inte. Fler mätningar under längre tid behövs för att avgöra vilken modell som gäller vid '
        'vecka 30.'),
        ledtrad=r'Räkna ut båda modellerna vid vecka 30. I b jämför du \(E(t)\) med \(2\cdot L(t)\) vecka för vecka. '
                r'Säger fyra veckors mätningar något säkert om vecka 30?')


def u_6_84(g):
    return delar(g, (
        [li(r'Lutningen: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\dfrac{252-200}{3-0}=\dfrac{52}{3}\approx17{,}3')),
         li('Startvärdet är 200', mt(r'L(t)=200+\dfrac{52}{3}t'))],
        r'\(L(t)=200+\dfrac{52}{3}t\)'), (
        [li(r'Sätt in \(t=10\)', mt(r'L(10)=200+\dfrac{520}{3}\approx373{,}3'),
            mt(r'E(10)=200\cdot1{,}08^{10}\approx431{,}8'))],
        'Ida: cirka 373 enheter, Amir: cirka 432 enheter'), (
        [li('Pröva dagar', mt(r'E(12)\approx503{,}6'), mt(r'L(12)=408'), p('Skillnaden är cirka 95,6.'),
            mt(r'E(13)\approx543{,}9'), mt(r'L(13)\approx425{,}3'), p('Skillnaden är cirka 118,6.'))],
        'Dag 13'), (
        [li('Fler mätningar och kunskap om maskinen',
            p('Man behöver mätningar under längre tid och veta mer om maskinen, till exempel hur mycket den som mest '
              'kan producera och om det finns brist på material.'))],
        'Fler mätningar under längre tid och kunskap om vad som begränsar produktionen.'),
        ledtrad='Bestäm först den linjära modellens lutning från dag 0 till dag 3. Jämför sedan modellerna dag för dag. '
                'Mätningarna gäller bara de fyra första dagarna.')


def u_6_88(g):
    pl = Plot(0, 20, 0, 220, W=380, H=300).axlar(xt=range(0, 21, 5), yt=range(0, 221, 50))
    pl.kurva(lambda x: x * (40 - 2 * x)).kurva(lambda x: 150, color=ORA, dash='6 4')
    pl.punkt(5, 150, '(5, 150)', dx=-8, dy=-10, anchor='end').punkt(15, 150, '(15, 150)', dx=8, dy=-10)
    graf = ('<span class="fig">' + pl.svg('Parabeln y = x(40 − 2x) och linjen y = 150, som skär varandra i (5, 150) '
                                          'och (15, 150).') + '</span>')
    return delar(g, (
        [li(r'Två korta sidor är \(x\), så den långa sidan är \(40-2x\)', mt(r'x+x+(40-2x)=40')),
         li('Arean är bredd gånger längd', mt(r'A(x)=x(40-2x)')),
         li('Alla sidor måste vara positiva', mt(r'x\gt0'), mt(r'40-2x\gt0'), mt(r'0\lt x\lt20'))],
        r'\(A(x)=x(40-2x)\) med \(0\lt x\lt20\)'), (
        [li(r'Rita arean och linjen \(y=150\)', graf),
         li('Läs av skärningspunkterna', p(r'Graferna skär varandra vid \(x=5\) och \(x=15\). Mellan dem ligger '
                                           r'parabeln över linjen, och där är arean minst 150 m².')),
         li('Alternativ: pq-formeln', mt(r'x(40-2x)=150'), mt(r'-2x^2+40x-150=0'), mt(r'x^2-20x+75=0'),
            mt(r'x=10\pm\sqrt{100-75}=10\pm5'))],
        r'\(5\le x\le15\) meter'))


def u_6_90(g):
    return delar(g, (
        [li('Följ ytterkanten runt L-formen',
            p(r'Vågrätt finns sträckor som tillsammans är \(2a\) upptill och \(2a\) nertill, alltså \(4a\). Lodrätt '
              r'blir det på samma sätt \(4b\).'), mt(r'O=4a+4b'))],
        r'\(O=4a+4b\)'), (
        [li('Sätt omkretsen till 32', mt(r'4a+4b=32'), mt(r'a+b=8')),
         li('Positiva heltal med summan 8', p(r'\((1,7)\), \((2,6)\), \((3,5)\), \((4,4)\), \((5,3)\), \((6,2)\) '
                                              r'och \((7,1)\).'))],
        r'\((a,b)\) = (1, 7), (2, 6), (3, 5), (4, 4), (5, 3), (6, 2) eller (7, 1)'), (
        [li(r'Arean är tre rektanglar, \(3ab\)', mt(r'3\cdot1\cdot7=21'), mt(r'3\cdot2\cdot6=36'), mt(r'3\cdot3\cdot5=45'),
            mt(r'3\cdot4\cdot4=48')),
         li('Produkten är störst när talen är lika', p(r'\(a=b=4\) ger den största arean, 48 m².'))],
        r'\(a=b=4\), som ger arean 48 m²'))


def u_6_92(g):
    return delar(g, (
        [li('De vita följer kvadrattalen', mt(r'1,\ 4,\ 9,\ 16,\ \ldots'), mt(r'8^2=64')),
         li('De grå ökar med 1, 2, 3, …', p('Figur 5 har 6 + 4 = 10, figur 6 har 15, figur 7 har 21 och figur 8 har '
                                            '28 grå.'))],
        '64 vita och 28 grå'), (
        [li(r'Vita: figur \(n\) har \(n^2\)', mt(r'V(n)=n^2')),
         li(r'Grå: summan \(1+2+\ldots+(n-1)\)', mt(r'G(n)=\dfrac{n(n-1)}{2}'), mt(r'G(8)=\dfrac{8\cdot7}{2}=28'))],
        r'\(V(n)=n^2\) och \(G(n)=\dfrac{n(n-1)}{2}\)'), (
        [li('Lägg ihop vita och grå', mt(r'T(n)=n^2+\dfrac{n(n-1)}{2}'), mt(r'T(n)=\dfrac{2n^2+n^2-n}{2}'),
            mt(r'T(n)=\dfrac{n(3n-1)}{2}')),
         li('Kontroll med tabellen', mt(r'T(4)=\dfrac{4\cdot11}{2}=22'), p('Figur 4 har 16 + 6 = 22 kuber.'))],
        r'\(T(n)=\dfrac{n(3n-1)}{2}\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
