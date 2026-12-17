r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `yrkesverktyg` (Verktyg och hjälpmedel i yrkeslivet, 38 uppgifter).
Tionde och sista området i kapitel 7.

Brister:
- Delkorten 7.24 c, 7.113 c och 7.115 a började mitt i ett ord (”nde/ojämna underlag …”, ”akt 25,04 mm …”, ”?</p>”),
  eftersom inledningen och svarsalternativen var avklippta. Delarna i 7.24, 7.113 och 7.115 delade dessutom en
  ledtråd. Nu är inledning och alternativ hela, och varje del har en egen ledtråd.
- Mallrubrikerna ”Antal gånger pris per styck” (7.198 maskin, 7.517 vattenpass), ”Läs av instrumentet och räkna om
  till den enhet som efterfrågas” (7.509, 7.510, 7.512, 7.513) och ”Avrundning: titta på första siffran som tas bort
  …” (7.34, 7.508) är ersatta med rubriker för just den uppgiften. 7.24, 7.91, 7.112, 7.113, 7.115, 7.117, 7.118,
  7.121, 7.194–7.197, 7.201, 7.519, 7.521, 7.522, 7.530 och 7.542 saknade rubriker, och 7.120 hade bara en rubrik.
- 7.519–7.522 delade ledtråden ”Vilket instrument har rätt mätområde och tillräcklig noggrannhet …”, också för
  kalkylfrågan 7.522. 7.522 hade två likadana kommentarer och en otydlig jämförelse med en fotbollsplan.
- ”Svara i mm.” (7.517) och ”med två decimaler” (7.518) är borttagna, och 7.518 lagras exakt (13,207848 m²).
  Toleranserna 0,01 och 0,5 (7.34, 7.113, 7.115, 7.542) är exakta. 7.34 rättade tidigare 2,43 och 2,45 som rätt.
- Nya sammanhang där korten liknade varandra:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.519 | rät vinkel i ett hörn (var samma skjutmått som 7.197) | vinkelhake |
  | 7.198 | bagerimaskin | 126 limpor |
  | 7.199 | packmaskin | 5 h |
  | 7.200 | montering av lampor | 8 lampor |
  | 7.201 | CNC-fräs | 132 detaljer |

- Låsta värden behålls: verktygsflaggorna i 7.112 och 7.113 (`ma1-verktyg-2026-10-15`).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-yrkesverktyg-2026-12-17.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'yrkesverktyg'


def tal(varde, enhet, **o):
    return dict(rättSvar=varde, tolerans=1e-9, svarFormat='numeriskt', svarEnhet=enhet, **o)


def alt(*par):
    return [dict(txt=t, ratt=True) if k is None else dict(txt=t, ratt=False, kommentar=k) for t, k in par]


# --- Delkort med avklippta texter ----------------------------------------------------------------------------------

def u_7_24(g):
    har(g, 'På en färgburk står att åtgången är 7,5 m² per liter. Du har 18 liter färg.')
    alts = ('<p>A. Burkens värde gäller bara om färgen förvaras i exakt 20 °C, annars halveras täckningen alltid.<br>'
            'B. Sugande eller ojämna underlag och förluster i roller, pensel och kärl kan öka åtgången, så en marginal '
            'kan behövas.<br>C. Burkens värde är alltid exakt så länge samma antal liter används, oavsett underlag och '
            'metod.<br>D. Färgåtgången påverkas bara av väggens höjd. Underlag och antal lager saknar betydelse.</p>')
    a = [li('Yta = antal liter · m² per liter', mt(r'18\cdot7{,}5=135\text{ m}^2'))]
    b = [li('Två lager: hela ytan täcks två gånger', mt(r'2\cdot160=320\text{ m}^2')),
         li('Jämför med det färgen räcker till', p('320 m² är mer än 135 m², så färgen räcker inte.'))]
    c = [li('Tabellvärdet gäller under idealiska förhållanden',
            p('Ett sugande eller ojämnt underlag och förluster i roller, pensel och kärl gör att det går åt mer färg. '
              'Därför är B rätt. Påståendena A, C och D stämmer inte med hur färg fungerar.'))]
    d = flerdel([('Hur stor yta räcker färgen till enligt burken?', a, '135 m²', 'Varje liter räcker till 7,5 m².',
                  ''),
                 ('En yta på 160 m² ska målas i två lager. Räcker färgen?', b, 'Nej, det krävs täckning för 320 m².',
                  'Två lager betyder att ytan ska täckas två gånger.', '<p><em>Färgen räcker till 135 m².</em></p>'),
                 ('Vilket påstående beskriver bäst varför burkens värde kan behöva justeras i praktiken?', c, 'B',
                  'Vad i verkligheten kan göra att det går åt mer färg än burken anger?', alts)],
                intro='På en färgburk står att åtgången är 7,5 m² per liter. Du har 18 liter färg.',
                ledtrad='Skilj mellan burkens värde och den färg som faktiskt går åt.',
                rättSvar=[135, 'nej', 'B'], tolerans=[1e-9, None, None], svarEnhet=['m²', None, None])
    d['t'] += alts
    return d


def u_7_113(g):
    har(g, 'Fem mätningar av samma detalj ger 24,9; 25,0; 25,1; 25,0 och 25,2 mm.')
    alts = ('<p>A. Alla detaljer är exakt 25,04 mm eftersom det är medelvärdet.<br>B. Spridningen är noll eftersom två '
            'mätningar är 25,0 mm.<br>C. Mätningarna ligger nära målvärdet men visar en spridning som en enda mätning '
            'inte skulle visa.<br>D. Eftersom en mätning är 25,2 mm måste instrumentet alltid visa 0,2 mm för '
            'mycket.</p>')
    a = [li('Medelvärde = summan / antalet', mt(r'24{,}9+25{,}0+25{,}1'), mt(r'+25{,}0+25{,}2=125{,}2'),
            mt(r'\frac{125{,}2}{5}=25{,}04\text{ mm}'))]
    b = [li('Variationsbredd = största − minsta värdet', mt(r'25{,}2-24{,}9=0{,}3\text{ mm}'))]
    c = [li('Medelvärdet visar centrum och variationsbredden spridningen',
            p('Mätningarna ligger nära 25,0 mm men skiljer sig med upp till 0,3 mm. Det skulle en enda mätning inte '
              'visa, så C är rätt. Medelvärdet säger inget om varje detalj (A), spridningen är inte noll (B), och en '
              'enda hög mätning bevisar inget fel på instrumentet (D).'))]
    d = flerdel([('Beräkna medelvärdet.', a, '25,04 mm', 'Addera mätvärdena och dela med antalet.', ''),
                 ('Bestäm variationsbredden.', b, '0,3 mm', 'Variationsbredden är största värdet minus minsta.', ''),
                 ('Vilken slutsats är bäst?', c, 'C', 'Vad visar flera mätningar som en enda mätning inte visar?',
                  '<p><em>Medelvärdet är 25,04 mm och variationsbredden 0,3 mm.</em></p>' + alts)],
                intro='Fem mätningar av samma detalj ger 24,9; 25,0; 25,1; 25,0 och 25,2 mm.',
                ledtrad='Medelvärdet beskriver centrum. Variationsbredden beskriver avståndet mellan största och minsta '
                        'mätvärdet.',
                rättSvar=[25.04, 0.3, 'C'], tolerans=[1e-9, 1e-9, None], svarEnhet=['mm', 'mm', None])
    d['t'] += alts
    return d


def u_7_115(g):
    har(g, 'En snabbtabell säger: ”1 liter färg per 8 m². Lägg på 10 % för spill.”')
    intro = ('En snabbtabell säger: ”1 liter färg per 8 m². Lägg på 10 % för spill.” En lärling ska måla 60 m² och '
             'räknar 60/8 = 7,5 och sedan 7,5 + 10 = 17,5 liter.')
    alts = ('<p>A. 10 % har behandlats som 10 liter i stället för som 10 % av 7,5 liter.<br>B. 60 m² borde ha '
            'multiplicerats med 8 i stället för dividerats med 8.<br>C. 10 % spill betyder att man ska subtrahera '
            '10 % från 7,5 liter.<br>D. Det enda felet är att 7,5 borde ha avrundats till 8 före påslaget.</p>')
    a = [li('10 % är en andel, inte 10 liter', p('10 % av 7,5 liter är 0,75 liter. Lärlingen lade till 10 liter, så '
                                                 'A beskriver felet.'))]
    b = [li('Färg utan spill: 60 m² / 8 m² per liter', mt(r'\frac{60}{8}=7{,}5\text{ liter}')),
         li('10 % påslag: förändringsfaktor 1,10', mt(r'7{,}5\cdot1{,}10=8{,}25\text{ liter}'),
            p('Ett påslag på 10 % ska ge en liten ökning, inte mer än en fördubbling.'))]
    d = flerdel([('Vilket beskriver felet bäst?', a, 'A', 'Vad är 10 % av 7,5 liter?', alts),
                 ('Hur många liter ger tabellens beräkning inklusive 10 % spill?', b, '8,25 liter',
                  'Översätt 10 % påslag till förändringsfaktorn 1,10.', '')],
                intro=intro, ledtrad='10 % är en andel av mängden, inte ett antal liter.',
                rättSvar=['A', 8.25], tolerans=[None, 1e-9], svarEnhet=[None, 'liter'])
    d['t'] = (p(intro) + p('a) Vilket beskriver felet bäst?') + alts
              + p('b) Hur många liter ger tabellens beräkning inklusive 10 % spill?'))
    return d


# --- Avläsning, avrundning och enheter -----------------------------------------------------------------------------

def u_7_34(g):
    har(g, 'Ett mätinstrument visar 2,438 kg.')
    steg = [li('Tredje decimalen är 8, så avrunda uppåt', mt(r'2{,}43\underline{8}\approx2{,}44\text{ kg}'))]
    return enkel(steg, '2,44 kg', **tal(2.44, 'kg'))


def u_7_508(g):
    har(g, 'Ett skjutmått visar 23,47 mm.')
    steg = [li('Andra decimalen är 7, så avrunda uppåt', mt(r'23{,}4\underline{7}\approx23{,}5\text{ mm}'))]
    return enkel(steg, '23,5 mm')


def u_7_509(g):
    har(g, 'En våg visar 0,4862 kg.')
    steg = [li('1 kg = 1 000 g', mt(r'0{,}4862\cdot1\,000=486{,}2\text{ g}')),
            li('Avrunda till hela gram', mt(r'486{,}\underline{2}\approx486\text{ g}'))]
    return enkel(steg, '486 g')


def u_7_510(g):
    har(g, 'En tumstock visar 1 m 34 cm 5 mm.')
    steg = [li('1 m = 1 000 mm och 1 cm = 10 mm', mt(r'1\text{ m}=1\,000\text{ mm}'), mt(r'34\text{ cm}=340\text{ mm}')),
            li('Lägg ihop delarna', mt(r'1\,000+340+5=1\,345\text{ mm}'))]
    return enkel(steg, '1 345 mm')


def u_7_512(g):
    har(g, 'Ett mätglas visar 0,35 liter.')
    steg = [li('1 liter = 1 000 ml', mt(r'0{,}35\cdot1\,000=350\text{ ml}'))]
    return enkel(steg, '350 ml')


def u_7_513(g):
    har(g, 'En multimeter visar 0,0235 A.')
    steg = [li('1 A = 1 000 mA', mt(r'0{,}0235\cdot1\,000=23{,}5\text{ mA}'))]
    return enkel(steg, '23,5 mA')


def u_7_511(g):
    har(g, 'En termometer visar −4,6 °C på morgonen och 3,8 °C på eftermiddagen.')
    steg = [li('Ökning = eftermiddag − morgon', mt(r'3{,}8-(-4{,}6)=3{,}8+4{,}6=8{,}4\text{ °C}'))]
    return enkel(steg, '8,4 °C', svarEnhet='°C')


def u_7_515(g):
    har(g, 'En elmätare visade')
    steg = [li('Förbrukning = slutvärde − startvärde', mt(r'22\,917-18\,452=4\,465\text{ kWh}'))]
    return enkel(steg, '4 465 kWh')


def u_7_516(g):
    har(g, 'En vattenmätare visar 312,48 m³ och en månad senare 318,93 m³.')
    steg = [li('Förbrukning = slutvärde − startvärde', mt(r'318{,}93-312{,}48=6{,}45\text{ m}^3')),
            li('1 m³ = 1 000 liter', mt(r'6{,}45\cdot1\,000=6\,450\text{ liter}'))]
    return enkel(steg, '6 450 liter')


def u_7_517(g):
    har(g, 'Ett vattenpass har en lutning på 2 mm per meter.')
    steg = [li('2 mm för varje meter', mt(r'2\cdot4{,}5=9\text{ mm}'))]
    return enkel(steg, '9 mm', t='Ett vattenpass visar att en bänk lutar 2 mm per meter. Hur stor blir höjdskillnaden '
                                 'över 4,5 m?')


def u_7_518(g):
    har(g, 'En laseravståndsmätare mäter ett rum till 4,236 m och 3,118 m.')
    steg = [li('Area = längd · bredd', mt(r'4{,}236\cdot3{,}118\approx13{,}21\text{ m}^2'))]
    return enkel(steg, 'Ungefär 13,21 m²',
                 t='En laseravståndsmätare mäter ett rum till 4,236 m och 3,118 m. Hur stor är golvarean?',
                 **tal(4.236 * 3.118, 'm²'))


def u_7_542(g):
    har(g, 'En manometer på en gasflaska visar övertrycket 2,4 bar')
    steg = [li('Absolut tryck = övertryck + atmosfärstryck', mt(r'2{,}4+1{,}01=3{,}41\text{ bar}'),
               p('Manometern visar trycket över luften runtomkring, inte hela trycket.')),
            li('1 bar = 100 kPa', mt(r'3{,}41\cdot100=341\text{ kPa}'))]
    return enkel(steg, '341 kPa', **tal(341, 'kPa'))


# --- Mätverktyg ----------------------------------------------------------------------------------------------------

def u_7_194(g):
    har(g, 'Du ska mäta diametern på en tunn metalltråd.')
    steg = [li('En tunn tråd kräver hundradels millimeter',
               p('En mikrometer mäter mycket små mått med hög noggrannhet. Ett mätband är för grovt, och ett '
                 'litermått mäter volym.'))]
    return enkel(steg, 'Mikrometer.')


def u_7_195(g):
    har(g, 'Du ska mäta längden på ett rum.')
    steg = [li('Ett rum är flera meter långt',
               p('Ett måttband eller en lasermätare har ett mätområde på flera meter. Ett skjutmått är till för små '
                 'föremål.'))]
    return enkel(steg, 'Måttband eller lasermätare.')


def u_7_196(g):
    har(g, 'Du ska kontrollera en vätskas temperatur.')
    steg = [li('Temperatur mäts med en termometer', p('En våg mäter massa, och en vinkelhake används för vinklar.'))]
    return enkel(steg, 'Termometer.')


def u_7_197(g):
    har(g, 'Du ska mäta en liten metalldels diameter med tiondels millimeters noggrannhet.')
    steg = [li('Tiondels millimeter kräver ett skjutmått',
               p('Ett skjutmått läser av små mått på tiondels millimeter när. En tumstock har bara millimetergradering, '
                 'och ett stoppur mäter tid.'))]
    return enkel(steg, 'Skjutmått.')


def u_7_519(g):
    har(g, 'Vilket verktyg passar bäst för att mäta diametern på en skruv med tiondels millimeters noggrannhet?')
    steg = [li('En vinkelhake har en fast rät vinkel',
               p('Man lägger vinkelhaken i hörnet och ser om båda skänklarna ligger an mot väggarna.'))]
    return enkel(steg, 'Vinkelhake.', 'Vilket verktyg har en rät vinkel inbyggd?',
                 t='En snickare ska kontrollera att två väggar i ett hörn möts i rät vinkel. Vilket verktyg passar '
                   'bäst?',
                 alternativ=alt(('Måttband', 'Ett måttband mäter längder, inte vinklar.'),
                                ('Vinkelhake', None),
                                ('Termometer', 'En termometer mäter temperatur.'),
                                ('Multimeter', 'En multimeter mäter till exempel spänning och ström.')))


def u_7_520(g):
    har(g, 'Vilket instrument används för att kontrollera att en hylla är vågrät?')
    steg = [li('Ett vattenpass visar om en yta är vågrät eller lodrät',
               p('Luftbubblan hamnar mitt emellan strecken när hyllan är vågrät.'))]
    return enkel(steg, 'Vattenpass.', 'Vilket verktyg har en luftbubbla som visar lutning?')


def u_7_521(g):
    har(g, 'En multimeter är inställd på mätområdet 0–2 V.')
    steg = [li('230 V ligger långt utanför mätområdet 0–2 V',
               p('Mätaren kan inte visa ett rätt värde, och den höga spänningen kan skada instrumentet. Välj alltid ett '
                 'mätområde som är större än det du väntar dig.'))]
    return enkel(steg, 'Mätningen blir fel och instrumentet kan skadas.',
                 'Jämför 230 V med det största värdet mätaren är inställd på.')


def u_7_117(g):
    har(g, 'En detalj ska ligga inom 25,0 ± 0,2 mm.')
    steg = [li('Jämför instrumentets osäkerhet med toleransen',
               p('Toleransen är ±0,2 mm. Instrument A har ±1,0 mm, alltså fem gånger mer än toleransen, och kan inte '
                 'avgöra om detaljen är godkänd. Instrument B har ±0,1 mm, som är mindre än toleransen.'))]
    return enkel(steg, 'Instrument B, eftersom dess osäkerhet är mindre än toleransen.')


def u_7_114(g):
    har(g, 'Ett mått anges som 25,0 ± 0,2 mm.')
    steg = [li('Minsta godkända mått: målvärdet − 0,2', mt(r'25{,}0-0{,}2=24{,}8\text{ mm}')),
            li('Största godkända mått: målvärdet + 0,2', mt(r'25{,}0+0{,}2=25{,}2\text{ mm}'))]
    return enkel(steg, '24,8–25,2 mm')


def u_7_121(g):
    har(g, 'Tre delar ska monteras på rad.')
    steg = [li('Värsta fallet: alla tre delarna avviker åt samma håll', mt(r't+t+t=3t')),
            li('Totalavvikelsen får högst vara 2 mm', mt(r'3t\le2'), mt(r't\le\frac{2}{3}\approx0{,}67\text{ mm}'))]
    return enkel(steg, r'\(t\le\frac{2}{3}\) mm, alltså ungefär 0,67 mm.')


# --- Tabeller, takt och kalkylblad ---------------------------------------------------------------------------------

def u_7_116(g):
    har(g, 'En tabell anger att 4 enheter kräver 12 skruvar och 7 enheter kräver 21 skruvar.')
    steg = [li('Skruvar per enhet i första raden', mt(r'\frac{12}{4}=3')),
            li('Kontroll med andra raden', mt(r'\frac{21}{7}=3'))]
    return enkel(steg, '3 skruvar per enhet', svarEnhet='skruvar')


def u_7_198(g):
    har(g, 'En tabell anger att en maskin producerar 18 enheter per timme.')
    steg = [li('Antal = takt · tid', mt(r'18\cdot7=126\text{ limpor}'))]
    return enkel(steg, '126 limpor', 'Hur många limpor blir det på en timme? Och på sju?',
                 t='Enligt tabellen formar en bagerimaskin 18 limpor per timme. Hur många limpor formar den på 7 '
                   'timmar om takten är jämn?', svarEnhet='limpor')


def u_7_199(g):
    har(g, 'En maskin producerar 24 enheter per timme.')
    steg = [li('Tid = antal / takt', mt(r'\frac{120}{24}=5\text{ h}'))]
    return enkel(steg, '5 timmar', 'Hur många gånger ryms 24 i 120?',
                 t='En packmaskin fyller 24 lådor per timme. Hur lång tid tar det att fylla 120 lådor om takten är '
                   'jämn?', svarEnhet='h')


def u_7_200(g):
    har(g, 'En tabell anger 12,5 enheter per timme.')
    steg = [li('Antal enligt tabellen = takt · tid', mt(r'12{,}5\cdot8=100\text{ lampor}')),
            li('Jämför med det verkliga antalet', mt(r'100-92=8\text{ lampor}'))]
    return enkel(steg, '8 lampor färre', 'Hur många lampor borde ha monterats enligt tabellen?',
                 t='Enligt en tabell ska en montör hinna 12,5 lampor per timme. Under ett pass på 8 timmar monterades '
                   '92 lampor. Hur många färre är det än tabellens värde?', svarEnhet='lampor')


def u_7_201(g):
    har(g, 'En maskin producerar 36 enheter per timme när den går.')
    steg = [li('Aktiv tid: 20 min är 1/3 timme', mt(r'4-\frac{1}{3}=\frac{11}{3}\text{ h}')),
            li('Antal = takt · aktiv tid', mt(r'36\cdot\frac{11}{3}=132\text{ detaljer}'))]
    return enkel(steg, '132 detaljer', 'Hur stor del av en timme är 20 minuter?',
                 t='En CNC-fräs tillverkar 36 detaljer per timme när den går. Under ett pass på 4 timmar står den '
                   'still i 20 minuter. Hur många detaljer hinner den tillverka?', svarEnhet='detaljer')


def u_7_91(g):
    har(g, 'Varför är en välgjord tabell eller mall ofta bättre än huvudräkning')
    steg = [li('En mall gör samma beräkning på samma sätt varje gång',
               p('Det minskar risken för upprepade slarvfel. Men fel indata ger fortfarande fel svar, och enheter och '
                 'rimlighet måste kontrolleras.'))]
    return enkel(steg, 'Den kan ge en enhetlig metod och minska risken för upprepade slarvfel.')


def u_7_112(g):
    har(g, 'Du ska kontrollera ungefär 18,4·7,5.')
    steg = [li('Avrunda till enkla tal', mt(r'18{,}4\approx20\qquad7{,}5\approx8')),
            li('Överslag', mt(r'20\cdot8=160'),
               p('Svaret ska ligga runt 150, inte över tusen. Exakt är produkten 138, så kalkylatorns 1 380 har ett '
                 'decimalfel.'))]
    return enkel(steg, '18,4 ≈ 20 och 7,5 ≈ 8 ger ungefär 160, alltså är 1 380 för stort.')


def u_7_119(g):
    har(g, 'Ett kalkylblad ska lägga på samma spillfaktor på alla rader.')
    steg = [li('D2 ska följa med raden', p('När formeln fylls ned ska D2 bli D3, D4 och så vidare. Därför ska D2 inte '
                                           'låsas.')),
            li('H1 ska stå still: lås med $H$1', p('Spillfaktorn finns bara i H1. Utan dollartecken blir den H2, H3 '
                                                   'och så vidare, och de cellerna är tomma. 8 % påslag ger faktorn '
                                                   '1 + 0,08.'))]
    return enkel(steg, '=D2*(1+$H$1)')


def u_7_120(g):
    har(g, 'I ett kalkylblad finns antal i cell B2 och pris per styck i C2.')
    steg = [li('Totalpris = antal · pris per styck',
               p('En formel i kalkylbladet börjar med =, och multiplikation skrivs med *. Därför blir formeln =B2*C2.'))]
    return enkel(steg, '=B2*C2')


def u_7_514(g):
    har(g, 'Ett kalkylprogram ska räkna ut totalpriset i cell C2')
    steg = [li('C2 = A2 · B2', mt(r'14\cdot37{,}50=525'))]
    return enkel(steg, '525')


def u_7_522(g):
    har(g, 'En kalkylformel ger att en golvyta är')
    steg = [li('Jämför med ett vanligt sovrum', p('Ett sovrum är ofta 8–15 m². 1 420 m² är ungefär hundra gånger '
                                                  'för mycket.')),
            li('Leta efter enhetsfel', p('Troligen har cm och m blandats i formeln eller i indata.'))]
    return enkel(steg, 'Formeln eller indata innehåller troligen ett enhetsfel.',
                 'Hur stort är ett vanligt sovrum ungefär?',
                 alternativ=alt(('Arean ska alltid vara större än 1 000 m²',
                                 'Det finns ingen sådan regel, och ett sovrum är oftast runt 10 m².'),
                                ('Formeln eller indata innehåller troligen ett enhetsfel', None),
                                ('Rummet är ovanligt stort men värdet är rimligt',
                                 '1 420 m² är ungefär en femtedel av en fotbollsplan. Det är inte rimligt för ett '
                                 'sovrum.'),
                                ('Alla sovrum är ungefär så stora',
                                 'Sovrum är ungefär 8–15 m², alltså omkring hundra gånger mindre.')))


def u_7_530(g):
    har(g, 'I ett lönekalkylblad står antalet arbetade timmar i cell B2')
    steg = [li('Läs OM-formeln', p('Om B2 är större än 40 betalas vanlig lön för 40 timmar och 1,5 gånger timlönen '
                                   'för resten. Annars betalas timmar gånger timlön.')),
            li('B2 = 46 är större än 40, så det första uttrycket gäller', mt(r'40\cdot180+6\cdot180\cdot1{,}5'),
               mt(r'=7\,200+1\,620=8\,820\text{ kr}'))]
    return enkel(steg, '8 820 kr', **tal(8820, 'kr'))


def u_7_118(g):
    har(g, 'Ett kalkylblad ska beräkna materialkostnad inklusive spill och 25 % moms.')
    steg = [li('a) Rad 3 använder momsen två gånger',
               p('Formeln i E3 tar H2 två gånger i stället för H1 och H2. Rätt formel är '
                 '<code>=D3*(1+$H$1)*(1+$H$2)</code>.')),
            li('b) Summan av delsummorna', mt(r'1\,020+960=1\,980\text{ kr}')),
            li('b) Lägg på 8 % spill och 25 % moms', mt(r'1\,980\cdot1{,}08\cdot1{,}25=2\,673\text{ kr}')),
            li('c) Totalen med spillandelen s får vara högst 2 700 kr', mt(r'1\,980(1+s)\cdot1{,}25\le2\,700'),
               mt(r'1+s\le\frac{2\,700}{2\,475}\approx1{,}0909'), mt(r's\le0{,}0909\approx9{,}1\,\%'))]
    return enkel(steg, 'a) =D3*(1+$H$1)*(1+$H$2)  b) 2 673 kr  c) Högst ungefär 9,1 % spill.',
                 'Kontrollera vilken cell som har spillet och vilken som har momsen. I c) kan du kalla spillandelen s '
                 'och ställa upp en olikhet.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
