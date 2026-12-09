# Ma3c derivatans_definition – påfyllnad 2026-12-09 (omgång 36)

Det här är omgång 36 i den löpande Ma3c-påfyllnaden. Användaren bad om mängdträning på alla nivåer.

Före omgången hade området 69 kort, fördelade så här på nivå 1–5: 22/23/14/9/1. Nu har 32 kort lagts till, 2.1634–2.1665 (tillagd `ma3 derivatans_definition 2026-12-09`). Byggskriptet är `tools/bygg-ma3-derivatans-definition-2026-12-09.py`.

| nivå | antal | innehåll |
|---|---|---|
| 1 | 9 | deluppgifter med differenskvoten för allt mindre h, sekantens lutning i en figur, tabell med kvoter från båda hållen, vad f′(3) = −2 betyder (flerval), vattentank, gränsvärdet (h² − 9h)/h, folkmängd, derivatans enhet (flerval), sekantlutningen 12 + 6h + h² |
| 2 | 10 | deluppgifter med f′(1), f′(−2) och a där f′(a) = 10, förenkling till 8 + h, f′(5) för 3x − x², fart ur s(t), central differenskvot ur tabell, tangent i en figur, webbplats, gränsvärdet 0 (flerval), raketens medelfart, f(x + h) (flerval) |
| 3 | 8 | f′(3) för x³ + x, f′(x) för x² + 5x, alla a med f′(a) = 27, boll med negativ hastighet, h för en given sekantlutning, kub, sekant parallell med tangent, dryck |
| 4 | 5 | f′(−1) för 3/x, f′(x) för 2x³, b och c ur gränsvärde och funktionsvärde, gränsvärdet ((2 + h)⁴ − 16)/h, konstanten a ur farten |

Korten fördelar sig lika på delmomenten *Derivatans definition* och *Tolka differenskvoter och gränsvärden*, med 16 kort var. Kurs: 1b och 1c. Kapitel: 2.

## Regler som följts

- Inga svar upprepar ett befintligt svar i området. Skriptet stoppar om något gör det.
- Uttryckssvar har `svarstyp` uttryck och `kgInstruktion` ”Svara med ett uttryck i h/x.” (8 + h, 2x + 5, 6x²).
- Stilguiden följs:
  - ”För funktionen f gäller att …”, ”I tabellen visas …” och ”Figuren visar grafen till …”.
  - ”Bestäm … med hjälp av derivatans definition”, aldrig ”Använd derivatans definition och bestäm” (språkregeln i 2026-12-07-testet).
  - Inga FORBJUDET-ord, och ”horisontell” i stället för ”vågrät”.
- Facitmallen följs. Varje facit har en rubrik med formeln, till exempel derivatans definition, kubregeln, kvadreringsregeln, differenskvoten och den centrala differenskvoten.
- Primtecken i text med enkla citattecken skrivs `^{\prime}`, så att inget blir en accent.
- Två kort är mängdträning med deluppgifter: 2.1634 och 2.1643. De har samma inledning, och nivån stiger.

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, ledtråd, facit och delkort. Efter genomläsningen ändrades två saker:

- Rubriken om enheten säger nu ”nivåns enhet delad med tidens enhet: cm/h”, eftersom h också betyder timmar.
- 2.1655 formulerades om efter språkregeln.

Tester:

- `tools/ma3-derivatans-definition-2026-12-09.test.js` har 6 tester. Alla svar räknas om med numerisk derivata.
- Kunskapsgymmets `tools/ma3-derivatans-definition-2026-12-09.test.js` kontrollerar självrättningen med talsvar, enheter, uttryck i olika ordning, mängder, ordnade svar och flerval.
- `facit-rubriker`, `ma3-niva3-tunna` och `ma3-derivatans-definition-2026-12-07` går också igenom.

Validatorn har inga anmärkningar på de nya korten.

Efter omgången har området 101 kort, fördelade så här på nivå 1–5: 31/33/22/14/1.
