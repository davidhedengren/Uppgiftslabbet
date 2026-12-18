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
