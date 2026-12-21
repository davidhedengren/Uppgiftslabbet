r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `ekv_flera_variabeltermer` (2026-12-21).

Ändringar:
- Facit som var punktlistor utan rubriker eller bara löpande text (1.181, 1.182, 1.204, 1.218, 1.219, 1.476, 1.997,
  1.1016, 1.1031, 1.1059, 1.1063, 1.1082, 1.1083, 1.1301, 1.1303, 1.1306–1.1308, 1.1311 och 1.1317) får steglistor.
  Raden ”Kontrollera ditt resonemang: …” i resonemangsuppgifterna är borttagen; fallen står i egna steg i stället.
- Mallrubrikerna ”Samla variabeltermerna för sig och konstanterna för sig” (20 facit), ”Gör samma sak i båda leden”,
  ”Multiplicera in faktorn i varje term i parentesen” och ”Kontrollera genom att sätta in lösningen” säger nu vad som
  görs, till exempel ”Subtrahera \(4x\) och addera 5”. Rader med `\quad\Rightarrow\quad` och `\qquad` delas.
- Delade ledtrådar (1.1059/1.1063, 1.1300/1.1320 och 1.1631–1.1637 med delkort) byts mot egna.
- ”Han vill” i 1.1304 blir en omskrivning med Kalle.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-ekv-flera-variabeltermer-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, lt_delar, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'ekv_flera_variabeltermer'
RAD = r'\]</div><div class="facit-matte">\['
SAMLA = 'Samla variabeltermerna för sig och konstanterna för sig'
SAMMA = 'Gör samma sak i båda leden'
MULT = 'Multiplicera in faktorn i varje term i parentesen'
KONTR = 'Kontrollera genom att sätta in lösningen'
PIL = r'\quad\Rightarrow\quad'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        x = re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' ')
        return re.sub(r'\s+', ' ', x.replace('&lt;', '<').replace('&gt;', '>'))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def _byt(g, *byten, ledtrad=None):
    """Mallrubriker byts och pilraderna delas."""
    d = dict(s=ers(g, _=list(byten))['s'].replace(PIL, RAD))
    if ledtrad is not None:
        d['ledtrad'] = p(ledtrad)
    return d


def _samla(g, ny, ledtrad=None):
    return _byt(g, rub(SAMLA, ny), ledtrad=ledtrad)


def kontroll(x, *rader):
    return li(rf'Kontroll: sätt in \({x}\)', *[mt(r) for r in rader])


# Lösa ekvationer med x i båda leden.

def u_1_181(g):
    har(g, r'Lös ekvationen \(12-2x=x+3\).')
    return enkel([
        li(r'Addera \(2x\) till båda leden, så blir x-termen positiv', mt(r'12=3x+3')),
        li('Subtrahera 3 och dela med 3', mt(r'9=3x'), mt(r'x=3')),
        kontroll('x=3', r'\text{VL}=12-6=6', r'\text{HL}=3+3=6'),
    ], r'\(x=3\)')


def u_1_207(g):
    har(g, r'Lös ekvationen \(7x-4=3x+20\).')
    return _byt(g, rub(SAMLA, r'Subtrahera \(3x\) och addera 4'), rub(KONTR, 'Kontroll: båda leden blir 38'))


def u_1_1059(g):
    har(g, r'Lös ekvationen \(5x+3=2x+18\).')
    return enkel([
        li(r'Subtrahera \(2x\) från båda leden', mt(r'3x+3=18')),
        li('Subtrahera 3 och dela med 3', mt(r'3x=15'), mt(r'x=5')),
        kontroll('x=5', r'\text{VL}=25+3=28', r'\text{HL}=10+18=28'),
    ], r'\(x=5\)', ledtrad='Ta bort 2x från båda leden. Hur många x blir kvar i vänsterledet?')


def u_1_1063(g):
    har(g, r'Lös ekvationen \(3x+4=x-6\).')
    return enkel([
        li(r'Subtrahera \(x\) från båda leden', mt(r'2x+4=-6')),
        li('Subtrahera 4 och dela med 2', mt(r'2x=-10'), mt(r'x=-5')),
        kontroll('x=-5', r'\text{VL}=-15+4=-11', r'\text{HL}=-5-6=-11'),
    ], r'\(x=-5\)', ledtrad='Ta bort x från båda leden först. Vad står kvar i högerledet?')


def u_1_1076(g):
    har(g, r'Lös ekvationen \(7x-5=4x+13\).')
    return _samla(g, r'Subtrahera \(4x\) och addera 5')


def u_1_1077(g):
    har(g, r'Lös ekvationen \(2{,}5x+4=x+10\).')
    return _samla(g, r'Subtrahera \(x\) och 4 från båda leden')


def u_1_1078(g):
    har(g, r'Lös ekvationen \(9-2x=3x-11\).')
    return _samla(g, r'Addera \(2x\) och 11 till båda leden')


def u_1_1079(g):
    har(g, r'Lös ekvationen \(-3x+8=x-4\).')
    return _samla(g, r'Addera \(3x\) och 4 till båda leden')


def u_1_1080(g):
    har(g, r'Lös ekvationen \(6x+7=2x+1\).')
    return _samla(g, r'Subtrahera \(2x\) och 7 från båda leden')


def u_1_1081(g):
    har(g, r'Lös ekvationen \(0{,}4x-1{,}2=0{,}1x+0{,}6\).')
    return _samla(g, r'Subtrahera \(0{,}1x\) och addera \(1{,}2\)')


def u_1_1083(g):
    har(g, 'Vilket första steg är korrekt?')
    return enkel([
        li(r'Subtrahera \(4x\) från båda leden', mt(r'6x-4x+2=4x-4x+10'), mt(r'2x+2=10')),
        li('Varför de andra alternativen är fel',
           p(r'\(10x+2=10\) lägger till \(4x\) i stället för att ta bort det. \(6x=4x+12\) adderar 2 i högerledet i '
             r'stället för att subtrahera. \(2x=12\) tar två steg på en gång och räknar fel: \(10-2=8\).')),
    ], r'\(2x+2=10\)')


def u_1_1300(g):
    har(g, r'Lös ekvationen \(5x=2x+12\).')
    return _samla(g, r'Subtrahera \(2x\) från båda leden')


def u_1_1301(g):
    har(g, 'Vågen är i balans. Alla lådor väger lika mycket, x kg.')
    return enkel([
        li('Skriv vad varje sida av vågen väger', mt(r'4x+3=2x+11')),
        li('Ta bort två lådor från varje sida', mt(r'2x+3=11')),
        li('Ta bort 3 kg från varje sida', mt(r'2x=8')),
        li('Två lådor väger 8 kg, så en låda väger hälften', mt(r'x=4')),
    ], 'En låda väger 4 kg.')


def u_1_1302(g):
    har(g, r'Lös ekvationen \(8x-6=5x\).')
    return _samla(g, r'Subtrahera \(5x\) och addera 6')


def u_1_1303(g):
    har(g, r'Är \(x=3\) en lösning till ekvationen \(4x-2=2x+4\)?')
    return enkel([
        li(r'Sätt in \(x=3\) i båda leden', mt(r'\text{VL}=4\cdot3-2=10'), mt(r'\text{HL}=2\cdot3+4=10')),
        li('Leden är lika', p(r'Båda leden blir 10, så \(x=3\) är en lösning.')),
    ], 'Ja, båda leden blir 10.')


def u_1_1304(g):
    har(g, r'Kalle ska lösa \(7x+2=3x+18\). Han vill först samla alla x-termer i vänsterledet.')
    o = '. Han vill först samla alla x-termer i vänsterledet.'
    assert g['t'].count(o) == 1, g['id']
    return dict(t=g['t'].replace(o, ' och börjar med att samla alla x-termer i vänsterledet.'),
                s=g['s'].replace(PIL, RAD))


def u_1_1305(g):
    har(g, 'Alla påsar innehåller lika många kulor.')
    return _samla(g, 'Ta bort en påse och 5 kulor från varje sida och dela med 2')


def u_1_1306(g):
    har(g, r'Vilket värde på x löser ekvationen \(2x+5=4x-1\)?')
    return enkel([
        li('Leta efter kolumnen där uttrycken har samma värde', p(r'För \(x=3\) är båda uttrycken 11.')),
        kontroll('x=3', r'2\cdot3+5=11', r'4\cdot3-1=11'),
    ], r'\(x=3\)')


def u_1_1307(g):
    har(g, r'Använd figuren för att lösa ekvationen \(2x+1=-x+7\).')
    return enkel([
        li('Lösningen är x-koordinaten där linjerna skär varandra', p(r'Linjerna skär varandra i \((2,\ 5)\).')),
        kontroll('x=2', r'2\cdot2+1=5', r'-2+7=5'),
    ], r'\(x=2\)')


def u_1_1308(g):
    har(g, r'Hur många lösningar har ekvationen \(6x+1=6x+4\)?')
    return enkel([
        li(r'Subtrahera \(6x\) från båda leden', mt(r'1=4')),
        li('1 = 4 är aldrig sant', p('Inget x gör likheten sann, så ekvationen saknar lösning.')),
    ], 'Ingen lösning.')


def u_1_1309(g):
    har(g, r'Hur många lösningar har ekvationen \(3x+6=3(x+2)\)?')
    return _byt(g, rub(MULT, 'Multiplicera in 3 i parentesen'))


def u_1_1310(g):
    har(g, r'Lös ekvationen \(10-x=x+2\).')
    return _samla(g, r'Addera \(x\) och subtrahera 2')


def u_1_1311(g):
    har(g, r'För vilket värde på x har uttrycken \(2x+9\) och \(5x+15\) samma värde?')
    return enkel([
        li('Uttrycken har samma värde när de är lika', mt(r'2x+9=5x+15')),
        li(r'Subtrahera \(2x\) och 15 från båda leden', mt(r'-6=3x')),
        li('Dela båda leden med 3', mt(r'x=-2')),
        li('Kontroll: båda uttrycken blir 5', mt(r'2\cdot(-2)+9=5'), mt(r'5\cdot(-2)+15=5')),
    ], r'\(x=-2\)')


def u_1_1312(g):
    har(g, 'Med abonnemang A kostar varje minut 3 kr.')
    return _samla(g, r'Subtrahera \(x\) från båda leden')


def u_1_1313(g):
    har(g, 'Ljus A är 20 cm långt')
    return _samla(g, r'Addera \(2x\) och subtrahera 14')


def u_1_1314(g):
    har(g, r'Lös ekvationen \(1{,}5x+2=0{,}5x+6\).')
    return _samla(g, r'Subtrahera \(0{,}5x\) och 2 från båda leden')


def u_1_1315(g):
    har(g, r'Bestäm talet c så att \(x=2\) är en lösning till \(3x+c=x+10\).')
    return _byt(g, rub(SAMMA, 'Räkna ihop högerledet och subtrahera 6'))


def u_1_1317(g):
    har(g, r'Mira löser \(6x+4=2x+16\) så här')
    return enkel([
        li(r'Steg 1 är fel: \(2x\) har adderats i stället för subtraherats',
           p(r'Mira skrev \(6x+2x=8x\). Rätt är att subtrahera \(2x\) från båda leden.'), mt(r'6x-2x+4=16')),
        li(r'Med rätt första steg blir lösningen \(x=3\)', mt(r'4x+4=16'), mt(r'4x=12'), mt(r'x=3')),
    ], r'Steg 1. Rätt lösning är \(x=3\).')


def u_1_1318(g):
    har(g, 'Tank A innehåller 200 liter')
    return _samla(g, r'Subtrahera \(10x\) och 200 från båda leden')


def u_1_1319(g):
    har(g, 'Noah har 120 kr i spargrisen')
    return _samla(g, r'Subtrahera \(15x\) och 30 från båda leden')


def u_1_1320(g):
    har(g, 'Figurerna har samma omkrets')
    return _samla(g, r'Subtrahera \(2x\) från båda leden',
                  ledtrad='Ta bort lika många x från båda leden, så att x bara finns i vänsterledet.')


def u_1_1321(g):
    har(g, r'Lös ekvationen \(x+11=4x+2\).')
    return _samla(g, r'Subtrahera \(x\) och 2 från båda leden')


def u_1_1322(g):
    har(g, r'Vilket av talen 1, 2, 3 och 4 är lösningen till \(9x-7=5x+5\)?')
    return _byt(g, rub(SAMLA, r'Subtrahera \(5x\) och addera 7'), rub('Kontroll', 'Kontroll: båda leden blir 20'))


def u_1_1323(g):
    har(g, r'Lös ekvationen \(7x-9=4x-3\).')
    return _samla(g, r'Subtrahera \(4x\) och addera 9')


# Ställa upp och tolka.

def u_1_1082(g):
    har(g, 'Elin har 340 kr och sparar 45 kr varje vecka.')
    return enkel([
        li('Pengarna efter x veckor', p(r'Elin har \(340+45x\) kr och Theo \(520-15x\) kr.')),
        li('De har lika mycket', mt(r'340+45x=520-15x')),
        li(r'Addera \(15x\) och subtrahera 340', mt(r'60x=180'), mt(r'x=3')),
        li('Kontroll: båda har 475 kr', mt(r'340+45\cdot3=475'), mt(r'520-15\cdot3=475')),
    ], 'Efter 3 veckor.')


# Parametrar och antal lösningar.

def u_1_182(g):
    har(g, r'Undersök ekvationen \(a(x-2)=3x-6.\)')
    return enkel([
        li('Multiplicera in a', mt(r'ax-2a=3x-6')),
        li(r'Samla x-termerna i vänsterledet och talen i högerledet', mt(r'ax-3x=2a-6'), mt(r'(a-3)x=2(a-3)')),
        li(r'Om \(a\ne3\): dela båda leden med \(a-3\)', mt(r'x=2'), p('Ekvationen har exakt en lösning.')),
        li(r'Om \(a=3\): båda leden blir 0', p(r'Ekvationen blir \(0=0\), som stämmer för alla x. Då är alla tal '
                                               'lösningar.')),
        li('Inget a ger ingen lösning', p(r'\(x=2\) gör båda leden till 0, vilket a som än väljs.')),
    ], r'Om \(a\ne3\) är \(x=2\) den enda lösningen. Om \(a=3\) är alla x lösningar. Ekvationen har alltid minst en '
       'lösning.')


def u_1_204(g):
    har(g, r'Ekvationen \(a(x-2)=3x+6\) ska ha lösningen \(x=5\).')
    return enkel([
        li(r'Sätt in \(x=5\)', mt(r'a(5-2)=3\cdot5+6'), mt(r'3a=21'), mt(r'a=7')),
        li('Multiplicera in a för att jämföra leden', mt(r'ax-2a=3x+6')),
        li('Oändligt många lösningar kräver lika x-termer och lika tal',
           p(r'x-termerna kräver \(a=3\). Talen kräver \(-2a=6\), alltså \(a=-3\).')),
        li('Båda villkoren kan inte gälla samtidigt', p('Därför finns inget a som ger oändligt många lösningar.')),
    ], r'\(a=7\). Inget värde på a ger oändligt många lösningar.')


def u_1_218(g):
    har(g, 'Hur många reella lösningar har 2(x + 4) = 2x + 8?')
    return enkel([
        li('Multiplicera in 2 i vänsterledet', mt(r'2(x+4)=2x+8')),
        li('Leden är exakt lika', mt(r'2x+8=2x+8'),
           p('Likheten stämmer för varje x, till exempel för x = 0 och x = 10.')),
    ], 'Oändligt många lösningar.')


def u_1_219(g):
    har(g, r'För ekvationen \((a-1)x+2=3x+a\)')
    return enkel([
        li('Samla x-termerna i vänsterledet och talen i högerledet', mt(r'(a-1)x-3x=a-2'), mt(r'(a-4)x=a-2')),
        li(r'Om \(a\ne4\): exakt en lösning', mt(r'x=\frac{a-2}{a-4}')),
        li(r'Om \(a=4\): ingen lösning', p(r'Ekvationen blir \(0\cdot x=2\), alltså \(0=2\), som aldrig stämmer.')),
        li('Oändligt många lösningar förekommer inte',
           p(r'Det skulle kräva både \(a-4=0\) och \(a-2=0\), och inget a uppfyller båda.')),
    ], r'Exakt en lösning, \(x=\frac{a-2}{a-4}\), när \(a\ne4\). Ingen lösning när \(a=4\). Aldrig oändligt många '
       'lösningar.')


def u_1_476(g):
    har(g, 'Undersök ekvationen ax + 4 = 2x + b')
    return enkel([
        li('Samla x-termerna i vänsterledet och talen i högerledet', mt(r'ax-2x=b-4'), mt(r'(a-2)x=b-4')),
        li(r'Om \(a\ne2\): exakt en lösning', mt(r'x=\frac{b-4}{a-2}')),
        li(r'Om \(a=2\) och \(b\ne4\): ingen lösning', p(r'Ekvationen blir \(0=b-4\), som är falsk.')),
        li(r'Om \(a=2\) och \(b=4\): oändligt många lösningar',
           p(r'Ekvationen blir \(2x+4=2x+4\), som stämmer för alla x. De tre fallen täcker alla par av a och b.')),
    ], r'Exakt en lösning, \(x=\frac{b-4}{a-2}\), när \(a\ne2\). Ingen lösning när \(a=2\) och \(b\ne4\). Oändligt '
       r'många lösningar när \(a=2\) och \(b=4\).')


def u_1_186(g):
    har(g, r'\((x-a)(x+2)=x^2-6x+b\)')
    return ers(g, _=[(PIL, RAD), (r'\[(x-a)(x+2)=x^2+(2-a)x-2a.\]', r'\[(x-a)(x+2)' + RAD + r'=x^2+(2-a)x-2a.\]')])


def u_1_475(g):
    har(g, 'Ekvationen 3(x − a) = 2x + 5 har lösningen x = 8.')
    s = g['s']
    assert s.count(PIL) == 2 and s.count(r',\qquad ') == 1, g['id']
    return dict(s=s.replace(PIL, RAD).replace(r',\qquad ', RAD))


def u_1_996(g):
    har(g, r'För vilket värde på a har ekvationen \(3(x-a)=2x+4\) lösningen \(x=10\)?')
    return ers(g, _=[(PIL, RAD)])


def u_1_997(g):
    har(g, r'Välj talet c så att ekvationerna \(2x-3=7\) och \(5x+c=3x+16\) har samma lösning.')
    return enkel([
        li('Ekvationen utan c ger x', mt(r'2x=10'), mt(r'x=5')),
        li(r'Sätt in \(x=5\) i den andra ekvationen', mt(r'5\cdot5+c=3\cdot5+16'), mt(r'25+c=31'), mt(r'c=6')),
    ], r'\(c=6\)')


def u_1_1016(g):
    har(g, r'Bestäm talet k så att ekvationen \(2(x+k)-x=x+8\) har oändligt många lösningar.')
    return enkel([
        li('Förenkla vänsterledet', mt(r'2x+2k-x=x+8'), mt(r'x+2k=x+8')),
        li('x-termerna är lika i båda leden', p(r'Subtraheras x från båda leden blir kvar \(2k=8\).')),
        li(r'Likheten gäller för alla x när \(2k=8\)', mt(r'k=4'),
           p('För andra värden på k blir likheten falsk, och då saknas lösning.')),
    ], r'\(k=4\)')


def u_1_1031(g):
    har(g, r'Ekvationen \(ax+6=2x+b\) ska ha oändligt många lösningar.')
    return enkel([
        li('Samla x-termerna i vänsterledet och talen i högerledet', mt(r'ax-2x=b-6'), mt(r'(a-2)x=b-6')),
        li(r'Om \(a\ne2\) finns bara en lösning', p(r'Då är \(x=\frac{b-6}{a-2}\).')),
        li(r'Med \(a=2\) blir vänsterledet 0',
           p(r'Ekvationen blir \(0=b-6\). Den är sann för alla x bara om \(b=6\).')),
    ], r'\(a=2,\ b=6\)')


# Uppgifter med delar och egna ledtrådar.

def u_1_1631(g):
    har(g, r'd) \(3-4x=13-9x\)')
    return lt_delar(g, a=r'Hur många x blir kvar i vänsterledet om \(2x\) tas bort från båda leden?',
                    b=r'Ta bort \(3x\) från båda leden. Vad gör du sedan med \(-4\)?',
                    c='Det finns flest x i högerledet. Samla x-termerna där.',
                    d=r'Addera \(9x\) till båda leden, så blir x-termen positiv.')


def u_1_1632(g):
    har(g, r'Lös ekvationen \(4x+5=x+20\).')
    return dict(ledtrad=p('Ta bort x från båda leden först. Hur många x blir kvar?'))


def u_1_1633(g):
    har(g, r'c) \(x+14=7-6x\)')
    return lt_delar(g, a=r'Ta bort \(4x\) från båda leden.',
                    b=r'Ta bort \(5x\) från båda leden. Glöm inte \(-3\).',
                    c=r'Lägg till \(6x\) i båda leden, så hamnar alla x i vänsterledet.')


def u_1_1634(g):
    har(g, r'b) \(12-x=2x-9\)')
    return lt_delar(g, a=r'Ta bort \(4x\) från båda leden. Vad gör du sedan med \(-7\)?',
                    b='Lägg till x i båda leden, så blir x-termen positiv.')


def u_1_1635(g):
    har(g, r'b) \(3a-8=7a+12\)')
    return lt_delar(g, a=r'Ta bort \(5a\) från båda leden. Variabeln heter a, men metoden är densamma.',
                    b='Det finns flest a i högerledet. Samla a-termerna där.')


def u_1_1636(g):
    har(g, r'b) \(4x-7+x=2x+5+x\)')
    return lt_delar(g, a='Räkna först ihop x-termerna i vänsterledet.',
                    b='Förenkla varje led för sig innan du flyttar något mellan leden.')


def u_1_1637(g):
    har(g, r'Lös ekvationen \(2x-1=5x-16\).')
    return dict(ledtrad=p(r'Ta bort \(2x\) från båda leden, så blir x-termen positiv.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
