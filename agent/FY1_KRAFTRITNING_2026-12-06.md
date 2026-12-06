# Fy1 kapitel 4: rita krafter i olika situationer (2026-12-06)

Omgång 16. Användaren 2026-12-06: ”fortsätt sedan med kraftkapitlet. i uppgiftslabbet vill jag ha uppgifter som handlar
om att sätta ut krafter i olika situationer, men det går ju inte rita ut i kunskapsgymmet.”

Alla tolv kort är ritkort för papper: `spel: false`, `självrättning: false`, `svarstyp: "resonemang"` och
`manuellKomplettering: true`. Kunskapsgymmet hoppar över dem. Byggskript: `tools/bygg-fy1-kraftritning-2026-12-06.py`.

| Område | ID | Nivå | Situation |
|---|---|---|---|
| newton2 | 4.1326 | 1 (E) | container som lyfts med ökande fart: vajerns kraft är störst |
| newton2 | 4.1327 | 2 (E) | berg-och-dalbanevagn som rullar uppför och saktar in: resultanten pekar nedför banan |
| newton2 | 4.1328 | 3 (C) | låda som dras uppför en ramp med ökande fart: repkraften är störst längs rampen |
| newton3 | 4.1329 | 1 (E) | äpple i ett träd: motkraften till tyngdkraften verkar på jorden |
| newton3 | 4.1330 | 2 (E) | hand som skjuter två klossar: krafterna mellan klossarna är kraft och motkraft |
| newton3 | 4.1331 | 3 (C) | traktor som drar ett släp och ökar farten: varför ekipaget kan accelerera |
| normalkraft | 4.1332 | 1 (E) | bok som trycks mot ett bord: N är större än Fg |
| normalkraft | 4.1333 | 2 (E) | bok som trycks mot taket med ett kvastskaft: takets normalkraft pekar nedåt |
| normalkraft | 4.1334 | 3 (C) | parkerad bil med tyngdpunkten framåt: framhjulen bär mest (momentjämvikt) |
| friktion | 4.1335 | 2 (E) | husvagn i sidvind: friktionen hindrar glidning, hjulet i lä bär mest |
| friktion | 4.1336 | 2 (E) | kartong som skjuts snett nedåt med konstant fart: N är större än Fg |
| friktion | 4.1337 | 3 (C) | två staplade lådor som dras med konstant fart: ingen friktion på den övre lådan |

Situationerna valdes så att de inte upprepar de cirka 75 befintliga ritkorten i kapitel 4, till exempel bok på bord,
lampa, bil med konstant fart, hiss, fallskärm, pulka, stege och vägg–kloss.

## Figurer

- Figurerna ritas med `tools/fy1_kraftfigur.py`. `Fig.beskar(y0, h)` är ny och tar bort tom yta överst i figuren
  utan att ändra koordinaterna.
- Kraftpilarna har rätt angreppspunkt: tyngdkraften verkar från tyngdpunkten och kontaktkrafterna vid kontaktytan
  (`FELMONSTER_OCH_BESLUT.md`, 2026-10-25).
- Normalkraftens läge, och fördelningen på två hjul, räknas fram så att momentet kring tyngdpunkten blir noll.
- Byggskriptet stoppar om normalkraften hamnar utanför stödytan.
- I newton3-korten ritas kropparna isär. 4.1330 och 4.1331 visar bara de horisontella krafterna, som frågan anger.

## Språk och facit

- Frågorna följer stilguiden och `FORBJUDET` och skriver ”horisontell” och ”vertikal”.
- Standardmeningen är ”Rita av figuren och sätt ut alla krafter på … med namn.”, följd av en fråga att motivera.
- Facit följer `FACITMALL.md`:
  - första steget är friläggningen med figur;
  - varje följande steg har lagen med en formel i rubriken, till exempel ”Newtons första lag vertikalt: \(N=F_g+F_y\)”;
  - sist kommer en svarsrad.
- Som för de befintliga ritkorten finns ingen Givet och sökt, eftersom inga värden är givna.

## Kontroll

- **Rendering:** fråga, figur, ledtråd och facit är renderade och genomlästa för alla tolv kort.
- **Rättat efter renderingen:**
  - dubbla rubriker;
  - etiketter som krockade (husvagnen);
  - markytan i traktorfiguren;
  - äpplets F-etikett;
  - tom yta i fem figurer.
- **Test:** `tools/fy1-kraftritning-2026-12-06.test.js` kontrollerar:
  - flaggorna;
  - kraft- och momentjämvikt för de sju jämviktskorten;
  - för de tre accelerationskorten att momentet kring tyngdpunkten är noll och att kraftsumman har accelerationens
    riktning;
  - att kraft och motkraft är lika stora och motriktade;
  - normalkrafternas fördelning i bil och husvagn;
  - att frågorna saknar förbjudna ord.
- **Hela banken:**
  - Fy1-testsviten har inga nya fel.
  - Bankvalidatorn och `granska-svg.js` har inga anmärkningar på de nya korten (SVG-fynden är filtrerade på `taskId`).
