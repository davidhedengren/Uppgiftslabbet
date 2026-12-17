r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `tal_rakneordning` (I vilken ordning ska vi räkna, 108 uppgifter).
Första området i kapitel 0.

Området var redan i gott skick: rubriker, egna ledtrådar och kommenterade flerval i nästan alla kort. Det här ändras:

- Nio resonemangsfacit saknade rubriker och hade löpande rader (”Ett fungerande uttryck är …”, ”Distributiva lagen
  ger …”): 0.274, 0.275, 0.277, 0.285, 0.286, 0.288, 0.289, 0.291 och 0.861. 0.274 slutade med en rad till läraren
  (”Det är parentesplaceringen … som ska bedömas”), som är borttagen.
- 0.1323 och 0.1326 a räknade additionen innan alla multiplikationer och divisioner var klara (9 + 4 före 3 · 2). Svaret
  blev rätt, men ordningen stred mot regeln som kortet tränar. I 0.1321 c, 0.1324, 0.1327 och 0.1328 a stod samma
  rubrik två gånger (”Parentesen först”, ”Multiplikation före subtraktion”).
- 0.711–0.716 hade samma ledtråd (hela prioriteringslistan). Nu har varje kort en egen. 0.711–0.713 var samma uttryck
  som 0.1318 a–c och har nya tal: 6 + 4 · 7, (6 + 4) · 7 och 30 − 18/6.
- Delkorten i 0.1079–0.1081 hade samma ledtråd i alla fyra delar. Nu pekar varje ledtråd på det som delen prövar.
- Flerval och facit som skrev ”Eleven” fast eleven har ett namn: 0.256 (Tove), 0.269 (Nadia) och 0.851 (Moa).
- Låsta värden behålls: alternativen i 0.256, 0.264, 0.267 och 0.280, värdena i 0.265, 0.266 och 0.282 och
  verktygsflaggorna i 0.285, 0.855 och 0.1064.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-tal-rakneordning-2026-12-17.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit, delad  # noqa: E402
from fas5_hjalp import har, enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'tal_rakneordning'


def delar_facit(*delar):
    """(steg, svar) per del: nytt huvudfacit och nya delfacit, texter och ledtrådar orörda."""
    return dict(s=delad([facit(st, sv) for st, sv in delar]), delar=[dict(s=facit(st, sv)) for st, sv in delar])


def ledtradar(*lt):
    return dict(delar=[dict(ledtrad=p(x)) for x in lt])


# --- Resonemang ----------------------------------------------------------------------------------------------------

def u_0_274(g):
    har(g, 'Sätt in ett enda par parenteser i 18 − 6 ÷ 3 + 1 så att värdet blir 5.')
    steg = [li('Parentes runt 18 − 6 gör att subtraktionen görs först', mt(r'(18-6)\div3+1=12\div3+1')),
            li('Dividera och lägg till 1', mt(r'12\div3+1=4+1=5'))]
    return enkel(steg, r'\((18-6)\div3+1=5\)')


def u_0_275(g):
    har(g, 'Kevin säger att a + b · c alltid är lika med (a + b) · c.')
    steg = [li('Ett motexempel: a = 2, b = 3 och c = 4', mt(r'2+3\cdot4=2+12=14'), mt(r'(2+3)\cdot4=5\cdot4=20')),
            li('Distributiva lagen: (a + b)c = ac + bc', mt(r'(a+b)\cdot c=ac+bc')),
            li('Sätt uttrycken lika', mt(r'a+bc=ac+bc'), mt(r'a=ac'), mt(r'a(c-1)=0')),
            li('En produkt är 0 när en faktor är 0', p('Uttrycken är lika precis när a = 0 eller c = 1. Termen bc '
                                                       'finns på båda sidor, så b påverkar inte villkoret.'))]
    return enkel(steg, 'Till exempel 2 + 3 · 4 = 14 men (2 + 3) · 4 = 20. Uttrycken är lika för alla b precis när '
                       'a = 0 eller c = 1.')


def u_0_277(g):
    har(g, 'Kan du sätta in ett enda par parenteser i 2 + 3 · 4 så att värdet blir 18?')
    steg = [li('Värdet utan parentes', mt(r'2+3\cdot4=2+12=14')),
            li('Parentes runt 2 + 3 ändrar räkneordningen', mt(r'(2+3)\cdot4=5\cdot4=20')),
            li('Andra placeringar ändrar inget', p('En parentes runt 3 · 4, runt hela uttrycket eller runt ett enskilt '
                                                   'tal ger fortfarande 14.'))]
    return enkel(steg, 'Nej. De enda möjliga värdena är 14 och 20, så 18 går inte att få.')


def u_0_285(g):
    har(g, 'Visa två olika sätt att beräkna 25 · 16 utan miniräknare.')
    steg = [li('Skriv 16 = 4 · 4 och gruppera om faktorerna', mt(r'25\cdot16=25\cdot(4\cdot4)'),
               mt(r'=(25\cdot4)\cdot4=100\cdot4=400'),
               p('Faktorer får byta grupp utan att produkten ändras.')),
            li('Skriv 16 = 10 + 6 och multiplicera in 25', mt(r'25\cdot(10+6)=25\cdot10+25\cdot6'),
               mt(r'=250+150=400'),
               p('Enligt distributiva lagen multipliceras 25 med båda termerna, så värdet ändras inte.'))]
    return enkel(steg, '400. Andra korrekta sätt går också bra.')


def u_0_286(g):
    har(g, r'För vilka reella tal x är \(2(x+3)\) lika med \(2x+3\)?')
    steg = [li('Distributiva lagen: 2 multipliceras med båda termerna', mt(r'2(x+3)=2x+6')),
            li('Jämför med 2x + 3', mt(r'2x+6=2x+3'), mt(r'6=3'),
               p('Det stämmer aldrig. Det första uttrycket är alltid 3 större än det andra.'))]
    return enkel(steg, 'För inget reellt tal x.')


def u_0_288(g):
    har(g, 'Någon har skrivit 24 ÷ 3 · 2.')
    steg = [li('Första tolkningen: dividera med 3 och multiplicera med 2', mt(r'\frac{24}{3}\cdot2=8\cdot2=16')),
            li('Andra tolkningen: dividera med produkten 3 · 2', mt(r'\frac{24}{3\cdot2}=\frac{24}{6}=4')),
            li('Division och multiplikation räknas från vänster', p('Därför betyder 24 ÷ 3 · 2 den första tolkningen. '
                                                                    'Bråkstrecket visar tydligt vad som ingår i '
                                                                    'nämnaren.'))]
    return enkel(steg, r'\(\frac{24}{3}\cdot2=16\) och \(\frac{24}{3\cdot2}=4\). Den första tolkningen gäller.')


def u_0_289(g):
    har(g, 'Saga räknar 8 − 3 + 2 som 8 − (3 + 2).')
    steg = [li('Sagas parentes ändrar uttrycket', mt(r'8-3+2=5+2=7'), mt(r'8-(3+2)=8-5=3'),
               p('Parentesen gör att även 2 subtraheras, fast 2 ska adderas.')),
            li('Skriv som en summa av tre tal', mt(r'8-3+2=8+(-3)+2')),
            li('Termerna får byta plats med sina tecken', mt(r'8+2+(-3)=10-3=7'))]
    return enkel(steg, 'Värdet ändras eftersom 2 subtraheras i stället för att adderas. 8 + 2 + (−3) = 7.')


def u_0_291(g):
    har(g, r'För vilka positiva tal c är \(12\div c\cdot c\) lika med \(12\div(c\cdot c)\)?')
    steg = [li('Det första uttrycket räknas från vänster', mt(r'12\div c\cdot c=\frac{12}{c}\cdot c=12')),
            li('I det andra är hela produkten divisor', mt(r'12\div(c\cdot c)=\frac{12}{c^2}')),
            li('Sätt uttrycken lika', mt(r'12=\frac{12}{c^2}'), mt(r'c^2=1')),
            li('c ska vara positivt', p('Bara c = 1 fungerar. Om c bara hade behövt vara skilt från 0 hade även '
                                        'c = −1 fungerat.'))]
    return enkel(steg, 'Bara för c = 1.')


def u_0_861(g):
    har(g, 'Använd talen 1, 3, 4 och 6 exakt en gång vardera.')
    steg = [li('6 delat med en fjärdedel blir 24', mt(r'6\div\frac{1}{4}=6\cdot4=24')),
            li('Gör en fjärdedel av talen 1, 3 och 4', mt(r'1-\frac{3}{4}=\frac{1}{4}')),
            li('Hela uttrycket', mt(r'6\div(1-3\div4)=6\div\frac{1}{4}=24'))]
    return enkel(steg, r'Till exempel \(6\div(1-3\div4)=24\).')


# --- Räkneordning i facit ------------------------------------------------------------------------------------------

def u_0_1323(g):
    har(g, r'Beräkna \(9+16\div 4-3\cdot 2\).')
    steg = [li('Först 16 ÷ 4 och 3 · 2', mt(r'16\div4=4'), mt(r'3\cdot2=6')),
            li('Sedan från vänster: 9 + 4 − 6', mt(r'9+4-6=13-6=7'))]
    return enkel(steg, '7')


def u_0_1326(g):
    har(g, r'a) \(8+4\cdot 3-6\div 2\)')
    a = [li('Först 4 · 3 och 6 ÷ 2', mt(r'4\cdot3=12'), mt(r'6\div2=3')),
         li('Sedan från vänster: 8 + 12 − 3', mt(r'8+12-3=20-3=17'))]
    b = [li('Den vänstra parentesen: 8 + 4', mt(r'8+4=12')),
         li('I den högra parentesen görs 6 ÷ 2 först', mt(r'3-6\div2=3-3=0')),
         li('Multiplicera: 12 · 0', mt(r'12\cdot0=0'))]
    return delar_facit((a, '17'), (b, '0'))


def u_0_1324(g):
    har(g, r'a) \(5\cdot (12-7)+3\)')
    a = [li('Parentesen först: 12 − 7', mt(r'12-7=5')), li('Multiplikation före addition: 5 · 5 + 3', mt(r'5\cdot5+3=25+3=28'))]
    b = [li('Båda parenteserna: 15 + 9 och 10 − 4', mt(r'15+9=24'), mt(r'10-4=6')), li('Dividera: 24 ÷ 6', mt(r'24\div6=4'))]
    c = [li('I parentesen görs 4 · 5 först', mt(r'3+4\cdot5=3+20=23')),
         li('Multiplicera med 2', mt(r'2\cdot23=46'))]
    d = [li('Båda parenteserna: 2 + 3 och 6 − 1', mt(r'2+3=5'), mt(r'6-1=5')),
         li('Potensen 5² och produkten 4 · 5 före subtraktionen', mt(r'5^2=25'), mt(r'4\cdot5=20')),
         li('Subtrahera: 25 − 20', mt(r'25-20=5'))]
    return delar_facit((a, '28'), (b, '4'), (c, '46'), (d, '5'))


def u_0_1321(g):
    har(g, r'a) \(2^3+4\)')
    a = [li('Potensen först: 2³', mt(r'2^3=2\cdot2\cdot2=8')), li('Addera 4', mt(r'8+4=12'))]
    b = [li('Potensen 2² gäller bara tvåan', mt(r'2^2=2\cdot2=4')), li('Multiplicera med 3', mt(r'3\cdot4=12'))]
    c = [li('Parentesen först: 5 − 2', mt(r'5-2=3')), li('Sedan potensen 3²', mt(r'3^2=9')),
         li('Multiplicera med 4', mt(r'9\cdot4=36'))]
    return delar_facit((a, '12'), (b, '12'), (c, '36'))


def u_0_1327(g):
    har(g, r'Beräkna \(7\cdot 8-6\cdot 9\).')
    steg = [li('Båda produkterna först: 7 · 8 och 6 · 9', mt(r'7\cdot8=56'), mt(r'6\cdot9=54')),
            li('Subtrahera: 56 − 54', mt(r'56-54=2'))]
    return enkel(steg, '2')


def u_0_1328(g):
    har(g, r'a) \(4\cdot 10-3\cdot 2\)')
    a = [li('Båda produkterna först: 4 · 10 och 3 · 2', mt(r'4\cdot10=40'), mt(r'3\cdot2=6')),
         li('Subtrahera: 40 − 6', mt(r'40-6=34'))]
    b = [li('I parentesen görs 3 · 2 först', mt(r'10-3\cdot2=10-6=4')),
         li('Multiplicera med 4', mt(r'4\cdot4=16'))]
    c = [li('I parentesen görs 4 · 10 först', mt(r'4\cdot10-3=40-3=37')),
         li('Multiplicera med 2', mt(r'37\cdot2=74'))]
    return delar_facit((a, '34'), (b, '16'), (c, '74'))


# --- Ledtrådar och dubbletter --------------------------------------------------------------------------------------

def u_0_711(g):
    har(g, r'Beräkna \(4+3\cdot5\).')
    steg = [li('Multiplikation görs före addition', mt(r'4\cdot7=28')), li('Addera 6', mt(r'6+28=34'))]
    return enkel(steg, '34', 'Ska 6 + 4 räknas först, eller produkten 4 · 7?', t=r'Beräkna \(6+4\cdot7\).',
                 rättSvar=34)


def u_0_712(g):
    har(g, r'Beräkna \((4+3)\cdot5\).')
    steg = [li('Parentesen räknas först', mt(r'6+4=10')), li('Multiplicera med 7', mt(r'10\cdot7=70'))]
    return enkel(steg, '70', 'Vad visar parentesen att du ska räkna först?', t=r'Beräkna \((6+4)\cdot7\).',
                 rättSvar=70)


def u_0_713(g):
    har(g, r'Beräkna \(20-12/4\).')
    steg = [li('Division görs före subtraktion', mt(r'18/6=3')), li('Dra bort kvoten från 30', mt(r'30-3=27'))]
    return enkel(steg, '27', 'Är det 18 eller kvoten 18/6 som ska dras bort från 30?', t=r'Beräkna \(30-18/6\).',
                 rättSvar=27)


def u_0_714(g):
    har(g, r'Beräkna \(2\cdot3^2\).')
    return dict(ledtrad=p('Gäller exponenten 2 bara trean eller hela produkten 2 · 3?'))


def u_0_715(g):
    har(g, r'Beräkna \((2\cdot3)^2\).')
    return dict(ledtrad=p('Parentesen visar vad som ska kvadreras.'))


def u_0_716(g):
    har(g, r'Beräkna \(18-2\cdot(7-3)\).')
    return dict(ledtrad=p('Räkna parentesen först. Ska 18 − 2 räknas före multiplikationen?'))


def _rakna_lt(g):
    return ledtradar('Vilken del ska räknas först, subtraktionen eller produkten?',
                     'Vilket tecken får produkten av två negativa tal?',
                     'Räkna produkten först. Gör sedan subtraktion och addition från vänster.',
                     'Vilket tecken får kvoten av två negativa tal?')


def u_0_1079(g):
    har(g, r'a) \(16-3\cdot4\)')
    return _rakna_lt(g)


def u_0_1080(g):
    har(g, r'a) \(18-2\cdot6\)')
    return _rakna_lt(g)


def u_0_1081(g):
    har(g, r'a) \(24-4\cdot5\)')
    return _rakna_lt(g)


# --- Namn i stället för ”Eleven” -----------------------------------------------------------------------------------

def u_0_256(g):
    har(g, 'Tove skriver (14 − 6) · 3 + 2 = 8 · 5 = 40.')
    alts = [dict(a, txt=a['txt'].replace('Eleven räknar', 'Tove räknar')) for a in g['alternativ']]
    steg = [li('Efter parentesen återstår 8 · 3 + 2', mt(r'14-6=8')),
            li('Multiplikationen ska göras före additionen', mt(r'8\cdot3+2=24+2=26')),
            li('Toves första fel', p('Tove räknar 3 + 2 = 5 före multiplikationen och får därför 8 · 5 = 40.'))]
    return enkel(steg, 'Tove räknar 3 + 2 först, trots att multiplikationen måste beräknas före additionen.',
                 alternativ=alts)


def u_0_269(g):
    har(g, r'Nadia räknar \(12-4\cdot2=(12-4)\cdot2=16\).')
    alts = [dict(a, txt=a['txt'].replace('Eleven gör', 'Nadia gör')) for a in g['alternativ']]
    steg = [li('Den riktiga räkneordningen', mt(r'12-4\cdot2=12-8=4')),
            li('Nadias parentes ändrar uttrycket', mt(r'(12-4)\cdot2=8\cdot2=16'),
               p('Nadia räknar subtraktionen först, men det finns ingen parentes i uppgiften som säger det.'))]
    return enkel(steg, 'Nadia gör subtraktionen före multiplikationen utan stöd av en parentes.', alternativ=alts)


def u_0_851(g):
    har(g, 'Moa räknar så här:')
    steg = [li('Division och multiplikation har samma prioritet', p('De räknas från vänster. Moa multiplicerade '
                                                                    'först, och det är fel.')),
            li('Räkna från vänster', mt(r'36\div4\cdot3=9\cdot3=27'))]
    return enkel(steg, '27')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
