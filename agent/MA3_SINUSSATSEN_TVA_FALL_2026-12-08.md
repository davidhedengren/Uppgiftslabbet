# Ma3c sinussatsen – två fall: påfyllnad och språk (2026-12-08)

Omgång 21 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `sinussatsen_tva_fall` (kap 4, kurs 1c) hade 48 kort. Efter omgången har det 80 kort
(21 / 24 / 18 / 14 och 3 på nivå 5).

## Nya kort 4.795–4.826 (32 st)

Byggskript: `tools/bygg-ma3-sinussatsen-tva-fall-2026-12-08.py` (tillagd `ma3 sinussatsen_tva_fall 2026-12-08`).
Hjälpfunktionen `cirkelfig` ritar strålen från A, sidan AC och cirkelbågen med radien a kring C, som i lärarens
genomgång av det tvetydiga fallet.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | trubbig vinkel med samma sinus (72°), antal v med sin v = 1, spetsig partner till 100°, vinkeln C när B är trubbig, antal trianglar ur cirkelbåge (figur), höjden h = b sin A (figur), flerval vilket a som ger rätvinklig triangel, sin B ur sinussatsen, flerval sin 140° mot sin 40°, flerval sin B = 1,2, en triangel när a > b, ingen triangel när a < h |
| 2 | 11 | båda vinklarna B (mängdsvar), spetsig B när a > b, minsta a, trubbig A med a < b, fyren och båtens kurs (figur), vinkeln vid B₂ (figur med B₁ och B₂), vinkeln C när B är trubbig, minsta heltal a, skillnaden mellan de två B, likbent fall a = b, flerval vilket samband gäller när bågen nuddar strålen |
| 3 | 5 | tredje sidan när B är spetsig, linan på rälsen (två avstånd, figur), arean av den mindre triangeln, antal heltal a som ger två trianglar, omkretsen när B är trubbig |
| 4 | 4 | produkten c₁c₂ = b² − a², a när tredje sidorna skiljer 4 cm, areornas kvot, gränsvinkeln för två trianglar |

Delmoment: Sinussatsen med två fall 17 och Antal möjliga trianglar 15.

Granskning: alla figurkort (4.799, 4.800, 4.811, 4.812, 4.819) och flera textkort renderades och lästes (fråga,
figur, ledtråd och facit). I 4.811 låg den andra skärningspunkten utanför bilden, så skalan minskades från 50 till 35.
4.826 fick en tydligare fråga (”… bara om vinkeln A är mindre än ett visst gränsvärde. Bestäm gränsvärdet.”).
Omkretsen i 4.822 har oavrundat facit med tolerans 0,06, så att rätt avrundade svar från båda vägarna godtas.

## Språk i äldre kort (11 uppgiftstexter, 11 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_sinussatsen_tva_fall_2026-12-08.py` och
`tools/sprak/led/ma3c_sinussatsen_tva_fall_2026-12-08.py`. Svaren är oförändrade.

- 4.206: ”dessutom” och ”klarar trådvillkoret” borta.
- 4.38: ny inledning i stället för ”Från punkt A mäts avståndet till B till 160 m”.
- 4.112: ”icke mellanliggande vinkel” omskrivet.
- 4.131: två stycken och ”utan att lösa hela triangeln”.
- 4.498–4.501 och 5.15: a, A och B i LaTeX, ”står mitt emot”.
- 4.206, 4.243, 4.401: decimaltal skrivs {,} i LaTeX.
- Nya ledtrådar: 4.38, 4.47, 4.121, 4.243, 4.496, 4.498–4.501, 4.632 och 5.15.

Lämnat orört: dubbletten 4.17/4.125 (elevresultat finns).

## Test

`tools/ma3-sinussatsen-tva-fall-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit
och ledtrådar, räknar om alla svar och låser språkändringarna. Kunskapsgymmet har ett test för självrättningen.
