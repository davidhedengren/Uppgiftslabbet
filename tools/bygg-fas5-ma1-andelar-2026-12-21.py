r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `andelar` (2026-12-21).

Ändringar:
- Facit utan rubriker eller utan steg får steglistor med rubriker som säger vad som görs med uppgiftens tal.
- Mängdträningen 0.1290–0.1301 (byggd av tools/ma1-talrutin-2026-11-05.py) hade samma ledtråd i alla delar av ett slag
  och kontrollsteget ”Kontrollera genom att beräkna delen igen”. Varje del får en ledtråd med delens tal, och kontrollen
  säger vad som ska stämma. Rubrikerna med formeln står kvar.
- Delade ledtrådar mellan provvarianter (0.1106–0.1108, 0.1112–0.1114) och mellan 0.1363–0.1372 byts mot egna.
- Svarsinstruktionerna ”Svara A, B eller lika” (0.762), ”Svara Nora eller Sam” (0.808) och ”Svara ja eller nej” (0.814) flyttas till kgInstruktion, och
  ”arbetar han” i 0.812 heter ”arbetar restaurangägaren”.
- Låsta värden behålls: alternativen i 0.782.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-andelar-2026-12-21.py [--skriv]
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers, rub, lt_delar, sla_ihop  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'andelar'
FF = 'Förläng eller förkorta: multiplicera eller dividera täljare och nämnare med samma tal'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def u_0_759(g):
    har(g, 'I en låda finns 8 röda och 12 blå kulor.')
    return enkel([
        li('Det hela är alla kulor', mt(r'8+12=20')),
        li('Andelen röda är delen genom det hela', mt(r'\frac{8}{20}=\frac25'), p('Förkorta med 4.')),
    ], r'\(\frac25\)')


def u_0_761(g):
    har(g, '18 elever motsvarar 30 % av en grupp.')
    return enkel([
        li('10 % av gruppen är en tredjedel av 30 %', mt(r'18\div3=6\ \text{elever}')),
        li('Hela gruppen är 100 %, alltså tio gånger så många', mt(r'10\cdot6=60')),
        li(r'Det hela: \(\text{det hela}=\frac{\text{delen}}{\text{andelen}}\)', mt(r'\frac{18}{0{,}30}=60')),
    ], '60 elever.')


def u_0_762(g):
    har(g, 'Vilken klass hade störst andel godkända?')
    t = g['t'].replace('<p>Svara A, B eller lika.</p>', '')
    assert t != g['t']
    return enkel([
        li('Andelen godkända i klass A', mt(r'\frac{21}{28}=\frac34=0{,}75')),
        li('Andelen godkända i klass B', mt(r'\frac{24}{32}=\frac34=0{,}75')),
        li('Andelarna är lika', p('Båda bråken förkortas till tre fjärdedelar, fast antalen är olika.')),
    ], 'Andelarna är lika stora, 75 % i båda klasserna.', t=t, kgInstruktion='Svara A, B eller lika.')


def u_0_763(g):
    har(g, r'Av ungdomarna spelar 40 % fotboll.')
    return enkel([
        li(r'Antalet ungdomar: \(\frac5{12}\) av 360', mt(r'360\div12=30'), mt(r'5\cdot30=150')),
        li('40 % av ungdomarna, inte av alla medlemmar', mt(r'0{,}40\cdot150=60')),
    ], '60 medlemmar.')


def u_0_777(g):
    har(g, 'Skriv 0,45 som ett bråk i enklaste form.')
    return enkel([
        li('0,45 är 45 hundradelar', mt(r'0{,}45=\frac{45}{100}')),
        li('Förkorta med 5', mt(r'\frac{45}{100}=\frac{9}{20}')),
    ], r'\(\frac9{20}\)')


def u_0_779(g):
    har(g, r'av 240 böcker är faktaböcker.')
    return enkel([
        li('En åttondel av 240 böcker', mt(r'240\div8=30')),
        li('Tre åttondelar', mt(r'3\cdot30=90')),
    ], '90 böcker.')


def u_0_780(g):
    har(g, '42 personer motsvarar 35 % av alla deltagare.')
    return enkel([
        li('35 % är sju gånger 5 %', mt(r'42\div7=6\ \text{personer är }5\,\%')),
        li('100 % är tjugo gånger 5 %', mt(r'20\cdot6=120')),
        li('Kontroll', mt(r'0{,}35\cdot120=42')),
    ], '120 deltagare.')


def u_0_783(g):
    har(g, '60 % av eleverna går i årskurs 1.')
    return enkel([
        li('Elever i årskurs 1: 60 % av 250', mt(r'0{,}60\cdot250=150')),
        li('Två femtedelar av eleverna i årskurs 1', mt(r'150\div5=30'), mt(r'2\cdot30=60')),
    ], '60 elever.')


def u_0_784(g):
    har(g, r'När 24 liter fylls på är den fylld till')
    return enkel([
        li('Påfyllningen är en femtedel av tanken', mt(r'\frac45-\frac35=\frac15')),
        li('En femtedel är 24 liter', mt(r'5\cdot24=120\,\text{liter}')),
    ], '120 liter.')


def u_0_785(g):
    har(g, 'Det finns 320 biljetter till en föreställning.')
    return enkel([
        li('Sålt på förmiddagen: tre åttondelar av 320', mt(r'320\div8=40'), mt(r'3\cdot40=120')),
        li('Kvar efter förmiddagen', mt(r'320-120=200')),
        li('40 % av de 200 som är kvar säljs på eftermiddagen', mt(r'0{,}40\cdot200=80')),
        li('Kvar efter eftermiddagen', mt(r'200-80=120')),
    ], '120 biljetter.')


def u_0_806(g):
    har(g, 'Hur många promille är talet 0,0075?')
    return enkel([
        li(r'Promille betyder tusendelar: \(1\,‰=0{,}001\)', p('Antalet promille är talet gånger 1 000.')),
        li('Multiplicera med 1 000', mt(r'0{,}0075\cdot1000=7{,}5')),
    ], '7,5 ‰')


def u_0_807(g):
    har(g, 'Hur många procent är 54 ml av 12 liter?')
    return enkel([
        li('Skriv båda mängderna i milliliter', mt(r'12\,\text{liter}=12\,000\,\text{ml}')),
        li('Andelen är delen genom det hela', mt(r'\frac{54}{12\,000}=0{,}0045')),
        li('Skriv andelen i procent', mt(r'0{,}0045=0{,}45\,\%')),
    ], '0,45 %')


def u_0_808(g):
    har(g, 'Vem har högst räddningsandel?')
    t = g['t'].replace('<p>Svara <strong>Nora</strong> eller <strong>Sam</strong>.</p>', '')
    assert t != g['t']
    return enkel([
        li('Noras räddningsandel', mt(r'\frac{19}{43}\approx0{,}442=44{,}2\,\%')),
        li('Sams räddningsandel', mt(r'\frac{14}{27}\approx0{,}519=51{,}9\,\%')),
        li('Jämför andelarna, inte antalen',
           p('Nora har räddat fler straffar, men hon har också mött många fler. Sam räddar en större andel.')),
    ], 'Sam har högst räddningsandel.', t=t, kgInstruktion='Svara Nora eller Sam.')


def u_0_809(g):
    har(g, 'I vilken figur är den färgade andelen störst?')
    return enkel([
        li('Figur A: 5 av 10 lika stora rutor', mt(r'\frac{5}{10}=50\,\%')),
        li('Figur B: två och en halv fjärdedel', mt(r'\frac{2{,}5}{4}=0{,}625=62{,}5\,\%')),
    ], 'B')


def u_0_810(g):
    har(g, 'En detalj ska vara 72,0 mm lång')
    return enkel([
        li(r'Andelen är toleransen genom måttet', mt(r'\frac{0{,}3}{72{,}0}\approx0{,}004167')),
        li('Skriv andelen i procent', mt(r'0{,}004167\approx0{,}42\,\%')),
    ], '0,42 %')


def u_0_811(g):
    har(g, 'kasseras 14 av 320 tillverkade delar')
    return enkel([
        li('Andelen kasserade är delen genom det hela', mt(r'\frac{14}{320}=0{,}04375')),
        li('Skriv andelen i procent', mt(r'0{,}04375=4{,}375\,\%\approx4{,}4\,\%')),
    ], '4,4 %')


def u_0_812(g):
    har(g, 'arbetar han?')
    t = g['t'].replace('arbetar han?', 'arbetar restaurangägaren?')
    return enkel([
        li('Timmar per dag', p('Måndag–fredag 11–22 är 11 h, lördag 11–23 är 12 h och söndag 11–18 är 7 h.')),
        li('Timmar under veckan', mt(r'5\cdot11+12+7=74\,\text{h}')),
        li('Jämför med en arbetsvecka på 40 timmar', mt(r'\frac{74}{40}=1{,}85=185\,\%')),
    ], '185 %', t=t)


def u_0_813(g):
    har(g, 'På en verkstadsfaktura är arbetskostnaden 3 450 kr')
    return enkel([
        li('Det hela är beloppet före moms', mt(r'3\,450+6\,150=9\,600\,\text{kr}')),
        li('Arbetskostnadens andel', mt(r'\frac{3\,450}{9\,600}\approx0{,}359=35{,}9\,\%')),
    ], '35,9 %')


def u_0_814(g):
    har(g, 'Kan båda påståendena vara riktiga?')
    t = g['t'].replace('<p>Svara ja eller nej.</p>', '')
    assert t != g['t']
    return enkel([
        li('Jämför antalet arbetslösa', p('B har 120 arbetslösa ungdomar och A har 90. Det första påståendet stämmer.')),
        li('Jämför andelen arbetslösa',
           mt(r'\text{A: }\frac{90}{90+510}=\frac{90}{600}=15\,\%'),
           mt(r'\text{B: }\frac{120}{120+1\,080}=\frac{120}{1\,200}=10\,\%'),
           p('Arbetslösheten är högre i A. Det andra påståendet stämmer också.')),
    ], 'Ja. Det ena påståendet gäller antal och det andra andel.', t=t, kgInstruktion='Svara ja eller nej.')


def u_0_815(g):
    har(g, 'Du har 12 liter bensin och ska tillsätta olja')
    return enkel([
        li(r'Oljan är 3 % av hela blandningen, \(12+x\) liter', mt(r'\frac{x}{12+x}=0{,}03')),
        li(r'Lös ut \(x\)', mt(r'x=0{,}03(12+x)=0{,}36+0{,}03x'), mt(r'0{,}97x=0{,}36'),
           mt(r'x=\frac{0{,}36}{0{,}97}\approx0{,}3711\,\text{liter}')),
        li('1 liter = 10 dl', mt(r'0{,}3711\,\text{liter}\approx3{,}71\,\text{dl}')),
    ], '3,71 dl')


def u_0_816(g):
    har(g, 'En spellista innehåller 18 svenska och 42 engelska låtar.')
    return enkel([
        li(r'Både de svenska låtarna och hela listan ökar med \(x\)', mt(r'\frac{18+x}{60+x}=0{,}40')),
        li('Multiplicera bort nämnaren', mt(r'18+x=24+0{,}4x'), mt(r'0{,}6x=6'), mt(r'x=10')),
        li('Kontroll', mt(r'\frac{28}{70}=0{,}40')),
    ], '10 låtar.')


def u_0_817(g):
    har(g, 'Endast blå kulor tas bort.')
    return enkel([
        li(r'De röda är kvar, men det hela minskar med \(x\)', mt(r'\frac{30}{100-x}=0{,}40')),
        li('Multiplicera bort nämnaren', mt(r'30=40-0{,}4x'), mt(r'0{,}4x=10'), mt(r'x=25')),
        li('Kontroll', mt(r'\frac{30}{75}=0{,}40')),
    ], '25 blå kulor.')


def u_0_960(g):
    har(g, 'Batteriet laddas från 20 % till 85 %.')
    return enkel([
        li('Batteriet laddas 65 procentenheter', mt(r'85-20=65')),
        li('65 % av 4 000 mAh', mt(r'0{,}65\cdot4\,000=2\,600\,\text{mAh}')),
    ], '2 600 mAh')


def u_0_961(g):
    har(g, 'En tröja väger 240 g.')
    return dict(ledtrad=p('Hur många gram är 10 % av 240 g? Och hur många är 5 %?'))


def u_0_963(g):
    har(g, 'Resten svarade ”vet ej”.')
    return enkel([
        li('Andelen som svarade ”vet ej”', mt(r'100-58-30=12\,\%')),
        li('12 % av 400 personer', mt(r'0{,}12\cdot400=48')),
    ], '48 personer.')


def u_0_964(g):
    har(g, 'Lag A vann 17 av 25 matcher.')
    return enkel([
        li('Lag A:s andel', mt(r'\frac{17}{25}=\frac{68}{100}=68\,\%')),
        li('Lag B:s andel', mt(r'\frac{20}{30}=\frac23\approx66{,}7\,\%')),
        li('Jämför andelarna, inte antalen', p('Lag B vann fler matcher, men lag A vann en större andel.')),
    ], 'Lag A')


def u_0_965(g):
    har(g, 'En skola har 540 elever, och 45 % av dem är pojkar.')
    return enkel([
        li('Pojkar och flickor', mt(r'0{,}45\cdot540=243\ \text{pojkar}'), mt(r'540-243=297\ \text{flickor}')),
        li('Elever på teknikprogrammet', mt(r'\frac13\cdot243=81'), mt(r'\frac19\cdot297=33'), mt(r'81+33=114')),
        li('Andelen av alla elever', mt(r'\frac{114}{540}\approx0{,}211=21{,}1\,\%')),
    ], '21,1 %')


def u_0_966(g):
    har(g, 'I en hink finns 8 liter saltvatten.')
    return enkel([
        li('Saltet ändras inte när vatten tillsätts', mt(r'0{,}05\cdot8=0{,}4\,\text{liter salt}')),
        li('0,4 liter ska vara 2 % av den nya mängden', mt(r'\frac{0{,}4}{0{,}02}=20\,\text{liter}')),
        li('Tillsatt vatten', mt(r'20-8=12\,\text{liter}')),
    ], '12 liter.')


def u_0_967(g):
    har(g, '25 % av kvinnorna och 40 % av männen arbetar deltid.')
    return enkel([
        li('Tänk dig 100 anställda: 60 kvinnor och 40 män', mt(r'0{,}25\cdot60=15\ \text{kvinnor på deltid}'),
           mt(r'0{,}40\cdot40=16\ \text{män på deltid}')),
        li('Det hela är alla som arbetar deltid', mt(r'15+16=31')),
        li('Kvinnornas andel', mt(r'\frac{15}{31}\approx0{,}48=48\,\%'),
           p('Kvinnorna är fler bland de anställda men färre bland dem som arbetar deltid.')),
    ], '48 %')


def u_0_776(g):
    har(g, r'Skriv andelen \(\frac{7}{20}\) i procent.')
    return ers(g, _=[rub(FF, 'Förläng med 5 så att nämnaren blir 100')])


def u_0_1015(g):
    har(g, r'Skriv \(\frac35\) i procent.')
    return ers(g, _=[rub(FF, 'Förläng med 20 så att nämnaren blir 100')])


def u_0_956(g):
    har(g, 'I en påse finns 25 godisbitar')
    return dict(ledtrad=p('Hur många av 100 godisbitar skulle vara lakrits om andelen var densamma?'))


def u_0_1020(g):
    har(g, 'I elevrådet är 7 av 12 ledamöter flickor.')
    return enkel([
        li('Andelen flickor i elevrådet', mt(r'\frac{7}{12}\approx0{,}583=58{,}3\,\%')),
        li('Andelen flickor i klassrådet', mt(r'\frac{10}{18}\approx0{,}556=55{,}6\,\%')),
    ], 'i elevrådet')


def u_0_1021(g):
    har(g, 'En e-sportspelare har vunnit 45 av sina 60 matcher.')
    return enkel([
        li(r'Efter \(x\) vinster till: \(45+x\) vinster av \(60+x\) matcher', mt(r'\frac{45+x}{60+x}=0{,}8')),
        li('Multiplicera bort nämnaren', mt(r'45+x=48+0{,}8x'), mt(r'0{,}2x=3'), mt(r'x=15')),
        li('Kontroll', mt(r'\frac{60}{75}=0{,}8=80\,\%')),
    ], '15 matcher.')


def u_0_1022(g):
    har(g, '300 g av en blandning med 20 % socker')
    return enkel([
        li('Socker i varje blandning', mt(r'0{,}20\cdot300=60\,\text{g}'), mt(r'0{,}45\cdot200=90\,\text{g}')),
        li('Socker och massa i den nya blandningen', mt(r'60+90=150\,\text{g}'), mt(r'300+200=500\,\text{g}')),
        li('Andelen socker', mt(r'\frac{150}{500}=0{,}30=30\,\%'),
           p('Medelvärdet av 20 % och 45 % ger fel, eftersom blandningarna väger olika mycket.')),
    ], '30 %')


def u_0_1023(g):
    har(g, '2 % av befolkningen har sjukdomen.')
    return enkel([
        li('Tänk dig 10 000 personer', mt(r'0{,}02\cdot10\,000=200\ \text{sjuka}'), mt(r'10\,000-200=9\,800\ \text{friska}')),
        li('Positiva test', mt(r'0{,}90\cdot200=180\ \text{sjuka}'), mt(r'0{,}05\cdot9\,800=490\ \text{friska}'),
           mt(r'180+490=670')),
        li('Andelen sjuka bland de positiva', mt(r'\frac{180}{670}\approx0{,}27=27\,\%'),
           p('De friska är så många fler att de flesta positiva testen kommer från friska personer.')),
    ], '27 %')


def _procent_av(del_, hela, svar, lt):
    return enkel([
        li(r'Andel: \(\frac{\text{delen}}{\text{det hela}}\)', mt(rf'\frac{{{del_}}}{{{hela}}}={svar / 100:g}'.replace('.', '{,}'))),
        li('Skriv andelen i procent', mt(rf'{svar / 100:g}'.replace('.', '{,}') + rf'={svar}\,\%')),
    ], f'{svar} %', lt)


def u_0_1106(g):
    har(g, 'Hur många procent är 15 av 60?')
    return _procent_av(15, 60, 25, '15 är delen och 60 är det hela. Hur många gånger ryms 15 i 60?')


def u_0_1107(g):
    har(g, 'Hur många procent är 18 av 72?')
    return _procent_av(18, 72, 25, 'Dela 18 med 72. Vilken enkel andel blir det?')


def u_0_1108(g):
    har(g, 'Hur många procent är 21 av 140?')
    return _procent_av(21, 140, 15, 'Sätt 21 i täljaren och 140 i nämnaren. Förkorta med 7 först om du vill.')


def u_0_1112(g):
    har(g, 'En borrmaskin kostar 550 kr.')
    return dict(ledtrad=p('Hur många kronor är 10 % av 550 kr? Rabatten är dubbelt så stor.'))


def u_0_1113(g):
    har(g, 'En cykelhjälm kostar 800 kr.')
    return dict(ledtrad=p('Skriv 15 % i decimalform och multiplicera med hjälmens pris.'))


def u_0_1114(g):
    har(g, 'En jacka kostar 360 kr.')
    return dict(ledtrad=p('25 % är en fjärdedel. Hur mycket är en fjärdedel av 360 kr?'))


# --- Mängdträningen 0.1290–0.1301 -------------------------------------------------------------------------------------

def _dec(x):
    return str(x).replace('.', '{,}')


def _tal(x):
    return F(x.replace('{,}', '.'))


def _mangd_del(d):
    t = d['t']
    m = re.fullmatch(r'<p>Hur mycket är \\\(([\d{},]+)\\,\\%\\\) av \\\((\d+)\\\)\?</p>', t)
    if m:
        pr, hel = m[1], m[2]
        return [], rf'Skriv \({pr}\,\%\) i decimalform och multiplicera med {hel}.'
    m = re.fullmatch(r'<p>Hur många procent är \\\((\d+)\\\) av \\\((\d+)\\\)\?</p>', t)
    if m:
        return [], rf'Hur stor del av {m[2]} är {m[1]}? Skriv kvoten \(\frac{{{m[1]}}}{{{m[2]}}}\) i procent.'
    m = re.fullmatch(r'<p>\\\(([\d{},]+)\\,\\%\\\) av ett tal är \\\((\d+)\\\)\. Vilket är talet\?</p>', t)
    assert m, t
    pr, del_ = m[1], m[2]
    hela = _tal(del_) / (_tal(pr) / 100)
    assert hela.denominator == 1
    gammal = rub('Kontrollera genom att beräkna delen igen', f'Kontroll: {pr.replace("{,}", ",")} % av {hela} ska vara {del_}')
    return [gammal, ('<p>Den givna procenten av ditt tal ska bli den angivna delen.</p>', '')], \
        rf'\({pr}\,\%\) av talet är {del_}. Dividera {del_} med {pr} % skrivet i decimalform.'


def _mangd(g):
    assert g.get('spelDelar') and len(g['spelDelar']) == 3, g['id']
    byten, lt = {}, {}
    for d in g['spelDelar']:
        b, l = _mangd_del(d)
        if b:
            byten[d['etikett']] = b
        lt[d['etikett']] = l
    if byten:
        return sla_ihop(ers(g, **byten), lt_delar(g, **lt))
    return lt_delar(g, **lt)


for _n in range(1290, 1302):
    globals()[f'u_0_{_n}'] = _mangd


def _lt(**lt):
    return lambda g: lt_delar(g, **lt)


u_0_1368 = _lt(a='0,35 är 35 hundradelar. Hur många procent är det?',
               b='8 % är 8 hundradelar. Skriv 8 hundradelar som ett decimaltal.',
               c='1,2 är mer än en hel. Hur många hundradelar är 1,2?')
u_0_1369 = _lt(a='42 % är 42 hundradelar. Skriv det som ett decimaltal.',
               b='Hur många hundradelar är 0,075? Det kan bli ett tal med decimaler.')
u_0_1370 = _lt(a='Hur många gånger ryms 6 i 24? Vilken andel är det?',
               b=r'Skriv \(\frac{18}{40}\) som ett decimaltal och sedan i procent.',
               c=r'Förkorta \(\frac{7}{35}\) först. Vilken andel blir det?',
               d='45 är mer än 36. Blir svaret större eller mindre än 100 %?')
u_0_1372 = _lt(a=r'Förläng \(\frac45\) så att nämnaren blir 100.',
               b=r'Förläng \(\frac{13}{20}\) så att nämnaren blir 100.')


def u_0_1371(g):
    har(g, r'Hur många procent är \(9\) av \(150\)?')
    return dict(ledtrad=p(r'Dela 9 med 150. Du kan också förkorta \(\frac{9}{150}\) till \(\frac{3}{50}\) och förlänga till hundradelar.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
