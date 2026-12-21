# Fy2 Spolar: figurer där lindningsriktningen syns (2026-12-21)

Läraren skrev att bilderna i avsnittet Spolar inte var bra, eftersom det inte gick att se åt vilket håll spolarna
var lindade. Läraren pekade ut spole 1 i Fy2 3.97 som förebild och ville ha samma bild i Spolar. Figurerna där
spolen ses framifrån (magnetfältets riktning, 3.185–3.224 och 3.483) tyckte läraren var bra, och de är orörda.

## Förebilden (3.97)

- Främre halvvarv: mörk koppar `#a95628`, linjebredd 3,3. De går uppifrån och ned och buktar åt höger.
- Bakre halvvarv: ljus koppar `#cfac91`, linjebredd 2,3. De går nedifrån och upp och buktar åt vänster.
- Ingen pil eller text ovanpå lindningen.

## Ändringar

Verktyg: `tools/fy2-spolar-figurer-2026-12-21.py` (`--skriv`; en andra körning ändrar ingenting). Bytena görs
inom varje uppgifts objekt, eftersom 3.63 och 3.102 har exakt samma figur.

- **3.476–3.482:** varven var 14 lika ellipser utan fram- och baksida. De har ritats om som en lindning med
  11 varv i 3.97:s stil. Ledningarna sitter kvar upptill vid första varvet och nedtill vid sista. I 3.479
  ligger järnkärnan mellan de bakre och främre halvvarven, så att den syns inne i spolen.
  Läraren ville att strömmens riktning ska synas, inte bara storleken. Därför har båda ledningarna
  fått en röd pil: in i spolen upptill till vänster och ut nedtill till höger.
- **3.34, 3.63, 3.70, 3.99 och 3.102:** spolen var redan ritad som i 3.97, men en strömpil med ”I” låg ovanpå
  mittvarvet. Pilen sitter nu på den vänstra ledningen och pekar uppåt mot spolen, från batteriets pluspol.
  I 3.34 står ”I = 2,0 A” vid pilen, i stället för den lösa texten ”2,0 A”. Lindningen och batteriets poler är
  oförändrade. Strömmen går nedåt på varvens framsida, så den högra änden blir en nordpol, som i facit.
- **3.70:** frågan säger nu ”Strömriktningen är markerad i ledningen.” Facit innehöll text om rörelsemängd och
  positiv riktning, som inte hör till uppgiften. Det har skrivits om enligt facitmallen: följ strömmen,
  högerhandsregeln ger nordpolen till höger, och olika poler attraherar varandra. Svaret är oförändrat:
  magneten dras mot spolen.

## Inte ändrat

- Figurerna där spolen ses framifrån, eftersom läraren tyckte att de var bra.
- Spolarna i andra områden, till exempel induktion (3.16, 3.75, 3.92–3.97) och växelström (3.22). De har
  redan samma stil som 3.97.

## Kontroller

- `uppgifter2.js` är giltig JSON och `node --check` går igenom. `git diff --check` är rent.
- Inga figurtexter överlappar och inga hamnar utanför bilden (mätt i Chromium). Formlerna renderas med KaTeX.
- Uppgifterna 3.34, 3.63, 3.70, 3.97, 3.476, 3.478, 3.479 och 3.482 har renderats och granskats med facit.
- Fy2-testerna ger samma resultat som före ändringen.
- Regressionstest: `tools/fy2-spolar-figurer-2026-12-21.test.js`.
