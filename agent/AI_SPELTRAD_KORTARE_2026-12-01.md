# AI spelträd (minimax och alfa–beta): kortare uppgifter (2026-12-01)

Användaren, efter kortningen av kapitel 1 (`AI_KAP1_KORTARE_2026-12-01.md`): ”Har du gjort samma språkförbättring i
minimax-uppgifterna? Annars gör det också.” Spelträden är kapitel 3 i banken (läraren kallar dem ”kapitel 2”):
255 uppgifter i korten Minimax (`minimax`) och Alfa–beta (`alfa_beta`).

Skript: `tools/ai-speltrad-kortare-2026-12-01.py` (torrkörning utan `--skriv`, idempotent), därefter
`tools/bygg-ai-nivaer-2026-11-11.py` (byteidentisk). Test: `tools/ai-speltrad-kortare-2026-12-01.test.js`.
Lista för äldre tester: `tools/ai-speltrad-kortare-2026-12-01.cjs` (används via `ai-kap1-kortare-2026-12-01.cjs`).

## Ändringar

1. **Instruktionsmeningarna borta (251 uppgifter).** Byggkedjan (`ai_bankredigering.INTROS`) hade bytt den korta
   meningen mot två meningar ur sex varianter, till exempel ”Följ alfa–beta från vänster till höger. Håll reda på
   vilka slutlägen sökningen faktiskt behöver läsa.” Nu står ”Spelträdet söks igenom med minimax.” eller
   ”Spelträdet söks igenom med alfa–beta-beskärning (vänster gren först).”, som i förebilden 1.92. Varianterna är
   borttagna ur `INTROS`, så nivåskriptet byter inte tillbaka. Figuren visar MAX och MIN på varje nivå.
2. **Sammanhangen står kvar.** Enligt beslutet om spelträd (2026-11-23) säger uppgiften vem som är MAX och MIN, vem
   som börjar och vad talen betyder. De meningarna behövs för frågan och är inte kortade.
3. **Öppna frågor på papper.** A–D-alternativen är borttagna ur `t` i 60 delfrågor i 50 uppgifter, och facits
   A:–D:-kommentarer för samma delar är borttagna. Kunskapsgymmets delkort har kvar sina flerval. Undantag:
   påståendelistan 3.14 b (A–D står kvar, papperstexten ”Vilka av påståendena om alfa–beta stämmer?”). 3.34 c och
   3.59 b blir öppna; där beskärs bara ett löv, så svaret är entydigt. 17 ja/nej-frågor har fått ”Motivera.” på
   papper (3.54 b, 3.56 b, 3.57 a–b, 3.58 b, 3.66–3.69 b, 3.70 c, 3.73–3.75 b–c, 3.80 b).
4. **Svar med bokstav utskrivna.** Huvudfacit och delkort i 3.10 b, 3.12 c och 3.21 c svarade ”A.” eller ”B.”, fast
   Kunskapsgymmet blandar alternativen. Nu står svaret i text.
5. **Handskrivet:** 3.79 och 3.80 har kortare inledning. 3.05 a heter ”Vilket värde får roten?”, eftersom 3.04 och
   3.05 (olika träd) annars fick exakt samma text.

## Resultat

- Synlig papperstext i kapitlet: 72 703 → 59 076 tecken, i snitt 285 → 232 per uppgift. Kunskapsgymmets gemensamma
  inledning: i snitt 195 → 160 tecken.
- Bara `t`, `spelIntro`, `s` och delkortens `fraga` och `s` är ändrade. Inga svar, alternativ, nivåer, poäng eller
  id:n, och inget utanför kapitel 3.

## Kontroll

- 25 AI-testfiler gröna (164 tester), `granska-uppgifter.js` AI 0/0/0, `node --check`. Nivåskriptet ger en
  byteidentisk bank; `ai-kap1-kortare` och `bygg-ai-efterbearbetning` ändrar inget.
