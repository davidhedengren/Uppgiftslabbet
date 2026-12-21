# Ma4: rubriker och formler i facit

Påbörjat 2026-12-21, fas 5 i [kvalitetslyftet](KVALITETSLYFT_2026-12-16.md). 1 593 av 2 581 kort i `uppgiftermato2.js` hade facit utan rubriker.
Arbetssättet är detsamma som i [Ma3c](MA3_RUBRIKER_2026-12-21.md).

- Texterna står i `tools/ma4-rubriker-<område>-2026-12-21.txt` och läggs in med `tools/ma4-rubriker-2026-12-21.py`.
- Figurerna står i `tools/ma4-figurer-2026-12-21.py`. `FACIT` är grafer i lösningen, `NYA` är omritade figurer och `TEXT` är ändringar i uppgiftstexten.
- `tools/fy1-rubriker-rakna-2026-12-21.py ma4` räknar om likheterna. `tools/ma4-rubriker-2026-12-21.test.js` kontrollerar rubriker, svar och figurbeskrivningar.
- Steg som gäller flera deluppgifter skrivs före `a)`. De står en gång på arbetsbladet och först i varje delkort i Kunskapsgymmet.

| Område | Facit | Klart |
|---|---|---|
| Sinus-, cosinus- och tangenskurvor (`kurvor_radianer`) | 115 | 2026-12-21 |
| Primitiva funktioner och integraler (`integraler_primitiva`) | 75 | 2026-12-21 |
| Räkning med komplexa tal (`konjugat_raknesatt`) | 69 | 2026-12-21 |

## Fel och ändringar

- 20 skissuppgifter har fått en färdig graf i facit. Tidigare fanns bara en beskrivning i ord.
- 2.44: punkten \(A=(0,3)\) låg till vänster om \(y\)-axeln i figuren. 1.153 hade en skala i heltal trots att \(x=\frac\pi3\) skulle läsas av. 3.49 saknade skuggning.
- 16 figurer som saknade beskrivning för skärmläsare har fått en.
- Dubbletter som fått nya tal: 1.221, 1.223 och 1.296 (skisser), 3.222 (som 3.67), 4.239 (som 4.37) och 4.416 (som 4.86).
- 4.448 och 4.449: ledtråden handlade om de Moivres formel, men uppgiften är en division. Den är utbytt.
- 1.519 svarade bara ”2, 6”. Nu står det vad talen betyder.
- 4.622 ska ha tre decimaler och svarade 0,54. Nu står det 0,540.
- De numeriska svaren i 1.331–1.335, 1.341–1.344, 3.234–3.238 och 4.622–4.627 är kontrollräknade.

## Kvar att göra

- 4.10, 4.21, 4.31 och 4.52: figuren i uppgiften visar svaret. Den ska flyttas till facit när området görs. 4.124 har en siffra som krockar med punkten.
- 4.223–4.238 är 16 kort med samma fyra deluppgifter och olika tal.
