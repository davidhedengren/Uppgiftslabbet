"""Språkomskrivning Ma3c problemlosning_derivata (8 december 2026), omgång 22.

2.351, 3.111 och 2.723 hade ”ges av” (”Funktionen f ges av” togs bort efter felrapport 1.65). 3.444 hade
”För en produktionsmodell är vinstens derivata” och ”produktionsnivå”, och 3.459 ”i det relevanta prisintervallet”.
Det låter som en lärobok som översatts maskinellt. 2.552 började frågan med ”Utvärdera hur väl …”. 3.1247 och
3.1187 (figurens beskrivning) hade det förbjudna ”ungefär”. Svaren ändras inte.
"""

BYT = {
    '2.351': [('<p>En bolls höjd över marken ges av</p>',
               r'<p>En boll kastas rakt uppåt. Efter \(t\) sekunder är bollens höjd över marken \(h(t)\) meter, där</p>'),
              ('<p>Bestäm när bollen stiger respektive sjunker och bestäm dess största höjd.</p>',
               '<p>När stiger bollen, och när sjunker den? Bestäm också bollens största höjd.</p>')],
    '3.111': [(r'Dess läge efter \(t\) sekunder ges av</p>', r'Läget efter \(t\) sekunder är</p>')],
    '2.723': [(r'Funktionerna \(f\) och \(g\) ges av \(f(x)=x^2\) och \(g(x)=4x+1\). Vid vilket x-värde har graferna tangenter med samma lutning?',
               r'För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^2\) och \(g(x)=4x+1\).</p><p>För vilket \(x\) har graferna tangenter med samma lutning?')],
    '3.444': [(r'<p>För en produktionsmodell är vinstens derivata</p>',
               r'<p>Ett företag tillverkar \(x\) enheter av en vara. För vinstens derivata gäller att</p>'),
              ('<p>Vid vilken produktionsnivå slutar vinsten att öka och börjar minska?</p>',
               '<p>Vid hur många tillverkade enheter slutar vinsten att öka och börjar minska?</p>')],
    '3.459': [(r'<p>För en båtuthyrares intäkt \(I(p)\) gäller i det relevanta prisintervallet</p>',
               r'<p>En båtuthyrares intäkt \(I(p)\) kr beror på priset \(p\) kr. För derivatan gäller att</p>')],
    '2.552': [('<p>Utvärdera hur väl modellen stämmer med verkligheten när barnet är några veckor gammalt.</p>',
               '<p>Hur väl stämmer modellen när barnet är några veckor gammalt? Motivera.</p>')],
    '3.1247': [('om temperaturen fortsätter att ändras ungefär lika snabbt.', 'om temperaturen fortsätter att ändras lika snabbt.')],
    '3.1187': [('Ringens area är ungefär omkretsen gånger Δr.', 'Ringens area är nästan lika med omkretsen gånger Δr.')],
}

KG = {}
