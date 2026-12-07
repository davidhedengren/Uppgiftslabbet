# Ma3c trigonometri i rätvinkliga trianglar – påfyllnad och språk (2026-12-08)

Omgång 9 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `trig_ratvinkliga` (kap 4, kurs 1c) hade 39 kort: 5 på nivå 1, 18 på nivå 2. Nivå 2 var nästan bara torn,
master och stegar med höjdvinkel. Ingen uppgift tränade valet av funktion eller exakta värden i sammanhang.

## Nya kort 4.699–4.730 (32 st)

Byggskript: `tools/bygg-ma3-trig-ratvinkliga-2026-12-08.py` (tillagd `ma3 trig_ratvinkliga 2026-12-08`).

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | cos v och tan v ur figur, sin v = 0,5, katet med sinus, drake, vinkel med sin⁻¹, tan 45°, sin 60° (flerval), vilken funktion (flerval), stege med cosinus, 30° och halva hypotenusan, rullstolsramp i cm |
| 2 | 11 | sänkningsvinkel från fyr, linbana, planka, basvinklar i likbent triangel, takstol, 5√2, cos v ur sin v = √3/2, tan 60° = √3, hitta felet (flerval), lutning i procent, diagonalvinkel i rektangel |
| 3 | 5 | flaggstång på tak, sexhörningens bredd, area 25√3/2, skuggor utan att räkna vinkeln, höjd 3√3 i liksidig triangel |
| 4 | 4 | balkong med höjd- och sänkningsvinkel (figur), likbent triangel med 120° (6√3), stege som glider, kranbom som vrids upp |

Familjer: Trigonometri i rätvinkliga trianglar 22, Exakta trigonometriska värden 10. Åtta kort har figur i frågan
(rätvinkliga trianglar i rätt proportioner och balkongfiguren). Exakta svar har `svarFormat` uttryck och
`kgInstruktion` ”Svara exakt.”; avrundade svar har ”Svara med en decimal.” eller hela meter/centimeter.
Inga nivå 3-svar sammanfaller med de listade nivå 3-korten (68,9/4,66, 78,3, 13,7, 4/4√3, 4,6/199, 21,8).

## Språk i äldre kort (21 st)

Skript: `tools/sprak/omskr/ma3c_trig_ratvinkliga_2026-12-08.py`. Svaren är oförändrade.

- ”mäts höjdvinkeln till …”, ”Marken är plan/horisontell” → vardaglig text (4.43, 4.102, 4.250, 4.308).
- 4.114: ”befinner sig 120 m från en observatör i en riktning som bildar 35° mot horisontalplanet” → Sara ser drönaren under höjdvinkeln 35°, 120 m i rak linje.
- 4.491: ”elevationsvinkeln” → höjdvinkeln. 4.492: ”En cirkel omskrivs en regelbunden femhörning” → femhörningen är inskriven i en cirkel.
- 4.490: ”alltså snett åt sydost” borttaget. 4.585: ”vertikal vägg” → vägg. 4.588: ”utan räknare” borttaget (räknaren är redan avstängd).
- 4.51, 4.53, 4.56, 4.61, 4.68, 4.431, 4.474, 4.487, 4.488, 4.489, 4.589: kortare frågor, ”mitt emot”, inga metodanvisningar.

Mängdträningskorten står kvar oförändrade.

## Kontroller

- `faltkoll.py`: avvikelser 0; `node --check`; regelkoll inga fynd; `facit-rubriker`, `ma3-niva3-tunna` gröna;
  granska-uppgifter ger inga fynd för korten.
- Facit och ledtrådar renderade och lästa för alla figurkort och samtliga nivå 3–4-kort. Specifika rubriker
  (inga ”Skillnaden”, ”Lös ut c”, ”Ställ upp och lös”).
- Tester: `tools/ma3-trig-ratvinkliga-2026-12-08.test.js` (räknar om alla svar, kontrollerar triangelproportioner)
  och Kunskapsgymmets `tools/ma3-trig-ratvinkliga-2026-12-08.test.js` (rättning med/utan enhet, rotuttryck, flerval).
