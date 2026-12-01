# Uppföljning av Carolin Brinks rapporter i Uppgiftslabbet, 2026-12-01

Användaren: ”i rapporterna … var det många fel som finns i fler frågor. Är det genomgånget ordentligt i fler frågor
på området? t.ex. miniräknare och tydligare linjer i rutnät?” Svaret var nej, eftersom bara de rapporterade uppgifterna
och de elva graferna från samma generator som 2.06 var åtgärdade (`FELRAPPORTER_2026-12-01_0848.md`). Hela Ma2
söktes igenom efter samma fel, och användaren godkände åtgärderna (”ja”), även Fy1:s rutnät.

## Rutnät som syns vid kopiering (2.06)

`tools/rutnat-morkare-2026-12-01.py`: i varje figur räknas ett ljust streck (alla färgkanaler ≥ 0xD0) som rutnät när
samma färg förekommer minst åtta gånger som `<line>` eller rak `<path>`. Rutnätet får #A29EA8 med bredden 1,2. Har en
figur två rutnätsfärger får den ljusaste (stödlinjerna) #BDB9C2 med bredden 1. Inget annat än streckfärg och
streckbredd ändras, vilket skriptet kontrollerar mot den tolkade banken.

- Ma2: 451 figurer i 368 uppgifter (uppgiftstext, delkort och facit), ett tiotal generatorer.
- Fy1: 1 009 figurer i 342 uppgifter.
- Stickprov med två figurer per rutnätsfärg (46 grupper) är renderade före och efter: rutnätet syns, kurvor, axlar
  och etiketter är fortfarande starkast.
- `ma2-kap3-overlapp-2026-10-27.test.js` bortser från rutnät; de nya färgerna räknas fortfarande som rutnät.

## Prickar på punkter som eleven ska läsa av (2.06)

`tools/grafprickar-2026-12-01.py` tar bort prickar och punktetiketter (T, V, A, B, C, koordinater) i 2.140, 2.141,
2.142, 2.144, 2.146, 2.273, 2.305–2.313 och 2.507 (nollställen, vertex, skärningar) och i exponentialgraferna 2.12,
2.248, 2.361 och 2.363 (startvärde och funktionsvärden; i 2.361 stod svaret (0,2) utskrivet). Kurvetiketter står
kvar. 2.259 har samma figur som 2.311 men punkterna är givna i texten och behåller prickarna, liksom 2.90, 2.615,
2.620 och 2.621.

- 2.308 hade inga tal på axlarna utom nollställena −1 och 5 (svaret). Nu har x-axeln −3 … 7 och y-axeln −8 … 8 (vartannat),
  och facit säger ”Grafen skär y-axeln i (0,5)” i stället för ”Den markerade punkten …”.
- `svg-etikettkant-2026-11-27.json` har inte längre 2.361 (0,2).

## Miniräknare vid ren grafavläsning (2.06, 2.83, 2.107)

Bedömt uppgift för uppgift i graf- och ekvationssystemsområdena. `miniräknare: false` för ren avläsning och tolkning
av en given graf med högst ett enkelt räknesteg i heltal, 73 uppgifter: 1.28, 1.55, 1.107, 1.129, 1.206, 1.216,
1.224, 1.226, 1.228, 1.231, 1.303–1.305, 1.675–1.683, 1.983–1.987, 1.989, 1.990, 1.992, 2.12, 2.47, 2.52, 2.86,
2.105, 2.140–2.142, 2.144–2.146, 2.244, 2.248, 2.260, 2.273, 2.305–2.313, 2.325, 2.331, 2.332, 2.359–2.361, 2.363,
2.364, 2.506, 2.507, 2.540, 2.541, 2.554, 2.571, 2.580, 2.694, 2.779, 2.783 och 6.03. 1.28, 1.107, 1.129 och 1.226
hade dessutom GeoGebra för att läsa av en färdig figur; det är borttaget (verktygsregeln punkt 4).

Miniräknaren står kvar i algebraiska flerstegsproblem (1.329, 2.239, 2.259, 2.327, 2.734, 2.736, 2.740, 2.90) och
när decimaler eller potenser ska räknas (2.747, 2.751, 2.1223, 2.1224, 2.1226, 2.1227), enligt regeln 2026-10-14
att miniräknare får tillåtas när den inte tar bort det som prövas. Beslutet ersätter raden ”Avläsningskort får
miniräknare” (FELMONSTER, 2026-10) för ren grafavläsning.

## pq-formeln utan miniräknare (2.315)

2.1066 \(x^2-6x+1\) → \(x^2-6x+5\) (nollställen 1 och 5, symmetrilinjen fortfarande \(x=3\)) och 2.1067
\(x^2+8x+10\) → \(x^2+8x+12\) (nollställen −6 och −2, minsta värde \(f(-4)=-4\), facit och `rättSvar` ändrade).
Övriga uppgifter utan miniräknare där pq-formeln ger rötter ska ha exakta rötter eller gäller kvadratkomplettering och
är oförändrade.

## Nivå på lådagram (4.2036, 4.2040)

4.272 (”Vilket lådagram hör till datamaterialet?”) är samma typ som 4.2040 och är nu E, 1/0/0, träningsnivå 2. 4.274
(vilka mått ändras när största värdet rättas) är ett resonemang av samma slag som C-uppgiften 4.2084 och står kvar
som C. Övriga cirka 20 C- och A-uppgifter om lådagram är jämförelser och resonemang och är oförändrade.

## Kontroller

Kunskapsgymmets rättning och facitkontroll för 30 berörda kort, testsviten (inga nya fel; tre tester anpassade med
kommentar: `ma2-omgang-2` för 2.1067, `kvalitetsrapport-2026-11-27b` för 2.361 och `ma2-kap3-overlapp` för
rutnätsfärgerna), validatorn oförändrad. Skydd: `tools/felrapporter-ul-2026-12-01-uppfoljning.test.js`.
