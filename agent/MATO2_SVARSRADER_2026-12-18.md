# Ma4: svarsrad i alla facit (2026-12-18, pågår)

FACITMALL kräver en svarsrad, `<p class="facit-svar"><strong>Svar:</strong> …</p>`, sist i varje facit. Facit med
deluppgifter ska ha en svarsrad per del. I Ma4 (`uppgiftermato2.js`) saknade 1177 facit och 1278 deluppgifter i
spelläget svarsraden.

Arbetet görs kapitel för kapitel (fältet `kap`):

| kap | facit utan svarsrad | deluppgifter utan svarsrad |
|---|---|---|
| 1 | 36 | 0 |
| 2 | 257 | 268 |
| 3 | 265 | 272 |
| 4 | 241 | 273 |
| 5 | 378 | 465 |

Skript: `tools/mato2-svarsrader-2026-12-18.py`. Det kan köras om. Varje steg hoppar över det som redan är gjort, så
`SVAR` och `SPEL` fylls på för nästa kapitel. Test: `tools/mato2-svarsrader-2026-12-18.test.js`. Mängden `KLARA` i
testet anger vilka kapitel som är färdiga.

Gemensamma funktioner för svarsrader ligger i `tools/sprak/svarsrader.py`. Banken skrivs med
`tools/sprak/strangbyte.py`.

## Runda 1: kapitel 1, struktur och svarsradens form

- **Kapitel 1**: alla 36 facit har fått en handskriven svarsrad.
  - Identitetsbevis får det avgörande ledet, till exempel \(\frac{2\sin^2x}{2\sin x\cos x}=\tan x\).
  - Antalsfrågor får alla fall, till exempel ”0 lösningar om \(|B|\lt1\), 2 om \(|B|=1\) och 4 om \(|B|\gt1\)”.
- **1.510**: facit bestod bara av allmänna meningar utan någon omskrivning. Nu finns uträkningen.
- **Svarsradens form**:
  - 104 rader av typen `<strong>…</strong>` och 20 av typen `<strong>Svar: …</strong>` har standardformen.
  - Formler i display (`\[…\]`) i svarsraden står nu i texten.
  - ”Svar:” sist i ett steg i 17 facit och deluppgifter har blivit en egen svarsrad. Så har också ”Svar:” i ett vanligt
    stycke (4.09).
  - 82 facit med ”Svar:” i ett vanligt stycke fick klassen `facit-svar`.
  - Den tomma svarsraden i 1.699 har nu svaret.
  - ”tecken: positiv, integralvärde: …” i 4.624 och 4.626 är nu en mening.
- **Struktur**:
  - I 194 facit stod en del av stegen utanför sin `facit-del`, eller låg delarna inne i en yttre `facit-arbete`. Stegen
    ligger nu i sin del, och texten är oförändrad.
  - Sju facit hade fel delar och är ombyggda för hand:
    - I 1.11 och 1.294 saknades a-delen, och ”För b) löser vi” hade blivit en egen del.
    - I 2.106 och 2.240 saknades a- och b-delen.
    - I 4.195 stod b och c inne i a-delen.
    - I 4.137 saknade b-delen en arbetsyta.
    - I 4.129 låg delarna inne i varandra.
  - **4.05**: rötterna mitt i meningen ”Därför måste även … vara rötter” var märkta som svarsrad. Meningen är hel igen,
    och a-delen har fått ett svar.
  - **Facit med svar i bara några delar**: 1.76 och 3.120 har fått svar i de övriga delarna.

### Kontroller

- 423 kort är ändrade.
- KaTeX: 7034 formler i de ändrade korten, inklusive deluppgifterna, ger 0 fel.
- Självrättningskontrollen för Kunskapsgymmet ger 4353 kort och 0 fel, både före och efter ändringen.
