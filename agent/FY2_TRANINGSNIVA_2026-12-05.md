# Fy2: uttrycklig träningsnivå på alla kort (2026-12-05)

Användarens uppdrag: ”fixa träningsnivån på de uppgifter som saknas”.

## Utgångsläge

I Fy2 (`uppgifter2.js`) saknade 638 av de uppgifter som visas i Kunskapsgymmet fältet
`traningsniva`. Övriga banker hade inga sådana luckor. Utan fältet gissar Kunskapsgymmet
nivån från E/C/A (`fallbackTrainingLevel`: E → 2, C → 3, A → 5). Inga sådana kort räknades
därför som nivå 1, och enkla deluppgifter i C- och A-uppgifter hamnade på nivå 3–5.

33 uppgifter med `spel: false` (ritningsuppgifter om stående vågor och pipor, kondensatorer
och LC-kretsar) visas inte i Kunskapsgymmet. De fick ingen nivå.

## Metod

- Varje uppgift och varje delkort i `spelDelar` bedömdes för hand, område för område, utifrån
  frågan som faktiskt visas. Nivåerna följer `agent/INNEHALLSREGLER.md` och
  `agent/PEDAGOGISKA_REGLER.md`:

  | Nivå | Innebörd |
  |---|---|
  | 1 | ett direkt samband eller grundbegrepp med enkla tal |
  | 2 | E med beroende steg, omskrivning, enhetsbyte eller proportion |
  | 3 | början på C |
  | 4–5 | tydligt svårare |

- En del som behöver en tidigare dels resultat, utan att resultatet står i delens egen fråga,
  bedömdes minst som nivå 2.
- Huvuduppgiftens nivå är den högsta av delkortens. Samma regel gäller redan i 247 av 248 tidigare
  satta Fy2-uppgifter.
- Bedömningarna står i `tools/fy2_traningsniva_2026_12_05.py`, ett block per område.
  `tools/bygg-fy2-traningsniva-2026-12-05.py` lägger in dem:
  - Skriptet lägger bara till en rad `"traningsniva": N` sist i varje objekt. Resten av
    bankens formatering lämnas orörd.
  - Det stoppar om en uppgift saknas i tabellen eller om en nyckel inte motsvarar ett delkort.
  - Det stoppar också om ett delkort redan har en annan nivå. 1.34 b hade redan nivå 4, och den
    står kvar.
- Ingen heuristisk massändring gjordes. Facit, frågor och E/C/A ändrades inte.

## Resultat

| | Nivå 1 | Nivå 2 | Nivå 3 | Nivå 4 | Nivå 5 |
|---|---|---|---|---|---|
| Uppgifter (638) | 218 | 206 | 133 | 54 | 27 |
| Kort, där delkort räknas för sig (799) | 260 | 248 | 178 | 81 | 32 |

Efter ändringen har alla 1854 Fy2-uppgifter som visas i Kunskapsgymmet en uttrycklig nivå.

## Medvetna avvikelser från E/C/A-etiketten

61 kort fick en nivå som avviker från vad etiketten ensam skulle ge (C → 1, A → 1–3). De flesta är
första delar i en C- eller A-kedja där delens egen fråga bara kräver ett steg. Exempel är
t = L/v i 4.49 a, e = Blv i 3.17 a och 3.133–3.134, och E = eU i 4.17 a. Hela uppgiften behåller
sin E/C/A-etikett för prov.

Några hela uppgifter har en etikett som är högre än själva frågan:

- 1.88, 6.63, 6.67, 6.60 och 6.301 är ett steg (C → 1).
- Spolar 3.190–3.192 och 3.217–3.218 är en högerhandsregel i en figur (C → 1).
- GY25-FY2-FOTO-04 är en standardberäkning av de Broglie-våglängden efter 150 V (A → 2), samma som 4.42 b.

E/C/A har inte ändrats. Om etiketten ska sänkas är det ett eget beslut.

## Kontroller

- `node --check uppgifter2.js`, `git diff --check`, JSON-parsning: OK.
- Alla testfiler i `tools/` kördes före och efter. Listan med fallerande tester är identisk, så
  inga nya fel tillkom. De fel som finns sedan tidigare gäller bland annat AI, Ma1/Ma2-tester, svg-bredd och språk.
- Regressionstest: `tools/fy2-traningsniva-2026-12-05.test.js`.
