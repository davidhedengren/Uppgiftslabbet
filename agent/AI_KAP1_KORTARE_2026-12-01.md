# AI kapitel 1: kortare uppgifter (2026-12-01)

Användaren: uppgifterna om sökalgoritmer (BFS, DFS, köer och stackar) har alldeles för mycket text. Skriv bara det
som behövs för frågan, som i förebilden 1.92: ”Trädet visar hur mapparna på ett USB-minne ligger i varandra. Trädet
söks igenom med BFS (vänster gren först), och sökningen stoppar när H hittas.” Köer, stackar och uttagsordning ska
bara beskrivas där det spelar roll för frågan. Flerval passar bäst i Kunskapsgymmet; i Uppgiftslabbet får det gärna
vara öppna frågor. Tillägg samma dag: riktningarna (grannordningen) kan stå i Kunskapsgymmets text, och facit i
Uppgiftslabbet ska säga att vi utgår från en viss ordning, så att eleverna förstår att det beror på hur algoritmen
är programmerad. Att jämföra flera algoritmer i samma labyrint är det mest värdefulla.

(Användaren kallade det ”kapitel 2”. I banken är det kapitel 1 Oinformerad sökning: `ko_stack`, `bfs`, `dfs`,
uppgifterna 1.01–1.108. Förebilden 1.92 ligger där.)

Skript: `tools/ai-kap1-kortare-2026-12-01.py` (torrkörning utan `--skriv`, idempotent). Test:
`tools/ai-kap1-kortare-2026-12-01.test.js`. Gemensamma listor för äldre tester: `tools/ai-kap1-kortare-2026-12-01.cjs`.

## Ändringar (97 av 108 uppgifter)

1. **”Att fundera på …” borta ur uppgiften** (47 labyrinter). Jämförelsen BFS/DFS står kvar i facit under ”Pröva på
   kartan”. `ai_labyrintdidaktik.tillampning` lägger inte längre in stycket i kapitel 1, så nivåskriptet kan köras om
   (kontrollerat: byteidentisk bank).
2. **Grannordningen ↑ → ↓ ← ur labyrintuppgifterna.** De fyra varianterna (”Utgå från start och spåra BFS genom
   gångarna. Pröva upp, höger, ned och vänster …”, ”Följ kön från den gröna startrutan …” osv.) är nu ”Labyrinten söks
   igenom med BFS.” / ”… med DFS.”, eller sammanhanget plus ”Den söker med BFS.”. Kunskapsgymmet: varje delkort har
   ”Grannarna prövas i ordningen ↑ → ↓ ←.” först i `kgInstruktion`. Uppgiftslabbet: huvudfacit inleds med
   `<p class="facit-forutsattning"><strong>Grannordning:</strong> …</p>` som säger att ordningen bestäms av hur
   algoritmen är programmerad. Undantag där ordningen är frågan: 1.16 (”Grannordningen är ↑ → ↓ ←.” står kvar, eftersom
   c ändrar den), 1.18 och 1.99 (två ordningar i frågorna). 1.105 och 1.106 (öppna rutnät) påverkas inte av ordningen.
   Träd har kvar ”(vänster gren först)” som i förebilden.
3. **Öppna frågor på papper.** A–D-alternativen (`p.ul-alt`) är borttagna ur `t` i 117 delfrågor i 83 uppgifter, och
   facits A:–D:-kommentarer för samma delar är borttagna. Kunskapsgymmets delkort har kvar sina flerval oförändrade.
   Flervalet står kvar på papper för påståendelistorna 1.08 a, 1.11 c och 1.18 c och för 1.15 c och 1.30 c, där en
   öppen fråga (”Vilken vit ruta tas aldrig ut …?”) kan ha flera rätta svar. Ja/nej- och resonemangsfrågor har fått
   ”Motivera.” (1.60 a–b, 1.68 c, 1.97 a–b, 1.99 c, 1.104 c, 1.108 d). Frågor som bara gick att besvara med alternativen
   är omskrivna på papper: 1.58 b, 1.98 c, 1.99 c, 1.104 c, 1.105 c.
4. **Facit med bokstav som svar** är utskrivna: 1.13 c och 1.23 c (huvudfacit och delkort), och delkortsfacit i
   1.11 c och 1.18 c, som svarade ”A och B”/”B och C” fast Kunskapsgymmet blandar alternativen.
5. **Kortare inledningar** (exempel): stackmeningen ”Noderna sparas i en stack, och barnen läggs in så att det vänstra
   barnet hamnar överst” → ”med en stack” (1.29, 1.36, 1.47, 1.72), tabellanvisningen flyttad från inledningen till
   tabellfrågan (1.04, 1.05, 1.13, 1.23, 1.29), 1.107 utan namnlistan för tio personer, 1.108, 1.68, 1.70, 1.74 och
   1.104 utan förklaringar som var själva lärdomen (”BFS bryr sig inte om kostnaden”).

Behållet med flit: felrapporten 1.14 b (2026-11-12): delkortet har kvar ”S och A är redan uttagna.”; felrapporten
1.60 a: 1.18, 1.60 och 1.99 har kvar en kort förklaring av ordet grannordning.

## Resultat

- Synlig papperstext i kapitel 1 (utan figurer och tabeller): 44 427 → 26 879 tecken, i snitt 411 → 249 per uppgift.
  Kunskapsgymmets gemensamma inledning: i snitt 178 → 85 tecken.
- Bara textfälten `t`, `s`, `spelIntro` och delkortens `fraga`, `kgInstruktion` och `s` är ändrade. Inga svar,
  alternativ, nivåer, poäng eller ID:n, och inget utanför kapitel 1.

## Kontroll

- Alla 25 AI-relaterade testfiler är gröna. Äldre tester som låste den gamla texten frågar nu efter det nya formatet
  (kommentar i varje): `ai-expansion`, `ai-kunskapsgymmet`, `ai-pafyllnad`, `-2`, `-3`, `ai-sjalvrattning`,
  `ai-labyrinter-2026-11-26`, `fellogg-2026-11-12-1841`.
- `granska-uppgifter.js`: AI 0 fel (som före). `node --check`. `bygg-ai-nivaer-2026-11-11.py` omkörd: byteidentisk.
- Renderat och läst: 1.06 (papper och facit), 1.13 i Kunskapsgymmets riktiga vy (`selectCourse('ai')`, delkort c),
  1.83 som delkort. Kunskapsgymmets webbläsartest `ai1-kurs-2026-11-11.browser.cjs` kunde inte köras (Playwright saknas
  på `Hedav`).

## Fynd, inte åtgärdat

Användaren tror att labyrinterna redan består av gångar utan att flera vita rutor ligger bredvid varandra. 30 av 47
labyrinter i kapitel 1 har minst ett öppet 2 × 2-block av gångrutor (flest: 1.07 med 7, 1.25 med 6, 1.103 med 5,
1.104 med 11; 1.105 och 1.106 är öppna rutnät med flit). Att rita om dem kräver nya facit och svar och är ett eget
arbete.
