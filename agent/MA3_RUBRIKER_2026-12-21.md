# Ma3c: rubriker och formler i facit (2026-12-21)

622 facit i Ma3c saknade rubriker. `agent/FACITMALL.md` vill att varje steg har en rubrik som säger vad som görs, gärna med
regeln eller formeln. Facit skrivs om för hand, område för område, på samma sätt som i [Fy1](FY1_RUBRIKER_2026-12-21.md).

## Så är det gjort

- Texten står i `tools/ma3-rubriker-<område>-2026-12-21.txt`. Formatet är detsamma som i Fy1, med `%` för teckentabeller.
- `python -X utf8 tools/ma3-rubriker-2026-12-21.py [område] [--skriv]` bygger huvudfacit och delkortens facit av samma text.
  Pilarna och orden max, min och terrass i teckentabellerna räknas ut ur derivatans tecken.
- `python -X utf8 tools/fy1-rubriker-rakna-2026-12-21.py ma3` räknar efter likheterna som bara innehåller tal.
- `tools/ma3-rubriker-2026-12-21.test.js` kräver rubrik i varje steg, ett svar per del, riktiga pilar och att likheterna stämmer.
- Intervall för växande och avtagande har ändpunkterna med (`\le`, `\ge`), i alla områden.
- Allmänna ledtrådar (”Använd verktyget för att …”) och ledtrådar som gav bort svaret är utbytta mot en fråga om just uppgiften.
- Facit använder inte begrepp som kommer senare i kursen. Test: `tools/mato1-forkunskaper-2026-12-17.test.js`.

## Områden

| Område | Kort | Datum |
|---|---:|---|
| Extrempunkter (`extrempunkter`) | 70 | 2026-12-21 |
| Derivatan och grafen (`derivatan_och_grafen`) | 48 | 2026-12-21 |
| Tangenter (`tangenter`) | 47 | 2026-12-21 |
| Derivera med digitalt verktyg (`numerisk_derivering`) | 42 | 2026-12-21 |
| Optimering med derivata (`extremvarde_modellering`) | 40 | 2026-12-21 |
| Funktioner (`funktioner`) | 27 | 2026-12-21 |
| Integraler i tillämpningar (`integral_tillampningar`) | 24 | 2026-12-21 |

## Ändringar utöver rubrikerna

- 3.363: derivatagrafen slutade i nollstället \(x=3\). Den nya grafen visar att derivatan blir positiv efteråt.
- 3.511: den tredje extrempunkten, vid \(x\approx2{,}2\), låg utanför bilden. Ny graf (`tools/ma3-figurer-2026-12-21.py`).
- 2.369 och 2.371: ledtråden handlade om absolutbelopp. Den är utbytt.
- 2.379 och 3.335: lösningen integrerade derivatan, men primitiva funktioner kommer senare. Nu söks funktionen baklänges.
- Rond 19, figurer: 3.396 hade texten ”totalt minimera stängsellängden m stängsel”. I 3.524 gick \(x\)-axeln under ellipsen. 3.250 visade
  varken huset eller bredden \(x\). 3.506 a saknade namn på \(y\)-axeln. Även 1.269, 3.160, 3.254, 3.300, 3.304, 3.402, 3.404, 3.407 och 3.647
  är omritade. I 3.567 står det nu ”mur” både i texten och i figuren.
- Optimeringskorten visar nu alltid varför punkten är ett maximum eller minimum (andraderivata eller teckenbyte).
- 3.737: lösningen jämför med de riktiga beloppen, 7200 kr mot 9100 kr.

## Att ta ställning till

- `numerisk_derivering` ligger före deriveringsreglerna i kursen, men många av facitsvaren där deriverar polynom med reglerna.
  Så var det även före den här ronden. Korten kan flyttas eller få derivatan från verktyget.
