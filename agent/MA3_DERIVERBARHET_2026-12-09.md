# Ma3c deriverbarhet: påfyllnad (2026-12-09)

Det här är omgång 31 i den löpande Ma3c-påfyllnaden. Uppdraget kom från användaren 2026-12-09: ”Fortsätt lägg till mängdträning i ma3c, på alla nivåer.”

## Läge före

Området hade 59 kort, fördelade på nivå 1–5 som 18/20/16/4/1. Det var näst tunnast efter derivata_polynom (omgång 30). Nivå 4 och 5 hade nästan inga kort.

## Nya kort 3.1529–3.1560 (32 st)

Korten byggs av `tools/bygg-ma3-deriverbarhet-2026-12-09.py`, med `tillagd: ma3 deriverbarhet 2026-12-09`. De gäller kurs 1b och 1c, utom 3.1548 som har absolutbelopp och därför bara gäller 1c. Inget kort kräver miniräknare.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 11 | bruten graf i tre delar (f′ på två ställen och hörnet), parkeringsavgift K′(3), drönarens hörn (mängd), styckvis f′(−2), två derivator i delar, c för sammanhängande graf, vandringsled h′(6), differenskvoter i tabell (flerval), f′ i ett hörn (flerval), mobilens laddning B′(10), hörn eller hopp (flerval) |
| 2 | 10 | k för deriverbarhet, a för kontinuitet med följdfråga, bilens fart vid två tider, fällan ”samma lutning men hopp” (flerval), k i kx², a i båda formlerna, marginalskatt S′(x), kontinuerlig och deriverbar (flerval), \|2x − 6\| i två delar, f′ på båda sidor och i skarven |
| 3 | 6 | vilken funktion är deriverbar (flerval), f′(1) i skarven, a och b, tågets fart i skarven (flerval), tangentlinje k och m, differenskvoten vid ett hopp (flerval) |
| 4 | 5 | a och b för x³ + ax och bx², skateramp med inget knyck (figur), okänd skarv x = a, ax² + b och 4/x, e^(2x) och x² + ax + b |

Fördelning på delmoment: Deriverbarhet 22 och Deriverbarhet i grafer, tabeller och tillämpningar 10. Efter omgången har området 91 kort (29/30/22/9/1).

Fem kort har figurer, en tabell finns i 3.1536 och sju kort är flerval.

## Granskning

Alla 32 kort renderades och lästes: fråga, figur, ledtråd, flervalskommentarer och facit. Granskningen ledde till följande ändringar:

- 3.1553 hade samma inledning som 3.1542 (bilen) och blev i stället ett tåg med andra tal.
- 3.1549 visade raderna med inledande minustecken otydligt. De fick etiketterna vänster, höger och lutning.
- 3.1559 hade samma svar som 3.1270 ([−1, 3]). Funktionen 2/x byttes mot 4/x, och svaret blev [−2, 6].
- 3.1545 hade den allmänna rubriken ”Kontrollera”, som blev specifik.

`tools/facit-rubriker-2026-10-27.test.js` hittade också fyra rubriker med texten ”Lös ekvationen” i omgång 30 (2.1571, 2.1576, 2.1578 och 2.1589). De rättades i banken med `tools/fix-ma3-rubriker-2026-12-09.py` och i byggskriptet för omgång 30.

## Test

- `tools/ma3-deriverbarhet-2026-12-09.test.js` i Uppgiftslabbet kontrollerar:
  - antal kort, nivåer, delmoment och kurs;
  - reglerna för facit, ledtrådar och flerval;
  - att texterna inte innehåller styrtecken eller dubbletter;
  - att figurernas hörn stämmer.

  Testet räknar också om alla svar och kontrollerar villkoren för värde och lutning i skarven.
- Kunskapsgymmets test kontrollerar självrättningen av talsvar med enhet, decimaltal, bråk och svar med flera tal.
