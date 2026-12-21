# Fysik 1: svar i alla facit (2026-12-18)

Kvalitetslyftet fas 5, Claude Code/Opus 5.5.

## Kapitel 9

Många facit i kapitel 9 saknade svar. De hade bara uträkningen, och delarna var märkta på tre olika sätt.

- 311 huvudfacit och 372 deluppgifter har fått svar. Varje del (a, b, c …) har ett eget svar, sist i delen.
- Delarna har formen `facit-del` med steglista, som i `FACITMALL.md`. Äldre rubriker och märket ”a” utan parentes är borta.
- Flyttalsbrus som `0,00563000000002` är borttaget. Långa tal som `36600000000` skrivs med tiopotens.
- 9.111: dotterkärnan är uran. I facit stod det bly.
- 9.34, 9.63 och 9.98: text som låg efter facitet ligger nu i sin del.

Svaren är skrivna för hand i `tools/fy1-svar-kap9-2026-12-18.txt` och jämförs med kortets `rättSvar` av
`tools/fy1-svarsrader-kap9-2026-12-18.py`. Skriptet kan köras om utan att något ändras.

Skydd: `tools/fy1-svarsrader-kap9-2026-12-18.test.js`. Två tester från 21 oktober (medicinska metoder och
standardmodellen) förbjöd steglista i 16 kort. De kräver nu steglista, eftersom facitmallen gör det.

## Kapitel 4–8

- 59 facit saknade svar helt, och i ungefär 100 till hade bara några av delarna svar. Alla delar har nu ett eget svar, sist i delen.
- Facit med rubrikerna a), b) …, det gamla märket ”a” eller omärkta delar har fått `facit-del` och steglista.
- Alla deluppgifter har svar. Svarsraden har samma form överallt, även där ”Svar:” förut stod i löptexten.
- 8.157 b: svaret är 29,5. Förut stod det 29.
- 8.33, 8.59, 8.69, 8.106, 8.159 och 8.160 hade svar som `0,000199778 N`. De skrivs nu med tiopotens och två eller tre siffror.

Svaren står i `tools/fy1-svar-kap5-8-2026-12-18.txt`, där `=` behåller delens gamla svar. Skriptet är
`tools/fy1-svarsrader-kap4-8-2026-12-18.py`.

Skydd: `tools/fy1-svarsrader-kap4-8-2026-12-18.test.js`. Fem äldre tester sökte efter de gamla märkena eller förbjöd
steglista i fasändringsfacit. De följer nu facitmallen.

Kvar: facit med ett enda svar och utan delar har ofta löpande text i stället för steglista (ungefär 1 000 i kapitel 4–8).
De har svar och är inte ändrade. Antalet värdesiffror i övriga facit är inte ändrat (användarbeslut 2026-11-24).
