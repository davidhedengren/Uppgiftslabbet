# Ma3c/Ma3b faktorisera polynom – påfyllnad och språk (2026-12-08)

Omgång 12 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `faktorisera_polynom` (kap 1, kurs 1b och 1c) hade 44 kort: 9 på nivå 1, 16 på nivå 2, 18 på nivå 3 och
inget på nivå 4. Efter omgången har det 76 kort (21 / 27 / 23 / 4, och ett på nivå 5).

## Nya kort 1.1304–1.1335 (32 st)

Byggskript: `tools/bygg-ma3-faktorisera-polynom-2026-12-08.py` (tillagd `ma3 faktorisera_polynom 2026-12-08`).
Alla kort är utan miniräknare.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | bryta ut, konjugat- och kvadreringsregeln baklänges, x² − x − 6, faktorform ur två nollställen, nollställen ur (2x − 6)(x + 1), största nollstället, c ur faktorformen, p(0) ur faktorform, faktorform ur graf |
| 2 | 11 | fullständig faktorisering (2x² − 8, 3x³ − 12x² + 12x, 3x² − 3x − 18, x⁴ − 9x², 4x² − 12x + 9), vilket uttryck inte är färdigfaktoriserat (flerval), Lisas fel (flerval), x³ − 9x = 0, x³ + 6x² + 9x = 0, faktorform med givet p(0), dubbelt nollställe |
| 3 | 5 | faktorisera med givet nollställe (polynomdivision), gruppering, a och b ur nollställen, rätblockets kanter, k så att x² + kx + 9 blir en kvadrat |
| 4 | 4 | x⁴ − 81 med reella koefficienter, alla nollställen när k är okänt, faktorform ur graf med dubbelt nollställe, p(3) ur nollställen och p(0) |

Familjer: Faktorisera polynom 17, Faktorform och nollställen 15. Två kort har graf (1.1315 och 1.1334). I 1.1334
står skalsiffran −1 inte på x-axeln, eftersom kurvan skymde den, och nollstället anges i texten.

Faktoriserade svar har `svarstyp` uttryck och `svarFormat` faktoriserat (Kunskapsgymmet kräver en produkt) med
`kgInstruktion` ”Svara som en produkt.”. Kort med flera nollställen har ett svarsfält per nollställe och
”Ordningen spelar ingen roll.” i `kgInstruktion`.

## Språk i äldre kort (2 st)

Skript: `tools/sprak/omskr/ma3c_faktorisera_polynom_2026-12-08.py`. Svaren är oförändrade. Övriga äldre kort i
området var redan omskrivna i tidigare språkomgångar och lästes igen utan fynd.

- 1.900: svarsinstruktionen flyttad till `kgInstruktion`.
- 1.845: ”Vilket alternativ är …” → ”Vilken är …”.

## Kontroller

- `faltkoll.py`: avvikelser 0; `node --check`; regelkoll inga fynd; `facit-rubriker` och `ma3-niva3-tunna` gröna;
  granska-uppgifter ger inga fynd för korten.
- Facit och ledtrådar renderade och lästa för graferna, flervalen och nivå 3–4.
- Tester: `tools/ma3-faktorisera-polynom-2026-12-08.test.js` (kontrollerar faktoriseringarna numeriskt,
  nollställen och metadata) och Kunskapsgymmets `tools/ma3-faktorisera-polynom-2026-12-08.test.js` (format och
  `kgInstruktion` för faktoriserade svar, eftersom nerdamer bara finns i webbläsaren; rättning av tal och
  flera delar; flerval).
