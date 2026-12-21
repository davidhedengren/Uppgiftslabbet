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
| Linjär optimering (`linjar_optimering`) | 22 | 2026-12-21 |
| Primitiva funktioner (`primitiva`) | 21 | 2026-12-21 |
| Rationella ekvationer (`rationella_ekvationer`) | 18 | 2026-12-21 |
| Kontinuitet (`kontinuitet`) | 17 | 2026-12-21 |
| Absolutbelopp (`absolutbelopp`) | 15 | 2026-12-21 |
| Andraderivatan (`andraderivatan`) | 15 | 2026-12-21 |
| Problemlösning med derivata (`problemlosning_derivata`) | 15 | 2026-12-21 |
| Integralberäkning (`integralberakning`) | 15 | 2026-12-21 |
| Deriveringsregler (`deriveringsregler`) | 14 | 2026-12-21 |
| Derivata av polynom (`derivata_polynom`) | 10 | 2026-12-21 |
| Fler extremvärdesproblem (`fler_extremvarde`) | 13 | 2026-12-21 |
| Största och minsta värde (`storsta_minsta`) | 12 | 2026-12-21 |
| Primitiva funktioner med villkor (`primitiva_villkor`) | 8 | 2026-12-21 |
| Trigonometri, tillämpningar (`trig_tillampningar`) | 14 | 2026-12-21 |
| Geometriska summor (`geometriska_summor`) | 11 | 2026-12-21 |
| Polynomekvationer (`polynomekvationer`) | 10 | 2026-12-21 |
| Sinussatsen, två fall (`sinussatsen_tva_fall`) | 10 | 2026-12-21 |
| Begreppet derivata (`begreppet_derivata`) | 10 | 2026-12-21 |
| Polynomfunktioner (`polynomfunktioner`) | 9 | 2026-12-21 |
| Cosinussatsen (`cosinussatsen`) | 7 | 2026-12-21 |
| 20 mindre områden (`ma3-rubriker-ovriga`) | 58 | 2026-12-21 |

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
- Rond 20, figurer: i 3.744 låg punkten bredvid kurvan \(y=1/x\) och tangenten rörde den inte. I 3.564 var kurvan avskuren före
  det största värdet. 4.99 saknade skala. 4.253 och 4.254 ber eleven rita området, men figuren fanns redan i uppgiften med alla hörn utsatta.
  Den ligger nu i facit. 4.172, 3.351, 3.560, 2.175 och 2.180 är också ändrade. 1.253, 1.576 och 3.232 har fått en graf i facit.
- Nio ledtrådar gav bort svaret och är omskrivna (1.10, 1.84, 1.85, 1.145, 1.151, 1.198, 2.180, 2.226 och 2.270).
- Rond 21: 3.197 hade största värdet 29 i facit. Rätt är \(P(6)=41\). 4.205: \(\cos C\) är 0,0039, inte 0,0041.
- Rond 21, figurer: i 3.419 hade grafen fel tecken jämfört med facit. I 4.206, 4.28 och 4.62 stämde hörnens namn eller höjden inte med
  texten. 4.186 och 4.195 visade bara en av punkterna, och 3.784 avslöjade svaret på skalan. Sammanlagt 18 figurer är omritade, och 4.140
  har fått en figur i facit.
- 3.445 var samma uppgift som 3.246. Summan är ändrad från 10 till 12, och svaret är \(6\pm2\sqrt3\).
- Alla facit i Ma3c har nu rubriker. Namnet ”trigonometriska ettan” hör till Ma4 och används inte här; skriv sambandet i stället.

## Att ta ställning till

- `numerisk_derivering` ligger före deriveringsreglerna i kursen, men många av facitsvaren där deriverar polynom med reglerna.
  Så var det även före den här ronden. Korten kan flyttas eller få derivatan från verktyget.
