r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `forhallanden` (2026-12-21).

Ändringar:
- Facit utan rubriker eller utan steg får steglistor med rubriker som säger vad som görs med uppgiftens tal: hur många
  delar förhållandet har, hur stor en del är och hur många delar som söks.
- Delade ledtrådar (0.766/0.822, 0.971/1026, 0.1029/0.1229 och provvarianterna 0.1142–0.1144) byts mot egna.
- Rader med `\qquad` i 0.768, 0.1221 och 0.1224 är delade, så att de får plats på mobilen.
- Låsta värden behålls: 0.825 visar fortfarande bråket \tfrac{15}{31}, och svaren i 0.1220–0.1230 är oförändrade.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-forhallanden-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers  # noqa: E402

RAD = r'\]</div><div class="facit-matte">\['

FIL, OMR = 'uppgifterma1.js', 'forhallanden'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def u_0_765(g):
    har(g, 'Det finns 15 röda pärlor.')
    return enkel([
        li('De röda är 3 delar, så en del är 5 pärlor', mt(r'15\div3=5')),
        li('De gröna är 5 delar', mt(r'5\cdot5=25')),
    ], '25 gröna pärlor.')


def u_0_766(g):
    har(g, '84 kr ska delas mellan två personer i förhållandet 3:4.')
    return enkel([
        li('Förhållandet 3:4 har 7 delar', mt(r'3+4=7')),
        li('En del av 84 kr', mt(r'84\div7=12\,\text{kr}')),
        li('Den större delen är 4 delar', mt(r'4\cdot12=48\,\text{kr}')),
    ], '48 kr', 'Hur många lika stora delar ska 84 kr delas i?')


def u_0_767(g):
    har(g, 'Bredden är 12 cm.')
    return enkel([
        li('Bredden är 3 delar, så en del är 4 cm', mt(r'12\div3=4\,\text{cm}')),
        li('Längden är 5 delar', mt(r'5\cdot4=20\,\text{cm}')),
    ], '20 cm')


def u_0_768(g):
    har(g, 'Vilken blandning innehåller störst andel koncentrat?')
    return ers(g, _=[(r'=\frac29,\qquad B:', r'=\frac29' + RAD + 'B:'),
                     (r'=\frac3{14}.\]', r'=\frac3{14}\]'),
                     (r'=\frac{28}{126},\qquad\frac3{14}', r'=\frac{28}{126}' + RAD + r'\frac3{14}'),
                     (r'=\frac{27}{126}.\]', r'=\frac{27}{126}\]')])


def u_0_769(g):
    har(g, 'Det finns 18 svarta kulor.')
    return enkel([
        li('De svarta är 3 delar, så en del är 6 kulor', mt(r'18\div3=6')),
        li('Förhållandet 2:3:5 har 10 delar', mt(r'2+3+5=10')),
        li('Alla kulor', mt(r'10\cdot6=60')),
    ], '60 kulor.')


def u_0_786(g):
    har(g, 'Skriv förhållandet gröna : blå i enklaste form.')
    return enkel([
        li('Räkna markeringarna', p('Det finns 8 gröna och 12 blå markeringar, alltså 8:12.')),
        li('Dela båda talen med 4', mt(r'8:12=2:3')),
    ], '2:3')


def u_0_787(g):
    har(g, 'Förhållandet mellan dem är 4:7.')
    return enkel([
        li('Förhållandet 4:7 har 11 lika stora delar', mt(r'4+7=11')),
        li('De röda är 4 av de 11 delarna', mt(r'\frac{4}{11}')),
    ], r'\(\frac4{11}\)')


def u_0_789(g):
    har(g, 'Det finns 52 pärlor totalt.')
    return enkel([
        li('Förhållandet 5:8 har 13 delar', mt(r'5+8=13')),
        li('En del av 52 pärlor', mt(r'52\div13=4')),
        li('De röda är 5 delar', mt(r'5\cdot4=20')),
    ], '20 röda pärlor.')


def u_0_791(g):
    har(g, 'Tillsammans är de 200 personer.')
    return enkel([
        li('Förhållandet 2:3:5 har 10 delar', mt(r'2+3+5=10')),
        li('En del av 200 personer', mt(r'200\div10=20')),
        li('Grupp B är 3 delar', mt(r'3\cdot20=60')),
    ], '60 personer.')


def u_0_794(g):
    har(g, r'Tre mängder A, B och C uppfyller \(A:B=2:3\) och \(B:C=4:5\).')
    return enkel([
        li('B ska få samma tal i båda förhållandena: 12 är minsta gemensamma multipel av 3 och 4',
           mt(r'A:B=2:3=8:12'), mt(r'B:C=4:5=12:15')),
        li('Läs av A och C', mt(r'A:C=8:15'), p('8 och 15 har ingen gemensam faktor, så förhållandet är i enklaste form.')),
    ], '8:15')


def u_0_795(g):
    har(g, 'Hur många pojkar fanns det från början?')
    return enkel([
        li(r'Skriv antalen med en förhållandedel \(x\)', p(r'Från början finns \(5x\) flickor och \(4x\) pojkar.')),
        li('Efter att 6 flickor lämnat är antalen lika', mt(r'5x-6=4x'), mt(r'x=6')),
        li('Antalet pojkar', mt(r'4\cdot6=24')),
        li('Kontroll', p('30 flickor och 24 pojkar ger 30:24 = 5:4, och 30 − 6 = 24.')),
    ], '24 pojkar.')


def u_0_819(g):
    har(g, 'Förenkla förhållandet 1,5 m : 60 cm.')
    return enkel([
        li('Skriv båda längderna i centimeter', mt(r'1{,}5\,\text{m}=150\,\text{cm}')),
        li('Dela båda talen med 30', mt(r'150:60=5:2')),
    ], '5:2')


def u_0_820(g):
    har(g, 'Hur många procent av gruppen är pojkar?')
    return enkel([
        li('Förhållandet 3:5 har 8 delar', mt(r'3+5=8')),
        li('Pojkarna är 3 av de 8 delarna', mt(r'\frac38=0{,}375=37{,}5\,\%')),
    ], '37,5 %')


def u_0_821(g):
    har(g, 'Skriv förhållandet orange : blå i enklaste form.')
    return enkel([
        li('Räkna rutorna i frågans ordning', p('Det finns 5 orange och 3 blå rutor, alltså 5:3.')),
        li('Förhållandet går inte att förenkla', p('5 och 3 har ingen gemensam faktor större än 1.')),
    ], '5:3')


def u_0_822(g):
    har(g, '960 kr ska delas mellan A, B och C i förhållandet 2:3:7.')
    return enkel([
        li('Förhållandet 2:3:7 har 12 delar', mt(r'2+3+7=12')),
        li('En del av 960 kr', mt(r'960\div12=80\,\text{kr}')),
        li('B får 3 delar', mt(r'3\cdot80=240\,\text{kr}')),
    ], '240 kr', 'Hur många delar ska 960 kr delas i när förhållandet har tre tal?')


def u_0_823(g):
    har(g, 'Vilken blandning har störst andel koncentrat?')
    return enkel([
        li('Andel koncentrat i A: 2 av 9 delar', mt(r'\frac{2}{2+7}=\frac29\approx22{,}2\,\%')),
        li('Andel koncentrat i B: 3 av 14 delar', mt(r'\frac{3}{3+11}=\frac3{14}\approx21{,}4\,\%')),
    ], 'Blandning A')


def u_0_824(g):
    har(g, 'Om 180 g socker används, hur mycket mjöl behövs?')
    return enkel([
        li('Sockret är 2 delar, så en del är 90 g', mt(r'180\div2=90\,\text{g}')),
        li('Mjölet är 7 delar', mt(r'7\cdot90=630\,\text{g}')),
    ], '630 g')


def u_0_825(g):
    har(g, 'En lastbils framaxel får bära högst 7 500 kg')
    return enkel([
        li('Ställ upp förhållandet', mt(r'7\,500:15\,500')),
        li('Dela båda talen med 500', mt(r'7\,500:15\,500=15:31'),
           p(r'15 och 31 har ingen gemensam faktor. Förhållandet kan också skrivas som bråket \(\tfrac{15}{31}\).')),
    ], '15:31')


def u_0_826(g):
    har(g, r'Tre mängder A, B och C uppfyller \(A:B=3:4\) och \(B:C=5:7\).')
    return enkel([
        li('B ska få samma tal i båda förhållandena: 20 är minsta gemensamma multipel av 4 och 5',
           mt(r'A:B=3:4=15:20'), mt(r'B:C=5:7=20:28')),
        li('Läs av A och C', mt(r'A:C=15:28'), p('15 och 28 har ingen gemensam faktor.')),
    ], '15:28')


def u_0_827(g):
    har(g, 'Hur många pojkar fanns från början?')
    return enkel([
        li(r'Skriv antalen med en förhållandedel \(k\)', mt(r'\text{flickor: }5k'), mt(r'\text{pojkar: }4k')),
        li('När 6 flickor har gått är grupperna lika stora', mt(r'5k-6=4k'), mt(r'k=6')),
        li('Pojkarna från början', mt(r'4k=4\cdot6=24')),
    ], '24 pojkar.')


def u_0_828(g):
    har(g, 'Efter tillsatsen utgör kopparn 56 % av legeringen.')
    return enkel([
        li(r'Skriv legeringen med en förhållandedel \(k\) kg',
           p(r'Koppar \(7k\) kg och zink \(3k\) kg, totalt \(10k\) kg.')),
        li('Kopparn är oförändrad, men massan ökar med 6 kg', mt(r'\frac{7k}{10k+6}=0{,}56')),
        li(r'Lös ut \(k\)', mt(r'7k=5{,}6k+3{,}36'), mt(r'1{,}4k=3{,}36'), mt(r'k=2{,}4')),
        li('Massan före tillsatsen', mt(r'10k=24\,\text{kg}'),
           p('Kontroll: 16,8 kg koppar av 30 kg är 56 %.')),
    ], '24 kg')


def u_0_829(g):
    har(g, 'Sex päron byts ut mot sex äpplen.')
    return enkel([
        li(r'Skriv antalen med en förhållandedel \(k\)', p(r'Från början \(2k\) äpplen och \(3k\) päron.')),
        li('Efter bytet är förhållandet 4:3', mt(r'\frac{2k+6}{3k-6}=\frac43')),
        li(r'Lös ut \(k\)', mt(r'3(2k+6)=4(3k-6)'), mt(r'6k+18=12k-24'), mt(r'k=7')),
        li('Antalet frukter ändras inte vid bytet', mt(r'2k+3k=5k=35'),
           p('Kontroll: 14 äpplen och 21 päron blir 20 och 15, och 20:15 = 4:3.')),
    ], '35 frukter.')


def u_0_970(g):
    har(g, 'Betong blandas av cement, sand och grus i förhållandet 1 : 2 : 3.')
    return enkel([
        li('Förhållandet 1:2:3 har 6 delar', mt(r'1+2+3=6')),
        li('En del av 90 kg', mt(r'90\div6=15\,\text{kg}')),
        li('Sanden är 2 delar', mt(r'2\cdot15=30\,\text{kg}')),
    ], '30 kg')


def u_0_971(g):
    har(g, 'Två syskon delar 1 200 kr i förhållandet 5 : 3.')
    return enkel([
        li('Förhållandet 5:3 har 8 delar', mt(r'5+3=8')),
        li('En del av 1 200 kr', mt(r'1\,200\div8=150\,\text{kr}')),
        li('Det yngre syskonet får 3 delar', mt(r'3\cdot150=450\,\text{kr}')),
    ], '450 kr', 'Vilket syskon får 3 delar? Hur mycket är en del av 1 200 kr?')


def u_0_973(g):
    har(g, 'det främre drevet 48 kuggar och det bakre 16 kuggar')
    return enkel([
        li('Ett pedalvarv drar kedjan 48 kuggar framåt', p('Lika många kuggar passerar det bakre drevet.')),
        li('Det bakre drevet har 16 kuggar', mt(r'\frac{48}{16}=3\,\text{varv}'),
           p('Bakhjulet sitter fast på det bakre drevet och snurrar lika många varv.')),
    ], '3 varv')


def u_0_975(g):
    har(g, 'Deras summa är 250.')
    return enkel([
        li('Summan är 10 delar', mt(r'3+7=10'), mt(r'250\div10=25')),
        li('Skillnaden är 4 delar', mt(r'7-3=4'), mt(r'4\cdot25=100')),
        li('Kontroll', p('Talen är 75 och 175. Summan är 250 och skillnaden 100.')),
    ], '100')


def u_0_976(g):
    har(g, 'Det finns 6 fler sopraner än basar.')
    return enkel([
        li('Sopranerna är 2 delar fler än basarna', mt(r'5-3=2')),
        li('Två delar är 6 sångare, så en del är 3', mt(r'6\div2=3')),
        li('Kören har 14 delar', mt(r'5+4+2+3=14'), mt(r'14\cdot3=42')),
    ], '42 sångare.')


def u_0_977(g):
    har(g, 'Blandning A består av saft och vatten i förhållandet 1 : 3')
    return enkel([
        li('Blandning A: en fjärdedel av 2 liter är saft', mt(r'0{,}5\,\text{liter saft och }1{,}5\,\text{liter vatten}')),
        li('Blandning B: en femtedel av 5 liter är saft', mt(r'1\,\text{liter saft och }4\,\text{liter vatten}')),
        li('Lägg ihop och förenkla', mt(r'(0{,}5+1):(1{,}5+4)=1{,}5:5{,}5'), mt(r'1{,}5:5{,}5=3:11')),
    ], '3:11')


def u_0_978(g):
    har(g, 'Du har 1,2 liter blå och 1,5 liter gul färg.')
    return enkel([
        li('Räcker den gula om all blå används?', mt(r'1{,}2\cdot\frac32=1{,}8\,\text{liter gul}'),
           p('Det finns bara 1,5 liter gul, så den gula tar slut först.')),
        li('Använd all gul färg', mt(r'1{,}5\cdot\frac23=1{,}0\,\text{liter blå}')),
        li('Grön färg', mt(r'1{,}0+1{,}5=2{,}5\,\text{liter}')),
    ], '2,5 liter')


def u_0_979(g):
    har(g, 'Förhållandet mellan Adams och Bellas åldrar är 3 : 5.')
    return enkel([
        li(r'Åldrarna nu och om 8 år', mt(r'3k\ \text{och}\ 5k'), mt(r'3k+8\ \text{och}\ 5k+8')),
        li('Om 8 år är förhållandet 5:7', mt(r'\frac{3k+8}{5k+8}=\frac57'), mt(r'7(3k+8)=5(5k+8)')),
        li(r'Lös ut \(k\)', mt(r'21k+56=25k+40'), mt(r'k=4')),
        li('Adams ålder och kontroll', mt(r'3\cdot4=12'), p('Om 8 år är de 20 och 28 år, och 20:28 = 5:7.')),
    ], '12 år')


def u_0_1026(g):
    har(g, 'Förhållandet vinster : förluster är 7 : 3.')
    return enkel([
        li('Förhållandet 7:3 har 10 delar', mt(r'7+3=10')),
        li('En del av 40 matcher', mt(r'40\div10=4')),
        li('Vinsterna är 7 delar', mt(r'7\cdot4=28')),
    ], '28 matcher.', 'Laget har spelat 40 matcher. Hur många matcher är en tiondel av dem?')


def u_0_1027(g):
    har(g, 'Omkretsen är 350 m.')
    return enkel([
        li(r'Längd \(3k\) och bredd \(2k\)', mt(r'2(3k+2k)=10k')),
        li('Omkretsen är 350 m', mt(r'10k=350'), mt(r'k=35')),
        li('Längden', mt(r'3\cdot35=105\,\text{m}')),
    ], '105 m')


def u_0_1029(g):
    har(g, 'Du ska tillverka 15 kg mässing och har redan 4 kg zink.')
    return enkel([
        li('Förhållandet 3:2 har 5 delar, och zinken är 2 av dem', mt(r'\frac25\cdot15=6\,\text{kg}')),
        li('Det som fattas', mt(r'6-4=2\,\text{kg}')),
    ], '2 kg', 'Hur många kilogram zink behövs till 15 kg mässing? Jämför med det du redan har.')


def u_0_1030(g):
    har(g, 'Hur många fler lärare behövs för att förhållandet ska bli 12 : 1?')
    return enkel([
        li('Lärare nu: en lärare per 15 elever', mt(r'420\div15=28')),
        li('Lärare med en lärare per 12 elever', mt(r'420\div12=35')),
        li('Skillnaden', mt(r'35-28=7')),
    ], '7 lärare.')


def u_0_1031(g):
    har(g, 'Två kvadrater har sidorna i förhållandet 2 : 3.')
    return enkel([
        li(r'Sidorna är \(2k\) och \(3k\)', mt(r'(2k)^2=4k^2'), mt(r'(3k)^2=9k^2')),
        li('Areornas förhållande', mt(r'4k^2:9k^2=4:9'),
           p('Areorna förhåller sig som kvadraterna på sidornas förhållande.')),
    ], '4:9')


def u_0_1032(g):
    har(g, 'Först får A 2 000 kr för extra arbete.')
    return enkel([
        li('Det som delas i förhållandet 2:3:5', mt(r'18\,000-2\,000=16\,000\,\text{kr}')),
        li('Förhållandet har 10 delar', mt(r'16\,000\div10=1\,600\,\text{kr}')),
        li('A får 2 000 kr och 2 delar', mt(r'2\,000+2\cdot1\,600=5\,200\,\text{kr}')),
    ], '5 200 kr')


def _blandning(a, b, total, sokt_delar, namn, enhet, lt):
    delar = a + b
    en = total / delar
    tal = lambda x: f'{x:g}'.replace('.', '{,}')  # noqa: E731
    return enkel([
        li(f'Förhållandet {a}:{b} har {delar} delar', mt(rf'{a}+{b}={delar}')),
        li(f'En del av {total} {enhet}', mt(rf'{total}\div{delar}={tal(en)}\,\text{{{enhet}}}')),
        li(f'{namn} är {sokt_delar} delar', mt(rf'{sokt_delar}\cdot{tal(en)}={tal(sokt_delar * en)}\,\text{{{enhet}}}')),
    ], f'{tal(sokt_delar * en).replace("{,}", ",")} {enhet}', lt)


def u_0_1142(g):
    har(g, 'Cement och sand blandas i volymförhållandet 1:3.')
    return _blandning(1, 3, 14, 3, 'Sanden', 'liter', 'Sanden är 3 av 4 delar. Hur många liter är en fjärdedel av 14 liter?')


def u_0_1143(g):
    har(g, 'Saftkoncentrat och vatten blandas i förhållandet 1:4.')
    return _blandning(1, 4, 15, 4, 'Vattnet', 'liter', 'Hur många delar har förhållandet 1:4? Vattnet är de flesta av dem.')


def u_0_1144(g):
    har(g, 'Vit och blå färg blandas i förhållandet 2:3.')
    return _blandning(2, 3, 20, 3, 'Den blå färgen', 'liter', 'Hur många liter är en femtedel av 20 liter? Hur många femtedelar är blå?')


def u_0_1221(g):
    har(g, '72 kr ska delas mellan Ella och Omar i förhållandet 4 : 5.')
    return ers(g, _=[(r'\ \text{delar},\qquad\text{en del}', r'\ \text{delar}' + RAD + r'\text{en del}')])


def u_0_1224(g):
    har(g, 'En målare blandar vit, gul och röd färg i förhållandet 1 : 2 : 5.')
    return ers(g, _=[(r'\ \text{delar},\qquad\text{en del}', r'\ \text{delar}' + RAD + r'\text{en del}')])


def u_0_1225(g):
    har(g, 'Hur många varv snurrar det lilla hjulet när det stora snurrar 7 varv?')
    return enkel([
        li('Lika många kuggar passerar båda hjulen', p(r'Kuggarna förhåller sig som \(36:12=3:1\), så det lilla hjulet '
                                                      r'snurrar 3 varv för varje varv på det stora.')),
        li('Sju varv på det stora hjulet', mt(r'3\cdot7=21')),
    ], '21 varv.')


def u_0_1227(g):
    har(g, 'Sedan börjar 5 nya killar i klassen.')
    return enkel([
        li('Förhållandet 3:2 har 5 delar, och en del är 6 elever', mt(r'30\div5=6'),
           mt(r'3\cdot6=18\ \text{tjejer}'), mt(r'2\cdot6=12\ \text{killar}')),
        li('Fem nya killar', mt(r'12+5=17'), p('18 och 17 har ingen gemensam faktor.')),
    ], '18:17')


def u_0_1228(g):
    har(g, 'Vilket glas har starkast saft?')
    return enkel([
        li('Andelen saft är saft genom hela glaset',
           mt(r'\text{A: }\frac{1}{4}=0{,}25'), mt(r'\text{B: }\frac{2}{7}\approx0{,}286'),
           mt(r'\text{C: }\frac{3}{11}\approx0{,}273')),
        li('Störst andel saft', p('Glas B har störst andel saft.')),
    ], 'B')


def u_0_1229(g):
    har(g, 'Hur många kilogram zink finns i 8 kg mässing?')
    return dict(ledtrad=p('Förhållandet 3:2 har 5 delar. Hur många av dem är zink?'))


def u_0_1230(g):
    har(g, 'Skillnaden mellan talen är 27.')
    return enkel([
        li('Skillnaden är 3 delar, så en del är 9', mt(r'7-4=3'), mt(r'27\div3=9')),
        li('Det större talet är 7 delar', mt(r'7\cdot9=63')),
        li('Kontroll', p('Det mindre talet är 36, och 63 − 36 = 27.')),
    ], '63')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
