# Fy1 kapitel 5: varierade kort i arbete och rörelsemängd (2026-12-04)

Omgång 8 samma dag (användaren: ”fortsätt där”).

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| arbete | 5.780–5.797 | 7 / 7 / 4 | kundvagn, flyttkartong, hund med släde (kraft), bära en kasse (flerval: inget arbete), sträcka ur arbete, blomkruka på balkong, hiss med sex personer, pulka med snett rep, låda med friktion, hoptryckt fjäder, bergsklättrare, kraft som ökar jämnt (triangelarea), kanelbulle (höjd), rutschkana, låda uppför strävt plan, bromsarbete, arbete mellan två fjäderlägen, kranens verkningsgrad |
| rorelsemangd | 5.800–5.817 | 8 / 6 / 4 | lastbil, fotbollens fart, gevärskula, isbjörnens massa, vagn som får impuls, impuls ur kraft och tid, samma rörelsemängd olika massa (flerval), tennisboll som fångas, krockkudde, golfslag, boll mot vägg, tåg som saktar in, ny fart efter knuff, tid för att ge en bil fart, landning efter hopp, ägg på kudde, raketmotorns dragkraft, hagel mot tak |

Totalt 36 kort, två flerval. `fysik1-arbete` läser det sista ”= tal” i facits uträkning utan att tolka tunna
mellanslag, så stora tal står utan mellanslag eller i grundpotensform. `fysik1-rorelsemangd` läser det första talet
efter ”Svar:” och tolkar inte mellanslag i tal, så stora svar står som till exempel ”7,5·10³ N”. Byggskript
`tools/bygg-fy1-arbete-rorelsemangd-2026-12-04.py`, korten också i `agent/FY1_ARBETE_RORELSEMANGD_2026-12-04.json`.

## Kontroll

- Svaren räknas om oberoende i `fysik1-arbete` och `fysik1-rorelsemangd` (antalen +17 numeriska kort vardera).
  `fysik1-rorelsemangd`, `fysik1-facit-svarsrad` och bankvalidatorn är godkända.
- Kvar sedan tidigare: `fysik1-arbete` har en numerisk uppgift mer i banken än i testets lista (fanns före omgången).
