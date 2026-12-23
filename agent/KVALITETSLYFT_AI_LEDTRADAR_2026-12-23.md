# AI-banken: egna ledtrådar i delkorten (fas 4, 2026-12-23)

Användaren godkände 2026-12-23 att delkortens ledtrådar i AI-banken skrivs om. Efter fas 4 och 5 i december delade 690
delkort sin ledtråd med minst två andra delkort, och 102 delkort delade ledtråd parvis. Ett exempel är ”Räkna rader och
kolumner från P till målet …”, som stod på 24 delkort. Huvuduppgiftens ledtråd syns inte, eftersom Uppgiftslabbet visar
bara `t` och `s` och Kunskapsgymmet visar delkortens ledtrådar.

Ledtrådarna läggs i `tools/ai_egna_ledtradar.py`, med en nyckel per delkort (id + etikett). Det betyder att en ombyggnad
av banken behåller dem: `ai_kvalitetslyft.granska` läser tabellen, och byggkedjan
(`tools/bygg-ai-nivaer-2026-11-11.py`) skriver dem till delkorten. Varje ledtråd är skriven för hand. Den använder
uppgiftens egna noder, rutor och tal och pekar mot nästa steg utan att ge svaret. Notationen följer AI-reglerna:
f(n), g(n) och h(n), g(P) för en bestämd nod.

## Läge

Nästa: kapitel 2, `astar_varden`.
