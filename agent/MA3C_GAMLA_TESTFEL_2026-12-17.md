# Ma3c: gamla testfel genomgångna (2026-12-17)

Samma genomgång som för Fy1: Ma3c-tester i UL och KG som föll redan före dagens arbete. Varje fel bedömdes som
antingen en brist i banken eller ett inaktuellt testkrav.

## Brister i banken (rättade med `tools/mato1-facitrubriker-2026-12-17.py`)

- **36 facit med allmänna rubriker** i kapitel 1–2 (gränsvärde, kontinuitet, ändringskvoter, numerisk derivering,
  deriveringsregler med flera). De flesta korten lades till i december. Rubriker som ”Sätt in” och ”Lös ekvationen”
  säger nu vad steget gör, till exempel ”Sätt in \(x=121\) i det förkortade uttrycket” eller
  ”Lös ekvationen \(14-10t=0\)”.
- **Förmågor:** 3.1091 och 3.912 skrevs om i dubblettpasset och fick modellering, fast modellen är given. Enligt beslutet
  2026-12-02 är en given modell procedur, så båda är nu bara procedur.

## Inaktuella testkrav (uppdaterade, med datum och kommentar)

- `matematik-formagor-2026-12-02`: sju kort (3.1055, 3.971, 3.1016, 3.1048, 3.1080, 3.1091, 3.912) har fått ny fråga
  med samma id. Förmågorna jämförs nu med de nya texterna.
- `fellogg-2026-11-03-0915`: 4.125 frågar numera efter höjden mot sidan 11 cm. Svaret 5,35 cm stämmer.
- `ma3-sinus-c-2026-10-25` (UL och KG): 4.548 ligger på nivå 4 sedan 2026-11-03.
- KG `ma3-kontinuitet-2026-12-08`: rätt svar på 1.1452 är −32, eftersom 0,5·8² = 8·8 + b. Testet hade −16.
- KG `ma3-deriverbarhet-2026-10-24`: kort med absolutbelopp är bara Ma3c.
- KG `ma3-funktioner-c-2026-10-25`: KG:s kopia var äldre än UL:s och har ersatts med den.
- KG `felrapporter-2026-10-13`: testet saknade `arTecken`, `kontrolleraTabell` och `document.querySelector`. Ma4-kortet
  1.131 a har numera v = 36,9°.
- KG `felrapporter-2026-12-04`: koden för figurer i kedjor ersattes 2026-12-04 (5fed25e). Varje del behåller numera hela
  sitt innehåll, och testet kontrollerar det.

## Kvar

- `granska-svg`, `sprak-2026-11-17`, `svg-bredd`, `verktygspolicy`: gäller alla banker.
- KG `felrapporter-2026-10-25` gäller Ma1-banken, som en annan session arbetar med.

Ma3c-sviten: bara de fyra bankgemensamma testerna faller. Alla KG-tester för Ma3 går igenom. KG-rättningen: 5917 kort,
0 fel.
