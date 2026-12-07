# Ma3c/Ma3b exponentialmodeller – påfyllnad och språk (2026-12-08)

Omgång 11 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `exp_tillampningar` (kap 2, kurs 1b och 1c) hade 57 kort: 4 på nivå 1, 21 på nivå 2. Många kort på nivå
2–3 var långa uppgifter med tre eller fyra delar, och det fanns få korta uppgifter där man bara sätter in i
modellen eller tolkar den.

## Nya kort 2.1378–2.1409 (32 st)

Byggskript: `tools/bygg-ma3-exp-tillampningar-2026-12-08.py` (tillagd `ma3 exp_tillampningar 2026-12-08`).

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | bakterier, största procentökning (flerval), isbit, procent per år ur e^0,04, tekoppens gränsvärde (flerval med graf), tolka V(3) (flerval), befolkning, kaffets starttemperatur, läkemedel, lufttryck, 5 % minskning (flerval), andel kvar |
| 2 | 11 | halveringstid, N′(2), k ur fördubblingstid, två föreningar, k ur 3 % per år, genomsnittlig ökning, soppa till 40 °C, båtens värdeminskning, ljus i sjö, påstående om N′ = 0,3N (flerval), 0,92ᵗ på e-form |
| 3 | 5 | museets besökare ur tabell, linjär prognos med N′(0), avsvalning med okänt k, procent per timme ur halveringstid, när stam A växer snabbare |
| 4 | 4 | tre läkemedelsdoser, tredubblingstid, C ur ökningstakt och procent, kol-14 |

Familjer: Exponentialmodeller med e och ln 25, Derivata i exponentialmodeller 7. Ett kort har graf (axlarna t och T,
rumstemperaturen streckad) och ett har tabell. V(3) avrundas till 115 000 kr (exakt 114 778).

## Språk i äldre kort (16 st)

Skript: `tools/sprak/omskr/ma3c_exp_tillampningar_2026-12-08.py`. Svaren är oförändrade.

- 2.783: ”I modellen behandlas x som en kontinuerlig variabel” borttaget.
- 3.656: ”Svara i individer per år med en decimal” flyttat till `kgInstruktion`. 2.770: ”Välj ett alternativ” borttaget.
- 2.415: ”sammanlagda” → totala. 2.796: ”dessutom” → också.
- 2.164, 2.240, 2.588: ”tillväxthastigheten … per tidsenhet”, ”den momentana tillväxthastigheten” → ”När ökar …”, ”Hur snabbt ökar …”.
- 2.721: ”Ett sönderfall beskrivs av” → mängden av ett radioaktivt ämne. 2.720: ”Antalet gram av ett ämne” → massan.
- 2.544: ”då de är exakt 6 år” → ”när han är 6 år” (”exakt” stängde av den fria avrundningen).
- 2.798: definitionen av ”minskar snabbare” skriven som vanlig mening. 2.785: ”eleven” → Siri. 2.258, 2.528, 2.537: småändringar.

## Kontroller

- `faltkoll.py`: avvikelser 0; `node --check`; regelkoll inga fynd; `facit-rubriker` och `ma3-niva3-tunna` gröna;
  granska-uppgifter ger inga fynd för korten.
- Facit och ledtrådar renderade och lästa för grafkortet, flervalen och nivå 3–4.
- Tester: `tools/ma3-exp-tillampningar-2026-12-08.test.js` (räknar om alla svar) och Kunskapsgymmets
  `tools/ma3-exp-tillampningar-2026-12-08.test.js` (rättning med/utan enhet, felräkningar nekas, flerval).
