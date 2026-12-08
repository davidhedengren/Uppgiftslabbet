# Ma2 andragradsfunktionens graf: påfyllnad och språkgranskning 2026-12-08

Detta är omgång 3 i den löpande Ma2-påfyllnaden (se `agent/MA2_NOLLPRODUKT_2026-12-08.md`). Området hade 37 kort men
bara 4 på nivå 1, och många var samma fråga (”Bestäm nollställena och symmetrilinjen”). Nu finns 32 nya kort,
2.1390–2.1421, med `tillagd` ”ma2 andragrad graf 2026-12-08”, för kurs 2a, 2b och 2c. Efter omgången har området 69 kort.
31 av de nya korten har en egen graf, och ett har en tabell.

- Byggskript: `tools/bygg-ma2-andragrad-graf-2026-12-08.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-andragrad-graf-2026-12-08.test.js` i båda repona. Kunskapsgymmets test rättar talsvar (även ”x = 4”
  och bråk), ordnade svar och lösningsmängder.

| Nivå | Avläsa egenskaper ur grafen (24) | Bestämma formel från graf (8) |
|---|---|---|
| 1 | nollställen, \(f(0)\), minsta värde, \(f(3)\), maximipunkt, symmetrilinje, tecknet på \(a\) (flerval), antal lösningar till \(f(x)=3\) när linjen nuddar toppen, minimipunkt ur tabell, \(f(x)=0\), växande eller avtagande (flerval), \(f(-2)\) | |
| 2 | \(f(x)=3\) med streckad linje, \(f(x)\lt0\), \(f(x)=g(x)\) med två parabler, \(f(5)\) när bara halva grafen syns, största värde och var det antas, antal nollställen (inga), \(f(x)=-2\) utan ritad linje | \(b\) och \(c\) i \(x^2+bx+c\), \(a\) och \(c\) i \(ax^2+c\), \(a\) i \(a(x+1)(x-3)\) |
| 3 | \(f(x)\gt g(x)\) med parabel och linje, tecknen på \(a\) och \(c\) (flerval) | \(a\), \(b\), \(c\) ur nollställen och maximipunkt, \(a\) ur maximipunkten, \(a\) och \(c\) ur två punkter |
| 4 | \(k\) när linjen \(y=k\) skär grafen i två punkter 6 enheter isär | \(a\), \(b\), \(c\) ur minimipunkt och ett nollställe, dold minimipunkt ur nollställen och en punkt |
| 5 | största area för en triangel med ett hörn på grafen, \(c\) så att minimipunkten ligger 2 från \(x\)-axeln | |

Inget kort kräver miniräknare. Varje facit har en rubrik med en formel eller ett samband och en svarsrad.

## Äldre kort i området

- **2.310** började passivt: ”Grafen till en andragradsfunktion visas.” Nu står det ”Figuren visar grafen till en
  andragradsfunktion.”
- **2.694** hade frågorna före figuren. Figuren står nu först.
- **12 ledtrådar** är omskrivna, se `tools/sprak/led/ma2_andragrad_graf_2026-12-08.py`. 2.142 och 2.244 hade
  ”alltså”, 6.03 hade ”vågräta koordinaten”, och flera skrev x, y, p och q utan LaTeX.

Svaren i de äldre korten är oförändrade.

## Kontroll

- Alla svar räknas om i skriptet och i testet.
- Under bygget stoppade hjälpmodulen två krockar inom omgången: \(f(3)=4\) mot symmetrilinjen \(x=4\), och
  nollställena \(-2\) och \(3\) mot maximipunkten \((-2,\ 3)\). Funktionerna i 2.1393 och 2.1399 ändrades.
- Regelkontroll och granska-uppgifter gav inga fynd.
- Fråga, ledtråd och facit är renderade och lästa för 2.1393, 2.1397, 2.1402, 2.1406, 2.1407, 2.1414, 2.1419 och
  2.1420. Efter renderingen flyttades etiketten f i 2.1414 bort från kurvan.
- De Ma2-tester som faller gjorde det redan före omgångarna.
