"""Ledtrådar Ma2 jämföra exponential- och potensfunktioner (9 december 2026), omgång 10 i den löpande Ma2-påfyllnaden.

Många ledtrådar skrev x, t, 2x och x = 3 utan LaTeX (2.27, 2.68, 2.200, 2.202, 2.512, 2.577, 2.594, 2.801, 2.802, 2.803,
2.1188, 2.1189, 2.1190, 2.1192). 2.1183, 2.1185 och 2.1186 var mycket korta, 2.800 skrev ”Exponenten x sitter inte i
exponenten”, 2.757 hänvisade till ”ett digitalt verktyg” och 2.204 och 2.456 skrev ”ungefär”.
"""

L = {
    '2.27': r'Rita \(y=3x^2\) och \(y=2\cdot1{,}6^x\) i samma koordinatsystem och bestäm båda skärningspunkterna med \(x\ge0\). Pröva sedan ett \(x\)-värde i varje intervall.',
    '2.68': r'Beräkna \(f(x)\) och \(g(x)\) för samma \(x\)-värde och jämför. Vilken funktion som är störst kan ändras när \(x\) växer.',
    '2.200': r'Ett enda exempel kan inte visa att något gäller ”alltid”. Leta efter ett större \(x\) där \(2^x\) har hunnit förbi \(x^5\).',
    '2.202': r'Beräkna \(f(t)\) och \(g(t)\) för samma \(t\)-värde. Gör jämförelsen för sig vid \(t=5\) och vid \(t=15\).',
    '2.204': r'Bestäm var graferna till \(f\) och \(g\) skär varandra och kontrollera sedan de närmaste heltalen på båda sidor.',
    '2.456': r'Rita \(y=5x^2\) och \(y=2\cdot1{,}6^x\) och se var graferna skär varandra. Kontrollera sedan heltalen närmast skärningen.',
    '2.512': r'Hur många procent ökar \(x^4\) när \(x\) går från 100 till 101? Jämför med förändringsfaktorn för \(1{,}5^x\).',
    '2.577': r'Titta på var variabeln \(x\) står i formeln. Står den i basen eller i exponenten?',
    '2.594': r'Titta på var \(x\) står. I en exponentialfunktion står \(x\) i exponenten.',
    '2.757': r'Rita \(y=x^3\) och \(y=2^x\) och undersök även stora \(x\), till exempel upp till \(x=12\). Var skär graferna varandra?',
    '2.800': r'Här står \(x\) i basen, så det är en potensekvation. Upphöj båda leden till \(\frac{1}{1{,}5}\).',
    '2.801': r'Sätt in \(2x\) i stället för \(x\) och jämför \(f(2x)\) med \(f(x)\). För vilken typ av funktion blir kvoten alltid densamma?',
    '2.802': r'Vilket värde har funktionerna när \(x=0\)? Jämför \(a\cdot0^n\) med \(C\cdot b^0\).',
    '2.803': r'Börja med punkten där \(x=1\). Vad blir \(1^n\), oavsett vilket tal \(n\) är?',
    '2.1183': r'Står \(x\) i basen eller i exponenten? En potensfunktion har formen \(y=k\cdot x^n\).',
    '2.1185': r'\(x^2\) betyder \(x\cdot x\), medan \(2^x\) betyder att 2 multipliceras med sig själv \(x\) gånger.',
    '2.1186': r'Var står \(x\)? I en exponentialekvation är det exponenten som är okänd.',
    '2.1188': r'Jämför funktionerna för mycket stora \(x\), till exempel \(x=200\). Vilken av dem har en fast förändringsfaktor?',
    '2.1189': r'Pröva \(x=3\), \(x=4\) och \(x=5\) och jämför \(x^2\) med \(2^x\).',
    '2.1190': r'Beräkna \(P(t)\) och \(Q(t)\) för olika heltal \(t\), till exempel i en tabell. När blir \(P(t)\) större?',
    '2.1192': r'För potensfunktionen beror faktorn på kvoten \(\frac84\) mellan \(x\)-värdena. För exponentialfunktionen beror den på skillnaden \(8-4\).',
    '2.1194': r'Vad händer med \(x^n\) när \(x\) byts mot \(2x\)? Vilket \(n\) ger faktorn 8?',
}
