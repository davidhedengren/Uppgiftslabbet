# Ma3c derivatan av potensfunktioner (derivata_potens): påfyllnad och språk (2026-12-08)

Omgång 28 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `derivata_potens` (kap 2, kurs 1b och 1c) hade 78 kort: 2 på nivå 1, 50 på nivå 2, 25 på nivå 3 och 1 på
nivå 4. Nivå 2 var till stor del ”Derivera …” med polynom, och 28 kort hade samma tre mallar som ledtråd. Efter
omgången har området 110 kort (14 / 61 / 30 / 5).

## Nya kort 2.1538–2.1569 (32 st)

Byggskript: `tools/bygg-ma3-derivata-potens-2026-12-08.py` (tillagd `ma3 derivata_potens 2026-12-08`).
Uttryckssvar har `svarstyp: uttryck` och en `kgInstruktion` med ett exempel.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | flerval 1/x³ som potens, flerval kubikrot som potens, derivera x⁻², f′(4) för 4√x, f′(2) för 8/x, tangentens lutning i figur (4/x), flerval derivatan av x^(1/3), sträcka 6√t, flerval funktion med derivatan −1/x², 5/x² på formen axⁿ, f′(1) för x⁻³, n ur derivatan 5x⁴ |
| 2 | 11 | f′(2) för x² + 2/x, f′(x) = 0 för 6√x − x, lutningen −4 på 1/x, tangentens ekvation till √x, derivera (x² + 3)/x, f′(8) för kubikrot, kostnad per enhet K′(10), flerval hur lutningen hos √x ändras, parametern a, f′(4) för x√x, punkt på 4/x med lutningen −4 |
| 3 | 5 | tangent till √x som skär y-axeln i 3, lägsta kostnad per enhet, f′(4) = f(4), samma lutning för 4√x och −16/x, f′(4) för 1/√x |
| 4 | 4 | låda utan lock med minsta area, a och b i a√x + bx, kortaste avstånd från origo till y = 1/x, minimivärde med parameter |

Delmoment: Negativa exponenter 13, Rötter och bråkexponenter 12 och Potensderivata – samband och parametrar 7. Ett
kort har figur.

Granskning: alla nya kort renderades och lästes (fråga, figur, ledtråd och facit). En ledtråd var för kort och
skrevs om. Svaren 1/12 och −1/16 godtas i bråkform och med decimaler (`kgInstruktion`).

## Språk i äldre kort (26 uppgiftstexter, 34 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_derivata_potens_2026-12-08.py` och
`tools/sprak/led/ma3c_derivata_potens_2026-12-08.py`. Svaren är oförändrade.

- 2.10, 2.393, 2.394 och 2.395 hade ledtråden ”Skriv gärna om uttrycket med potenser först.” i frågan.
- 2.1221 och 2.1231 hade tabeller (”Villkor | Värde”, ”Storhet | Enhet”) som blir meningar.
- 2.1221–2.1240 skrev x, a, b, c, k, n och villkor som x > 0 och x = 2 som vanlig text. Varje fråga står nu i ett
  eget stycke. 2.1239 hade ”ges av” och ”ange alla svar exakt”, 2.1226 ”Vilket påstående med motivering är korrekt?”.
- 2.740 och 2.744: ”x-värde” och ”x < 0” i LaTeX.
- `kgInstruktion` i 2.1231, 2.1232, 2.1233 och 2.1236 hade ”Avrunda …” eller ”Svara exakt.” fast svaren är exakta.
- 34 ledtrådar: tre mallar (”Tänk så här: Det centrala steget är potensregeln …”, ”Använd potensregeln term för term:
  exponenten flyttas fram som faktor …”, ”Varje term deriveras för sig …”) i 28 kort, x som vanlig text i fem och en
  för kort ledtråd i 2.566.

## Test

`tools/ma3-derivata-potens-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit,
ledtrådar och flervalskommentarer, räknar om alla svar med numerisk derivata och låser språkändringarna. Kunskapsgymmet
har ett test för självrättningen.
