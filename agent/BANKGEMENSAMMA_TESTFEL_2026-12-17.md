# Bankgemensamma testfel (2026-12-17)

Fyra tester som gäller alla banker föll i både Fy1- och Ma3c-sviten. Skript: `tools/sprak-ma3c-fy1-2026-12-17.py`.

## Språk (`sprak-2026-11-17`): AI-mönster i klara områden

38 kort tillagda efter språkpasset använde ord som lärarens prov inte har. Reglerna kommer från
SPRAKOMSKRIVNING_INSTRUKTION.md.

- **Ma3c (11 kort)**:
  - ”Välj ett alternativ.” är struken i 1.164, 3.912, 3.1026, 3.1027 och 3.1115.
  - ”sammanlagd” är ersatt med ”total” i 3.1114, 3.1278, 3.1600 och 3.1601. 1.1624 frågar nu ”Hur lång sträcka totalt …”.
  - 3.1117 säger ”när riktningen uppåt räknas som positiv”.
- **Fy1 (20 kort)**:
  - Krafter och fält får ”resulterande” i stället för ”sammanlagd”: kraftvektorer 4.927–4.957 och 8.989.
  - ”vågrät” är ersatt med ”horisontell”.
  - I kärnfysiken (9.172, 9.228, 9.388) är ”sammanlagd” ersatt med ”total”.
- **Matf1 (4 kort)**: ”Välj ett alternativ.” är struken i 2.540, 2.546, 2.548 och 2.576.
- **Ma4 2.738**: ”Positiv riktning är moturs.” är ersatt med ”Vridning moturs räknas som positiv.”

Kvar: Fy2 (10 träffar) och Ma1 (1 träff). De bankerna bearbetas i andra pass.

## Figurbredd (`svg-bredd-2026-10-21`)

Utan bredd fyller en inbäddad SVG hela uppgiftens bredd i Kunskapsgymmet. Tre figurer hade ingen bredd: Fy1 4.1005,
Ma2 3.2116 och Matf1 3.362. Varje figur har nu fått bredden från sin viewBox.

## Inaktuella testkrav

- `verktygspolicy-2026-10-14`: Ma2 4.44 och 4.115 är GeoGebra-kort sedan lärarens beslut 2026-11-05 (def853d2), och
  figuruppmaningen försvann i språkpasset.
- `granska-svg`: AI-kursen har haft en egen bank (`uppgifterai.js`) sedan 2026-11-11. Testet räknade med sju banker. Nu går
  47 av 47 igenom. I sviterna avbryts testet av gränsen på 120 sekunder, så det måste köras ensamt.
- `fy1-kraftvektorer-2026-11-13`: godtar ”övriga horisontella krafter”.

## Kvar, fanns före den här rundan

- Ma1: fellogg-2026-11-02-1352, ma1-verktyg-2026-10-15 och felrapporter-2026-10-25.
- Ma2: ma2-logaritmbegreppet-2026-12-09 (2.1696 och 2.603 har samma svar), ma2-s5-2026-10-25 och ma2-statistik-diagram.
