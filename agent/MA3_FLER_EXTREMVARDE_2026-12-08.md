# Ma3c optimering (fler_extremvarde): påfyllnad och språk (2026-12-08)

Omgång 27 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `fler_extremvarde` (kap 3, kurs 1b och 1c) hade 62 kort: 3 på nivå 1, 29 på nivå 2, 11 på nivå 3, 14 på
nivå 4 och 5 på nivå 5. Nivå 2 var till stor del samma mall, ”… modelleras av f(x) = −ax² + bx + c. Bestäm det x-värde
som ger störst …”, och nästan inget kort tränade grundbegreppen (teckentabell, andraderivatan, ändpunkter). Efter
omgången har området 94 kort (15 / 40 / 16 / 18 och 5 på nivå 5).

## Nya kort 3.1497–3.1528 (32 st)

Byggskript: `tools/bygg-ma3-fler-extremvarde-2026-12-08.py` (tillagd `ma3 fler_extremvarde 2026-12-08`).

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | V′(x) = 60 − 4x (bullar), vinst avläst i graf, flerval teckenbyte + till −, teckentabell, K′(x) = 2x − 40, T(t) = −(t − 4)² + 25, flerval f′(5) = 0 och f″(5) = −2, växande funktion på ett slutet intervall, intäkt med given derivata, rektangelarea med given derivata, kostnad per enhet avläst i graf, flerval vilka x som undersöks på ett intervall |
| 2 | 11 | största vinst, bollens högsta höjd (21,1 m), biograf N(p) = 600 − 2p, största värde i en ändpunkt, minsta värde av x³ − 3x på [−2, 3], hage mot husvägg, lägsta kostnad, busspris med höjningar, läkemedelskoncentration, flerval terrasspunkt i x³, största produkt med x + 4y = 40 |
| 3 | 5 | öppen låda av 24 × 24-plåt (pq-formeln), hage i två delar, teaterbiljetter med höjningar, närmaste punkt på y = 2x, största värde i en ändpunkt för en tredjegradsfunktion |
| 4 | 4 | lägsta kostnad per enhet (negativ exponent), parametern a när minimipunkten är känd, rektangel under y = 12 − x² (figur), produktionsgräns som flyttar maximum till ändpunkten |

Delmoment: Ekonomisk optimering 13 och Optimering i givna modeller 19. Tre kort har graf eller figur och ett har en
teckentabell.

Granskning: alla 32 kort renderades och lästes (fråga, figur, ledtråd och facit). Två frågor hade x som vanlig text
och fick LaTeX, y-axelns 12 i rektangelfiguren krockade med parabelns topp och togs bort, en rubrik (”Multiplicera ut”)
var för allmän och en ledtråd för kort. Inga av de nya nivå 3-svaren krockar med låsta kort.

## Språk i äldre kort (9 uppgiftstexter, 14 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_fler_extremvarde_2026-12-08.py` och
`tools/sprak/led/ma3c_fler_extremvarde_2026-12-08.py`. Svaren är oförändrade.

- 3.98: ”Bestäm med derivata vilket x-värde …” blir två korta frågor.
- 3.129: ”med en viss fast omkrets kan beskrivas av” blir ”har omkretsen 52 cm. Om den ena sidan är x cm är arean”.
- 3.161: ”diskutera om modellen rimligen kan användas för alla x” blir ”Kan modellen gälla för alla x? Motivera.”
- 3.68: ”överstiger K₂(x) värdet på K₁(x) med så mycket som möjligt” blir ”är skillnaden K₂(x) − K₁(x) så stor som möjligt”.
- 3.276: ”Antag att det större talet skrivs först i differensen.” blir en mening om vad som multipliceras.
- 3.383: metodinstruktionen blir ”Motivera med en teckentabell.” 3.460: ”med två decimaler” flyttas till `kgInstruktion`.
- 3.821: ”x-värde” i LaTeX. 3.400: ”modellerar den genomsnittliga kostnaden per producerad enhet” blir vardagligare.
- 14 ledtrådar: 3.161:s långa mall med stavfelet ”nollna”, 3.157:s allmänna text om optimeringslösningar, fyra
  ”… är redan given” och x, T(t), C(t) och t = 0 som vanlig text.

## Test

`tools/ma3-fler-extremvarde-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit,
ledtrådar och flervalskommentarer, räknar om alla svar genom att söka största och minsta värde numeriskt och låser
språkändringarna. Kunskapsgymmet har ett test för självrättningen.
