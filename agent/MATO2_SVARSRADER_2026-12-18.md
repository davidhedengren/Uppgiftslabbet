# Ma4: svarsrad i alla facit (2026-12-18, klart: alla fem kapitel)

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

## Runda 2: kapitel 2

- **Svarsrader**: alla 247 facit i kapitel 2 har fått en handskriven svarsrad. Facit med delar har en per del.
  - Skissuppgifter får de punkter och egenskaper som skissen ska visa.
  - Modelleringsuppgifter får den färdiga modellen.
  - Resonemangsdelar får slutsatsen i en mening.
- **Deluppgifter i spelläget**: svaren härleds ur huvudfacitets delar. 23 deluppgifter, där huvudfacit har ett
  gemensamt svar, har fått egna svar (`SPEL`).
- **Åtta facit med alla svar i en enda del**: i 1.35, 1.113, 1.133, 1.136, 2.56, 2.85, 2.92 och 2.171 stod alla
  svar i a-delen, åtskilda av radbrytningar. Nu har varje del ett eget kort resonemang och ett eget svar
  (`HANDDELAR`).
- **Svar i räknarformat**: nio svar i deluppgifter är omskrivna, till exempel ”(8)/(5)+(4)/(5)*i” som
  \(\frac85+\frac45i\) (4.22, 4.119, 4.194) och ”ln(x)+1” (2.87). Dessutom är ”2*\pi/3” i 1.93 och
  ”e^x*x/(x+1)^2” i 2.197 omskrivna. Testet kontrollerar att inga svarsrader har räknarformat.
- **`tools/sprak/strangbyte.py`**: ett ändrat fält söks nu med sina citattecken, eftersom en deluppgifts facit
  kunde stå ordagrant inuti ett annat fält.

### Kontroller

- 257 kort är ändrade.
- KaTeX: 3921 formler ger 0 fel.
- Självrättningskontrollen för Kunskapsgymmet ger 4353 kort och 0 fel.

## Runda 3: kapitel 3 och facit som bara svarade på sista delen

- **Svarsrader**: alla 233 facit i kapitel 3 som saknade svar har fått ett handskrivet svar, ett per del.
  Deluppgifterna i spelläget har också svar.
- **Elva facit med alla svar i en enda del** (2.27, 2.65, 2.67, 2.82, 2.89, 2.94, 2.95, 2.114, 2.115, 2.120 och
  2.142) har fått riktiga delar med ett kort resonemang (`HANDDELAR`). Det har också 4.09 och 4.91, där delarna låg
  som facit inuti facit.
- **34 facit svarade bara på den sista deluppgiften**, till exempel 1.01 (”7 respektive -3”, men inget om amplitud,
  period och medellinje). Nu svarar de på alla delar (`HELSVAR`). Tio av dem ligger i kapitel 4 och 5.
- **Testet** tillåter inte längre att bara den sista delen har svar.
- \(f\'\) med omvänt snedstreck i 2.494 och 2.218 är rättat. Det gav en varning i KaTeX.

### Kontroller

- 268 kort är ändrade. KaTeX ger 0 fel, och självrättningskontrollen ger 4353 kort och 0 fel.
- Testlistan: bara `sprak-2026-11-17` ger fel, som tidigare.

## Runda 4: kapitel 4

- **Svarsrader**: alla 221 facit i kapitel 4 som saknade svar har fått ett handskrivet svar, ett per del.
  Deluppgifterna i spelläget har också svar.
- **13 facit med alla svar i en enda del** (3.04, 3.12, 3.15, 3.24, 3.45, 3.60, 3.65, 3.82, 3.85, 3.94, 3.112,
  3.134 och 3.140) har fått riktiga delar, med uträkningen utskriven i varje del (`HANDDELAR`).
- **Rättade formler**: 3.36 b och d och 3.144 saknade en parentes, 3.96 b saknade den övre gränsen och 3.165 d visade
  inte exponenten rätt.
- **Borttaget**: 3.135 handlar om medeltemperatur men slutade med ett råd om sannolikheter och spridningsmått.
- **Språk**: ”uttrycket är jämn/positiv” är rättat i 3.78, 3.108 och 3.114.

### Kontroller

- 222 kort är ändrade. KaTeX ger 0 fel på 3341 formler, och självrättningskontrollen ger 4353 kort och 0 fel.
- Testlistan: bara `sprak-2026-11-17` ger fel, som tidigare.

## Runda 5: kapitel 5, och Ma4 är klart

- **Svarsrader**: alla 351 facit i kapitel 5 som saknade svar har fått ett svar, ett per del. Deluppgifterna i
  spelläget har också svar. Nu finns det inget facit i Ma4 utan svarsrad.
- **Fel facit på fel kort**: 4.416 och 4.417 hade facit till 4.418, och 4.426 och 4.428 hade facit till 4.425. Alla
  sex har fått egna facit. 4.419, 4.421 och 4.422 hade en gemensam text utan uträkning och har också skrivits om.
- **34 facit där flera delar låg i samma del** har fått riktiga delar: 18 är handskrivna (`HANDDELAR`) och 16 är
  uppdelade vid radbrytningarna (`DELA_RADER`). 4.89 har dessutom fått del c) för sig.
- **Uppräkningar som blivit decimaltal** är rättade, till exempel \(2{,}2i\) som skulle vara 2 och 2i (4.81 och 4.285)
  och \(k=0{,}1,\dots,5\) (4.03, 4.326, 4.329, 1.615 och 1.618).
- **Koefficienten 1**: \(3+1i\) och \(7+0i\) skrivs nu \(3+i\) och \(7\) i 4.223–4.246, även i frågorna.
- Svaren i 4.223–4.238 är uträknade ur frågan och jämförda med det rätta svaret i kortet.

### Kontroller

- 353 kort är ändrade. KaTeX ger 0 fel på 5786 formler, och självrättningskontrollen ger 4353 kort och 0 fel.
- Testlistan: bara `sprak-2026-11-17` ger fel, som tidigare.

### Kvar i andra banker

- Uppräkningar som blivit decimaltal finns också i Matf1 (1.67, 1.169, 1.171, 1.172, 1.728 och 2.638) och Ma3c (3.737).
- Facit där bara vissa delar har svar finns i Ma2, Matf1, Ma3c och Fy1.
