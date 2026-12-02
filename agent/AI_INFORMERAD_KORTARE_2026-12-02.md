# AI: gånglabyrinter och korta texter även i informerad sökning (2026-12-02)

Användaren: ”Är inte labyrinterna fortfarande olika instruktionen? Det är mycket text, och malltext som 'att fundera på'
osv. Sedan är det många labyrinter som fortfarande har flera vita rutor i anslutning till varandra och inte tydliga
gångar.”

Det stämde. Arbetet 2026-12-01 (`AI_KAP1_KORTARE`, `AI_GANGAR`) gällde bara id 1.* (BFS, DFS, köer och stackar). Områdena
prioritetsköer, heuristik och f-värden, girig bäst först och A*, och viktade vägar (188 uppgifter, id 2.*) hade kvar
”Att fundera på” i alla 137 labyrinter, och 72 av dem hade öppna 2 × 2-block. Lärarens kapitel 2 omfattar alla dessa.

Ordning: `tools/bygg-ai-gangar-astar-2026-12-02.py --skriv`, `tools/ai-informerad-kortare-2026-12-02.py --skriv`,
`tools/bygg-ai-nivaer-2026-11-11.py`. Hela kedjan är idempotent (byteidentisk bank vid omkörning).

## 1. 72 omritade labyrinter

- Kartorna står i `tools/ai-gangar-astar.json` (17 av dem även i `ai-labyrintval.json`). De är framsökta så att start,
  mål, storlek, terrängslag och talen är desamma. Vägar och summor i facit och frågor är översatta till den nya kartan.
- Nya svar finns bara i 2.17 c–d, 2.19 a, 2.28 a–b, 2.29 b, 2.76 b och 2.174 a–b. 2.09 har nya värden i tabellen men
  samma svar. Handskrivna delar: `tools/ai_gangar_astar_hand.py`.
- 2.58 och 2.76 hade g-värden som inte gick att få i labyrinten (Q låg 4 steg från start men hade g(n) = 3). Rättat.
- 1.105 och 1.106 är fortfarande öppna rutnät med flit.

## 2. Kortare texter (187 uppgifter)

- Papperstexten (utan figurer) i de fyra områdena: i snitt 512 → 237 tecken. Labyrinterna: 538 → 220.
- ”Att fundera på” är borta ur alla uppgifter, och `ai_labyrintdidaktik.tillampning` lägger inte längre in det någonstans.
  ”Pröva på kartan” står kvar i facit.
- ”Bestäm g(P).” i stället för de nio frågevarianterna, och korta sammanhang i stället för byggkedjans `BRIEFS`
  (2.123–2.152). De varianterna kom till efter felrapport 2.127 a (2026-11-27); kravet på korta texter är nyare.
- Definitionen av g(n) är borta. Terrängkostnad: ”Talet i en ruta är kostnaden för att gå in i den. Andra rutor kostar 1.”
- Regeln vid lika värden står i delkortens `kgInstruktion` och i en rad först i huvudfacit (”Regeln bestäms av hur
  algoritmen är programmerad”). Den står kvar i frågan i 2.17 och 2.28, i prioritetsköerna och i graferna.
- Notisen ”(h(n) är Manhattanavståndet till målet)” står kvar (felrapport 2.92 a).
- Öppna frågor på papper; flervalen finns i Kunskapsgymmet. Påståendelistorna 2.11 a, 2.16 c och 2.20 c har kvar A–D.

## Kontroll

- `tools/ai-gangar-astar-2026-12-02.test.js` läser kartan ur figuren och räknar om delsvaren med egna sökningar,
  kontrollerar varje väg och summa i facit, att inga öppna block finns och att allt hänger ihop.
- Alla AI-tester, `granska-uppgifter.js` (AI 0/0/0) och `node --check`. Äldre tester med gamla kartor eller texter är
  uppdaterade. Alla 72 kartor är granskade som bild, och 2.09, 2.146 (papper) och 2.41 (Kunskapsgymmet) är renderade.
