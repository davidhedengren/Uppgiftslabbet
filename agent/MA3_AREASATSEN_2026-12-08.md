# Ma3c areasatsen – påfyllnad och språk (2026-12-08)

Omgång 18 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `areasatsen` (kap 4, kurs 1c) hade 46 kort: 6 på nivå 1, 21 på nivå 2, 12 på nivå 3 och 6 på nivå 4 (plus
4.609 på nivå 5). Efter omgången har området 78 kort (18 / 32 / 17 / 10 och ett på nivå 5).

## Nya kort 4.763–4.794 (32 st)

Byggskript: `tools/bygg-ma3-areasatsen-2026-12-08.py` (tillagd `ma3 areasatsen 2026-12-08`). Räknare på
de flesta kort. Kort som bara bygger på exakta sinusvärden eller skalning (4.767, 4.769, 4.772, 4.773, 4.783, 4.787,
4.788, 4.790) och flervalet 4.764 har `miniräknare: false`.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | triangel med figur, vilka uppgifter areasatsen kräver (flerval), trubbig vinkel 150°, blomrabatt, båda sidorna fördubblas, liksidig triangel, sin C ur arean, tomt PQR med figur, a, b och C med bokstäver, tygstycke med sin 30°, 30° mot 90°, skylt med trubbig vinkel (figur) |
| 2 | 11 | romb, spetsig vinkel ur arean, sida ur arean, mm till cm², vinkeln mellan sidorna fås via vinkelsumman, fyrhörning ABCD med diagonalen BD (figur), vinkeln ändras från 30° till 60°, höjden från C (figur), trubbig vinkel ur arean, sidorna AB och BC, parallellogrammens vinkel ur arean |
| 3 | 5 | tre sidor (cosinussatsen först), triangeln ADE i ABC (figur), tolvhörning i cirkel, en sida dubbelt så lång som en annan, båda vinklarna ur arean 15√2 |
| 4 | 4 | tredje sidan i två fall (areasatsen och cosinussatsen), fyrhörning med diagonalerna 9 och 12 cm som inte halverar varandra (figur), bisektrisens längd (figur), 100-hörning i enhetscirkeln jämförd med π |

Familjer: Areasatsen 16, Areasatsen i sammansatta figurer och omvända problem 16. Sju kort har figur. Inga svar
krockar med nivå 3-korten i `ma3-niva3-tunna` (4.567–4.572).

Granskning: alla 32 kort renderades och lästes (fråga, figur, ledtråd och facit). Figurerna till 4.780, 4.782,
4.787, 4.792 och 4.793 kontrollerades särskilt: D ligger på 2/5 av AB och E mitt på AC i 4.787, och fyrhörningen
i 4.780 heter ABCD (inte ABDC, som ett utkast hade) så att BD verkligen är en diagonal. Tre allmänna rubriker
(”Sätt in”) byttes mot specifika, och matematik i ledtrådarna skrivs i LaTeX (\(\sin30^\circ\), \(AB\), \(x\)).
Toleransen i 4.794 är 0,0006, så att 3,140 och 3,1395 båda godtas.

## Språk i äldre kort (6 uppgiftstexter, 9 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_areasatsen_2026-12-08.py` och `tools/sprak/led/ma3c_areasatsen_2026-12-08.py`.
Svaren är oförändrade.

- ”mellanliggande vinkel” (4.125, 4.311, 4.129, 4.204, 4.247) blir ”vinkeln mellan dem”, som i lärarens prov.
- ”två sidor 10 cm och 14 cm” (4.129, 4.22) får ”som är”. 4.129 får ”Vinkeln mellan sidorna kan ändras.” som eget
  påstående före frågan.
- Ledtråden ”Använd de två givna sidorna och vinkeln mellan dem i areasatsen. Vinkeln behöver inte vara rät.” stod
  ordagrant i 4.438, 4.450, 4.462 och 4.467. Nu har varje kort en egen ledtråd (trubbig vinkel 120° och 150°, vilka
  sidor som möts i vinkeln).
- 4.125 ”Sätt in dessa direkt i areasatsen” blir en fråga. 4.204 och 4.420 skriver ”vinkeln mellan dem”.
- 4.509 och 4.511 hade ”sin v” i ren text och en ledtråd med ett v som inte fanns i frågan. Nu står \(\sin v\) med en
  förklaring av vad v är.

Lämnat orört: 4.17 och 4.125 är samma uppgift (8 cm, 11 cm, 42°) och 4.292/4.293 har samma ledtråd. Dubbletterna
tas inte bort utan godkännande. ”triangulär gräsmatta” och ”triangulärt segel” är naturlig svenska och står kvar.

## Test

`tools/ma3-areasatsen-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, familjer, regler för facit och ledtrådar,
räknar om alla talsvar från måtten och låser språkändringarna. Kunskapsgymmet har ett test för självrättningen.
