# Ma3c/Ma3b rationella ekvationer: påfyllnad och språk (2026-12-08)

Omgång 24 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `rationella_ekvationer` (kap 1, kurs 1b och 1c) hade 58 kort: 6 på nivå 1, 22 på nivå 2, 16 på nivå 3,
10 på nivå 4 och 4 på nivå 5. Flera nivå 1–2-kort var samma sak med nya tal (”En modell ges av K(x) = 20/(x + 2).
Bestäm K(2).”). Efter omgången har området 90 kort (18 / 33 / 21 / 14 och 4 på nivå 5).

## Nya kort 1.1464–1.1495 (32 st)

Byggskript: `tools/bygg-ma3-rationella-ekvationer-2026-12-08.py` (tillagd `ma3 rationella_ekvationer 2026-12-08`).
Inga kort kräver räknare. Ordet ”förbjuden” används inte (felrapport Ma3 1.28); facit skriver ”inte definierat” och
”förkastas”.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | 6/x = 3, 10/(x − 3) = 5, två bråk som är 0, var ett uttryck inte är definierat (ett och två x), läsa av lösningen i en graf, flerval pröva vilket tal som är lösning, restid 120/v, bussresa, del av staket per timme, medelkostnad M(10) |
| 2 | 11 | korsmultiplikation där x² tar ut varandra, 1/x + 1/(2x) = 1/4, x + 6/x = 5 (pq), flerval ekvation som saknar lösning, flerval vilken ekvation man får efter multiplikation, 3/(x + 1) = x − 1, två lösningar ur graf, saftblandning, båt mot strömmen, två skrivare, medelkostnad 50 kr |
| 3 | 5 | gemensam nämnare x² − 4, en kandidat som förkastas, mer saft till 40 %, medelfart fram och tillbaka, ett tal och dess inverterade värde |
| 4 | 4 | a så att ekvationen saknar lösning, gemensam nämnare med en rot som förkastas, två rör som fyller en pool, alla k som ger exakt en lösning (dubbelrot eller roten x = 0) |

Delmoment: Lösa rationella ekvationer 18 och Rationella uttryck i problemlösning 14. Två kort har graf.

Granskning: figurkorten och flera textkort renderades och lästes (fråga, figur, ledtråd och facit). Kortet med k/x = x − 2
var först byggt med bara k = −1. k = 0 ger också exakt en lösning (roten x = 0 förkastas och x = 2 blir kvar), så
kortet frågar nu efter alla k och har mängdsvaret −1 och 0. Graferna provtogs exakt i asymptoten, så funktionerna
skyddas mot division med noll.

Ändrat före push: fyra svar krockade med de listade nivå 3-korten i `ma3-niva3-tunna` (1.992 = −3 och 1.993 = 10).
Båten kör nu 30 km (v = 12 km/h), a-kortet har (x + a)/(x − 4) = 3 (a = −4), kortet med gemensam nämnare x² − 1 har
högerledet 10/(x² − 1) (x = −4, x = 1 förkastas) och poolen har skillnaden 6 h och 4 h tillsammans (6 h, x = −4
förkastas). Fyra allmänna rubriker (”Beräkna”, ”Multiplicera ut”, ”Svar”, ”Förenkla”) skrevs om så att de säger vad
som görs. Korten renderades och lästes igen efter ändringen.

## Språk i äldre kort (12 uppgiftstexter, 23 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_rationella_ekvationer_2026-12-08.py` och
`tools/sprak/led/ma3c_rationella_ekvationer_2026-12-08.py`. Svaren är oförändrade.

- 1.120, 1.123, 1.126: ”Lös ekvationen och kontrollera att lösningen är tillåten:” blir ”Lös ekvationen”. 1.129 slutade
  med ”Värdet x = −1 är inte tillåtet.”, som togs bort.
- 1.153 och 1.207: ”som dessutom är tillåten” / ”exakt en tillåten reell lösning” blir ”exakt en lösning”. 1.207 frågade
  efter ”vilket värde” fast facit har två (a = −2 och a = −9/4) och frågar nu efter ”vilka värden”.
- 1.492, 1.509, 1.510, 1.557, 1.558: ”En (kostnads)modell ges av” blir ”För funktionen K gäller att”.
- 1.256: ”Zooma kring x = 2” blir ”Undersök graferna nära x = 2”.
- 23 ledtrådar: sju hade mallen ”Definitionsmängden hör till det ursprungliga uttrycket …” (ibland med ”Tänk så här:”
  eller ”Viktigt steg:” först), och många hade ”förbjudna värden”. 1.292 saknar nämnare med x men fick ändå den
  ledtråden. 1.147 hade ”alltså” och gav svaret.

Lämnat orört: facit i äldre kort skriver fortfarande ”förbjudna värden” på flera ställen. Facit skrivs om område för
område enligt FACITMALL och ingår inte i den här omgången.

## Test

`tools/ma3-rationella-ekvationer-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit,
ledtrådar och flervalskommentarer, räknar om alla svar genom insättning och låser språkändringarna i hela området.
Kunskapsgymmet har ett test för självrättningen.
