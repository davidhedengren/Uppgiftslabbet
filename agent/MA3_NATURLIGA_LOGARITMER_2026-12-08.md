# Ma3c/Ma3b naturliga logaritmer – påfyllnad och språk (2026-12-08)

Omgång 19 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `naturliga_logaritmer` (kap 2, kurs 1b och 1c) hade 50 kort i ett enda delmoment: 13 på nivå 1, 17 på nivå 2,
17 på nivå 3 och 1 på nivå 4 (plus 2.16 och 2.816 på nivå 5). Nivå 2 bestod till stor del av ekvationer av typen
\(C\cdot e^{kx}=d\). Efter omgången har området 82 kort (25 / 28 / 22 / 5 och två på nivå 5) i tre delmoment.

## Nya kort 2.1506–2.1537 (32 st)

Byggskript: `tools/bygg-ma3-naturliga-logaritmer-2026-12-08.py` (tillagd `ma3 naturliga_logaritmer 2026-12-08`).
Exakta svar (ln 7, 3/ln 2, e² − 3 …) rättas som uttryck med kgInstruktion ”Svara exakt.”. Räknare bara på
tillämpningarna där svaret är ett närmevärde.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | läsa av ln 5 i grafen, e^(ln 5) + ln(e²), ln x = −1, e^(x−1) = 1, mellan vilka heltal ln 10 ligger (flerval), e^(3x) = e^12, lösningen till eˣ = 6 (flerval), 5eˣ = 35, ln 24 − ln 3, ln 8 ur ln 2 ≈ 0,693, ln(5x) (flerval), e^(2 ln 3) |
| 2 | 11 | läkemedel 40 → 10 mg, e^(2x) = 3eˣ, 2ˣ = e³, kapitalet fördubblas, ln(e²x) − ln x, 2 ln 3 + ln 5 − ln 15, ln x + ln 4 = ln 20, 2 ln x = ln 49 (negativ rot stryks), ln(2x − 1) = 0, ln(x + 3) = 2, spegling av eˣ i y = x (graf, flerval) |
| 3 | 5 | halveringstid, soppa som svalnar, ränta 3 % tills kapitalet ökat med 50 %, ämnet A dubbelt så stort som B, ln(x + 4) − ln x = ln 3 |
| 4 | 4 | 2ˣ = 3^(x−1), eˣ + 2e^(−x) = 3 (två lösningar, pq-formeln), e^(kx) genom (4, 10) och f(x) = 100, ln x + ln(x + 5) = 2 ln 6 (pq-formeln, negativ rot stryks) |

Delmoment: Naturliga logaritmer och ekvationer 14 (det befintliga), Logaritmlagarna 10 och ln x som invers till e^x 8
(nya). De äldre 50 korten står kvar i det första delmomentet. Två kort har graf. Inga svar krockar med nivå 3-korten
i `ma3-niva3-tunna`.

Granskning: alla kort lästes i den renderade vyn (fråga, figur, ledtråd och facit). I speglingsfiguren (2.1528)
flyttades etiketterna ”y = eˣ” och ”y = x” bort från linjerna. Två ledtrådar var för korta och förlängdes.

## Språk i äldre kort (2 uppgiftstexter, 7 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_naturliga_logaritmer_2026-12-08.py` och
`tools/sprak/led/ma3c_naturliga_logaritmer_2026-12-08.py`. Svaren är oförändrade.

- 2.144 skriver \(t\) i LaTeX. 2.149 får ”kr, där \(t\) är tiden i år” och frågan i ett eget stycke.
- Tre långa mallfraser (”Först när exponentialtermen är ensam är logaritmeringen enkel att följa …”, ”Målet är först
  att isolera exponentialtermen …”, ”… Logaritmen är alltså verktyget …”) i 2.44, 2.48 och 2.52 byts mot korta
  ledtrådar för varje uppgift.
- 2.144, 2.149 och 2.234 hade samma mallar om att lösa ekvationer, fast uppgifterna gäller tillväxthastighet
  (derivata). Nu pekar ledtrådarna på \(N^{\prime}(3)\), \(V^{\prime}(5)\) och \(N^{\prime}(4)\).
- 2.16 (nivå 5) hade en allmän uppräkning av logaritmlagarna. Nu säger ledtråden att man ska logaritmera och införa
  \(t=\ln x\).

Lämnat orört: 2.144, 2.149 och 2.234 handlar om derivatan av aˣ och passar bättre i `derivata_a_x`. De flyttas inte
utan beslut, eftersom elevernas resultat hör till området.

## Test

`tools/ma3-naturliga-logaritmer-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit och
ledtrådar, räknar om talsvaren, sätter in uttryckssvaren i ekvationerna och låser språkändringarna. Kunskapsgymmet
har ett test för självrättningen av talsvaren.
