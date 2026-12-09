# Anpassad linje genom rutkryss och spridda mätpunkter (2026-12-09)

Felrapport Fy1 2.8 (lärarkommentar): ”Punkterna är för linjära, jag vill att man ska vara tvungen att välja
punkter på linjen som INTE är mätvärden. Gör denna ändring i alla diagram av denna typen.” Förtydligat i chatten:
alla fysikuppgifter med en given regression, och rutnätet ska vara sådant att den anpassade linjen går exakt
genom ett rutkryss, så att punkten kan avläsas.

## Två sessioner

En annan session åtgärdade samma rapport tidigare samma dag (commit fe6561b8,
`agent/FELRAPPORTER_2026-12-09_0937.md`). Den spred mätpunkterna men behöll linjerna. Därför gick linjen i
2.8, 2.172, 2.173 och 2.174 fortfarande inte genom något rutkryss, och 5.464 gav punkten P med koordinater.
Denna ändring bygger vidare på den. Figurerna har byggts om med rutkryss på linjen, och testet
`tools/felrapport-2026-12-09-spridda-matpunkter.test.js` är uppdaterat med de nya lutningarna.

## Vilka kort

Sökning i `uppgifter.js` och `uppgifter2.js` efter figurer med mätpunkter och en anpassad linje. Kort med en given
anpassad linje är 2.8, 2.39, 2.171, 2.172, 2.173 och 2.174 i Fy1 samt 5.464 i Fy2. Alla dessa ändrades.

Kort som inte ändrades:

- Fy1 2.92–2.106: eleven ritar själv en linje i ett spritt punktdiagram. Där finns ingen given linje, och punkterna
  är redan spridda.
- Tabellkort där eleven själv ritar diagrammet och anpassar en linje (2.46, 2.80, 4.18, 8.10, 8.81 och 8.108):
  ingen figur. Notera att 8.108 har exakt linjära tabellvärden (U = 68 Ω · I) och 8.81 nästan exakt linjära.
- Grafer utan mätspridning (2.23, 2.31, 2.88, 8.158 och 8.918): ingen anpassad linje.

## Ändringar

| Kort | Linje | Rutkryss på linjen | Svar före → efter |
|---|---|---|---|
| 2.8 | m = 8,0·V | (20 cm³, 160 g) | 8,5 → 8,0 g/cm³ |
| 2.39 | m = 2,0·V | (30 cm³, 60 g) | [40 g, 2,0] oförändrat |
| 2.171 | m = 0,40·V | (400 cm³, 160 g) | 0,40 oförändrat |
| 2.172 | m = 0,90·V | (200 cm³, 180 g); y-rutnätet byttes till 30 g | 0,90 oförändrat |
| 2.173 | m = 100 g + 140 g/dl·V | (0 dl, 100 g) och (5 dl, 800 g) | [1,40; 50 g] → [1,40; 100 g] |
| 2.174 | m = 7,2·V, P = (30 cm³, 268 g) | (50 cm³, 360 g) | 7,8 → 7,2 g/cm³ (rättas för hand) |
| 5.464 (Fy2) | v = 75·d | (280 Mpc, 21 000 km/s) | 68 → 75 km/(s·Mpc) |

I 5.464 togs den markerade punkten P och dess koordinater bort ur frågan. P var dessutom en av mätpunkterna.

Mätpunkterna söktes fram så att

- linjen är minstakvadratanpassningen till punkterna (genom origo, och med skärning för flaskan i 2.173);
- varje punkt ligger minst 3,5 % av y-axeln från linjen, men aldrig mer än 35 % av linjens värde;
- inga tre punkter i följd ligger på samma sida av linjen, och massan ökar med volymen;
- ingen punkt ligger på en lodrät rutnätslinje (regeln kommer från den andra sessionen, se ovan);
- lutningen från origo (eller skärningen) till en enskild mätpunkt ligger utanför toleransen, och det gäller också
  för par av mätpunkter långt från varandra.

Facit läser av rutkryssen på linjen och säger att mätpunkterna inte ska användas. Ledtrådarna i 2.8 och 5.464 pekar
på rutkrysset. Figurerna har ritats med samma utseende som tidigare. Rutnätet är lite mörkare (#C9D3DC), så att
rutkryssen syns.

## Verktyg och kontroll

- `tools/fy-anpassad-linje-rutkryss-2026-12-09.py` bygger figurerna och kontrollerar kraven (`--skriv` skriver).
- `tools/fy-anpassad-linje-rutkryss-2026-12-09.test.js` läser figurerna, det vill säga rutnät, linje och punkter,
  och kontrollerar rutkryss, anpassning, avstånd och svar.
- Uppdaterade tester: `fy2-niva3-astro-magnetfalt-2026-10-25.test.js` (5.464) och
  `fysik1-densitet-facit-2026-11-04.test.js` (2.173 b).
- Alla sju korten är renderade med fråga, ledtråd och facit, och de är lästa. Ett fel hittades och rättades:
  2.39 sade först att mätpunkten vid 20 cm³ ligger under linjen. Nu finns ingen mätpunkt vid 20 cm³.
