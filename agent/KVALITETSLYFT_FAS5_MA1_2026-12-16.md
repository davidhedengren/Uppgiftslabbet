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
