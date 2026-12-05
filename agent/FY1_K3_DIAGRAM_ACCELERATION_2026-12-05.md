# Fy1 kapitel 3: varierade kort i s-t-diagram, a-t-diagram och acceleration (2026-12-05)

Omgång 14 (användaren: ”fortsätt” efter kapitel 9, och ”ser du till så alla språkkrav osv stämmer med alla nya
uppgifter du gör? figurer, instruktioner osv.”).

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Innehåll |
|---|---|---|---|
| st_diagram | 3.800–3.814 | 6 / 7 / 2 | lutning som hastighet (snigel, katt, hiss nedåt, cyklist, robot som stannar, hund som springer tillbaka), avläsning av läge och tid, medelhastighet över flera delar, flerval om vilken graf som visar störst fart, sekant genom två utritade punkter på en krökt graf |
| at_diagram | 3.820–3.833 | 5 / 6 / 2 | avläsning av acceleration (tåg mellan stationer), area som hastighetsändring (skateboard, elbil, bil vid rödljus, boll uppför backe, hiss nedåt), flerval om a = 0, sträcka ur a-t-diagram via farten, bromsacceleration så att bilen står still vid en given tid |
| acceleration | 3.840–3.854 | 6 / 5 / 2 | medelacceleration (flygplan, elbil 0–100 km/h, hiss som byter riktning), v = v₀ + at och tid till en viss fart (cyklist, sprinter), boll som vänder i en backe, omkörning i km/h, gasa och bromsa |

Totalt 41 kort, varav 27 med egen SVG (460 × 270, rutnät #A29EA8 med linjebredd 1,2, vertikala språng
streckade, all text inom figuren). Byggskript `tools/bygg-fy1-k3-diagram-acceleration-2026-12-05.py`, korten också i
`agent/FY1_K3_DIAGRAM_ACCELERATION_2026-12-05.json`.

## Språk och regler

- Stilguiden i `agent/SPRAKOMSKRIVNING_INSTRUKTION.md` och `FORBJUDET` i `tools/sprak/apply.py`: inga ”vågrät/lodrät”,
  ”markerade”, ”Välj ett alternativ”, svarsinstruktioner, ”alltså”, ”ungefär” eller ”likformig” i frågor och
  ledtrådar. ”Bestäm” bara en gång, varierade hänvisningar till figuren och ”från stillastående” två gånger av 41.
- Teckenkonventioner som bara behövs för rättningen står i `kgInstruktion` (3.805, 3.831, 3.848, 3.852). Där tecknet är
  en del av situationen står riktningen i texten (3.825, 3.833).
- Facit följer `agent/FACITMALL.md`: en rubrik med formeln, och Givet och sökt i alla flerstegsuppgifter (3.830,
  3.831, 3.846, 3.848–3.852), med vald positiv riktning där tecknet spelar roll.

## Kontroll

- Fråga, figur, ledtråd, alternativ och facit för alla kort renderade med KaTeX och genomlästa, även efter
  språkgenomgången.
- Svaren räknas om oberoende i `tools/fysik1-kapitel3.test.js` (nya fall sist i `accel`, `st_diagram` och
  `at_diagram`). Testets kvarvarande fel gäller 3.748–3.752 från en annan session.
- Hela Fy1-testsviten har inga nya fel. Bankvalidatorn och `granska-svg.js` har inga anmärkningar på de nya korten.
