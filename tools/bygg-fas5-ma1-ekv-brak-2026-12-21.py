r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `ekv_brak` (2026-12-21).

Ändringar:
- Facit som var punktlistor utan rubriker får steglistor. Mallrubrikerna ”Multiplicera båda leden med nämnaren”, ”Gör
  samma sak i båda leden”, ”Ersätt variabeln med talet och räkna” och den långa regeln om att förlänga och förkorta byts
  mot rubriker som säger vilket tal som används i just den ekvationen.
- Delade ledtrådar (1.1348/1.1351/1.1360, 1.1349/1.1350 och 1.1587/1.1613) byts mot egna.
- ”han”, ”hon” blir namnen i 1.1354, 1.1362 och 1.1765, även i alternativen i 1.1362.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-ekv-brak-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'ekv_brak'
NAMNAREN = 'Multiplicera båda leden med nämnaren'
SAMMA = 'Gör samma sak i båda leden'
ERSATT = 'Ersätt variabeln med talet och räkna'
FORL = 'Förläng eller förkorta: multiplicera eller dividera täljare och nämnare med samma tal'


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


RAD = r'\]</div><div class="facit-matte">\['


def _rader(s):
    for m in re.finditer(r'\\qquad', s):
        fore = s[:m.start()]
        assert fore.rfind(r'\[') > fore.rfind(r'\]'), 'qquad utanför display-matematik'
    return re.sub(r',?\\qquad\s*', lambda _: RAD, s)


# Ekvationer med tal i nämnaren.

def u_1_40(g):
    har(g, r'Lös ekvationen \(-2x/3+1=x/4+5/2\).')
    return enkel([
        li('12 är delbart med 3, 4 och 2: multiplicera alla termer med 12',
           p(r'\(12\cdot\frac{2x}3=8x\), \(12\cdot\frac x4=3x\) och \(12\cdot\frac52=30\).'), mt(r'-8x+12=3x+30')),
        li(r'Subtrahera \(3x\) och 12 från båda leden', mt(r'-11x=18')),
        li(r'Dela med \(-11\)', mt(r'x=-\frac{18}{11}')),
        li(r'Båda leden blir \(\frac{23}{11}\)',
           mt(r'\text{VL}=-\frac23\cdot\left(-\frac{18}{11}\right)+1'), mt(r'=\frac{12}{11}+1=\frac{23}{11}'),
           mt(r'\text{HL}=\frac14\cdot\left(-\frac{18}{11}\right)+\frac52'), mt(r'=-\frac9{22}+\frac{55}{22}'),
           mt(r'=\frac{46}{22}=\frac{23}{11}')),
    ], r'\(x=-\frac{18}{11}\)')


def u_1_109(g):
    har(g, r'Lös ekvationen \((x-2)/5=3\).')
    return enkel([
        li('Hela täljaren delas med 5: multiplicera båda leden med 5', mt(r'x-2=15')),
        li('Addera 2 till båda leden', mt(r'x=17')),
        li(r'Sätt in \(x=17\)', mt(r'\frac{17-2}5=\frac{15}5=3')),
    ], r'\(x=17\)')


def u_1_112(g):
    har(g, r'Lös ekvationen \((5x+1)/6=(2x+5)/3\).')
    return enkel([
        li('6 tar bort båda nämnarna; högerledet får faktorn 2', mt(r'5x+1=2(2x+5)')),
        li('Multiplicera in 2', mt(r'5x+1=4x+10')),
        li(r'Subtrahera \(4x\) och 1 från båda leden', mt(r'x=9')),
        li(r'Båda leden blir \(\frac{23}3\)', mt(r'\frac{5\cdot9+1}6=\frac{46}6=\frac{23}3'),
           mt(r'\frac{2\cdot9+5}3=\frac{23}3')),
    ], r'\(x=9\)')


def u_1_189(g):
    har(g, r'Lös ekvationen \(\frac{2x+1}{4}=6\).')
    return enkel([
        li('Multiplicera båda leden med 4; hela täljaren blir kvar', mt(r'2x+1=24')),
        li('Subtrahera 1 och dela med 2', mt(r'2x=23'), mt(r'x=11{,}5')),
        li(r'Sätt in \(x=11{,}5\)', mt(r'\frac{23+1}4=6')),
    ], r'\(x=11{,}5\)')


def u_1_269(g):
    har(g, r'Lös ekvationen \(\frac{x}{3}+5=11\).')
    return enkel([
        li('Subtrahera 5 från båda leden', mt(r'\frac x3=6')),
        li('Multiplicera båda leden med 3', mt(r'x=18')),
        li(r'Sätt in \(x=18\)', mt(r'\frac{18}3+5=11')),
    ], r'\(x=18\)')


def u_1_271(g):
    har(g, r'Lös ekvationen \(\frac{x}{2}-\frac{x}{5}=9\).')
    return enkel([
        li('10 är delbart med både 2 och 5: multiplicera alla termer med 10',
           mt(r'10\cdot\frac x2-10\cdot\frac x5=10\cdot9'), mt(r'5x-2x=90')),
        li('Samla x-termerna och dela med 3', mt(r'3x=90'), mt(r'x=30')),
        li(r'Sätt in \(x=30\)', mt(r'\frac{30}2-\frac{30}5=15-6=9')),
    ], r'\(x=30\)')


def u_1_272(g):
    har(g, r'Lös ekvationen \(\frac{x-2}{3}+\frac{x+1}{2}=7\).')
    return enkel([
        li('Multiplicera alla termer med 6; täljarna behåller sina parenteser', mt(r'2(x-2)+3(x+1)=42')),
        li('Multiplicera in och samla', mt(r'2x-4+3x+3=42'), mt(r'5x-1=42')),
        li('Addera 1 och dela med 5', mt(r'5x=43'), mt(r'x=\frac{43}5=8{,}6')),
        li(r'Sätt in \(x=8{,}6\)', mt(r'\frac{6{,}6}3+\frac{9{,}6}2=2{,}2+4{,}8=7')),
    ], r'\(x=8{,}6\)')


def u_1_1092(g):
    har(g, r'Lös ekvationen \(\frac{x}{5}+3=\frac{x}{2}\).')
    return enkel([
        li('10 är delbart med 5 och 2: multiplicera alla termer med 10, även trean', mt(r'2x+30=5x')),
        li(r'Subtrahera \(2x\) från båda leden', mt(r'30=3x')),
        li('Dela med 3', mt(r'x=10')),
    ], r'\(x=10\)')


def u_1_1093(g):
    har(g, r'Lös ekvationen \(\frac{x+4}{3}=\frac{x-2}{2}\).')
    return ers(g, _=[rub('Multiplicera båda leden med minsta gemensamma nämnaren',
                         'Multiplicera båda leden med 6; täljarna behåller sina parenteser'),
                     rub('Multiplicera in faktorn i varje term i parentesen', 'Multiplicera in 2 och 3'),
                     rub('Samla variabeltermerna för sig och konstanterna för sig',
                         r'Subtrahera \(2x\) och addera 6 i båda leden')])


def u_1_1094(g):
    har(g, 'En tredjedel av en prispott plus en fjärdedel av samma prispott är 420 kr.')
    return enkel([
        li('Kalla prispotten x kr', mt(r'\frac x3+\frac x4=420')),
        li('12 är delbart med 3 och 4: multiplicera alla termer med 12', mt(r'4x+3x=5040'), mt(r'7x=5040')),
        li('Dela med 7', mt(r'x=720')),
        li('En tredjedel och en fjärdedel av 720 kr', mt(r'240+180=420')),
    ], '720 kr')


def u_1_1095(g):
    har(g, r'Theo löser \(\frac{x}{3}+2=5\)')
    return enkel([
        li('Alla termer i båda leden multipliceras med 3, även tvåan', mt(r'3\cdot\frac x3+3\cdot2=3\cdot5'),
           mt(r'x+6=15')),
        li('Theo glömde tvåan', p(r'Theo skrev \(x+2=15\). Med rätt ekvation blir \(x=9\).')),
    ], 'Tvåan har inte multiplicerats med 3. Rätt är x + 6 = 15.')


def u_1_1096(g):
    har(g, r'Beräkna värdet av \(\frac{x}{4}+\frac{2x}{3}\) när \(x=12\).')
    return ers(g, _=[rub(ERSATT, r'Sätt in 12 i båda bråken')])


def u_1_1097(g):
    har(g, r'Vilket uttryck är lika med \(\frac{x}{3}+\frac{x}{6}\)?')
    return enkel([
        li('Förläng tredjedelarna till sjättedelar', mt(r'\frac x3=\frac{2x}6')),
        li('Addera täljarna och förkorta med 3', mt(r'\frac{2x}6+\frac x6=\frac{3x}6=\frac x2')),
    ], r'\(\frac{x}{2}\)')


def u_1_1099(g):
    har(g, r'Beräkna \(\frac{a+b}{2}-\frac{a}{4}\) när \(a=8\) och \(b=6\).')
    return ers(g, _=[rub(ERSATT, r'Sätt in \(a=8\) och \(b=6\)')])


def u_1_1100(g):
    har(g, 'Hälften av ett tal x minskat med en femtedel av samma tal.')
    return enkel([
        li('Teckna hälften minus en femtedel', mt(r'\frac x2-\frac x5')),
        li('Skriv båda som tiondelar och subtrahera täljarna', mt(r'\frac{5x}{10}-\frac{2x}{10}=\frac{3x}{10}')),
    ], r'\(\frac{3x}{10}\)')


def u_1_1111(g):
    har(g, r'\frac x3+\frac x4=14')
    return enkel([
        li('12 är delbart med 3 och 4: multiplicera alla termer med 12', mt(r'4x+3x=168')),
        li('Samla x-termerna och dela med 7', mt(r'7x=168'), mt(r'x=24')),
        li(r'Sätt in \(x=24\)', mt(r'\frac{24}3+\frac{24}4=8+6=14')),
    ], r'\(x=24\)')


def u_1_1112(g):
    har(g, r'\frac{2x-1}{5}=\frac{x+4}{3}')
    return enkel([
        li('Multiplicera båda leden med 15; täljarna behåller sina parenteser', mt(r'3(2x-1)=5(x+4)')),
        li('Multiplicera in 3 och 5', mt(r'6x-3=5x+20')),
        li(r'Subtrahera \(5x\) och addera 3', mt(r'x=23')),
        li('Båda leden blir 9', mt(r'\frac{45}5=9'), mt(r'\frac{27}3=9')),
    ], r'\(x=23\)')


def u_1_1113(g):
    har(g, 'En pool kan fyllas med en stor slang på 6 timmar')
    return enkel([
        li('Hur stor del av poolen varje slang fyller på en timme',
           p(r'Den stora slangen fyller \(\frac16\) och den lilla \(\frac19\) av poolen.')),
        li('På t timmar fyller de tillsammans hela poolen', mt(r'\frac t6+\frac t9=1')),
        li('18 är delbart med 6 och 9: multiplicera med 18', mt(r'3t+2t=18'), mt(r'5t=18'), mt(r't=3{,}6')),
        li('Rimligt: kortare än 6 h men mer än hälften av 6 h',
           p('Den lilla slangen är långsammare än den stora, så tiden blir längre än 3 h. 0,6 h är 36 min.')),
    ], '3,6 timmar, alltså 3 h 36 min')


def u_1_1122(g):
    har(g, 'En bil kör till en stuga med medelhastigheten 90 km/h')
    return enkel([
        li(r'Kalla sträckan \(d\) km och räkna ut tiderna',
           p(r'Tiden dit är \(\frac d{90}\) h och tiden hem \(\frac d{60}\) h.')),
        li('Medelhastighet: total sträcka delad med total tid', mt(r'v=\frac{2d}{\frac d{90}+\frac d{60}}')),
        li('Förläng nämnarens bråk till 180-delar', mt(r'\frac d{90}+\frac d{60}=\frac{2d}{180}+\frac{3d}{180}'),
           mt(r'=\frac{5d}{180}=\frac d{36}')),
        li('Dela 2d med nämnaren', mt(r'v=2d\cdot\frac{36}d=72')),
        li('Pröva med 180 km', p('Dit tar 2 h och hem 3 h: 360 km på 5 h är 72 km/h. Svaret är inte 75 km/h, '
                                 'eftersom bilen kör längre tid med den lägre hastigheten.')),
    ], '72 km/h')


def u_1_1123(g):
    har(g, r'\frac{x+2}{4}-\frac{x-1}{6}=1')
    return enkel([
        li('Multiplicera alla termer med 12; täljarna behåller sina parenteser', mt(r'3(x+2)-2(x-1)=12')),
        li(r'Multiplicera in 3 och \(-2\)', mt(r'3x+6-2x+2=12'), mt(r'x+8=12')),
        li('Subtrahera 8', mt(r'x=4')),
        li(r'Sätt in \(x=4\)', mt(r'\frac64-\frac36=1{,}5-0{,}5=1')),
    ], r'\(x=4\)')


def u_1_1127(g):
    har(g, r'Förenkla uttrycket \(\frac{3x}{9}\).')
    return ers(g, _=[rub(FORL, 'Förkorta med 3: dela täljare och nämnare med 3')])


def u_1_1129(g):
    har(g, r'Förenkla uttrycket \(\frac{5x}{6}-\frac{x}{3}\).')
    return enkel([
        li('Förläng tredjedelarna till sjättedelar', mt(r'\frac x3=\frac{2x}6')),
        li('Subtrahera täljarna', mt(r'\frac{5x}6-\frac{2x}6=\frac{3x}6')),
        li('Förkorta med 3', mt(r'\frac{3x}6=\frac x2')),
    ], r'\(\frac{x}{2}\)')


def u_1_1133(g):
    har(g, r'Förenkla uttrycket \(-\frac{x}{3}+\frac{x}{6}\).')
    return enkel([
        li('Förläng tredjedelarna till sjättedelar och behåll minustecknet', mt(r'-\frac x3=-\frac{2x}6')),
        li('Räkna med täljarna', mt(r'\frac{-2x+x}6=-\frac x6')),
    ], r'\(-\frac{x}{6}\)')


def u_1_1346(g):
    har(g, r'Lös ekvationen \(\frac{x}{7}=3\).')
    return ers(g, _=[rub(NAMNAREN, 'Multiplicera båda leden med 7')])


def u_1_1347(g):
    har(g, r'Lös ekvationen \(\frac{x}{5}-2=1\).')
    return ers(g, _=[rub(SAMMA, 'Addera 2 till båda leden'), rub(NAMNAREN, 'Multiplicera båda leden med 5')])


def u_1_1348(g):
    har(g, r'Lös ekvationen \(\frac{2x}{3}=8\).')
    return dict(ers(g, _=[rub(NAMNAREN, 'Multiplicera båda leden med 3')]),
                ledtrad=p(r'Ta först bort nämnaren 3. Hur många x blir det sedan?'))


def u_1_1349(g):
    har(g, r'Lös ekvationen \(\frac{x+3}{2}=7\).')
    return dict(ers(g, _=[rub(NAMNAREN, 'Multiplicera båda leden med 2; hela täljaren blir kvar'),
                          rub(SAMMA, 'Subtrahera 3 från båda leden')]),
                ledtrad=p(r'Hela \(x+3\) är delat med 2. Vad blir \(x+3\) om du tar bort divisionen?'))


def u_1_1350(g):
    har(g, r'Det ger ekvationen \(\frac{x+10}{2}=8\).')
    return dict(ers(g, _=[rub(NAMNAREN, 'Två tal med medelvärdet 8 har summan 16'),
                          rub(SAMMA, 'Subtrahera 10 från båda leden')]),
                ledtrad=p('Vad måste x och 10 vara tillsammans om deras medelvärde är 8?'))


def u_1_1351(g):
    har(g, r'Tre vänner delar lika på en restaurangnota på x kr.')
    return dict(ers(g, _=[rub(NAMNAREN, 'Hela notan är tre gånger det var och en betalar')]),
                ledtrad=p('Om var och en betalar 145 kr, vad betalar de tre tillsammans?'))


def u_1_1354(g):
    har(g, 'Malin vill bli av med nämnaren')
    alt = []
    for a in g['alternativ']:
        a = dict(a)
        if a['txt'] == '5x + 5 = 20':
            a['kommentar'] = r'Täljaren x är redan delad med 5, så \(5\cdot\frac x5=x\), inte \(5x\).'
        alt.append(a)
    return dict(ers(g, _=[rub(NAMNAREN, r'Multiplicera alla tre termerna med 5'),
                          (r'\[5\cdot\frac x5+5\cdot1=5\cdot4\quad\Rightarrow\quad x+5=20\]',
                           r'\[5\cdot\frac x5+5\cdot1=5\cdot4\]</div><div class="facit-matte">\[x+5=20\]')]),
                t=_t(g, ('Vilken ekvation får hon?', 'Vilken ekvation får Malin?')), alternativ=alt)


def u_1_1355(g):
    har(g, 'En tredjedel av eleverna i en klass cyklar till skolan.')
    return ers(g, _=[rub(NAMNAREN, 'Tre delar med 9 elever i varje: multiplicera med 3')])


def u_1_1356(g):
    har(g, r'Beräkna värdet av \(\frac{x}{3}+\frac{x}{6}\) när \(x=12\).')
    return ers(g, _=[rub(ERSATT, r'Sätt in 12: en tredjedel och en sjättedel av 12')])


def u_1_1357(g):
    har(g, r'Förenkla \(\frac{6x}{3}\).')
    return ers(g, _=[rub(FORL, r'Dela koefficienten 6 med nämnaren 3')])


def u_1_1359(g):
    har(g, r'Lös ekvationen \(\frac{3x}{4}=9\).')
    return ers(g, _=[rub(NAMNAREN, 'Multiplicera båda leden med 4')])


def u_1_1360(g):
    har(g, r'Lös ekvationen \(\frac{x-1}{3}=4\).')
    return dict(ers(g, _=[rub(NAMNAREN, 'Multiplicera båda leden med 3; hela täljaren blir kvar'),
                          rub(SAMMA, 'Addera 1 till båda leden')]),
                ledtrad=p(r'Hela \(x-1\) är delat med 3. Vilken operation tar bort divisionen?'))


def u_1_1361(g):
    har(g, r'Det ger \(\frac{x}{2}+3=10\).')
    return ers(g, _=[rub(SAMMA, 'Subtrahera 3 från båda leden'), rub(NAMNAREN, 'Multiplicera båda leden med 2')])


def u_1_1362(g):
    har(g, r'Lova löser \(\frac{x}{4}=3\)')
    alt = []
    for a in g['alternativ']:
        a = dict(a)
        a['txt'] = re.sub(r'^Hon ', 'Lova ', a['txt'])
        alt.append(a)
    assert sum(a['txt'].startswith('Lova ') for a in alt) == 3
    return enkel([
        li('Motsatsen till att dela med 4 är att multiplicera med 4', mt(r'x=3\cdot4=12')),
        li(r'Lovas svar stämmer inte', mt(r'\frac{3/4}4=\frac3{16}'), p('Det är inte 3.')),
    ], r'Lova har dividerat med 4 i stället för att multiplicera. Rätt svar är \(x=12\).',
        t=_t(g, ('Vad har hon gjort fel?', 'Vad har Lova gjort fel?')), alternativ=alt)


def u_1_1363(g):
    har(g, 'Sara har cyklat en fjärdedel av vägen till sin mormor.')
    return ers(g, _=[rub('Kalla det okända talet x och ställ upp en ekvation',
                         'Kalla hela vägen x km: en fjärdedel är 3 km'),
                     rub(NAMNAREN, 'Multiplicera båda leden med 4')])


def u_1_1587(g):
    har(g, r'\frac{2x}{3}-\frac{x}{4}=-5')
    return dict(ledtrad=p(r'Vilket tal är delbart med både 3 och 4? Multiplicera alla termer med det.'))


def u_1_1765(g):
    har(g, 'Måns har fått ekvationen')
    return dict(t=_t(g, ('Han tittar', 'Måns tittar'), ('Hur ska han göra då?', 'Hur ska Måns göra då?')))


# Rader med \\qquad delas.

def u_1_1128(g):
    return dict(s=_rader(g['s']))


def u_1_1571(g):
    return dict(s=_rader(g['s']))


def u_1_1592(g):
    return dict(s=_rader(g['s']))


def u_1_1599(g):
    return dict(s=_rader(g['s']))


def u_1_1600(g):
    return dict(s=_rader(g['s']))


def u_1_1603(g):
    return dict(s=_rader(g['s']))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
