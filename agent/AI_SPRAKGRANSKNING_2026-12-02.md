# AI-banken: språkgranskning och åtgärder (2026-12-02)

Användaren bad om en översiktlig språklig granskning av hela AI-banken och sedan ”Ja, åtgärda allt”. Granskningen: alla
uppgiftstexter lästa (spelträden delvis avkortade), facit, ledtrådar och kommentarer som stickprov, och maskinella
sökningar i allt. Inga stavfel hittades.

Skript: `tools/ai-sprak-hela-banken-2026-12-02.py` (idempotent; därefter `bygg-ai-nivaer-2026-11-11.py`).
Test: `tools/ai-sprak-hela-banken-2026-12-02.test.js`. 235 uppgifter ändrade.

- **Fel:** sju delfrågor på papper hänvisade till alternativ som bara finns i Kunskapsgymmet (0.01 b, 0.07 b, 0.08 a–b,
  0.46 b, 0.48 a, 0.54 c) och är nu ”Ge ett exempel på …”. Språkfel i 3.16, 1.36, 1.47, 1.72, 1.69, 4.08, 2.122 och 0.43.
- **Avslöjade svar på papper** borttagna ur 2.16 c, 2.19 c, 2.119 d, 3.73–3.77, 3.80 b och e, 4.12 c, 4.23 d, 4.27 d, 4.64 c och
  4.72 c. Delkorten har talen kvar, eftersom de ska vara självbärande.
- **Maskininlärning:** inledningarna i 4.01–4.08, matris-, kNN-, k-means- och gradientförklaringarna och ”alltså andelen …” är
  borta (de står i facit och på formelbladet). A–D är borta ur papperstexten i 55 uppgifter, 87 delfrågor; flervalen finns i
  Kunskapsgymmet. Frågor som behövde alternativen är omskrivna på papper (4.05 c, 4.13 c, 4.33 b–c, 4.35, 4.47 c, 4.51 b,
  4.55 a, 4.68 c, 4.90 d, 4.94 b–c).
- **Enhetligt:** ”Vilket värde får roten?” i minimaxuppgifterna, och 39 spelträd som då fick samma text har egna korta
  sammanhang. ”Hittar” i stället för ”returnerar”, ”falskt positivt”, ”8-pusslet”, ”Anta”, mellanslag kring likhetstecken.
- **”Motivera.”** står en gång per uppgift i 0.*, och sökmetoderna räknas upp en gång i 0.57–0.60.
- Papperstexten i maskininlärningen: i snitt 541 → 343 tecken per uppgift.
- Det enda ändrade svaret är ordformen i 4.30 a, ”Falskt negativt (FN)”.

## ”Pröva på kartan” borttaget (användarbeslut samma dag)

Stycket ställde och besvarade en extra fråga sist i facit till 187 labyrintuppgifter och på varje delkort. Det är borttaget, och
`ai_labyrintdidaktik.tillampning` skapar det inte längre. De 60 jämförelsebilderna (BFS/DFS eller girig bäst först/A*) är
oförändrade. De elva BFS- och DFS-labyrinter som saknar bild har i stället raden ”BFS: 11 undersökta rutor, 8 steg. DFS: …”.
Bild och rad står bara sist i huvudfacit och på sista delkortet, så att de inte avslöjar en senare delfråga.
