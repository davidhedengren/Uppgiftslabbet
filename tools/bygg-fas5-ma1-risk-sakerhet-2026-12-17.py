r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `risk_sakerhet` (Risk och säkerhet, 46 uppgifter).

Brister:
- Tjugo facit var steglistor utan rubriker. De övriga hade samma fyra mallrubriker (”Förväntat antal …”, ”Skriv risken
  som ett bråk och sedan i procent”, ”Relativ förändring …”). Nu har varje steg en rubrik för just uppgiften, och regeln
  står utskriven: förväntat antal, förväntad kostnad, båda inträffar, minst en, komplementet, relativ förändring och
  procentenheter.
- Kloner och samma tal:
  - 5.271 och 5.479 var samma uppgift (1 på 250 i procent). 5.271 handlar nu om inbrott i villor, 1 på 125.
  - 5.67 hade samma tal som 5.232 a (0,02 · 0,03). Nu är det en server med två strömförsörjningar, 0,05 och 0,04.
  - 5.635 var ett larm som 5.232 och handlar nu om två kontroller av betalningar i en bank.
  - 5.488 hade samma tal som 5.487 (2 och 3 på 1 000). Nu är det cykelolyckor, 5 och 12 på 1 000.
- Abstrakta texter fick sammanhang: 5.06 (hörlurar), 5.23 (väskor), 5.40 (solpaneler), 5.273 (kvitton), 5.483 (vaccin),
  5.489 (halkolyckor) och 5.637 (skyddsnät).
- Serierna 5.479–5.483 och 5.487–5.491 hade gemensamma ledtrådar. Nu har alla egna.
- 5.68 räknade bara upp sannolikheterna för 0–3 sexor. Nu visar facit varför exakt en sexa ger \(3\cdot\frac16\cdot\frac56\cdot\frac56\).
- Svarsformat:
  - ”Svara i procent.” (5.635, 5.639), ”Svara i decimalform.” (5.632) och ”Avrunda …” (5.570) togs bort.
  - Sannolikheter som frågan inte begär i procent har formatet sannolikhet (5.230, 5.570, 5.635, 5.639), så att
    bråk, decimaltal och procent godtas. 5.570 har det exakta värdet.
  - Svar som frågan begär i procent har formatet procent med enheten % (5.23, 5.226, 5.271, 5.273, 5.479, 5.480, 5.487,
    5.491, 5.630, 5.636). Utan enheten godtog formatet procent decimaltalet med procenttecken (”0,015 %” för 1,5 %) och
    hundra gånger för stora svar (”0,5 %” för 0,005 %).
  - 5.640 har formatet vinst eller förlust, så att också ”5 kr förlust” godtas. ”En förlust skrivs som ett negativt tal.”
    står kvar, eftersom KG inte godtar ”förlust 5 kr” med ordet först.
  - Toleranser som godtog fel svar (5.06: ±1, 5.22: ±0,0001, 5.570: ±0,6 procentenheter, 5.636: ±0,05) är nu snäva.
  - 5.488 har enheten procentenheter.
- Låsta i `tools/fellogg-2026-11-02-1319.test.js`: 5.272 (800), 5.485 (400 kr), 5.486 (cyklar för 12 000 kr, 360 kr)
  och 5.490 (0,0005 med toleransen 0 och ”Avrunda till fyra decimaler.”). De fick bara nya facit och ledtrådar.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-risk-sakerhet-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'risk_sakerhet'

FORV = r'Förväntat antal: \(\text{risk}\cdot\text{antal}\)'
KOST = r'Förväntad kostnad: \(\text{förväntat antal}\cdot\text{kostnad per gång}\)'
BADA = r'Båda inträffar: \(P(A\text{ och }B)=P(A)\cdot P(B)\)'
MINST = r'Minst en: \(P(\text{minst en})=1-P(\text{ingen})\)'
KOMP = r'Komplementet: \(P(\text{inte }A)=1-P(A)\)'
REL = r'Relativ förändring: \(\dfrac{\text{förändringen}}{\text{ursprungliga risken}}\)'
PE = 'Procentenheter: skillnaden mellan procenttalen'
PROC = 'Decimalform till procent: multiplicera med 100'


# --- Risk som bråk och procent ------------------------------------------------------------------------------------

def u_5_23(g):
    har(g, 'Risken för ett visst fel är 1 på 500 försök.')
    steg = [li(r'”1 av 500” är bråket \(\frac1{500}\)', mt(r'\frac1{500}=0{,}002')),
            li(PROC, mt(r'0{,}002=0{,}2\,\%'))]
    return enkel(steg, '0,2 %', r'Skriv \(\frac1{500}\) i decimalform. Hur många procent är det?',
                 t='Ungefär 1 av 500 incheckade väskor kommer inte fram samtidigt som resenären. Hur stor är risken i '
                   'procent att en incheckad väska inte kommer fram i tid?',
                 rättSvar=0.2, svarFormat='procent', svarEnhet='%', tolerans=1e-9)


def u_5_271(g):
    har(g, 'En risk anges som 1 på 250. Skriv risken i procent.')
    steg = [li(r'”1 på 125” är bråket \(\frac1{125}\)', p('125 · 8 = 1 000, så förläng med 8.'),
               mt(r'\frac1{125}=\frac8{1\,000}=0{,}008')),
            li(PROC, mt(r'0{,}008=0{,}8\,\%'))]
    return enkel(steg, '0,8 %', '125 går jämnt upp i 1 000. Hur många av 1 000 villor drabbas då?',
                 t='Ett försäkringsbolag uppger att risken för inbrott i en villa är 1 på 125 per år. Skriv risken i procent.',
                 rättSvar=0.8, svarFormat='procent', svarEnhet='%')


def u_5_479(g):
    har(g, 'Risken för en viss biverkning är 1 på 250.')
    steg = [li(r'”1 på 250” är bråket \(\frac1{250}\)', p('Förläng med 4, så att nämnaren blir 1 000.'),
               mt(r'\frac1{250}=\frac4{1\,000}=0{,}004')),
            li(PROC, mt(r'0{,}004=0{,}4\,\%'))]
    return enkel(steg, '0,4 %', 'Om 1 av 250 får biverkningen, hur många av 1 000 får den?', svarEnhet='%')


def u_5_480(g):
    har(g, 'Risken för en viss olycka är 1 på 20 000 per år.')
    steg = [li(r'”1 på 20 000” är bråket \(\frac1{20\,000}\)', p('Det är samma sak som 5 på 100 000.'),
               mt(r'\frac1{20\,000}=0{,}00005')),
            li(PROC, mt(r'0{,}00005=0{,}005\,\%'))]
    return enkel(steg, '0,005 %', 'Hur många av 100 000 personer drabbas? Gå sedan vidare till ett decimaltal och procent.',
                 svarEnhet='%')


def u_5_639(g):
    har(g, 'I en stad blir var 50:e cykel stulen varje år.')
    steg = [li(r'”Var 50:e” är bråket \(\frac1{50}\)', p('Förläng med 2, så att nämnaren blir 100.'),
               mt(r'\frac1{50}=\frac2{100}=2\,\%'))]
    return enkel(steg, '2 %', kgInstruktion=None, rättSvar=0.02, svarFormat='sannolikhet', tolerans=1e-9)


def u_5_630(g):
    har(g, 'Figuren visar 100 personer. De orange har drabbats')
    steg = [li('Räkna de orange personerna', p('4 av de 100 personerna i figuren är orange.')),
            li('Antal av 100 är procenten', mt(r'\frac4{100}=4\,\%'))]
    return enkel(steg, '4 %', tolerans=1e-9, svarEnhet='%')


def u_5_226(g):
    har(g, 'En fabrik provar 800 likadana lampor.')
    steg = [li(r'Relativ frekvens: \(\dfrac{\text{antal trasiga}}{\text{antal provade}}\)', mt(r'\frac{12}{800}=0{,}015')),
            li(PROC, mt(r'0{,}015=1{,}5\,\%'))]
    return enkel(steg, '1,5 %', 'Hur stor andel av de provade lamporna gick sönder?', svarEnhet='%', tolerans=1e-9)


# --- Förväntat antal och förväntad kostnad ------------------------------------------------------------------------

def u_5_06(g):
    har(g, 'Hur många fel förväntas ungefär bland 2 000 enheter')
    steg = [li('Gör om 0,5 % till decimalform', mt(r'0{,}5\,\%=0{,}005')),
            li(FORV, mt(r'0{,}005\cdot2\,000=10'))]
    return enkel(steg, 'ungefär 10 trasiga hörlurar', 'Hur många är 1 % av 2 000? Hur många är då 0,5 %?',
                 t='En tillverkare räknar med att 0,5 % av alla hörlurar är trasiga redan vid leveransen. En butik beställer '
                   '2 000 hörlurar. Hur många trasiga hörlurar kan butiken räkna med?',
                 tolerans=0)


def u_5_481(g):
    har(g, 'Hur många av 10 000 personer kan förväntas drabbas?')
    steg = [li('Gör om 0,3 % till decimalform', mt(r'0{,}3\,\%=0{,}003')),
            li(FORV, mt(r'0{,}003\cdot10\,000=30'))]
    return enkel(steg, '30 personer', '1 % av 10 000 är 100. Hur många är då 0,3 %?')


def u_5_482(g):
    har(g, 'Risken för en cykelstöld är 2 % per år.')
    steg = [li('2 % betyder 2 av 100 cyklar', p('Föreningens 1 250 cyklar är 12,5 hundratal.')),
            li(FORV, mt(r'0{,}02\cdot1\,250=25'))]
    return enkel(steg, '25 stölder', 'Hur många av varje 100 cyklar blir stulna? Hur många hundratal cyklar har föreningen?')


def u_5_483(g):
    har(g, 'En risk anges som 0,8 %. Hur många fall motsvarar det på 1 000 personer?')
    steg = [li('0,8 % är 0,8 av 100 personer', p('1 000 personer är tio gånger så många som 100.')),
            li(FORV, mt(r'0{,}008\cdot1\,000=8'))]
    return enkel(steg, '8 personer', 'Hur många av 100 personer får feber? Hur många blir det då av 1 000?',
                 t='Ungefär 0,8 % av dem som får ett visst vaccin får hög feber dagen efter. En vårdcentral vaccinerar '
                   '1 000 personer. Hur många kan väntas få hög feber?')


def u_5_631(g):
    har(g, 'Risken för en viss biverkning är 3 på 1 000.')
    steg = [li(r'Risken är \(\frac3{1\,000}\) per patient', p('5 000 patienter är fem gånger så många som 1 000.')),
            li(FORV, mt(r'\frac3{1\,000}\cdot5\,000=15'))]
    return enkel(steg, '15 patienter')


def u_5_638(g):
    har(g, 'En kontroll upptäcker 98 % av alla felaktiga varor.')
    steg = [li(KOMP, mt(r'1-0{,}98=0{,}02'), p('2 % av de felaktiga varorna upptäcks inte.')),
            li(FORV, mt(r'0{,}02\cdot1\,200=24'))]
    return enkel(steg, '24 varor')


def u_5_272(g):
    har(g, 'Hur många komponenter behöver fabriken tillverka')
    steg = [li(r'Låt \(n\) vara antalet tillverkade komponenter', p('3 % av dem ska vara 24 stycken.'), mt(r'0{,}03n=24')),
            li('Dela båda leden med 0,03', mt(r'n=\frac{24}{0{,}03}=800')),
            li('Kontrollera', mt(r'0{,}03\cdot800=24'))]
    return enkel(steg, '800 komponenter')


def u_5_229(g):
    har(g, 'En cykeluthyrning hyr ut cyklar 600 gånger under en säsong.')
    steg = [li(FORV, mt(r'0{,}08\cdot600=48\text{ skador}')),
            li(KOST, mt(r'48\cdot250=12\,000\text{ kr}'))]
    return enkel(steg, '12 000 kr')


def u_5_633(g):
    har(g, 'Risken att en mobilskärm går sönder under ett år är 15 %.')
    steg = [li(r'Förväntad kostnad per år: \(\text{risk}\cdot\text{kostnad}\)', mt(r'0{,}15\cdot1\,800=270\text{ kr}')),
            li('Vad betyder svaret?', p('De flesta år går skärmen inte sönder. Men i genomsnitt över många år kostar '
                                         'skärmskadorna 270 kr per år.'))]
    return enkel(steg, '270 kr', 'Tänk dig 100 mobiler. Hur många skärmar går sönder, och vad kostar det per mobil?')


def u_5_485(g):
    har(g, 'i genomsnitt 0,5 % av kunderna en vattenskada')
    steg = [li('Andelen kunder som får en skada', mt(r'0{,}5\,\%=0{,}005')),
            li(r'Ersättning per försäkring: \(\text{andel}\cdot\text{ersättning per skada}\)',
               mt(r'0{,}005\cdot80\,000=400\text{ kr}')),
            li('Kontrollera med 1 000 försäkringar', p('5 skador på 80 000 kr ger 400 000 kr, alltså 400 kr per försäkring.'))]
    return enkel(steg, '400 kr per försäkring och år')


def u_5_486(g):
    har(g, 'cyklar som var och en är värd 12 000 kr')
    lika(g['rättSvar'], 360)  # låst i fellogg-2026-11-02-1319.test.js
    steg = [li('Tänk dig 100 försäkrade cyklar', p('3 av dem blir stulna, och bolaget betalar 12 000 kr för var och en.'),
               mt(r'3\cdot12\,000=36\,000\text{ kr}')),
            li('Fördela utbetalningen på alla 100 cyklar', mt(r'\frac{36\,000}{100}=360\text{ kr}'))]
    return enkel(steg, '360 kr per cykel och år', 'Tänk dig 100 försäkrade cyklar. Hur mycket betalar bolaget ut för dem, '
                                                   'och hur mycket blir det per cykel?')


def u_5_634(g):
    har(g, 'En cykelförsäkring kostar 300 kr per år.')
    steg = [li(r'Förväntad förlust utan försäkring: \(\text{risk}\cdot\text{cykelns pris}\)',
               mt(r'0{,}02\cdot12\,000=240\text{ kr per år}')),
            li('Jämför med vad försäkringen kostar', mt(r'300\text{ kr}\gt240\text{ kr}'),
               p('Försäkringen kostar mer än den förväntade förlusten. Därför kan försäkringsbolaget gå med vinst. Den som '
                 'inte har råd att köpa en ny cykel kan ändå vilja ha försäkringen.'))]
    return enkel(steg, 'Försäkringen kostar mer än den förväntade förlusten.')


def u_5_40(g):
    har(g, 'Risken att en viss komponent går sönder är 1 på 2 500')
    lika(g['rättSvar'], [4, 1800, 'C'])
    intro = ('En solcellspark har 10 000 solpaneler. Risken att en viss panel går sönder under ett år är 1 på 2 500.')
    a = [li(FORV, al(r'\frac1{2\,500}\cdot10\,000', r'=\frac{10\,000}{2\,500}=4'))]
    b = [li('Förväntat antal trasiga paneler', mt(r'\frac{10\,000}{2\,500}=4')),
         li(KOST, mt(r'4\cdot4\,500=18\,000\text{ kr}'))]
    c = [li('Ett förväntat antal är ett genomsnitt', p('Ett år kan två paneler gå sönder, ett annat år sex. Över många år '
                                                       'hamnar medelvärdet nära det förväntade antalet.')),
         li('Därför stämmer inte A och B', p('A påstår att antalet alltid blir exakt så stort och B att det aldrig kan bli '
                                             'större. Båda är fel, eftersom antalet varierar från år till år.'))]
    fc = ('Vilken tolkning av det förväntade antalet trasiga paneler är riktig?<br>A. Exakt så många paneler går sönder '
          'varje år.<br>B. Fler paneler än så kan inte gå sönder under ett år.<br>C. Sett över många år går i genomsnitt '
          'ungefär så många paneler sönder per år.')
    return flerdel([('Hur många paneler kan väntas gå sönder under ett år?', a, '4 paneler',
                     'Hur många gånger går 2 500 in i 10 000?', ''),
                    ('Det kostar 4 500 kr att byta en trasig panel. Hur stor kostnad för byten kan parken räkna med under '
                     'ett år?', b, '18 000 kr',
                     'Räkna först hur många paneler som väntas gå sönder. Vad kostar de tillsammans?', ''),
                    (fc, c, 'C', 'Kan antalet trasiga paneler bli olika stort olika år?', '')],
                   intro=intro, ledtrad='Förväntat antal är risken gånger antalet paneler. Fundera sedan på vad ordet '
                                        '”förväntat” betyder.',
                   rättSvar=[4, 18000, 'C'])


def u_5_228(g):
    har(g, 'Det förväntade antalet händelser är 30. Vad betyder detta bäst?')
    steg = [li(FORV, mt(r'0{,}12\cdot250=30')),
            li('Ett förväntat antal är ett genomsnitt', p('I en viss grupp på 250 personer kan det bli 25 eller 36 händelser. '
                                                          'Tittar man på många lika stora grupper hamnar medelvärdet nära 30.'))]
    return enkel(steg, 'Över många lika stora grupper väntas genomsnittet ligga nära 30, men en enskild grupp kan få fler '
                       'eller färre.')


def u_5_270(g):
    har(g, 'System A har felrisk 0,8 % vid 1 500 användningar.')
    steg = [li(FORV + ' för system A', mt(r'0{,}008\cdot1\,500=12')),
            li('Samma beräkning för system B', mt(r'0{,}015\cdot800=12')),
            li('Högre risk men färre användningar', p('B har nästan dubbelt så hög risk per användning men används ungefär '
                                                      'hälften så många gånger. Det förväntade antalet fel blir lika stort.'))]
    return enkel(steg, 'Samma förväntade antal')


def u_5_227(g):
    har(g, 'System A har haft 6 fel på 1 200 användningar.')
    steg = [li('Andelen fel i system A', mt(r'\frac{6}{1\,200}=0{,}005=0{,}5\,\%')),
            li('Andelen fel i system B', mt(r'\frac{8}{2\,000}=0{,}004=0{,}4\,\%')),
            li('Jämför andelarna, inte antalen', p('B har fler fel men har också använts många fler gånger. Andelen fel är '
                                                   'lägst i B.'))]
    return enkel(steg, 'System B')


def u_5_274(g):
    har(g, 'System A har felrisk 0,5 % och system B 0,7 % per användning.')
    steg = [li('Båda riskerna anges i procent per användning', p('Då kan de jämföras direkt.')),
            li('Den mindre procentsatsen är den lägre risken', mt(r'0{,}5\,\%\lt0{,}7\,\%'))]
    return enkel(steg, 'System A')


def u_5_484(g):
    har(g, 'Vilken risk är störst?')
    steg = [li('Skriv alla risker i decimalform', al(r'\frac{3}{2\,000}=0{,}0015', r'\frac1{400}=0{,}0025',
                                                     r'0{,}2\,\%=0{,}002', r'0{,}003')),
            li('Största decimaltalet är den största risken', mt(r'0{,}003\gt0{,}0025\gt0{,}002\gt0{,}0015'))]
    return enkel(steg, '0,003')


# --- Båda, minst en och ingen -------------------------------------------------------------------------------------

def u_5_67(g):
    har(g, 'Två oberoende säkerhetssystem misslyckas med sannolikheterna 0,02 respektive 0,03.')
    steg = [li('Servern stängs av bara om båda strömförsörjningarna slutar fungera',
               p('Det är två oberoende händelser som båda ska inträffa.')),
            li(BADA, mt(r'0{,}05\cdot0{,}04=0{,}002'))]
    return enkel(steg, '0,002 (0,2 %)', 'Vilken räkneregel gäller när två oberoende händelser båda ska inträffa?',
                 t='En server har två strömförsörjningar som fungerar oberoende av varandra. Under en månad slutar den ena '
                   'att fungera med sannolikheten 0,05 och den andra med sannolikheten 0,04. Servern stängs av bara om båda '
                   'slutar fungera. Hur stor är sannolikheten att servern stängs av under en månad?',
                 rättSvar='0.002', tolerans=1e-9)


def u_5_635(g):
    har(g, 'Ett larm består av två oberoende system.')
    steg = [li('Bedrägeriet slinker igenom bara om båda kontrollerna missar',
               al(r'P(\text{första missar})=0{,}04', r'P(\text{andra missar})=0{,}03')),
            li(BADA, mt(r'0{,}04\cdot0{,}03=0{,}0012=0{,}12\,\%'))]
    return enkel(steg, '0,12 %', 'Gör om procenten till decimalform. Båda kontrollerna ska missa.',
                 t='En bank granskar stora betalningar med två oberoende kontroller. Den första kontrollen missar ett '
                   'bedrägeri med sannolikheten 4 % och den andra med sannolikheten 3 %. Hur stor är risken att ett '
                   'bedrägeri slinker igenom båda kontrollerna?',
                 kgInstruktion=None, rättSvar=0.0012, svarFormat='sannolikhet', tolerans=1e-9)


def u_5_232(g):
    har(g, 'Ett fel upptäcks av två larm som fungerar oberoende av varandra.')
    lika(g['rättSvar'], [0.0006, 0.0494])
    a = [li(BADA, mt(r'0{,}02\cdot0{,}03=0{,}0006=0{,}06\,\%'))]
    b = [li('Inget larm missar: båda upptäcker felet', mt(r'0{,}98\cdot0{,}97=0{,}9506')),
         li(r'Minst ett missar: \(1-P(\text{inget missar})\)', al(r'1-0{,}9506', r'=0{,}0494=4{,}94\,\%'))]
    return flerdel([('', a, '0,0006 (0,06 %)', 'Båda larmen ska missa. Hur kombinerar man två oberoende sannolikheter som '
                                                'båda ska inträffa?', ''),
                    ('', b, '0,0494 (4,94 %)', 'Motsatsen till att minst ett larm missar är att båda upptäcker felet.', '')],
                   ledtrad='I a ska båda larmen missa. I b är det lättare att räkna motsatsen: att inget larm missar.',
                   tolerans=[1e-9, 1e-9])


def u_5_22(g):
    har(g, 'Ett larmsystem har tre oberoende sensorer.')
    lika(g['rättSvar'], [0.008, 0.992])
    steg = [li(KOMP + ' för en sensor', mt(r'P(\text{missar})=1-0{,}8=0{,}2')),
            li('Inget larm: alla tre sensorer missar', mt(r'0{,}2\cdot0{,}2\cdot0{,}2=0{,}008')),
            li(r'Larm är motsatsen till inget larm', mt(r'1-0{,}008=0{,}992'))]
    return enkel(steg, 'inget larm 0,008 (0,8 %) och larm 0,992 (99,2 %)', tolerans=[1e-9, 1e-9])


def u_5_230(g):
    har(g, 'Risken att tåget är försenat är 10 %')
    steg = [li('Inget fordon är försenat: båda är i tid', mt(r'0{,}90\cdot0{,}80=0{,}72')),
            li(MINST, mt(r'1-0{,}72=0{,}28=28\,\%'))]
    return enkel(steg, '0,28 (28 %)', rättSvar=0.28, svarFormat='sannolikhet', tolerans=1e-9)


def u_5_231(g):
    har(g, 'Risken för regn är 5 % på lördag och 10 % på söndag.')
    steg = [li(KOMP + ' för varje dag', al(r'P(\text{uppehåll lördag})=0{,}95', r'P(\text{uppehåll söndag})=0{,}90')),
            li(BADA, mt(r'0{,}95\cdot0{,}90=0{,}855'))]
    return enkel(steg, '0,855 (85,5 %)')


def u_5_233(g):
    har(g, 'Wilma säger att risken att minst en av dem inträffar')
    steg = [li('Ingen av händelserna inträffar', mt(r'0{,}85\cdot0{,}75=0{,}6375')),
            li(MINST, mt(r'1-0{,}6375=0{,}3625=36{,}25\,\%')),
            li('Varför summan blir för stor', p('När 15 % och 25 % läggs ihop räknas fallet där båda inträffar två gånger. '
                                                'Det fallet har sannolikheten'),
               mt(r'0{,}15\cdot0{,}25=0{,}0375'), p('och dras bort en gång:'), mt(r'40\,\%-3{,}75\,\%=36{,}25\,\%'))]
    return enkel(steg, '36,25 % är rätt, eftersom fallet där båda inträffar annars räknas två gånger.')


def u_5_490(g):
    har(g, 'Risken för en olycka är 1 på 1 000 000 per resa.')
    exakt = 1 - (1 - 1e-6) ** 500
    nara(exakt, 0.000499875, 1e-9)
    steg = [li(KOMP + ' för en resa', al(r'P(\text{ingen olycka})', r'=1-0{,}000001', r'=0{,}999999')),
            li('Ingen olycka på någon av de 500 resorna', mt(r'0{,}999999^{500}\approx0{,}99950')),
            li(MINST, mt(r'1-0{,}999999^{500}\approx0{,}0005')),
            li('Jämför med en snabb uppskattning', p('500 resor med risken en på en miljon ger ungefär'),
               mt(r'500\cdot0{,}000001=0{,}0005'), p('När risken per resa är så liten blir uppskattningen nästan exakt.'))]
    # rättSvar 0,0005, toleransen 0 och ”Avrunda till fyra decimaler.” är låsta i fellogg-2026-11-02-1319.test.js.
    return enkel(steg, r'\(0{,}0005\)')


def u_5_68(g):
    har(g, 'I ett spel kastas tre tärningar.')
    steg = [li('Sexa har sannolikheten 1/6 och annat tal 5/6 på varje tärning', p('Tärningarna påverkar inte varandra, så '
                                                                                  'sannolikheterna multipliceras.')),
            li('Ingen sexa och tre sexor: en väg var', al(r'P(0)=\left(\tfrac56\right)^3=\tfrac{125}{216}',
                                                          r'P(3)=\left(\tfrac16\right)^3=\tfrac1{216}')),
            li('Exakt en sexa: den kan komma på första, andra eller tredje tärningen',
               mt(r'P(1)=3\cdot\tfrac16\cdot\tfrac56\cdot\tfrac56=\tfrac{75}{216}')),
            li('Exakt två sexor: tärningen utan sexa kan vara vilken som helst av de tre',
               mt(r'P(2)=3\cdot\tfrac16\cdot\tfrac16\cdot\tfrac56=\tfrac{15}{216}')),
            li(r'Förväntat resultat per spel: summan av \(\text{utbetalning}\cdot\text{sannolikhet}\)',
               p('Räkna först utbetalningen gånger antalet utfall av de 216:'),
               al(r'-60\cdot125=-7\,500', r'40\cdot75=3\,000', r'140\cdot15=2\,100', r'240\cdot1=240'),
               al(r'\frac{-7\,500+3\,000+2\,100+240}{216}', r'=\frac{-2\,160}{216}=-10\text{ kr}')),
            li('Förväntat resultat på 1 000 spel', mt(r'-10\cdot1\,000=-10\,000\text{ kr}'))]
    return enkel(steg, 'en förlust på ungefär 10 000 kr')


def u_5_640(g):
    har(g, 'Ett lotteri kostar 20 kr per lott.')
    steg = [li(r'Förväntad vinst per lott: summan av \(\text{vinst}\cdot\text{sannolikhet}\)',
               al(r'0{,}1\cdot100+0{,}1\cdot50+0{,}8\cdot0', r'=15\text{ kr}')),
            li('Dra bort vad lotten kostar', mt(r'15-20=-5\text{ kr}'))]
    return enkel(steg, 'en förlust på 5 kr per lott i genomsnitt', svarFormat='vinst_forlust')


# --- Jämföra risker: procent och procentenheter -------------------------------------------------------------------

def u_5_273(g):
    har(g, 'Risken för ett fel minskar från 2,0 % till 1,2 %.')
    steg = [li('Minskningen i procentenheter', mt(r'2{,}0-1{,}2=0{,}8')),
            li(REL, mt(r'\frac{0{,}8}{2{,}0}=0{,}40=40\,\%'))]
    return enkel(steg, '40 %', 'Skilj på procentenheter och procent. Jämför minskningen med den ursprungliga risken.',
                 t='När en butik bytte kassasystem minskade risken för ett felaktigt kvitto från 2,0 % till 1,2 %. Med hur '
                   'många procent minskade risken?',
                 svarFormat='procent', svarEnhet='%')


def u_5_487(g):
    har(g, 'Risken för en sjukdom ökar från 2 på 1 000 till 3 på 1 000. Med hur många procent')
    steg = [li('Ökningen', mt(r'3-2=1\text{ fall per }1\,000')),
            li(REL, mt(r'\frac{1}{2}=0{,}5=50\,\%'))]
    return enkel(steg, '50 %', 'Jämför ökningen med den gamla risken, 2 på 1 000.', svarEnhet='%')


def u_5_488(g):
    har(g, 'Hur många procentenheter är den absoluta riskökningen?')
    steg = [li('Skriv riskerna i procent', al(r'\frac{5}{1\,000}=0{,}5\,\%', r'\frac{12}{1\,000}=1{,}2\,\%')),
            li(PE, mt(r'1{,}2-0{,}5=0{,}7'))]
    return enkel(steg, '0,7 procentenheter', 'Gör först om båda riskerna till procent. Hur många av 100 är 5 av 1 000?',
                 t='När det blev isigt ökade risken för en cykelolycka under en månad från 5 på 1 000 till 12 på 1 000 '
                   'cyklister. Hur många procentenheter ökade risken?',
                 rättSvar=0.7, svarEnhet='procentenheter')


def u_5_489(g):
    har(g, 'En åtgärd halverar risken för en skada från 0,8 % till 0,4 %.')
    steg = [li('Förväntat antal halkolyckor med den gamla risken', mt(r'0{,}008\cdot50\,000=400')),
            li('Förväntat antal halkolyckor med den nya risken', mt(r'0{,}004\cdot50\,000=200')),
            li('Skillnaden', mt(r'400-200=200'))]
    return enkel(steg, '200 färre halkolyckor', 'Räkna det förväntade antalet halkolyckor med den gamla och med den nya risken.',
                 t='När kommunen sandar gångvägarna oftare halveras risken för en halkolycka under vintern från 0,8 % till '
                   '0,4 %. Hur många färre halkolyckor kan förväntas bland kommunens 50 000 invånare under en vinter?')


def u_5_491(g):
    har(g, 'En medicin minskar risken för en komplikation från 5 % till 4 %.')
    steg = [li('Minskningen i procentenheter', mt(r'5-4=1')),
            li(REL, mt(r'\frac{1}{5}=0{,}2=20\,\%'))]
    return enkel(steg, '20 %', 'Jämför minskningen med den ursprungliga risken, 5 %.', svarEnhet='%')


def u_5_636(g):
    har(g, 'Risken för en sjukdom ökar från 5 på 10 000 till 8 på 10 000.')
    steg = [li('Ökningen', mt(r'8-5=3\text{ fall per }10\,000')),
            li(REL, mt(r'\frac{3}{5}=0{,}6=60\,\%'))]
    return enkel(steg, '60 %', 'Hur många fler fall per 10 000 blev det? Jämför med det gamla antalet.', tolerans=1e-9,
                 svarEnhet='%')


def u_5_637(g):
    har(g, 'Risken för en skada minskar från 1,2 % till 0,9 %.')
    steg = [li(PE, mt(r'1{,}2-0{,}9=0{,}3')),
            li('Jämför med minskningen i procent', p('Räknat från 1,2 % är minskningen'),
               mt(r'\frac{0{,}3}{1{,}2}=0{,}25=25\,\%'), p('Frågan gäller procentenheter, så svaret är 0,3.'))]
    return enkel(steg, '0,3 procentenheter',
                 t='Efter att en skola satt upp skyddsnät i idrottshallen minskade risken för en skada under en lektion '
                   'från 1,2 % till 0,9 %. Hur många procentenheter minskade risken?')


def u_5_632(g):
    har(g, 'Diagrammet visar ungefärliga antal dödsfall per miljard resta kilometer')
    steg = [li('Läs av diagrammet', al(r'\text{bil: }3', r'\text{buss: }0{,}4')),
            li('Hur många gånger större: dela värdena', mt(r'\frac{3}{0{,}4}=7{,}5'))]
    return enkel(steg, '7,5 gånger', kgInstruktion=None)


def u_5_492(g):
    har(g, 'En rubrik säger ”Risken fördubblas!”.')
    steg = [li('Relativ risk: hur många gånger större', mt(r'\frac{2}{1}=2'), p('Risken har fördubblats, så rubriken stämmer.')),
            li('Absolut risk: hur stor andel som drabbas', mt(r'\frac{2}{100\,000}=0{,}002\,\%'),
               p('Det är fortfarande mycket få som drabbas.'))]
    return enkel(steg, 'Den relativa risken fördubblades, men den absoluta risken är fortfarande mycket liten.')


def u_5_493(g):
    har(g, 'Vilket mått beskriver bäst hur många fler personer som drabbas i en grupp?')
    steg = [li('Absolut riskökning: skillnaden mellan riskerna', p('Om risken ökar från 2 på 1 000 till 5 på 1 000 drabbas '
                                                                   '3 fler av varje 1 000 personer.')),
            li('Relativ riskökning jämför med den gamla risken', mt(r'\frac{5-2}{2}=1{,}5=150\,\%'),
               p('Det säger hur mycket större risken blev, men inte hur många fler som drabbas.'))]
    return enkel(steg, 'Absolut riskökning', 'Vilket av måtten är en skillnad mellan två risker, och vilket jämför i procent '
                                             'med den gamla risken?')


# --- Falskt positiva ----------------------------------------------------------------------------------------------

def u_5_570(g):
    har(g, 'En sjukdom finns hos 1 % av befolkningen.')
    lika(95 * 118, 19 * 590)
    steg = [li('Tänk dig 10 000 personer', al(r'\text{sjuka: }0{,}01\cdot10\,000=100', r'\text{friska: }10\,000-100=9\,900')),
            li('Sjuka som testar positivt', mt(r'0{,}95\cdot100=95')),
            li('Friska som ändå testar positivt', mt(r'0{,}05\cdot9\,900=495')),
            li(r'Andelen sjuka bland de positiva: \(\dfrac{\text{sjuka positiva}}{\text{alla positiva}}\)',
               al(r'\frac{95}{95+495}=\frac{95}{590}', r'\approx0{,}161=16\,\%')),
            li('Varför andelen blir så liten', p('Sjukdomen är ovanlig. Några procent falskt positiva bland alla friska blir '
                                                 'därför många fler än de sjuka som testar positivt.'))]
    return enkel(steg, 'ungefär 16 %', kgInstruktion=None, rättSvar='19/118', tolerans=1e-9, svarEnhet=None)


ANDRINGAR = andringar(globals())


def med_format(fn):
    """Bråksvar får formatet sannolikhet, så att rätt avrundade decimaltal och procent också godtas."""
    def ny(g):
        d = fn(g)
        r = d.get('rättSvar', g.get('rättSvar'))
        if isinstance(r, str) and re.fullmatch(r'\d+/\d+', r):
            d['svarFormat'] = 'sannolikhet'
        return d
    return ny


ANDRINGAR = {k: med_format(f) for k, f in ANDRINGAR.items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
