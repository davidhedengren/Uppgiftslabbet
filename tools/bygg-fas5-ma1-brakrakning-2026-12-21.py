r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `brakrakning` (2026-12-21).

Ändringar:
- Facit utan rubriker eller utan steg får egna steglistor med rubriker som säger vad som görs med uppgiftens tal.
- Delade ledtrådar mellan huvuduppgift och delkort och mellan provvarianter byts mot egna ledtrådar.
- Text: ”Eleven” i facit heter nu som personen i uppgiften, och ett mellanslag före punkt i 0.137 är borttaget.
- Del 2, mängdträningen 0.1266–0.1289 och 0.1330–0.1342: rubrikerna ”Skriv bråken med gemensam nämnare”, ”Förkorta
  täljare och nämnare” och ”Skriv heltalet som ett bråk” visar delens tal, och varje del har en egen ledtråd. Rubrikerna
  med räkneregeln står kvar.
- Låsta värden behålls: alternativen i 0.36, 0.51, 0.87, 0.301 och 0.309 och svaren i 0.1242–0.1252.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-brakrakning-2026-12-21.py [--skriv]
"""
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers, rub, delf, lt_delar, sla_ihop  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'brakrakning'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


# --- Mallrubriker byts ----------------------------------------------------------------------------------------------

GN = 'Skriv bråken med gemensam nämnare och räkna med täljarna'
RAD = r'\]</div><div class="facit-matte">\['
FF = 'Förläng eller förkorta: multiplicera eller dividera täljare och nämnare med samma tal'


def u_0_18(g):
    har(g, r'Beräkna \(\frac12+\frac13\).')
    return ers(g, _=[rub(GN, 'Halvor och tredjedelar blir sjättedelar. Addera täljarna')])


def u_0_21(g):
    har(g, r'Beräkna \(\frac7{12}+\frac5{18}-\frac19\).')
    return ers(g, _=[rub(GN, '36 är den minsta nämnare som 12, 18 och 9 går upp i'), rub(FF, 'Förkorta med 9'),
                     (r'-\frac19=\frac{21}{36}', r'-\frac19' + RAD + r'=\frac{21}{36}')])


def u_0_24(g):
    har(g, r'Beräkna \(\frac9{14}-\frac27+\frac5{21}\).')
    return ers(g, _=[rub(GN, '42 är den minsta nämnare som 14, 7 och 21 går upp i'),
                     (r'+\frac5{21}=\frac{27}{42}', r'+\frac5{21}' + RAD + r'=\frac{27}{42}')])


def u_0_27(g):
    har(g, r'Vilket heltal ska stå i rutan?')
    return ers(g, _=[rub(GN, 'Skriv tredjedelar och fjärdedelar som tolftedelar'),
                     (r'=\frac{5}{12}\]</div></li></ol>',
                      r'=\frac{5}{12}\]</div><p>Rutan ska innehålla 5.</p></li></ol>')])


def u_0_39(g):
    har(g, r'Beräkna \(\frac34\cdot\frac89\).')
    return ers(g, _=[rub(FF, 'Förkorta med 12')])


def u_0_75(g):
    har(g, r'Beräkna \(2+\frac34-\frac56\).')
    return ers(g, _=[rub(GN, 'Skriv heltalet 2 och bråken som tolftedelar')])


def u_0_78(g):
    har(g, r'Beräkna \(\frac92-\frac74-\frac58\).')
    return ers(g, _=[rub(GN, 'Skriv halvor och fjärdedelar som åttondelar')])


def u_0_120(g):
    har(g, r'Beräkna \(-\frac34+\frac56\).')
    return ers(g, _=[rub(GN, 'Skriv båda bråken som tolftedelar och behåll minustecknet')])


def u_0_707(g):
    har(g, r'Beräkna \(\frac{5}{6}-\frac{3}{4}\).')
    return ers(g, _=[rub(GN, 'Den minsta gemensamma nämnaren för 6 och 4 är 12')])


def u_0_939(g):
    har(g, r'Beräkna \(\frac{3}{10}+\frac25\).')
    return ers(g, _=[rub(GN, 'Förläng två femtedelar med 2 till tiondelar')])


def u_0_940(g):
    har(g, r'Hur många sextondelar är \(\frac34\)?')
    return ers(g, _=[rub(FF, 'Förläng med 4, eftersom 4 · 4 = 16')])


def u_0_1242(g):
    har(g, r'Beräkna \(\frac13+\frac14\).')
    return ers(g, _=[rub(GN, 'Stapelns 12 delar: en tredjedel är 4 delar och en fjärdedel 3 delar')])


def u_0_1247(g):
    har(g, r'Figuren visar \(\frac34\) (blå ram) och \(\frac25\) (orange ram) av samma kvadrat.')
    return ers(g, _=[rub(FF, 'Förkorta med 2'),
                     (r'\[\frac34\cdot\frac25=\frac{6}{20}\]</div>',
                      r'\[\frac34\cdot\frac25=\frac{6}{20}\]</div><p>Överlappet i figuren är 6 av 20 rutor.</p>')])


def u_0_1251(g):
    har(g, 'Vilket bråk är störst?')
    return enkel([
        li('Skriv båda bråken som fyrtiondelar', mt(r'\frac58=\frac{25}{40}'), mt(r'\frac35=\frac{24}{40}')),
        li('Jämför täljarna', p(r'\(25\gt24\), så \(\frac58\) är störst. I figuren är den färgade delen av den '
                                r'första stången något längre.')),
    ], r'\(\frac58\)')


# --- Begrepp och flerval -------------------------------------------------------------------------------------------

def u_0_36(g):
    har(g, 'Vilket uttryck betyder tre fjärdedelar av två tredjedelar?')
    return enkel([
        li('”Av” betyder gånger',
           p(r'Hälften av 10 är \(\frac12\cdot10=5\). På samma sätt är tre fjärdedelar av något lika med '
             r'\(\frac34\) gånger det.')),
        li(r'Det som tas en del av är \(\frac23\)', mt(r'\frac34\ \text{av}\ \frac23=\frac34\cdot\frac23')),
    ], r'\(\frac34\cdot\frac23\)')


def u_0_45(g):
    har(g, r'Beräkna \(\frac7{12}\cdot\frac{18}{35}\cdot\frac{10}{9}\).')
    return enkel([
        li('Skriv allt på ett bråkstreck', mt(r'\frac{7\cdot18\cdot10}{12\cdot35\cdot9}')),
        li('Förkorta 7 mot 35 och 18 mot 9 innan du multiplicerar',
           p(r'\(35=7\cdot5\) och \(18=2\cdot9\):'), mt(r'\frac{1\cdot2\cdot10}{12\cdot5\cdot1}=\frac{20}{60}')),
        li('Förkorta med 20', mt(r'\frac{20}{60}=\frac13')),
    ], r'\(\frac13\)')


def u_0_51(g):
    har(g, 'Vilken av beräkningarna går inte att utföra?')
    return enkel([
        li(r'Kontrollera division med multiplikation',
           p(r'\(\frac35\div0=k\) skulle betyda att \(k\cdot0=\frac35\). Men \(k\cdot0=0\) för alla tal \(k\), '
             r'så något sådant \(k\) finns inte.')),
        li('De andra beräkningarna har värden',
           mt(r'0\div\frac35=0'), mt(r'\frac35\cdot0=0'), mt(r'0+\frac35=\frac35')),
    ], r'\(\frac35\div0\) går inte att beräkna.')


def u_0_57(g):
    har(g, r'Beräkna \(\frac34-\frac23\cdot\frac38\).')
    return enkel([
        li('Multiplikation före subtraktion', mt(r'\frac23\cdot\frac38=\frac{6}{24}=\frac14')),
        li('Subtrahera fjärdedelarna', mt(r'\frac34-\frac14=\frac24=\frac12')),
    ], r'\(\frac12\)')


def u_0_60(g):
    har(g, r'Lukas skriver \(\frac12+\frac13=\frac25\).')
    return enkel([
        li('Halvor och tredjedelar är olika stora delar',
           p(r'Täljarna räknar delar av olika storlek, så de kan inte läggas ihop direkt. '
             r'Svaret \(\frac25\) är dessutom mindre än \(\frac12\), fast något har lagts till.')),
        li('Skriv båda bråken som sjättedelar', mt(r'\frac12=\frac36'), mt(r'\frac13=\frac26')),
        li('Addera täljarna och behåll nämnaren 6', mt(r'\frac36+\frac26=\frac56')),
    ], 'Gör nämnarna lika genom förlängning och addera sedan täljarna.')


def u_0_63(g):
    har(g, r'Vilket räknesätt ska stå i rutan?')
    return enkel([
        li(r'\(\frac89\) är större än båda bråken',
           p(r'\(\frac23\approx0{,}67\) och \(\frac34=0{,}75\), men \(\frac89\approx0{,}89\). Svaret är mindre än 1, '
             r'så summan \(\frac{17}{12}\) passar inte heller.')),
        li('Pröva division: multiplicera med det inverterade bråket', mt(r'\frac23\div\frac34=\frac23\cdot\frac43=\frac89')),
        li('De andra räknesätten', mt(r'\frac23\cdot\frac34=\frac12'), mt(r'\frac23-\frac34=-\frac1{12}')),
    ], 'division')


def u_0_66(g):
    har(g, r'Hur stora är \(\frac34\cdot\frac25\) och \(\frac34\div\frac25\) jämfört med \(\frac34\)?')
    return enkel([
        li(r'Att multiplicera med \(\frac25\) är att ta två femtedelar av talet',
           p(r'\(\frac25\) är mindre än 1, så produkten blir mindre än \(\frac34\).')),
        li(r'Att dividera med \(\frac25\) är att multiplicera med \(\frac52\)',
           p(r'\(\frac52\) är större än 1, så kvoten blir större än \(\frac34\).')),
    ], 'Produkten är mindre; kvoten är större.')


def u_0_72(g):
    har(g, r'Varje skylt kräver \(\frac14\) liter.')
    return enkel([
        li('Antalet skyltar är färgen delat med åtgången per skylt',
           mt(r'\frac56\div\frac14=\frac56\cdot4=\frac{20}{6}=\frac{10}3')),
        li(r'\(\frac{10}3=3\frac13\), så bara 3 skyltar blir hela',
           p(r'Tre skyltar kräver \(\frac34\) liter. Fyra skulle kräva 1 liter, mer än \(\frac56\) liter.')),
    ], '3 hela skyltar.')


def u_0_87(g):
    har(g, 'Två positiva tal x och y är båda mindre än 1.')
    return enkel([
        li(r'Jämför \(xy\) med \(x\)',
           p(r'\(xy\) är \(x\) gånger ett tal mindre än 1, så \(xy\lt x\).')),
        li(r'Jämför \(xy\) med \(y\)',
           p(r'\(xy\) är \(y\) gånger ett tal mindre än 1, så \(xy\lt y\).')),
        li('Pröva med tal', mt(r'\frac12\cdot\frac13=\frac16'), p(r'\(\frac16\) är mindre än både \(\frac12\) och \(\frac13\).')),
    ], 'Produkten xy är mindre än både x och y.')


def u_0_90(g):
    har(g, r'\(-\frac34+\frac56-\frac18\)')
    return delf(g,
                ([li('Den minsta gemensamma nämnaren för 4, 6 och 8 är 24',
                     mt(r'-\frac34+\frac56-\frac18=-\frac{18}{24}+\frac{20}{24}-\frac3{24}')),
                  li('Räkna med täljarna', mt(r'\frac{-18+20-3}{24}=-\frac1{24}'))], r'\(-\frac1{24}\)',
                 'Vilken nämnare går både 4, 6 och 8 jämnt upp i? Behåll varje terms tecken.'),
                ([li('Att subtrahera ett negativt tal är att addera', mt(r'\frac7{12}-\left(-\frac5{18}\right)-\frac14'
                                                                     r'=\frac7{12}+\frac5{18}-\frac14')),
                  li('Skriv alla bråken som 36-delar', mt(r'\frac{21}{36}+\frac{10}{36}-\frac9{36}=\frac{22}{36}')),
                  li('Förkorta med 2', mt(r'\frac{22}{36}=\frac{11}{18}'))], r'\(\frac{11}{18}\)'),
                ([li('Multiplicera först: minus gånger plus ger minus',
                     mt(r'-\frac23\cdot\frac9{10}=-\frac{18}{30}=-\frac35')),
                  li('Addera en femtedel', mt(r'-\frac35+\frac15=-\frac25'))], r'\(-\frac25\)'))


def u_0_96(g):
    har(g, 'Nils adderar täljarna för sig och nämnarna för sig.')
    return enkel([
        li('Pröva med två olika bråk',
           p(r'\(\frac13\) och \(\frac12\) ger \(\frac{1+1}{3+2}=\frac25\), och \(\frac13\lt\frac25\lt\frac12\).')),
        li(r'Allmänt: om \(\frac ab\lt\frac cd\) så är \(ad\lt bc\)',
           p(r'\(\frac ab\lt\frac{a+c}{b+d}\) betyder \(a(b+d)\lt b(a+c)\), alltså \(ad\lt bc\).'),
           p(r'\(\frac{a+c}{b+d}\lt\frac cd\) betyder \((a+c)d\lt c(b+d)\), alltså också \(ad\lt bc\).')),
        li('Lika bråk ger samma värde',
           p(r'\(\frac12\) och \(\frac24\) ger \(\frac36=\frac12\). Nils regel ger aldrig summan av bråken.')),
    ], 'Det ligger mellan båda, eller är lika med båda.')


# --- Del av, det hela och återstoden -------------------------------------------------------------------------------

def _del_av(namn, tal, n, t, svar):
    """En n-del av talet, sedan t sådana delar."""
    return ([li(f'En {namn} av {tal}', mt(rf'{tal}\div{n}={tal // n}')),
             li(f'{t} sådana delar', mt(rf'{t}\cdot{tal // n}={svar}'))], str(svar))


def u_0_99(g):
    har(g, r'Beräkna \(\frac7{12}\) av 180.')
    return delf(g,
                _del_av('tolftedel', 180, 12, 7, 105) + ('Hur mycket är en tolftedel av 180?',),
                _del_av('femtondel', 225, 15, 11, 165),
                _del_av('fjortondel', 196, 14, 9, 126))


def _hela(namn, del_, t, n):
    en = del_ // t
    return ([li(f'{t} {namn}ar är {del_}, så en {namn} är {en}', mt(rf'{del_}\div{t}={en}')),
             li(f'Hela talet är {n} {namn}ar', mt(rf'{n}\cdot{en}={n * en}'))], str(n * en))


def u_0_102(g):
    har(g, r'\(\frac58\) av ett tal är 45. Bestäm talet.')
    return delf(g,
                _hela('åttondel', 45, 5, 8) + ('Hur mycket är en åttondel av talet om fem åttondelar är 45?',),
                _hela('tolftedel', 56, 7, 12),
                _hela('tjugondel', 72, 9, 20))


def u_0_105(g):
    har(g, r'En tank på 84 liter är fylld till \(\frac57\).')
    return delf(g,
                ([li('En sjundedel av 84 liter', mt(r'84\div7=12\,\text{liter}')),
                  li('Fem sjundedelar', mt(r'5\cdot12=60\,\text{liter}'))], '60 liter',
                 'Hur många liter är en sjundedel av tanken?'),
                ([li('Elva sextondelar är 55 km, så en sextondel är 5 km', mt(r'55\div11=5\,\text{km}')),
                  li('Hela sträckan är sexton sextondelar', mt(r'16\cdot5=80\,\text{km}'))], '80 km'),
                ([li('En femtondel av klassen', mt(r'30\div15=2')),
                  li('Sju femtondelar är frånvarande', mt(r'7\cdot2=14')),
                  li('Resten är närvarande', mt(r'30-14=16'))], '16 elever'))


def u_0_108(g):
    har(g, r'En behållare är fylld till \(\frac{11}{12}\).')
    return delf(g,
                ([li('Båda andelarna gäller hela behållaren, så de kan subtraheras',
                     mt(r'\frac{11}{12}-\frac14=\frac{11}{12}-\frac3{12}=\frac8{12}')),
                  li('Förkorta med 4', mt(r'\frac8{12}=\frac23'))], r'\(\frac23\) av behållaren',
                 r'Både \(\frac{11}{12}\) och \(\frac14\) är andelar av hela behållaren. Vilken gemensam nämnare passar?'),
                ([li('Hela rullen är 1. Dra bort de två använda delarna', mt(r'1-\frac25-\frac16')),
                  li('Skriv allt som trettiondelar', mt(r'\frac{30}{30}-\frac{12}{30}-\frac5{30}=\frac{13}{30}'))],
                 r'\(\frac{13}{30}\) av rullen'),
                ([li('Gjort sammanlagt', mt(r'\frac38+\frac5{16}=\frac6{16}+\frac5{16}=\frac{11}{16}')),
                  li('Det som återstår av hela uppgiften', mt(r'1-\frac{11}{16}=\frac5{16}'))],
                 r'\(\frac5{16}\) av uppgiften'))


def u_0_111(g):
    har(g, 'Därefter fylls 10 liter på och tanken är då fylld till')
    return enkel([
        li(r'Två tredjedelar av vattnet blir kvar', mt(r'\frac23\cdot\frac34=\frac12'),
           p('Tanken är halvfull före påfyllningen.')),
        li('De 10 litrarna är skillnaden mellan två tredjedelar och en halv', mt(r'\frac23-\frac12=\frac46-\frac36=\frac16')),
        li('En sjättedel är 10 liter', mt(r'6\cdot10=60\,\text{liter}')),
        li('Kontroll', p(r'\(\frac34\) av 60 är 45 liter. Avtappning 15 liter ger 30 liter, och påfyllning ger '
                         r'40 liter, som är \(\frac23\) av 60.')),
    ], '60 liter.')


def u_0_114(g):
    har(g, 'Fyra av dem som åker buss börjar i stället cykla.')
    return enkel([
        li(r'Cyklisterna ökar från en tredjedel till en halv av klassen', mt(r'\frac12-\frac13=\frac36-\frac26=\frac16')),
        li('En sjättedel av klassen är 4 elever', mt(r'6\cdot4=24')),
        li('Kontroll',
           p('Från början cyklar 8, och de övriga 16 delas lika: 8 går och 8 åker buss. Efter bytet cyklar 12, '
             'som är hälften av 24.')),
    ], '24 elever.')


def u_0_117(g):
    har(g, r'Ali använder först \(\frac13\) av sin färg')
    return enkel([
        li(r'Ali har kvar \(\frac34\) av \(\frac23\)', mt(r'\left(1-\frac13\right)\left(1-\frac14\right)=\frac23\cdot\frac34=\frac12')),
        li(r'Bea har kvar \(\frac23\) av \(\frac34\)', mt(r'\left(1-\frac14\right)\left(1-\frac13\right)=\frac34\cdot\frac23=\frac12')),
        li(r'Allmänt med andelarna \(p\) och \(q\) och mängden \(V\)',
           mt(r'\text{Ali: }V(1-p)(1-q)'), mt(r'\text{Bea: }V(1-q)(1-p)'),
           p('Faktorernas ordning ändrar inte en produkt, så de har alltid lika mycket kvar.')),
        li('När gäller slutsatsen?',
           p(r'För alla andelar \(0\lt p,q\lt1\), så länge varje andel tas av den mängd som finns kvar just då.')),
    ], 'Ja, båda har kvar hälften. Det gäller för alla andelar p och q, eftersom V(1 − p)(1 − q) = V(1 − q)(1 − p).')


def u_0_135(g):
    har(g, 'Sofia påstår att')
    return enkel([
        li('Ett motexempel räcker för att visa att regeln är fel',
           mt(r'\frac12+\frac13=\frac36+\frac26=\frac56'),
           p(r'Sofias regel ger \(\frac{1+1}{2+3}=\frac25\), som till och med är mindre än \(\frac12\).')),
        li(r'Gemensam nämnare \(bd\)', mt(r'\frac ab=\frac{ad}{bd}'), mt(r'\frac cd=\frac{bc}{bd}')),
        li('Addera täljarna och behåll nämnaren', mt(r'\frac ab+\frac cd=\frac{ad+bc}{bd}'),
           p('Nämnaren säger hur stora delarna är. Täljarna räknar hur många delar det finns, och bara delar av '
             'samma storlek kan räknas ihop.')),
    ], r'Regeln stämmer inte. Bråken skrivs först med gemensam nämnare: \(\frac ab+\frac cd=\frac{ad+bc}{bd}\).')


def u_0_137(g):
    har(g, 'Därefter används')
    return enkel([
        li('Kvar efter första gången', mt(r'1-\frac25=\frac35')),
        li(r'Två tredjedelar av resten blir kvar', mt(r'\frac23\cdot\frac35=\frac6{15}=\frac25')),
    ], r'\(\frac25\) av innehållet.', t=g['t'].replace('återstår .', 'återstår.'))


def u_0_139(g):
    har(g, 'Efter andra dagen återstår 90 sidor.')
    return enkel([
        li('Kvar efter dag 1', mt(r'1-\frac38=\frac58')),
        li(r'Tre femtedelar av resten är kvar efter dag 2', mt(r'\frac35\cdot\frac58=\frac38')),
        li(r'\(\frac38\) av boken är 90 sidor', mt(r'90\div3=30'), mt(r'8\cdot30=240')),
    ], '240 sidor.')


def u_0_141(g):
    har(g, r'Lös ekvationen')
    return enkel([
        li('Skriv vänsterledet med nämnaren 24', mt(r'\frac{8x}{24}-\frac{3x}{24}=\frac{5x}{24}')),
        li('Skriv högerledet med samma nämnare', mt(r'\frac5{12}=\frac{10}{24}')),
        li('Täljarna måste vara lika', mt(r'5x=10'), mt(r'x=2')),
    ], r'\(x=2\)')


def u_0_150(g):
    har(g, r'Dividera sedan resultatet med')
    return enkel([
        li('Skillnaden med nämnaren 20', mt(r'\frac34-\frac25=\frac{15}{20}-\frac8{20}=\frac7{20}')),
        li('Det som divideras med', mt(r'1-\frac7{10}=\frac3{10}')),
        li(r'Dela med \(\frac3{10}\) genom att multiplicera med \(\frac{10}3\)',
           mt(r'\frac7{20}\cdot\frac{10}3=\frac{70}{60}=\frac76')),
    ], r'\(\frac76\)')


def u_0_151(g):
    har(g, r'Du har \(\frac{17}{8}\) liter mjölk')
    return enkel([
        li('Mjölk till en portion', mt(r'\frac34\div6=\frac3{24}=\frac18\,\text{liter}')),
        li('Hur många åttondelar finns i 17 åttondelar?', mt(r'\frac{17}8\div\frac18=17')),
    ], '17 portioner.')


def u_0_152(g):
    har(g, r'Erik ska dividera')
    return enkel([
        li('Erik har räknat ut en produkt i stället för en kvot',
           p(r'Att dela med \(\frac{10}9\) är detsamma som att multiplicera med det inverterade bråket \(\frac9{10}\).')),
        li('Rätt beräkning', mt(r'\frac56\cdot\frac9{10}=\frac{45}{60}=\frac34')),
        li('Kontroll med multiplikation', mt(r'\frac34\cdot\frac{10}9=\frac{30}{36}=\frac56')),
    ], r'Erik har multiplicerat med \(\frac{10}9\) i stället för med \(\frac9{10}\). Rätt svar är \(\frac34\).')


def u_0_153(g):
    har(g, r'Det ena är \(\frac7{15}\).')
    return enkel([
        li('Det andra bråket', mt(r'1-\frac7{15}=\frac8{15}')),
        li('Nämnaren måste vara en multipel av 15',
           p('Båda bråken är i enklaste form. Multiplerna av 15 är 15, 30, …, 90, 105, …, och 105 är den minsta '
             'över 100.')),
        li('Förläng båda med 7', mt(r'\frac7{15}=\frac{49}{105}'), mt(r'\frac8{15}=\frac{56}{105}')),
    ], 'Nämnaren 105 och täljarna 49 och 56.')


def u_0_154(g):
    har(g, r'Efter att 12 liter fyllts på')
    return enkel([
        li('Påfyllningen är skillnaden mellan fyllnadsgraderna', mt(r'\frac56-\frac23=\frac56-\frac46=\frac16')),
        li('En sjättedel av behållaren är 12 liter', mt(r'6\cdot12=72\,\text{liter}')),
    ], '72 liter.')


# --- Räkneordning, förkortning och jämförelse ----------------------------------------------------------------------

def u_0_292(g):
    har(g, r'\frac12+\frac34\cdot\frac23')
    return enkel([
        li('Multiplikation före addition', mt(r'\frac34\cdot\frac23=\frac6{12}=\frac12')),
        li('Två halvor blir en hel', mt(r'\frac12+\frac12=1')),
    ], r'\(1\)')


def u_0_293(g):
    har(g, r'(\frac12+\frac14)\cdot\frac23')
    return enkel([
        li('Parentesen först: skriv halvan som fjärdedelar', mt(r'\frac12+\frac14=\frac24+\frac14=\frac34')),
        li('Multiplicera med två tredjedelar', mt(r'\frac34\cdot\frac23=\frac6{12}=\frac12')),
    ], r'\(\frac12\)')


def u_0_295(g):
    har(g, r'(\frac56-\frac13)\div\frac12')
    return enkel([
        li('Parentesen först: skriv tredjedelen som sjättedelar', mt(r'\frac56-\frac26=\frac36=\frac12')),
        li('En halv delat med en halv', mt(r'\frac12\div\frac12=1'), p('En halv ryms precis en gång i en halv.')),
    ], r'\(1\)')


def u_0_296(g):
    har(g, r'1-\frac34\div\frac32')
    return enkel([
        li(r'Division före subtraktion: multiplicera med \(\frac23\)', mt(r'\frac34\div\frac32=\frac34\cdot\frac23=\frac12')),
        li('Subtrahera från 1', mt(r'1-\frac12=\frac12')),
    ], r'\(\frac12\)')


def u_0_297(g):
    har(g, r'\frac23+(\frac12)^2')
    return enkel([
        li('Potensen först: kvadrera täljare och nämnare', mt(r'\left(\frac12\right)^2=\frac{1^2}{2^2}=\frac14')),
        li('Addera med nämnaren 12', mt(r'\frac23+\frac14=\frac8{12}+\frac3{12}=\frac{11}{12}')),
    ], r'\(\frac{11}{12}\)')


def u_0_298(g):
    har(g, r'(\frac34-\frac14)^2\cdot4')
    return enkel([
        li('Parentesen först', mt(r'\frac34-\frac14=\frac24=\frac12')),
        li('Kvadrera och multiplicera med 4', mt(r'\left(\frac12\right)^2=\frac14'), mt(r'\frac14\cdot4=1')),
    ], r'\(1\)')


def u_0_300(g):
    har(g, r'Förkorta \(\frac{42}{63}\) så långt som möjligt.')
    return enkel([
        li('Sök den största gemensamma faktorn', p(r'\(42=2\cdot21\) och \(63=3\cdot21\), så 21 delar båda.')),
        li('Förkorta med 21', mt(r'\frac{42}{63}=\frac{42\div21}{63\div21}=\frac23')),
    ], r'\(\frac23\)')


def u_0_301(g):
    har(g, r'Vilket av bråken är \(\frac{56}{98}\) förkortat så långt som möjligt?')
    return enkel([
        li(r'56 och 98 har den gemensamma faktorn 14', p(r'\(56=4\cdot14\) och \(98=7\cdot14\).'),
           mt(r'\frac{56}{98}=\frac47')),
        li('De andra alternativen kan förkortas mer',
           p(r'\(\frac{28}{49}\) kan förkortas med 7 och \(\frac8{14}\) med 2. Båda blir \(\frac47\).')),
    ], r'\(\frac47\)')


def u_0_302(g):
    har(g, 'Fyll i det saknade talet')
    return enkel([
        li('Nämnaren 60 har dividerats med 15', mt(r'60\div15=4')),
        li('Dividera täljaren med samma tal', mt(r'45\div15=3'), mt(r'\frac{45}{60}=\frac34')),
    ], '3')


def u_0_303(g):
    har(g, r'Förkorta \(\frac{54}{90}\) så långt som möjligt.')
    return enkel([
        li('Sök den största gemensamma faktorn', p(r'\(54=3\cdot18\) och \(90=5\cdot18\), så 18 delar båda.')),
        li('Förkorta med 18', mt(r'\frac{54}{90}=\frac{54\div18}{90\div18}=\frac35')),
    ], r'\(\frac35\)')


def u_0_304(g):
    har(g, r'Förkorta \(\frac{120}{168}\) så långt som möjligt.')
    return enkel([
        li('Förkorta i flera steg om du inte ser den största faktorn direkt',
           mt(r'\frac{120}{168}=\frac{60}{84}=\frac{30}{42}=\frac{15}{21}=\frac57'),
           p('Där har täljare och nämnare delats med 2, 2, 2 och 3, sammanlagt med 24.')),
        li('5 och 7 har ingen gemensam faktor', p(r'\(\frac57\) går inte att förkorta mer.')),
    ], r'\(\frac57\)')


def u_0_307(g):
    har(g, r'Jämför \(\frac57\) och \(\frac59\).')
    return enkel([
        li('Samma täljare: jämför delarnas storlek',
           p('Om en helhet delas i 7 delar blir delarna större än om den delas i 9 delar.')),
        li('Fem stora delar är mer än fem små', mt(r'\frac57\gt\frac59')),
    ], r'\(\frac57\)')


def u_0_308(g):
    har(g, r'Skriv bråken \(\frac34\), \(\frac5{12}\) och \(\frac23\) i storleksordning.')
    return enkel([
        li('Skriv alla bråken som tolftedelar', mt(r'\frac34=\frac9{12}'), mt(r'\frac23=\frac8{12}'),
           p(r'\(\frac5{12}\) har redan nämnaren 12.')),
        li('Ordna efter täljarna 5, 8 och 9', mt(r'\frac5{12}\lt\frac8{12}\lt\frac9{12}')),
    ], r'\(\frac5{12}\lt\frac23\lt\frac34\)')


def u_0_309(g):
    har(g, 'Vilket påstående stämmer?')
    return enkel([
        li(r'Skriv båda bråken med nämnaren \(9\cdot11=99\)', mt(r'\frac49=\frac{44}{99}'), mt(r'\frac5{11}=\frac{45}{99}')),
        li('Jämför täljarna', p(r'\(44\lt45\), så det första bråket är mindre.')),
    ], r'\(\frac49\lt\frac5{11}\)')


def u_0_705(g):
    har(g, r'Beräkna \(\frac{2}{3}+\frac{1}{6}\).')
    return enkel([
        li('Förläng två tredjedelar med 2 till sjättedelar', mt(r'\frac23=\frac46')),
        li('Addera täljarna och behåll nämnaren 6', mt(r'\frac46+\frac16=\frac56')),
    ], r'\(\frac56\)')


def u_0_708(g):
    har(g, r'Beräkna \(\frac{2}{5}\cdot\frac{15}{4}\).')
    return enkel([
        li('Täljare gånger täljare och nämnare gånger nämnare', mt(r'\frac{2\cdot15}{5\cdot4}=\frac{30}{20}')),
        li('Förkorta med 10', mt(r'\frac{30}{20}=\frac32')),
    ], r'\(\frac32\)')


def u_0_709(g):
    har(g, r'Beräkna \(\frac{3}{4}:\frac{3}{8}\).')
    return enkel([
        li(r'Dela med \(\frac38\) genom att multiplicera med \(\frac83\)', mt(r'\frac34\cdot\frac83=\frac{24}{12}=2')),
        li('Kontroll', p(r'\(\frac34=\frac68\), och tre åttondelar ryms två gånger i sex åttondelar.')),
    ], r'\(2\)')


# --- Vardagsproblem och fördjupning --------------------------------------------------------------------------------

def u_0_930(g):
    har(g, r'Hur många minuter är \(\frac34\) timme?')
    return enkel([
        li('En fjärdedels timme', mt(r'60\div4=15\,\text{min}')),
        li('Tre fjärdedelar', mt(r'3\cdot15=45\,\text{min}')),
    ], '45 min')


def u_0_936(g):
    har(g, 'En takt innehåller en halvnot, en fjärdedelsnot och resten åttondelsnoter.')
    return enkel([
        li('Halvnoten och fjärdedelsnoten fyller tre fjärdedelar av takten', mt(r'\frac12+\frac14=\frac24+\frac14=\frac34')),
        li('Resten av takten är en fjärdedel', mt(r'1-\frac34=\frac14')),
        li('En fjärdedel är två åttondelar', mt(r'\frac14=\frac28')),
    ], '2 åttondelsnoter.')


def u_0_937(g):
    har(g, r'Ett recept för 4 personer innehåller \(\frac34\) dl grädde.')
    return enkel([
        li(r'6 personer är \(\frac32\) gånger så många som 4', mt(r'\frac64=\frac32')),
        li('Multiplicera grädden med samma tal', mt(r'\frac34\cdot\frac32=\frac98\,\text{dl}'),
           p(r'\(\frac98\) dl är \(1\frac18\) dl.')),
    ], r'\(\frac98\) dl')


def u_0_944(g):
    har(g, r'En tank rymmer 60 liter och är fylld till \(\frac25\).')
    return enkel([
        li('Innehållet nu', mt(r'\frac25\cdot60=2\cdot12=24\,\text{liter}')),
        li('Innehållet när tanken är fylld till tre fjärdedelar', mt(r'\frac34\cdot60=3\cdot15=45\,\text{liter}')),
        li('Påfyllningen är skillnaden', mt(r'45-24=21\,\text{liter}')),
    ], '21 liter.')


def u_0_945(g):
    har(g, '4 elever spelar båda sporterna.')
    return enkel([
        li('Elever per sport', mt(r'\frac25\cdot30=12\ \text{(fotboll)}'), mt(r'\frac13\cdot30=10\ \text{(handboll)}')),
        li('De 4 som spelar båda är räknade två gånger', mt(r'12+10-4=18'),
           p('18 elever spelar minst en av sporterna.')),
        li('Resten spelar ingen av dem', mt(r'30-18=12')),
    ], '12 elever.')


def u_0_946(g):
    har(g, r'Beräkna \(\left(\frac12+\frac13\right)\div\left(\frac12-\frac13\right)\).')
    return enkel([
        li('Räkna varje parentes med nämnaren 6', mt(r'\frac12+\frac13=\frac36+\frac26=\frac56'),
           mt(r'\frac12-\frac13=\frac36-\frac26=\frac16')),
        li('Hur många sjättedelar ryms i fem sjättedelar?', mt(r'\frac56\div\frac16=\frac56\cdot6=5')),
    ], r'\(5\)')


def u_0_947(g):
    har(g, 'Efter ytterligare 2,5 km har löparen sprungit')
    return enkel([
        li('De 2,5 km är skillnaden mellan andelarna', mt(r'\frac58-\frac38=\frac28=\frac14')),
        li('En fjärdedel av loppet är 2,5 km', mt(r'4\cdot2{,}5=10\,\text{km}')),
    ], '10 km.')


def u_0_948(g):
    har(g, 'Hälften av en tredjedel av ett tal är 7.')
    return enkel([
        li('Hälften av en tredjedel är en sjättedel', mt(r'\frac12\cdot\frac13=\frac16')),
        li('En sjättedel av talet är 7', mt(r'6\cdot7=42')),
    ], r'\(42\)')


def u_0_949(g):
    har(g, r'Cem tar hälften av det som då är kvar.')
    return enkel([
        li('Kvar efter Ali', mt(r'1-\frac13=\frac23')),
        li('Bea tar en fjärdedel av resten, så tre fjärdedelar blir kvar', mt(r'\frac34\cdot\frac23=\frac12')),
        li('Cem tar hälften av det', mt(r'\frac12\cdot\frac12=\frac14')),
    ], r'\(\frac14\) av kakan.')


def u_0_952(g):
    har(g, r'Skriv \(\frac34\) som en summa av två olika stambråk.')
    return enkel([
        li(r'Det största stambråket måste vara större än \(\frac38\)',
           p(r'Två olika stambråk har summan \(\frac34\), så det större måste vara mer än hälften av \(\frac34\). '
             r'Det ska också vara mindre än \(\frac34\). Bara \(\frac12\) passar.')),
        li('Resten är det andra stambråket', mt(r'\frac34-\frac12=\frac34-\frac24=\frac14')),
    ], r'\(\frac34=\frac12+\frac14\). Det minsta stambråket är \(\frac14\).',
        t=g['t'].replace('stambråk , alltså', 'stambråk, alltså'))


def u_0_953(g):
    har(g, r'Till ett tal \(x\) lägger man till en tredjedel av \(x\).')
    return enkel([
        li(r'Efter första steget har man fyra tredjedelar av \(x\)', mt(r'x+\frac13x=\frac43x')),
        li('Tre fjärdedelar av resultatet blir kvar', mt(r'\frac34\cdot\frac43x=x')),
        li(r'Man kommer tillbaka till \(x\)', mt(r'x=12')),
    ], r'\(x=12\)')


def u_0_954(g):
    har(g, r'Beräkna summan')
    return enkel([
        li(r'Skriv varje term som en skillnad: \(\frac1{n(n+1)}=\frac1n-\frac1{n+1}\)',
           p('Till exempel:'), mt(r'\frac12-\frac13=\frac{3-2}{6}=\frac1{2\cdot3}')),
        li('Skriv ut summan', mt(r'\left(1-\frac12\right)+\left(\frac12-\frac13\right)+\ldots'),
           mt(r'\ldots+\left(\frac19-\frac1{10}\right)')),
        li('Alla termer utom den första och den sista tar ut varandra', mt(r'1-\frac1{10}=\frac9{10}')),
    ], r'\(\frac9{10}\)')


def u_0_1042(g):
    har(g, 'Ett tal ökas med sin fjärdedel och blir då 45.')
    return enkel([
        li('Talet plus en fjärdedel är fem fjärdedelar av talet', mt(r'x+\frac14x=\frac54x=45')),
        li('En fjärdedel är 45 delat med 5', mt(r'45\div5=9'), mt(r'x=4\cdot9=36')),
    ], r'\(36\)')


def u_0_1076(g):
    har(g, 'Ett arv delas mellan fyra syskon.')
    return enkel([
        li('Kvar efter Anna', mt(r'1-\frac13=\frac23')),
        li('Bo får en fjärdedel av resten', mt(r'\frac14\cdot\frac23=\frac16'), mt(r'\frac23-\frac16=\frac12\ \text{kvar}')),
        li('Cia får två femtedelar av resten', mt(r'\frac25\cdot\frac12=\frac15'), mt(r'\frac12-\frac15=\frac3{10}\ \text{kvar}')),
        li(r'David får \(\frac3{10}\) av arvet, alltså 54 000 kr', mt(r'54\,000\div3=18\,000'),
           mt(r'10\cdot18\,000=180\,000\,\text{kr}')),
        li('Kontroll', p('Anna 60 000 kr, Bo 30 000 kr, Cia 36 000 kr och David 54 000 kr. Summan är 180 000 kr.')),
    ], '180 000 kr.')


# --- Provvarianter -------------------------------------------------------------------------------------------------

def u_0_1103(g):
    har(g, r'a) \(\frac{2}{3}+\frac{1}{6}\)')
    return delf(g,
                ([li('Förläng två tredjedelar med 2 till sjättedelar', mt(r'\frac23=\frac46')),
                  li('Addera täljarna och behåll nämnaren 6', mt(r'\frac46+\frac16=\frac56'))], r'\(\frac56\)',
                 'Hur många sjättedelar är två tredjedelar?'),
                ([li('Täljare gånger täljare och nämnare gånger nämnare', mt(r'\frac34\cdot\frac27=\frac6{28}')),
                  li('Förkorta med 2', mt(r'\frac6{28}=\frac3{14}'))], r'\(\frac3{14}\)',
                 'Multiplicera rakt över. Går produkten att förkorta?'))


def u_0_1104(g):
    har(g, r'a) \(\frac{1}{4}+\frac{3}{8}\)')
    return delf(g,
                ([li('Förläng en fjärdedel med 2 till åttondelar', mt(r'\frac14=\frac28')),
                  li('Addera täljarna och behåll nämnaren 8', mt(r'\frac28+\frac38=\frac58'))], r'\(\frac58\)',
                 'Hur många åttondelar är en fjärdedel?'),
                ([li('Täljare gånger täljare och nämnare gånger nämnare', mt(r'\frac25\cdot\frac34=\frac6{20}')),
                  li('Förkorta med 2', mt(r'\frac6{20}=\frac3{10}'))], r'\(\frac3{10}\)',
                 'Ingen gemensam nämnare behövs. Kan 6 och 20 delas med samma tal?'))


def u_0_1105(g):
    har(g, r'a) \(\frac{5}{6}-\frac{1}{4}\)')
    return delf(g,
                ([li('Den minsta gemensamma nämnaren för 6 och 4 är 12', mt(r'\frac56=\frac{10}{12}'), mt(r'\frac14=\frac3{12}')),
                  li('Subtrahera täljarna och behåll nämnaren 12', mt(r'\frac{10}{12}-\frac3{12}=\frac7{12}'))],
                 r'\(\frac7{12}\)', 'Skriv båda bråken som tolftedelar. Hur många tolftedelar är en sjättedel?'),
                ([li('Förkorta 7 mot 14 och 3 mot 15 innan du multiplicerar',
                     mt(r'\frac37\cdot\frac{14}{15}=\frac{3\cdot14}{7\cdot15}=\frac{1\cdot2}{1\cdot5}')),
                  li('Resultatet', mt(r'\frac25'))], r'\(\frac25\)',
                 'Leta efter gemensamma faktorer i täljare och nämnare innan du multiplicerar.'))


def _malning(objekt, a, b, kvar1, malat2, kvar2, lt):
    return enkel([
        li('Kvar efter första dagen', mt(rf'1-{a}={kvar1}')),
        li('Andra dagen målas en del av det som var kvar', mt(rf'{b}\cdot{kvar1}={malat2}')),
        li('Det som fortfarande är omålat', mt(rf'{kvar1}-{malat2}={kvar2}')),
    ], rf'\({kvar2}\) av {objekt}.', lt)


def u_0_1148(g):
    har(g, r'Första dagen målas \(\frac{2}{5}\) av ett trapphus.')
    return _malning('trapphuset', r'\frac25', r'\frac13', r'\frac35', r'\frac15', r'\frac25',
                    'Hur stor del av hela trapphuset är omålad efter första dagen? Vad är en tredjedel av den delen?')


def u_0_1149(g):
    har(g, r'Första dagen målas \(\frac{1}{4}\) av ett hus.')
    return _malning('huset', r'\frac14', r'\frac23', r'\frac34', r'\frac12', r'\frac14',
                    'Två tredjedelar av vad målas andra dagen? Räkna ut den delen först.')


def u_0_1150(g):
    har(g, r'Första dagen målas \(\frac{3}{8}\) av ett hus.')
    return _malning('huset', r'\frac38', r'\frac15', r'\frac58', r'\frac18', r'\frac12',
                    'Andra dagens femtedel gäller inte hela huset. Vilken del av huset är kvar efter första dagen?')


def u_0_1249(g):
    har(g, r'Efter att 15 liter fyllts på är den fylld till \(\frac34\).')
    return enkel([
        li('Påfyllningen är skillnaden mellan fyllnadsgraderna', mt(r'\frac34-\frac38=\frac68-\frac38=\frac38')),
        li('Tre åttondelar är 15 liter, så en åttondel är 5 liter', mt(r'15\div3=5'), mt(r'8\cdot5=40\,\text{liter}')),
    ], '40 liter.')


def u_0_1252(g):
    har(g, 'Resten, 7 elever, åker buss.')
    return enkel([
        li('Den del av klassen som åker buss', mt(r'1-\frac12-\frac14=\frac44-\frac24-\frac14=\frac14')),
        li('En fjärdedel av klassen är 7 elever', mt(r'4\cdot7=28')),
    ], '28 elever.')


# --- Del 2: mängdträningen 0.1266–0.1289 och 0.1330–0.1342 ---------------------------------------------------------
# Serierna byggdes av tools/ma1-talrutin-2026-11-05.py med samma rubriker och ledtrådar i alla 72 delar. Rubrikerna med
# räkneregeln står kvar (regeln ska stå i rubriken). Mallrubrikerna byts mot rubriker med delens egna tal, och varje
# del får en ledtråd som utgår från delens tal.

NAMN = {2: 'halvor', 3: 'tredjedelar', 4: 'fjärdedelar', 5: 'femtedelar', 6: 'sjättedelar', 7: 'sjundedelar',
        8: 'åttondelar', 9: 'niondelar', 10: 'tiondelar', 11: 'elftedelar', 12: 'tolftedelar', 15: 'femtondelar'}
TAL = r'\\frac\{(\d+)\}\{(\d+)\}|\d+'


def _tal(x):
    m = re.fullmatch(r'\\frac\{(\d+)\}\{(\d+)\}', x)
    return (int(m[1]), int(m[2])) if m else (int(x), 1)


def _tex(x):
    return rf'\frac{{{x[0]}}}{{{x[1]}}}' if x[1] != 1 else str(x[0])


def _mangd_del(d):
    """Nya rubriker och ledtråd för en del i talrutinen, räknade ur delens egen fråga."""
    m = re.fullmatch(rf'<p>Beräkna \\\(({TAL})(\+|-|\\cdot|\\div)({TAL})\\\)\.</p>', d['t'])
    assert m, d['t']
    A, op, Bt = _tal(m[1]), m[4], _tal(m[5])
    s, byt = d['s'], []
    if 'Skriv bråken med gemensam nämnare' in s:
        n = math.lcm(A[1], Bt[1])
        heltal = [x for x in (A, Bt) if x[1] == 1]
        om = [x for x in (A, Bt) if x[1] != n]
        if heltal:
            ny = f'Skriv heltalet {heltal[0][0]} som {NAMN[n]}'
        elif len(om) == 1:
            ny = rf'Förläng \({_tex(om[0])}\) med {n // om[0][1]} till {NAMN[n]}'
        else:
            ny = f'Den minsta gemensamma nämnaren för {A[1]} och {Bt[1]} är {n}'
        byt.append(rub('Skriv bråken med gemensam nämnare', ny))
    f = re.search(r'<p>Dividera både täljaren och nämnaren med (\d+)\.</p>', s)
    if f:
        t1, t2 = re.search(rf'\\frac\{{(\d+)\\div{f[1]}\}}\{{(\d+)\\div{f[1]}\}}', s).groups()
        byt += [rub('Förkorta täljare och nämnare', f'Förkorta med {f[1]}'),
                (f[0], f'<p>Både {t1} och {t2} är delbara med {f[1]}.</p>')]
    if 'Skriv heltalet som ett bråk' in s:
        k = A[0] if A[1] == 1 else Bt[0]
        byt.append(rub('Skriv heltalet som ett bråk', f'Skriv heltalet {k} med nämnaren 1'))
    a, b = _tex(A), _tex(Bt)
    if op in '+-' and A[1] == Bt[1]:
        lt = (rf'Både \({a}\) och \({b}\) räknar {NAMN[A[1]]}. Hur många {NAMN[A[1]]} blir det '
              + ('tillsammans?' if op == '+' else f'kvar när du tar bort {Bt[0]}?'))
    elif op in '+-':
        n = math.lcm(A[1], Bt[1])
        heltal = [x for x in (A, Bt) if x[1] == 1]
        om = [x for x in (A, Bt) if x[1] != n]
        if heltal:
            lt = f'Hur många {NAMN[n]} är heltalet {heltal[0][0]}? Skriv om det och räkna sedan med täljarna.'
        elif len(om) == 1:
            lt = rf'Hur många {NAMN[n]} är \({_tex(om[0])}\)? Räkna sedan ut \({a}{op}{b}\) med {NAMN[n]}.'
        else:
            lt = (f'Vilket är det minsta tal som både {A[1]} och {Bt[1]} går jämnt upp i? '
                  rf'Räkna ut \({a}{op}{b}\) med den nämnaren.')
    elif op == r'\cdot' and 1 in (A[1], Bt[1]):
        k, br = (A, Bt) if A[1] == 1 else (Bt, A)
        lt = rf'Skriv {k[0]} som \(\frac{{{k[0]}}}{{1}}\). Bara täljaren {br[0]} multipliceras med {k[0]}. Går svaret att förkorta?'
    elif op == r'\cdot':
        lt = f'Multiplicera täljarna {A[0]} och {Bt[0]} och nämnarna {A[1]} och {Bt[1]}. Går svaret att förkorta?'
    elif Bt[1] == 1:
        lt = rf'Att dela \({a}\) med {Bt[0]} är detsamma som att multiplicera med \(\frac1{{{Bt[0]}}}\). Vad blir nämnaren då?'
    elif A[1] == 1:
        lt = rf'Vänd på \({b}\) och multiplicera {A[0]} med det bråket i stället.'
    else:
        lt = rf'Vänd på \({b}\) och multiplicera \({a}\) med det inverterade bråket. Går svaret att förkorta?'
    return byt, lt


def _mangd(g):
    assert g['t'].startswith('<p>Beräkna.</p><div class="deluppgifter">'), g['id']
    byten, lt = {}, {}
    for d in g['spelDelar']:
        b, l = _mangd_del(d)
        if b:
            byten[d['etikett']] = b
        lt[d['etikett']] = l
    if byten:
        return sla_ihop(ers(g, **byten), lt_delar(g, **lt))
    # Inga rubriker att byta: delfacit och huvudfacit står kvar.
    return lt_delar(g, **lt)


for _n in range(1266, 1290):
    globals()[f'u_0_{_n}'] = _mangd


def _lt(**lt):
    return lambda g: lt_delar(g, **lt)


u_0_1330 = _lt(a='Femtedelarna är lika stora. Hur många femtedelar blir en och två femtedelar?',
               c=r'Skriv både \(\frac23\) och \(\frac34\) som tolftedelar innan du adderar.')
u_0_1331 = _lt(a='Hur många niondelar är kvar när fyra niondelar tas bort från sju? Går svaret att förkorta?')
u_0_1333 = _lt(a='Tre tiondelar och en tiondel: hur många tiondelar blir det? Förkorta sedan.',
               c=r'Skriv \(\frac16\) och \(\frac34\) som tolftedelar. Blir skillnaden positiv eller negativ?')
u_0_1335 = _lt(c=r'Börja på \(-\frac23\) och lägg till \(\frac14\). Skriv båda som tolftedelar.',
               d=r'Båda termerna drar nedåt. Skriv \(\frac56\) och \(\frac14\) som tolftedelar och lägg ihop.')
u_0_1337 = _lt(a=r'Multiplicera 2 med 4 och 3 med 5. Går \(\frac{8}{15}\) att förkorta?',
               b='Täljarna blir 3 · 2 och nämnarna 4 · 9. Vilket tal delar både 6 och 36?',
               c=r'Skriv 6 som \(\frac61\). Bara täljaren 5 multipliceras med 6. Förkorta sedan.',
               d='Bestäm tecknet först. Förkorta 5 mot 10 och 9 mot 6 innan du multiplicerar.')
u_0_1340 = _lt(a='Sjuan i täljaren och sjuan i nämnaren tar ut varandra. Vad blir kvar av 4 och 8?')
u_0_1341 = _lt(a=r'Skriv 4 som \(\frac41\). Bara täljaren 3 multipliceras med 4. Förkorta sedan.')


def u_0_1342(g):
    har(g, r'Beräkna \(\frac{9}{10}\cdot \frac{5}{6}\).')
    return dict(ledtrad=p('Förkorta 9 mot 6 och 5 mot 10 innan du multiplicerar. Vad blir kvar?'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
