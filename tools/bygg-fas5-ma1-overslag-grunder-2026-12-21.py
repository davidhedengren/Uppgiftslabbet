r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `overslag_grunder` (2026-12-21).

Ändringar:
- Ett fyrtiotal facit hade inga rubriker (alla flerval, resonemangen 0.202–0.211, 0.928, 0.1060, 0.1074 och
  provvarianterna 0.1091–0.1093). Nu har varje steg en rubrik med uppgiftens egna tal.
- Mallrubrikerna ”Överslag: avrunda talen så att räkningen går att göra i huvudet” (17 uppgifter), ”Avrunda enligt
  instruktionen”/”Räkna med de avrundade talen” (0.732–0.739) och ”Avrunda priset och antalet”/”Beräkna ett överslag”
  (0.743) är ersatta. Raderna med två avrundningar efter \qquad är delade för mobilen.
- 0.194 var samma uppgift som 0.732 (49 · 21) och hade ”Svara med produkten av de avrundade talen.” i texten. Den
  handlar nu om en stenlagd gång med 38 rader om 22 plattor (40 · 20 = 800).
- ”Elevens svar” i 0.919 och 0.1008 heter nu Wilmas respektive Jespers svar. 0.921 och 0.923 hade röriga facit med två
  överslag och ”några tiotusentals kronor” om 13 000 kr.
- Delade ledtrådar är ersatta med egna (0.732, 0.739, 0.740–0.745 och 0.1091–0.1093). Provvarianterna 0.1091–0.1093
  behåller sina parallella frågor.
- Låsta värden behålls: alternativen och felkommentarerna i 0.740 och 0.744, verktygen i 0.928.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-overslag-grunder-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers, rub  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'overslag_grunder'
MALL = 'Överslag: avrunda talen så att räkningen går att göra i huvudet'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


RAD = r'\]</div><div class="facit-matte">\['


def mall(g, fras, ny, ledtrad=None, dela=None):
    """Byt mallrubriken mot en rubrik med uppgiftens egna tal. Med dela = (uttryck med ≈, resultat) bryts en bred rad
    före ≈, så att det exakta uttrycket står på en egen rad."""
    har(g, fras)
    byten = [rub(MALL, ny)]
    if dela:
        vanster, hoger = dela[0].split(r'\approx')
        byten.append((dela[0] + '=' + dela[1], vanster + RAD + r'\approx' + hoger + '=' + dela[1]))
    d = ers(g, _=byten)
    if ledtrad:
        d['ledtrad'] = p(ledtrad)
    return d


# --- Överslag med angiven avrundning -------------------------------------------------------------------------------

def u_0_194(g):
    har(g, 'Gör ett överslag av 49 · 21 genom att avrunda båda faktorerna till närmaste tiotal.')
    steg = [li('38 blir 40 och 22 blir 20', mt(r'38\approx40'), mt(r'22\approx20')),
            li(r'Överslaget: \(40\cdot20\) plattor', mt(r'40\cdot20=800'))]
    return enkel(steg, '800 plattor', 'Vilka tiotal ligger närmast 38 respektive 22?',
                 t='En stenlagd gång består av 38 rader med 22 plattor i varje rad. Gör ett överslag av antalet plattor '
                   'genom att avrunda båda talen till närmaste tiotal.',
                 **{'rättSvar': 800})


def u_0_195(g):
    return mall(g, 'Gör ett överslag av 198 + 403', '198 blir 200 och 403 blir 400')


def u_0_196(g):
    return mall(g, 'Gör ett överslag av 612 − 297', '612 blir 600 och 297 blir 300')


def u_0_197(g):
    return mall(g, 'En klass köper 79 biljetter för 51 kr styck.', '79 biljetter blir 80 och 51 kr blir 50 kr')


def u_0_198(g):
    return mall(g, 'Gör ett överslag av 1 498 + 2 503', '1 498 blir 1 500 och 2 503 blir 2 500',
                dela=(r'1\,498+2\,503\approx1\,500+2\,500', r'4\,000'))


def u_0_199(g):
    return mall(g, 'Gör ett överslag av 398 ÷ 19', '398 blir 400 och 19 blir 20')


def u_0_210(g):
    har(g, 'En förening har 59 800 kr.')
    steg = [li('59 800 blir 60 000, 20 300 blir 20 000 och 9 900 blir 10 000', mt(r'59\,800\approx60\,000'),
               mt(r'20\,300\approx20\,000'), mt(r'9\,900\approx10\,000')),
            li('Lägg till intäkten och dra bort utgiften', mt(r'60\,000+20\,000=80\,000'),
               mt(r'80\,000-10\,000=70\,000'))]
    return enkel(steg, '70 000 kr')


def u_0_916(g):
    return mall(g, r'Gör ett överslag av \(4{,}9+7{,}1+2{,}98\)', '4,9 blir 5, 7,1 blir 7 och 2,98 blir 3')


def u_0_917(g):
    return mall(g, 'Ost kostar 98,50 kr per kilogram.', '98,50 kr blir 100 kr per kilogram')


def u_0_918(g):
    return mall(g, 'Lina handlar varor för 23,90 kr', 'Priserna blir 20, 50, 10 och 60 kr',
                dela=(r'23{,}90+48{,}50+9{,}95+61{,}20\approx20+50+10+60', '140'))


def u_0_922(g):
    return mall(g, 'En bil kör 18,3 mil', '18,3 mil blir 20 mil och 0,72 liter blir 0,7 liter')


def u_0_925(g):
    return mall(g, r'Gör ett överslag av \(38{,}2\cdot0{,}51\)', '38,2 blir 40 och 0,51 blir 0,5')


def u_0_1007(g):
    return mall(g, r'Gör ett överslag av \(3\,980\div21\)', '3 980 blir 4 000 och 21 blir 20')


def u_0_732(g):
    har(g, r'Gör ett överslag av \(49\cdot21\).')
    steg = [li('49 blir 50 och 21 blir 20', mt(r'49\approx50'), mt(r'21\approx20')),
            li(r'Överslaget blir \(50\cdot20\)', mt(r'50\cdot20=1\,000'))]
    return enkel(steg, '1 000', 'Ligger 49 närmast 40 eller 50? Och 21?')


def u_0_733(g):
    har(g, r'Gör ett överslag av \(398+603\).')
    steg = [li('398 blir 400 och 603 blir 600', mt(r'398\approx400'), mt(r'603\approx600')),
            li(r'Överslaget blir \(400+600\)', mt(r'400+600=1\,000'))]
    return enkel(steg, '1 000')


def u_0_734(g):
    har(g, r'Gör ett överslag av \(7{,}9\cdot5{,}1\).')
    steg = [li('7,9 blir 8 och 5,1 blir 5', mt(r'7{,}9\approx8'), mt(r'5{,}1\approx5')),
            li(r'Överslaget blir \(8\cdot5\)', mt(r'8\cdot5=40'))]
    return enkel(steg, '40')


def u_0_735(g):
    har(g, r'Gör ett överslag av \(612/19\).')
    steg = [li('612 blir 600 och 19 blir 20', mt(r'612\approx600'), mt(r'19\approx20')),
            li('Överslaget blir 600 delat med 20', mt(r'\frac{600}{20}=30'))]
    return enkel(steg, '30')


def u_0_736(g):
    har(g, r'Gör ett överslag av \(2\,980-1\,010\).')
    steg = [li('2 980 blir 3 000 och 1 010 blir 1 000', mt(r'2\,980\approx3\,000'), mt(r'1\,010\approx1\,000')),
            li(r'Överslaget blir \(3\,000-1\,000\)', mt(r'3\,000-1\,000=2\,000'))]
    return enkel(steg, '2 000')


def u_0_737(g):
    har(g, r'Gör ett överslag av \(0{,}48\cdot62\).')
    steg = [li('0,48 blir 0,5 och 62 blir 60', mt(r'0{,}48\approx0{,}5'), mt(r'62\approx60')),
            li('Hälften av 60', mt(r'0{,}5\cdot60=30'))]
    return enkel(steg, '30')


def u_0_738(g):
    har(g, r'Gör ett överslag av \(3\,120/4{,}9\).')
    steg = [li('3 120 blir 3 000 och 4,9 blir 5', mt(r'3\,120\approx3\,000'), mt(r'4{,}9\approx5')),
            li('Överslaget blir 3 000 delat med 5', mt(r'\frac{3\,000}{5}=600'))]
    return enkel(steg, '600')


def u_0_739(g):
    har(g, r'Gör ett överslag av \(19{,}8\cdot49{,}7\).')
    steg = [li('19,8 blir 20 och 49,7 blir 50', mt(r'19{,}8\approx20'), mt(r'49{,}7\approx50')),
            li(r'Överslaget blir \(20\cdot50\)', mt(r'20\cdot50=1\,000'))]
    return enkel(steg, '1 000', 'Vilket tiotal ligger närmast 19,8? Vilket ligger närmast 49,7?')


# --- Överslag och rimlighet (flerval) -------------------------------------------------------------------------------

def u_0_200(g):
    har(g, 'Vilket tal ligger närmast värdet av 6,1 · 19,8?')
    steg = [li('6,1 är nära 6 och 19,8 nära 20', mt(r'6{,}1\cdot19{,}8\approx6\cdot20')),
            li('Överslaget ger 120', mt(r'6\cdot20=120'), p('12, 1 200 och 12 000 har fel storleksordning.'))]
    return enkel(steg, '120')


def u_0_201(g):
    har(g, 'Vilket överslag är bäst lämpat för en snabb uppskattning av 303 · 0,49?')
    steg = [li('303 ligger nära 300 och 0,49 nära 0,5', p('Båda ersättningstalen ligger nära de ursprungliga talen.')),
            li('Halva 300 är 150', mt(r'300\cdot0{,}5=150'),
               p('De andra förslagen ändrar en faktor ungefär tio gånger och får fel storleksordning.'))]
    return enkel(steg, '300 · 0,5 = 150')


def u_0_202(g):
    har(g, 'Gör ett överslag av 2 980 ÷ 61.')
    steg = [li('Välj 3 000 i stället för 2 980 och 60 i stället för 61',
               p('Båda talen ändras lite, och 3 000 går jämnt att dela med 60.')),
            li(r'Överslaget: \(3\,000\div60\)', mt(r'3\,000\div60=50')),
            li('Andra lättberäknade tal går också', p('Andra val godtas om de ger ett rimligt överslag och redovisas.'))]
    return enkel(steg, r'\(2\,980\div61\approx3\,000\div60=50\)')


def u_0_203(g):
    har(g, 'Du har 500 kr och vill köpa tre varor för 74 kr, 128 kr och 203 kr.')
    steg = [li('Uppåt avrundade priser: 80 + 130 + 210 = 420 kr',
               p('74 kr blir 80 kr, 128 kr blir 130 kr och 203 kr blir 210 kr.'), mt(r'80+130+210=420')),
            li('420 kr är mer än den verkliga summan men under 500 kr',
               p('Inget pris är underskattat, så den verkliga summan är högst 420 kr. Pengarna räcker säkert.')),
            li('Blandade avrundningar ger ingen säker gräns',
               p('Om något pris avrundas nedåt kan den verkliga summan bli större än överslaget.'))]
    return enkel(steg, '80 + 130 + 210 = 420 kr, där alla priser avrundas uppåt.')


def u_0_204(g):
    har(g, 'Leo får 965,3 när han räknar ut 19,7 · 4,9.')
    steg = [li('19,7 är nära 20 och 4,9 nära 5', mt(r'19{,}7\cdot4{,}9\approx20\cdot5=100')),
            li('965,3 är ungefär tio gånger för stort',
               p('Båda faktorerna är lite mindre än 20 och 5, så produkten är lite mindre än 100.'))]
    return enkel(steg, 'Svaret är för stort eftersom produkten ska ligga nära 100.')


def u_0_205(g):
    har(g, 'Ett överslag för 998 − 487 är 1 000 − 500 = 500.')
    steg = [li('Överslaget ökar 998 med 2', p('Det gör differensen 2 större.')),
            li('Överslaget ökar 487 med 13', p('Ett större tal att dra bort gör differensen 13 mindre.')),
            li('Sammanlagt blir överslaget 11 mindre', mt(r'+2-13=-11'), mt(r'998-487=511'),
               p('Överslaget 500 är alltså 11 mindre än 511.'))]
    return enkel(steg, 'Det är 11 mindre, eftersom första talet ökas med 2 och det subtraherade talet med 13.')


def u_0_206(g):
    har(g, 'Vilket tal ligger närmast värdet av 1 995 · 0,051?')
    steg = [li('1 995 är nära 2 000 och 0,051 nära 0,05', mt(r'1\,995\cdot0{,}051\approx2\,000\cdot0{,}05')),
            li('Fem hundradelar av 2 000', p('En hundradel av 2 000 är 20, så fem hundradelar är 100.'),
               mt(r'2\,000\cdot0{,}05=100'))]
    return enkel(steg, '100')


def u_0_207(g):
    har(g, 'Utan att dividera exakt: vad gäller för 4 980 ÷ 0,99?')
    steg = [li('Division med 1 ger samma tal', mt(r'4\,980\div1=4\,980')),
            li('0,99 är strax under 1, så kvoten blir lite större',
               p('Ju mindre divisorn är, desto fler gånger får den plats. Kvoten är ungefär 5 030.'))]
    return enkel(steg, 'Kvoten är lite större än 4 980 eftersom divisorn är strax under 1.')


def u_0_740(g):
    har(g, 'Ida har räknat ut 38,5 · 4,1 och fått svaret 1 578,5.')
    steg = [li('38,5 är nära 40 och 4,1 nära 4', mt(r'38{,}5\cdot4{,}1\approx40\cdot4=160')),
            li('1 578,5 är ungefär tio gånger för stort', p('Decimaltecknet har hamnat på fel plats.'))]
    return enkel(steg, 'Svaret är orimligt eftersom ungefär 40 · 4 = 160.', 'Vilka jämna tal ligger nära 38,5 och 4,1?')


def u_0_741(g):
    return mall(g, 'Vilket är det bästa överslaget av 197 · 5,2?', '197 blir 200 och 5,2 blir 5',
                'Vilket jämnt hundratal ligger närmast 197? Vilket heltal ligger närmast 5,2?')


def u_0_742(g):
    return mall(g, 'Sex personer delar på en nota på 1 187 kr.', '1 187 kr blir 1 200 kr, som delas på sex',
                'Vilket jämnt tal nära 1 187 är lätt att dela med 6?')


def u_0_743(g):
    har(g, 'En vara kostar 49,90 kr. Ungefär vad kostar 38 st?')
    steg = [li('49,90 kr blir 50 kr och 38 st blir 40 st', mt(r'49{,}90\approx50'), mt(r'38\approx40')),
            li(r'Överslaget: \(50\cdot40\) kr', mt(r'50\cdot40=2\,000'))]
    return enkel(steg, 'Ungefär 2 000 kr', 'Avrunda priset till hela tiotal kronor och antalet till tiotal.')


def u_0_744(g):
    har(g, 'Omar räknar ut 0,52 · 810 och får 42,12.')
    steg = [li('0,52 är ungefär en halv', mt(r'0{,}52\cdot810\approx0{,}5\cdot800=400')),
            li('42,12 är ungefär tio gånger för litet', p('Hälften av drygt 800 är drygt 400, inte drygt 40.'))]
    return enkel(steg, 'Svaret är orimligt; ungefär hälften av 800 är 400.', 'Vilket enkelt bråk ligger nära 0,52?')


def u_0_745(g):
    return mall(g, 'Vilket överslag passar bäst för 0,31 · 897?', '0,31 blir 0,3 och 897 blir 900',
                'Avrunda 0,31 till en decimal och 897 till hundratal. Hur många nollor får produkten?')


def u_0_915(g):
    return mall(g, '28 elever betalar 195 kr var för en skolresa.', '28 elever blir 30 och 195 kr blir 200 kr')


def u_0_919(g):
    har(g, r'Wilma beräknar \(0{,}48\cdot5\,200\) och får svaret 24 960.')
    steg = [li('0,48 är ungefär en halv och 5 200 ungefär 5 000', mt(r'0{,}5\cdot5\,000=2\,500')),
            li('Wilmas svar är ungefär tio gånger för stort', p('Det exakta svaret är 2 496.'))]
    return enkel(steg, 'Svaret är orimligt. Det ska vara ungefär 2 500.')


def u_0_920(g):
    har(g, r'Ungefär hur stort är \(612\div0{,}98\)?')
    steg = [li('0,98 är nästan 1', p('Att dela med 1 ändrar inte talet.')),
            li('Kvoten blir ungefär 600', mt(r'612\div0{,}98\approx600\div1=600'),
               p('Exakt är kvoten ungefär 624,5.'))]
    return enkel(steg, '600')


def u_0_921(g):
    har(g, 'En tankbil rymmer 32 000 liter bensin.')
    steg = [li('32 000 liter är nära 30 000 och 4 800 liter nära 5 000', mt(r'30\,000\div5\,000=6')),
            li('Tankbilen räcker knappt en vecka',
               p(r'Alternativen skiljer sig med faktorn 10, och 7 dagar har rätt storleksordning. Exakt: '
                 r'\(32\,000\div4\,800\approx6{,}7\) dagar.'))]
    return enkel(steg, 'Ungefär 7 dagar')


def u_0_923(g):
    har(g, 'Ett hushåll använder ungefär 18 kWh el per dag.')
    steg = [li(r'Per dag: ungefär \(20\cdot2\) kr', mt(r'20\cdot2=40\ \text{kr}')),
            li(r'Per år: ungefär \(40\cdot365\) kr', mt(r'40\cdot365\approx15\,000\ \text{kr}'),
               p('Överslaget är lite för stort, eftersom 18 och 1,95 avrundades uppåt.')),
            li('13 000 kr har rätt storleksordning', p(r'Exakt: \(18\cdot1{,}95\cdot365=12\,811{,}50\) kr.'))]
    return enkel(steg, 'Ungefär 13 000 kr')


def u_0_924(g):
    har(g, 'Ungefär hur många sekunder är ett år?')
    steg = [li(r'En timme är \(60\cdot60\) sekunder', mt(r'60\cdot60=3\,600')),
            li('Ett dygn är ungefär 90 000 sekunder', mt(r'3\,600\cdot24\approx90\,000')),
            li('Ett år är ungefär 30 miljoner sekunder', mt(r'90\,000\cdot365\approx30\,000\,000'),
               p('Exakt: 31 536 000 sekunder.'))]
    return enkel(steg, 'Ungefär 30 miljoner')


def u_0_926(g):
    har(g, r'Ett överslag av \(47\cdot83\) görs som \(50\cdot80=4\,000\).')
    steg = [li('47 höjs till 50 men 83 sänks till 80', p('Faktorerna avrundas åt olika håll, så det syns inte direkt.')),
            li(r'Sänk 83 till 80: produkten minskar med \(3\cdot47\)', mt(r'3\cdot47=141')),
            li(r'Höj 47 till 50: produkten ökar med \(3\cdot80\)', mt(r'3\cdot80=240')),
            li('Ökningen är störst, så överslaget är större', mt(r'240-141=99'), mt(r'47\cdot83=4\,000-99=3\,901'))]
    return enkel(steg, 'Överslaget är större (exakt 3 901).')


def u_0_927(g):
    har(g, r'Vilket överslag passar bäst för \(7{,}8\div0{,}39\)?')
    steg = [li('7,8 blir 8 och 0,39 blir 0,4', mt(r'7{,}8\div0{,}39\approx8\div0{,}4')),
            li('0,4 får plats 20 gånger i 8', mt(r'8\div0{,}4=20'),
               p(r'Division med ett tal mindre än 1 ger ett större svar. Exakt är \(7{,}8\div0{,}39=20\).'))]
    return enkel(steg, r'\(8\div0{,}4=20\)')


def u_0_929(g):
    har(g, 'Ett hjärta slår ungefär 70 gånger per minut.')
    steg = [li('Per timme: ungefär 4 000 slag', mt(r'70\cdot60=4\,200\approx4\,000')),
            li('Per dygn: ungefär 100 000 slag', mt(r'4\,000\cdot24\approx100\,000')),
            li('Per år: ungefär 40 miljoner slag', mt(r'100\,000\cdot365\approx40\,000\,000'),
               p(r'Exakt: \(70\cdot60\cdot24\cdot365=36\,792\,000\).'))]
    return enkel(steg, 'Ungefär 40 miljoner')


def u_0_1006(g):
    har(g, 'Ungefär hur mycket väger 12 mjölkpaket som väger 1,03 kg vart och ett?')
    steg = [li('Ett paket väger ungefär 1 kg', p('1,03 kg ligger mycket nära 1 kg.')),
            li('12 paket väger ungefär 12 kg', mt(r'12\cdot1=12'), p('Exakt: 12,36 kg.'))]
    return enkel(steg, '12 kg')


def u_0_1008(g):
    har(g, r'Jesper räknar ut \(0{,}25\cdot824\) och får 2 060.')
    steg = [li('0,25 är en fjärdedel', mt(r'0{,}25\cdot824\approx\frac{800}{4}=200')),
            li('Jespers svar 2 060 är tio gånger för stort', p('Det exakta svaret är 206.'))]
    return enkel(steg, 'Svaret ska vara ungefär 200.')


def u_0_1009(g):
    har(g, 'Ett flygplan flyger med farten 880 km/h i 5 h 50 min.')
    steg = [li('880 km/h är nära 900 km/h och 5 h 50 min nära 6 h', mt(r'900\cdot6=5\,400')),
            li('Flygningen är ungefär 5 000 km',
               p('Alternativen skiljer sig med faktorn 10, så 5 000 km har rätt storleksordning. Exakt: cirka '
                 '5 130 km.'))]
    return enkel(steg, 'Ungefär 5 000 km')


def u_0_1010(g):
    har(g, 'Ungefär hur många gånger får 0,048 plats i 24?')
    steg = [li('0,048 är nära 0,05', p('0,05 får plats 20 gånger i 1.')),
            li(r'I 24 får 0,05 plats \(24\cdot20\) gånger', mt(r'24\cdot20=480\approx500'),
               p(r'Exakt: \(24\div0{,}048=500\).'))]
    return enkel(steg, 'Ungefär 500')


def u_0_1011(g):
    har(g, 'Ett golv är 4,85 m × 6,12 m.')
    steg = [li(r'Golvets area är ungefär \(5\cdot6\) m²', mt(r'5\cdot6=30\ \text{m}^2')),
            li('30 m² parkett för ungefär 400 kr/m²', mt(r'30\cdot400=12\,000\ \text{kr}'),
               p('Exakt: cirka 11 550 kr.'))]
    return enkel(steg, 'Ungefär 12 000 kr')


def u_0_1012(g):
    har(g, r'Kim gör överslaget \(60\cdot30=1\,800\)')
    steg = [li('58,4 höjs till 60 men 31,7 sänks till 30', p('Faktorerna avrundas åt olika håll, så det syns inte direkt.')),
            li(r'Sänk 31,7 till 30: produkten minskar med \(1{,}7\cdot58{,}4\)', mt(r'1{,}7\cdot58{,}4\approx99')),
            li(r'Höj 58,4 till 60: produkten ökar med \(1{,}6\cdot30\)', mt(r'1{,}6\cdot30=48')),
            li('Minskningen är störst, så överslaget är mindre', p(r'Exakt: \(58{,}4\cdot31{,}7=1\,851{,}28\).'))]
    return enkel(steg, 'Överslaget är mindre.')


def u_0_1013(g):
    har(g, 'En familj med fyra personer duschar en gång var per dag.')
    steg = [li('En dusch: ungefär 100 liter', mt(r'8\cdot12=96\approx100')),
            li('Per dag: fyra duschar', mt(r'4\cdot100=400\ \text{liter}')),
            li('Per år: ungefär 150 000 liter', mt(r'400\cdot365\approx150\,000'),
               p('Närmast bland alternativen är 140 000 liter. Exakt: 140 160 liter.'))]
    return enkel(steg, 'Ungefär 140 000 liter')


def u_0_1055(g):
    har(g, 'Ett A4-papper är ungefär 0,1 mm tjockt.')
    steg = [li('1 m är 1 000 mm', mt(r'1\ \text{m}=1\,000\ \text{mm}')),
            li('10 papper på varje millimeter', mt(r'1\,000\cdot10=10\,000'))]
    return enkel(steg, 'Ungefär 10 000')


def u_0_1056(g):
    har(g, 'Ungefär hur många tandborstar köps i Sverige varje år?')
    steg = [li('Var tredje månad: 4 tandborstar per person och år', mt(r'\frac{12}{3}=4')),
            li('10 miljoner invånare', mt(r'4\cdot10\,000\,000=40\,000\,000'))]
    return enkel(steg, 'Ungefär 40 miljoner')


def u_0_1057(g):
    har(g, 'Ett klassrum är 8 m långt, 7 m brett och 3 m högt.')
    steg = [li('Rummets volym i m³', mt(r'8\cdot7\cdot3=168\ \text{m}^3')),
            li('1 m³ är 1 000 liter', mt(r'168\cdot1\,000=168\,000\approx170\,000'))]
    return enkel(steg, 'Ungefär 170 000 liter')


def u_0_1058(g):
    har(g, 'Det är ungefär 600 km från Malmö till Stockholm.')
    steg = [li('600 km är 600 000 m och ett steg 0,7 m', mt(r'600\ \text{km}=600\,000\ \text{m}')),
            li(r'Antal steg: \(600\,000\div0{,}7\)', mt(r'\frac{600\,000}{0{,}7}\approx860\,000'))]
    return enkel(steg, 'Ungefär 860 000 steg')


def u_0_1059(g):
    har(g, 'Ungefär hur många sekunder har man levt när man fyller 16 år?')
    steg = [li('Ett år är ungefär 30 miljoner sekunder', mt(r'365\cdot24\cdot3\,600\approx31{,}5\ \text{miljoner}')),
            li('16 år', mt(r'16\cdot30\,000\,000\approx500\,000\,000'))]
    return enkel(steg, 'Ungefär 500 miljoner')


# --- Resonemang och beräkningar ---------------------------------------------------------------------------------------

def u_0_208(g):
    har(g, 'Tim gör överslaget 250 · 40 = 10 000 för att uppskatta 247 · 39.')
    steg = [li('Båda faktorerna har höjts, så överslaget är för stort', p('250 är större än 247 och 40 är större än 39.')),
            li(r'Sänk 250 till 247: produkten minskar med \(3\cdot40\)', mt(r'3\cdot40=120')),
            li('Sänk 40 till 39: produkten minskar med 247', mt(r'247\cdot1=247')),
            li('Sammanlagt är överslaget 367 för stort', mt(r'120+247=367'), mt(r'10\,000-367=9\,633'),
               p(r'Man kan också ändra 40 först: \(250+3\cdot39=367\).'))]
    return enkel(steg, 'Överslaget är 367 för stort. Det exakta värdet är 9 633.')


def u_0_209(g):
    har(g, 'Gör ett överslag av 8,03 · 1,98.')
    steg = [li('8,03 är nära 8 och 1,98 nära 2', mt(r'8{,}03\cdot1{,}98\approx8\cdot2=16')),
            li('Gånger nästan 2 är nästan en fördubbling',
               p('Ett tal nära 8 som nästan fördubblas blir ungefär 16, så storleksordningen är rimlig.'),
               p('Andra väl motiverade överslag godtas.'))]
    return enkel(steg, r'\(8{,}03\cdot1{,}98\approx16\)')


def u_0_211(g):
    har(g, 'Två belopp är 3 980 kr och 3 975 kr.')
    steg = [li('Den exakta skillnaden är 5 kr', mt(r'3\,980-3\,975=5')),
            li('Ellas avrundning tar bort hela skillnaden',
               p('Överslaget 0 kr är fel med 5 kr, alltså lika mycket som hela den verkliga skillnaden.')),
            li('Felen är små jämfört med beloppen men stora jämfört med skillnaden',
               p('Beloppen ändras bara 20 kr och 25 kr, vilket är lite jämfört med 4 000 kr. Men skillnaden är bara '
                 '5 kr, så felen är stora jämfört med den.'))]
    return enkel(steg, 'Den exakta skillnaden är 5 kr. När två nästan lika stora belopp avrundas kan felen bli större '
                       'än själva skillnaden, så överslaget av skillnaden blir mycket osäkert.')


def u_0_928(g):
    har(g, 'Maria har 1 000 kr och vill köpa så många konsertbiljetter som möjligt för 47 kr styck.')
    steg = [li('Dela 1 000 kr med det exakta priset 47 kr', mt(r'\frac{1\,000}{47}\approx21{,}3')),
            li('Bara hela biljetter: 21 stycken', mt(r'21\cdot47=987\ \text{kr}'), p('22 biljetter skulle kosta 1 034 kr.')),
            li('Överslaget gav för få biljetter',
               p('Maria avrundade priset uppåt till 50 kr, så varje biljett verkade dyrare än den är.'))]
    return enkel(steg, '21 biljetter')


def u_0_1060(g):
    har(g, r'Kim uppskattar \(396\cdot0{,}248\) med överslaget \(400\cdot0{,}25=100\).')
    steg = [li(r'Exakt: \(396\cdot0{,}248\)', mt(r'396\cdot0{,}248=98{,}208')),
            li('Överslaget är 1,792 för stort', mt(r'100-98{,}208=1{,}792')),
            li('Skillnaden i procent av det exakta värdet', mt(r'\frac{1{,}792}{98{,}208}\approx0{,}018=1{,}8\ \%'),
               p('Båda faktorerna avrundades uppåt, 396 med ungefär 1 % och 0,248 med ungefär 0,8 %.'))]
    return enkel(steg, '1,8 %')


def u_0_1074(g):
    har(g, 'Ett människohjärta slår i genomsnitt 70 gånger per minut.')
    steg = [li('Slag per timme: ungefär 4 000', mt(r'70\cdot60=4\,200\approx4\,000')),
            li('Timmar per år: ungefär 9 000', mt(r'24\cdot365=8\,760\approx9\,000')),
            li('Under 80 år', mt(r'4\,000\cdot9\,000\cdot80'), mt(r'=2\,880\,000\,000\approx3\cdot10^9'),
               p(r'Exakt med samma antaganden blir det ungefär \(2{,}94\cdot10^9\). Överslaget stämmer bra.'))]
    return enkel(steg, r'Ungefär \(3\cdot10^9\) slag')


# --- Provvarianter (parallella frågor behålls) ----------------------------------------------------------------------

def u_0_1091(g):
    har(g, 'En meter rör kostar 59,9 kr.')
    steg = [li('59,9 kr blir 60 kr och 31 m blir 30 m', mt(r'59{,}9\approx60'), mt(r'31\approx30')),
            li(r'Överslaget: \(60\cdot30\) kr', mt(r'60\cdot30=1\,800'))]
    return enkel(steg, 'Ungefär 1 800 kr', 'Vilka tiotal ligger närmast 59,9 och 31?')


def u_0_1092(g):
    har(g, 'En meter list kostar 28,8 kr.')
    steg = [li('28,8 kr blir 30 kr och 42 m blir 40 m', mt(r'28{,}8\approx30'), mt(r'42\approx40')),
            li(r'Överslaget: \(30\cdot40\) kr', mt(r'30\cdot40=1\,200'))]
    return enkel(steg, 'Ungefär 1 200 kr', 'Ligger 28,8 närmare 20 eller 30? Och 42 närmare 40 eller 50?')


def u_0_1093(g):
    har(g, 'En meter kabel kostar 19,5 kr.')
    steg = [li('19,5 kr blir 20 kr och 18 m blir 20 m', mt(r'19{,}5\approx20'), mt(r'18\approx20')),
            li(r'Överslaget: \(20\cdot20\) kr', mt(r'20\cdot20=400'))]
    return enkel(steg, 'Ungefär 400 kr', 'Vad blir 19,5 och 18 avrundade till tiotal?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
