r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `ekv_parenteser` (2026-12-21).

Ändringar:
- Facit som var punktlistor utan rubriker (1.43, 1.111, 1.177, 1.180, 1.185, 1.1060, 1.1087, 1.1091, 1.1114–1.1116,
  1.1124, 1.1329, 1.1345) eller löpande text med ett `gathered`-block (1.1191–1.1198 och 1.1386–1.1400) får
  steglistor med en rad per led och en kontroll där den hjälper.
- Mallrubrikerna ”Multiplicera in faktorn i varje term i parentesen”, ”Gör samma sak i båda leden”, ”Samla
  variabeltermerna för sig och konstanterna för sig”, ”Dela båda leden med talet framför parentesen” och ”Ett
  minustecken framför en parentes byter tecken på alla termer i den” byts mot rubriker som säger vilket tal som
  multipliceras in eller tas bort (1.1084–1.1090 och 1.1324–1.1344). Rader med `\quad\Rightarrow\quad` och
  `\qquad` delas.
- Delade ledtrådar (1.1342/1.1344, 1.1640, 1.1643 och delkorten i 1.1638, 1.1639, 1.1641, 1.1642 och 1.1644) byts
  mot egna.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-ekv-parenteser-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, lt_delar, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'ekv_parenteser'
RAD = r'\]</div><div class="facit-matte">\['
MULT = 'Multiplicera in faktorn i varje term i parentesen'
SAMMA = 'Gör samma sak i båda leden'
SAMLA = 'Samla variabeltermerna för sig och konstanterna för sig'
DELA = 'Dela båda leden med talet framför parentesen'
MINUS = 'Ett minustecken framför en parentes byter tecken på alla termer i den'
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


def kontroll(x, *rader):
    return li(rf'Kontroll: sätt in \({x}\)', *[mt(r) for r in rader])


# Enkla ekvationer med en parentes.

def u_1_43(g):
    har(g, r'Lös ekvationen \(3(2x-5)-4=2(x+7)+5\).')
    return enkel([
        li('Multiplicera in 3 och 2', mt(r'6x-15-4=2x+14+5'), mt(r'6x-19=2x+19')),
        li(r'Subtrahera \(2x\) och addera 19', mt(r'4x=38')),
        li('Dela båda leden med 4', mt(r'x=9{,}5')),
        kontroll(r'x=9{,}5', r'\text{VL}=3(19-5)-4=38', r'\text{HL}=2\cdot16{,}5+5=38'),
    ], r'\(x=9{,}5\)')


def u_1_111(g):
    har(g, r'Lös ekvationen \(4(x-3)=28\).')
    return enkel([
        li('28 är delbart med 4: dela båda leden med 4', mt(r'x-3=7')),
        li('Addera 3 till båda leden', mt(r'x=10')),
        kontroll('x=10', r'4(10-3)=4\cdot7=28'),
    ], r'\(x=10\)')


def u_1_177(g):
    har(g, r'Lös ekvationen \(2(3x+1)=20\).')
    return enkel([
        li('Dela båda leden med 2', mt(r'3x+1=10')),
        li('Subtrahera 1 och dela med 3', mt(r'3x=9'), mt(r'x=3')),
        kontroll('x=3', r'2(3\cdot3+1)=2\cdot10=20'),
    ], r'\(x=3\)')


def u_1_180(g):
    har(g, r'Lös ekvationen \(3(2x-1)=5(4-x)\).')
    return enkel([
        li('Multiplicera in 3 och 5 i var sin parentes', mt(r'6x-3=20-5x')),
        li(r'Addera \(5x\) och 3 till båda leden', mt(r'11x=23')),
        li('Dela båda leden med 11', mt(r'x=\frac{23}{11}')),
        li(r'Kontroll: båda leden blir \(\frac{105}{11}\)',
           mt(r'3\left(\frac{46}{11}-1\right)=3\cdot\frac{35}{11}=\frac{105}{11}'),
           mt(r'5\left(4-\frac{23}{11}\right)=5\cdot\frac{21}{11}=\frac{105}{11}')),
    ], r'\(x=\frac{23}{11}\)')


def u_1_185(g):
    har(g, r'Lös ekvationen \(5-2(x+3)=3x-6\).')
    return enkel([
        li(r'Multiplicera in \(-2\) i parentesen', mt(r'5-2x-6=3x-6'), mt(r'-2x-1=3x-6')),
        li(r'Addera \(2x\) och 6 till båda leden', mt(r'5=5x')),
        li('Dela båda leden med 5', mt(r'x=1')),
        kontroll('x=1', r'\text{VL}=5-2\cdot4=-3', r'\text{HL}=3-6=-3'),
    ], r'\(x=1\)')


def u_1_1060(g):
    har(g, r'Lös ekvationen \(4(x-2)=20\).')
    return enkel([
        li('Multiplicera in 4 i parentesen', mt(r'4x-8=20')),
        li('Addera 8 och dela med 4', mt(r'4x=28'), mt(r'x=7')),
        kontroll('x=7', r'4(7-2)=4\cdot5=20'),
    ], r'\(x=7\)', ledtrad='Multiplicera in fyran. Vilket tal måste 4x då vara lika med?')


def u_1_1084(g):
    har(g, r'Lös ekvationen \(5(x-2)=3x+4\).')
    return _byt(g, rub(MULT, r'Multiplicera in 5: \(5\cdot(-2)=-10\)'),
                rub(SAMLA, r'Subtrahera \(3x\), addera 10 och dela med 2'))


def u_1_1085(g):
    har(g, r'Lös ekvationen \(2(3x+1)=4(x+3)\).')
    return _byt(g, rub(MULT, 'Multiplicera in 2 och 4 i var sin parentes'),
                rub(SAMLA, r'Subtrahera \(4x\) och 2, dela sedan med 2'))


def u_1_1086(g):
    har(g, 'Kanten runt rabatten är 36 m.')
    return _byt(g, rub(MULT, 'Multiplicera in 2 i parentesen'), rub(SAMMA, 'Subtrahera 8 och dela med 4'))


def u_1_1087(g):
    har(g, r'Lös ekvationen \(20-(x+6)=9\).')
    return enkel([
        li(r'Minustecknet byter tecken på båda termerna: \(-(x+6)=-x-6\)', mt(r'20-x-6=9')),
        li(r'Räkna ihop talen i vänsterledet: \(20-6=14\)', mt(r'14-x=9')),
        li(r'Addera \(x\) och subtrahera 9', mt(r'x=5')),
        kontroll('x=5', r'20-(5+6)=20-11=9'),
    ], r'\(x=5\)')


def u_1_1088(g):
    har(g, r'Lös ekvationen \(3x-(2x-5)=12\).')
    return _byt(g, rub(MINUS, r'Minustecknet byter tecken: \(-(2x-5)=-2x+5\)'),
                rub(SAMLA, r'\(3x-2x=x\), och sedan subtraheras 5'))


def u_1_1089(g):
    har(g, r'Lös ekvationen \(4-2(x-3)=0\).')
    return _byt(g, rub(MULT, r'Multiplicera in \(-2\): \(-2\cdot(-3)=+6\)'),
                rub(SAMLA, r'\(4+6=10\); addera \(2x\) och dela med 2'))


def u_1_1090(g):
    har(g, r'Lös ekvationen \(-3(2-x)=2x+1\).')
    return _byt(g, rub(MULT, r'Multiplicera in \(-3\): \(-3\cdot(-x)=3x\)'),
                rub(SAMLA, r'Subtrahera \(2x\) och addera 6'))


def u_1_1091(g):
    har(g, 'Hur ser ekvationen ut när parentesen har tagits bort?')
    return enkel([
        li(r'Minustecknet byter tecken på både \(x\) och \(-2\)', mt(r'-(x-2)=-x+2')),
        li('Resten av ekvationen står kvar', mt(r'7-x+2=4')),
    ], r'\(7-x+2=4\)')


# Flera parenteser och minustecken.

def u_1_1114(g):
    har(g, r'Lös ekvationen \[5-(2x-3)=3(x-4)+1.\]')
    return enkel([
        li(r'Vänsterledet: minustecknet byter tecken, \(-(2x-3)=-2x+3\)', mt(r'5-2x+3=8-2x')),
        li('Högerledet: multiplicera in 3', mt(r'3x-12+1=3x-11')),
        li(r'Addera \(2x\) och 11 till båda leden', mt(r'8-2x=3x-11'), mt(r'19=5x')),
        li('Dela båda leden med 5', mt(r'x=3{,}8')),
        kontroll(r'x=3{,}8', r'\text{VL}=5-(7{,}6-3)=0{,}4', r'\text{HL}=3\cdot(-0{,}2)+1=0{,}4'),
    ], r'\(x=3{,}8\)')


def u_1_1115(g):
    har(g, r'Lös ekvationen \[2(3x-1)-4(x+2)=0.\]')
    return enkel([
        li(r'Multiplicera in 2 och \(-4\)', mt(r'6x-2-4x-8=0')),
        li(r'\(6x-4x=2x\) och \(-2-8=-10\)', mt(r'2x-10=0')),
        li('Addera 10 och dela med 2', mt(r'x=5')),
        kontroll('x=5', r'2(15-1)-4(5+2)', r'=28-28=0'),
    ], r'\(x=5\)')


def u_1_1116(g):
    har(g, r'Lös ekvationen \[(x+3)(x-2)=(x+1)(x-1)+5.\]')
    return enkel([
        li('Multiplicera ut vänsterledet', mt(r'(x+3)(x-2)'), mt(r'=x^2-2x+3x-6'), mt(r'=x^2+x-6')),
        li('Multiplicera ut högerledet', mt(r'(x+1)(x-1)+5'), mt(r'=x^2-x+x-1+5'), mt(r'=x^2+4')),
        li(r'\(x^2\) finns i båda leden och tar ut varandra', mt(r'x^2+x-6=x^2+4'), mt(r'x-6=4'), mt(r'x=10')),
        kontroll('x=10', r'\text{VL}=13\cdot8=104', r'\text{HL}=11\cdot9+5=104'),
    ], r'\(x=10\)')


def u_1_1124(g):
    har(g, 'oändligt många lösningar?')
    return enkel([
        li(r'Multiplicera in 3 och \(-2\)', mt(r'6x-3-6x+2a=5')),
        li(r'\(6x-6x=0\), så x försvinner', mt(r'2a-3=5')),
        li(r'Om \(2a-3=5\) stämmer likheten för alla x',
           p(r'Då är \(2a=8\) och \(a=4\). Ekvationen blir \(5=5\), som är sann vilket x som än sätts in.')),
        li('Andra värden på a ger ingen lösning alls',
           p(r'Med till exempel \(a=1\) blir ekvationen \(-1=5\), som aldrig stämmer.')),
    ], r'\(a=4\)')


# Ställa upp ekvationer med parenteser.

def u_1_1191(g):
    har(g, 'Rektangeln har arean 40 cm².')
    return enkel([
        li('Arean är bredd gånger höjd', mt(r'5(x+3)=40')),
        li('Dela båda leden med 5', mt(r'x+3=8')),
        li('Subtrahera 3 från båda leden', mt(r'x=5')),
        kontroll('x=5', r'5\cdot(5+3)=40'),
    ], r'\(x=5\)')


def u_1_1192(g):
    har(g, 'Triangeln är likbent och har omkretsen 37 cm.')
    return enkel([
        li('Omkretsen är summan av de tre sidorna',
           p(r'De två lika långa sidorna är \(x+4\) och den tredje sidan är \(x-1\).'),
           mt(r'2(x+4)+(x-1)=37')),
        li('Multiplicera in 2 och räkna ihop', mt(r'2x+8+x-1=37'), mt(r'3x+7=37')),
        li('Subtrahera 7 och dela med 3', mt(r'3x=30'), mt(r'x=10')),
        li('Kontroll: sidorna är 14, 14 och 9 cm', mt(r'14+14+9=37')),
    ], r'\(x=10\)')


def u_1_1193(g):
    har(g, 'Arean ökar då med 57')
    return enkel([
        li('Ökningen är stora kvadratens area minus lilla kvadratens', mt(r'(x+3)^2-x^2=57')),
        li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'(x+3)^2=x^2+6x+9')),
        li(r'\(x^2\)-termerna tar ut varandra', mt(r'x^2+6x+9-x^2=57'), mt(r'6x+9=57')),
        li('Subtrahera 9 och dela med 6', mt(r'6x=48'), mt(r'x=8')),
        kontroll('x=8', r'11^2-8^2=121-64=57'),
    ], r'\(x=8\)')


def u_1_1194(g):
    har(g, r'Elin löser ekvationen \(3(x-2)=12\) så här')
    return enkel([
        li('Steg 1 är fel: trean ska multipliceras med båda termerna', mt(r'3(x-2)=3x-6'),
           p(r'Elin skrev \(3x-2\) och multiplicerade aldrig 2 med 3.')),
        li('Med rätt första steg: addera 6 och dela med 3', mt(r'3x-6=12'), mt(r'3x=18'), mt(r'x=6')),
        kontroll('x=6', r'3(6-2)=3\cdot4=12'),
    ], r'Steg 1. Rätt lösning är \(x=6\).')


def u_1_1195(g):
    har(g, 'Anna är 3 år äldre än Bo.')
    return enkel([
        li(r'Bo är \(x\) år nu och Anna \(x+3\) år',
           p(r'Om 5 år är Bo \(x+5\) år och Anna \(x+3+5=x+8\) år.')),
        li('Summan av åldrarna om 5 år är 41', mt(r'(x+5)+(x+8)=41'), mt(r'2x+13=41')),
        li('Subtrahera 13 och dela med 2', mt(r'2x=28'), mt(r'x=14')),
        li('Kontroll: om 5 år är Bo 19 år och Anna 22 år', mt(r'19+22=41')),
    ], 'Bo är 14 år.')


def u_1_1196(g):
    har(g, 'En klass köper 24 biljetter.')
    return enkel([
        li(r'Med priset \(x\) kr kostar en biljett med rabatt \(x-15\) kr', mt(r'24(x-15)=2\,520')),
        li('Dela båda leden med 24', mt(r'x-15=105')),
        li('Addera 15 till båda leden', mt(r'x=120')),
        li('Kontroll: en biljett med rabatt kostar 105 kr', mt(r'24\cdot105=2\,520')),
    ], 'En biljett kostar 120 kr utan rabatt.')


def u_1_1197(g):
    har(g, 'Vågen är i balans.')
    return enkel([
        li(r'Tre lådor till vänster som väger \(x+2\) kg var', mt(r'3(x+2)')),
        li(r'Två lådor till höger som väger \(x+5\) kg var', mt(r'2(x+5)')),
        li('Vågen är i balans, så sidorna väger lika mycket', mt(r'3(x+2)=2(x+5)'), mt(r'3x+6=2x+10')),
        li(r'Subtrahera \(2x\) och 6 från båda leden', mt(r'x=4')),
        li('Kontroll: båda sidorna väger 18 kg', mt(r'3\cdot6=18'), mt(r'2\cdot9=18')),
    ], r'\(x=4\)')


def u_1_1198(g):
    har(g, 'Tre heltal följer direkt efter varandra.')
    return enkel([
        li(r'Kalla det minsta talet \(x\)', p(r'De tre talen är \(x\), \(x+1\) och \(x+2\).')),
        li('Summan är 6 mindre än fyra gånger det minsta talet', mt(r'x+(x+1)+(x+2)=4x-6'), mt(r'3x+3=4x-6')),
        li(r'Subtrahera \(3x\) och addera 6', mt(r'9=x')),
        li('Kontroll: talen är 9, 10 och 11', mt(r'9+10+11=30'), mt(r'4\cdot9-6=30')),
    ], 'Det minsta talet är 9.')


# Grundträning.

def u_1_1324(g):
    har(g, r'Lös ekvationen \(2(x+3)=14\).')
    return _byt(g, rub(DELA, 'Dela båda leden med 2'), rub(SAMMA, 'Subtrahera 3 från båda leden'))


def u_1_1325(g):
    har(g, r'Bestäm x så att \(3(x-1)\) blir lika mycket som \(2x+5\).')
    return _byt(g, rub(MULT, 'Multiplicera in 3 i parentesen'), rub(SAMLA, r'Subtrahera \(2x\) och addera 3'))


def u_1_1326(g):
    har(g, r'Lös ekvationen \(-(x-4)=1\).')
    return _byt(g, rub(MINUS, r'Minustecknet byter tecken: \(-(x-4)=-x+4\)'),
                rub(SAMMA, 'Subtrahera 4 och byt tecken i båda leden'))


def u_1_1327(g):
    har(g, r'Lös ekvationen \(12-(x-3)=10\).')
    return _byt(g, rub(MINUS, r'Minustecknet byter tecken: \(-(x-3)=-x+3\)'),
                rub(SAMMA, r'Addera \(x\) och subtrahera 10'))


def u_1_1328(g):
    har(g, r'Vilket uttryck är lika med \(9-(2x-1)\)?')
    d = _byt(g, rub(MINUS, r'Minustecknet byter tecken på både \(2x\) och \(-1\)'))
    gammal = r'\[9-(2x-1)=9-2x+1=10-2x\]'
    assert d['s'].count(gammal) == 1, g['id']
    return dict(s=d['s'].replace(gammal, r'\[9-(2x-1)' + RAD + r'=9-2x+1' + RAD + r'=10-2x\]'))


def u_1_1329(g):
    har(g, r'Elias löser \(4-(x+3)=2\) så här')
    return enkel([
        li('Steg 1 är fel: båda termerna i parentesen ska byta tecken', mt(r'-(x+3)=-x-3'),
           p(r'Elias skrev \(+3\) i stället för \(-3\).')),
        li(r'Med rätt tecken blir lösningen \(x=-1\)', mt(r'4-x-3=2'), mt(r'1-x=2'), mt(r'x=-1')),
    ], r'Steg 1. Rätt lösning är \(x=-1\).')


def u_1_1330(g):
    har(g, 'Figurerna har samma omkrets.')
    return _byt(g, rub(MULT, 'Multiplicera in 3 i parentesen'), rub(SAMLA, r'Subtrahera \(3x\) från båda leden'))


def u_1_1331(g):
    har(g, 'Fyra vänner köper varsin biobiljett')
    return _byt(g, rub(DELA, 'Dela båda leden med 4: en person betalar 95 kr'),
                rub(SAMMA, 'Popcornen kostar 25 kr: subtrahera 25'))


def u_1_1332(g):
    har(g, r'Lös ekvationen \(3(2x-1)=15\).')
    return _byt(g, rub(MULT, 'Multiplicera in 3 i parentesen'), rub(SAMMA, 'Addera 3 och dela med 6'))


def u_1_1333(g):
    har(g, r'Lös ekvationen \(6(x+4)=42\).')
    return _byt(g, rub(DELA, 'Dela båda leden med 6'), rub(SAMMA, 'Subtrahera 4 från båda leden'))


def u_1_1334(g):
    har(g, r'Är \(x=2\) en lösning till \(3(x+1)=4x+1\)?')
    return ers(g, _=[(r',\qquad\text{HL}', RAD + r'\text{HL}')])


def u_1_1335(g):
    har(g, r'Lös ekvationen \(2(x+5)=3(x+2)\).')
    return _byt(g, rub(MULT, 'Multiplicera in 2 och 3 i var sin parentes'),
                rub(SAMLA, r'Subtrahera 6 och \(2x\) från båda leden'))


def u_1_1336(g):
    har(g, r'Lös ekvationen \(-2(x-3)=4\).')
    return _byt(g, rub(MULT, r'Multiplicera in \(-2\): \(-2\cdot(-3)=+6\)'),
                rub(SAMMA, r'Subtrahera 6 och dela med \(-2\)'))


def u_1_1337(g):
    har(g, 'Rektangeln har arean 32 cm².')
    return _byt(g, rub(DELA, 'Dela båda leden med 4 och subtrahera 3'))


def u_1_1338(g):
    har(g, r'Hur ser ekvationen \(5(x-2)=20\) ut när parentesen har multiplicerats in?')
    return _byt(g, rub(MULT, r'Femman multipliceras med både \(x\) och \(-2\)'))


def u_1_1339(g):
    har(g, 'Tre påsar innehåller vardera x godisbitar.')
    return _byt(g, rub(DELA, 'Dela båda leden med 3: varje påse har 6 bitar'),
                rub(SAMMA, 'Ta bort de 2 extra bitarna'))


def u_1_1340(g):
    har(g, r'Lös ekvationen \(4(x-2)+3=11\).')
    return _byt(g, rub(MULT, r'Multiplicera in 4 och räkna ihop \(-8+3\)'), rub(SAMMA, 'Addera 5 och dela med 4'))


def u_1_1341(g):
    har(g, r'Lös ekvationen \(2(x-4)=x\).')
    return _byt(g, rub(MULT, 'Multiplicera in 2 i parentesen'), rub(SAMLA, r'Subtrahera \(x\) och addera 8'))


def u_1_1342(g):
    har(g, 'En rektangulär hage är x m bred och 10 m lång.')
    return _byt(g, rub(DELA, 'Dela båda leden med 2: bredd plus längd är 16 m'),
                rub(SAMMA, 'Subtrahera längden 10 m'),
                ledtrad='Omkretsen är två bredder och två längder. Hur lång är halva omkretsen?')


def u_1_1343(g):
    har(g, r'Lös ekvationen \(3x=20-(x+4)\).')
    return _byt(g, rub(MINUS, r'Minustecknet byter tecken: \(-(x+4)=-x-4\)'),
                rub(SAMLA, r'Addera \(x\) till båda leden och dela med 4'))


def u_1_1344(g):
    har(g, r'Lös ekvationen \(2(x+1)=7\).')
    return _byt(g, rub(DELA, 'Dela båda leden med 2'), rub(SAMMA, 'Subtrahera 1 från båda leden'),
                ledtrad='Dela båda leden med 2. Lösningen behöver inte vara ett heltal.')


def u_1_1345(g):
    har(g, 'En förening har x medlemmar.')
    return enkel([
        li('En medlem betalar både årsavgift och tröja', mt(r'150+50=200\text{ kr}')),
        li(r'Alla \(x\) medlemmar betalar lika mycket', mt(r'x(150+50)=6\,000'),
           p('Ekvationen ger 30 medlemmar.')),
    ], r'\(x(150+50)=6\,000\)')


# Svårare ekvationer.

def u_1_1386(g):
    har(g, r'\[5(2x-3)-2(3x+4)=3(x-5)+1\]')
    return enkel([
        li(r'Vänsterledet: multiplicera in 5 och \(-2\)', mt(r'10x-15-6x-8=4x-23')),
        li('Högerledet: multiplicera in 3', mt(r'3x-15+1=3x-14')),
        li(r'Subtrahera \(3x\) och addera 23', mt(r'4x-23=3x-14'), mt(r'x=9')),
        kontroll('x=9', r'\text{VL}=5\cdot15-2\cdot31=13', r'\text{HL}=3\cdot4+1=13'),
    ], r'\(x=9\)')


def u_1_1387(g):
    har(g, r'\[7-3\bigl(2-(x-4)\bigr)=2(x+1)\]')
    return enkel([
        li('Börja med den inre parentesen', mt(r'2-(x-4)=2-x+4=6-x')),
        li(r'Multiplicera in \(-3\) och 2', mt(r'7-3(6-x)=2(x+1)'), mt(r'7-18+3x=2x+2'), mt(r'3x-11=2x+2')),
        li(r'Subtrahera \(2x\) och addera 11', mt(r'x=13')),
        kontroll('x=13', r'\text{VL}=7-3(2-9)=7+21=28', r'\text{HL}=2\cdot14=28'),
    ], r'\(x=13\)')


def u_1_1388(g):
    har(g, r'\[\frac{2x-1}{3}-\frac{x+4}{2}=\frac{x-5}{4}\]')
    return enkel([
        li('Multiplicera varje term med 12, som är delbart med 3, 2 och 4', mt(r'4(2x-1)-6(x+4)=3(x-5)')),
        li(r'Multiplicera in; minustecknet gäller hela \(6(x+4)\)', mt(r'8x-4-6x-24=3x-15'), mt(r'2x-28=3x-15')),
        li(r'Subtrahera \(2x\) och addera 15', mt(r'-13=x')),
        li(r'Kontroll: båda leden blir \(-4{,}5\)', mt(r'\frac{-27}3-\frac{-9}2=-9+4{,}5=-4{,}5'),
           mt(r'\frac{-18}4=-4{,}5')),
    ], r'\(x=-13\)')


def u_1_1389(g):
    har(g, r'\[0{,}4(5x-2)-0{,}6(x+1)=0{,}5(2x+3)\]')
    return enkel([
        li(r'Multiplicera in \(0{,}4\), \(-0{,}6\) och \(0{,}5\)', mt(r'2x-0{,}8-0{,}6x-0{,}6=x+1{,}5')),
        li('Räkna ihop x-termerna och talen i vänsterledet', mt(r'1{,}4x-1{,}4=x+1{,}5')),
        li(r'Subtrahera \(x\) och addera \(1{,}4\)', mt(r'0{,}4x=2{,}9')),
        li(r'Dela båda leden med \(0{,}4\)', mt(r'x=7{,}25')),
        li(r'Kontroll: båda leden blir \(8{,}75\)', mt(r'0{,}4\cdot34{,}25-0{,}6\cdot8{,}25=8{,}75'),
           mt(r'0{,}5\cdot17{,}5=8{,}75')),
    ], r'\(x=7{,}25\)')


def u_1_1390(g):
    har(g, r'\[4(3-x)=2\bigl(5-(x+1)\bigr)+3x\]')
    return enkel([
        li('Börja med den inre parentesen i högerledet', mt(r'5-(x+1)=5-x-1=4-x')),
        li('Multiplicera in 4 och 2', mt(r'12-4x=2(4-x)+3x'), mt(r'12-4x=8-2x+3x'), mt(r'12-4x=8+x')),
        li(r'Addera \(4x\) och subtrahera 8', mt(r'4=5x')),
        li('Dela båda leden med 5', mt(r'x=0{,}8')),
        kontroll(r'x=0{,}8', r'\text{VL}=4\cdot2{,}2=8{,}8', r'\text{HL}=2(5-1{,}8)+2{,}4=8{,}8'),
    ], r'\(x=0{,}8\)')


def u_1_1391(g):
    har(g, r'\[\frac{3(x-2)}4=\frac{5(x+1)}6-2\]')
    return enkel([
        li(r'Multiplicera varje term med 12, även \(-2\)', mt(r'9(x-2)=10(x+1)-24')),
        li('Multiplicera in 9 och 10', mt(r'9x-18=10x+10-24'), mt(r'9x-18=10x-14')),
        li(r'Subtrahera \(9x\) och addera 14', mt(r'-4=x')),
        li(r'Kontroll: båda leden blir \(-4{,}5\)', mt(r'\frac{3\cdot(-6)}4=-4{,}5'),
           mt(r'\frac{5\cdot(-3)}6-2=-2{,}5-2=-4{,}5')),
    ], r'\(x=-4\)')


def u_1_1392(g):
    har(g, r'-3\bigl(x-2(x+1)\bigr)=5(x+2)-6')
    return enkel([
        li('Förenkla den första yttre parentesen', mt(r'3x-(x-4)=3x-x+4'), mt(r'=2x+4')),
        li('Förenkla den andra yttre parentesen', mt(r'x-2(x+1)=x-2x-2'), mt(r'=-x-2')),
        li(r'Multiplicera in 2 och \(-3\); \(-3\cdot(-x-2)=3x+6\)', mt(r'2(2x+4)-3(-x-2)'), mt(r'=5x+10-6'),
           mt(r'4x+8+3x+6=5x+4'), mt(r'7x+14=5x+4')),
        li(r'Subtrahera \(5x\) och 14', mt(r'2x=-10'), mt(r'x=-5')),
        li(r'Kontroll: båda leden blir \(-21\)', mt(r'\text{VL}=2\cdot(-6)-3\cdot3=-21'),
           mt(r'\text{HL}=5\cdot(-3)-6=-21')),
    ], r'\(x=-5\)')


def u_1_1393(g):
    har(g, r'\[\frac{3(2x-1)-2(x+4)}5=\frac{2(x-3)+1}3\]')
    return enkel([
        li('Förenkla vänsterledets täljare', mt(r'3(2x-1)-2(x+4)'), mt(r'=6x-3-2x-8=4x-11')),
        li('Förenkla högerledets täljare', mt(r'2(x-3)+1'), mt(r'=2x-6+1=2x-5')),
        li('Multiplicera båda leden med 15', mt(r'\frac{4x-11}5=\frac{2x-5}3'), mt(r'3(4x-11)=5(2x-5)'),
           mt(r'12x-33=10x-25')),
        li(r'Subtrahera \(10x\) och addera 33', mt(r'2x=8'), mt(r'x=4')),
        li('Kontroll: båda leden blir 1', mt(r'\frac{16-11}5=1'), mt(r'\frac{8-5}3=1')),
    ], r'\(x=4\)')


def u_1_1394(g):
    har(g, r'\[(x+4)(x-2)-(x+1)(x-3)=17\]')
    return enkel([
        li('Multiplicera ut den första produkten', mt(r'(x+4)(x-2)=x^2-2x+4x-8'), mt(r'=x^2+2x-8')),
        li('Multiplicera ut den andra produkten', mt(r'(x+1)(x-3)=x^2-3x+x-3'), mt(r'=x^2-2x-3')),
        li('Minustecknet gäller hela den andra produkten', mt(r'x^2+2x-8-(x^2-2x-3)=17'),
           mt(r'x^2+2x-8-x^2+2x+3=17')),
        li(r'\(x^2\)-termerna tar ut varandra', mt(r'4x-5=17'), mt(r'4x=22'), mt(r'x=5{,}5')),
        kontroll(r'x=5{,}5', r'9{,}5\cdot3{,}5-6{,}5\cdot2{,}5', r'=33{,}25-16{,}25=17'),
    ], r'\(x=5{,}5\)')


def u_1_1395(g):
    har(g, r'\[\frac{3(2x-1)}4-\frac{5-2(x+3)}6=\frac{x+7}3\]')
    return enkel([
        li('Förenkla den andra täljaren', mt(r'5-2(x+3)=5-2x-6'), mt(r'=-2x-1')),
        li('Multiplicera varje term med 12', mt(r'\frac{3(2x-1)}4-\frac{-2x-1}6=\frac{x+7}3'),
           mt(r'9(2x-1)-2(-2x-1)'), mt(r'=4(x+7)')),
        li(r'Multiplicera in; \(-2\cdot(-2x-1)=4x+2\)', mt(r'18x-9+4x+2=4x+28'), mt(r'22x-7=4x+28')),
        li(r'Subtrahera \(4x\) och addera 7', mt(r'18x=35'), mt(r'x=\frac{35}{18}')),
    ], r'\(x=\frac{35}{18}\)')


def u_1_1396(g):
    har(g, 'Den tillagda ytan är 56 cm².')
    return enkel([
        li('Den tillagda ytan är nya arean minus den ursprungliga', mt(r'(x+6)(x+2)-(x-1)(x+2)'), mt(r'=56')),
        li('Multiplicera ut båda produkterna', mt(r'(x+6)(x+2)=x^2+8x+12'), mt(r'(x-1)(x+2)=x^2+x-2')),
        li(r'Minustecknet gäller hela den andra produkten, och \(x^2\) tar ut varandra',
           mt(r'x^2+8x+12-x^2-x+2=56'), mt(r'7x+14=56')),
        li('Subtrahera 14 och dela med 7', mt(r'7x=42'), mt(r'x=6')),
        li('Snabbare: den tillagda remsan är 7 cm bred',
           p(r'Remsans bredd är \((x+6)-(x-1)=7\) cm och höjden är \(x+2\) cm. Då ger \(7(x+2)=56\) att '
             r'\(x+2=8\) och \(x=6\).')),
    ], r'\(x=6\)')


def u_1_1397(g):
    har(g, 'Lo gör ett teckenfel och skriver')
    return enkel([
        li(r'Lo har räknat rätt i den felaktiga ekvationen, så \(x=2\) stämmer där',
           mt(r'2(2\cdot2+2)=3(2-4)+k'), mt(r'12=-6+k'), mt(r'k=18')),
        li(r'Rätt förenkling: \(-(x+2)=-x-2\)', mt(r'3x-(x+2)=2x-2'),
           p(r'Lo skrev \(2x+2\) och bytte inte tecken på 2.')),
        li(r'Lös den ursprungliga ekvationen med \(k=18\)', mt(r'2(2x-2)=3(x-4)+18'), mt(r'4x-4=3x+6'),
           mt(r'x=10')),
        kontroll('x=10', r'\text{VL}=2(30-12)=36', r'\text{HL}=3\cdot6+18=36'),
    ], r'\(x=10\)')


def u_1_1398(g):
    har(g, 'Vilket värde måste \\(b\\) ha?')
    return enkel([
        li('Vänsterledet: multiplicera in och samla x-termerna', mt(r'2a(x-3)+4(x+1)'),
           mt(r'=2ax-6a+4x+4'), mt(r'=(2a+4)x-6a+4')),
        li('Högerledet: multiplicera in och samla x-termerna', mt(r'(a+9)(x-2)+b'), mt(r'=(a+9)x-2a-18+b')),
        li('Talen framför x måste vara lika', mt(r'2a+4=a+9'), mt(r'a=5')),
        li('Termerna utan x måste också vara lika', mt(r'-6\cdot5+4=-2\cdot5-18+b'), mt(r'-26=-28+b'),
           mt(r'b=2')),
        li(r'Kontroll: båda leden blir \(14x-26\)',
           p(r'Med \(a=5\) och \(b=2\) är vänsterledet \(14x-30+4=14x-26\) och högerledet '
             r'\(14x-28+2=14x-26\), vilket x som än sätts in.')),
    ], r'\(b=2\)')


def u_1_1399(g):
    har(g, 'Talet \\(a\\) ska väljas så att de två ekvationerna får samma lösning')
    return enkel([
        li(r'Förenkla den första ekvationen och lös ut \(a\)', mt(r'3x-6-2+2x=a+4'), mt(r'5x-8=a+4'),
           mt(r'a=5x-12')),
        li('Förenkla den andra ekvationen', mt(r'2(3-x+1)=x+2a'), mt(r'8-2x=x+2a')),
        li(r'Ersätt \(a\) med \(5x-12\) i den andra ekvationen', mt(r'8-2x=x+2(5x-12)'), mt(r'8-2x=11x-24'),
           mt(r'32=13x'), mt(r'x=\frac{32}{13}')),
        li(r'Sätt in \(x\) i uttrycket för \(a\)', mt(r'a=5\cdot\frac{32}{13}-12'),
           mt(r'=\frac{160}{13}-\frac{156}{13}=\frac4{13}')),
        li(r'Kontroll: båda ekvationerna ger \(x=\frac{32}{13}\)', mt(r'5x=\frac4{13}+12=\frac{160}{13}'),
           mt(r'3x=8-\frac8{13}=\frac{96}{13}')),
    ], r'\(a=\frac4{13}\)')


def u_1_1400(g):
    har(g, 'Bara talet 5 i högerledet ska bytas ut')
    return enkel([
        li('Förenkla den första delen av vänsterledet', mt(r'3x-\frac{x-2}4=\frac{11x+2}4'),
           mt(r'\frac23\cdot\frac{11x+2}4=\frac{11x+2}6')),
        li('Förenkla den andra delen', mt(r'x-\frac{2x+1}3=\frac{x-1}3'),
           mt(r'\frac12\cdot\frac{x-1}3=\frac{x-1}6')),
        li(r'Kalla talet i högerledet \(k\) och multiplicera med 6',
           mt(r'\frac{11x+2}6-\frac{x-1}6=\frac{x+k}2'), mt(r'\frac{10x+3}6=\frac{x+k}2'),
           mt(r'10x+3=3x+3k'), mt(r'7x=3k-3')),
        li(r'Med \(k=5\) är lösningen \(x=\frac{12}7\)', mt(r'7x=15-3=12')),
        li(r'Den nya lösningen ska vara \(\frac{12}7-1=\frac57\)', mt(r'7\cdot\frac57=3k-3'), mt(r'5=3k-3'),
           mt(r'k=\frac83')),
    ], r'Talet \(\frac83\) ska stå i stället för 5.')


# Uppgifter med delar och egna ledtrådar.

def u_1_1638(g):
    har(g, r'd) \(4(x+2)-3(x-1)=17\)')
    return lt_delar(g, a='Tvåan ska multipliceras med både x och 3.',
                    b='Multiplicera in trean. Samla sedan x-termerna i vänsterledet.',
                    c='Multiplicera in femman och trean i var sin parentes.',
                    d=r'Minustecknet hör till trean: \(-3\) multipliceras med både x och \(-1\).')


def u_1_1639(g):
    har(g, r'b) \(2(3x+1)=4x+12\)')
    return lt_delar(g, b=r'Multiplicera in tvåan. Hur många x blir kvar när \(4x\) dras bort från båda leden?')


def u_1_1640(g):
    har(g, r'Lös ekvationen \(7(x+1)=5(x+3)\).')
    return dict(ledtrad=p('Sjuan och femman multipliceras in i var sin parentes. Samla sedan x-termerna i '
                          'vänsterledet.'))


def u_1_1641(g):
    har(g, r'c) \(6(x-1)-2(x+4)=10\)')
    return lt_delar(g, a=r'Trean multipliceras med både \(2x\) och \(-5\).',
                    b='Multiplicera in 2 och 5. Samla sedan x-termerna i högerledet, där de är flest.',
                    c=r'Var noga med \(-2\cdot4\). Räkna sedan ihop x-termerna och talen i vänsterledet.')


def u_1_1642(g):
    har(g, r'c) \(5-(2x-7)=x\)')
    return lt_delar(g, a=r'\(-(x+5)\) blir \(-x-5\). Vad är \(20-5\)?',
                    b=r'Minus framför parentesen gör \(-4\) till \(+4\). Hur många x blir kvar av \(3x-x\)?',
                    c='Ta bort parentesen och räkna ihop talen. Samla sedan x-termerna i högerledet.')


def u_1_1643(g):
    har(g, r'Lös ekvationen \(12-(3x+3)=0\).')
    return dict(ledtrad=p(r'Minustecknet framför parentesen gäller både \(3x\) och 3.'))


def u_1_1644(g):
    har(g, r'b) \(10-3(x+2)=x-8\)')
    return lt_delar(g, a=r'\(-2\) multipliceras med både x och \(-5\). Vad blir \(-2\cdot(-5)\)?',
                    b=r'\(-3\) multipliceras med både x och 2. Samla sedan x-termerna i högerledet.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
