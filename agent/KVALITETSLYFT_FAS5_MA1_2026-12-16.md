# Kvalitetslyftet fas 5 i Ma1a (2026-12-16)

Redaktionell granskning av Ma1a i `uppgifterma1.js`, område för område i planeringens ordning (kapitel 3 först:
procent, förändringsfaktor, upprepade förändringar, index, ränta, amortering, potensregler). Varje område läses som ett
träningspass: språk som i en lärobok, variation, realistiska sammanhang och lösningar som förklarar. Svaren räknas om
för hand; texter ändras bara där de gör uppgiften sämre för eleven.

## Område `procent` (Procentuella förändringar och jämförelser, 57 uppgifter)

Bygg: `tools/bygg-fas5-ma1-procent-2026-12-16.py --skriv` (16 uppgifter). Test:
`tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js`.

| Id | Före | Efter |
|---|---|---|
| 3.548 | provvariant av uppgift 22, samma fråga som originalet (”hur många procent skatt”) | lön efter skatt: 28 000 kr, 23 % skatt → 21 560 kr |
| 3.549 | som ovan | baklänges: 24 000 kr efter 25 % skatt → lön före skatt 32 000 kr |
| 3.551 | provvariant av uppgift 24, samma fråga som originalet (”vad betalar familjen”) | avdraget jämfört med hela priset: 6 000/80 000 = 7,5 % |
| 3.552 | som ovan | baklänges: betalade 62 000 kr, utan avdrag 65 000 kr, 20 % avdrag → arbetskostnad 15 000 kr |
| 3.79, 3.445, 3.446, 3.447, 3.69 | ”En vara kostar …”, ”Ett pris sänks …”, två jackor i följd | diskmaskin, gymkort, hörlurar, skor och jeans; svaren oförändrade |
| 3.449, 3.450 | ”Ett antal ökar från 60 till 75.” | skolkör och innebandylag; 3.450 har fått en kontroll om fel jämförelsegrund |
| 3.235–3.237, 3.239 | ”Andelen ökar från 30 % till 38 %.” | cyklister, fast telefon, ekologiska varor, dieselbilar; svaren oförändrade |
| 3.200 | ”Hur många elever är det?” | ”Hur många elever är närvarande?” |

- Lärarens original (3.547 och 3.550) står kvar. Varianterna har `kallaProv` kvar men prövar nu andra steg i samma
  tillämpning: framåt, baklänges och jämförelse med rätt helhet.
- Ledtråden ”Procent betyder hundradelar. Delen = andelen · det hela.” passade inte på procentuella förändringar. Den är
  ersatt med en fråga för just uppgiften i 3.445, 3.446, 3.447, 3.449 och 3.450.
- Lösningarna i de ändrade uppgifterna följer FACITMALL med rubriker för just uppgiften och kontroll där den tillför något.
- Lämnat: drillen 3.440–3.444 och 3.22 (mängdträning på nivå 1), provuppgiften 8.01 och problemlösningen på nivå 3–5,
  som redan har egna sammanhang och fullständiga lösningar.

Kontroller:
- `tools/kg-sjalvrattning-kontroll.cjs` på de 16 korten med godkända och underkända svar: inga fel. Svaret 8 på 3.551
  godtas, eftersom 7,5 avrundat till heltal är 8 och frågan inte anger precision (användarbeslut 2026-10-19).
- Kunskapsgymmets träningsvy med ledtråd och lösning på mobil och dator, utan sidfel. Skärmbilder av 3.548, 3.549,
  3.551, 3.552, 3.450, 3.237 och 3.447 är genomlästa (bland annat 3.551 och 3.552 på mobil).
- `tools/ma1-prov-varianter.test.js` kontrollerade de gamla svaren för varianterna av uppgift 24. Raden är ändrad till de
  nya frågorna och kontrollerar nu även uppgift 22.
- Validatorn: inga fynd för de ändrade uppgifterna. Tre äldre tester faller på samma sätt före och efter ändringen
  (`felrapporter-2026-10-23-1408` och `ma1-procent-villkor-2026-11-02`: `bankBildadresser is not defined`;
  `sprak-2026-11-17`: ”Välj ett alternativ” i 2.540 och 2.546). De rör inte detta område.

## Område `forandringsfaktor` (Förändringsfaktor, 44 uppgifter)

Bygg: `tools/bygg-fas5-ma1-forandringsfaktor-2026-12-16.py --skriv` (39 uppgifter). Test: samma testfil som ovan.

Det största problemet var lösningarna och ledtrådarna, inte uppgiftstexterna:

- 24 uppgifter hade samma mallfacit (”Förändringsfaktor: 1+p vid ökning och 1−p vid minskning …”, ”Förändringsfaktorns
  avvikelse från 1 är förändringen i procent”). Flera delkort hade bara svaret (”0,86”) eller en metodrad utan räkning
  som facit (3.100, 3.101, 3.103, 3.150, 3.158). Alla har nu en lösning med rubriker för just uppgiften, till exempel
  ”Telefonen behåller 82 % av sitt värde” eller ”Nu är reapriset, 1 088 kr, det gamla priset”.
- 3.471–3.481 hade samma ledtråd, även när den inte passade. 3.159 hade en ledtråd som gick åt fel håll. Alla har nu
  egna ledtrådar som pekar mot nästa tanke utan att ge svaret.
- 3.480 hade svarsraden ”500 k r”.
- 3.102 ber eleven lösa ekvationen grafiskt, men facit faktoriserade. Facit har nu grafen till \(y=q(1{,}5-0{,}5q)\)
  och linjen \(y=1\) med skärningspunkterna, och pq-formeln som alternativ.
- 3.32, 3.152 och 3.543 hade rubriken ”Steg 1” eller inga rubriker; de har fått rubriker som säger vad som görs.

Variation (nya tal, svaren omräknade):

| Id | Före | Efter |
|---|---|---|
| 3.153 | ”Ett pris multipliceras med 1,12” (samma som 3.159 a och 3.240) | medlemsavgift · 1,04 → 4 % |
| 3.240 | faktorn 1,12 | tåglinje, 1,19 → 19 % |
| 3.241 | faktorn 0,93 (samma som 3.159 b) | koldioxidutsläpp, 0,97 → 3 % |
| 3.242 | 1,006 (omvändningen av 3.476) | mjölkpris, 1,015 → 1,5 % |
| 3.473 | 1,35 (omvändningen av 3.157) | ”1,42 gånger så många cyklar” → 42 % |
| 3.474 | 0,94 (omvändningen av 3.33) | 0,92 → 8 % |
| 3.475 | 150 % (samma som 3.158 c) | 120 % → 2,2 |

Nya sammanhang med oförändrade svar: 3.29 (mobiltelefon), 3.151 (busskort), 3.157 (kaffe), 3.243 (fåglar vid en sjö),
3.481 (glassförsäljning), 3.479 (tröja), 3.480 (årskort i simhallen), 3.30 (skidskor), 3.31 (vinterkängor), 3.100
(elcykel), 3.103 (konsertbiljett) och 3.154 (badrumsrenovering). 3.31, 3.100, 3.154, 3.479 och 3.480 har fått `kr` som
svarsenhet, och delkortet 3.100 b får priset före höjningen i sin fråga.

Lämnat: rena övningar 3.05, 3.155, 3.158 och 3.184 (mängdträning på nivå 1–2), uppgiftstexterna i 3.28, 3.101, 3.150
och 3.159, och 3.682–3.685 och 8.07 (egna sammanhang och lösningar med rubriker). 3.159 b godtar −7 men inte 7, som
tidigare. En instruktion om minustecken provades men togs bort (användarbeslutet 2026-11-17 om ”tecken”).

Kontroller:
- `tools/kg-sjalvrattning-kontroll.cjs` på hela området (73 kort) med godkända och underkända svar: inga fel.
- Träningsvyn med ledtråd och lösning på mobil och dator för 12 kort, utan sidfel. Genomlästa: 3.102 a (grafen), 3.30 b,
  3.159 b.
- Validatorn: inga fynd i området. Den hittade först att 3.474 och 3.481 var nästan likadana; 3.481 fick ett sammanhang.
- Äldre tester som nämner området: samma resultat före och efter (två fel i `sprak-2026-11-17` och
  `felrapporter-2026-10-23-1408` fanns redan före ändringen).

## Område `upprepade_forandringar` (Upprepade förändringar, 59 uppgifter)

Bygg: `tools/bygg-fas5-ma1-upprepade-forandringar-2026-12-16.py --skriv` (51 uppgifter). Byggstenarna (`enkel`,
`flerdel`, `kor`) ligger sedan detta område i `tools/fas5_hjalp.py`.

- 35 uppgifter hade mallfacit (”Samma förändring n gånger: nytt = startvärde · qⁿ”, ”Upprepade förändringar: multiplicera
  förändringsfaktorerna”, metodtexten som facit eller ”Steg 1:”). Åtta uppgifter hade delkort med bara svaret som facit.
  Alla har nu lösningar med rubriker för just uppgiften, ofta med ett ”Vanligt fel” (två sänkningar med 20 % är inte
  40 %) eller en jämförelse med att addera procenttalen.
- Serierna 3.482–3.488, 3.489–3.493 och 3.494–3.497 hade samma ledtråd och abstrakt text (”Ett värde ökar med 6 % per år
  i 3 år”). De har fått egna sammanhang (simhall, schackklubb, tv-rea, lön, konsertbiljett, aktier, förrådslokal, moped,
  parkeringsplats, ort, skola, kafé, tidning, webbplats) och egna ledtrådar.
- ”Höjs med x % och sänks med x %” fanns i sju versioner. 3.107 (cykel, 15 %/15 % → 3 910 kr och 2,25 %) och 3.488
  (+10 %/−5 % → 4,5 %) har nya tal; de övriga har egna sammanhang.
- 3.164 var samma uppgift som 3.543 (p = 20). Nu: harar som minskar och ökar med p %, 84 % kvar, p = 40. (Först 91 %
  och p = 30, men det krockade med svaret i 3.655; `ma1-omgang-c-2026-10-24.test.js` kräver olika svar i området.)
- 3.199 frågade efter en procentuell förändring som skulle skrivas negativ (”En sänkning skrivs som ett negativt tal”).
  Den frågar nu hur många procent priset måste sänkas, svar 16,7.
- 3.163 och 3.165 hade fel avrundade svar (8 270,52 som 8 270 och 27 258,88 som 27 260). rättSvar är nu exakt, och
  svarsraden säger 8 271 kr respektive 27 259 kr. 3.489 och 3.493 har också exakta värden.
- 3.192 hade avrundningskravet i uppgiftstexten; det står nu i kgInstruktion (huvuduppgift och delkort).
- 3.653 hade en trasig formel i facit (saknat \]).
- 3.160 löser en andragradsekvation och har nu grafen till y = (1 + r)(1,3 − r) och linjen y = 1,32, med pq-formeln som
  alternativ. 3.61 löses grafiskt med ett digitalt verktyg och förklarar varför det finns två lösningar.
- Långa formelrader är brutna så att de ryms på mobilen.

Lämnat: 3.06, 3.34, 3.35, 3.58, 3.168, 3.190 och provuppgifterna 8.06 och 8.16 (egna sammanhang och lösningar med
rubriker). 3.108 och 3.191 fick bara nya sammanhang; 3.191 fick också en ny lösning, eftersom formeln var för bred.

Efterjustering: `tools/bygg-fas5-ma1-efterjustering-2026-12-16.py` skriver om lösningen i 3.152 (förändringsfaktor),
där tre formelrader var bredare än mobilskärmen. Byggskripten hoppar över uppgifter som redan är markerade, så rättelser
i redan inskrivna uppgifter går via det skriptet.

Kontroller:
- `tools/kg-sjalvrattning-kontroll.cjs` på hela området (80 kort) med godkända och underkända svar. Tre svar godtas som
  jag först listade som fel. Två beror på att Kunskapsgymmet godtar ±1 i sista siffran för stora tal (8 270 för 8 270,52
  och 27 258 för 27 258,88), som även gällde före ändringen. Det tredje, 6 000 för 5 627,54, är korrekt avrundat till
  en värdesiffra (användarbeslut 2026-10-19).
- Träningsvyn med lösning på mobil och dator för alla kort i de tre områdena, med en ny kontroll av formler och figurer
  som är bredare än skärmen. Inga fynd i förändringsfaktor och upprepade förändringar. I procentområdet finns fem äldre
  lösningar med för breda formler (3.03, 3.66, 3.129, 3.187, 3.216); de åtgärdas i nästa omgång. Genomlästa
  skärmbilder: 3.160 (grafen).
- Validatorn: inga fynd i området. Äldre tester som nämner området: samma resultat före och efter, utom
  `ma1-omgang-c-2026-10-24` (se 3.164 ovan).

## Procent, andra omgången (2026-12-16)

Skript: `tools/bygg-fas5-ma1-procent-del2-2026-12-16.py`. Fem äldre lösningar i `procent` hade formler med ⇒-kedjor
som var bredare än mobilskärmen och rubriken ”Steg 1:” eller inga rubriker: 3.03, 3.66, 3.129, 3.187 och 3.216. De
har nu rubriker för just uppgiften, en formel per rad och en kontroll. Svaren är oförändrade.

- 3.03 säger ”vinkeln \(A\)” i stället för bara ”\(A\)”.
- 3.129 och 3.187 hade ledtrådar med den färdiga ekvationen; de pekar nu mot hur ekvationen ställs upp.
- 3.216 hade steg utanför deluppgifternas lösningar. Lösningen är nu delad i a), b) och c), och b) har ett exempel med
  100 kr.

Kontroller:
- `tools/kg-sjalvrattning-kontroll.cjs` klarar bara kort med ett svarsfält. För uppgifter med flera svarsfält har jag
  kört Kunskapsgymmets `delSvarRatt` fält för fält med uppgiftens format, enhet och tolerans. Godtas: 60 000 kr, 25 %,
  likvärdiga uttryck i 3.216 c (100p/(100 − p) och (100/(100 − p) − 1) · 100), 63,16 och 22,1°. Underkänns: 95 000,
  20, p, 63, 5:8, 1,6 och Amir. Tidigare områden testades bara med ett fält per svar, så de kontrollerna gäller.
- Mobilvyn med lösning: inga för breda formler kvar i området. Genomlästa skärmbilder: 3.03 och 3.216.
- Validatorn: inga fynd. Äldre Ma1-tester: samma 16 misslyckas före och efter (sympy saknas i miljön,
  `bankBildadresser`).

## Index (2026-12-16)

Skript: `tools/bygg-fas5-ma1-index-2026-12-16.py`, 47 av 52 uppgifter. Lämnade: pilotuppgifterna 3.459–3.463.
3.234 (blöjpaket) och 3.27 lades till i en andra körning; 3.27 hade en lösning utan rubrik.

Brister och åtgärder:
- 18 uppgifter hade mallfacit utan rubriker för uppgiften: ”Index: värde/basvärde = index/100”, ”Jämför två index med
  en kvot” och ”Nytt basår: dela med det nya basårets index” följt av en enda formel. 3.109 hade ”Steg 1:”, 3.73 hade
  en del av lösningen utanför deluppgiften c), och 3.639 hade en trasig mening. Alla lösningar har nu rubriker för
  just uppgiften, och de vanliga felen står där de hör hemma (11 indexenheter är inte 11 %, 37 − 19 är inte
  köpkraftens förändring, index flyttas inte lika många enheter vid basbyte).
- Delkorten i 3.25, 3.26 och 3.73 hade huvuduppgiftens ledtråd (”I c behöver du …”); varje del har nu en egen.
- Kloner med egna sammanhang: 3.455–3.458 (livsmedel, hyror, tv-apparater som blivit billigare, byggkostnader),
  3.464–3.467 (elpris, begagnade bilar, löneindex, hyror), 3.04/3.74 (kaffe, bussresenärer), 3.228/3.233
  (vattenavgift, konsertbiljetter). 3.468–3.470 har egna ledtrådar.
- Abstrakta uppgifter (”Basårets värde är 200 …”) har fått sammanhang: busskort, elevantal, pizza, museibesökare,
  laxar i en älv och datorspel. Nya svar där storheten ändrades: 3.229 (1 200 laxar) och 3.231 (72 000 besökare).
  3.230 (bensinpris, basbyte) har exakt rättSvar 100/115 · 100, så att både 87 och 86,96 godtas.
- 3.76 hade rättSvar ”307.20” som text, och då underkändes 307 kr. Nu 307,2.
- Delkortet 3.73 c) frågade hur många procent köpkraften ”förändrats”, och eleven visste inte om svaret skulle vara
  negativt. Delkortet visas efter b) och frågar nu hur mycket köpkraften har minskat. Uppgiften på papper är oförändrad.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på 53 kort med godkända och underkända svar. Enda avvikelsen: 13 godtas för 13,1 i
  3.73 c), eftersom Kunskapsgymmet godtar korrekt avrundade svar. −13,1 godtas inte som svar på hur mycket köpkraften
  har minskat, och det är rimligt.
- Mobil och dator med lösning för alla 57 kort: inga för breda formler. Genomlästa skärmbilder: 3.73 c) och 3.109.
- Validatorn: inga fynd i området, INFO i Ma1 198 → 194 (mallserierna borta). Alla 23 tester som läser Ma1-banken ger
  samma resultat före och efter (de som misslyckas saknar sympy eller `bankBildadresser` i miljön).

## Ränta (2026-12-16)

Skript: `tools/bygg-fas5-ma1-ranta-2026-12-16.py`, alla 51 uppgifter.

Brister och åtgärder:
- Mallfacit: ”Ränta: räntan = räntesats · kapital” (10 uppgifter), ”Räntan läggs till kapitalet varje år. Multiplicera
  med årets förändringsfaktor n gånger.” (7), ”Samma förändring n gånger” (2), ”Förändringsfaktor: 1 + p …” och ”Nytt
  värde: …”. Alla har nu rubriker för uppgiften, och kontroller där de hjälper (andra årets ränta är större, åtta års
  ränta är mer än 8 · 3,5 %).
- Trasiga lösningar: 3.522–3.524 visade potenser som ”1,04 3”, 3.526 och 3.672 saknade punkt efter rubriken, och 3.88
  hade fel decimaler (8 908,2656 i stället för 8 908,2664).
- 3.186 hade \frac{100}{4}{,}2 i uppgiften, som visades som 100/4 följt av ”,2”. Nu \frac{100}{4{,}2}.
- 3.83 beskrev inte kontona på papper; räntesatserna stod bara i flervalsalternativen, och uppgiften var samma som
  3.255. Nu ett tal: hur många kronor mer ränta det bättre kontot ger (24 kr, nivå 2).
- Kloner med egna sammanhang: 3.514–3.516 (körkortssparande, schackklubbens kassa, arv), 3.518–3.521 (barnsparkonto,
  klubbhus, sommarlön, företag), 3.522–3.524 (Elsa, Omar, försäljning av en sommarstuga) och 3.85 (mormor).
- 3.521–3.524 har exakta svar i stället för avrundade (2 497,28 i stället för 2 497), så att exakta svar godtas.
- Delkorten i 3.40, 3.88 och 3.127 började med olika inledningar; nu samma inledning i alla delar.
- `felrapporter-2026-10-12-0958.test.js` krävde att 3.127 c) inte nämner lånet (den äldre regeln om egna data i
  delkort). Den ersattes 2026-11-27 av regeln om samma inledning, och testet kontrollerar nu den. Samma test väntade sig
  vanligt mellanslag i ”12 000 kr”; byggverktyget skriver hårt mellanslag.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på 59 kort. Godtas utöver facit: 0,045 för 4,5 % (procentformatet godtar
  decimalform), 900 för 946,22 och 7,5 för 7,47 (korrekt avrundat).
- **Fel i Kunskapsgymmet (inte åtgärdat, gäller före ändringen):** i 3.186 a) fastnar rättningen i en oändlig loop när
  svaret är `15000*1,42^n` (eller `1.42`). `formatRatt` och `algebraicallyEquivalent` svarar direkt, så felet sitter i
  `delSvarRatt` i `index.html`. En elev som skriver 1,42 i stället för 1,042 kan alltså frysa fliken. `2*1,5^n` fungerar.
  Felet behöver rättas i Kunskapsgymmets kod.
- Mobil och dator med lösning för alla 59 kort: inga för breda formler. Genomlästa skärmbilder: 3.86 och 3.186 c).
- Validatorn: inga fynd i området, INFO i Ma1 194 → 187. Tester som läser Ma1-banken: samma resultat före och efter
  (efter ändringen av testet ovan).

## Amortering (2026-12-16)

Skript: `tools/bygg-fas5-ma1-amortering-2026-12-16.py`, alla 50 uppgifter.

Brister och åtgärder:
- Mallfacit: ”Rak amortering: lika stor amortering varje gång, räntan räknas på den skuld som är kvar” (13 uppgifter,
  ofta som rubrik till en enda division), ”Ränta: räntan = räntesats · kapital” (6), ”Nyckelidé: Skilj på amortering
  och ränta …” (3.41, 3.95) och ”Steg 1:” (3.125, 3.204). Alla har nu rubriker för uppgiften.
- Trasiga formler: 3.531–3.534 hade enheten inne i formeln (”40 000 k r”), och 3.99 hade decimalkomma utan klamrar
  (2\,738,55). 3.99 c) hade svar utan rubrik.
- Kloner med egna sammanhang: 3.527/3.528 (fönsterbyte, fotbollsmål), 3.529/3.530 (lån utan amortering, uppehåll i
  bolånet), 3.531/3.532 (båtbrygga, släpvagn), 3.533/3.534 (kylrum, elbil) och 3.94/3.96 (motorcykel, solceller). Lån
  utan sammanhang i 3.09, 3.42, 3.90, 3.92, 3.185, 3.245, 3.246, 3.249 och 3.666 har fått sammanhang med samma tal.
  ”Ett lån på …” som inledning i 11 uppgifter (validatorns `REPEATED_OPENING`); nu 6.
- 3.204: merkostnaden var 12,6 %, och rättningen godtog 10, eftersom 12,6 avrundat till en värdesiffra är 10. Det
  var just butikens felaktiga påstående. Varken `svarVardesiffror` eller en avrundningsinstruktion stoppar det, så
  månadsbeloppet är nu 650 kr i stället för 620 kr. Merkostnaden är 17,4 %, och 10 underkänns.
- Delkorten i 3.43 och 3.221 hade huvuduppgiftens ledtråd; nu egna. svarEnhet kr eller månader är tillagd där den
  saknades.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på 56 kort med godkända och underkända svar: inga avvikelser.
- Mobil och dator med lösning för alla 54 kort: först nio för breda formler (bland annat summor som
  60 000 + 55 000 + … = 390 000), som nu är radbrutna. Genomläst skärmbild: 3.99.
- Validatorn: inga fynd i området, INFO i Ma1 187 → 183. Tester som läser Ma1-banken: samma resultat före och efter.

Leveransen går nu via ett skript med `set -e` (scratchpad `leverera.sh`), eftersom en konflikt vid `stash pop`
förra gången stoppade committen i Uppgiftslabbet men inte synken till Kunskapsgymmet. Banken i Kunskapsgymmet var
ändå identisk med den som sedan committades.

## Genomsnittlig förändring (2026-12-17)

Skript: `tools/bygg-fas5-ma1-genomsnittlig-forandring-2026-12-16.py`, alla 57 uppgifter.

Brister och åtgärder:
- Mallfacit: ”Genomsnittlig förändringsfaktor: \(q^n=\frac{\text{slutvärde}}{\text{startvärde}}\)” som rubrik i 13
  uppgifter, ”Modell: …”/”Metod: …” (3.401, 3.402, 3.408, 3.409), ”Steg 1:” (3.62, 3.133, 3.135, 3.136, 3.139, 3.201)
  och facit utan rubriker (3.499–3.508, 3.601–3.612). Nu rubriker som säger vad steget gör (”Båten är värd 64 % av
  priset”, ”Fyra lika stora årsfaktorer: \(q^4=0{,}64\)”). 3.137 hade facitdelar som låg utanför sina delar.
- Klonerna som började med ”Ett värde ökar/minskar …” och andra uppgifter utan sammanhang har nu egna: tranor, hyrcyklar, husvagn, laddstolpar,
  julmarknad, bävrar, fond, tavla, idrottsförening, simhall, mobiltelefon, postterminal, lokaltidning, utsläpp,
  telefonabonnemang, villapriser, mjölkkor, fritidshus, kaffe, moped, omsättning, skola, ort, hyra, lön, biograf,
  klätterklubb, bensinstationer, matsvinn, aktiefond och färjelinje. Bilarna i 3.134 och 3.138 blev traktor och segelbåt.
- Dubbletter med nya tal: 3.106/3.498 (200 → 242 båda; nu 3.498 400 → 576), 3.131/3.499 (500 → 405; nu 3.499 15 %),
  3.402/3.501 (faktorn 0,64; nu 3.501 3 %) och 3.137/3.544 (+50 % och −50 % båda; nu 3.544 +60 % och −40 %, Max säger
  10 % per år). 3.130, 3.132 och 3.401 fick också nya tal (8 %, 4 % och 30 %) för variationens skull.
  `ma1-omgang-b-trad-2026-10-24.test.js` kräver olika svar för 3.600–3.612, så 3.401 och 3.501 fick inte 25 och 5.
- rättSvar var avrundat (3.133, 3.409, 3.503–3.511, 3.605, 3.607, 3.610, 3.612, 3.137 b) eller text (”1.10”, ”10”).
  Nu exakta värden. Formatet `procent` godtar inte korrekt avrundade svar mot ett exakt värde, så uppgifter med
  irrationella svar har talformat och enheten % (som 3.07), och de med exakta heltal har `procent`.
- 3.38: delkort b hade en egen inledning. Nu börjar båda med samma inledning, och b får priset 550 000 kr i sin fråga.
  Uppgiften på papper avslöjar inte a.
- 3.135 b frågade efter ”förändringen” men godtog bara 20 för en minskning; delkortets kgInstruktion säger nu att
  minskningen anges. 3.137 a har kgInstruktion om att en minskning skrivs som ett negativt tal.
- 3.411 och 3.201 har nya alternativtexter för sammanhanget (matsvinn, sparfonder); ordningen och rätt svar oförändrade.
- 3.133 och 3.139 löses grafiskt i GeoGebra; 3.139 förklarar varför det blir två lösningar (toppen 1,04976 vid p = 20).

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 57 uppgifter med godkända och underkända svar: 0 fel. Kända eftergivenheter i
  Kunskapsgymmet: ”10” godtas i 3.65 (8,447 avrundat till tiotal), och ”−2” godtas inte i 3.544 men ”−2,0” gör det.
- Mobil och dator med lösning för alla 64 kort: inga för breda rader. Genomlästa skärmbilder: 3.38b och 3.139. Där bröts
  ”4 %” över två rader, och nu står ett hårt mellanslag mellan 4 och %.
- Validatorn: inga fynd i området, INFO i Ma1 183 → 174. Tester som läser Ma1-banken: samma resultat före och efter.

## Potensregler (2026-12-17)

Skript: `tools/bygg-fas5-ma1-potensregler-2026-12-17.py`, alla 60 uppgifter.

Området är rent algebraiskt, så arbetet gällde lösningarna, dubbletterna och frågorna på papper, inte sammanhang.

Brister och åtgärder:
- Mallfacit: ”Potenslagen: …” som enda rubrik i ungefär 20 uppgifter och lösningar utan rubriker. Nu säger rubriken
  vad steget gör (”Skriv 8 och 4 som potenser av 2”, ”Gör exponenterna lika”), och regeln står i rubriken där den
  används (”Samma bas divideras: \(\frac{a^m}{a^n}=a^{m-n}\)”). Delkorten i en uppgift har olika rubriker.
- Trasiga facit: i 3.205, 3.404 och 3.407 stod ”\(1\le a” och sedan formeln. Texten efter < hade tolkats som en
  HTML-tagg. Nu står `\lt` i formlerna, och inga råa < finns i nya texter. 3.142 c hade ”1 m” med kursivt m.
- Flervalsfrågor utan synlig lista på papper: 3.117 (”Vilket av sambanden …?”) får `visaAlternativ`. 3.15, 3.45,
  3.115, 3.147, 3.149 och 3.196 är nu öppna frågor (”Förenkla \((2a)^3\)”, ”Ordna … från det minsta till det
  största”), och alternativen finns kvar i Kunskapsgymmet.
- Dubbletter med nya tal: 3.420 var 3.12 a (nu \(3^2\cdot3^5\)), 3.425 var 3.182 a (nu \(4^{-3}\)), 3.10 var samma
  som 3.117 (nu \(a^5\cdot a^3\)), och 3.422 var samma som 3.121 (nu \(25^0\)). 3.404 var samma räkning som 3.50 och
  är nu en droppande kran. Validatorns `VERY_SIMILAR_TEXT` för 3.77/3.182 är borta.
- 3.142: delarna har samma inledning, och delkort c får mellanresultatet 0,01 m. På papper står det inte.
- Mallledtråden ”Vilken potensregel passar: …” i 3.420–3.424 är ersatt, och 3.47:s ledtråd avslöjade inte längre
  svaret 2^(8−2n). 3.212 a och b har egna ledtrådar.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 60 uppgifter (83 kort) med godkända och underkända svar: 0 fel.
- Mobil och dator med lösning för alla 75 kort: inga för breda rader. Genomläst skärmbild: 3.01.
- Validatorn: inga fynd i området, INFO i Ma1 174 → 172. Tester som läser Ma1-banken: samma resultat före och efter.

## Potensekvationer (2026-12-17)

Skript: `tools/bygg-fas5-ma1-potensekvationer-2026-12-17.py`, alla 59 uppgifter.

Brister och åtgärder:
- Mallfacit: ”Potensekvation: \(x^n=a\) ger \(x=a^{1/n}\) …” var rubrik i ungefär 20 uppgifter, och delkorten i
  3.17, 3.52, 3.56 och 3.172 hade bara ”Metod: Isolera först potensen …” med huvuduppgiftens ledtråd. Nu har varje
  uppgift och del egna rubriker (”Udda exponent: lösningen kan vara negativ”, ”Skriv 243 som en femtepotens”,
  ”Kubens volym: \(s^3=343\)”) och egna ledtrådar. Rubriker för jämna och udda exponenter förklarar varför det blir
  två lösningar eller en.
- Mallledtråden ”Isolera potensen först. Använd sedan roten som hör till exponenten.” i 3.426–3.435 är ersatt, och
  3.437 hade ”t.ex. 1/5 för femte potensen” på en tredjegradsekvation.
- Kloner med nya tal: 3.426 (nu \(x^2=289\)), 3.427 (\(x^3=216\)), 3.428 (\(x^4=256\)), 3.431 (\(x^5=3\,125\)), 3.176
  (\(x^4=10\,000\)) och 3.435 (\(2x^4=32\)). De var samma ekvationer som 3.17, 3.52, 3.56 och 3.538. 3.415 var
  samma uppgift som 3.605 i genomsnittlig förändring och gäller nu en kommun (40 000 → 46 000 på åtta år). 3.414 och
  3.546 handlar om en grävmaskin och en elcykel i stället för ännu fler bilar. 3.176 och 3.428 har annan frågeform,
  så validatorns `VERY_SIMILAR_TEXT` minskade (INFO 172 → 171).
- Exakta svar: 3.19, 3.179 a–b, 3.436, 3.437, 3.537, 3.622, 3.626 och 3.631 hade avrundade facitvärden (3.179 som
  text). Nu exakta värden med `tolerans` 1e-9, och procentsvaren har talformat och enheten %, så korrekt avrundade
  svar godtas. 3.19 och 3.179 har enheterna dm och cm.
- 3.627 frågade ”Vilken ekvation …?” utan synlig lista på papper; nu `visaAlternativ`, och facit förklarar varför
  \(3x\), \(x+3\) och 33,1 är fel.
- 3.537 b söker exponenten och har nu en grafisk lösning i GeoGebra (`geogebra: true`) och en rimlighetskontroll.
- 3.194 c räknade med \((2x)^3\) fast kanten heter s.
- Hårt mellanslag före % i alla nya texter (”10 %” bröts på mobil i 3.627).
- Kedjorna behåller sin gemensamma inledning (”Lös ekvationerna.”).

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 59 uppgifter (82 kort) med godkända och underkända svar: 0 fel.
- Mobil och dator med lösning för alla kort: inga för breda rader. Genomlästa skärmbilder: 3.627 och 3.537.
- Validatorn: inga nya fynd i området, INFO i Ma1 172 → 171. Tester som läser Ma1-banken: samma resultat före och
  efter (`ma1-omgang-c` kräver unika svar för 3.620–3.655, därför 289 i 3.426).

## Kvadratrötter (2026-12-17, första området i kapitel 4)

Skript: `tools/bygg-fas5-ma1-kvadratrotter-2026-12-17.py`, alla 33 uppgifter.

Brister och åtgärder:
- Mallrubriken ”Kvadratroten: \(\sqrt a\) är det positiva tal vars kvadrat är \(a\)” stod i 12 uppgifter. Nu säger
  rubrikerna vad steget gör, till exempel ”Kvadratens sida är roten ur arean: \(s=\sqrt{A}\)”, ”Ringa in talet:
  \(13^2=169\) och \(15^2=225\)” och ”Börja med heltalen: \(7\cdot7=49\)”.
- Trasigt facit i 4.552: ett rått < i formeln gjorde att allt efter ”\(7^2=49\)” försvann. Nu står `\lt` där.
- Facit utan rubriker eller steglista (4.560, 4.566, 4.581, 4.585, 4.598–4.603 och 4.759) följer nu FACITMALL med
  formeln i rubriken (”Pythagoras sats: \(a^2+b^2=c^2\)”, ”Cirkelns area: \(A=\pi r^2\)”). 4.566 räknar nu med antalet
  plattor längs en sida, så att kvadratroten syns, och har areaskalan som kontroll.
- Dubbletter:
  - 4.556 var samma ekvation som 3.438 (\(x^2=81\)). Den är nu \(x^2=121\), med nya alternativ.
  - 4.555 och 4.761 var båda \(\sqrt{16\cdot9}\). 4.555 är nu \(\sqrt{4\cdot81}\), och ”utan räknare” är borta ur texten.
  - 4.553 var en tomt till (som 4.565) och är nu ett schackbräde i cm.
  - 4.759 var en rabatt till (som 4.585) och är nu en dansbana. Talen är kvar, eftersom `ma1-omgang-b-trad` låser
    dem.
- Exakta svar: 4.557, 4.558, 4.565 och 4.600–4.603 hade avrundade facitvärden. 4.585, 4.753, 4.758 och 4.759 hade
  för stor tolerans, så att till exempel 3,98 godtogs för 3,989. Nu gäller exakta värden med `tolerans` 1e-9.
  4.557 och 4.558 har talformat i stället för `decimalform`, som underkände korrekt avrundade svar.
- Långa Pythagorasrader är brutna för mobil.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 33 kort med godkända och underkända svar: 0 fel. Kvar: 4.600 godtar ”140”,
  som är avrundat till tiotal (känd generositet), och 4.602 kräver två decimaler enligt `kgInstruktion`.
- Mobil och dator med lösning: inga för breda rader. Genomläst skärmbild: 4.759.
- Validatorn: inga fynd i området, INFO i Ma1 är 171. Tester som läser Ma1-banken: samma resultat före och efter.

## Pythagoras sats (2026-12-17)

Skript: `tools/bygg-fas5-ma1-pythagoras-2026-12-17.py`, alla 48 uppgifter.

Brister och åtgärder:
- Mallrubrikerna ”Pythagoras sats: \(c^2=a^2+b^2\)” och ”Pythagoras sats för en katet: \(a=\sqrt{c^2-b^2}\)” är
  ersatta. Ungefär 25 facit var en enda löpande rad. Nu är alla facit steglistor, och rubriken säger vilken sida som
  är hypotenusan och visar ekvationen med uppgiftens tal, till exempel ”Stegen är hypotenusan: \(x^2+12^2=15^2\)”
  eller ”Diagonalen i botten: \(d^2=30^2+40^2\)”. Area, omkrets och areaskillnad har sina formler i rubriken.
- Samma triangel i flera uppgifter. Nu nya tal och delvis nya sammanhang:
  - 4.197 (15–20–25) och 4.73 (12–35–37). De var samma som 4.416 och 4.417.
  - 4.79 är en drake (65–25–60) i stället för en stege 10–8–6, som 4.407.
  - 4.120 är en sporthall (20–48–52) i stället för 9–12–15, som 4.75.
  - 4.408 är en skolgård (21–28–35) i stället för 18–24–30, som 4.176.
  - 4.403 har 61–11–60 i stället för samma data som 4.419.
  - 4.404 är en parkering (9–40–41) i stället för 5–12–13, som 4.201.
  - 4.406 är en skylt i stället för ännu en skärm.
  - 4.203 har 14–48–50, och 4.199 prövar 16, 30 och 34 med nya alternativ.
  - 4.75, 4.198, 4.200 och 4.204 har egna sammanhang: segel, hyllkonsol, grind och lina.
- Exakta svar: textsvar som ”9” och ”18.4” och avrundade facitvärden (4.76, 4.118, 4.165, 4.207, 4.208, 4.418,
  4.420, 4.574) är nu exakta tal med `tolerans` 1e-9. Uppgifter som saknade enhet har fått `svarEnhet`.
  4.401 b behåller 0,1 ± 0,05, eftersom KG underkände ”0,1” mot det exakta 0,134 när `kgInstruktion` säger en
  decimal.
- Delkorten i 4.77 och 4.183 hade samma ledtråd, som handlade om del c. Nu har varje del en egen ledtråd.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 48 uppgifter (56 kort) med godkända och underkända svar: 0 fel.
- Mobil och dator med lösning: inga för breda rader. Genomläst skärmbild: 4.574.
- Validator: INFO i Ma1 171 → 170. Kvar finns ”Mycket lik textmall” för 4.73/4.197 och två figurpar (4.416/4.417,
  4.419/4.421). Tester som läser Ma1-banken ger samma resultat före och efter.

## Omkrets och area (2026-12-17)

Skript: `tools/bygg-fas5-ma1-omkrets-area-2026-12-17.py`, alla 39 uppgifter.

Brister och åtgärder:
- Mallrubriker med bara formeln (”Rektangelns area: \(A=b\cdot h\)”, ”Cirkelns area: \(A=\pi r^2\)”) har bytts mot
  rubriker som säger vad formeln används till: ”Staketet går runt alla fyra sidorna: \(O=2l+2b\)”, ”Taket är en
  triangel”, ”Två halvcirklar blir en hel cirkel”. 4.732 hade en lista över orelaterade enhetsbyten (”1 kg = 1 000 g,
  1 h = 60 min …”); nu står bara cm → m.
- Facit utan steglista i 4.567, 4.568, 4.586 och 4.588–4.592 följer nu FACITMALL. 4.590 kontrollerar med areaskalan,
  och 4.586 säger att radien tar ut sig.
- Exakta svar:
  - Avrundade facitvärden i 4.533–4.537, 4.568 och 4.591 är nu exakta.
  - Toleranserna 0,1–1 för π-värden i 4.586, 4.721, 4.722, 4.726, 4.728, 4.730 och 4.733 är nu 1e-9, så felaktigt
    avrundade svar underkänns.
  - `decimalform` på irrationella värden har ersatts av talformat.
  - 4.537 svarade ”371,06 m”; nu står det ”Cirka 371 m”.
- Dubbletter:
  - 4.533 var samma runda bord som 4.602 i kvadratrötter (radien 0,6 m). Nu är det en rund matta med diametern
    1,6 m.
  - 4.534 var ännu ett cykelhjul, liksom 4.567. Nu är det ett mäthjul med diametern 32 cm, där ett varv blir ungefär
    1 m.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 39 uppgifter (40 kort): 0 fel. Det känt generösa ”370” för 371,06 och
  ”2 100” för 2 085,8 (två värdesiffror, korrekt avrundat) godtas.
- Mobil och dator med lösning: inga för breda rader. Genomläst skärmbild: 4.590.
- Validatorn har inga fynd i området, och INFO i Ma1 är 170. Testerna som läser Ma1-banken ger samma resultat före
  och efter.

## Volym och begränsningsarea (2026-12-17)

Skript: `tools/bygg-fas5-ma1-volym-2026-12-17.py`, alla 39 uppgifter.

Brister och åtgärder:
- Ungefär 20 facit var löpande text eller hade mallrubriker med bara formeln. I 4.539 stod en lista över orelaterade
  enhetsbyten. Nu följer alla FACITMALL, och rubrikerna säger vad formeln används till: ”Akvariet är ett rätblock:
  \(V=l\cdot b\cdot h\)”, ”Vattnet stiger som en cylinder”, ”Sidan är en rektangel: omkretsen gånger höjden”. Där
  det behövs finns ett steg som gör om till liter eller dl.
- Trasig formel i 4.538 (”1 d m^3”). Orimliga svarsrader i 4.541 (”71,995 cm³”), 4.542 (”5,5753 liter”) och 4.547
  (”376,99 cm²”) är nu ”cirka …”.
- Exakta svar: 4.540, 4.541, 4.542, 4.547, 4.569 och 4.596 hade avrundade facitvärden. 4.583, 4.587, 4.703, 4.706,
  4.707, 4.713 och 4.715 hade toleranser på 0,05–0,5 för π-värden. Nu gäller exakta värden med `tolerans` 1e-9 och
  talformat.
  - 4.595 behåller 1 527 ± 3,5, eftersom KG underkände ”1 530” mot det exakta 1 526,8 när `kgInstruktion` begär
    tiotal.
- Dubblett: 4.594 gav samma volym som 4.593 (1,44 m³). Gruset ligger nu 6 cm djupt, vilket ger 1 080 liter och
  44 säckar. Texten och figurens beskrivning är ändrade.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 39 kort: 0 fel. 4.596 kräver en decimal enligt `kgInstruktion`.
- Mobil och dator med lösning: inga för breda rader. Genomläst skärmbild: 4.594.
- Validatorn: inga fynd i området, INFO i Ma1 170. Tester som läser Ma1-banken: samma resultat före och efter.

## Sträckor och vinklar i rätvinkliga trianglar (2026-12-17)

Skript: `tools/bygg-fas5-ma1-strackor-vinklar-2026-12-17.py`, 44 av 45 uppgifter. 8.12 är redan i gott skick och
lämnas orörd.

Brister och åtgärder:
- De flesta facit var löpande text eller hade rubriker utan formel. Nu följer alla FACITMALL, och rubriken säger vilken
  kvot som används och varför: ”Höjden ligger mitt emot vinkeln och stegen är hypotenusan: \(\sin v=\frac{h}{22}\)”.
  Lösningen står i ett eget steg (”Lös ut den sökta sidan”).
- Kloner och tunna sammanhang har fått nya tal och sammanhang: 4.04 (lina 24 m, 40°), 4.66 (rutschkana 3,6 m, 34°),
  4.182 (brandbilsstege 22 m, 68°), 4.445 (gran) och 4.68 (berg, höjdvinklarna 9° och 14° med 2,0 km emellan).
- Fel i facit: i 4.167 var mellanresultatet 47,25 m avrundat till 47,2 m i facit och i del b. Nu står 47,3 m.
- Exakta svar: alla längder och vinklar har exakta värden med `tolerans` 1e-9 och svarsenhet (m, cm eller °).
  - Vinklarna hade formatet `grader`, som jämför strikt och underkände korrekt avrundade svar (”73,7” mot 73,74).
    Nu används `numeriskt` med enheten °, som godtar avrundning. 4.67 har `['numeriskt', 'kort_text']`.
  - 4.232, 4.450, 4.452, 4.573 och 4.68 hade `kgInstruktion` ”Avrunda till närmaste meter/tiotal meter”. Den gör att
    KG underkänner ”87” mot det exakta 86,58. Utan instruktionen godtas varje korrekt avrundning, så instruktionen
    är borttagen.
- Mobil: i 4.64 b var jämförelsen av omkretsarna för bred. Nu räknas omkretsarna var för sig och skillnaden i ett
  eget steg. I 4.65 b sa rubriken att skåpet lutar; nu står det att väggen lutar från skåpets lodräta bakkant.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 55 kort: 0 fel efter ändringarna ovan.
- Mobil och dator med lösning för alla 50 kort och delkort: inga för breda rader. Genomlästa skärmbilder: 4.64 b,
  4.65 b och 4.68.
- Validatorn: inga fynd i området, INFO i Ma1 170. Tester som läser Ma1-banken: samma resultat före och efter.

## Koordinatgeometri: avstånd och mittpunkt (2026-12-17)

Skript: `tools/bygg-fas5-ma1-koordinatgeometri-2026-12-17.py`, alla 46 uppgifter.

Brister och åtgärder:
- Många facit var en enda rad eller löpande text (4.83, 4.85, 4.87, 4.90, 4.465–4.470, 4.572, 4.580). 4.20 hade en
  ”Nyckelidé” och 4.87 ”Steg 1” med lösa rader. Nu följer alla FACITMALL med formeln i rubriken: avståndsformeln,
  mittpunktsformeln, Pythagoras sats, omvändningen av Pythagoras sats och triangelns area. Där det hjälper finns en
  kontroll, till exempel lika långa steg till mittpunkten eller diagonalernas gemensamma mittpunkt i 4.83.
- Dubbletter och kloner:
  - 4.456 var samma uppgift som 4.39. 4.455, 4.459 och 4.458 gav fler 3-4-5- och 6-8-10-trianglar. Nu har de
    12-16-20, 10-24-26, 18-24-30 och 7-24-25. 4.459 är ett datorspel i meter, 4.88 en robotgräsklippare och 4.457
    frågar hur långt från origo punkten ligger. De fem uppgifterna hade samma ledtråd; nu har var och en en egen.
  - 4.81 var nästan samma vektor som 4.05 och frågar nu efter \(\overrightarrow{QP}=(-6,\ 4)\), så att riktningen tränas.
  - 4.188 (samma triangelarea som 4.84) är en rabatt i m². 4.810 (samma vågräta avstånd som 4.82) är en väg på en
    karta i km. 4.461 är en fotbollsplan och 4.462 en orienteringskarta i km.
  - Mittpunktsserien: 4.466 är en bänk mellan två träd, 4.467 frågar också var mittpunkten ligger (på x-axeln),
    4.469 löses med mittpunktsformeln baklänges och 4.470 handlar om en diameter i en cirkel.
  - Validatorns ”Mycket lik textmall” för 4.82/4.89, 4.455/4.456/4.458/4.460 och 4.463/4.465/4.818 är borta efter
    nya formuleringar. INFO i Ma1 170 → 165.
- Svar som text (”5”, ”52.1”) är tal med `tolerans` 0. Avrundade facit (3,61, 6,71, 7,21, 6,4) är exakta rötter med
  `tolerans` 1e-9. Vinkeln i 4.87 är exakt med formatet `numeriskt` och enheten °.
- KG godtar ”3,6” när `kgInstruktion` begär två decimaler. Det följer regeln från 2026-11-24 (en decimal färre godtas
  vid korrekt avrundning) och är inget fel.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 46 kort: 0 fel.
- Mobil och dator med lösning: inga för breda rader efter uppdelning i 4.83, 4.88, 4.465 och 4.467. Genomlästa
  skärmbilder: 4.20 (figuren i facit), 4.83 och 4.470.
- Validatorn: inga fynd i området. Tester som läser Ma1-banken: samma resultat före och efter.

## Sinus, cosinus och tangens (2026-12-17)

Skript: `tools/bygg-fas5-ma1-sinus-cosinus-tangens-2026-12-17.py`, alla 58 uppgifter.

Brister och åtgärder:
- Facit var oftast en mening med en formel, ibland med ”Steg 1:” eller ”Metod: Använd sambanden … på formelbladet”
  (delkorten i 4.122). Nu följer alla FACITMALL. Rubriken säger vilka sidor som är kända sett från vinkeln och visar
  sambandet med uppgiftens tal, till exempel ”Linan är hypotenusan och höjden ligger mitt emot 45°:
  \(\sin45^\circ=\frac{h}{10}\)”. När den sökta sidan står i nämnaren löses den ut i två steg.
- Mallserier:
  - 4.423–4.427 hade exakt samma text och ledtråd. Nu har de olika frågor och ledtrådar som pekar på just den figuren.
    Figurerna är kontrollerade mot facit.
  - 4.221–4.223 var abstrakta ”Du känner till …”-frågor och handlar nu om en planka till en lastkaj, en väg som
    stiger och en vajer till en mast. 4.171 är en flaggstång och dess skugga.
  - 4.209–4.216 och 4.225 var likadana triangeluppgifter. Nu är 4.210 en drake, 4.212 en klaffbro, 4.213 en husvägg,
    4.216 en tältlina (dm) och 4.225 en linbana. Validatorns varning om att 18 uppgifter börjar med ”I en rätvinklig
    triangel” är borta.
- Kloner: 4.30 hade samma triangel som felsökningsuppgiften 4.42 och har nu kateterna \(2\sqrt{10}\) och 3
  (\(\sin v=\frac37\)). 4.162 hade samma \(\sin v=\frac{5}{13}\) som 4.49 och har nu \(\frac{20}{29}\).
- Orealistiska sammanhang: rampen i 4.219 (35,7°) är nu ett tak, rampen i 4.181 (27°) en trappa med 4,1 m på 8,0 m
  och rampen i 4.177 en skateramp.
- 4.13 b räknade 56,3/tan 42° ≈ 62,6, men det ger 62,5. Facit räknar nu med oavrundat x och nämner 62,5, och del c
  räknar med två decimaler (79,2 cm). Toleranserna står kvar, så att både 62,5 och 62,6 godtas.
- Figuren i 4.45:s facit hade en lös `<strong>Steg 1:</strong>` inuti SVG-koden. Den är borttagen. Inga andra banker
  har sådana taggar i figurer.
- Svar som text och avrundade facitvärden är nu exakta värden med `tolerans` 1e-9. Vinklarna (4.44, 4.181,
  4.217–4.220) har formatet `numeriskt` med enheten ° i stället för `grader`. 4.50 behåller svaret 4,8 med
  toleransen 0,05, som ett äldre test låser. 4.225 (146 m) har ingen avrundningsinstruktion längre.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 58 uppgifter och 9 delkort: 0 fel. Flerfältsuppgifterna 4.44 och 4.45
  prövades fält för fält med en kopia av verktyget (nyckeln ”4.44#0”).
- Mobil och dator med lösning: inga för breda rader efter uppdelning i 4.13 c, 4.30 och 4.410. Genomlästa
  skärmbilder: 4.41, 4.122 a och 4.424–4.427 (figur mot facit).
- Validatorn: inga fynd i området, INFO i Ma1 165 → 164 och WARN 55 → 54. Tester som läser Ma1-banken: samma
  resultat före och efter.

## Arcusfunktioner: bestämma vinklar (2026-12-17)

Skript: `tools/bygg-fas5-ma1-arcusfunktioner-2026-12-17.py`, alla 46 uppgifter.

Brister och åtgärder:
- Facit var en rad med ”v = tan⁻¹(…)”. Nu följer alla FACITMALL. Rubriken säger vilka sidor som är kända sett från
  vinkeln och visar kvoten, till exempel ”Höjden ligger mitt emot vinkeln och längden ligger intill:
  \(\tan v=\frac{0{,}9}{6}\)”. Därefter kommer ett steg med arcusfunktionen och en svarsrad.
- Figurserien 4.436–4.442 hade samma fråga och ledtråd. Nu har de olika frågor och ledtrådar som pekar på just den
  figuren. I 4.442 stod 12 cm i figuren men facit räknade med 8 cm. Etiketten är nu 8 cm, så att svaret 32,0° stämmer.
- Orealistiska eller upprepade sammanhang:
  - 4.03 var en ramp med 35° och är nu en trappa (text och figur).
  - 4.57 är en rulltrappa med 30°.
  - 4.37 var en garderob som tippas (230 cm och 3,2 cm) och är nu en bokhylla med 210 cm och 2,5 cm.
  - 4.178 hade samma kvot som en annan uppgift och har nu \(\cos v=\frac{7}{10}\) (45,6°).
- 4.58 frågar efter vinkel, lutning i procent och vinkel, och svarsenheterna är nu °, % och °.
- Svaren är exakta värden med `tolerans` 1e-9 och formatet `numeriskt` med enheten ° i stället för `grader`, som
  inte godtog korrekt avrundning. 4.37 a (cirka 0,68°) har toleransen 0,05, eftersom självrättningen annars underkänner
  ”0,7”. Undantag: 4.800–4.809 behåller sina avrundade svar och toleransen 0,05, eftersom `ma1-omgang-f-2026-10-24.test.js`
  låser dem. Där ändras bara text, ledtråd och facit.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 46 uppgifter och deras delkort: 0 fel, även efter undantaget för 4.800–4.809.
- Mobil och dator med lösning: inga för breda rader. Genomlästa skärmbilder: 4.03, 4.37 och 4.442 (figur mot facit).
- Validatorn: inga fynd i området, Ma1-raden oförändrad (5320 | 0 | 53 | 164). Tester som läser Ma1-banken: samma
  resultat före och efter.

## Vektorer i koordinatform (2026-12-17)

Skript: `tools/bygg-fas5-ma1-vektorer-2026-12-17.py`, alla 50 uppgifter.

Brister och åtgärder:
- Facit var oftast en rad (”Slutpunkt = startpunkt + vektor”) med ett uttryck, ibland med ”Steg 1:”, ”Metod:” eller
  ”Nyckelidé:”. Delkorten i 4.196 hade en mallmening om ”vektorreglerna på formelbladet” i stället för lösning. Nu följer
  alla FACITMALL. Rubriken säger vad som händer och visar regeln, till exempel ”Slutpunkt minus startpunkt:
  \(\overrightarrow{AB}=(x_B-x_A,\ y_B-y_A)\)”. Där det hjälper följer en kontroll eller en tolkning.
- Mallserier:
  - 4.471–4.476 hade exakt samma text och ledtråd. Nu handlar de om en hund på en gräsmatta, en kajak, en spårvagn,
    en passning, en lina och ett flygplan på en radarskärm.
  - 4.477–4.479 hade samma ledtråd och har nu var sin. 4.477 är en spelpjäs.
  - 4.98 och 4.771 var steg i ett rutnät och en robot, som 4.92. Nu är 4.98 ett datorspel och 4.771 en myra. 4.413
    hade samma text som 4.412 och är ett pappersflygplan, och 4.772 är en karta över en nöjespark.
- Kloner: 4.06 gav samma vektor (5, 3) som 4.190 och har nu \(B=(6,-2)\). 4.104 hade samma startpunkt som 4.820 och är
  nu en skidåkare med nya tal.
- Fel:
  - I 4.91 c kallades vinkeln \(\vec w\), som om den vore en vektor. Den heter nu \(\alpha\).
  - 4.93 skrev \(\vec{BC}\) i stället för \(\overrightarrow{BC}\).
  - I 4.773 var alternativen ensamma bokstäver och är nu \(\vec b\), \(\vec c\) och \(\vec d\). Varje fel alternativ
    har en kommentar med vektorns koordinater.
- 4.823 hade svaret 9,8 med toleransen 0,05 och instruktionen ”Avrunda till en decimal.”. Nu är svaret exakt
  (\(\sqrt{97}\)) med toleransen 1e-9 och utan instruktion.
- Låsta svar: 4.103, 4.770–4.779 och 4.820–4.823 har svar som äldre tester låser. Svaren är oförändrade, utom att 4.823
  nu har det exakta värdet. Facit i 4.103 behåller raden med \(2\sqrt{21}-4\), som ett test kräver.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 50 uppgifter och 14 delkort: 0 fel. De nya svaren (4.06, 4.104, 4.823, 4.91 c)
  och några fält i 4.471 och 4.473 prövades med rätta och felaktiga elevsvar.
- Mobil och dator med lösning: inga för breda rader efter uppdelning i 4.93 b, 4.95, 4.103 och 4.479. Genomlästa
  skärmbilder: 4.101 (pilarnas riktning mot facit), 4.773, 4.97 och 4.91 c.
- Validatorn: inga fynd i området, INFO i Ma1 164 → 163. Tester som läser Ma1-banken: samma resultat och samma antal
  fel i de redan felande testerna före och efter.

## Vektorns längd (2026-12-17)

Skript: `tools/bygg-fas5-ma1-vektor-absolutbelopp-2026-12-17.py`, alla 47 uppgifter i `vektor_absolutbelopp`.

Brister och åtgärder:
- Facit var en rad med längdformeln och ett uttryck. Uppgifterna med två villkor (4.111, 4.134, 4.136, 4.138 och 4.140)
  hade ”Steg 1:” och en löpande lösning. Delkorten i 4.135 och 4.156 hade bara en metodmening om formelbladet och svaret.
  Nu följer alla FACITMALL, med längdformeln i rubriken och insättningen i samma steg.
- Andragradsekvationerna i 4.138 (\(a^2+a-42=0\)) och 4.140 (\(k^2-6k+8=0\)) löstes med faktorisering. Nu löses de
  grafiskt med en graf och avläst skärning, och pq-formeln står som alternativ. Båda har `geogebra: true`.
- Mallserier: 4.493–4.498 hade samma text och ledtråd, 4.499–4.502 två textmallar och samma ledtråd, 4.503–4.505 samma
  text och 4.506–4.507 samma text. Alla har nu egna frågor och ledtrådar. Nya sammanhang: en geting (4.499), en vektor i
  ett rutnät (4.500), en segelbåt (4.501) och en karta med stuga och badplats (4.504).
- Kloner: samma vektor fanns i flera uppgifter, till exempel (5, 12) i 4.08 och 4.495 och (0, −7) i 4.135 c och 4.497.
  4.08, 4.27, 4.137, 4.189, 4.505 och delarna i 4.135 och 4.156 har nya vektorer. 4.133 är en robotdammsugare med
  decimaler, och 4.195 är en terrängbil med enheten m.
- Avrundade svar med instruktionen ”Avrunda till två decimaler” är nu exakta längder med toleransen 1e-9
  (4.499–4.502, 4.793, 4.797 och 4.799). KG godtar då alla korrekt avrundade svar, också avrundning till tiotal
  (”10” för 7,62).
- Låsta svar: 4.790–4.799 behåller sina värden, och inga nya svar i området krockar med dem. De exakta värdena i 4.793,
  4.797 och 4.799 ligger inom det äldre testets tolerans.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 47 uppgifter och 17 delkort: 0 fel. De nya och exakta svaren prövades med rätta
  och felaktiga elevsvar.
- Mobil och dator med lösning: inga för breda rader efter uppdelning i 4.140, 4.507 och 4.795. Genomlästa skärmbilder:
  graferna i 4.138 och 4.140. Etiketten y = 85 i 4.138 flyttades bort från y-axelns siffror.
- Validatorn: inga fynd i området, INFO i Ma1 163 → 160. Tester som läser Ma1-banken: samma resultat och samma antal fel
  i de redan felande testerna före och efter.

## Addition och subtraktion av vektorer (2026-12-17)

Skript: `tools/bygg-fas5-ma1-vektor-addition-subtraktion-2026-12-17.py`, alla 42 uppgifter i `vektor_addition_subtraktion`.

Brister och åtgärder:
- Facit var oftast en rad med summan eller differensen. Nu följer alla FACITMALL, med regeln komponent för komponent i
  rubriken (addition, subtraktion, multiplikation med tal eller längdformeln) och uträkningen i samma steg.
- Andragradsekvationerna i 4.24 (\((a+3)^2+(a+2)^2=25\)) och 4.107 (\(13a^2-30a+17=0\)) löses grafiskt med graf och
  avläst skärning, och pq-formeln står som alternativ. 4.107 får exakta rötter \(a=1\) och \(a=\tfrac{17}{13}\).
  Båda har `geogebra: true` och `miniräknare: true`.
- Mallserien 4.482–4.489 hade samma text och samma ledtråd. Nu har varje uppgift egen fråga och ledtråd.
- Kloner och nya sammanhang: 4.124 frågade efter samma addition som 4.106 och frågar nu efter \(\vec u-\vec v=(5,-8)\).
  4.130 gav samma summa som 4.125 b och frågar nu efter \(\vec v-\vec u=(2,-3)\). 4.490 hade samma ekvation som
  4.154 a och handlar nu om en drönare, svar \((9,-3)\). 4.236 är en skattjakt, och 4.492 har ny text.
- 4.577 (båt över en flod) är uppdelad i a) farten mot land, 5 m/s, och b) avdriften, 150 m.
- 4.129 b (robotens totala sträcka) har det exakta värdet \(5+\sqrt{53}+\sqrt{37}+\sqrt5\) med toleransen 1e-9. Ordet
  ”exakt” i texten (”föra roboten exakt tillbaka”) stängde av KG:s fria avrundning, så att inte ens 20,6 godtogs, och
  togs bort. Lärdom: ord som exakt, decimal, avrunda och heltal i en kort text gör att KG kräver facitvärdet.
- 4.125 c behåller ”exakt”, eftersom den delen tränar exakt form (svarsformatet är uttryck).

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 42 uppgifter och 20 delkort: 0 fel. Nya svar prövades med rätta och felaktiga
  elevsvar, och 4.129 b godtar 20,6, 20,60, 20,599 och 21 men inte 20,7.
- Mobil och dator med lösning: inga för breda rader efter uppdelning i 4.24, 4.129 a, 4.187, 4.236, 4.237 och 4.238.
  Genomlästa skärmbilder: graferna i 4.24 och 4.107. Etiketten (1, 25) i 4.24 flyttades bort från y-axelns siffror.
- Validatorn: inga fynd i området, INFO i Ma1 160 → 158. Tester som läser Ma1-banken: samma resultat och samma antal fel
  i de redan felande testerna före och efter.

## Multiplikation av vektor med tal (2026-12-17)

Skript: `tools/bygg-fas5-ma1-vektor-skalar-2026-12-17.py`, alla 48 uppgifter i `vektor_skalar`.

Brister och åtgärder:
- Facit var oftast en rad med rubriken ”Multiplikation med ett tal” och ett uttryck, även när uppgiften gällde längd,
  parallellitet eller en vektorekvation. 4.112, 4.146, 4.147, 4.149 och 4.150 hade ”Steg 1:” och en löpande lösning,
  och delkorten i 4.114, 4.143 och 4.147 hade ”Metod: På formelbladet finns regeln …” som facit och ledtråd. Nu har alla
  steglistor där rubriken visar regeln: \(k(x,y)=(kx,ky)\), \(|k\vec v|=|k|\cdot|\vec v|\) eller \(\vec v=k\vec u\).
- 4.146 (punkten C med \(|AC|=2|BC|\)) löstes med en andragradsekvation efter parametrisering. Nu löses den med
  delningsförhållandet: C mellan A och B ger \(C=A+\tfrac23\overrightarrow{AB}=(5,4)\), C bortom B ger
  \(C=A+2\overrightarrow{AB}=(13,8)\). Ingen andragradsekvation behövs, så ingen graf.
- Mallserier: 4.509–4.513 (”Beräkna k · (x, y).”), 4.515–4.518 och 4.519–4.521 hade samma text och ledtråd, och
  4.522–4.524 samma ledtråd, som inte passade 4.522. Nu har alla egna ledtrådar, och de flesta egna frågor: halvering
  (4.511), motsatt vektor (4.512), en humla (4.513), en vektor som krymper (4.521).
- Kloner: 4.563 ställde samma fråga som 4.522 och har nu \(\vec u=(-6,4)\) med talet \(-1{,}5\) och nya alternativ med
  kommentarer. 4.562 hade samma vektorer och uttryck som 4.486 och har nya vektorer och alternativ. 4.29 har en ny
  vektor, 4.151 frågar efter en vektor som är fyra gånger så lång, och 4.191 är en sparkcykel (28 m). 4.147 handlar om
  en leksaksrobot som kör och backar, med samma svar som tidigare.
- 4.150 c hade svarsformatet uttryck, så att bara exakt form godtogs. Nu är formatet numeriskt: 3√13, √117, 10,8 och
  10,82 godtas.
- 4.149: \(\vec u\neq0\) är nu \(\vec u\neq\vec 0\). 4.787: ”exakt samma håll” är nu ”samma håll”.
- Låsta svar: 4.780–4.789 behåller sina värden. `tools/felrapporter-2026-10-09.test.js` förbjöd steglista i 4.514; den
  raden kontrollerar nu att facit inte har pmatrix, som felrapporten gällde, eftersom FACITMALL kräver steglista.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 48 uppgifter och 12 delkort: 0 fel. Nya och ändrade svar prövades med rätta
  och felaktiga elevsvar (4.29, 4.143 c, 4.147 b och c, 4.150 c, 4.191, 4.520, 4.521, 4.148).
- Mobil och dator med lösning: inga för breda rader. Genomlästa skärmbilder: 4.146, 4.147 a, 4.149 och 4.563.
  Svarsraden i 4.146 skrevs om så att en punkt inte hamnar ensam på en rad, och bråken i 4.563 förstorades.
- Validatorn: inga fynd i området, INFO i Ma1 oförändrat 158. Tester som läser Ma1-banken: samma resultat och samma
  antal fel i de redan felande testerna före och efter.

## Sannolikheten för en händelse (2026-12-17)

Skript: `tools/bygg-fas5-ma1-grundlaggande-sannolikhet-2026-12-17.py`, 47 av 48 uppgifter i `grundlaggande_sannolikhet`
(5.242 följde redan mallen och är låst av `tools/felrapporter-2026-11-23-1345.test.js`).

Brister och åtgärder:
- Facit var steglistor utan rubriker, alltså lösa meningar i en lista. Elva inleddes med samma två mallmeningar
  (”Identifiera först de lika sannolika möjliga utfallen …”), och 5.51 hade samma mening som ledtråd. Nu har varje steg en
  rubrik för just uppgiften, och regeln står utskriven: klassisk sannolikhet, relativ frekvens eller förväntat antal.
- Kloner med nya sammanhang: 5.409 (= 5.13, jämnt tal) är en tolvsidig tärning, 5.234 och 5.413 (= 5.43, mer än 4) är
  en åttasidig tärning och elbilar på en parkering, 5.411 (= 5.240, hjärter) ett frågespel, 5.412 (= 5.241, ess) klädda
  kort, 5.414 (= 5.51, 3 av 8 fält) ett nytt lyckohjul, 5.410 och 5.158 (nästan = 5.153) en godispåse och glasögon i en
  klass, 5.243 (= 5.49) en skål med godis, 5.244 (= 5.164) en burk med knappar och 5.237 (samma uppgift som 5.164 med
  andra tal) en fjärdedel i stället för 5/12.
- Mallserien 5.408–5.414 hade samma ledtråd och facitmening. Nu har alla egna ledtrådar.
- Svarsformat: ”Svara i bråkform.” i 5.408–5.414 och formatet bråk (eller inget format) gjorde att KG underkände
  0,17 för 1/6, 0,29 för 2/7 och 25 % för 1/4. Alla uppgifter med ett bråk som svar har nu formatet sannolikhet, som
  godtar bråk, decimaltal och procent när de är rätt avrundade. 5.556 (bara decimalform) och 5.557 (bara procent) har
  samma format.
- Låsta svar: 5.561, 5.568 och 5.569 behåller sina avrundade värden och instruktioner (`tools/sprak-2026-11-17.test.js`).

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 48 uppgifter: 0 fel. Nya svar och bråksvar prövades med bråk, decimaltal och
  procent. Grova avrundningar som 0,2 för 1/6 godtas, eftersom de är korrekt avrundade.
- Mobil och dator med lösning: inga för breda rader. Genomlästa skärmbilder: 5.151 och 5.412. Bråken i svarsraderna är nu
  i full storlek (\(\dfrac{}{}\)).
- Validatorn: inga fynd i området, INFO i Ma1 oförändrat 158. Tester som läser Ma1-banken: samma resultat och samma
  antal fel. Undantag: `tools/dubbletter-2026-12-15.test.js` felar på Ma3c (3.950 har samma text som 3.886 i
  `uppgiftermato1.js`), som kom in med en annan sessions arbete och inte rör Ma1.

## Försök med två föremål: oberoende händelser (2026-12-17)

Skript: `tools/bygg-fas5-ma1-oberoende-handelser-2026-12-17.py`, 47 av 62 uppgifter i `oberoende_handelser`. De övriga
15 (bland annat 5.152 och flera av 5.641–5.664) följde redan mallen och har svar som bara behövde formatet sannolikhet
eller ingen ändring.

Brister och åtgärder:
- 35 facit var steglistor utan rubriker. Nu har varje steg en rubrik med regeln utskriven: multiplikationsprincipen
  \(P(A\text{ och }B)=P(A)\cdot P(B)\), komplementet \(1-P(A)\), ”minst en” som \(1-P(\text{ingen})\) eller att lägga
  ihop sannolikheterna för de olika ordningarna. 5.02 hade de allmänna rubrikerna ”Identifiera händelserna” och
  ”Multiplicera”, och 5.660 och 5.661 hade för breda rader. De har skrivits om på samma sätt.
- Andragradsekvationer: 5.154 a (\(2p(1-p)=0{,}42\)) och 5.134 (\(t^2-1{,}4t+0{,}48=0\)) löses grafiskt med pq-formeln
  som alternativ. Båda har `geogebra: true` och `miniräknare: true`. Grafen i 5.134 visar bara intervallet kring
  skärningspunkterna, eftersom de ligger tätt (0,6 och 0,8 vid y = 0,48).
- Mallserier: 5.417–5.423 och 5.424–5.431 hade var sin gemensam ledtråd. Nu har alla egna ledtrådar.
- Kloner med nya sammanhang:

  | Uppgift | Var en klon av | Nu |
  |---|---|---|
  | 5.137 | 5.135 | glömda nycklar och mobil (0,015) |
  | 5.423 | 5.132 | exakt en krona på fem kast (5/32) |
  | 5.131 | 5.430 | cykellampor (0,255) |
  | 5.573 | 5.130 | väderapp, samma svar 0,441 (låst) |
  | 5.431 | 5.165 | fyra fotbollsstraffar (0,6561) |
  | 5.418 | myntkasten | frågesport med tre ja/nej-frågor (1/8) |

- Svarsformat: ”Svara i bråkform.” togs bort ur `kgInstruktion` i 15 uppgifter. 5.131 hade formatet procent och 5.425
  och 5.431 formatet numeriskt. Nu har alla sannolikhetssvar formatet sannolikhet, som godtar bråk, decimaltal och
  procent när de är rätt avrundade.
- För breda rader på mobil delas före sista likhetstecknet, eller i tre rader där det behövs (5.165).

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 62 uppgifter (76 kort med delkort): 0 fel. Nya svar och bråksvar prövades
  med bråk, decimaltal och procent. 0,3 för 0,255 godtas, eftersom det är korrekt avrundat.
- Mobil och dator med lösning (70 kort): inga för breda rader. Graferna i 5.134 och 5.154 a är genomlästa, och etiketten
  y = 0,48 i 5.134 flyttades så att den inte krockar med punkternas etiketter.
- Validatorn: inga fynd i området, INFO i Ma1 oförändrat 158. `tools/ma1-oberoende-handelser-2026-10-25.test.js`
  godkänd, och regressionstestet har ett nytt test (27 godkända). Tester som läser Ma1-banken: samma resultat utom två
  Ma3c-tester från en annan sessions pågående arbete i `uppgiftermato1.js`: `dubbletter-2026-12-15` (3.950 = 3.886) och
  `fellogg-2026-11-03-0915` (areasatsen i Ma3c 4.125).

## Dragning utan återläggning: beroende händelser (2026-12-17)

Skript: `tools/bygg-fas5-ma1-beroende-handelser-2026-12-17.py`, 61 av 62 uppgifter i `beroende_handelser`. 5.121
följde redan mallen.

Brister och åtgärder:
- Nästan alla facit var steglistor utan rubriker. Sju inleddes med samma två mallmeningar (”Ta hänsyn till att det
  första utfallet förändrar situationen …”, även i delkorten i 5.126), fem med ”Steg 1:”, och sexton hade samma allmänna rubrik (”Utan
  återläggning: räkna med det som finns kvar efter förra dragningen …”). Nu beskriver rubrikerna vad som finns kvar
  i just den uppgiften (”Efter en röd kula finns 6 kulor kvar, och alla 3 blå finns kvar”). Regeln står utskriven:
  multiplicera längs vägen, lägg ihop vägarna, komplementet eller att grenarna från samma punkt har summan 1.
- Kloner som fått nya sammanhang:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 5.03 | 5.252 a | kanel- och vaniljbullar (35/66) |
  | 5.246 | 5.124 | fruktskål (3/14) |
  | 5.31 | 5.126 c | elevrådet och bussåkare (36/91) |
  | 5.436 | 5.446 | praliner med nötter (1/22) |

- Serien 5.433–5.444 var tolv kulpåsar med tre gemensamma ledtrådar. Nu har varje uppgift ett eget sammanhang
  (godis, lotteri, batterier, lagkaptener, äpplen, läsk, recept, tulpanlökar, vänsterhänta, choklad och te) och en egen
  ledtråd. Svaren är oförändrade utom i 5.436.
- Kulpåsar med vardagliga sammanhang:

  | Uppgift | Sammanhang |
  |---|---|
  | 5.36 | läxförhör |
  | 5.122 | hotellrum |
  | 5.128 | glödlampor |
  | 5.248 | yoghurt |
  | 5.250 | godis |
  | 5.251 | hörnor i fotboll |
  | 5.252 | spellista med och utan upprepning |

  Rena begreppsuppgifter (5.54, 5.56, 5.120, 5.149, 5.247, 5.249, 5.253) behåller kulorna.
- 5.55 använde binomialkoefficienter, som inte ingår i Ma1. Nu räknas den med sannolikheter som 5.127.
- 5.125 och 5.250 leder till \(r(r-1)=30\) och \(r(r-1)=6\). De löses med två heltal i rad med den produkten, så
  ingen andragradsekvation behövs. En kontrollrad visar att svaret stämmer.
- Svarsformat:
  - ”Svara i bråkform.” togs bort i 25 uppgifter.
  - ”Svara med ett bråk eller ett decimaltal.” togs bort i 8.09.
  - ”Avrunda till en decimal.” togs bort i 5.613.
  - 5.614 har kvar ”Svara i procent.”.
  - Alla sannolikhetssvar har formatet sannolikhet.
- Låsta värden och figurer:
  - träden i 5.16, 5.123 och 5.124 och svaren i 5.600–5.615 (`tools/ma1-omgang-b-trad-2026-10-24.test.js`);
  - meningen ”Enbart sannolikheten …” i 5.607 (`tools/fellogg-2026-11-04-0757.test.js`).

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 62 uppgifter (75 kort med delkort) gav 0 fel. Alla nya svar prövades som bråk,
  decimaltal och procent, och felaktiga svar underkändes. 30 % godtas för 27,5 % i 5.614, eftersom det är korrekt
  avrundat.
- Mobil och dator med lösning (70 kort): inga för breda rader. 5.120 hade ett rått `<` i en rubrik som bröt texten och
  har nu `\lt`. Genomlästa skärmbilder: 5.120 och 5.252 a.
- Validatorn: inga fynd i området. INFO i Ma1 sjönk från 158 till 149 när klonerna försvann.
- Tester som läser Ma1-banken: samma resultat som tidigare utom `fellogg-2026-11-03-0915`. Det felar på Ma3c 4.125
  (areasatsen) i `uppgiftermato1.js`, som en annan session arbetar med. `dubbletter-2026-12-15` är grönt igen sedan
  Ma3c-sessionens rättelse (e55e94f3).

## Komplementhändelse (2026-12-17)

Skript: `tools/bygg-fas5-ma1-komplementhandelse-2026-12-17.py`, alla 49 uppgifter i `komplementhandelse`.

Brister och åtgärder:
- Facit var steglistor utan rubriker. Tio inleddes med samma två mallmeningar (”Det är ofta enklast att räkna på
  motsatsen. Använd att sannolikheten …”), och delkorten i 5.139 hade dem som ledtråd. Nu har varje steg en rubrik för
  just uppgiften, och regeln står utskriven: \(P(\text{inte }A)=1-P(A)\), samma regel i procent, eller
  \(P(\text{minst en})=1-P(\text{ingen})\).
- Kloner och samma tal:
  - 5.452 = 5.148 (inte en sexa): ett lyckohjul med 3 vinstfält av 12 (3/4).
  - 5.454 = 5.403 (minst en sexa med två tärningar): ett lyckohjul som snurras två gånger (7/16).
  - 5.457 hade samma beräkning som 5.17 i beroende händelser: 4 vinstlappar av 12 (19/33).
  - 5.460 = 5.254 (\(0{,}8^3\)): frön med 0,25 (0,578125).
  - 8.08 = 5.18 (\(0{,}92^3\)): fyra beställningar med 5 % risk (18,5 %).
  - 5.32 hade också 0,92: nu 0,97.
  - 5.168 = 5.401 (0,18): skolbussen (0,14).
  - 5.19, 5.404 och 5.449 hade alla 35 %: 5.19 har nu 12 % och 5.449 har 0,41.
  - 5.453 handlade om regn som 5.404: nu ett försenat tåg.
  - 5.402 hade samma träffsannolikhet som 5.254: nu en basketspelare (0,64).
  - 5.450 och 5.451 var samma textmall som 5.449: nu symbolform och andelen elever som cyklar.
- Serierna 5.449–5.451, 5.454–5.457, 5.458–5.461 och 5.462–5.463 hade gemensamma ledtrådar. Nu har alla egna.
- Logaritmer ingår inte i Ma1. 5.147 b och 5.162 löstes förut med ”Digital lösning ger \(n\ge\) …”. Nu prövas värden på
  \(n\) med miniräknare, som i 5.260 och 5.572, och facit visar båda talen kring gränsen.
- Svarsformat och tolerans:
  - ”Avrunda till tre decimaler.” i 5.458–5.460 togs bort, och svaren är exakta (0,40951, 0,7599 och 0,578125) med
    formatet sannolikhet.
  - ”Svara i bråkform.” togs bort i 5.452 och 5.454–5.457.
  - 5.401, 5.402 och 5.403 hade toleranser som godtog fel svar (0,81 för 0,82 och 0,30 för 11/36). Nu godtas bara
    rätt avrundade svar.
  - 8.08 har formatet procent.
- Låsta: 5.618 och 5.619 (`tools/ma1-omgang-b-trad-2026-10-24.test.js`) behåller svar och instruktioner. Bara deras
  facit har fått rubriker.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 49 uppgifter (62 kort med delkort): 0 fel. Nya svar prövades som bråk,
  decimaltal och procent, och felaktiga svar och fel avrundningar underkändes.
- Mobil och dator med lösning (56 kort): inga för breda rader. Genomläst skärmbild: 5.147 b.
- Validatorn: inga fynd i området. INFO i Ma1 sjönk från 149 till 148, eftersom textmallen 5.449–5.451 försvann.
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125), som en annan session
  arbetar med.

## Försök i flera steg (2026-12-17)

Skript: `tools/bygg-fas5-ma1-sannolikhet-flera-steg-2026-12-17.py`, alla 48 uppgifter i `sannolikhet_flera_steg`.

Brister och åtgärder:
- Facit var steglistor utan rubriker. Tio inleddes med samma mallmeningar (”Dela upp försöket i steg. Multiplicera
  sannolikheter längs samma väg …”), och delkorten i 5.05, 5.157 och 5.163 hade dem både som facit och som ledtråd. Nu har
  varje steg en rubrik för just uppgiften, och regeln står utskriven: multiplicera längs vägen, lägg ihop vägarna,
  komplementet, klassisk sannolikhet eller multiplikationsprincipen för antal sätt.
- Kloner och samma tal:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 5.35 c | 5.21 (0,3 och 0,7, exakt en träff) | träffsannolikheten 0,8: 0,64 och 0,32 |
  | 5.52 | 5.146 i komplementhändelse (\(0{,}8^4\)) | 15 % och tre omgångar, cirka 38,6 % |
  | 5.53 | 5.460 (\(0{,}75^3\)) | träffsannolikheten 0,3: 0,657 och 0,343 |
  | 5.171 | nästan 5.618 (25 elever, sex flervalsfrågor) | 200 skraplotter med tre rutor, cirka 54 personer |
  | 5.465 | restaurangmenyn i 5.277 | glassbar |
  | 5.466 | sifferkoden i 5.467 | cykellås |
  | 5.474 | textmall med 5.473 | brädspel där summan 10 tar pjäsen i mål |

- Serierna 5.464–5.468, 5.470–5.472, 5.473–5.476 och 5.477–5.478 hade gemensamma ledtrådar. Nu har alla egna.
- 5.05 a påstod att en uppräkning visar svaret utan att visa den. Nu står alla 16 summor i facit.
- Svarsformat:
  - Formatet bråk, även på decimalsvaret 0,34 i 5.268, och ”Svara i bråkform.” är ersatta av formatet sannolikhet.
  - 5.163 a, b och d har formatet sannolikhet.
  - ”Avrunda …” i 5.169 och 5.574 och ”Svara i decimalform.” i 5.617 togs bort. 5.169 har nu det exakta värdet
    41,116 %.
  - 5.52 godtog svar inom 0,5 procentenheter, och 5.35, 5.53 och 5.574 inom 0,001. Nu godtas bara rätt avrundade svar.
- Låsta:
  - träden i 5.21, 5.155 och 5.157;
  - svaren i 5.616 och 5.617 (`tools/ma1-omgang-b-trad-2026-10-24.test.js`);
  - 0,60 i facit till 5.20 (`tools/ma1-urval-sannolikhet-2026-11-02.test.js`).

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 48 uppgifter (59 kort med delkort): 0 fel. Grova men korrekta avrundningar,
  som 0,6 för 0,648, godtas.
- Mobil och dator med lösning (55 kort): inga för breda rader. Genomläst skärmbild: 5.05 a.
- Validatorn: inga fynd i området. INFO i Ma1 sjönk från 148 till 147.
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

## Risk och säkerhet (2026-12-17)

Skript: `tools/bygg-fas5-ma1-risk-sakerhet-2026-12-17.py`, alla 46 uppgifter i `risk_sakerhet`.

Brister och åtgärder:
- Rubriker:
  - Tjugo facit var steglistor utan rubriker. De övriga hade samma fyra mallrubriker (”Förväntat antal …”, ”Skriv risken
    som ett bråk och sedan i procent” …).
  - Nu har varje steg en rubrik för uppgiften. Regeln står utskriven: förväntat antal, förväntad kostnad, båda
    inträffar, minst en, komplementet, relativ förändring och procentenheter.
- Kloner och samma tal:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 5.271 | 5.479 (1 på 250 i procent) | inbrott i villor, 1 på 125 |
  | 5.67 | 5.232 a (0,02 · 0,03) | en server med två strömförsörjningar, 0,05 och 0,04 |
  | 5.635 | larmet i 5.232 | två kontroller av betalningar i en bank |
  | 5.488 | 5.487 (2 och 3 på 1 000) | cykelolyckor, 5 och 12 på 1 000 |

- Abstrakta texter fick sammanhang: 5.06 (hörlurar), 5.23 (väskor), 5.40 (solpaneler, bytet kostar 4 500 kr), 5.273
  (kvitton), 5.483 (vaccin), 5.489 (halkolyckor) och 5.637 (skyddsnät).
- Serierna 5.479–5.483 och 5.487–5.491 hade gemensamma ledtrådar. Nu har alla egna.
- 5.68 visar nu varför exakt en sexa är \(3\cdot\frac16\cdot\frac56\cdot\frac56\).
- Svarsformat:
  - Sannolikheter som inte begärs i procent har formatet sannolikhet: 5.230, 5.570 (exakt 19/118), 5.635 och 5.639.
  - Svar som begärs i procent har formatet procent med enheten %. Utan enheten godtog KG decimaltalet med procenttecken
    (”0,015 %” för 1,5 %) och för stora svar (”0,5 %” för 0,005 %).
  - Borttagna anvisningar: ”Svara i procent.”, ”Svara i decimalform.” och ”Avrunda …” i 5.570.
  - Toleranser som godtog fel svar är nu snäva.
- Låsta i `tools/fellogg-2026-11-02-1319.test.js`: 5.272, 5.485, 5.486 (cyklar för 12 000 kr, 360 kr) och 5.490
  (0,0005, toleransen 0 och ”Avrunda till fyra decimaler.”). De fick bara nya facit och ledtrådar. 5.486 har kvar samma
  cykelpris som 5.634, men frågorna är olika.

Fynd i KG:s rättning (index.html, gäller alla banker, inte ändrat här):
- Formatet sannolikhet godtar ett decimaltal med procenttecken: ”0,28 %” godtas för 0,28.
- Formatet vinst eller förlust godtar inte svar med ordet först: ”förlust 5 kr” och ”förlorar 5 kr” underkänns, men
  ”5 kr förlust” och ”−5” godtas. Därför står ”En förlust skrivs som ett negativt tal.” kvar i 5.640.
- Samma fel gör att ”förlust 10 000 kr” underkänns i 5.68.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 46 uppgifter (51 kort med delkort): inga fel utom KG-fynden ovan. Grova men
  korrekta avrundningar, som 30 % för 28 %, godtas.
- Mobil och dator med lösning (49 kort): inga för breda rader efter att två rader i 5.68 och 5.490 delades.
  Genomlästa skärmbilder: 5.570 och 5.40 c.
- Validatorn: inga fynd i området.
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

## Korrelation och kausalitet (2026-12-17)

Skript: `tools/bygg-fas5-ma1-korrelation-2026-12-17.py`. Det ändrar 78 av de 85 uppgifterna i `korrelation`. 5.678–5.684
hade redan rubriker och genomtänkta facit och lämnas orörda.

Brister och åtgärder:
- Rubriker:
  - De flesta facit var en eller två punkter utan rubrik. Sju började med ”Steg 1:”, och tjugo hade samma tre mallrubriker.
  - Nu säger varje rubrik vad man gör i uppgiften: läser riktningen, bedömer spridningen, söker en bakomliggande
    variabel, vänder på orsaksriktningen eller lottar grupper i ett experiment.
- Kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 5.185 och 5.503 | glass och badolyckor i 5.81 | solkräm och grillkol, solglasögon och getingstick |
  | 5.505 | glass och drunkning | vinterjackor och förkylningar |
  | 5.186 och 5.506 | brandstationer och bränder i 5.08 | restauranger med fler anställda, skidorter med fler pistmaskiner |
  | 5.509 | skostorlek och läsförmåga i 5.80 | fönster och elräkning |

- 5.71, 5.75, 5.77 och 5.166 hade exakt samma text: ”Beskriv korrelationen i punktdiagrammet.” Nu säger texten vad
  axlarna visar. Figurerna är oförändrade.
- Gemensamma ledtrådar:
  - Serierna 5.194–5.196, 5.494–5.502 och 5.503–5.517 hade gemensamma ledtrådar. Nu har alla egna.
  - Ledtrådarna i 5.503–5.517 handlade om bakomliggande variabler även i frågor om kontrollgrupp, omvänd kausalitet och
    slumpning.
- 5.199: rätt alternativ hänvisade till ett diagram som inte finns. Nu står ”undersökningen”.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 85 uppgifter (90 kort med delkort): 0 fel.
- Mobil och dator med lösning (81 kort): inga för breda rader. Genomlästa skärmbilder: 5.509 och 5.74. Efter
  genomläsningen fick rubrikerna med en bakomliggande variabel formen ”Bakomliggande variabel som påverkar båda: …” i
  stället för två kolon.
- Validatorn: inga fynd i området. Ma1 har nu 52 varningar i stället för 53.
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

## Urval och felkällor (2026-12-17)

Skript: `tools/bygg-fas5-ma1-urvalsmetoder-2026-12-17.py`. Det ändrar 43 av de 50 uppgifterna i `urvalsmetoder`. 5.665–5.671
hade redan rubriker och genomtänkta facit och lämnas orörda.

Brister och åtgärder:
- Rubriker:
  - Facit var en eller två punkter utan rubrik, och fyra började med ”Steg 1:”.
  - Nu har varje steg en rubrik som säger vad steget handlar om: vilka som kan komma med i urvalet, vilken grupp som
    missas, åt vilket håll resultatet blir fel, eller vilken urvalsmetod som beskrivs. Urvalsmetoden definieras i
    rubriken, till exempel ”Stratifierat urval: dela i grupper och lotta inom varje grupp”.
- Kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 5.521 | 5.222 (var 20:e person) | var 50:e flaska på ett löpande band |
  | 5.525 | 5.224 (varför stickprov) | ett opinionsinstitut inför ett val |
  | 5.526 | simhallen i 5.107 | invånarnas läsvanor bland biblioteksbesökare |
  | 5.529 | 5.225 (bortfall) | en enkät till bilägare om parkeringen |
  | 5.220 | 5.66 | nya alternativ |

  `stickprov-standardavvikelse.test.js` kräver ordet ”invånarna” i 5.526. Det står kvar.
- Serien 5.518–5.529 hade samma ledtråd om population och stickprov, även i frågor om urvalsmetod och bortfall. Nu har
  alla egna.
- 5.571: ”Avrunda till en decimal.” och toleransen 0,05 på 50 % togs bort.

Kontroller:
- `kg-sjalvrattning-kontroll.cjs` på alla 50 uppgifter (53 kort med delkort): inga fel i det som ändrades. Det äldre
  svarsalternativet i 5.65 a godtar ”populationen” men inte ”population”.
- Mobil och dator med lösning (45 kort): inga för breda rader. Genomläst skärmbild: 5.571.
- Validatorn: inga fynd i området.
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

## Signifikans och felkällor (2026-12-17, kapitel 5 klart)

Skript: `tools/bygg-fas5-ma1-signifikans-2026-12-17.py`. Det ändrar 79 av de 85 uppgifterna i `signifikans`. 5.672–5.677
hade redan rubriker och genomtänkta facit och lämnas orörda.

Brister och åtgärder:
- Rubriker:
  - De flesta facit var en eller två meningar utan rubrik, och sex började med ”Steg 1:”.
  - Nu har varje steg en rubrik: vilken felkälla det är och åt vilket håll resultatet blir fel, vad signifikansen
    säger och inte säger (”Signifikant betyder inte stor”), eller hur osäkerhetsintervallet räknas
    (”Osäkerhetsintervall: resultatet ± felmarginalen”).
- Kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 5.117, 5.175 | 5.531 (en våg som visar för mycket) | löparklocka som mäter 3 % för kort, slitet måttband |
  | 5.530, 5.111, 5.174 | skolmaten i 5.176 | gymmets öppettider, bibliotekets söndagsöppet, lokaltidningens webbenkät |
  | 5.182, 5.63 | kollektivtrafiken i 5.535 | ett nytt badhus, stadsbiblioteket |
  | 5.112 | nätomröstningen i 5.115 | besöksräkning på en julmarknad |
  | 5.180, 5.533 | bortfallet i 5.64 | idrottsförening, kundundersökning per telefon |
  | 5.61, 5.206 | 20 mot 2 000 deltagare i 5.11 | sömnmedel, bageriets två provveckor |
  | 5.207, 5.212, 5.548 | 5.27 (signifikant är inte stort) | webbshop, tandkräm, frukost och provresultat |
  | 5.282 | 5.553 (halverad felmarginal) | 400 personer och ±5, hur många för ±2,5 (1 600) |
  | 5.550 | 5.549 (34 % ± 2,5) | 62 % ± 4, högsta värdet 66 % |

  `stickprov-standardavvikelse.test.js` kräver ”invånarna” i 5.182 och 5.535. Det står kvar.
- Ledtrådar: serierna 5.530–5.542, 5.543–5.548 och 5.549–5.555 hade var sin gemensam ledtråd. Nu har alla egna.
- 5.211: kommentaren till ”Falskt” beskrev signifikans som ”hur troligt det är att skillnaden bara beror på slumpen”.
  Det är en vanlig feltolkning. Nu står det att skillnaden är svår att förklara med enbart slumpvariation.
- Svarsfält:
  - 5.549 och 5.550 har svarEnhet ”%”.
  - 5.551, 5.552 och 5.554 har ”procentenheter”.
  - 5.553 har ”gånger”.
  - 5.282 har ”personer” och ett toleransfält.
- Mobilvy:
  - 5.11: tabellen hade fyra kolumner och bröt ”Grupp” och ”Studie” mitt i ordet. Nu har den tre kolumner (Studie X,
    Studie Y).
  - Ny text har hårt mellanslag före %, så att ”60 %” inte bryts.
- Låsta värden behålls:
  - 5.90: nollhypotesen och p-värdet.
  - 5.97: Falskt och Sant.
  - 5.554: 1,5 och ledtråden om roten.
  - 5.531 och 5.539: flervalskort.

Kontroller:
- `kg-fler.cjs` på 17 uppgifter med svarsfält eller nya alternativ (19 kort): 0 fel. ”1600 st” underkänns i 5.282,
  eftersom enheten är personer.
- Mobil och dator med lösning (80 kort): inga för breda rader. Genomlästa skärmbilder: 5.11, 5.206 och 5.282.
- Validatorn: inga fynd i området.
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125). Dess delar om 5.554 och
  5.97 går igenom.

Hela kapitel 5 är klart.

## Kalkylprogram och privatekonomi (2026-12-17, första området i kapitel 6)

Skript: `tools/bygg-fas5-ma1-kalkylprogram-2026-12-17.py`. Det ändrar alla 41 uppgifter i `kalkylprogram`.

Brister och åtgärder:
- Rubriker:
  - Facit var en eller två rader utan rubrik. 6.45 och 6.123 hade mallfacit och mallledtrådar (”Metod: Identifiera
    först vilka celler …”).
  - Nu har varje steg en rubrik med regeln eller formeln, till exempel ”Procentuell förändring: (nytt − gammalt)/gammalt”,
    ”När formeln kopieras nedåt ökar radnumren lika mycket” och ”Dollartecken låser en referens”.
  - Formler i facit står som kod och kontrolleras med värdena i bladet.
- Delledtrådar: delkorten i 15 flerdelsuppgifter delade huvudledtråden. Nu har varje delkort en egen.
- Kloner och nästan-kloner:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 6.04, 6.127 | andel som återstår av budgeten (6.123 c, 6.125) | hyreshöjning (42 %), mat och resor (25 %) |
  | 6.129 | 6.01 (240 → 264, 10 %) | elräkning 1 250 → 1 400 kr (12 %) |
  | 6.131 | 6.47 (25 % rabatt) | cykel på rea, 15 % (4 080 kr) |
  | 6.20 | 6.132 (spara en procent av lönen) | 20 % av studiebidraget (250 kr) |
  | 6.125 | abstrakt | Noahs resekassa |

- Figurer och text:
  - 6.123: figuren visade ”övrigt: 9 600 kr”, alltså svaret på a). Etiketten är nu ”kvar”.
  - 6.128: den onödiga variabeln \(p\) är borttagen ur texten.
- Svarsfält:
  - 6.50 a: alternativen A–D stod i texten, och svaret var bokstaven B. Delkortet är nu ett flervalskort med
    kommentarer, och på papper är frågan öppen.
  - 6.128: svaret lagras oavrundat och ”Avrunda till två decimaler.” är borttaget ur KG.
  - Svar i kronor och procent har svarEnhet: 6.04, 6.20, 6.37, 6.125, 6.127–6.129, 6.131 och 6.132.
- Låsta värden behålls:
  - 6.450–6.458 (omgång F). 6.457 har fortfarande inget rått dollartecken.
  - 6.419 (verktyg).

Kontroller:
- `kg-fler.cjs` på alla 41 uppgifter (79 kort): inga fel. ”2” godtas för 2,48 % i 6.37, eftersom det är en korrekt
  avrundning (beslut 2026-10-19).
- Mobil och dator med lösning (64 kort): fem breda rader är delade, sedan inga. Genomlästa skärmbilder: 6.50 a och
  6.123 a.
- Validatorn: inga fynd i området. Ma1 har ett fynd färre i båda kolumnerna (51 och 146).
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `samhallsliv` och `programmering` i kapitel 6.

## Samhällsliv och matematikens historia (2026-12-17, kapitel 6)

`tools/bygg-fas5-ma1-samhallsliv-2026-12-17.py`, 56 av 57 uppgifter ändrade (6.409 var redan bra).

- Facit: varje steg har en rubrik med regeln eller formeln, till exempel ”Flera förändringar: multiplicera
  förändringsfaktorerna”, ”Viktat medelvärde = total restid / antal personer” och ”Exponentiell modell”. Mallrubriken
  ”Steg 1:” i 6.05, 6.95, 6.101 och 6.136 är borta. 6.39 och 6.112 har egna ledtrådar per delkort.
- Kloner med nya sammanhang:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 6.99, 6.108 | 6.102 a (energi per hushåll · antal hushåll) | pizzeria +20 % pris, −10 % antal (+8 %); badhus −12 % pris, +10 % besökare (−3,2 %) |
  | 6.109 | 6.22 (elanvändning, procentuell minskning) | vattenförbrukning 250 → 215 m³ (14 %) |
  | 6.98 | 6.101 (upp och ned lika många procent) | fond +50 % och −50 % (75 %) |
  | 6.116 | 6.38 (1,8 % per år) | 2,5 % per år, 7 år |
  | 6.117 | 6.120 (månadskort) | årskort på gym, 4 680 kr och 156 pass (30 kr) |

- Verkliga sammanhang i stället för abstrakta: 6.17 (sålt soffa), 6.21 (fritid och kultur), 6.35 (Elin tänker på ett
  tal; texten nämnde en figur som inte fanns), 6.94 (skoltidningen), 6.103 (bil och buss), 6.104 (Lisas resor till
  jobbet), 6.105 (solpaneler), 6.107 (skolrestaurang), 6.110 (företag), 6.114 (vårdcentral), 6.137 (kafé).
- Text och figurer:
  - 6.24 sa att priset ”ser ut att tredubblas”, men med axeln 98–104 ser det ut som en fördubbling. Uppgiften har
    fått ett stapeldiagram och ett sammanhang (kaffepris).
  - 6.28: ”alternativt tidsystem” → ”påhittat tidssystem”.
  - 6.111 och 6.113: ”ungefär” är borttaget, eftersom svaret är exakt.
- Alternativ: 6.40 hade två meningslösa distraktorer (”procent får bara användas upp till 50 %”, ”92 är inte ett
  heltal”), som är utbytta. ”Pythagoras ensam” → ”Pythagoras”, ”Pascal och Fermat endast” → ”Pascal och Fermat”,
  ”Venn-diagram” → ”Venndiagram”.
- Svarsfält: exakta värden med tolerans 1e-9 (6.103 = 100/3, 6.106, 6.111, 6.112 b = 42/216 · 100) och svarEnhet på
  alla numeriska svar (%, Mkr, kWh, m³, kg, minuter, år, resor, platser, personer, invånare, deltagare). 6.117 har
  miniräknare (4 680/156).
- Låst värde behålls: 6.38 har miniräknare men inte GeoGebra.

Kontroller:
- `kg-fler.cjs` på alla 57 uppgifter (62 kort). ”20 %” godtas för 19,4 % i 6.112 b (korrekt avrundning). ”36 miljoner”
  utan ”kronor” godtas inte med svarEnhet Mkr, men ”36”, ”36 Mkr” och ”36 miljoner kronor” godtas.
- Mobil och dator med lösning (59 kort): tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomlästa skärmbilder: 6.24 och 6.96.
- Validatorn: inga fynd i området. Ma1 har ett fynd färre (51 och 145).
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `programmering` i kapitel 6.

## Programmering (2026-12-17, kapitel 6 klart)

`tools/bygg-fas5-ma1-programmering-2026-12-17.py`, 30 av 34 uppgifter ändrade. 6.34, 6.405, 6.406 och 6.439 hade redan
bra facit och är orörda.

- Facit: tolv facit hade samma mallrubrik, ”Följ programmet rad för rad och håll reda på variablernas värden”, och
  6.422–6.427 hade inga steg. Nu beskriver rubrikerna det som händer i just programmet: ”`range(1, 6)` ger talen 1–5”,
  ”Pröva villkoren uppifrån”, ”Varje år: först räntan, sedan uttaget”, ”Lista värdena som uppfyller villkoret” osv.
- 6.435: formeln i facit saknade sitt avslutande `\]`, så steget visades som rå LaTeX.
- Kloner med nya program:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 6.33 | 6.420 (1 000 kr · 1,07 tills 2 000 kr, svar 11) | läkemedel 500 mg · 0,8 så länge mängden är över 100 mg (8) |
  | 6.403 | 6.421 (1 + 2 + … + 5) | Majas sparande 10 + 20 + … + 50 (150) |
  | 6.418 | 6.433 (x = 2x ± 1 från 5 tre gånger) | x = x/2 + 10 från 80 (27,5) |
  | 6.423 | 6.440 (räkna tal delbara med 3 eller 4) | summan av de jämna talen 1–10 (30) |
  | 6.427 | 6.441 (insättning och 5 % ränta) | konto med 4 % ränta och uttag 300 kr per år (1313) |

- Sammanhang: 6.13 (sparkapital), 6.401 (pris som höjs 2 % per år), 6.402 (planta som växer 4 cm i veckan).
- Inledningar: tio uppgifter började med ”Vad skriver programmet ut?” (validatorfynd). Fem har fått en annan inledning
  (6.418, 6.421, 6.423, 6.430, 6.432), och fyndet är borta.
- 6.14: delkorten har egna ledtrådar. Svaret i c lagras oavrundat (1 000 · 1,07⁴), och ”Avrunda till två decimaler.” är
  borttaget ur KG.
- Låsta värden behålls: 6.430–6.441 (`ma1-omgang-d-2026-10-24`, som också förbjuder samma svar som andra kort i
  området) och alternativen i 6.405 (`saknat-underlag-2026-11-06`). Därför ändrades klonerna 6.423 och 6.427, inte
  6.440 och 6.441.

Kontroller:
- `kg-fler.cjs` på alla 34 uppgifter (37 kort). ”106” godtas för 106,1208 i 6.401 och ”1655,1” för 1655,06 i 6.441.
  Båda är korrekta avrundningar (beslut 2026-10-19).
- Mobil och dator med lösning (32 kort): två breda rader (6.417 och 6.427) är delade, sedan inga. Genomläst skärmbild:
  6.33.
- Validatorn: inga fynd i området. Ma1 har ett fynd färre (51 och 144).
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: kapitel 7, med början i `proportionalitet_yrke`.

## Proportionalitet i yrkeslivet (2026-12-17, första området i kapitel 7)

Skript: `tools/bygg-fas5-ma1-proportionalitet-yrke-2026-12-17.py`. 50 av 54 uppgifter ändrade. 7.722, 7.724, 7.726 och
7.732 hade redan egna facit och sammanhang och lämnades orörda.

- Mallfacit och mallledtrådar (”Räkna först ut värdet för en enhet”, ”Använd proportionalitet”) i 7.57, 7.81, 7.144 och
  7.402–7.410 är ersatta med rubriker och ledtrådar för just uppgiften, med regeln utskriven
  (”Proportionalitet: \(y=k\cdot x\)”, ”Delning i förhållandet 23 : 15”).
- 7.79 hade ett facit utan lösning. Nu: 456 kg delas i förhållandet 23 : 15, alltså 276 kg och 180 kg, k = 100 och
  p = 10.
- Kloner med nya sammanhang:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.149 | buljong, 2,4 L till 8 portioner, 25 portioner | 7,5 L |
  | 7.144 | golvlack, 2,5 L räcker till 30 m² | 12, 60, 7,5 |
  | 7.403 | takfärg, 3 L räcker till 21 m², tak på 35 m² | 5 |
  | 7.81 | omvända frågor (hur mycket koncentrat, hur stor volym, vilken halt) | 5 g, 250 ml, 10 % |
  | 7.154 | sylt med 45 % socker, 400 g | 180, 220 |
  | 7.158 | dosering 40 ml per 5 L | 64 ml, 96 ml, 12,5 liter |
  | 7.146 | bageri | 630 bullar |
  | 7.151 | växtnäring | 2,4 dl |

- Sammanhang: 7.01 (fisk), 7.09 och 7.42 (saft), 7.10 (fogbruk), 7.66 (förpackningsmaskin), 7.145 (bassäng),
  7.150 (kakelplattor), 7.152 och 7.156 (fönsterputs), 7.160 (spolarvätska). 7.153 har inte längre ”förhållandet 1:20”
  i frågan, eftersom det var det eleven skulle räkna fram.
- Svarsinstruktioner i `t` (”Svara i gram.”) är flyttade till `kgInstruktion`. Exakta svar lagras i 7.09
  (7/0,95 och 24,5/0,9), 7.43, 7.147, 7.157 c och 7.159, och avrundningskraven är borttagna (beslut 2026-10-19).
- `svarEnhet` på alla numeriska svar (kg, liter, ml, %, L).
- Låsta värden behålls: 7.01 och 7.10 (`felrapporter-2026-10-12-0958`), 7.161 med `rättSvar` som strängen '14'
  (`fellogg-2026-11-04-0757`), 7.142 och 7.147 (samma test) och 7.720–7.732 (`ma1-omgang-c`, inga samma svar som
  andra kort i området).

Kontroller:
- `kg-fler.cjs` på alla 54 uppgifter (85 kort, flerfältsuppgifterna 7.09 och 7.159 fält för fält). Korrekta grövre
  avrundningar godtas: ”10 %” för 7.43, ”8” för 7.144 c, ”9” för 7.147 och ”7” för 7.09.
- Mobil och dator med lösning (67 kort): breda rader i 7.145 och 7.159 är delade, sedan inga. Genomläst skärmbild: 7.79.
- Validatorn: inga fynd i området. Ma1 har två fynd färre (51 och 142).
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `skala_likformighet`.

## Skala och likformighet (2026-12-17, kapitel 7)

Skript: `tools/bygg-fas5-ma1-skala-likformighet-2026-12-17.py`. Alla 58 uppgifter ändrade.

- Mallrubrikerna ”Skala \(1:n\): verkligheten är \(n\) gånger större än bilden” (femton facit) och ”Enhetsbyte: 1 km =
  1 000 m, 1 kg = 1 000 g, 1 h = 60 min …” (fem facit där bara meter till centimeter behövdes) är ersatta med rubriker
  för just uppgiften. Ett tjugotal facit utan rubriker har fått steg. 7.411–7.417 delade ledtråden ”Skala 1:N betyder
  att …” och har nu egna.
- Fel som är rättade:
  - 7.208 hade svaret 30 cm men svarEnhet m, så ”30 cm” tolkades som 0,3 m och underkändes.
  - 7.212 sa ”längdskalfaktorn 0,5 från den mindre till den större”. Nu förminskas ett foto.
  - 7.703 hade alternativet ”1 m på ritningen motsvarar 50 m i verkligheten” markerat som fel, fast det är sant. Det är
    utbytt mot ”1 cm … 50 m” (skala 1:5 000).
  - 7.701 och 7.800 hade båda svaret 8, vilket `ma1-geometri-variation-2026-10-24` förbjuder (testet föll redan före
    fas 5). 7.800 har nu 36 cm² och svaret 9 m², och testet går igenom.
  - 7.26: ordet ”förminskas” i figuren låg över kanten på den vänstra ritningen. Det är flyttat upp över pilen.
- Kloner med nya sammanhang:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 7.100, 7.206 | 7.99, 7.411 (ritning 1:50, ”rum”) | säng (2 m); trädgårdsgång i skala 1:200 (13 m) |
  | 7.412 | 7.98 (karta 1:25 000) | orienteringskarta 1:10 000 (400 m) |
  | 7.413 | 7.207 (skala 1:100) | badkar i skala 1:20 (8,5 cm) |
  | 7.209 | 7.203 (1,5 och 6,0 cm) | soffa 2,1 m som 7,0 cm (1:30) |
  | 7.416 | 7.707 (skala 1:50) | altan 3,6 m som 4,5 cm (N = 80) |
  | 7.546 | 7.544, 7.545 | fotbollsplan 105 m × 68 m i skala 1:1 000 |
  | 7.92 c | (bara skalans definition) | fönster 3,5 cm på ritningen (87,5 cm) |
  | 7.537 | 7.97 (sjö på karta) | naturreservat |
  | 7.210–7.213 | varandra (”två likformiga figurer har …”) | affisch, trädgårdsland, fotokopia, pizza |

- Sammanhang: 7.02 (duschvägg), 7.93 (namnskyltar), 7.96 (ramp), 7.98 (vandringsled), 7.99 (garage), 7.202 (cykelväg),
  7.203 (camping), 7.207 (hus), 7.208 (motorcykel), 7.411 (vardagsrum), 7.414 (skruv), 7.538 (carport).
- ”Svara i …” står inte längre i uppgiftstexten utan i kgInstruktion eller svarEtiketter. Alla numeriska svar har
  svarEnhet utom faktorer, k och N. 7.537 har svarEnhet hektar, eftersom KG inte godtog ”37,5 hektar” med ha.
- Låsta värden behålls: 7.700–7.713, texten i 7.545 och alternativen i 7.798 och 7.799.

Kontroller:
- `kg-fler.cjs` på alla 58 uppgifter (66 kort, flerfältsuppgifterna fält för fält): inga verkliga fel. KG räknar om
  enheter, så ”430 cm” godtas för 4,3 m och ”24000 kg” för 24 ton.
- Mobil och dator med lösning (63 kort): tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomlästa skärmbilder: 7.26, 7.97 och 7.546.
- Validatorn: inga fynd i området. Ma1 har två fynd färre (51 och 140).
- Tester som läser Ma1-banken: `ma1-geometri-variation-2026-10-24` går nu igenom. Övriga ger samma resultat som före
  ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `matning_enheter`.

## Mätning och enheter (2026-12-17, kapitel 7)

Skript: `tools/bygg-fas5-ma1-matning-enheter-2026-12-17.py`. 39 av 40 uppgifter ändrade. 7.38 hade redan ett bra
facit och lämnades orörd.

- Mallfacit: delkorten i 7.14, 7.44, 7.62, 7.68 och 7.127 hade bara ”Metod: Gör enhetsomvandlingarna först …” och
  ”Genomför sedan beräkningen …” utan uträkning. Tolv facit hade rubriken ”Enhetsbyte: 1 km = 1 000 m, 1 kg = 1 000 g,
  1 h = 60 min …”, också där det gällde cl eller minuter. 7.418–7.429 delade en ledtråd. Nu har varje steg en rubrik
  med det samband som används (”1 dl = 100 ml, så multiplicera med 100”), och varje kort har en egen ledtråd.
- Trasiga formler: ”84 c m” (7.13), ”\frac{1{,}35 g}{c} m^{3}” (7.27), ”1{,}45 m^{3}” (7.69), ”7{,}5 h” (7.125).
- Samma omvandling i flera kort, nu med andra enheter:

  | Uppgift | Var samma som | Nu |
  |---|---|---|
  | 7.126 | 7.03 och 7.429 (m till cm, mm till m, km till m) | m till dm, mm till dm, km till mil |
  | 7.129 | 7.14 a och 7.131 a (liter till ml) | 3,6 dl mjölk till ml |
  | 7.131 | 7.14 (liter och ml) | dl till ml, ml till cl, m³ till liter |
  | 7.130 a | 7.14 c (kg till g) | 2,5 hg till gram |
  | 7.127 a | 7.62 a och 7.421 (m³ till liter) | 0,85 liter till cm³ |
  | 7.62 c | 7.127 b (cm³ till liter) | 2 500 cm³ till dl |
  | 7.128 | 7.124 a (m² till cm²) | m² till dm² |

- Sammanhang: 7.122 (list), 7.123 (pump i ett vattenverk i stället för ”ett system”), 7.125 (pappersmaskin i stället
  för ”material”), 7.534 (vattentank på en gård).
- Svarsform i uppgiftstexten är borttagen i 7.69, 7.123, 7.427, 7.523, 7.524, 7.543 och 7.781–7.784. Svaren lagras
  exakt med svarEnhet, så korrekt avrundade svar godtas. Två undantag: 7.524 (droppar per minut) lagras som 42 med
  toleransen 0,5, så att ”41,7” godtas men inte ”40”. 7.534 (hela hinkar) är ett exakt antal.
- Låsta värden behålls: 7.03 (`felrapporter-2026-10-12-0958`), svarEnhet i 7.123 (`fellogg-2026-11-04-0757`) och
  7.781–7.784 (`ma1-niva3-omgang-b-2026-10-25`).

Kontroller:
- `kg-fler.cjs` på alla 40 uppgifter (75 kort, flerfältsuppgifterna fält för fält): inga verkliga fel. KG godtar mil,
  dm, hg, cl, dm², cm³ och ml/h.
- Mobil och dator med lösning (62 kort): tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomlästa skärmbilder: 7.69 och 7.123 a.
- Validatorn: inga fynd i området (Ma1 51 och 140).
- Tester som läser Ma1-banken: samma resultat utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `uppskattning_overslag`.

## Uppskattning och överslag (2026-12-17, kapitel 7)

Skript: `tools/bygg-fas5-ma1-uppskattning-overslag-2026-12-17.py`. 38 av 42 uppgifter ändrade. 7.437, 7.786, 7.787
och 7.788 hade redan bra facit och lämnades orörda.

- Mallrubriken ”Överslag: avrunda talen så att räkningen går att göra i huvudet” (elva facit) och mallfacit med
  ”Metod: …” och ”Andra närliggande avrundningar …” (7.174, 7.176, 7.179, 7.181, 7.183) är ersatta. Rubrikerna säger
  nu vilka tal som avrundas (”2,1 % är nära 2 % och 4 980 är nära 5 000”). Ungefär hälften av facit saknade rubriker.
  7.430–7.434 och 7.436–7.441 delade två ledtrådar, även 7.438 och 7.441, där inget ska räknas. Nu har varje kort en
  egen ledtråd.
- Trasiga formler: ”2 000 k r” (7.177) och ”270 k r” (7.439).
- Sex kort hade överslaget 10 000. Fem har fått nya tal och sammanhang:

  | Uppgift | Nu | Överslag |
  |---|---|---|
  | 7.108 | faktura på 4 847 kr | 5 000 kr |
  | 7.109 | \(6{,}9\cdot51\) | 350 |
  | 7.111 | 389 + 612 + 197 | 1 200 |
  | 7.174 | 28 miniräknare för 149 kr styck | 4 500 kr |
  | 7.181 | 296 lådor med 12 produkter | 3 600 |

- 7.106 var nästan samma text som 7.04 (validatorfynd). Den gäller nu kaffeförsäljningen på ett café.
- 7.16 godtog bara exakt 10 000. Nu godtas överslag mellan 9 000 och 11 000, till exempel 47 · 200 = 9 400.
- ”Avrunda uppåt till helt antal.” (7.541) och kgInstruktion ”Avrunda till två decimaler.” (7.785) är borttagna. KG
  godtog inte ”15,11” mot det exakta 15,1125 i 7.785, så svaret står kvar som 15,11 med toleransen 0,005.
- Låsta värden behålls: 7.178 och 7.435, verktygen i 7.104, 7.105 och 7.541 och 7.785–7.788.

Kontroller:
- `kg-fler.cjs` på alla 42 uppgifter (44 kort): inga verkliga fel.
- Mobil och dator med lösning (43 kort): tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomläst skärmbild: 7.105.
- Validatorn: inga fynd i området. Ma1 har ett fynd färre (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `matfel_felmarginal`.

## Mätfel och felmarginal (2026-12-17, kapitel 7)

Byggskript: `tools/bygg-fas5-ma1-matfel-felmarginal-2026-12-17.py`. Alla 38 uppgifter är ändrade.

- Mallrubriken ”Intervall: mätvärdet minus och plus osäkerheten” stod i tretton facit, två gånger i 7.139.
  ”Relativt fel: absolut fel / värdet” stod i fem facit. Nu säger varje rubrik vad som görs med just de talen,
  till exempel ”Pallen kan vara 0,5 cm kortare eller längre”. Ungefär hälften av facit saknade rubriker.
- 7.442–7.449 delade ledtråden ”Toleransen ± anger …”, också i 7.445 och 7.447 som handlar om mätfel. 7.450–7.453
  delade ”Jämför mätvärdet med det tillåtna intervallet …”, också i 7.451 (slumpmässiga fel), 7.452 (systematiskt
  fel) och 7.453 (antal decimaler). Nu har alla egna ledtrådar.
- Figurerna i 7.133, 7.139 och 7.141 visade svaret, alltså intervallets gränser. Gränserna är nu frågetecken.
- 7.17 hade två d)-rader. 7.533 hade ett avrundningskrav i kgInstruktion och en rörig slutsats. 7.446 hade
  ”Svara i meter.” i uppgiften.
- Rättningen var för generös på två ställen. 7.184 godtog ”0,02 %”, och den rättas nu som tal med enheten %. 7.75 a
  godtog 59,8 cm, som är kravets gräns i b), och rättas nu exakt.
- Abstrakta tal (”Ett mätvärde är 60 …”) och nästan lika kort har fått egna sammanhang:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.184 | fisk 50 ± 1 cm | 2 % |
  | 7.185 | bord 80 ± 2 cm och rum 400 ± 10 cm | samma, 2,5 % |
  | 7.186 | personvåg 90 kg, 1 % | 0,9 kg |
  | 7.187 | 125 g salt, högst 2 % | 2,5 g |
  | 7.188 | bensinpump 40 liter, 0,5 % (hade samma svar som 7.75 a) | 39,8–40,2 liter |
  | 7.189 | barn 12,4 ± 0,2 kg | 12,6 kg |
  | 7.190 | hink 8 ± 0,5 liter | 7,5 liter |
  | 7.191 | flaska 250 ± 5 ml | nej |
  | 7.192 | stege 3,75 ± 0,05 m | 3,70 och 3,80 m |
  | 7.193 | hundens mankhöjd 46–50 cm | 48 ± 2 cm |
  | 7.443 | borrhål 24 mm ± 0,4 mm (hade samma mått som 7.442) | 23,6 mm |

  Sammanhang har också lagts till i 7.05 (två elever mäter samma penna), 7.29 (pall, potatissäck, mätglas), 7.75
  (bordsben av två rörbitar), 7.132 (skruv och bricka), 7.135 (paket), 7.137 (penna), 7.138 (maskindel), 7.140
  (visitkort), 7.442 (metallbitar), 7.448 (gardin), 7.451 (boll på en ramp) och 7.453 (två personer mäter ett rum).
- 7.134 (nivå 5) har nu hela lösningen: båda villkoren på normalform, pq-formeln och en rad om grafisk lösning i
  GeoGebra. Här finns ingen SVG-graf, eftersom de två skärningspunkterna (0,0712 och 0,0717) inte går att skilja åt i
  en ritad graf.
- 7.05 behåller fyra kommenterade alternativ (`ma1-samband-matning-2026-11-02`).

Kontroller:
- `kg-fler.cjs` på alla 38 uppgifter (52 kort): inga verkliga fel. Precis som i andra områden godtar KG ett korrekt
  avrundat grövre svar, till exempel 50 för 49,7. 7.446 godtar också ”4,5” för 4,55, vilket troligen beror på
  avrundning av flyttal i KG:s jämförelse. Det rör KG:s `index.html` och är inte åtgärdat här.
- Mobil och dator med lösning (44 kort, 7.134 visas inte i KG): inga breda rader efter att tolv formelpar delats upp på
  två rader. Genomlästa skärmbilder: 7.17 och 7.139a.
- Validatorn: inga fynd i området (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `spill_svinnostnad`.

## Spill och svinn (2026-12-17, kapitel 7)

Byggskript: `tools/bygg-fas5-ma1-spill-svinnostnad-2026-12-17.py`. Alla 45 uppgifter är ändrade.

- Mallrubrikerna ”Spillpåslag: beställning = behov · (1 + spill)” (fjorton facit), ”Svinn: kvar = mängd · (1 − svinn)”
  (sex), ”Svinn i procent”, ”Utbyte …” och ”Antal gånger pris per styck” är ersatta. Rubrikerna säger nu vad som
  händer med just de talen, till exempel ”20 % försvinner, så 80 % blir kvar”. Tolv facit saknade rubriker.
- Delkorten i 7.18 och 7.25 hade mallfacit och mallledtråd om kostnader (”Metod: Dela först upp kostnaden i sina
  delar …”), och delkorten i 7.30 hade samma ledtråd. 7.454–7.465 delade ledtråden ”Spill läggs till nettobehovet …”,
  också i svinnuppgifterna, där något försvinner. 7.466–7.469 delade en ledtråd. Alla har nu egna ledtrådar.
- 7.18 b avslöjade svaret på a (”med den exakta mängden 58,24 m²”) och hade ”avrunda till hela kronor” i uppgiften.
  7.225 och 7.226 hade ett stycke inuti ett annat stycke. 7.539 använde golvfunktionen ⌊ ⌋, och nu förklaras samma
  sak med ord.
- Avrundningskrav i kgInstruktion (7.06, 7.18, 7.25, 7.222, 7.458, 7.539, 7.540, 7.761) är borttagna. Svaren lagras
  exakt (till exempel 58,24, 16 831,36 och 12,96), och KG godtar korrekt avrundade svar. Svar som var text (7.25,
  7.30 och 7.74) är nu tal med enhet. Procentsvar rättas som tal med enheten %.
- Samma svar eller nästan samma uppgift har fått nya tal eller sammanhang:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.30 a | trädäck 25 m², 12 % (var samma som 7.454) | 28 m² |
  | 7.223 | staketnät, 7 412 kr (hade samma svar som 7.229) | 9 % |
  | 7.227 | rör, 81 m med 8 % spill (svaret 50 fanns i tre uppgifter) | 75 m |
  | 7.464 | gipsskivor, 61,6 m² kvar | 70 m² |
  | 7.540 | räkor, utbyte 40 % (var nästan samma som 7.757) | 7,5 kg |
  | 7.456 | panel till en bastu (var kabel med 5 % som 7.762) | 84 m |
  | 7.457 | morötter (området hade fyra potatisuppgifter) | 4 kg |
  | 7.461 | benfritt lammkött | 5 kg |

  Sammanhang har också lagts till i 7.06 (klinker), 7.18 (klinker), 7.25 (badrumsgolv), 7.30 b och c (kabel,
  trädgårdsmur), 7.222 (trall), 7.224 (staketnät), 7.225 (elektriker), 7.226 (kantsten), 7.228 (panel), 7.229
  (golvlist) och 7.763 (parkett). Nu har inga två uppgifter i området samma enkla svar.
- Låsta värden behålls: 7.06 (`felrapporter-2026-10-12-0958`) och 7.752–7.763 (`ma1-omgang-d-2026-10-24`, där inget
  annat kort i området får ha samma svar som de tolv).

Kontroller:
- `kg-fler.cjs` på alla 45 uppgifter (58 kort): inga verkliga fel. 7.25 c godtar 0,2 för 0,18, en korrekt avrundning.
- Mobil och dator med lösning (53 kort): inga breda rader, efter att tre långa formler delats på två rader.
  Genomläst skärmbild: 7.18c.
- Validatorn: inga fynd i området (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `kostnadsberakningar`.

## Kostnadsberäkningar (2026-12-17, kapitel 7)

Byggskript: `tools/bygg-fas5-ma1-kostnadsberakningar-2026-12-17.py`. Alla 51 uppgifter är ändrade. I 7.789 är bara
”Svara i kronor.” borttaget.

- Mallrubrikerna ”Antal gånger pris per styck” (nio facit), ”Totalkostnad: summera alla delkostnader” (sju), ”Moms:
  pris inkl. moms = …” (åtta), ”Rabatt/Påslag/Tillägg: multiplicera med förändringsfaktorn” och ”Procent av ett tal …”
  är ersatta. Rubrikerna säger nu vad som räknas ut, till exempel ”15 % rabatt: man betalar 85 %”. Ungefär en
  tredjedel av facit saknade rubriker.
- 7.470–7.485 delade ledtråden ”Dela upp kostnaden i delar …”, också för moms, rabatt och bruttovinst. Delkorten i
  7.31, 7.84, 7.169, 7.170 och 7.171 hade huvudkortets ledtråd. 7.168 hade hela uträkningen i ledtråden. Alla har nu
  egna ledtrådar.
- Delkortet 7.166 a började mitt i ett tal (”000 kr/år i drift …”). Uppgiften hade dessutom erbjudandena A och B och
  svarsalternativen A–D. Nu heter alternativen panna och bergvärme med modellerna \(P(x)\) och \(B(x)\).
- Trasiga enheter ”k r” (7.162, 7.165, 7.168, 7.171) och ”60 W” i en formel (7.484) är lagade. 7.171 hade b och c
  inuti a:s steg.
- ”Svara i kr.” i uppgiftstexten (7.07, 7.163, 7.165, 7.167, 7.168, 7.789) och avrundningskrav i kgInstruktion (7.07,
  7.162, 7.532, 7.747) är borttagna. Svar som var text (”2320”, ”456”, ”336” …) är nu tal med enheten kr. 7.19
  (950/110 h), 7.162 och 7.532 (5 798,88 kr) lagras exakt.
- Nya tal eller sammanhang där korten liknade varandra:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.165 | golvslipare 5,5 timmar (hade samma svar som 7.31 a) | 4 710 kr |
  | 7.478 | pellets 3,78 kr/kg (var bensin, som 7.747) | 793,80 kr |
  | 7.483 | glasskiosk (var kaffe, som 7.792) | 60 glassar |
  | 7.167 | 14 stolar och frakt (samma mall som 7.163) | 3 820 kr |

  Sammanhang har också lagts till i 7.07 (låssmed), 7.20 (klinker), 7.31 (målare), 7.70 (tennisbollar), 7.71
  (bageri), 7.84 (tvättmaskin), 7.163 (vattenflaskor), 7.164 (badrumsrenovering), 7.168 (tallrikar), 7.169
  (rörmokare), 7.170 (skyddshandskar), 7.171 (plattsättare), 7.470, 7.472, 7.473, 7.477 och 7.485.
- Låsta värden behålls: 7.07 (`felrapporter-2026-10-12-0958`), 7.740–7.751 (`ma1-omgang-d-2026-10-24`) och
  7.789–7.792 (`fellogg-2026-11-04-0757`, `ma1-niva3-omgang-b-2026-10-25`).

Kontroller:
- `kg-fler.cjs` på alla 51 uppgifter (71 kort): inga verkliga fel. KG godtar korrekt avrundade svar som 9 för 8,64
  och 2 041 för 2 041,20, och 6 537 för 6 537,50, som ligger precis på avrundningsgränsen.
- Mobil och dator med lösning (63 kort): tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomläst skärmbild: 7.166a.
- Validatorn: inga fynd i området (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `sakerhetsmarginaler`.

## `sakerhetsmarginaler` (Säkerhetsmarginaler, 43 uppgifter) – 2026-12-17

Byggskript: `tools/bygg-fas5-ma1-sakerhetsmarginaler-2026-12-17.py`. Alla 43 uppgifter är ändrade.

- Delkorten 7.21 b och c började mitt i ett ord (”tvidgas ungefär …”, ”rån 10 °C …”). Inledningen är nu hel i alla
  tre delkort, och facit har rubriker. Delkorten i 7.32 hade mallfacit och mallledtråd (”Metod: Översätt situationen
  …”), och 7.72 hade samma ledtråd och ett abstrakt sammanhang (”Maxvärde 1 600 N”). 7.72 handlar nu om en
  lyftögla, en lastpall och en dunk.
- Mallrubrikerna ”Tillåten last: andel som får användas · maxlast”, ”Säkerhetsfaktor: tillåten last = brottlast /
  säkerhetsfaktor”, ”Det som återstår” och ”Andel: delen / det hela” är ersatta med rubriker som säger vad som räknas
  med just de talen. 7.21, 7.214, 7.216, 7.525, 7.535, 7.773, 7.777 och 7.780 saknade rubriker.
- 7.486–7.499 delade en ledtråd om att använda en del av maxlasten, också där man ska dela med en säkerhetsfaktor
  eller avrunda nedåt. 7.500 och 7.501 delade en ledtråd om avrundning, och 7.536 och 7.772 delade en ledtråd. Alla
  har nu egna ledtrådar.
- ”Svara i kg.”, ”Svara i kg/m².” och ”Svara i kN.” är borttagna ur texten (7.08, 7.488, 7.491, 7.493), liksom
  kgInstruktion ”Svara i hela kilogram.” i 7.32 c, som nu lagras exakt (1 625/9,82 kg). Procentsvar rättas som tal
  med enheten % i stället för formatet `procent`, och toleranserna 0,06 och 0,1 är exakta.
- Tusentalsavgränsare i uppgiftstexterna är nu hårda mellanslag även där texten inte skrevs om (”2 400” bröts över
  två rader i 7.525). `fas5_hjalp.ny_uppgift` gör det för alla kort som byggs om. `fas5_hjalp.enkel` slår inte längre
  in en text som redan är stycken i ett nytt `<p>`. Den buggen gav dubbla stycken i 7.71 och 7.164
  (`kostnadsberakningar`), och de är rättade.
- Nya tal eller sammanhang där korten liknade varandra:

  | Uppgift | Nu | Svar |
  |---|---|---|
  | 7.214 | lastbrygga 1 000 av 1 250 kg (hade samma svar som 7.535) | 20 % |
  | 7.220 | bjälklag 1 120 kg, 20 % kvar (hade samma svar som 7.493) | 1 400 kg |
  | 7.221 | gaffeltruck 2 500 kg, 12 % (nästan samma som 7.217) | 2 200 kg |
  | 7.489 | cykelkärra (tre hyllor i området) | 72 kg |
  | 7.496 | pickup (samma släpvagn som 7.780) | 675 kg |

  Sammanhang har också lagts till i 7.89 (krok i taket), 7.216 (lyftbord), 7.217 (personlyft) och 7.218
  (lyftplattform).
- Låsta värden behålls: 7.08 (`felrapporter-2026-10-12-0958`), 7.488–7.499 (`felrapporter-2026-10-13`) och
  7.770–7.780 (`ma1-omgang-f-2026-10-24`).

Kontroller:
- `kg-fler.cjs` på alla 43 uppgifter (54 kort): inga fel. 7.779 är ett flerval och prövas inte med fritt svar.
- Mobil och dator med lösning (50 kort): tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomlästa skärmbilder: 7.21c, 7.32c, 7.525.
- Validatorn: inga fynd i området (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `yrkesformler`.

## `yrkesformler` (Formler i yrkeslivet, 49 uppgifter) – 2026-12-17

Byggskript: `tools/bygg-fas5-ma1-yrkesformler-2026-12-17.py`. Alla 49 uppgifter är ändrade.

- De flesta facit saknade rubriker. 7.65 och 7.173 hade mallrubriken ”Enhetsbyte: 1 km = 1 000 m, 1 kg = 1 000 g, …”,
  och 7.502–7.507 hade alla ”Sätt in de kända värdena i formeln”. Nu har varje steg en rubrik med formeln eller det
  som räknas (”Ohms lag: U = R · I”, ”Tid = volym / flöde”), och varje facit har en svarsrad.
- Trasiga formler i facit är lagade: ”450 m l u t” (7.54), ”\frac{2 m g}{m} l” (7.77), ”16 m m” (7.59) och ”k r”
  (7.61, 7.87). Mallraden ”Kontrollera ditt resonemang: …” är borttagen ur 7.41, 7.52 och 7.80, och facit i 7.86 står
  nu i ordningen a, c, b, så att längden räknas med den vågräta sträcka som just motiverats.
- Delkorten i 7.73 hade ett stycke inne i ett annat och samma ledtråd i alla tre delarna. Inledningen är nu hel och
  delarna har egna ledtrådar och mellanresultat.
- Svarsform är borttagen ur texten i 7.48, 7.49, 7.55, 7.61 och 7.73 c, och kgInstruktion om avrundning i 7.59, 7.86,
  7.505 och 7.793–7.795. Svaren lagras exakt, till exempel 7.61 = 561π kr och 7.793 = 3 100/230 A.
- Flervalen 7.33 och 7.56 hade samma kommentar på alla fel alternativ. Nu förklarar varje kommentar just det felet.
- Fyra pumpar som tömde ”en behållare” och tre tomma tankar har fått egna sammanhang: badkar (7.22), infusionspump
  (7.39), mixtur (7.51), dropp (7.54, 7.55), regnvattentank (7.60), sondmatning (7.78), utomhusspa (7.85) och tankning
  (7.401).
- Låsta värden behålls: 7.88 (`ma1-samband-matning-2026-11-02`) och 7.793–7.796 (`ma1-niva3-omgang-b-2026-10-25`).

Kontroller:
- `kg-fler.cjs` på alla 49 uppgifter (52 kort): inga verkliga fel. KG godtar 8 för 7,5 ml i 7.37, vilket är korrekt
  avrundat.
- Mobil och dator med lösning (45 kort): två breda formler i 7.33 och 7.63 delades upp, sedan tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
  Genomläst skärmbild: 7.64.
- Validatorn: inga fynd i området (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `yrkesverktyg`.

## `yrkesverktyg` (Verktyg och hjälpmedel i yrkeslivet, 38 uppgifter) – 2026-12-17

Byggskript: `tools/bygg-fas5-ma1-yrkesverktyg-2026-12-17.py`. Alla 38 uppgifter är ändrade. Därmed är hela kapitel 7 klart.

- Delkorten 7.24 c, 7.113 c och 7.115 a började mitt i ett ord, eftersom inledningen och svarsalternativen var
  avklippta. Nu är inledning och alternativ A–D hela, och delarna i 7.24, 7.113 och 7.115 har egna ledtrådar och
  mellanresultat.
- Mallrubrikerna ”Antal gånger pris per styck” (7.198, 7.517), ”Läs av instrumentet och räkna om till den enhet som
  efterfrågas” (7.509, 7.510, 7.512, 7.513) och den långa avrundningsregeln (7.34, 7.508) är ersatta. 7.24, 7.91,
  7.112, 7.113, 7.115, 7.117, 7.118, 7.121, 7.194–7.197, 7.201, 7.519, 7.521, 7.522, 7.530 och 7.542 saknade rubriker.
- 7.519–7.522 delade ledtråden ”Vilket instrument har rätt mätområde …”, också kalkylfrågan 7.522. Den hade dessutom
  två likadana kommentarer och en otydlig jämförelse med en fotbollsplan.
- ”Svara i mm.” (7.517) och ”med två decimaler” (7.518) är borttagna. 7.518 lagras exakt. 7.34 hade toleransen 0,01
  och godtog därför 2,43 och 2,45 som avrundning av 2,438. Nu är svaret exakt 2,44 kg.
- Nya sammanhang där korten liknade varandra: 7.519 frågar nu om en vinkelhake (var samma skjutmåttsfråga som 7.197),
  och maskinerna 7.198–7.201 är en bagerimaskin, en packmaskin, en montör och en CNC-fräs.
- Låsta värden behålls: verktygsflaggorna i 7.112 och 7.113 (`ma1-verktyg-2026-10-15`). Validatorns varning för
  dollartecken gäller cellreferenserna `$H$1` i 7.118 och 7.119. Den fanns före ändringen, och tecknen visas rätt.

Kontroller:
- `kg-fler.cjs` på alla 38 uppgifter (46 kort): inga verkliga fel. KG godtar 25 för 25,04 mm, vilket är korrekt avrundat.
- Mobil och dator med lösning (42 kort): en bred summa i 7.113 a delades upp, sedan tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomlästa
  skärmbilder: 7.119, 7.24c.
- Validatorn: inga nya fynd (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: kapitel 0, `tal_rakneordning`.

## `tal_rakneordning` (2026-12-17)

Byggskript: `tools/bygg-fas5-ma1-tal-rakneordning-2026-12-17.py`. 27 av 108 uppgifter är ändrade. Övriga hade redan
specifika rubriker med uppgiftens tal, egna ledtrådar och svar utan avrundningskrav.

- Resonemangsuppgifterna 0.274, 0.275, 0.277, 0.285, 0.286, 0.288, 0.289, 0.291 och 0.861 hade facit som löpande text.
  Nu är de steglistor med rubriker som säger vad som prövas, till exempel var parentesen ändrar svaret.
- Facit i 0.1323 och 0.1326 räknade addition före en division längre fram i uttrycket. Nu görs all multiplikation
  och division först, sedan addition och subtraktion från vänster.
- Upprepade rubriker (”Subtrahera”, ”Båda parenteserna först”) i 0.1321, 0.1324, 0.1327 och 0.1328 är ersatta med
  rubriker som visar uppgiftens egna tal. Det krävs också av `ma1-kap0-mangdtraning-2026-11-06`.
- 0.711–0.713 var samma uttryck som 0.1318 a–c. Nu är de 6 + 4 · 7 = 34,
  (6 + 4) · 7 = 70 och 30 − 18/6 = 27, och 0.711–0.716 har egna ledtrådar i stället för en gemensam.
- Delkorten i 0.1079–0.1081 har egna ledtrådar.
- ”Eleven” i 0.256, 0.269 och 0.851 är ersatt med namn (Tove, Nadia, Moa), också i alternativ och kommentarer.
- Låsta värden behålls: alternativen i 0.256, 0.264, 0.267 och 0.280, talen i 0.265, 0.266 och 0.282 och
  verktygsflaggorna i 0.285, 0.855 och 0.1064.

Kontroller:
- `kg-fler.cjs` på alla 108 uppgifter (143 kort): 0 fel.
- Mobil och dator med lösning (24 ändrade kort): tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn: inga nya fynd (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `negativa_tal`.

## `negativa_tal` (2026-12-17)

Byggskript: `tools/bygg-fas5-ma1-negativa-tal-2026-12-17.py`. 60 av 120 uppgifter är ändrade. Övriga hade redan rubriker
med uppgiftens tal och egna ledtrådar.

- Resonemangsuppgifterna 0.101, 0.107, 0.110, 0.116, 0.119, 0.122 och 0.590 hade facit utan rubriker. Nu har varje steg
  en rubrik. 0.107 skrev ”Elevens” fast eleven heter Jonna, och 0.62 skrev ”Elevens fel” fast eleven heter Hugo.
- Mallrubriker (”Räkna från vänster”, ”Parentesen först”, ”Räkna”, ”Addera”, ”Subtrahera”, ”Multiplicera”, ”Den andra
  potensen” och liknande) i 0.08, 0.11, 0.20, 0.23, 0.26, 0.35, 0.41, 0.44, 0.53, 0.128, 0.322–0.324, 0.699–0.701,
  0.80, 0.872, 0.875, 0.882, 0.1066 och 0.1082–0.1084 visar nu uppgiftens tal.
- Rader med två eller tre beräkningar efter varandra (`\qquad`) är uppdelade, och de långa raderna i 0.35 a och b är
  brutna för mobilen. I uppgifter med delar byggs huvudfacit nu av delfacit, eftersom de inte längre stämde överens.
- Delade ledtrådar är ersatta med egna: 0.02, 0.699–0.703, 0.1082–0.1084, 0.1121–0.1123 och delkorten i 0.1302–0.1317.
  Där stod ”Räkna först utan tecken …” i nio delkort och ”Att subtrahera ett negativt tal …” i åtta. Huvudledtråden
  listar delarnas ledtrådar.
- ”Svara med (a;b).” i 0.1121–0.1123 står nu i `kgInstruktion`. Facit förklarar varför många svar fungerar. Provvarianterna
  0.1082–0.1084 och 0.1121–0.1123 behåller sina parallella sammanhang.
- 0.407 och 0.408 var nästan samma uppgifter som 0.316 (hiss) och 0.318 (dykare). Nu handlar de om poäng i en
  frågesport och vattennivån vid en brygga (svar i cm). 0.316 har en enklare text.
- Låsta värden behålls: 0.02 (svar och nivåer), 0.62 (texten), 0.1121 (format, villkor och ”många rätta svar”) och
  siffrorna i rubrikerna i 0.1302–0.1387.

Kontroller:
- `kg-fler.cjs` på alla 120 uppgifter (211 kort), med prövade svar för 0.407, 0.408 och 0.1121–0.1123: 0 fel.
- Mobil och dator med lösning (100 ändrade kort): breda rader i 0.35 a och b delades, sedan inga. Genomlästa
  skärmbilder: 0.590, 0.1121, 0.08a.
- Validatorn: inga nya fynd (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `decimaltal_positionssystem`.

## `decimaltal_positionssystem` (2026-12-17)

Byggskript: `tools/bygg-fas5-ma1-decimaltal-positionssystem-2026-12-17.py`. 92 av 100 uppgifter är ändrade. Hjälpfunktionerna
`ers`, `rub`, `lt_delar`, `delf`, `utan_fras` och `sla_ihop` ligger nu i `tools/fas5_hjalp.py`.

- Ett sextiotal facit hade steg utan rubriker eller bara löpande text. Det gällde tallinjerna 0.01–0.43, positionsvärdena,
  jämförelserna och problemlösningen 0.884–0.1054. Nu har varje steg en rubrik med uppgiftens tal. Tallinjefacit räknar
  först ut steglängden (skillnaden delad med antalet mellanrum, kontrollerat mot figurerna) och räknar sedan steg.
- Mallrubrikerna ”Positionssystemet: ental, tiondelar (0,1) …”, ”Jämför siffra för siffra från vänster; fyll på med
  nollor …” och ”Multiplikation med 10, 100, 1 000 flyttar kommat …” är ersatta. Den sista stod också på divisionen i
  0.103 b. 0.895 hade en lista med enhetsbyten som inte hörde till uppgiften, och nu står ”1 m = 10 dm”.
- 0.896 påstod att 3 och 7 före kommat ger tal minst 1,7 från 5. Med 3 blir talet högst 3,750, alltså 1,25 från 5.
- Svarsinstruktionerna ”Svara i decimalform eller bråkform.” (0.49), ”Svara med ett tal.” (0.61) och ”Svara ja eller nej.”
  (0.109) står nu i delkortens `kgInstruktion`. ”Svara med talet i mitten.” i 0.419 upprepade bara frågan och är borttaget.
  0.103 a skrev 3,7 utan {,} i formeln.
- Delade ledtrådar är ersatta med egna (bland annat 0.46, 0.52, 0.73, 0.79, 0.82, 0.91, 0.109, 0.115, 0.693–0.698,
  0.1088–0.1090, 0.1127–0.1129 och delkorten i 0.1343–0.1352). Provvarianterna behåller sina parallella frågor.
- Låsta värden behålls: alternativen i 0.55 och 0.401–0.404, rättSvar och nivå i 0.1047, och rubrikerna med siffror i
  0.1343–0.1352.

Kontroller:
- `kg-fler.cjs` på alla 100 uppgifter (172 kort), med prövade svar för 0.49, 0.61, 0.103, 0.109 och 0.419: 0 fel.
- Mobil och dator med lösning (139 ändrade kort): tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomlästa skärmbilder: 0.25 och 0.49a.
- Validatorn: inga nya fynd (51 och 139).
- Tester som läser Ma1-banken: samma resultat som före ändringen, utom Ma3c-testet `fellogg-2026-11-03-0915` (4.125).

Nästa: `avrundning`.

## `avrundning` (2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-avrundning-2026-12-21.py`. 69 av 71 uppgifter är ändrade. 0.1004 och 0.1378 var redan bra.

- Ett fyrtiotal facit var löpande text utan rubriker. Det gällde 0.176–0.193, 0.592, 0.901–0.914, 0.996–0.1003, 0.1075,
  0.1085–0.1087 och 0.1115–0.1117. Nu har varje steg en rubrik med uppgiftens tal, till exempel ”Hundradelssiffran i
  3,951 är 5, så tiondelen ska öka med 1”. Där en nia rullar över (3,951, 7,95, 0,9984, 2,998 och 19,996) visar facit
  additionen och säger varför nollorna skrivs ut.
- Mallrubriker är ersatta:
  - ”Avrundning: titta på första siffran som tas bort; 5 eller mer avrundar uppåt, annars nedåt” stod i nio uppgifter;
  - ”Hitta närmaste …” och ”Jämför avstånden” stod i 0.722–0.726;
  - ”Hitta de … första värdesiffrorna” och ”Använd nästa siffra för avrundningen” stod i 0.729–0.731;
  - ”Dividera”, ”Räkna talen” och ”Avrunda varje alternativ …” är också ersatta.
- 0.997 (läkemedelsdos) hade ingen avrundning, eftersom 0,125 · 68 = 8,5 exakt. Patienten väger nu 67 kg och dosen avrundas
  till tiondels milligram: 8,375 ≈ 8,4 mg.
- 0.592 har nu fem steg med rubriker. ”Eleven använder …” i bedömningsraden är ändrat till ”Lösningen använder …”.
- Delade ledtrådar är ersatta med egna. Det gäller 0.717–0.721, 0.723–0.730, 0.1085–0.1087, 0.1115–0.1117 och
  delkorten i 0.1377, 0.1379 och 0.1380. Provvarianterna behåller sina parallella frågor.
- Låsta värden behålls:
  - alternativen i 0.727, 0.728 och 0.906;
  - rubrikerna och 60,37 i 0.1004;
  - rubrikerna med siffror i 0.1377–0.1380.
- Alla flervalsuppgifter (0.186, 0.190, 0.192, 0.727, 0.728 och 0.906) hade redan kommentarer till felvalen.

Kontroller:
- `kg-fler.cjs` på alla 71 uppgifter (80 kort) gav 0 fel. Svaren provades för 0.179, 0.910, 0.912, 0.997 och 0.1115.
- Mobil och dator med lösning (72 kort) gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomlästa skärmbilder: 0.997 och 0.1075.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `overslag_grunder`.

## `overslag_grunder` (2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-overslag-grunder-2026-12-21.py`. Alla 65 uppgifter är ändrade.

- Ett fyrtiotal facit saknade rubriker. Det gällde alla flerval, resonemangen 0.202–0.211, 0.928, 0.1060, 0.1074 och
  provvarianterna 0.1091–0.1093. Nu har varje steg en rubrik med uppgiftens tal, till exempel ”Sänk 83 till 80: produkten
  minskar med 3 · 47”. 0.926 och 0.1012 visar nu varför överslaget blir större respektive mindre, inte bara det exakta
  värdet.
- Mallrubriker är ersatta:
  - ”Överslag: avrunda talen så att räkningen går att göra i huvudet” stod i 17 uppgifter;
  - ”Avrunda enligt instruktionen” och ”Räkna med de avrundade talen” stod i 0.732–0.739;
  - ”Avrunda priset och antalet” och ”Beräkna ett överslag” stod i 0.743.
- Raderna med två avrundningar efter `\qquad` är delade. Breda överslagsrader i 0.198, 0.210, 0.918 och 0.1074 är
  brutna för mobilen.
- 0.194 var samma uppgift som 0.732 (49 · 21) och hade ”Svara med produkten av de avrundade talen.” i texten. Nu handlar
  den om en stenlagd gång med 38 rader om 22 plattor, och svaret är 40 · 20 = 800.
- ”Elevens svar” i 0.919 och 0.1008 är nu Wilmas respektive Jespers svar. 0.921 och 0.923 hade röriga facit med två olika
  överslag, och 0.923 kallade 13 000 kr för ”några tiotusentals kronor”.
- Delade ledtrådar är ersatta med egna. Det gäller 0.732, 0.739, 0.740–0.745 och 0.1091–0.1093.
- Låsta värden behålls: alternativen och felkommentarerna i 0.740 och 0.744 och verktygen i 0.928. Alla flerval hade redan
  kommentarer till felvalen.
- Ej ändrat: 0.1060 godtar 1,79 (toleransen är 0,05 och svaret ska ges med en decimal, 1,8). Det bör ses över tillsammans
  med rättningen i fas 6.

Kontroller:
- `kg-fler.cjs` på alla 65 uppgifter gav 0 fel. Svaren provades för 0.194, 0.928 och 0.1060.
- Mobil och dator med lösning (61 kort) gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader. Genomlästa skärmbilder: 0.918 och 0.926.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

## `enhetsbyten` (149 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-enhetsbyten-2026-12-21.py`. 116 av 149 uppgifter är ändrade.

- 51 enkla omvandlingar hade mallrubrikerna ”Använd sambandet mellan enheterna” och ”Omvandla talvärdet”. Nu står
  sambandet i den första rubriken (”1 m = 100 cm”), och den andra säger åt vilket håll talet ändras (”Centimeter är
  mindre, så talet 3,4 blir större”). Samma gäller 0.570, 0.749 och 0.750.
- Mallrubriken ”Enhetsbyte: 1 km = 1 000 m, 1 kg = 1 000 g, 1 h = 60 min …” stod i åtta uppgifter och är ersatt.
- Ett trettiotal facit saknade rubriker, bland annat 0.310, 0.500–0.588 (resonemangen) och provvarianterna 0.1094–0.1096,
  0.1118–0.1120, 0.1124–0.1126, 0.1136–0.1138 och 0.1145–0.1147. I 0.1118–0.1120 avslöjar a-facit inte längre den
  kortaste längden som b frågar efter.
- 0.746 var samma uppgift som 0.1353 a (3,5 km i meter) och 0.748 samma som 0.220 (2,4 h i minuter). De använder nu
  2,6 km och 3,2 h.
- ”Eleven” och ”elevens” i facit heter nu Moa (0.411), Ida (0.576), Emil (0.568), Filip (0.585) och Sara (0.558).
  0.568 skrev ”hans svar”, 0.582 och 0.1124 ”cyklar hon” och 0.586 ”hon”.
- Breda rader med `\qquad` i 0.312, 0.513, 0.559, 0.570, 0.572 och 0.587 är delade för mobilen.
- Delade ledtrådar och mallledtrådarna ”Hur många … motsvarar en enhet av den givna sorten?” är ersatta med egna.
- Låsta värden behålls: alternativen i 0.540, 0.560 och 0.562 med `kgInstruktion`, verktygen i 0.1126 och rubrikerna
  med siffror i mängdträningen 0.1353–0.1362.

Kontroller:
- `kg-fler.cjs` på alla 149 uppgifter (185 kort) gav 0 fel. Svaren provades för 0.746, 0.748 och 0.1146.
- Mobil och dator med lösning (117 kort) gav inga breda rader efter delningarna. Genomlästa skärmbilder: 0.572 och
  0.1119 b.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

## `tiopotenser_prefix` (76 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-tiopotenser-prefix-2026-12-21.py`. 71 av 76 uppgifter är ändrade.

- Sexton omvandlingar från grundpotensform hade samma mallrubrik, ”Från grundpotensform: \(10^n\) flyttar kommat \(n\)
  steg …”, och tretton till saknade rubriker. Nu säger första steget vad uppgiftens tiopotens betyder (”\(6{,}02\cdot10^4\)
  betyder 6,02 · 10 000”) och andra steget åt vilket håll decimaltecknet flyttas.
- Omvandlingarna till grundpotensform (0.232–0.235, 0.413, 0.414, 0.593–0.602 och 0.1109–0.1111) har två steg: hur långt
  decimaltecknet flyttas och vilken exponent det ger. Mallrubriken ”Grundpotensform: \(a\cdot10^n\) med …” är borta.
- Flervalen 0.328, 0.330 och 0.643–0.662 hade bara en svarsrad. Nu har de steg med rubriker. I de felaktiga likheterna
  (0.330, 0.647, 0.653–0.662) står hur många gånger talfaktorn ändras och hur mycket exponenten ändras åt andra hållet.
- 0.326 och 0.1151–0.1153 fick steg med rubriker. ”Svara i minuter och sekunder.” i 0.1151 och 0.1152 är nu en del av
  frågan: ”Hur lång tid, i minuter och sekunder, tar det …?”
- Delade ledtrådar är ersatta med egna. Det gällde 0.593–0.612, 0.653–0.660, 0.752–0.753, 0.1100–0.1102, 0.1109–0.1111,
  0.1151–0.1152 och mängdträningen 0.1386–0.1387. Där säger rubrikerna nu också åt vilket håll decimaltecknet flyttas.
- Låsta värden behålls: decimalformen i 0.236, 0.415, 0.607–0.612, 0.1100 och 0.1384, verktygen i 0.329, texten och
  alternativen i 0.644, 0.648 och 0.649 och svaret i 0.1073. 0.329, 0.1073, 0.1078, 0.1384 och 0.1385 hade redan bra facit.

Kontroller:
- `kg-fler.cjs` på alla 76 uppgifter (86 kort) gav 0 fel.
- Mobil och dator med lösning gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

## `prefix` (96 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-prefix-2026-12-21.py`. 86 av 96 uppgifter är ändrade.

- Tjugoen enkla omvandlingar hade mallrubrikerna ”Använd sambandet mellan enheterna”/”Använd prefixets betydelse” och
  ”Omvandla talvärdet”. Nu står sambandet i första rubriken (”1 kW = 1 000 W”), och den andra säger åt vilket håll talet
  ändras (”Watt är mindre, så talet 3,2 blir större”).
- Felläsningarna av prefix (0.412 och 0.673–0.682) hade bara en svarsrad. Nu skrivs båda värdena med tiopotenser, och
  kvoten visar hur många gånger för stort eller litet värdet blir. ”han” och ”hon” i frågorna är ersatta med namnen
  (Elias, Saga, Ali, Wilma, Adam, Lova och Ellen i 0.688).
- Staplarna med två skikt (0.663–0.672) och kapningen med spill (0.417 och 0.683–0.692) hade samma tre mallrubriker och
  mallmeningar (”Alla tjocklekar i jämförelsen är i millimeter …”, ”Varje färdig del kräver enligt frågan ett snitt …”).
  Nu har rubrikerna uppgiftens tal, och svaret säger vad som räknas (”Som mest 14 lock”, inte ”14 hela dubbla skikt”).
- 0.244, 0.246, 0.249, 0.327, 0.628, 0.633, 0.757, 0.1071, 0.1072 och provvarianterna 0.1097–0.1099 fick steg med
  rubriker. I 0.1097–0.1099 avslöjade huvudledtråden b-svaret (”\(10^{-2}\) s är 10 ms”); nu har delarna egna ledtrådar.
- ”Skriv mängderna i samma enhet” i 0.624–0.632 säger nu vad som skrivs om. Mängdträningen 0.1381–0.1383 säger med vilket
  tal man multiplicerar eller dividerar.
- Mallledtrådarna (”Blir talvärdet större eller mindre när du byter …”, ”Börja med att skriva båda mängderna i samma
  enhet”, ”Räkna först ut vad som går åt per enhet tid …”, ”Hur många tiopotenser skiljer de två prefixen åt …”) är
  ersatta med egna.
- Låsta värden behålls: decimalformen i 0.244 och 0.246, figuren i 0.629, ”16 s” i 0.633, ”4,5 MW” i 0.757, svaren i
  0.1261–0.1265 och formatet i 0.1383. 0.325, 0.332, 0.642, 0.1070, 0.1077 och 0.1261–0.1265 hade redan bra facit.
- Ej ändrat: familjerna med staplar, kapning och omgångar har tio nästan likadana uppgifter var. De har olika sammanhang
  men samma uppbyggnad; fler varianter i stället för fler kopior hör till en senare påfyllnad.

Kontroller:
- `kg-fler.cjs` på alla 96 uppgifter (108 kort) gav 0 fel.
- Mobil och dator med lösning gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

## `brakform` (54 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-brakform-2026-12-21.py`. 40 av 54 uppgifter är ändrade.

- Ett tjugotal facit saknade rubriker. Det gällde bland annat 0.81, 0.84, 0.93, 0.126, 0.129, 0.145–0.148, 0.155, 0.591,
  0.950–0.955, 0.1043, 0.1210 och provvarianterna 0.1133–0.1135. I 0.155 och 0.591 stod formler i egna punkter utan text,
  och 0.129 började med ”Steg 1:”. 0.129 visar nu också varför \(\frac{17}{20}\) valdes och jämför med gemensam nämnare.
- Mallrubrikerna ”Förläng eller förkorta: multiplicera eller dividera täljare och nämnare med samma tal” och ”Skriv
  decimaltalet som tiondelar, hundradelar eller tusendelar och förkorta” är ersatta med vad som görs med uppgiftens tal.
- 0.1134 och 0.1135 hade olikheter med ett rått ”<” som visades trasigt. 0.1135 visar nu varför man förlänger till 48.
- Raderna med `\qquad` i 0.1205 och mängdträningen 0.1373–0.1376 är delade, och rubrikerna säger vilka tal som divideras.
- 0.591: ”Eleven använder” i bedömningsraden heter nu ”Lösningen använder”.
- Låsta värden behålls: alternativen i 0.06, 0.306 och 0.941 och svaren i 0.1200–0.1213.
- Ej ändrat: ”Svara med ett bråk (i enklaste form)” står kvar i några uppgifter på nivå 1, eftersom bråkformen är det som
  tränas. ”Svara i bråkform” i 0.951 och 0.955 står också kvar, eftersom ett decimalsvar inte vore exakt.

Kontroller:
- `kg-fler.cjs` på alla 54 uppgifter (63 kort) gav 0 fel.
- Mobil och dator med lösning gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `brakrakning`.

## `brakrakning` del 1 (135 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-brakrakning-2026-12-21.py`. 80 av 135 uppgifter är ändrade. Mängdträningsserierna
0.1266–0.1289 och 0.1330–0.1342 görs i del 2.

- Ett trettiotal facit saknade steg eller rubriker, bland annat flervalen 0.36, 0.51, 0.60, 0.63, 0.66, 0.87 och 0.96,
  deluppgifterna 0.90, 0.99, 0.102, 0.105 och 0.108, problemlösningen 0.111–0.117, 0.135–0.154, 0.930–0.954 och 0.1076
  samt provvarianterna 0.1103–0.1105 och 0.1148–0.1150. Flera facit började med ”Steg 1:” eller hade formler i egna punkter.
- Mallrubriken ”Skriv bråken med gemensam nämnare och räkna med täljarna” (elva uppgifter) och ”Förläng eller förkorta:
  multiplicera …” (fyra) säger nu vilken nämnare som väljs och varför (”36 är den minsta nämnare som 12, 18 och 9 går upp i”).
- Facit med fel svarsform: 0.949, 0.952 och 0.954 hade ”Svar: 0,25” och ”Svar: 0,9” fast frågan vill ha bråk och
  `rättSvar` är 1/4 och 9/10. Svarsraderna visar nu bråken.
- 0.1251 jämförde bråken med `\qquad` under en rubrik om addition. Facit jämför nu fyrtiondelar.
- Delade ledtrådar mellan huvuduppgift och delkort (0.90, 0.99, 0.102, 0.105, 0.108) och mellan provvarianterna
  0.1103–0.1105 och 0.1148–0.1150 är utbytta mot egna ledtrådar.
- Text: ”Eleven har räknat” i 0.152 heter nu ”Erik har räknat”, och mellanslagen före skiljetecken i 0.137 och 0.952 är borttagna.
- Låsta värden behålls: alternativen i 0.36, 0.51, 0.87, 0.301 och 0.309 och svaren i 0.1242–0.1252.
- Ej ändrat: ”Svara i enklaste bråkform” och ”Svara med ett förkortat bråk” i 0.1103–0.1105 och 0.1148–0.1150 står kvar,
  eftersom förkortningen är en del av det som prövas. ”Svara utan att skriva bråken i decimalform” i 0.309 är ett
  metodkrav och står också kvar.

Kontroller:
- `kg-fler.cjs` på alla 80 ändrade uppgifter (101 kort) gav 0 fel.
- Mobil och dator med lösning gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `brakrakning` del 2 (mängdträningen).

## `brakrakning` del 2: mängdträningen (2026-12-21)

Samma byggskript. 32 uppgifter är ändrade: talrutinen 0.1266–0.1289 (24 uppgifter med tre delar var) och 0.1330–0.1342.
Med del 1 är 112 av 135 uppgifter i området ändrade.

- Talrutinen byggdes av `tools/ma1-talrutin-2026-11-05.py` med samma rubriker och samma fyra ledtrådar i alla 72 delar.
  Mallrubrikerna ”Skriv bråken med gemensam nämnare” (50), ”Förkorta täljare och nämnare” (64) och ”Skriv heltalet som
  ett bråk” (22) visar nu delens tal: ”Förläng \(\frac12\) med 5 till tiondelar”, ”Skriv heltalet 2 som tredjedelar”,
  ”Förkorta med 6”. Rubrikerna med räkneregeln (”Addera täljarna: …”, ”Multiplicera: …”, ”Division: …”) står kvar,
  eftersom regeln ska stå i rubriken och testet för talrutinen kräver det.
- Varje del har en egen ledtråd som utgår från delens tal, och huvudledtråden visar delarnas ledtrådar i stället för
  bara del a:s.
- 0.1330–0.1342 hade redan rubriker med uppgiftens tal. Ledtrådar som var gemensamma för flera delar (”Nämnarna är redan
  lika. Vad händer med täljarna?”, ”Multiplicera täljarna för sig och nämnarna för sig …”) är utbytta mot egna.
- Ej ändrat: att samma regelrubrik står i alla tre delar av en serie. Det är en följd av mängdträningen, där varje del
  tränar samma räknesätt med nya tal.

Kontroller:
- `kg-fler.cjs` på de 32 uppgifterna (126 kort) gav 0 fel.
- Mobil och dator med lösning (95 kort) gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `andelar`.

## `andelar` (78 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-andelar-2026-12-21.py`. 59 av 78 uppgifter är ändrade.

- Ett fyrtiotal facit saknade rubriker eller steg: 0.759–0.785, 0.806–0.817, 0.960–0.967, 0.1020–0.1023 och
  provvarianterna 0.1106–0.1108. Facit visar nu det hela, andelen och omvandlingen till procent i egna steg, och
  problemlösningen (0.815–0.817, 0.1021) visar ekvationen, hur den löses och en kontroll.
- 0.762 och 0.964 jämförde andelar på en rad med `\qquad`. 0.776 och 0.1015 hade mallrubriken ”Förläng eller förkorta: …”
  och säger nu ”Förläng med 5 så att nämnaren blir 100”.
- Mängdträningen 0.1290–0.1301 (byggd av `tools/ma1-talrutin-2026-11-05.py`) hade samma ledtråd i alla delar av samma
  slag. Varje del har nu en ledtråd med delens tal, och kontrollsteget heter till exempel ”Kontroll: 12 % av 450 ska vara 54”.
  Rubrikerna med formeln står kvar.
- Delade ledtrådar mellan provvarianter (0.1106–0.1108, 0.1112–0.1114), mellan 0.956 och 0.1015, mellan 0.961 och 0.1363c
  och i 0.1368–0.1372 är utbytta mot egna.
- Svarsinstruktionerna ”Svara A, B eller lika” (0.762), ”Svara Nora eller Sam” (0.808) och ”Svara ja eller nej” (0.814)
  står nu i `kgInstruktion`. ”arbetar han” i 0.812 heter ”arbetar restaurangägaren”.
- Låsta värden behålls: alternativen i 0.782.

Kontroller:
- `kg-fler.cjs` på de 59 ändrade uppgifterna (106 kort) gav 0 fel.
- Mobil och dator med lösning gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `forhallanden`.

## `forhallanden` (63 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-forhallanden-2026-12-21.py`. 46 av 63 uppgifter är ändrade.

- Ett fyrtiotal facit saknade rubriker: 0.765–0.795, 0.819–0.829, 0.970–0.979, 0.1026–0.1032, 0.1225–0.1230 och
  provvarianterna 0.1142–0.1144, som saknade steg helt. Rubrikerna säger hur många delar förhållandet har, hur stor en
  del är och hur många delar som söks (”Förhållandet 2:3:7 har 12 delar”, ”B får 3 delar”). Problemlösningen med en
  förhållandedel \(k\) (0.795, 0.827–0.829, 0.979) har egna steg för ekvationen och en kontroll.
- Rader med `\qquad` i 0.768, 0.1221 och 0.1224 är delade, så att de får plats på mobilen.
- Delade ledtrådar mellan 0.766 och 0.822, 0.971 och 0.1026, 0.1029 och 0.1229 och mellan provvarianterna 0.1142–0.1144
  är utbytta mot egna.
- Låsta värden behålls: 0.825 visar fortfarande bråket \(\tfrac{15}{31}\), och svaren i 0.1220–0.1230 är oförändrade.
- Ej ändrat: 0.795 och 0.827 är nästan samma uppgift (flickor : pojkar = 5:4, 6 flickor lämnar). Facit skiljer sig nu
  åt, men uppgifterna är inte omgjorda eller borttagna. Användaren får avgöra om den ena ska bytas ut.

Kontroller:
- `kg-fler.cjs` på de 46 ändrade uppgifterna gav 0 fel (46 kort).
- Mobil och dator med lösning gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `proportionalitet_grunder`.

## `proportionalitet_grunder` (92 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-proportionalitet-grunder-2026-12-21.py`. 67 av 92 uppgifter är ändrade.

- Ett femtiotal facit saknade rubriker: 0.771–0.805, 0.830–0.841, 0.985–0.994, 0.1036–0.1041, 0.1238 och 0.1253–0.1259.
  Rubrikerna säger vad som räknas ut med uppgiftens storheter, till exempel ”Kilopris i butik A”, ”Proportionalitets-
  konstanten ur punkten \((4,12)\)” eller ”1 cm på kartan är 25 000 cm i verkligheten”.
- Provvarianterna 0.1130–0.1132 (löneökning), 0.1139–0.1141 (literpris) och 0.1154–0.1156 (kranar som fyller) saknade
  steg och delade ledtråd. De har nu steg och egna ledtrådar. Raden ”Avrunda först i slutsvaret” och det oavrundade
  värdet i 0.1139 är borta; facit svarar 64,79 kr/l. 8.18 (avgift som delas på tre) fick också steg.
- Mallrubrikerna ”Räkna först ut värdet för en enhet” (9 gånger), ”Multiplicera med antalet” (5) och den långa
  enhetsbytesrubriken (4) är utbytta i 0.770, 0.796, 0.835, 0.981, 0.982, 0.989, 0.1035, 0.1037, 0.1231, 0.1232, 0.1236,
  0.1240 och 0.1241.
- Rader med `\qquad` i 0.835, 0.1253 och 0.1260 är delade.
- Låsta värden behålls: texten i 0.987–0.992 (felrapport 2026-10-11, med avrundningen i `kgInstruktion`) och svaren i
  0.1231–0.1241.

Kontroller:
- `kg-fler.cjs` på de 67 ändrade uppgifterna gav 0 fel (67 kort).
- Mobil och dator med lösning gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Kapitel 0 är därmed klart. Nästa: kapitel 1, först `algebraiska_uttryck`.

## `algebraiska_uttryck` (66 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-algebraiska-uttryck-2026-12-21.py`. 34 av 66 uppgifter är ändrade.

- Sjutton facit hade bara mallrubriken ”Ersätt variabeln med talet och räkna” och hela beräkningen på en rad (1.01, 1.68,
  1.140, 1.248–1.252, 1.461, 1.904, 1.906, 1.1032–1.1034, 1.1540, 1.1541 och 1.1550). De har nu steg som visar
  insättningen med parentes runt negativa tal, potens och multiplikation först och sist summan eller kvoten. Rubrikerna
  säger vad som händer, till exempel ”Kvadraten gäller bara \(x\), inte 2” eller ”Räkna ut täljaren först”.
- Facit utan rubriker (1.145, 1.253, 1.257, 1.401, 1.1108, 1.1109, 1.1110, 1.1120 och 1.1121) och utan steg (1.188 och
  1.199) har nu steglistor. Tändsticksuppgiften 1.1110 och 1.1120 (bryt ut \(ab\)) har en kontroll som eget steg.
- 1.1841 hade bara \(3-2=1\) som rubrik. Rubriken säger nu vad som görs.
- Rader med `\qquad` i 1.907 och 1.1845 är delade.
- Delade ledtrådar i 1.1032–1.1034 och mellan delkorten 1.1661b och 1.1662a, 1.1661c och 1.1662b samt 1.1664b och
  1.1664c är utbytta mot egna.
- Svaren är oförändrade, och de låsta svaren i 1.1540–1.1550 (omgång F) står kvar.
- Ej ändrat: 1.461 (\(2x^2-5x\), \(x=-3\)) och 1.1879 (\(2a^2-5a\), \(a=-3\)) är samma uppgift med olika bokstav.
  Facit skiljer sig nu åt, men uppgifterna är inte omgjorda. Användaren får avgöra om den ena ska bytas ut.

Kontroller:
- `kg-fler.cjs` på de 34 ändrade uppgifterna gav 0 fel (43 kort).
- Mobil och dator med lösning gav tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `multiplicera_uttryck`.

## `multiplicera_uttryck` (108 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-multiplicera-uttryck-2026-12-21.py`. 72 av 108 uppgifter är ändrade.

- Ett fyrtiotal facit saknade rubriker eller steg: 1.02, 1.16, 1.18–1.23, 1.79–1.86, 1.147–1.151, 1.154–1.156, 1.196,
  1.203, 1.418, 1.451, 1.458, 1.460, 1.963 och 1.966. De har nu steglistor som multiplicerar in, samlar termer och
  jämför koefficienter med två villkor (”x-termerna måste vara lika: \(2k-3=7\)”), och de flesta har en kontroll.
  Raden ”Kontrollera ditt resonemang: …” i 1.155 och 1.460 är borta.
- 1.1038–1.1043 hade samma två allmänna meningar som facit, och meningen om minustecken framför en parentes stod även där
  det inte fanns något. De har nu facit med uttryckets egna produkter och egna ledtrådar.
- Mallrubrikerna ”Multiplicera in faktorn i varje term i parentesen” (19 gånger), ”Multiplicera varje term i den första
  parentesen med varje term i den andra” (8), ”Samla variabeltermerna för sig och konstanterna för sig” (9) och ”Skriv
  kvadraten som en produkt” (3) är utbytta mot rubriker med uppgiftens egna termer, till exempel ”Multiplicera \(-4\)
  med båda termerna: \((-4)\cdot(-2a)=8a\)” eller ”Samla x-termerna: \(-5x+3x=-2x\)”.
- Delade ledtrådar i 1.02 och 1.17, 1.20 och 1.20b, delkorten i 1.1653–1.1660, 1.1748 och 1.1788b samt 1.1795 och 1.1796
  är utbytta mot egna.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` på de 72 ändrade uppgifterna gav 0 fel (108 kort).
- Mobil och dator med lösning: tre för breda rader i 1.02b, 1.02c och 1.17c är delade. Därefter tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `faktorisering`.

## `faktorisering` (95 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-faktorisering-2026-12-21.py`. 88 av 95 uppgifter är ändrade.

- 24 facit saknade rubriker eller steg: 1.26–1.28, 1.88, 1.89, 1.91–1.93, 1.95, 1.96, 1.157–1.159, 1.163, 1.166, 1.258,
  1.261, 1.265, 1.267, 1.405, 1.435–1.437 och 1.910. De har nu steglistor. Delbarhetsbevisen (1.93, 1.95, 1.163 och
  1.166) har ett steg för varje faktor eller villkor. Raden ”Kontrollera ditt resonemang: …” är borta.
- De byggda utbrytningsfacit (största gemensamma faktor, dividera varje term, skriv som produkt, kontroll) behåller sina
  steg. Två saker är ändrade deterministiskt i hela området: raden med båda talens faktorer, till exempel
  \(6=6\cdot1\qquad18=6\cdot3\), är nu två rader, och kontrollrubriken är kortad till ”Kontroll: multiplicera in …”.
  Meningen om att inget mer går att bryta ut står som eget stycke efter kontrollraden.
- Delade ledtrådar i 1.1044–1.1049 (sex uppgifter med samma ledtråd), 1.1688–1.1704 och 1.1813 och 1.1859 är utbytta mot
  egna.
- Ledtrådarna i 1.1685–1.1704 innehåller ”delbara med” eller ”bokstav”, som `ma1-faktorisering-2026-11-06.test.js`
  kräver.
- Svaren är oförändrade. 1.261 behåller sina två svarsfält.

Kontroller:
- `kg-fler.cjs` på de 88 ändrade uppgifterna gav 0 fel (128 kort).
- Mobil och dator med lösning: en för bred rad i 1.91 är delad. Därefter tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `formler`.

## `formler` (92 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-formler-2026-12-21.py`. 44 av 92 uppgifter är ändrade.

- 29 facit saknade rubriker eller steg: 1.04, 1.32–1.35, 1.39, 1.97–1.99, 1.101, 1.104, 1.168–1.171, 1.173, 1.174,
  1.193, 1.194, 1.208, 1.209, 1.215, 1.220, 1.438, 1.442, 1.444, 1.446, 1.1054 och 1.1055. De har nu steglistor där
  formeln står i en rubrik, till exempel ”Ohms lag: \(U=IR\). Dela båda leden med \(I\)”, följd av insättning och svarsrad.
- 1.1050–1.1053 hade mallrubriken ”Sätt in de kända värdena i formeln”. Rubriken säger nu vilken formel som används, och
  uppgifterna har egna ledtrådar.
- Huvudledtrådarna i 1.103 och 1.1668–1.1674 är byggda av delkortens ledtrådar (”a) …”), och delkorten i 1.1668–1.1671 och
  1.1674 har egna ledtrådar.
- Rader med `\qquad` i 1.36, 1.105, 1.175 och 1.1827 är delade i separata rader.
- 1.446: ”Beräkna \(F\) med en decimal.” är nu ”Beräkna \(F\).”, och precisionen står i `kgInstruktion`.
- 1.1827: ”han” är ersatt med ”teknikern” i uppgiften, delkortet och facit.
- 1.1051 och 1.1672 är samma uppgift. De är inte ändrade, så användaren kan avgöra vilken som ska vara kvar.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` på de 44 ändrade uppgifterna gav 0 fel (61 kort).
- Mobil och dator med lösning: tre för breda rader i 1.101, 1.103a och 1.103b är delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `ekv_problemlosning`.

## `ekv_problemlosning` (139 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-ekv-problemlosning-2026-12-21.py`. 117 av 139 uppgifter är ändrade.

- 80 facit var punktlistor utan rubriker: 1.45, 1.47, 1.49, 1.108, 1.110, 1.114, 1.183, 1.197, 1.202, 1.273,
  1.275–1.277, 1.465–1.467, 1.469–1.474, 1.479, 1.949, 1.970–1.974, 1.976, 1.977, 1.979–1.981, 1.983–1.995,
  1.998–1.1015, 1.1017–1.1030 och 8.04. De har nu steglistor: vad variabeln står för, ekvationen som texten ger,
  vad som görs i båda leden (”Dra bort startavgiften”, ”Dela med kilometerpriset”) och en kontroll i situationen.
  Där frågan gäller något annat än variabeln (arean i 1.984, Cem i 1.989, pennorna i 1.993) har det ett eget steg.
- Mallrubrikerna ”Kalla det okända talet x och ställ upp en ekvation” och ”Gör samma sak i båda leden” i 1.224,
  1.464, 1.948, 1.975, 1.978 och 1.1366–1.1384 är utbytta, liksom ”Förenkla och lös”, ”Lägg ihop”, ”Längden”,
  ”Karin” och liknande i 1.1773–1.1891. Ensamma ”Kontroll”-rubriker säger nu vad som kontrolleras.
- Rader med `\qquad` i 1.468, 1.477, 1.478, 1.1773, 1.1774 och 1.1783 är delade.
- Könsneutral text: ”han” och ”hon” är utbytta mot namnet eller rollen i 1.949, 1.971, 1.973, 1.978, 1.983, 1.990,
  1.993, 1.1026, 1.1366, 1.1374, 1.1376, 1.1379, 1.1380, 1.1384, 1.1683, 1.1775, 1.1777 och 1.1891. I 1.1775 och
  1.1777 gäller det också delkortens svarsalternativ och `rättSvar`, som ändrats likadant.
- 1.1380: felsvarens kommentarer förklarar nu felet (”Talet 18 ger 18 + 36 = 54, inte 36 …”) i stället för att bara
  räkna.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` på de 117 ändrade uppgifterna gav 0 fel (123 kort).
- Mobil och dator med lösning: sju för breda kontrollrader (1.108, 1.197, 1.985, 1.998, 1.1010, 1.1014 och 1.1874) är
  delade. Därefter inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- `ma1-ekvationsproblem-2026-11-06.test.js` låste ”stannar hon” i 1.1683 och kräver nu ”stannar Nora”. Övriga tester
  som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `intervall`.

## `intervall` (55 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-intervall-2026-12-21.py`. 45 av 55 uppgifter är ändrade.

- **Trasiga formler.** Facit i 1.06, 1.53, 1.54, 1.126, 1.226 och 1.1069 hade rått `<` framför en bokstav, till exempel
  `\[1<x\le7\]`. Webbläsaren läste `<x…` som början på en tagg, så formeln och svaret försvann. Facit med rått `<`
  eller `>` i formler (även 1.51, 1.122, 1.124, 1.231, 1.933, 1.935, 1.936, 1.938 och 1.1068) är omskrivna med `\lt`
  och `\gt`. Den gemensamma regelrubriken ”Olikhetstecken: < och > utesluter gränsen …” är ersatt med en rubrik för varje
  gräns, till exempel ”Högst 7: gränsen 7 ingår”, och ett steg som skriver båda gränserna i en olikhet.
  Samma fel finns utanför området i Ma1 1.278 och 1.280 (`linjara_olikheter`, nästa område) och 2.81
  (`definitionsmangd_vardemangd`), och i Fy1 3.153.
- 29 facit var punktlistor utan rubriker: 1.50, 1.52, 1.55–1.57, 1.117–1.119, 1.121, 1.123, 1.125, 1.227–1.230,
  1.232–1.235, 1.447–1.450, 1.934, 1.939 och 1.1064–1.1067. De har nu steglistor. Resonemangsuppgifterna (1.56, 1.119,
  1.447, 1.448 och 1.450) har ett steg för varje fall och ett steg som visar att villkoren räcker. Raderna
  ”Kontrollera att du …” är borta.
- Delade ledtrådar i 1.1064–1.1066 och 1.1067–1.1069 är utbytta mot egna.
- ”Har han rätt?” i 1.123 blir ”Har Hampus rätt?”, och ”eleven” i facit och ledtråd i 1.227 och 1.229 blir Lisa och
  Viggo.
- 1.1555: raden med båda intervallen och `\qquad` är delad, och rubriken ”Skriv intervallen” säger vad som läses av.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` på de 45 ändrade uppgifterna gav 0 fel (45 kort).
- Mobil och dator med lösning: inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `linjara_olikheter`.

## `linjara_olikheter` (69 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-linjara-olikheter-2026-12-21.py`. 55 av 69 uppgifter är ändrade.

- **Rått `<` och `>` i formler** i 1.63, 1.65, 1.236, 1.241, 1.243, 1.278–1.280, 1.950, 1.1070, 1.1073 och 1.1075 (bland
  annat felet som noterades i `intervall`). Alla olikheter i områdets facit skrivs nu med `\lt` och `\gt`.
- 25 facit var punktlistor utan rubriker (1.58–1.62, 1.64, 1.66, 1.127–1.130, 1.132, 1.134–1.136, 1.192, 1.211, 1.212,
  1.221, 1.247, 1.282–1.284, 1.286 och 1.287). De har nu steglistor där rubriken säger vad som händer med
  olikhetstecknet, till exempel ”Dela med det positiva talet 5: tecknet står kvar” eller ”Dela med −6: tecknet vänds”.
  Mallrubrikerna i övriga facit (”Samla variabeltermerna för sig …”, ”Olikheter löses som ekvationer …”) är ersatta.
- I textuppgifterna (biljetter, timmar, poäng) har facit ett steg som väljer ett helt antal och prövar gränsen.
- Egna ledtrådar i 1.66 och 1.1070–1.1075 i stället för delade eller sådana som talade om ”elevens svar”.
- Pronomen ersatta med namn: ”kan hon få” (1.60, Mira), ”Han testar … hans svar” (1.245, Oliver, ”Bedöm både svaret och
  motiveringen.”), ”skriver hon … hennes lösning” (1.247, Tindra), ”hennes prövning” (1.956, Rut) och ”Har han rätt”
  (1.958, Arvid).
- 1.214: raden med `\quad\Rightarrow\quad` är delad och en mening som upprepade rubriken är borta.
- 1.951 och 1.958: rader med `\qquad` är delade.
- Orörda: 1.238, 1.242, 1.246, 1.281, 1.952–1.955, 1.959 och 1.1557–1.1561, som redan hade specifika rubriker.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` på de 55 ändrade uppgifterna gav 0 fel (55 kort).
- Mobil och dator med lösning: inga breda rader efter delningen i 1.214.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `forenkla_uttryck`.

## `forenkla_uttryck` (129 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-forenkla-uttryck-2026-12-21.py`. 103 av 129 uppgifter är ändrade.

- 65 facit var punktlistor utan rubriker eller hade bara en fetstilt rad (8.03). De har nu steglistor där rubriken
  säger vad som händer, till exempel ”Minustecknet byter tecken på både 4 och −x”, ”Rabatten gäller bara
  smörgåsarna: var och en kostar x − 10 kr” eller ”Välj x = 1: den andra parentesen blir noll”. Breda rader är
  delade, och rader som ”Kontrollera ditt resonemang …” är borta.
- Mallrubrikerna ”Samla variabeltermerna för sig och konstanterna för sig” och ”Multiplicera in faktorn i varje term i
  parentesen” (29 rubriker) är ersatta med rubriker som säger vilka termer som samlas eller vilket tal som multipliceras in,
  till exempel ”Multiplicera 6 med både a och 2; minustecknet står kvar”. ”Sätt ihop resultaten” i 1.1718 f är ersatt.
- Egna ledtrådar i 1.14 b, 1.1035–1.1037, 1.1645–1.1650 och 1.1652 c i stället för delade. Huvudledtrådarna i 1.09,
  1.76, 1.144, 1.146 och 1.1156 är byggda av delarnas ledtrådar.
- Pronomen ersatta med namn: ”hans lön” (1.198, Elias), ”Hon testar … Har hon rätt?” och ”elevens argument” (1.201,
  Elvira), ”har han gjort” (1.223, Max) och ”hennes fel” och alternativet ”Hon skulle …” (1.1151, Moa). I
  bedömningsraden i 1.141 och 1.201 står nu ”Lösningen använder” i stället för ”Eleven använder”.
- 1.210 och 1.403: rader med `\qquad` är delade.
- Orörda: 1.70, 1.137, 1.138, 1.191, 1.256, 1.430, 1.432, 1.908, 1.909, 1.1651, 1.1712–1.1719 och 1.1740–1.1880,
  som redan hade specifika rubriker.
- Svaren är oförändrade.
- Att fråga läraren om: 1.1143 och 1.1649 c är samma uttryck (\(10-(4-x)\)), 1.900 och 1.1645 a likaså (\(3x+5x\)),
  och 1.1745, 1.1850 och 1.1880 är tre nästan likadana drilluppgifter. De är inte ändrade.

Kontroller:
- `kg-fler.cjs` på de 103 ändrade uppgifterna gav 0 fel (142 kort).
- Mobil och dator med lösning: inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `ekv_brak`.

## `ekv_brak` (131 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-ekv-brak-2026-12-21.py`. 46 av 131 uppgifter är ändrade.

- 19 facit var punktlistor utan rubriker: 1.40, 1.109, 1.112, 1.189, 1.269, 1.272, 1.1092, 1.1094, 1.1095, 1.1097,
  1.1100, 1.1111–1.1113, 1.1122, 1.1123, 1.1129, 1.1133 och 1.1362. De har nu steglistor där rubriken säger vilket tal
  som tar bort nämnarna och varför, till exempel ”12 är delbart med 3, 4 och 2: multiplicera alla termer med 12” eller
  ”Multiplicera alla termer med 6; täljarna behåller sina parenteser”. Kontrollen står i ett eget steg med båda leden.
  I 1.1122 räknas dubbelbråket med 180-delar steg för steg.
- Mallrubrikerna ”Multiplicera båda leden med nämnaren”, ”Gör samma sak i båda leden”, ”Ersätt variabeln med talet och
  räkna”, regeln om att förlänga och förkorta, och rubrikerna i 1.271, 1.1093 och 1.1363 är ersatta med rubriker för
  just ekvationen, till exempel ”Två tal med medelvärdet 8 har summan 16” (1.1350).
- Egna ledtrådar i 1.1348–1.1351, 1.1360 och 1.1587 i stället för delade (”Multiplicera båda leden med 3.”).
- Pronomen ersatta med namn: ”får hon” (1.1354, Malin), ”har hon gjort” och alternativen ”Hon har …”/”Hon skulle …”
  (1.1362, Lova) och ”Han tittar … Hur ska han göra då?” (1.1765, Måns). Kommentaren till det felaktiga alternativet
  5x + 5 = 20 i 1.1354 förklarar nu felet.
- Rader med `\qquad` i 1.1128, 1.1571, 1.1592, 1.1599, 1.1600 och 1.1603 är delade, och i 1.40 är raderna som klipptes på
  mobil delade.
- Orörda: de flesta facit från 1.1567 och framåt, som redan hade specifika rubriker.
- Svaren är oförändrade. 1.1764 b (\(-3x=-4x+2\)) har inga bråk och passar egentligen inte i området; den är inte
  flyttad.

Kontroller:
- `kg-fler.cjs` på de 46 ändrade uppgifterna gav 0 fel (46 kort).
- Mobil och dator med lösning: inga breda rader. Verktyget missade de klippta raderna i 1.40, så skärmbilderna lästes
  igenom.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `linjara_ekvationer`.

## `linjara_ekvationer` (73 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-linjara-ekvationer-2026-12-21.py`. 54 av 73 uppgifter är ändrade.

- 16 facit var punktlistor utan rubriker eller bara en svarsrad: flervalen 1.44, 1.48, 1.107, 1.200, 1.274 och 1.946,
  och 1.115, 1.178, 1.1056–1.1058, 1.1061, 1.1062, 1.1117, 1.1118, 1.1125 och 1.1528. De har nu steglistor.
  Flervalen förklarar varför det rätta alternativet stämmer, till exempel genom att pröva x = 5 i varje ekvation (1.48).
  1.1118 har ett steg för fallet a ≠ 5, ett för a = 5 och ett grafiskt.
- Mallrubriken ”Gör samma sak i båda leden” (20 facit) är ersatt med vad som görs, till exempel ”Subtrahera 16 från
  båda leden” eller ”Gå baklänges: subtrahera 5 och dela med 3”. ”Kalla det okända talet x och ställ upp en ekvation”
  säger nu vad x är (”Kalla Livs ålder x, så är mamma 3x år”). Rader med `\quad\Rightarrow\quad` och `\qquad` är delade.
- Egna ledtrådar i 1.1056–1.1062, i delkorten i 1.1623, 1.1624 och 1.1626–1.1630, i 1.1625 och 1.1629, och i
  1.1724–1.1737 i stället för delade (”Gör samma sak i båda leden tills x står ensamt.”).
- Pronomen ersatta med namn: ”han spelar” i ledtråden till 1.107 (Samir), alternativen ”Eleven har …” i 1.200
  (Daniel), ”Hon multiplicerar … får hon” i 1.1524 (Lina), ”har hon varit medlem” i 1.1525 (Emma), ”Elevens lösning” i
  figuren i 1.1528 (Elias) och ”är han dubbelt så gammal som hon” i 1.1563 (pappan, dottern).
- Orörda: uppgifter som redan hade specifika rubriker, bland annat 1.1562–1.1566, 1.1720–1.1723 och 1.1860–1.1868
  (utom radbrytningen i 1.1868).
- Svaren är oförändrade. `ma1-omgang-d-2026-10-24.test.js` fallerade redan före ändringen (1.1520 och 1.1739 har samma
  facit) och fallerar på samma sätt efteråt.

Kontroller:
- `kg-fler.cjs` på de 54 ändrade uppgifterna gav 0 fel (72 kort).
- Mobil och dator med lösning: inga breda rader.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `ekv_parenteser`.

## `ekv_parenteser` (83 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-ekv-parenteser-2026-12-21.py`. 70 av 83 uppgifter ändrade (Claude Code).

- 37 facit saknade steglista med rubriker. Det gällde punktlistor utan rubriker (1.43, 1.111, 1.177, 1.180, 1.185,
  1.1060, 1.1087, 1.1091, 1.1114–1.1116, 1.1124, 1.1329 och 1.1345) och löpande text med ett `gathered`-block
  (1.1191–1.1198 och 1.1386–1.1400). Nu har de steglistor med ett led per rad och en kontroll där den hjälper.
  Rubrikerna säger vad som händer, till exempel ”Börja med den inre parentesen”, ”Minustecknet gäller hela den andra
  produkten” och ”Talen framför x måste vara lika” (1.1398). 1.1400 visar hur talet k i högerledet styr lösningen.
  1.1396 behåller den snabbare lösningen med remsans bredd som sista steg.
- Fem mallrubriker (”Multiplicera in faktorn i varje term i parentesen”, ”Gör samma sak i båda leden”, ”Samla
  variabeltermerna för sig och konstanterna för sig”, ”Dela båda leden med talet framför parentesen” och ”Ett
  minustecken framför en parentes byter tecken på alla termer i den”) i 1.1084–1.1090 och 1.1324–1.1344 säger nu
  vilket tal det gäller, till exempel ”Multiplicera in \(-2\): \(-2\cdot(-3)=+6\)” eller ”Dela båda leden med 4: en
  person betalar 95 kr”. Rader med `\quad\Rightarrow\quad` och `\qquad` är delade.
- Egna ledtrådar ersätter delade i 1.1060, 1.1342, 1.1344, 1.1640, 1.1643 och i delkorten i 1.1638, 1.1639 b, 1.1641,
  1.1642 och 1.1644. Huvudledtrådarna byggs av delarnas ledtrådar.
- Orörda: 1.116 (lärarens förebild) och uppgifter som redan hade specifika rubriker (1.1638–1.1644 utom
  ledtrådarna, 1.1752–1.1762 och 1.1878). Det fanns inga pronomen i området.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` på de 70 ändrade uppgifterna gav 0 fel (84 kort).
- Mobil och dator med lösning: först åtta breda rader (bland annat 1.1392–1.1396), som delades vid likhetstecknet.
  Därefter fanns inga breda rader. 1.1395 och 1.1400 är granskade i mobilbild, och 1.1400 fick ett saknat mellanled.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `ekv_flera_variabeltermer`.

## `ekv_flera_variabeltermer` (60 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-ekv-flera-variabeltermer-2026-12-21.py`. 53 av 60 uppgifter ändrade (Claude Code).

- 20 facit var punktlistor utan rubriker eller löpande text: 1.181, 1.182, 1.204, 1.218, 1.219, 1.476, 1.997, 1.1016,
  1.1031, 1.1059, 1.1063, 1.1082, 1.1083, 1.1301, 1.1303, 1.1306–1.1308, 1.1311 och 1.1317. Nu har de steglistor.
  I resonemangsuppgifterna om parametrar (1.182, 1.204, 1.219, 1.476) står varje fall i ett eget steg, till exempel
  ”Om \(a=4\): ingen lösning”. Raden ”Kontrollera ditt resonemang: …” är borttagen. 1.1083 förklarar varför de tre
  felaktiga första stegen är fel.
- Mallrubriken ”Samla variabeltermerna för sig och konstanterna för sig” (20 facit) säger nu vad som görs, till
  exempel ”Subtrahera \(4x\) och addera 5” eller ”Ta bort en påse och 5 kulor från varje sida och dela med 2” (vågen i
  1.1305). Samma gäller ”Gör samma sak i båda leden” (1.1315), ”Multiplicera in faktorn …” (1.1309) och ”Kontrollera
  genom att sätta in lösningen” (1.207). Rader med `\quad\Rightarrow\quad` och `\qquad` är delade, även i 1.186, 1.475
  och 1.996 som redan hade bra rubriker.
- Egna ledtrådar ersätter delade i 1.1059, 1.1063, 1.1320, 1.1632, 1.1637 och i delkorten i 1.1631 och 1.1633–1.1636
  (”Det finns x-termer i båda leden. Samla dem …” stod i 17 kort).
- ”Han vill först samla …” i 1.1304 är omskrivet: ”Kalle ska lösa … och börjar med att samla …”.
- Orörda: 1.206, 1.1316 och 1.1734–1.1877, som redan hade specifika rubriker och egna ledtrådar.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` på de 53 ändrade uppgifterna gav 0 fel (66 kort).
- Mobil och dator med lösning: en bred rad i 1.186 delades. Därefter fanns inga breda rader. 1.219 är granskad i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `monster_samband`.

## `monster_samband` (49 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-monster-samband-2026-12-21.py`. 41 av 49 uppgifter ändrade (Claude Code).

- 22 facit var punktlistor utan rubriker eller löpande text: 6.02, 6.15, 6.16, 6.36, 6.134, 1.1104, 1.1119, 1.1126,
  1.1184–1.1186, 1.1188, 1.1190, 8.20, 1.1501, 1.1503, 1.1506, 1.1507, 1.1509, 1.1511, 1.1513 och 1.1515. Nu har de
  steglistor. I 6.15, 6.16, 6.36, 6.134 och ledtråden till 6.416 hade formlerna tappat sina matematikmarkeringar
  (”(4+3(n-1)=) 3n+1”, ”(2=1·2)”, ”regeln (3n+1)”). Nu är de skrivna som formler. 6.15 har ett eget facit och en egen
  ledtråd per del. I 6.134 visar a) tre exempel, och c) bryter ut 9. 1.1119 b) förklarar med prickfiguren varför
  summan blir \(n^2\).
- Mallrubriken ”Se hur talen ändras från ett steg till nästa” (13 facit) säger nu vad som händer, till exempel ”Varje
  tal är dubbelt så stort som det före” eller ”Det behövs en stolpe mer än antalet sektioner”. Text som bara upprepade
  rubriken är borttagen. ”Gör samma sak i båda leden” (1.1508) och ”Lös ekvationen” (1.1189) är också utbytta.
  Rader med `\Rightarrow` och `\qquad` är delade, och i 1.1834, 1.1835, 1.1838 och 1.1870 står skillnaderna på egna rader.
- 1.1514 har en egen ledtråd. Tidigare delade den ledtråden med 1.1188.
- Orörda: 1.1187, 1.1512, 1.1516, 1.1836, 1.1837, 1.1869, 1.1885 och 1.1893, som redan hade specifika rubriker.
  Det fanns inga pronomen i området.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` på de 41 ändrade uppgifterna gav 0 fel (50 kort).
- Mobil och dator med lösning: två breda rader med skillnader (1.1834 och 1.1870) delades. Därefter fanns inga breda
  rader. 6.134 är granskad i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Kapitel 1 i Ma1a är därmed genomgånget i fas 5. Nästa: kapitel 2, `funktionsbegreppet`.

## `funktionsbegreppet`, första halvan: 2.01–2.95, 8.02 och 8.05 (32 uppgifter, 2026-12-21)

Byggskript: `tools/bygg-fas5-ma1-funktionsbegreppet-a-2026-12-21.py`. 29 av 32 uppgifter ändrade (Claude Code).
Området har 106 uppgifter och 40 med delkort, så det görs i två omgångar.

- 25 facit var punktlistor utan rubriker, eller så hade delkorten bara en svarsrad (till exempel ”Svar: 3” i 2.59 och
  2.60). Det gällde 2.01, 2.04, 2.12–2.15, 2.23–2.25, 2.56–2.62, 2.64, 2.65, 2.86, 2.88, 2.91, 2.94, 8.02 och 8.05. Nu
  har de steglistor. Rubrikerna säger var man läser av (”Gå lodrätt från \(x=2\) till grafen”, ”Rita den vågräta linjen
  \(y=3\)”, ”Leta upp kolumnen med \(x=5\)”) och när formeln behövs (”\(x=4\) ligger utanför den ritade delen, så använd
  formeln”). 2.25 och 2.88 jämför koefficienterna i \(g(g(x))\) steg för steg och slutar med en kontroll.
- Mallrubriken ”Sätt in x-värdet i funktionsuttrycket” säger nu vilket värde som sätts in (2.26, 2.87, 2.89 och 2.95).
  Pilrader och breda rader i 2.90 är delade.
- Delkort som delade samma ledtråd har fått egna (2.12, 2.13, 2.14, 2.23, 2.24, 2.56, 2.57, 2.59, 2.60, 2.61, 2.65, 2.86,
  2.91 och 2.94). Huvudledtråden byggs av delarnas ledtrådar.
- Delkortet 2.94 b fick raden ”Du kan använda att \(f(x)=-2x+9\).”, eftersom delfacit utgår från a)-svaret.
- Ny text använder inte orden ”funktionsvärde” och ”funktionsuttryck”, eftersom de inte hör till Ma1a
  (`ma1-funktionstermer-2026-12-18.test.js` stoppade första versionen i 2.14).
- Orörda: 2.63, 2.92 och 2.93, som redan hade specifika rubriker och egna ledtrådar.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` på de 29 ändrade uppgifterna gav 0 fel (62 kort).
- Mobil och dator med lösning: först fanns breda rader i 2.26 och 2.90. Efter delningen fanns inga breda rader. 2.94 b är
  granskad i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `funktionsbegreppet`, andra halvan (2.226–2.519).

## `funktionsbegreppet`, andra halvan: 2.226–2.519 (74 uppgifter, 2026-12-21)

Skript: `tools/bygg-fas5-ma1-funktionsbegreppet-b-2026-12-21.py`. 72 av 74 uppgifter ändrade.

- Facit med löpande text, ”Metod: …” eller bara en svarsrad i delkorten har fått steglistor (bland annat 2.226, 2.228,
  2.267, 2.270, 2.271, 2.274–2.305 och 2.431). Rubrikerna säger var man läser av (”Rita den vågräta linjen \(y=3\)”,
  ”Kalla \(x+1\) för \(u\) och lös \(f(u)=2\)”) eller vilket värde som sätts in. 2.226 a använder konjugatregeln i rubriken.
- Mallrubrikerna ”Sätt in x-värdet i funktionsuttrycket”, ”Läs av i tabellen”, ”Läs av i grafen” och ”Lös ekvationen
  grafiskt: läs av x …” är utbytta. Pilrader, `\qquad`-rader och breda rader är delade (2.227, 2.229, 2.258, 2.288,
  2.306, 2.494–2.497, 2.515, 2.517, 2.519).
- 24 uppgifter med delkort har fått egna ledtrådar per del. De fristående uppgifterna 2.492–2.494, 2.496 och 2.514–2.519, som delade en
  allmän ledtråd, har fått ledtrådar för just den uppgiften.
- 2.272 och 2.281: ”Har hon rätt?” blev ”Har Mira rätt?” och ”Har Linnea rätt?”. I 2.277 blev ”Elevens fel” ”Omars fel”.
  Delkortet 2.274 b fick raden ”Du kan använda att \(f(x)=3x+1\).”
- 2.294 (även Ma1a) löser systemet med insättning, \(b=5-a\), i stället för att subtrahera ekvationerna.
- 2.290 förklarar symmetrin med de faktiska indata: \(-\frac13\) och \(\frac73\) ligger båda \(\frac43\) från \(x=1\).
- Ingen ny text använder ”funktionsvärde” eller ”funktionsuttryck”.
- Orörda: 2.273 och 2.307, som redan hade specifika rubriker och egna ledtrådar.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` gav 0 fel på de 72 ändrade uppgifterna (132 kort).
- Lösningarna visades på mobil och dator. Först var raderna i 2.227, 2.229, 2.258, 2.494, 2.515 och 2.517 för breda. Efter
  delningen fanns inga breda rader. 2.274 b och 2.290 är granskade i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken, `ma1-funktionstermer` inräknat, ger samma resultat som före ändringen.
- Testet i `tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js` täcker de 74 uppgifterna.

Nästa: `representationer`.

## `representationer`, första delen: 2.02–2.650 och 6.10–6.82 (50 uppgifter, 2026-12-21)

Området har 187 uppgifter och görs i tre delar: 2.02–2.650 med 6.10–6.82, 2.660–2.752 och 2.765–2.822. Skript:
`tools/bygg-fas5-ma1-representationer-a-2026-12-21.py`. 49 av 50 uppgifter ändrade.

- Facit med löpande text har fått steglistor (bland annat 2.16, 2.18, 2.19, 2.67, 2.71–2.74, 2.330–2.339, 2.445,
  2.446, 2.448, 2.501–2.503, 2.552, 6.11 och 6.73–6.82). Rubrikerna säger vad som görs, till exempel ”Startavgiften gäller
  redan vid \(t=0\)” och ”Jämför med fönstrets höjd”. Värdetabeller i facit visas som tabeller (2.16 b och 2.446 b).
- Mallrubriker är utbytta (2.02, 2.75, 2.443, 2.550, 2.551, 6.10 och 6.78). I 6.31 slutade ett steg med ”Därför gäller”
  och fortsatte i nästa rubrik. Det är nu en hel mening, och `\qquad`-raden är delad.
- Delkort och fristående uppgifter som delade ledtråd har fått egna (2.16, 2.18, 2.73, 2.445, 2.446, 2.498–2.503 och
  2.550–2.552).
- Namn i stället för pronomen: Hugo (2.74), Ali (2.445) och Ella (6.81). I 2.648 står Moa i stället för ”en elev”.
- Delkortet 2.446 b fick raden ”Du kan använda att \(s(t)=40+70t\).”
- 2.646–2.650 hade svarsraden ”Svar 18 kr.” utan kolon. Kolon är tillagt.
- 2.18 b säger ”lutningen” i stället för ”riktningskoefficienten”.
- Orörd: 2.69, vars rubriker redan skriver ut regeln.
- Svaren är oförändrade. De numeriska skärningarna i 6.11, 6.73, 6.77, 6.79 och 6.81 är omräknade och stämmer.

Kontroller:
- `kg-fler.cjs` gav 0 fel på de 49 ändrade uppgifterna (65 kort).
- Lösningarna visades på mobil och dator, och inga rader var för breda. 2.446 b och 6.77 är granskade i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `representationer`, andra delen (2.660–2.752).

## `representationer`, andra delen: 2.660–2.752 (79 uppgifter, 2026-12-21)

Skript: `tools/bygg-fas5-ma1-representationer-b-2026-12-21.py`. 70 av 79 uppgifter ändrade.

Serien hade redan steglistor men samma rubriker och ledtrådar i många uppgifter.

- Mallrubriker är utbytta mot rubriker för just uppgiften:
  - ”Kontrollera talparen” (23 uppgifter) blev till exempel ”Alla kolumner stämmer med \(y=240+35x\)”, eller ”Alla fyra
    punkterna ligger på grafen” när tabellen fylls i från en graf.
  - ”Läs av två punkter på grafen” blev ”Grafen går genom \((0,\ 3)\) och \((1,\ 5)\)”.
  - ”Läs av värdetabellen” blev ”Använd kolumnerna …”.
  - ”Läs av koordinaterna” blev ”Linjerna möts där …”.
  - ”a) Skriv formeln” blev till exempel ”a) ”Två mer än \(x\)” blir \(x+2\)”.
  - ”b) Läs av skärningspunkten” blev ”b) Linjerna möts i …”.
  - ”Lös ekvationen” i delkorten blev ”Lös \(12-2x=2\)”.
- 61 ledtrådar som var lika i flera uppgifter, eller i båda delkorten, har ersatts med ledtrådar för just uppgiften.
- Fel: 2.719 angav skärningspunkten som \((-0,1)\) och \(x=-0\). Det är nu \((0,\ 1)\). (Ma1 2.422 i ett annat område
  skriver \((-0,5)\) i stället för \(-0{,}5\). Det rättas när det området görs.)
- 2.670: ”Ett av hennes \(y\)-värden” blev ”Ett av \(y\)-värdena”. 2.688: ”har han lagt ihop” blev ”har Ali lagt ihop”.
- Orörda: 2.661, 2.663, 2.676, 2.680, 2.705, 2.723, 2.729, 2.745 och 2.752, som redan hade egna rubriker och
  ledtrådar.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` gav 0 fel på de 70 ändrade uppgifterna (82 kort).
- Lösningarna visades på mobil och dator, och inga rader var för breda. 2.719 är granskad i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `representationer`, tredje delen (2.765–2.822).

## `representationer`, tredje delen: 2.765–2.822 (58 uppgifter, 2026-12-21)

Skript: `tools/bygg-fas5-ma1-representationer-c-2026-12-21.py`. 27 av 58 uppgifter ändrade; området har 187 uppgifter
och är klart.

- Ritningsuppgifterna 2.797–2.804 hade tre likadana rubriker (”Varje kolumn i tabellen är en punkt”, ”Pricka in
  punkterna …”, ”Punkterna ligger på en rät linje …”). De beskriver nu just den tabellen, till exempel ”Fem punkter,
  en för varje timme”, ”Pricka in \((1,\ 6)\) och \((4,\ 0)\)” och ”Linjen sjunker 2 liter per timme”.
- ”Pröva med talparen i tabellen”, ”Kontrollera de andra formlerna”, ”Läs av två punkter på grafen”, ”Lös
  ekvationen” och ”Kontrollera talparen” i 2.784–2.789, 2.792 och 2.807 säger nu vad som prövas, till exempel ”De
  andra formlerna ger fel värde redan för \(x=0\)” och ”Grafen skär axlarna i \((0,\ 4)\) och \((2,\ 0)\)”.
- 2.777 b hade samma rubrik som a; den är nu en kontroll med siffror.
- Rader med `\qquad` och `\ \Rightarrow\ ` i 2.767, 2.770, 2.771 och 2.792 är delade i en rad per steg, så att de får
  plats på mobil.
- Pronomen och ”en elev” är utbytta mot namn eller omskrivna: 2.782 (Leon, texten och ledtråden skrivna om), 2.796
  (Mia, ny ledtråd i a), 2.804 (Nora), 2.811 (Saga), 2.813 (Max), 2.815 (Nora, ny ledtråd om när två funktioner ger
  samma \(y\)), 2.817 (Amir, texten skriven om) och 2.821 (Lin).
- Orörda: 31 uppgifter som redan hade egna rubriker och ledtrådar. Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` gav 0 fel på de 27 ändrade uppgifterna (32 kort).
- Lösningarna visades på mobil och dator, och inga rader var för breda. 2.770 och 2.803 är granskade i mobilbild.
- Validatorn gav inga nya fynd (51 och 139). Låst test `ma1-rita-graf-fran-tabell` går igenom.
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `definitionsmangd_vardemangd`.

## `definitionsmangd_vardemangd` (45 uppgifter, 2026-12-21)

Skript: `tools/bygg-fas5-ma1-definitionsmangd-2026-12-21.py`. 44 av 45 uppgifter ändrade. Alla uppgifter i området
är Ma1b/Ma1c.

- De flesta facit var löpande text utan rubriker. Några hade ”Steg 1:”, och i 2.80 låg svarsraderna mitt i listan. Nu
  har alla en steglista med rubriker för just uppgiften, till exempel ”\(2x+1\) växer när \(x\) växer, så
  ändpunkterna ger gränserna”, ”Värdet 10 finns två gånger men räknas en gång” och ”Lutningen 4 är positiv, så högra
  ändpunkten \(x=1\) ger det största värdet”.
- Mallrubriken ”Definitionsmängd: de x-värden som får användas. Värdemängd: de y-värden som funktionen ger” (7
  uppgifter) är borta.
- Fel: 2.81 hade råa `<` och `>` i facit, så att svaret visades som ”0”. Nu står \(0\lt x\lt10\).
- Delade ledtrådar är ersatta med egna: 2.504–2.507, 2.508–2.509, 2.510–2.513 och delkorten i 2.54, 2.82 och 2.85.
- 2.54 b hade en annan inledning än a. Nu har båda samma inledning, och b har raden ”Du kan använda att
  \(b(h)=\frac{60}{h}\)”.
- 2.85 b frågar nu ”Hur många vuxna måste det minst vara för att intäkten ska bli 45 000 kr?”.
- 2.508, 2.510, 2.512 och 2.513 hade formler skrivna som vanlig text (”f(x) = x²”, ”K(x)”). De är nu satta som
  matematik.
- Pronomen är utbytta mot namn: 2.77 (Ida), 2.80 (Ebba) och 2.313 (Elias, i facit).
- 2.548 har fått en värdetabell i facit.
- 2.656–2.659 har fått rubriker som säger vad som prövas, och ”Svar:” med kolon.
- Orörd: 2.22, som redan hade egna rubriker. Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` gav 0 fel på de 44 ändrade uppgifterna (51 kort).
- Lösningarna visades på mobil och dator. En rad i 2.80 var för bred och är delad; inga rader är nu för breda.
  2.54 b, 2.80 och 2.548 är granskade i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Testerna som läser Ma1-banken ger samma resultat som före ändringen.

Nästa: `grafisk_ekvationslosning`.

## `grafisk_ekvationslosning`, första delen: 2.05–2.145 (24 uppgifter, 2026-12-21)

Skript: `tools/bygg-fas5-ma1-grafisk-ekv-a-2026-12-21.py`. Alla 24 uppgifter är ändrade. Området har 68 uppgifter,
varav 57 i Ma1a.

- Alla avläsningar är kontrollerade mot figurerna, även de svåra fallen: 2.52 (exakta gränser \(\pm\frac{2}{3}\)),
  2.101 och 2.137 (antal lösningar till \(f(x)=p\)), 2.139 och 2.145 (\(f(f(x))\)) och 2.105 (höjd över 4 m). Inga
  svar behövde rättas.
- Facit var löpande text, ofta med en ensam rad i `\[…\]`, eller hade mallrubriken ”Lös ekvationen grafiskt: läs av x
  där grafen når den sökta nivån”. Nu är de steglistor som säger vad som läses av i just den grafen, till exempel
  ”Den streckade linjen skär grafen där \(x=4\)”, ”Kalla det som står i parentesen \(u\)” och ”Ytterdelarna: höjden
  ändras 3 på 2 steg”.
- 2.102 och 2.138 har fått en algebraisk kontroll av avläsningen. 2.143 har ett grafiskt och ett algebraiskt steg.
- Formler i uppgiftstexterna (”f(x) = 4”, ”y = 4”, ”t = 0”, ”f(x − 2) = 1”) är nu satta som matematik. Det gäller
  även delkorten i 2.103.
- Raden ”Kontrollera ditt resonemang: …” är borta ur 2.101, 2.137, 2.139 och 2.145.
- Nya ledtrådar i 2.27, 2.99, 2.104 och delkorten i 2.103, som tidigare hade samma ledtråd.
- Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` gav 0 fel (26 kort).
- Lösningarna visades på mobil och dator, och inga rader var för breda. 2.139 är granskad i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Låst test `fellogg-2026-11-04-0757` går igenom.

Nästa: `grafisk_ekvationslosning`, andra delen (2.242–2.473, 6.12–6.72 och 2.632–2.645).

## `grafisk_ekvationslosning`, andra delen: 2.242–2.473, 6.12–6.72 och 2.632–2.645 (44 uppgifter, 2026-12-21)

Skript: `tools/bygg-fas5-ma1-grafisk-ekv-b-2026-12-21.py`. 37 av 44 uppgifter ändrade; området har 68 uppgifter och är
klart.

- Alla avläsningar är kontrollerade mot figurerna, och alla digitala svar är omräknade (till exempel 6.70:
  skärningarna vid \(x\approx3{,}68\) och \(x\approx15{,}46\); 6.68: \(1{,}8^{1/8}\approx1{,}0762\)). Inga svar behövde
  rättas.
- Drillserien 2.458–2.473 hade samma facittext (”Gå längs den streckade linjen … Läs sedan av x-koordinaten …”) och
  samma ledtråd i varje uppgift. Nu har varje uppgift en egen ledtråd och en kontroll i rutnätet som bygger på just den
  grafen, till exempel ”Grafen skär y-axeln vid \(-2\) och stiger 3 för varje steg åt höger: \(-2+3\cdot(-1)=-5\)”.
  Parablerna 2.471–2.473 kontrolleras med symmetrin.
- 6.12–6.72 hade löpande text som ”Den digitala lösaren ger …”. Nu är de steglistor som säger vilka grafer som ritas i
  GeoGebra och som avslutas med en kontroll genom insättning. 6.68 a) löser \((1+p)^8=1{,}8\) grafiskt med
  \(y=x^8\) och \(y=1{,}8\).
- 2.632–2.645 hade redan rubriker. Där är dubbla rader borta (”Kontroll: …” under rubriken ”Kontrollera …” i 2.639
  och 2.643, ”Kontroll med pq-formeln:” i 2.634, ”\(t^2\)-termerna tar ut varandra:” i 2.642), och raderna med
  `\Rightarrow` är delade. pq-formeln står i rubriken i 2.634, 2.638 och 2.641. 2.638 kontrollerar nu med pq-formeln
  i stället för faktorisering, och 2.641 börjar med avläsningen i grafen innan pq-formeln används som kontroll.
- 2.633 och 2.638 hade samma ledtråd. Nu har de varsin.
- Formler i 2.242 är satta som matematik.
- Orörda: 2.632, 2.635, 2.636, 2.637, 2.640, 2.644 och 2.645, som redan följde facitmallen. Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` gav 0 fel (42 kort).
- Lösningarna visades på mobil och dator, och inga rader var för breda. 2.641 och 6.68 är granskade i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Låsta tester `fellogg-2026-11-02-1319` och `ma1-digital-ekvationslosning-2026-10-25` går igenom.

Nästa: `linjara_funktioner`.

## `linjara_funktioner`, första delen: 2.06–2.329 (42 uppgifter, 2026-12-21)

Skript: `tools/bygg-fas5-ma1-linjara-funktioner-a-2026-12-21.py`. 36 av 42 uppgifter ändrade. Området har 117
uppgifter; 2.823–2.878 är serien från 2026-12-18.

- Alla svar är omräknade (bland annat 2.107 djupet vid midnatt, 2.111 b \(u=150/3{,}35\approx44{,}8\), 2.151
  \(g(8)=0{,}75\) och 2.248 de två möjliga funktionerna). Inga svar behövde rättas.
- Facit som var löpande text, ofta med ”Steg 1:” eller ”Så läser du av det:”, är nu steglistor: 2.06, 2.30, 2.108,
  2.111, 2.112, 2.146, 2.147, 2.149–2.152, 2.154, 2.155, 2.236, 2.248, 2.256, 2.266 och 2.320–2.329. Rubrikerna säger
  vad som händer, till exempel ”Termen \(0{,}40i\) finns i båda leden och tar ut varandra” och ”Vinkelräta linjer:
  \(k_f\cdot k_g=-1\)”. Riktningskoefficienten skrivs ut som \(k=\frac{\Delta y}{\Delta x}\) där den används.
- 2.151 räknar \(g\) med \(m\) i stället för formen \(\frac12(x-6{,}5)\), som eleverna inte har mött.
- Delkort med samma ledtråd i alla delar (2.111, 2.112, 2.149, 2.256, 2.109 a) har fått egna. I 2.29, 2.31, 2.107,
  2.113, 2.115, 2.153 och 2.254 var huvudledtråden en kopia av ledtråden i a). Den byggs nu av delkortens ledtrådar.
- Breda rader i uppgiftstexten (2.111 och 2.147 med `\qquad`) och i facit (2.109, 2.239, 2.155) är delade.
- 2.259 hade mallrubriken ”Räta linjens ekvation: … där \(m\) är skärningen med y-axeln”. Den säger nu vad 72 och 6,5
  betyder.
- Orörda: 2.106, 2.110, 2.114, 2.148, 2.243 och 2.328, som redan följde facitmallen. Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` gav 0 fel (62 kort).
- Lösningarna visades på mobil och dator. Fyra breda rader hittades och delades; inga rader är nu för breda. 2.111 b
  är granskad i mobilbild.
- Validatorn gav inga nya fynd (51 och 139).
- Låsta tester (`ma1-funktionstermer`, `ma1-xy`, `pq-formeln`, `rena-uppgifter`, `svarsetiketter` med flera) går
  igenom.

Nästa: `linjara_funktioner`, andra delen (2.409–2.764 och 8.10), se nedan.

## `linjara_funktioner`, andra delen: 2.409–2.764 och 8.10

Byggskript: `tools/bygg-fas5-ma1-linjara-funktioner-b-2026-12-21.py`. 17 av 19 uppgifter är ändrade.

- 2.438 och 2.439 hade facit med ”Nyckelidé:”, ”Steg 1:” och ”Slutsats:”. De är nu steglistor där tom tank ger
  \(h(t)=0\) och skärningen ger \((k_1-k_2)x=0\). 2.438 avslutas med en kontroll.
- 2.474–2.479 (k och m ur formel och graf) saknade rubriker, skrev ”k = −3” i löptext och hade två gemensamma
  ledtrådar. Varje uppgift har nu egna rubriker och en egen ledtråd. Grafuppgifterna räknar lutningen med
  \(k=\dfrac{\Delta y}{\Delta x}\) mellan de markerade punkterna. Avläsningarna är kontrollerade mot figurerna.
- 2.409, 2.437 och 2.440 har nya rubriker och kontroller. Variablerna i uppgiftstexten är satta som matematik, och
  2.409 har fått en egen ledtråd: den gamla var en kopia av 2.29 a).
- I 2.441 och 2.442 var huvudledtråden en kopia av delkort a). Den byggs nu av delkortens ledtrådar, och 2.442 a)
  har en ny ledtråd. 2.441 b) visar att 7 timmar räcker men inte 8. 2.442 c) har två steg som förklarar varför
  formeln inte går att lita på.
- 8.10 hade en trasig rubrik (`<strong>` utan slut). Facit visar nu fast och rörlig kostnad i tre steg.
- 2.754 sätter in punkten \((4,-1)\) i \(y=-0{,}5x+m\). I 2.759 är varje ekvation delad i rader och har en
  kontroll.
- 2.764 skrev ”en elev … eleven” och använde \(b\) i stället för \(m\). Uppgiften handlar nu om Alva, och facit
  skriver \(y=2x+m\).
- Orörda: 2.410 och 2.733, som redan följde facitmallen. Svaren är oförändrade.

Kontroller:
- `kg-fler.cjs` gav 0 fel (22 kort).
- Lösningarna visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd (51 och 139).
- De låsta testerna (`ma1-representationer-urval`, `ma1-xy`, `rena-uppgifter`) och hela Ma1-sviten går igenom.

Nästa: `linjara_funktioner`, tredje delen (2.823–2.878), se nedan.

## `linjara_funktioner`, tredje delen: 2.823–2.842

Byggskript: `tools/bygg-fas5-ma1-linjara-funktioner-c-2026-12-21.py`. Alla 20 uppgifter är ändrade.

- Serien från 2026-12-18 hade samma rubriker i varje facit: ”Jämför med \(y=kx+m\)” och ”Läs av k och m” i
  2.823–2.834, och ”Läs av där \(x=0\)” och ”Hur mycket ändras y per steg åt höger?” i 2.835–2.842. Nu säger
  rubrikerna vad som händer i just den uppgiften, till exempel ”\(-x\) betyder \(-1\cdot x\)”, ”Byt plats på
  termerna” och ”Från \((0,-3)\) till \((3,0)\): tre steg åt höger och tre steg uppåt”.
- De åtta grafuppgifterna hade samma ledtråd. Nu har var och en en egen ledtråd som utgår från figuren. När
  \(\Delta x\) inte är 1 visar facit \(k=\dfrac{\Delta y}{\Delta x}\).
- Bokstäverna \(k\), \(m\), \(x\) och \(y\) i uppgiftstexterna är satta som matematik.
- Figurerna är oförändrade. Axelsiffror som ligger på linjen eller på en punkt är flyttade åt sidan med flit, och
  avläsningarna stämmer med figurerna.

Kontroller:
- `kg-fler.cjs` gav 0 fel (20 kort).
- Lösningarna visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd (51 och 139).
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Nästa: `linjara_funktioner`, 2.843–2.858 (delkort med formel, graf och tabell), se nedan.

## `linjara_funktioner`: 2.843–2.858

Byggskript: `tools/bygg-fas5-ma1-linjara-funktioner-d-2026-12-21.py`. Alla 16 uppgifter är ändrade (48 delkort).

- Delkorten i serien hade samma rubriker (”Talet framför \(x\) i \(y=kx+m\)”, ”\(m\) är \(y\) när \(x=0\)”,
  ”Läs av där \(x=0\)”, ”Lägg till 5”) och samma ledtrådar i flera uppgifter. Huvudledtråden var densamma i
  2.843–2.846, i 2.847–2.848 och i 2.855–2.858. Varje delkort har nu ett facit och en ledtråd som utgår från just
  den formeln, grafen eller tabellen. Huvudledtråden byggs av delkortens ledtrådar.
- Insättningsdelarna visar multiplikationen först och sedan additionen, med parentes runt negativa tal. Tabell- och
  grafdelarna som frågar efter \(y\) har en kontroll med linjens formel.
- Bokstäverna \(k\), \(m\), \(x\) och \(y\) i uppgiftstexter, gemensamma inledningar, delkort och tabellhuvuden
  är satta som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (64 kort).
- Alla 48 delkort visades på mobil och dator, och inga rader är för breda. Ledtråden i 2.858 b) upprepade
  inledningen och är omskriven.
- Validatorn gav inga nya fynd (51 och 139).
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Nästa: `linjara_funktioner`, 2.859–2.878 (insättning, avläsning och prismodeller), se nedan.

## `linjara_funktioner`: 2.859–2.878

Byggskript: `tools/bygg-fas5-ma1-linjara-funktioner-e-2026-12-21.py`. Alla 20 uppgifter är ändrade (28 kort).

- Följande rubriker var mallrubriker och återkom i flera uppgifter: ”Lägg till 5”, ”Priset per timme”, ”Den fasta
  delen av priset” och ”Lägg till den fasta avgiften”. Rubriken ”Kostnaden för 1 timmar” var dessutom felböjd. Även
  ledtrådarna var desamma i flera uppgifter. Nu har varje facit rubriker för just den uppgiften, och varje uppgift
  och delkort har en egen ledtråd.
- Avläsningarna i 2.863 och 2.864 har en kontroll som utgår från de markerade punkterna. Prisformlerna i 2.868 och
  2.875 c) och tidsuppgiften 2.878 c) slutar med en kontroll. Division skrivs som bråk.
- \(x\) och \(y\) i uppgiftstexterna är satta som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator, och inga rader är för breda.
- Validatorn gav inga nya fynd (51 och 139).
- Hela Ma1-sviten går igenom, också `ma1a-linjara-funktioner-2026-12-18`. Det testet söker efter ”NaN” utan hänsyn
  till skiftläge, så ordet ”innan” får inte stå i serien. Det nya testblocket fallerar på den gamla versionen.

Området `linjara_funktioner` är nu klart.

Nästa: `rata_linjens_ekvation` (61 uppgifter; rätta `(-0,5)` i 2.422), se nedan.

## `rata_linjens_ekvation`, första delen: 2.07–2.165

Byggskript: `tools/bygg-fas5-ma1-rata-linjens-ekvation-a-2026-12-21.py`. Alla 28 uppgifter är ändrade. Området gäller
till stor del Ma1b och Ma1c, så ”riktningskoefficient” står kvar där.

- 21 facit saknade rubriker och var löpande text med ”Steg 1:” och \(\Rightarrow\)-kedjor. 2.156 och 2.162 saknade
  svarsrad. Nu är alla facit steglistor där varje ekvationsrad står för sig. Regeln står i rubriken: \(k_1\cdot
  k_2=-1\) för vinkelräta linjer, \(k=\dfrac{\Delta y}{\Delta x}\) och \(A=\dfrac{b\cdot h}{2}\).
- Mallrubrikerna ”Räta linjens ekvation: \(y=kx+m\), där \(m\) är skärningen med y-axeln” och ”Sätt in x i linjens
  ekvation och jämför med punktens y” är ersatta. Delkorten i 2.51, 2.119 och 2.161 hade samma ledtråd om
  formelbladet, och 2.32 och 2.165 upprepade huvudledtråden i varje delkort. Alla delkort har nu egna ledtrådar.
- 2.51 c) läser själv av \(k\) och \(m\) i grafen, så delkortet går att lösa utan a) och b).
- 2.118, 2.120, 2.156 och 2.162 slutar med en kontroll. Olikheterna i 2.118 skrivs med \(\lt\) och \(\gt\) i
  stället för `&lt;` och `&gt;`.
- Avläsningarna i 2.07, 2.17, 2.51, 2.122, 2.160 och 2.164 är kontrollerade mot figurerna.
- Bokstäverna \(k\), \(m\), \(x\) och \(y\) i texter och ledtrådar är satta som matematik. Svarsraden i 2.160
  skriver inte ”\(M:\)”, eftersom den bröts mitt i på mobil.

Kontroller:
- `kg-fler.cjs` gav 0 fel (43 kort).
- Alla 38 kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd (51 och 139).
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Nästa: `rata_linjens_ekvation`, andra delen (2.176–2.485, 33 uppgifter; rätta `(-0,5)` i 2.422), se nedan.

## `rata_linjens_ekvation`, andra delen: 2.176–2.485

Byggskript: `tools/bygg-fas5-ma1-rata-linjens-ekvation-b-2026-12-21.py`. Alla 33 uppgifter är ändrade.

- De flesta facit var löpande text med ”Steg 1:”, ”Nyckelidé:”, ”Metod:” och \(\Rightarrow\)-kedjor. 2.182 och 2.208
  saknade svarsrad. Nu är alla facit steglistor med regeln i rubriken: \(k=\dfrac{\Delta y}{\Delta x}\),
  \(k=\dfrac{y_2-y_1}{x_2-x_1}\) och \(k_1\cdot k_2=-1\). 2.182 och 2.208 har delade facit för a), b) och c).
- 2.212 leder till en andragradsekvation i parametern \(a\). Den löses nu grafiskt med en SVG-graf där nollställena
  \(a=-2\) och \(a=1\) är markerade, och pq-formeln står som alternativ (`geogebra: true`, miniräknare tillåten).
- 2.214 hade båda linjerna på en rad med `\qquad`, som blev för bred på mobil. Linjerna står nu i var sitt stycke.
- 2.421 nämnde parallella linjer i en uppgift om vinkelräta linjer. 2.422 skrev `(-0,5)`, nu \(-0{,}5\).
- Ledtråden om formelbladet i 2.179 och mallrubriken ”Räta linjens ekvation: \(y=kx+m\), där …” är ersatta. 2.447 har
  fått en egen ledtråd.
- Avläsningarna i 2.177, 2.185, 2.206, 2.209, 2.210 och 2.211 är kontrollerade mot figurerna. Punkter, \(k\), \(m\),
  \(x\) och \(y\) i texterna är satta som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (44 kort).
- Alla kort visades på mobil och dator; inga rader är för breda. Grafen i 2.212 är granskad som bild.
- Validatorn gav inga nya fynd, och ett äldre fynd försvann (51 och 138).
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Området `rata_linjens_ekvation` är nu klart.

Nästa: `bestamma_linjar_funktion` (111 uppgifter), se nedan.

## `bestamma_linjar_funktion`, första delen: 2.08–2.175

Byggskript: `tools/bygg-fas5-ma1-bestamma-linjar-funktion-a-2026-12-21.py`. Alla 30 uppgifter är ändrade. 2.70
omarbetades 2026-12-18 och har bara fått \(x\) och \(y\) som matematik.

- De flesta facit var löpande text med ”Steg 1:”, ”Nyckelidé:”, ”Metod:” och \(\Rightarrow\)-kedjor. Nu är de
  steglistor med regeln i rubriken. Delkorten i 2.50 och 2.130 hade samma metodtext och ledtråd om formelbladet, och
  svarsraderna i b) och c) var uträkningar. Alla delkort har nu egna facit, svarsrader och ledtrådar.
- Lösningarna varierar efter uppgiften: 2.133 går ett steg bakåt i tabellen till \(x=0\), 2.50 b) går fyra steg
  bakåt från \(f(4)\), 2.173 tolkar \(m\) som plantans höjd vid start och flera uppgifter slutar med en kontroll.
- 2.134 och 2.174 leder till \(a^2-a=0\) och \(p^2+p=0\). De löses nu grafiskt med en SVG-graf där nollställena är
  markerade, och utbrytning står som alternativ (`geogebra: true`). Villkoren i 2.134, 2.168 och 2.174 står i
  löptexten i stället för på en bred rad med `\qquad`.
- 2.132 hade `&lt;` och `&gt;` i formlerna; nu \(\lt\) och \(\gt\).
- 2.127 handlar nu om följare på ett nytt konto i stället för en abstrakt ”modell med startvärdet 120”. 2.170 och 2.173
  säger vad \(x\) står för.
- Ma1a-uppgifterna (2.34, 2.129, 2.172) säger ”lutningen”, inte riktningskoefficient. Punkter, \(f(x)\), \(k\),
  \(m\), \(x\) och \(y\) i texter, tabeller och ledtrådar är satta som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (46 kort).
- Alla 40 kort visades på mobil och dator; inga rader är för breda. Graferna i 2.134 och 2.174 är granskade som bild.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Nästa: `bestamma_linjar_funktion`, andra delen (2.216–2.491, 40 uppgifter), se nedan.

## `bestamma_linjar_funktion`, andra delen: 2.216–2.491

Byggskript: `tools/bygg-fas5-ma1-bestamma-linjar-funktion-b-2026-12-21.py`. Alla 40 uppgifter är ändrade.

- De flesta facit var löpande text med ”Steg 1:”, ”Nyckelidé:”, `facit-metod` och \(\Rightarrow\)-kedjor. Nu är de
  steglistor med regeln i rubriken. Delkorten i 2.218, 2.223 och 2.251 har egna facit och ledtrådar.
- 2.486–2.491 hade samma ledtråd tre och tre, och 2.220 hade en allmän ledtråd om två punkter. Alla har nu egna
  ledtrådar. Svarsraden i 2.488 gav hela funktionen fast frågan gällde \(k\) och \(m\).
- Flervalen 2.381 och 2.385 förklarar nu i facit varför de andra alternativen är fel.
- 2.216 handlar nu om en vattentank i stället för en abstrakt ”linjär modell”. 2.217 hade `&gt;` i texten, och
  villkoren i 2.220 stod på en bred rad med `\qquad`.
- De sex uppgifter som omarbetades 2026-12-18 (2.384, 2.386, 2.387, 2.388, 2.390, 2.433) har bara fått \(x\), \(y\),
  \(k\) och \(m\) som matematik, även i rubriker som ”Sätt in \(x=2\) och \(y=1\)”. `ma1-xy-2026-12-18.test.js`
  går fortfarande igenom.

Kontroller:
- `kg-fler.cjs` gav 0 fel (46 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Nästa: `bestamma_linjar_funktion`, tredje delen (2.549–2.763 och 8.15, 41 uppgifter; Ma1a-tabellerna 2.665–2.742 har
samma rubriker och ledtråd), se nedan.

## `bestamma_linjar_funktion`, tredje delen: 2.549–2.763 och 8.15

Byggskript: `tools/bygg-fas5-ma1-bestamma-linjar-funktion-c-2026-12-21.py`. Alla 41 uppgifter är ändrade.

- Ma1a-tabellerna 2.665, 2.673, 2.678, 2.684, 2.687, 2.737 och 2.742 hade samma två rubriker (”Jämför två kolumner”,
  ”Bestäm värdet då \(x=0\)”) och samma ledtråd. 2.673, 2.684 och 2.687 har dessutom samma tabell som 2.240, 2.338
  och 2.444 för 1b/1c. Nu har de olika lösningsvägar: gå bakåt till \(x=0\) (2.673, 2.687), ta mitten mellan två
  kolumner (2.742) och se att \(x+y=7\) i varje kolumn (2.737). Varje uppgift har en egen ledtråd.
- 2.651–2.655 hade allmänna rubriker, räkningar i löptext och ”Svar” utan kolon. 2.620–2.631 hade mallrubriken ”Räta
  linjens ekvation: \(y=kx+m\), där …” och \(\Rightarrow\)-kedjor. 2.549 hade en lång rad med \(\Leftrightarrow\), och
  8.15 saknade steglista. Nu står räkningarna som formler i egna rader.
- 2.630 förklarar varför B och C är fel. I 2.653 heter det ”Vandraren” i stället för ”Hon”.
- Avläsningarna i 2.620–2.631, 2.743, 2.758 och 2.761 är kontrollerade mot figurerna.
- Ma1a-uppgifterna har ingen funktionsnotation, så `ma1-xy-2026-12-18.test.js` går igenom.

Kontroller:
- `kg-fler.cjs` gav 0 fel (41 kort).
- Alla kort visades på mobil och dator. En rad i 2.755 var för bred på mobil och delades.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom. `ma1-omgang-d-2026-10-24.test.js` fallerade redan före ändringen (1.1739 i ett annat
  område). Det nya testblocket fallerar på den gamla versionen.

Området `bestamma_linjar_funktion` (111 uppgifter) är nu klart.

Nästa: `exponentialfunktioner` (52 uppgifter), se nedan.

## `exponentialfunktioner`, första delen: 2.09–2.375

Byggskript: `tools/bygg-fas5-ma1-exponentialfunktioner-a-2026-12-21.py`. Alla 28 uppgifter är ändrade, och svaren är
desamma.

- Mallrubrikerna ”Förändringsfaktor: \(a=1+\text{ökning}\) …” och ”Exponentialfunktion: \(y=C\cdot a^x\), där
  \(C\) är startvärdet …” stod i många facit. Nu säger rubriken vad som händer i just uppgiften, till exempel
  ”Förändringsfaktorn 0,82 betyder att 82 % av värdet finns kvar”.
- Delkorten i 2.37, 2.189 och 2.192 saknade rubriker, och delkorten i 2.38, 2.190 och 2.193 hade samma metodtext eller
  ledtråd. Alla delkort har nu egna facit och ledtrådar.
- ”Första hela året”-frågorna 2.36 b, 2.38 b, 2.188 c och 2.237 prövar hela år på båda sidor om gränsen och har en
  grafisk lösning i GeoGebra som alternativ.
- 2.39, 2.188, 2.192 och 2.237 hade `<`, `>`, `&lt;` eller `&gt;` i formlerna; nu `\lt` och `\gt`.
- 2.193: ”Svara avrundat till hela tusental kronor” står inte längre i uppgiften utan i del c:s `kgInstruktion`.
- 2.374: ”han” blev ”Nils”, och facit visar att \(1{,}22^2\approx1{,}49\), inte 1,44.
- Flervalen 2.253, 2.368, 2.369, 2.371 och 2.372 förklarar i facit varför de andra alternativen är fel.
- 2.186, 2.249, 2.373, 2.374 och 2.375 har fått en kontroll.

Kontroller:
- `kg-fler.cjs` gav 0 fel (52 kort).
- Alla kort visades på mobil och dator. Två rader (2.193 b och 2.375) var för breda på mobil och delades.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom. `ma1-verktyg-2026-10-15.test.js` fallerade redan före ändringen (0.02 i ett annat
  område). Det nya testblocket fallerar på den gamla versionen.

Nästa: `exponentialfunktioner`, andra delen (2.401–2.547 och resten, 24 uppgifter), se nedan.

## `exponentialfunktioner`, andra delen: 2.401–2.547

Byggskript: `tools/bygg-fas5-ma1-exponentialfunktioner-b-2026-12-21.py`. Alla 24 uppgifter är ändrade, och svaren är
desamma.

- Facit med ”Nyckelidé:”, ”Steg 1:”, \(\Rightarrow\)-kedjor och mallrubriken ”Exponentialfunktion: \(y=C\cdot
  a^x\), där …” är nu steglistor med rubriker för varje uppgift.
- 2.520–2.525 hade samma ledtråd (”I y = C · aˣ är C startvärdet och a förändringsfaktorn.”). Delkorten i 2.420 hade
  samma ledtråd och facit utan uträkning. Alla har nu egna ledtrådar och facit.
- 2.453 och 2.547 hade avrundningskravet i uppgiften; det står nu i `kgInstruktion`. Uppgifterna finns i Ma1a, så
  2.453 löses med två kvadratrötter i stället för fjärde roten, och 2.547 jämför tre timmar i taget
  (\(1{,}2^3=1{,}728\) mot en fördubbling) i stället för att räkna med \(2^{1/3}\). 2.547 prövar 42,6 och 42,7
  timmar och har GeoGebra som alternativ.
- \(t\), \(x\) och \(y\) i löptext är matematik (2.520–2.523), och flervalet 2.404 förklarar de felaktiga
  alternativen.

Kontroller:
- `kg-fler.cjs` gav 0 fel (26 kort).
- Alla kort visades på mobil och dator. En rad i 2.522 var för bred på mobil och delades.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom (`ma1-verktyg-2026-10-15.test.js` fallerade redan före). Det nya testblocket fallerar på
  den gamla versionen.

Området `exponentialfunktioner` (52 uppgifter) är nu klart.

Nästa: `potensfunktioner` (54 uppgifter), se nedan.

## `potensfunktioner`, första delen: 2.10–2.365

Byggskript: `tools/bygg-fas5-ma1-potensfunktioner-a-2026-12-21.py`. Alla 26 uppgifter är ändrade, och svaren är
desamma. Området finns bara i Ma1b och Ma1c.

- Mallrubrikerna ”Sätt in x-värdet i funktionsuttrycket”, ”Gör samma sak i båda leden”, ”Sätt in punkten” och ”När
  \(x\) multipliceras med \(t\) multipliceras \(Cx^a\) med \(t^a\)” är ersatta med rubriker för varje uppgift, till
  exempel ”Exponenten 0,5: \(y\) multipliceras med kvadratroten ur faktorn”.
- ”Nyckelidé:”, ”Steg 1:”, \(\Rightarrow\)- och \(\qquad\)-kedjor är borta. 2.353, 2.354 och 2.360 har fått en
  svarsrad, och i 2.199 står kontrollen nu före svaret.
- Delkorten i 2.194 och 2.195 hade samma ledtråd, och 2.350 och 2.352 hade samma ledtråd. Alla har nu egna.
- 2.356 sa ”Eleven har glömt”; nu ”Tilde har glömt”. Flervalet 2.40 förklarar båda alternativen.
- \(x\)- och \(y\)-värdet i 2.362–2.365 är matematik. De fyra uppgifterna har fortfarande samma text med olika
  exponenter; de är kvar som de är.

Kontroller:
- `kg-fler.cjs` gav 0 fel (38 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Nästa: `potensfunktioner`, andra delen (2.407–2.611, 28 uppgifter), se nedan.

## `potensfunktioner`, andra delen: 2.407–2.611

Byggskript: `tools/bygg-fas5-ma1-potensfunktioner-b-2026-12-21.py`. 27 uppgifter är ändrade, och svaren är desamma.

- Mallrubrikerna är ersatta med rubriker för varje uppgift, till exempel ”Arean följer diametern i kvadrat” och
  ”Minustecknet står utanför potensen”. 2.414, 2.416 och 2.455 har fått svarsrad.
- 2.526–2.530 hade samma ledtråd (”Beräkna potensen först och multiplicera sedan med koefficienten.”); nu har alla
  egna.
- 2.413 och 2.416 var svåra att läsa (”När \(x\) multipliceras med 1,5 är det ursprungliga värdet på \(y\) 20”).
  Nu står först \(y\)-värdet och sedan förändringen, som i 2.415.
- 2.455 hade decimalkomma utan `{,}` i formlerna. Gulliveruppgiften 2.546 har ett facit per del.
- 2.600 lämnades orörd, eftersom facit bestämdes vid felrapporten 2026-12-11 (`felrapporter-2026-12-11-0756.test.js`
  kräver formeln i rubriken och en kontroll i grafen).

Kontroller:
- `kg-fler.cjs` gav 0 fel (27 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Området `potensfunktioner` (54 uppgifter, 53 ändrade) är nu klart.

Nästa: `jamfora_modeller` (64 uppgifter), se nedan.

## `jamfora_modeller`, första delen: 2.11–2.349

Byggskript: `tools/bygg-fas5-ma1-jamfora-modeller-a-2026-12-21.py`. Alla 22 uppgifter är ändrade, och svaren är
desamma.

- Facit med ”Steg 1:”, \(\Rightarrow\)-kedjor och utan rubriker är nu steglistor. I 2.200, 2.202 och 2.244 stod
  svaret i fetstil mitt i facit utan ”Svar:”, och 2.203 och 2.347–2.349 saknade svarsrad.
- Delkorten i 2.43, 2.44, 2.204 och 2.257 hade samma ledtråd och facit utan rubriker. Alla har nu egna.
- 2.200 visar prövningen i en tabell (\(x\), \(2^x\), \(x^3\)) och har GeoGebra som alternativ.
- 2.200, 2.244, 2.341 (även ett alternativ) och 2.345 hade `&gt;` eller `&lt;` i formlerna; nu `\gt` och `\lt`.
  2.44 skrev \(s\propto v^2\), som inte ingår i Ma1a; nu \(s=k\cdot v^2\).

Kontroller:
- `kg-fler.cjs` gav 0 fel (33 kort).
- Alla kort visades på mobil och dator. Två rader (2.43 b och 2.202) var för breda på mobil och delades.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom (`ma1-dolda-omdomen-2026-11-02.test.js` fallerade redan före). Det nya testblocket
  fallerar på den gamla versionen.

Nästa: `jamfora_modeller`, andra delen (2.532–2.544 och 6.06–6.41, 19 uppgifter), se nedan.

## `jamfora_modeller`, andra delen: 2.532–2.544 och 6.06–6.41

Byggskript: `tools/bygg-fas5-ma1-jamfora-modeller-b-2026-12-21.py`. Alla 19 uppgifter är ändrade, och svaren är
desamma.

- 2.532–2.537 hade samma ledtråd, och 2.538–2.540 och 2.541–2.543 hade samma ledtråd tre och tre. Alla har nu egna.
- I 2.538–2.540 stod ”k r” inne i formeln och metodetiketten ”A:” i facit. 2.541–2.543 hade båda modellerna på en rad
  med `\qquad`; nu en rad per modell.
- Flervalen 2.532–2.537 och 6.27 förklarar varför de andra alternativen är fel.
- 6.27 sa att modellen ”extrapoleras”. Ordet används inte (användarbeslut 2026-10-22); facit räknar i stället ut
  höjden efter 100 och 300 år.
- 6.07 saknade svarsrad, och 6.25 och 6.41 har ett facit per del.
- \(x\) och \(y\) i löptext är matematik (2.532, 2.533, 2.541–2.544). `ma1-dolda-modeller-2026-11-02.test.js`
  krävde texten ”x antalet år” ordagrant; testet godtar nu också \(x\) som formel.

Kontroller:
- `kg-fler.cjs` gav 0 fel (21 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Nästa: `jamfora_modeller`, tredje delen (6.53–6.62, 6.83–6.92, 6.133, 6.140 och 8.19, 23 uppgifter), se nedan.

## `jamfora_modeller`, tredje delen: 6.53–6.140 och 8.19

Byggskript: `tools/bygg-fas5-ma1-jamfora-modeller-c-2026-12-21.py`. Alla 23 uppgifter är ändrade, och svaren är
desamma.

- Ordet extrapolation är borta (användarbeslut 2026-10-22). I 6.59 säger det rätta alternativet nu att temperaturen
  kan följa ett annat mönster senare på dagen, så att modellen är osäker långt utanför de tre timmar då den mättes;
  facit visar \(T(24)=68\). Ledtrådarna i 6.60 och 6.84 är omskrivna på samma sätt.
- Olikheten i 6.88 löses grafiskt: parabeln \(x(40-2x)\) och den streckade linjen \(y=150\) skär varandra i
  \(x=5\) och \(x=15\). pq-formeln på \(x^2-20x+75=0\) står som alternativ.
- 6.58 har ett alternativ med GeoGebra (\(x\approx13{,}2\)) efter prövningen.
- Tabellen i 8.19 har klassen `data`, som de andra värdetabellerna.
- Flervalen förklarar varför de andra alternativen är fel, och mallrubriker är utbytta mot rubriker för uppgiften.
- Två rader var bredare än mobilskärmen (P(13) och P(14) i 6.58 och differenserna i 8.19). Båda är delade.

Kontroller:
- `kg-fler.cjs` gav 0 fel (30 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma1-sviten går igenom. Det nya testblocket fallerar på den gamla versionen.

Området `jamfora_modeller` (64 uppgifter) är nu klart, och därmed hela kapitel 2. Alla områden i Ma1a är genomlästa
en gång.

Nästa: Ma2c i `uppgifterma2.js`, område för område i planeringens ordning, enligt samma arbetssätt.
