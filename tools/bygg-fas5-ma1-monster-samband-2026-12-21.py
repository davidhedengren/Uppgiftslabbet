r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `monster_samband` (2026-12-21).

Ändringar:
- Facit som var punktlistor utan rubriker eller löpande text (6.02, 6.15, 6.16, 6.36, 6.134, 1.1104, 1.1119, 1.1126,
  1.1184–1.1186, 1.1188, 1.1190, 8.20, 1.1501, 1.1503, 1.1506, 1.1507, 1.1509, 1.1511, 1.1513 och 1.1515) får
  steglistor. I 6.15, 6.16, 6.36, 6.134 och ledtråden till 6.416 hade formlerna tappat sina matematikmarkeringar och stod som ”(4+3(n-1)=)”;
  de skrivs nu som formler. 6.15 får egna ledtrådar per del, och 6.134 visar exemplen i a).
- Mallrubriken ”Se hur talen ändras från ett steg till nästa” (13 facit) säger nu vad som händer, till exempel ”Varje
  tal är dubbelt så stort som det före”. ”Gör samma sak i båda leden” (1.1508) och ”Lös ekvationen” (1.1189) byts.
  Rader med `\Rightarrow` och `\qquad` delas.
- Den delade ledtråden i 1.1188/1.1514 byts mot en egen i 1.1514.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-monster-samband-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'monster_samband'
RAD = r'\]</div><div class="facit-matte">\['
SE = 'Se hur talen ändras från ett steg till nästa'
PIL = r'\quad\Rightarrow\quad'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        x = re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' ')
        return re.sub(r'\s+', ' ', x.replace('&lt;', '<').replace('&gt;', '>'))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def _se(g, ny, *mer, ledtrad=None):
    d = dict(s=ers(g, _=[rub(SE, ny), *mer])['s'])
    if ledtrad is not None:
        d['ledtrad'] = p(ledtrad)
    return d


def kontroll(x, *rader):
    return li(rf'Kontroll: sätt in \({x}\)', *[mt(r) for r in rader])


# Talföljder.

def u_1_1101(g):
    har(g, 'En talföljd börjar 7, 11, 15, 19, … Vilket är nästa tal?')
    return _se(g, 'Varje tal är 4 större än det före', ('<p>Varje tal är 4 större än det före.</p>', ''))


def u_1_1102(g):
    har(g, 'Talföljden 3, 6, 12, 24, …')
    return _se(g, 'Varje tal är dubbelt så stort som det före', ('<p>Varje tal fördubblas.</p>', ''))


def u_1_1104(g):
    har(g, 'Vilken regel ger talföljden 5, 8, 11, 14, …')
    return enkel([
        li(r'Följden ökar med 3, så regeln börjar med \(3n\)',
           p(r'\(3n\) ger 3, 6, 9, …, men talen ska vara 5, 8, 11, …')),
        li(r'Varje tal är 2 större än \(3n\)', mt(r'3\cdot1+2=5'), mt(r'3\cdot2+2=8')),
    ], r'\(3n+2\)')


def u_1_1105(g):
    har(g, 'Talföljden 1, 4, 9, 16, …')
    return _se(g, r'Talen är kvadrattal: tal nummer \(n\) är \(n^2\)', ('<p>Talen är kvadrattal.</p>', ''),
               (PIL, RAD))


def u_1_1107(g):
    har(g, 'Talföljden 50, 46, 42, 38, …')
    return _se(g, 'Talen minskar med 4 i varje steg', ('<p>Talen minskar med 4 i varje steg.</p>', ''))


def u_1_1126(g):
    har(g, 'Talföljden 7, 11, 15, 19, … fortsätter på samma sätt. Vilket är det 50:e talet i följden?')
    return enkel([
        li('Talen ökar med 4 i varje steg', mt(r'7,\ 11,\ 15,\ 19,\ \ldots')),
        li('Från det första till det 50:e talet är det 49 steg', mt(r'7+49\cdot4=203')),
        li(r'Kontroll med formeln \(4n+3\)', p(r'Tal nummer \(n\) är \(7+4(n-1)=4n+3\).'), mt(r'4\cdot50+3=203')),
    ], '203')


def u_1_1502(g):
    har(g, 'Tabellen visar ett mönster.')
    return _se(g, 'Antalet ökar med 5 för varje figur', ('<p>Antalet ökar med 5 för varje figur.</p>', ''))


def u_1_1503(g):
    har(g, 'Talföljden 6, 11, 16, 21, …')
    return enkel([
        li(r'Talen ökar med 5, så uttrycket börjar med \(5n\)',
           p(r'\(5n\) ger 5, 10, 15, …, men talen ska vara 6, 11, 16, …')),
        li(r'Varje tal är 1 större än \(5n\)', mt(r'5\cdot1+1=6'), mt(r'5\cdot2+1=11')),
    ], r'\(5n+1\)')


def u_1_1504(g):
    har(g, 'Talföljden 1, 3, 9, 27, …')
    return _se(g, 'Varje tal är tre gånger så stort som det före',
               ('<p>Varje tal är tre gånger så stort som det före.</p>', ''))


def u_1_1505(g):
    har(g, 'Vilket tal saknas i talföljden 3, 7, __, 15, 19?')
    return _se(g, r'Talen ökar med 4: \(3+4=7\) och \(15+4=19\)', ('<p>Talen ökar med 4.</p>', ''))


def u_1_1508(g):
    har(g, r'Figur n har \(4n+2\) plattor.')
    return dict(s=ers(g, _=[rub('Gör samma sak i båda leden', 'Subtrahera 2 och dela med 4'), (PIL, RAD)])['s'])


def u_1_1511(g):
    har(g, 'Ett pärlband följer mönstret röd, blå, blå')
    return enkel([
        li('Mönstret upprepas var tredje pärla', p('Röd, blå, blå, och sedan börjar det om.')),
        li('Dela 50 med 3', mt(r'50=3\cdot16+2')),
        li('Pärla 50 har samma färg som pärla 2', p('Efter 16 hela varv kommer 2 pärlor till. Pärla 2 är blå.')),
    ], 'Blå.')


def u_1_1513(g):
    har(g, 'I dag är det måndag. Vilken veckodag är det om 100 dagar?')
    return enkel([
        li('Veckodagarna upprepas var 7:e dag', mt(r'100=7\cdot14+2')),
        li('Efter 14 hela veckor är det måndag igen', p('Sedan återstår 2 dagar: tisdag och onsdag.')),
    ], 'Onsdag.')


def u_1_1834(g):
    s = ers(g, _=[(r'\qquad ', RAD)])['s']
    assert s.count(r',\ \ ') == 2, g['id']
    return dict(s=s.replace(r',\ \ ', RAD))


def u_1_1835(g):
    return ers(g, c=[(r'\qquad ', RAD)])


def u_1_1838(g):
    return ers(g, c=[(r'\ \Rightarrow\ ', RAD)])


def u_1_1870(g):
    s = ers(g, _=[(r'\qquad ', RAD)])['s']
    assert s.count(r',\ \ ') == 2, g['id']
    return dict(s=s.replace(r',\ \ ', RAD))


def u_6_16(g):
    har(g, r'En figurserie följer regeln \(a_n=3n+1\). En figur har 100 stickor.')
    return enkel([
        li('Sätt uttrycket lika med 100', mt(r'3n+1=100')),
        li('Subtrahera 1 och dela med 3', mt(r'3n=99'), mt(r'n=33')),
        kontroll('n=33', r'3\cdot33+1=100'),
    ], 'Figur 33.', ledtrad=r'Nu vet du antalet stickor men inte \(n\). Sätt därför \(3n+1\) lika med 100.')


def u_6_36(g):
    har(g, 'En serie börjar 2, 6, 12, 20, ...')
    return enkel([
        li('Skriv termerna som produkter', mt(r'2=1\cdot2,\ 6=2\cdot3'), mt(r'12=3\cdot4,\ 20=4\cdot5')),
        li('Den första faktorn är termens nummer och den andra är ett mer', mt(r'a_n=n(n+1)')),
        li('Kontroll med term 5', mt(r'5\cdot6=30'),
           p('Skillnaderna mellan termerna är 4, 6, 8 och sedan 10, och 20 + 10 = 30.')),
    ], r'\(n(n+1)\)')


def u_6_134(g):
    har(g, 'Ta ett tvåsiffrigt positivt heltal. Subtrahera talets siffersumma från talet.')
    return dict(delf(g, (
        [li('Pröva några tal', mt(r'47-(4+7)=36'), mt(r'82-(8+2)=72'), mt(r'15-(1+5)=9')),
         li('Alla resultat är delbara med 9', p('36, 72 och 9 ligger alla i 9:ans tabell.'))],
        'Resultatet verkar alltid vara delbart med 9.'
    ), (
        [li(r'Ett tvåsiffrigt tal med siffrorna \(a\) och \(b\) är \(10a+b\)', p(r'Siffersumman är \(a+b\).')),
         li('Subtrahera siffersumman', mt(r'10a+b-(a+b)=9a')),
         li(r'\(9a\) är delbart med 9 för varje heltal \(a\)', p('Därför gäller regeln för alla tvåsiffriga tal.'))],
        r'Differensen är \(9a\), som alltid är delbar med 9.'
    ), (
        [li(r'Ett tresiffrigt tal är \(100a+10b+c\)', p(r'Siffersumman är \(a+b+c\).')),
         li('Subtrahera siffersumman och bryt ut 9', mt(r'100a+10b+c-(a+b+c)'), mt(r'=99a+9b=9(11a+b)'))],
        'Ja, resultatet är delbart med 9 även för tresiffriga tal.'
    )), ledtrad=p(r'Skriv ett tvåsiffrigt tal som \(10a+b\) och dess siffersumma som \(a+b\). Förenkla differensen '
                  'utan att välja särskilda siffror.'))


def u_1_1119(g):
    har(g, 'Undersök summorna av de första udda talen')
    return delf(g, (
        [li('Summorna är kvadrattal', p(r'1, 4, 9 och 16 är \(1^2\), \(2^2\), \(3^2\) och \(4^2\).')),
         li(r'Tal nummer \(n\) bland de udda talen är \(2n-1\)', mt(r'2n-1=99'), mt(r'n=50'),
            p('Summan har alltså 50 udda tal.')),
         li('Summan av 50 udda tal är 50 i kvadrat', mt(r'50^2=2\,500'))],
        r'\(2\,500\)'
    ), (
        [li(r'Med \(n\) udda tal blir summan \(n^2\)', mt(r'1+3+5+\dots+(2n-1)=n^2')),
         li('Varför: varje nytt udda tal gör kvadraten större',
            p('Lägg 1 prick, sedan 3 prickar som en vinkel runt den, sedan 5 och så vidare. Varje udda tal gör '
              'kvadraten en rad och en kolumn större.'))],
        r'\(n^2\)'
    ))


# Figurmönster.

def u_6_02(g):
    har(g, 'En figurserie har 5 stickor i figur 1, 8 i figur 2 och 11 i figur 3.')
    return enkel([
        li('Antalet ökar med 3 för varje figur', mt(r'5,\ 8,\ 11,\ \ldots')),
        li(r'Figur 1 har 5 stickor, och figur \(n\) har \(n-1\) ökningar till', mt(r'5+3(n-1)'),
           mt(r'=5+3n-3=3n+2')),
        li('Kontroll med figur 1 och figur 3', mt(r'3\cdot1+2=5'), mt(r'3\cdot3+2=11')),
    ], r'\(3n+2\) stickor')


def u_6_15(g):
    har(g, 'Ett mönster byggs av tändstickor.')
    return delf(g, (
        [li('Figur 1 har 4 stickor', p('Varje ny kvadrat delar en sida med den före och kräver 3 nya stickor.')),
         li('Lägg till 3 stickor för varje ny figur', mt(r'4,\ 7,\ 10,\ 13'))],
        '4, 7, 10 och 13 stickor.',
        'Figur 1 har 4 stickor. Hur många nya stickor kräver varje ny kvadrat?'
    ), (
        [li(r'Figur \(n\) har en första kvadrat och \(n-1\) nya kvadrater', mt(r'4+3(n-1)')),
         li('Multiplicera in 3 och förenkla', mt(r'4+3n-3=3n+1')),
         kontroll('n=4', r'3\cdot4+1=13')],
        r'\(3n+1\)',
        r'Figur 1 har 4 stickor. Hur många nya kvadrater har figur \(n\) efter den första?'
    ), (
        [li('Figuren får kräva högst 3 000 stickor', mt(r'3n+1\le3\,000')),
         li('Subtrahera 1 och dela med 3', mt(r'3n\le2\,999'), mt(r'n\le999{,}66\ldots')),
         li('Den största figuren är figur 999', mt(r'3\cdot999+1=2\,998')),
         li('Räkna stickorna som blir över', mt(r'3\,000-2\,998=2'))],
        '2 stickor blir över.',
        r'Vilket är det största heltalet \(n\) där \(3n+1\) inte är större än 3 000?'
    ))


def u_6_416(g):
    har(g, 'Hur många stickor har figur 13?')
    return dict(ledtrad=p(r'Från figur 1 till figur 13 görs 12 ökningar med 3 stickor. Du kan också använda regeln '
                          r'\(3n+1\).'))


def u_1_1103(g):
    har(g, 'Vid ett bord får 6 personer plats.')
    return _se(g, 'Varje nytt bord ger 4 platser till',
               ('<p>Varje nytt bord ger 4 platser till. Från 1 till 8 bord tillkommer 7 bord.</p>',
                '<p>Från 1 till 8 bord tillkommer 7 bord.</p>'))


def u_1_1106(g):
    har(g, 'En trappa byggs av klossar.')
    return _se(g, r'Steg nummer \(n\) kräver \(n\) nya klossar', ('<p>Steg nummer n kräver n klossar till.</p>', ''))


def u_1_1184(g):
    har(g, 'Figurerna är byggda av prickar i ett L-format mönster.')
    return enkel([
        li('Varje ny figur får en prick till på båda armarna', mt(r'3,\ 5,\ 7,\ \ldots')),
        li(r'Figur \(n\) har \(2n+1\) prickar', p('Figur 1 har 3 prickar, och varje figur har 2 fler än den före.')),
        li(r'Sätt in \(n=10\)', mt(r'2\cdot10+1=21')),
    ], '21 prickar.')


def u_1_1185(g):
    har(g, 'Trianglar läggs i en rad av tändstickor. Skriv ett uttryck')
    return enkel([
        li('Räkna stickorna i figurerna', mt(r'3,\ 5,\ 7,\ \ldots')),
        li('Varje ny triangel kräver 2 stickor', p('Den delar en sticka med triangeln före.')),
        li(r'Figur 1 har 3 stickor, och figur \(n\) har \(n-1\) nya trianglar', mt(r'3+2(n-1)=2n+1')),
        kontroll('n=3', r'2\cdot3+1=7'),
    ], r'\(2n+1\)')


def u_1_1186(g):
    har(g, 'Kvadratiska uteplatser läggs med grå plattor')
    return enkel([
        li('Räkna de grå plattorna', p('Sidan 3, 4 och 5 plattor ger 8, 12 och 16 grå plattor.')),
        li(r'Fyra sidor, men hörnen räknas bara en gång: \(4s-4\)',
           p(r'Fyra sidor med \(s\) plattor ger \(4s\), men då räknas de fyra hörnen två gånger.')),
        li(r'Sätt in \(s=10\)', mt(r'4\cdot10-4=36')),
    ], '36 grå plattor.')


def u_1_1188(g):
    har(g, 'Prickarna bildar rektanglar. Figur 1 har 2 prickar')
    return enkel([
        li(r'Figur \(n\) har \(n\) rader med \(n+1\) prickar',
           p(r'Figur 1: \(1\cdot2=2\), figur 2: \(2\cdot3=6\), figur 3: \(3\cdot4=12\).')),
        li('Figur 7 har 7 rader med 8 prickar', mt(r'7\cdot8=56')),
        li('Mönstret är inte linjärt', p('Ökningen är 4, 6, 8, … och alltså inte konstant.')),
    ], '56 prickar.')


def u_1_1189(g):
    har(g, 'Vilken figur har 61 prickar?')
    return dict(s=ers(g, _=[rub(SE, 'Varje figur har 2 prickar mer än den före'),
                            ('<p>Varje figur har 2 prickar mer än den före.</p>', ''),
                            rub('Lös ekvationen', r'Sätt \(2n+1=61\), subtrahera 1 och dela med 2'),
                            (r'2n+1=61\quad\Rightarrow\quad n=30', r'2n+1=61' + RAD + r'2n=60' + RAD + 'n=30')])['s'])


def u_1_1190(g):
    har(g, 'Sexhörningar läggs i en rad av tändstickor.')
    return enkel([
        li('Varje ny sexhörning kräver 5 nya stickor', p('Den delar en sticka med sexhörningen före.')),
        li(r'\(n\) sexhörningar kräver \(5n+1\) stickor', mt(r'6+5(n-1)=5n+1')),
        li('Det finns högst 100 stickor', mt(r'5n+1\le100'), mt(r'n\le19{,}8')),
        li('Antalet sexhörningar är ett heltal',
           p(r'19 sexhörningar kräver \(5\cdot19+1=96\) stickor, och 20 skulle kräva 101.')),
    ], '19 sexhörningar.')


def u_8_20(g):
    har(g, 'Runt det läggs en ram som är en platta bred')
    return enkel([
        li(r'Ramen och den vita kvadraten bildar en kvadrat med sidan \(n+2\)', mt(r'(n+2)^2')),
        li('Ta bort den vita kvadraten', mt(r'(n+2)^2-n^2')),
        li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'=n^2+4n+4-n^2'), mt(r'=4n+4')),
        li(r'Kontroll med \(n=1\)', p(r'En vit platta får en ram av 8 plattor, och \(4\cdot1+4=8\).')),
    ], r'\(4n+4\) plattor')


def u_1_1500(g):
    har(g, 'Figurerna är byggda av prickar.')
    return _se(g, r'Figur \(n\) är en kvadrat med \(n\) prickar på varje sida',
               ('<p>Figur n är en kvadrat med n prickar på varje sida.</p>', ''))


def u_1_1501(g):
    har(g, 'Husen byggs av tändstickor.')
    return enkel([
        li('Räkna stickorna i figurerna', mt(r'5,\ 9,\ 13')),
        li('Varje nytt hus kräver 4 stickor, eftersom väggen delas', mt(r'13+4=17')),
    ], '17 stickor.')


def u_1_1506(g):
    har(g, 'Prickarna bildar trianglar.')
    return enkel([
        li('Varje figur får en ny nedersta rad med en prick mer',
           p('Figur 4 har 10 prickar, och den nya raden i figur 5 har 5 prickar.')),
        li('Lägg till den nya raden', mt(r'10+5=15')),
    ], '15 prickar.')


def u_1_1507(g):
    har(g, 'Kvadratiska bord ställs i en rad.')
    return enkel([
        li('Långsidorna: en plats ovanför och en nedanför varje bord', mt(r'2\cdot10=20')),
        li('Kortsidorna: en plats i var ände', mt(r'20+2=22')),
    ], '22 personer.')


def u_1_1509(g):
    har(g, 'Hur många stickor behövs till figur 25?')
    return enkel([
        li('Räkna stickorna i figurerna', mt(r'3,\ 5,\ 7')),
        li('Den första triangeln kräver 3 stickor och varje ny 2 till',
           p('Figur 25 har 24 nya trianglar efter den första.'), mt(r'3+24\cdot2=51')),
        li(r'Kontroll med uttrycket \(2n+1\)', mt(r'2\cdot25+1=51')),
    ], '51 stickor.')


def u_1_1510(g):
    har(g, 'Ett staket byggs i sektioner.')
    return _se(g, 'Det behövs en stolpe mer än antalet sektioner',
               ('<p>Det behövs en stolpe mer än antalet sektioner.</p>', ''))


def u_1_1514(g):
    har(g, 'Vilket uttryck ger antalet prickar i figur n?')
    return _se(g, r'Figur \(n\) har \(n\) rader med \(n+1\) prickar i varje',
               ('<p>Figur n har n rader med n + 1 prickar i varje.</p>', ''),
               ledtrad='Räkna rader och prickar per rad i figur 1, 2 och 3. Hur hänger de ihop med figurnumret?')


def u_1_1515(g):
    har(g, 'Prickarna i figuren bildar en kvadratisk ram')
    return enkel([
        li(r'Fyra sidor med \(n\) prickar ger \(4n\)', p('Varje hörnprick ligger på två sidor och räknas då två gånger.')),
        li('Dra bort de fyra hörnen', mt(r'4n-4')),
        li(r'Kontroll med \(n=5\)', mt(r'4\cdot5-4=16')),
    ], r'\(4n-4\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
