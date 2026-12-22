# Fy2: rubriker och formler i facit

Kvalitetslyftet fas 5, påbörjat 2026-12-22 (Claude Code). 1 471 av 1 928 facit i Fysik 2 saknade rubriker i stegen. De skrivs om för hand, område för område, enligt `agent/FACITMALL.md` och med samma upplägg som i [Fy1](FY1_RUBRIKER_2026-12-21.md).

## Så görs det

- Texten står i `tools/fy2-rubriker-<område>-2026-12-21.txt` och läggs in med `python -X utf8 tools/fy2-rubriker-2026-12-21.py [--skriv]`.
- `TEXT` i skriptet byter i frågor och delkort, `FIGUR` i facits gamla figurer och `VARDEN` i övriga fält.
- Rubriken namnger formeln eller regeln. Normalkraften heter \(F_N\), snörkraften \(F_s\) och tyngdkraften \(mg\).
- Varje delkort har de mellanresultat det behöver, så att det går att lösa utan de tidigare delarna.
- Test: `tools/fy2-rubriker-2026-12-21.test.js`.

## Klara områden

| Område | Facit | Klart |
|---|---|---|
| Cirkelrörelse (`cirkel`) | 51 | 2026-12-22 |
| Kaströrelse (`kast`) | 66 | 2026-12-22 |

## Ronder

### Rond 1, 2026-12-22

- Normalkraften heter \(F_N\) även i figurerna till 1.9 och 1.33.
- 1.13 hade en asteroid med densiteten 11 g/cm³. Nu gäller uppgiften Vesta, med rätt radie och massa. Svaret är 3,4 h.
- 1.83 gav samma vinkel som 1.84 och har fått ny fart och radie. Svaret är 25°.
- 1.107 frågar efter frekvensen, eftersom svaret är i hertz. 1.103 och 1.104 säger snörkraften.
- 1.69 anger tyngdaccelerationen på månen i `kgInstruktion`.
- Kasten löses med komposanter, flygtid och vågrät sträcka i stället för med en färdig formel för kastlängden.
- Kort där alla delar hade ett gemensamt svar har nu ett svar per del (1.58–1.78).
- Samma långa ledtråd stod på ett tjugotal kast. Varje kort och delkort har nu en egen fråga som ledtråd.

## Kvar att göra

- 1354 facit utan rubriker.
