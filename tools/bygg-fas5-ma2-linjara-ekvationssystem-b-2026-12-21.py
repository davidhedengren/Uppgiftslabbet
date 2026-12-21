r"""Kvalitetslyft fas 5, Ma2c: linjara_ekvationssystem, andra delen 1.696–1.701, 1.936–1.950 och 1.1191–1.1199
(30 uppgifter, 2026-12-21).

1.696–1.701 och 1.942–1.949 hade facit i löpande text eller utan rubriker. 1.936–1.950 hade samma mallrubriker i
många uppgifter (”Kontrollera genom att sätta in värdena i båda ekvationerna”, ”Sätt in värdet i en av
ekvationerna”, ”Ställ upp ett ekvationssystem med en obekant för varje okänd storhet”). Nu säger rubrikerna vad som
görs i just den uppgiften. ⇒-kedjor är delade, ledtrådar har formler som matematik, och 1.698 säger ”Lina” i stället
för ”hon”. I 1.1191–1.1199 är ⇒-kedjor och mallrubriker (”Lös ut x och räkna ut y”) utbytta. Svaren är
oförändrade.

Kör: python3 tools/bygg-fas5-ma2-linjara-ekvationssystem-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'linjara_ekvationssystem'
ADD = 'Additionsmetoden'
SUB = 'Substitutionsmetoden'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def system(e1, e2):
    return mt(rf'\begin{{cases}}{e1}\\{e2}\end{{cases}}')


def byt(text, gammal, ny):
    assert text.count(gammal) == 1, gammal
    return text.replace(gammal, ny)


# ---------------------------------------------------------------- 1.696–1.701

def u_1_696(g):
    return en(
        [li('Skriv vågarna som ekvationer', p(r'Låt ett äpple väga \(a\) g och melonen \(m\) g.'),
            system(r'2a+m=1100', r'a+m=950')),
         li(rf'{ADD}: subtrahera den högra vågen från den vänstra', p(r'Melonen tar ut sig, och ett äpple blir kvar.'),
            mt(r'(2a+m)-(a+m)=1100-950'), mt(r'a=150')),
         li(r'Sätt in \(a=150\) i \(a+m=950\)', mt(r'150+m=950'), mt(r'm=800'))],
        'Ett äpple väger 150 g och melonen 800 g.')


def u_1_697(g):
    return en(
        [li('Skriv omkretsen och skillnaden som ekvationer', p(r'Låt längden vara \(l\) cm och bredden \(b\) cm.'),
            system(r'2l+2b=30', r'l=b+3')),
         li(rf'{SUB}: sätt in \(l=b+3\) i omkretsen', mt(r'2(b+3)+2b=30'), mt(r'4b+6=30'), mt(r'4b=24'),
            mt(r'b=6')),
         li(r'Beräkna längden', mt(r'l=6+3=9'), p(r'Kontroll: \(2\cdot9+2\cdot6=30\).'))],
        'Längden är 9 cm och bredden 6 cm.')


def u_1_698(g):
    return en(
        [li('En ekvation för volymen och en för mängden syra',
            p(r'Låt \(x\) vara antalet liter med 10 % syra och \(y\) antalet liter med 40 % syra.'),
            system(r'x+y=20', r'0{,}10x+0{,}40y=0{,}25\cdot20=5')),
         li(rf'{SUB}: sätt in \(x=20-y\) i syraekvationen', mt(r'0{,}10(20-y)+0{,}40y=5'), mt(r'2+0{,}30y=5'),
            mt(r'0{,}30y=3'), mt(r'y=10')),
         li(r'Beräkna \(x\) och kontrollera', mt(r'x=20-10=10'), p(r'Kontroll: \(1+4=5\) liter syra.'))],
        '10 liter av varje lösning.',
        t=byt(byt(byt(g['t'], 'En kemist ska blanda', 'Lina ska blanda'), 'Hon har en lösning',
                  'Till det har Lina en lösning'), 'Hur många liter ska hon ta av varje?',
              'Hur många liter behövs av varje?'))


def u_1_699(g):
    return en(
        [li('Skriv kvittona som ekvationer', p(r'Låt ett kaffe kosta \(k\) kr och en bulle \(b\) kr.'),
            system(r'2k+3b=105', r'k+2b=60')),
         li(rf'{ADD}: multiplicera den andra ekvationen med 2', p('Då innehåller båda ekvationerna två kaffe.'),
            mt(r'2k+4b=120')),
         li('Subtrahera den första ekvationen', mt(r'(2k+4b)-(2k+3b)=120-105'), mt(r'b=15')),
         li(r'Sätt in \(b=15\) i \(k+2b=60\)', mt(r'k+30=60'), mt(r'k=30'))],
        'Ett kaffe kostar 30 kr och en bulle 15 kr.')


def u_1_700(g):
    return en(
        [li(r'Ett tvåsiffrigt tal med siffrorna \(a\) och \(b\) är \(10a+b\)',
            p(r'Låt \(a\) vara tiotalssiffran och \(b\) entalssiffran.')),
         li('Skriv villkoren som ekvationer', mt(r'a+b=9'), mt(r'10b+a=10a+b+27'),
            p('Samla termerna i den andra ekvationen och dela med 9:'), mt(r'9b-9a=27'), mt(r'b-a=3')),
         li(rf'{ADD}: addera \(a+b=9\) och \(b-a=3\)', mt(r'2b=12'), mt(r'b=6'), p(r'Då är \(a=9-6=3\).')),
         li('Kontroll: med bytta siffror blir talet 63', p(r'Talet är 36, och \(63-36=27\).'))],
        '36', r'Skriv talet som \(10a+b\).')


def u_1_701(g):
    return en(
        [li(r'Fart: \(v=\dfrac{s}{t}\)', p(r'Med strömmen: \(24/2=12\) km/h. Mot strömmen: \(24/3=8\) km/h.')),
         li('Ställ upp systemet', p(r'Låt båtens fart vara \(v\) km/h och strömmens fart \(s\) km/h.'),
            system(r'v+s=12', r'v-s=8')),
         li(rf'{ADD}: addera ekvationerna så att \(s\) försvinner', mt(r'2v=20'), mt(r'v=10'),
            p(r'Då är \(s=12-10=2\).'))],
        'Båtens fart är 10 km/h och strömmens fart 2 km/h.')


# ---------------------------------------------------------------- 1.936–1.950

def u_1_936(g):
    return en(
        [li(r'Sätt in \(x=2\) och \(y=1\) i båda ekvationerna', mt(r'2+1=3'), mt(r'2\cdot2-1=3'),
            p('Båda ekvationerna stämmer.'))],
        'Ja, båda ekvationerna stämmer.')


def u_1_937(g):
    return en(
        [li(r'Sätt in \(x=4\) och \(y=1\) i båda ekvationerna', mt(r'4+1=5'), mt(r'4-1=3\ne2'),
            p('Den andra ekvationen stämmer inte, så punkten är ingen lösning.'))],
        'Nej, den andra ekvationen stämmer inte.')


def u_1_938(g):
    return en(
        [li(r'Pröva \((2,\ 4)\) i båda ekvationerna', mt(r'2+4=6'), mt(r'4=2\cdot2'),
            p(r'Båda stämmer. De andra punkterna klarar inte båda ekvationerna.'))],
        r'\((2,\ 4)\)')


def u_1_939(g):
    return en(
        [li('Summan och skillnaden ger två ekvationer', p(r'Låt \(x\) vara det större talet och \(y\) det mindre.'),
            system(r'x+y=20', r'x-y=4')),
         li(rf'{ADD}: addera ekvationerna så att \(y\) försvinner', mt(r'2x=24'), mt(r'x=12')),
         li(r'Sätt in \(x=12\) i \(x+y=20\)', mt(r'y=20-12=8'))],
        '12 och 8', r'Kalla det större talet \(x\) och det mindre \(y\).')


def u_1_940(g):
    return en(
        [li('Summan är 15', mt(r'x+y=15')),
         li(r'Det större talet \(x\) är dubbelt så stort som \(y\)', mt(r'x=2y'))],
        r'\(x+y=15\) och \(x=2y\)')


def u_1_941(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=x+1\) i \(x+y=9\)', mt(r'x+(x+1)=9'), mt(r'2x+1=9'), mt(r'2x=8'), mt(r'x=4')),
         li(r'Sätt in \(x=4\) i \(y=x+1\)', mt(r'y=4+1=5'))],
        r'\(x=4,\ y=5\)', r'Ersätt \(y\) i den första ekvationen.')


def u_1_942(g):
    return en(
        [li(r'Båda ekvationerna är lösta för \(y\), så sätt högerleden lika', mt(r'2x+1=2x+3'), mt(r'1=3')),
         li('Påståendet är aldrig sant', p(r'Linjerna har samma lutning men olika \(m\)-värden. De är parallella och '
                                           r'skär aldrig varandra.'))],
        'Ingen lösning.', r'Jämför linjernas lutningar och var de skär \(y\)-axeln.')


def u_1_943(g):
    return en(
        [li('Dela den andra ekvationen med 2', mt(r'x+y=4'),
            p('Det är samma ekvation som den första. Båda beskriver samma linje, och varje punkt på linjen är en '
              'lösning.'))],
        'Oändligt många.')


def u_1_944(g):
    return en(
        [li('Summan och skillnaden i ålder ger två ekvationer', p(r'Låt Anna vara \(a\) år och Ben \(b\) år.'),
            system(r'a+b=30', r'a=b+4')),
         li(rf'{SUB}: sätt in \(a=b+4\) i \(a+b=30\)', mt(r'b+4+b=30'), mt(r'2b=26'), mt(r'b=13')),
         li(r'Beräkna Annas ålder', mt(r'a=13+4=17'))],
        'Anna är 17 år och Ben 13 år.')


def u_1_945(g):
    return en(
        [li(r'Omkretsen och sambandet mellan sidorna', p(r'Låt längden vara \(l\) cm och bredden \(b\) cm.'),
            system(r'2l+2b=24', r'l=2b')),
         li(rf'{SUB}: sätt in \(l=2b\) i omkretsen', mt(r'2\cdot2b+2b=24'), mt(r'6b=24'), mt(r'b=4')),
         li('Beräkna längden', mt(r'l=2\cdot4=8'))],
        'Längden 8 cm och bredden 4 cm.', r'Omkretsen är \(2l+2b\).')


def u_1_946(g):
    return en(
        [li(r'Den första ekvationen ger \(x=y\)', p(r'Sätt in \(y=x\) i \(x+y=10\):'), mt(r'x+x=10'), mt(r'2x=10'),
            mt(r'x=5')),
         li(r'\(y\) är lika med \(x\)', mt(r'y=5'))],
        r'\(x=5,\ y=5\)', r'Den första ekvationen säger att \(x=y\).')


def u_1_947(g):
    return en(
        [li(r'Pröva \(x=3\) och \(y=2\) i det första systemet', mt(r'3+2=5'), mt(r'3-2=1'),
            p('Båda ekvationerna stämmer. I de andra systemen stämmer minst en ekvation inte.'))],
        r'\(x+y=5\) och \(x-y=1\)', r'Sätt in \(x=3\) och \(y=2\) i båda ekvationerna i varje alternativ.')


def u_1_948(g):
    return en(
        [li('Lösningen är skärningspunkten mellan linjerna',
            p('Linjer med olika lutning skär varandra i exakt en punkt. Den punkten är systemets enda lösning.'))],
        'Exakt en.')


def u_1_949(g):
    return en(
        [li('Summan och skillnaden i vikt ger två ekvationer',
            p(r'Låt apelsinen väga \(a\) g och bananen \(b\) g.'), system(r'a+b=300', r'a=b+100')),
         li(rf'{SUB}: sätt in \(a=b+100\) i \(a+b=300\)', mt(r'b+100+b=300'), mt(r'2b=200'), mt(r'b=100')),
         li('Beräkna apelsinens vikt', mt(r'a=100+100=200'))],
        'Apelsinen väger 200 g och bananen 100 g.', r'Kalla apelsinens vikt \(a\) och bananens vikt \(b\).')


def u_1_950(g):
    return en(
        [li(rf'{SUB}: sätt in \(x=2y\) i \(x+y=18\)', mt(r'2y+y=18'), mt(r'3y=18'), mt(r'y=6')),
         li(r'Sätt in \(y=6\) i \(x=2y\)', mt(r'x=2\cdot6=12'))],
        r'\(x=12,\ y=6\)', r'Ersätt \(x\) med \(2y\) i den första ekvationen.')


# ---------------------------------------------------------------- 1.1191–1.1199

def u_1_1191(g):
    return en(
        [li(rf'{SUB}: lös ut \(x\) ur den andra ekvationen', mt(r'x=1+0{,}5y')),
         li(r'Sätt in \(x=1+0{,}5y\) i den första ekvationen', mt(r'0{,}5(1+0{,}5y)+y=7'),
            mt(r'0{,}5+0{,}25y+y=7'), mt(r'1{,}25y=6{,}5'), mt(r'y=\dfrac{6{,}5}{1{,}25}=5{,}2')),
         li(r'Sätt in \(y=5{,}2\) i \(x=1+0{,}5y\)', mt(r'x=1+0{,}5\cdot5{,}2=3{,}6'))],
        r'\(x=3{,}6,\ y=5{,}2\)', r'Lös ut \(x\) ur den andra ekvationen.')


def u_1_1192(g):
    return en(
        [li('Multiplicera den första ekvationen med 6 så att nämnarna försvinner', mt(r'3x+2y=24')),
         li(rf'{SUB}: sätt in \(x=y+3\) från den andra ekvationen', mt(r'3(y+3)+2y=24'), mt(r'5y+9=24'),
            mt(r'5y=15'), mt(r'y=3')),
         li(r'Sätt in \(y=3\) i \(x=y+3\)', mt(r'x=6'))],
        r'\(x=6,\ y=3\)')


def u_1_1193(g):
    return en(
        [li('En ekvation för antalet biljetter och en för intäkten',
            p(r'Låt \(x\) vara antalet vuxenbiljetter och \(y\) antalet barnbiljetter.'),
            system(r'x+y=50', r'120x+70y=4600')),
         li(rf'{SUB}: sätt in \(y=50-x\) i intäktsekvationen', mt(r'120x+70(50-x)=4600'),
            mt(r'120x+3500-70x=4600'), mt(r'50x=1100'), mt(r'x=22')),
         li(r'Beräkna \(y\) och kontrollera', mt(r'y=50-22=28'),
            p(r'Kontroll: \(120\cdot22+70\cdot28=2640+1960=4600\).'))],
        '22 vuxenbiljetter och 28 barnbiljetter',
        r'Skriv en ekvation för antalet biljetter och en för pengarna.')


def u_1_1194(g):
    return en(
        [li(rf'{ADD}: \(y\)-termerna har motsatta tecken, så addera', mt(r'(3x-2y)+(5x+2y)=12+20'), mt(r'8x=32'),
            mt(r'x=4')),
         li(r'Sätt in \(x=4\) i den första ekvationen', mt(r'12-2y=12'), mt(r'y=0'))],
        r'\(x=4,\ y=0\)', r'Titta på \(y\)-termerna. Vad händer om du adderar ekvationerna?')


def u_1_1195(g):
    return en(
        [li('Skriv villkoren som ekvationer', p(r'Låt \(x\) vara det första talet och \(y\) det andra.'),
            system(r'x+y=1', r'5x-y=23')),
         li(rf'{ADD}: addera ekvationerna så att \(y\) försvinner', mt(r'6x=24'), mt(r'x=4')),
         li(r'Sätt in \(x=4\) i \(x+y=1\)', mt(r'y=1-4=-3'))],
        '4 och −3')


def u_1_1196(g):
    return en(
        [li(r'Sätt in \(x=2\) och \(y=1\): nu är \(a\) och \(b\) de obekanta', system(r'2a+b=7', r'2a-b=1')),
         li(rf'{ADD}: addera ekvationerna så att \(b\) försvinner', mt(r'4a=8'), mt(r'a=2')),
         li(r'Sätt in \(a=2\) i \(2a+b=7\)', mt(r'4+b=7'), mt(r'b=3'))],
        r'\(a=2,\ b=3\)', r'Sätt in \(x=2\) och \(y=1\). Då får du ett system med \(a\) och \(b\).')


def u_1_1197(g):
    return en(
        [li(r'Ett tvåsiffrigt tal med siffrorna \(a\) och \(b\) är \(10a+b\)',
            p(r'Låt \(a\) vara tiotalssiffran och \(b\) entalssiffran.')),
         li('Siffersumman och det omvända talet ger två ekvationer', mt(r'a+b=11'), mt(r'(10b+a)-(10a+b)=45'),
            mt(r'9b-9a=45'), mt(r'b-a=5')),
         li(rf'{ADD}: addera \(a+b=11\) och \(b-a=5\)', mt(r'2b=16'), mt(r'b=8'), p(r'Då är \(a=11-8=3\).')),
         li('Kontroll: med bytta siffror blir talet 83', p(r'Talet är 38, och \(83-38=45\).'))],
        '38')


def u_1_1198(g):
    return en(
        [li('Halva omkretsen är längd plus bredd', mt(r'l+b=17')),
         li(r'Utveckla areavillkoret; \(lb\) finns i båda leden', mt(r'(l+3)(b-2)=lb'), mt(r'lb-2l+3b-6=lb'),
            mt(r'-2l+3b=6')),
         li(rf'{SUB}: sätt in \(l=17-b\)', mt(r'-2(17-b)+3b=6'), mt(r'-34+5b=6'), mt(r'5b=40'), mt(r'b=8')),
         li('Beräkna längden', mt(r'l=17-8=9'), p(r'Kontroll: \(12\cdot6=72=9\cdot8\).'))],
        'Längd 9 cm, bredd 8 cm')


def u_1_1199(g):
    return en(
        [li(r'Sätt \(y=x\) i den andra ekvationen', mt(r'x+x=4'), mt(r'x=2'), p(r'Då är också \(y=2\).')),
         li(r'Sätt in \(x=y=2\) i den första ekvationen', mt(r'2\cdot2+2a=14'), mt(r'2a=10'), mt(r'a=5'))],
        r'\(a=5\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
