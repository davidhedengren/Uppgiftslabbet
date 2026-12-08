# Ma2 symmetrilinje och extrempunkt: påfyllnad och språkgranskning 2026-12-08

Detta är omgång 5 i den löpande Ma2-påfyllnaden (se `agent/MA2_NOLLPRODUKT_2026-12-08.md`). Området
`symmetrilinje_extrempunkt` hade 37 kort, nästan alla utan figur, och flera ställde samma fråga. Nu finns 32 nya kort,
2.1454–2.1485, med `tillagd` ”ma2 symmetrilinje 2026-12-08”, för kurs 2a, 2b och 2c. Efter omgången har området 69 kort.
Sju av de nya korten har en graf eller en figur och ett har en tabell.

- Byggskript: `tools/bygg-ma2-symmetrilinje-2026-12-08.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-symmetrilinje-2026-12-08.test.js` i båda repona. Uppgiftslabbets test räknar om extrempunkterna
  genom att söka i ett tätt rutnät. Kunskapsgymmets test rättar talsvar med och utan enhet (m, cm², m², kr),
  koordinater och ett formelsvar.

| Nivå | Extrempunkt från funktionsformel (17) | Extrempunkt från nollställen (15) |
|---|---|---|
| 1 | minimipunkt ur \((x-5)^2+1\), högsta punkt ur \(6-(x+1)^2\), symmetrilinje ur \(x^2+14x-1\), största eller minsta värde för \(5-2x^2\) (flerval), kast \(h(t)=21-5(t-2)^2\), minimipunkt ur \((x+4)^2\), minimipunkt ur graf till \(x^2+4x\) | symmetrilinje ur graf, ur \(f(1)=f(9)\), ur två punkter på samma höjd i en graf, \(y\)-axeln som symmetrilinje (flerval), minsta värde ur tabell |
| 2 | minsta värde för \(x^2+2x+9\), maximipunkt för \(-x^2+6x-4\), minimipunkt för \(2x^2-8x+1\), \(b\) ur symmetrilinjen i en graf, största vinst, minimipunkt på \(y\)-axeln (flerval) | minsta värde för \((x+3)(x-5)\), största värde för \(-2(x-1)(x-7)\), rektangel med omkretsen 20 cm, minimipunkt ur \(f(0)=f(6)\) och minsta värdet |
| 3 | minsta värde när symmetrilinjen är given, \(c\) så att minsta värdet blir 3 | fotboll (höjdaxeln utan skala), minsta värde ur nollställen och \(f(0)\), hage mot en vägg |
| 4 | \(c\) så att grafen nuddar \(x\)-axeln | \(f(x)\) ur minsta värdet och \(f(-1)=f(5)\), biljettpris som ger störst intäkt |
| 5 | två tal med summan 10, minsta summa av kvadraterna | \(b\) när triangeln under \(x^2+bx\) har arean 27 |

Inget kort kräver miniräknare. Varje facit har en rubrik med en formel eller ett samband och en svarsrad. Symmetrilinjen
bestäms med nollställenas mittpunkt eller \(x=-\frac p2\), aldrig med \(-\frac{b}{2a}\).

## Äldre kort i området

- **2.157, 2.247, 2.319, 2.547, 2.566 och 2.1065** började med ”Funktionen \(f\) ges av \(f(x)=…\)”. Nu står det
  ”Funktionen är \(f(x)=…\)”, även i `spelIntro` för 2.319.
- **2.317** (”Dessutom gäller att f(0) = 5 och f(4) = 5”) skrivs nu ”…, och \(f(0)=f(4)=5\)”. **2.504** har inte
  längre ”dessutom”. **2.505** säger nu ”Grafen går genom punkterna \((1,\ 7)\) och \((2,\ 0)\).”
- **17 ledtrådar** är omskrivna, se `tools/sprak/led/ma2_symmetrilinje_2026-12-08.py`. 2.247 och 2.319 hänvisade till
  \(-b/(2a)\), som hör till abc-formeln. Kursen använder pq-formeln, så de pekar nu på \(x=-\frac p2\) eller på att bryta
  ut koefficienten. 2.548, 2.565 och 2.612 hade nästan samma ledtråd, och många skrev \(x\) och \(f(0)\) utan LaTeX.

Svaren i de äldre korten är oförändrade. 2.565 och 2.612 är i stort sett samma uppgift (nollställena 1 och 7, svaret 4).
De står kvar, eftersom inga uppgifter tas bort utan uttryckligt godkännande.

## Kontroll

- Alla svar räknas om i skriptet och i testet. Hjälpmodulen stoppade en krock: \(b=-4\) i 2.1472 fanns redan som svar i
  2.1067, så grafen ändrades till symmetrilinjen \(x=5\) och \(b=-10\).
- Regelkontrollen gav inga fynd.
- Fråga, ledtråd och facit är renderade och lästa för alla 32 kort. Efter renderingen flyttades punkterna \(A\) och
  \(B\) i 2.1461 upp från \(x\)-axeln, så att siffrorna 4 och 16 syns. Fotbollsfiguren i 2.1477 fick en höjdaxel utan
  skala, eftersom svaret annars kunde läsas av direkt.
- De Ma2-tester som faller gjorde det redan före omgångarna.
