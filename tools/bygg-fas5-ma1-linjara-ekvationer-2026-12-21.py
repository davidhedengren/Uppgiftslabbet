r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `linjara_ekvationer` (2026-12-21).

Ändringar:
- Facit som var punktlistor utan rubriker, eller bara en svarsrad (flervalen 1.44, 1.48, 1.107, 1.200, 1.274 och
  1.946), får steglistor. Mallrubriken ”Gör samma sak i båda leden” (20 facit) och ”Kalla det okända talet x och ställ
  upp en ekvation” byts mot rubriker som säger vilket tal som tas bort eller vad x står för. Rader med
  `\quad\Rightarrow\quad` delas.
- Delade ledtrådar (1.1056–1.1062, delkorten i 1.1623–1.1630 och 1.1724–1.1737) byts mot egna.
- ”han”, ”hon” och ”eleven” blir namnen i 1.107, 1.200 (alternativen), 1.1524, 1.1525, 1.1528 (figuren) och 1.1563.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-linjara-ekvationer-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, lt_delar, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'linjara_ekvationer'
RAD = r'\]</div><div class="facit-matte">\['
SAMMA = 'Gör samma sak i båda leden'
KALLA = 'Kalla det okända talet x och ställ upp en ekvation'
MULT = 'Multiplicera in faktorn i varje term i parentesen'
KONTR = 'Kontrollera genom att sätta in lösningen'
PIL = r'\quad\Rightarrow\quad'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        x = re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' ')
        return re.sub(r'\s+', ' ', x.replace('&lt;', '<').replace('&gt;', '>'))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def _t(g, *byten):
    t = g['t']
    for o, n in byten:
        assert t.count(o) == 1, (g['id'], o)
        t = t.replace(o, n)
    assert not g.get('spelDelar'), g['id']
    return t


def _pil(s):
    """Rader med \\quad\\Rightarrow\\quad delas i flera rader."""
    return s.replace(PIL, RAD)


def _byt(g, *byten):
    """Mallrubriker byts och pilraderna delas."""
    return dict(s=_pil(ers(g, _=list(byten))['s']))


# Vad en lösning är och hur man tecknar ekvationer.

def u_1_41(g):
    har(g, r'Lös ekvationen \(5x=45\).')
    return _byt(g, rub(SAMMA, 'Dela båda leden med 5'), rub(KONTR, r'Kontroll: sätt in \(x=9\)'))


def u_1_44(g):
    har(g, 'Vad betyder det att x = 3 är en lösning till en ekvation?')
    return enkel([
        li('Likhetstecknet säger att leden är lika',
           p('En ekvation påstår att vänsterledet och högerledet har samma värde.')),
        li('x = 3 är en lösning om påståendet stämmer för x = 3',
           p(r'Till exempel är \(x=3\) en lösning till \(2x+1=7\), eftersom båda leden blir 7. Ledens gemensamma '
             r'värde behöver varken vara 3 eller 0.')),
    ], 'Båda leden får samma värde när x ersätts med 3.')


def u_1_46(g):
    har(g, r'Lös ekvationen \(9-2x=-7\).')
    return _byt(g, rub(SAMMA, 'Subtrahera 9 från båda leden'), rub(KONTR, r'Kontroll: sätt in \(x=8\)'))


def u_1_48(g):
    har(g, 'Vilken ekvation har lösningen x = 5?')
    return enkel([
        li(r'Pröva \(x=5\) i varje ekvation',
           p(r'\(5+6=11\), \(3\cdot5=15\), \(14-5=9\) och \(\frac52=2{,}5\).')),
        li(r'Bara \(14-x=9\) stämmer', p('De andra ekvationerna har lösningarna 4, 4 respektive 10.')),
    ], r'\(14-x=9\)')


def u_1_107(g):
    har(g, 'En bowlinghall tar 60 kr i inträde och 45 kr per serie.')
    return enkel([
        li('Inträdet betalas en gång', p('60 kr ingår en gång, oavsett hur många serier Samir spelar.')),
        li('Serierna kostar 45 kr styck', mt(r'45x')),
        li('Totalt 330 kr', mt(r'60+45x=330'), p(r'Ekvationen ger \(45x=270\) och \(x=6\).')),
    ], r'\(60+45x=330\)', ledtrad='Vilken del av priset beror på hur många serier Samir spelar?')


def u_1_113(g):
    har(g, 'Klara skriver 4(x − 3) = 20')
    return ers(g, _=[rub(MULT, r'Fyran multipliceras med både \(x\) och \(-3\)')])


def u_1_115(g):
    har(g, r'Lös ekvationen \(5-3x=20\).')
    return enkel([
        li('Subtrahera 5 från båda leden', mt(r'-3x=15')),
        li(r'Dela med \(-3\)', mt(r'x=-5')),
        li(r'Kontroll: sätt in \(x=-5\)', mt(r'5-3\cdot(-5)=5+15=20')),
    ], r'\(x=-5\)')


def u_1_178(g):
    har(g, 'Tre elever löser ekvationen')
    return enkel([
        li('Multiplicera in 4', mt(r'8x-12=3x+7')),
        li(r'Subtrahera \(3x\) och addera 12', mt(r'5x=19'), mt(r'x=\frac{19}5')),
        li('Bens svar går att avvisa direkt',
           p(r'Med \(x=1\) blir vänsterledet \(4(2-3)=-4\) och högerledet \(3+7=10\).')),
        li('Ett möjligt fel bakom Cias svar',
           p(r'Från \(5x=19\) kan Cia ha delat vänsterledet med 5 men högerledet med \(-5\). Då görs inte samma '
             'sak i båda leden.')),
    ], r'a) Alva har rätt, \(x=\frac{19}5\). b) Till exempel att Cia delade leden med olika tal, 5 och −5.')


def u_1_179(g):
    har(g, r'Lös ekvationen \(7x+16=51\).')
    return _byt(g, rub(SAMMA, 'Subtrahera 16 från båda leden'))


def u_1_184(g):
    har(g, 'Ekvationen 6x + 8 = 32 ska lösas.')
    return dict(s=ers(g, _=[rub(SAMMA, 'Subtrahera 8 från båda leden'),
                            ('<p>Subtrahera 8 i båda leden.</p>', '')])['s'].replace(PIL, RAD))


def u_1_200(g):
    har(g, 'Daniel löser 3x + 6 = 18 genom att skriva x + 2 = 6.')
    alt = []
    for a in g['alternativ']:
        a = dict(a)
        assert a['txt'].startswith('Eleven har ')
        a['txt'] = 'Daniel har ' + a['txt'][len('Eleven har '):]
        alt.append(a)
    return enkel([
        li('Jämför varje term före och efter', p(r'\(3x\) blir \(x\), 6 blir 2 och 18 blir 6.')),
        li('Varje term har delats med 3', mt(r'\frac{3x}3+\frac63=\frac{18}3')),
    ], 'Daniel har dividerat alla termer med 3.', alternativ=alt)


def u_1_268(g):
    har(g, r'Lös ekvationen \(\frac{x}{4}=7\).')
    return _byt(g, rub(SAMMA, 'Multiplicera båda leden med 4'))


def u_1_274(g):
    har(g, 'Lovisa vill lösa 3x + 5 = 3x + 8.')
    return enkel([
        li(r'Subtrahera \(3x\) från båda leden', mt(r'5=8')),
        li('Likheten 5 = 8 är alltid falsk', p('Inget x kan göra den sann, så ekvationen saknar lösning.')),
    ], 'Ingen lösning, eftersom omskrivningen ger 5 = 8.')


def u_1_940(g):
    har(g, r'Lös ekvationen \(x+7=12\).')
    return _byt(g, rub(SAMMA, 'Subtrahera 7 från båda leden'))


def u_1_941(g):
    har(g, r'Lös ekvationen \(x-4=9\).')
    return _byt(g, rub(SAMMA, 'Addera 4 till båda leden'))


def u_1_942(g):
    har(g, r'Lös ekvationen \(3x=21\).')
    return _byt(g, rub(SAMMA, 'Dela båda leden med 3'))


def u_1_943(g):
    har(g, r'Lös ekvationen \(\frac{x}{2}=6\).')
    return _byt(g, rub(SAMMA, 'Multiplicera båda leden med 2'))


def u_1_944(g):
    har(g, r'Lös ekvationen \(2x+1=9\).')
    return _byt(g, rub(SAMMA, 'Subtrahera 1 och dela med 2'))


def u_1_945(g):
    har(g, r'Lös ekvationen \(5x-3=12\).')
    return _byt(g, rub(SAMMA, 'Addera 3 och dela med 5'))


def u_1_946(g):
    har(g, 'Vilken ekvation beskriver ”ett tal plus 6 är 15”')
    return enkel([
        li('Översätt orden ett i taget', p('”Ett tal” är x, ”plus 6” är + 6 och ”är 15” är = 15.')),
        li('Sätt ihop', mt(r'x+6=15')),
    ], r'\(x+6=15\)')


# Lösa enkla ekvationer.

def u_1_1056(g):
    har(g, r'Lös ekvationen \(6x=42\).')
    return enkel([
        li(r'x är multiplicerat med 6: dela båda leden med 6', mt(r'x=\frac{42}6=7')),
        li(r'Kontroll: sätt in \(x=7\)', mt(r'6\cdot7=42')),
    ], r'\(x=7\)', ledtrad='Vilket tal är x multiplicerat med? Gör det motsatta i båda leden.')


def u_1_1057(g):
    har(g, r'Lös ekvationen \(\frac{x}{4}=6\).')
    return enkel([
        li('x är delat med 4: multiplicera båda leden med 4', mt(r'x=4\cdot6=24')),
        li(r'Kontroll: sätt in \(x=24\)', mt(r'\frac{24}4=6')),
    ], r'\(x=24\)', ledtrad='Om en fjärdedel av x är 6, hur stort är då hela x?')


def u_1_1058(g):
    har(g, r'Lös ekvationen \(2x-5=11\).')
    return enkel([
        li('Addera 5 till båda leden', mt(r'2x=16')),
        li('Dela båda leden med 2', mt(r'x=8')),
        li(r'Kontroll: sätt in \(x=8\)', mt(r'2\cdot8-5=11')),
    ], r'\(x=8\)', ledtrad='Vilket värde måste 2x ha innan 5 dras bort?')


def u_1_1061(g):
    har(g, r'Lös ekvationen \(7-x=3\).')
    return enkel([
        li(r'Addera \(x\) till båda leden, så blir x-termen positiv', mt(r'7=3+x')),
        li('Subtrahera 3 från båda leden', mt(r'4=x')),
        li(r'Kontroll: sätt in \(x=4\)', mt(r'7-4=3')),
    ], r'\(x=4\)', ledtrad='Vilket tal ska dras från 7 för att det ska bli 3?')


def u_1_1062(g):
    har(g, r'Lös ekvationen \(0{,}5x+2=9\).')
    return enkel([
        li('Subtrahera 2 från båda leden', mt(r'0{,}5x=7')),
        li(r'\(0{,}5x\) är hälften av x: multiplicera båda leden med 2', mt(r'x=14')),
        li(r'Kontroll: sätt in \(x=14\)', mt(r'0{,}5\cdot14+2=7+2=9')),
    ], r'\(x=14\)', ledtrad='Ta bort 2 först. Om hälften av x är 7, vad är då x?')


def u_1_1117(g):
    har(g, r'Bestäm konstanten \(a\) så att \(x=3\) är en lösning')
    return enkel([
        li(r'En lösning gör leden lika: sätt in \(x=3\)', mt(r'3a-7=6+a')),
        li(r'Subtrahera \(a\) och addera 7', mt(r'2a=13'), mt(r'a=6{,}5')),
        li('Båda leden blir 12,5', mt(r'6{,}5\cdot3-7=12{,}5'), mt(r'2\cdot3+6{,}5=12{,}5')),
    ], r'\(a=6{,}5\)')


def u_1_1118(g):
    har(g, r'För vilket värde på konstanten \(a\) saknar ekvationen')
    return enkel([
        li('Samla x-termerna i vänsterledet och talen i högerledet', mt(r'ax-5x=-2-3'), mt(r'(a-5)x=-5')),
        li(r'Om \(a\ne5\) går det att dela med \(a-5\)', mt(r'x=\frac{-5}{a-5}'),
           p('Då finns en lösning.')),
        li(r'Om \(a=5\) blir vänsterledet alltid 0', mt(r'0\cdot x=-5'),
           p(r'Det betyder \(0=-5\), som aldrig stämmer. Ekvationen saknar lösning.')),
        li('Grafiskt: båda linjerna har lutningen 5', p(r'Linjerna \(y=5x+3\) och \(y=5x-2\) är parallella och skär aldrig varandra.')),
    ], r'\(a=5\)')


def u_1_1125(g):
    har(g, 'Hälften av ett tal plus en tredjedel av talet plus en fjärdedel av talet')
    return enkel([
        li('Kalla talet x och teckna ekvationen', mt(r'\frac x2+\frac x3+\frac x4=x+26')),
        li('Skriv vänsterledet som tolftedelar', mt(r'\frac{6x+4x+3x}{12}=\frac{13x}{12}')),
        li(r'Subtrahera x från båda leden', mt(r'\frac{13x}{12}-\frac{12x}{12}=26'), mt(r'\frac x{12}=26')),
        li('Multiplicera med 12', mt(r'x=312')),
        li('Kontroll med 312', mt(r'156+104+78=338'), mt(r'312+26=338')),
    ], '312')


def u_1_1520(g):
    har(g, 'Vågen är i jämvikt. Alla paket väger lika mycket')
    return _byt(g, rub(SAMMA, 'Ta bort 1 kg från båda sidor och dela med 3'))


def u_1_1521(g):
    har(g, 'Rektangeln har omkretsen 34 cm.')
    return _byt(g, rub(SAMMA, 'Subtrahera 12 och dela med 2'))


def u_1_1522(g):
    har(g, r'Vinklarna i triangeln är \(x\), \(2x\) och 60°.')
    return _byt(g, rub(SAMMA, r'Samla x-termerna, subtrahera 60 och dela med 3'))


def u_1_1523(g):
    har(g, 'Det finns paket på båda sidor av vågen')
    return _byt(g, rub('Samla variabeltermerna för sig och konstanterna för sig',
                       'Ta bort ett paket och 3 kg från båda sidor, dela med 3'))


def u_1_1524(g):
    har(g, 'Lina tänker på ett tal.')
    d = _byt(g, rub(KALLA, 'Kalla Linas tal x: gånger 3, plus 5 blir 50'),
             rub(SAMMA, 'Gå baklänges: subtrahera 5 och dela med 3'))
    d['t'] = _t(g, ('Hon multiplicerar det', 'Lina multiplicerar det'), ('Då får hon 50.', 'Då får Lina 50.'))
    return d


def u_1_1525(g):
    har(g, 'Ett gym tar 250 kr i startavgift och 99 kr per månad.')
    d = _byt(g, rub(KALLA, r'Kalla antalet månader x: startavgiften plus \(99x\)'),
             rub(SAMMA, 'Subtrahera 250 och dela med 99'))
    d['t'] = _t(g, ('har hon varit medlem', 'har Emma varit medlem'))
    return d


def u_1_1526(g):
    har(g, r'Lös ekvationen \(2(x+5)=48\).')
    return _byt(g, rub(MULT, r'Multiplicera in 2 i \(x+5\)'), rub(SAMMA, 'Subtrahera 10 och dela med 2'))


def u_1_1527(g):
    har(g, r'Lös ekvationen \(\frac x3+4=10\).')
    return _byt(g, rub(SAMMA, 'Subtrahera 4 från båda leden'),
                rub('Multiplicera båda leden med nämnaren', 'Multiplicera båda leden med 3'))


def u_1_1528(g):
    har(g, 'Elias löser en ekvation så här')
    assert g['t'].count('Elevens lösning') == 3
    return enkel([
        li('Addera 7 till båda leden, inte subtrahera', mt(r'4x-7+7=13+7'), mt(r'4x=20')),
        li('Dela med 4', mt(r'x=5')),
    ], r'Steget till \(4x=6\): man ska addera 7, inte subtrahera.',
        t=g['t'].replace('Elevens lösning', 'Elias lösning'))


def u_1_1529(g):
    har(g, 'Mamma är tre gånger så gammal som Liv.')
    return _byt(g, rub(KALLA, r'Kalla Livs ålder x, så är mamma \(3x\) år'),
                rub(SAMMA, 'Samla x-termerna och dela med 4'))


def u_1_1530(g):
    har(g, 'En rektangel är 5 cm längre än den är bred.')
    return dict(s=ers(g, _=[rub(MULT, 'Multiplicera in 2, subtrahera 10 och dela med 4'),
                            (r'\[4x+10=90\quad\Rightarrow\quad x=20\]',
                             r'\[4x+10=90' + RAD + r'4x=80' + RAD + r'x=20\]')])['s'])


def u_1_1531(g):
    har(g, r'Lös ekvationen \(0{,}4x-1{,}2=2{,}6\).')
    return _byt(g, rub(SAMMA, 'Addera 1,2 till båda leden'))


def u_1_1563(g):
    har(g, 'En pappa är tre gånger så gammal som sin dotter.')
    return dict(t=_t(g, ('Om 21 år är han dubbelt så gammal som hon.',
                         'Om 21 år är pappan dubbelt så gammal som dottern.')))


# Delkort och kort som hade samma ledtråd.

def u_1_1623(g):
    har(g, r'd) \(8-2x=20\)')
    return lt_delar(g, a='Vilket tal läggs till x? Ta bort det från båda leden.',
                    b='Hur många fyror går det på 28? Dela båda leden med samma tal.',
                    c='Vad ska bort först, minus 5 eller gånger 3?',
                    d=r'Ta bort 8 först. Vilket tecken har talet framför \(x\)?')


def u_1_1624(g):
    har(g, r'b) \(5x+3=-12\)')
    return lt_delar(g, a='Vilket tal dras från x? Lägg tillbaka det i båda leden.',
                    b='Ta bort 3 från båda leden. Blir högerledet positivt eller negativt?')


def u_1_1625(g):
    har(g, r'Lös ekvationen \(6x-7=29\).')
    return dict(ledtrad=p('Vilket värde måste 6x ha innan 7 dras bort?'))


def u_1_1626(g):
    har(g, r'c) \(\frac{2x}{5}-1=7\)')
    return lt_delar(g, a='Om en tredjedel av x är 5, hur stort är då x?',
                    b='Ta bort 3 från båda leden. Vad är x om en fjärdedel av x är 4?',
                    c=r'Ta bort \(-1\) först. Vad blir \(2x\) när nämnaren 5 tas bort?')


def u_1_1627(g):
    har(g, r'c) \(-14=10-3x\)')
    return lt_delar(g, a='Här står x i högerledet. Vilket tal är x multiplicerat med?',
                    b='Ta bort 4 från båda leden. Hur många x blir då 18?',
                    c=r'Ta bort 10 från båda leden. Vad händer när du delar med \(-3\)?')


def u_1_1628(g):
    har(g, r'd) \(11-\frac{3x}{4}=2\)')
    return lt_delar(g, a=r'Dela med 7. Vilket tecken får kvoten när \(-35\) delas med 7?',
                    b=r'Ta bort 9 från båda leden. Dela sedan med \(-2\).',
                    c='Lägg till 4 i båda leden. Om en sjättedel av x är 3, vad är x?',
                    d=r'Ta bort 11 först. Hur blir du sedan av med \(-\frac34\)?')


def u_1_1629(g):
    har(g, r'Lös ekvationen \(9+x=3\).')
    return dict(ledtrad=p('Ta bort 9 från båda leden. Svaret får gärna vara negativt.'))


def u_1_1630(g):
    har(g, r'b) \(40-5t=15\)')
    return lt_delar(g, a='Ta bort 13 från båda leden. Hur många t blir då 18?',
                    b=r'Ta bort 40 från båda leden. Dela sedan med talet framför t, \(-5\).')


def u_1_1724(g):
    har(g, r'\(5{,}12+\square+3{,}38=11{,}70\)')
    return dict(ledtrad=p('Hundradelarna 0,12 och 0,38 blir tillsammans 0,50. Hur mycket fattas sedan upp till 11,70?'))


def u_1_1726(g):
    har(g, r'\(0{,}25+\square+0{,}36=4{,}00\)')
    return dict(ledtrad=p('Lägg ihop 0,25 och 0,36. Hur mycket fattas upp till 4?'))


def u_1_1733(g):
    har(g, r'\(7{,}06+\square+4{,}44=14{,}80\)')
    return dict(ledtrad=p('7,06 och 4,44 blir ett jämnt tal med en decimal. Hur mycket fattas upp till 14,80?'))


def u_1_1737(g):
    har(g, r'\(6{,}40+\square+2{,}75=13{,}00\)')
    return dict(ledtrad=p('Räkna 6,40 + 2,75 först. Vilket tal ska läggas till för att det ska bli 13?'))



def u_1_1868(g):
    har(g, r'Vilket av talen är en lösning till ekvationen')
    assert g['s'].count(r'\qquad') == 2
    return dict(s=g['s'].replace(r'\qquad', RAD))

ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
