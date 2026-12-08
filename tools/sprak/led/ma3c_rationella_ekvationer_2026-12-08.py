"""Ledtrådar Ma3c rationella_ekvationer (8 december 2026), omgång 24.

Sju kort hade samma mall (”Definitionsmängden hör till det ursprungliga uttrycket. Skriv därför förbjudna värden först
…”, ibland med ”Tänk så här:” eller ”Viktigt steg:” först), och fyra hade ”Bestäm vilka x-värden som är förbjudna och
multiplicera sedan ekvationen med minsta gemensamma nämnare”. ”Förbjudna x-värden” ska inte användas (felrapport Ma3
1.28). 1.292 har inga nämnare med x men fick ändå ledtråden om förbjudna värden. 1.147 hade ”alltså” och gav svaret.
Varje kort får en ledtråd för just sin ekvation.
"""

L = {
    '1.13': r'Nämnarna är 0 för \(x=1\) och \(x=-1\). Multiplicera alla termer med \((x-1)(x+1)\).',
    '1.58': r'Multiplicera varje term med \((x+1)(x-1)\). Du får en andragradsekvation.',
    '1.63': r'Multiplicera båda leden med \((x-2)(x+1)\), eller korsmultiplicera.',
    '1.68': r'Multiplicera båda leden med \(x-1\). Kontrollera att svaret inte gör nämnaren 0.',
    '1.120': r'Vilket tal ska \(x-1\) vara för att \(\frac{2}{x-1}\) ska bli 1?',
    '1.123': r'Multiplicera båda leden med \(x-2\) och lös den linjära ekvationen.',
    '1.126': 'Lägg först ihop de två bråken. De har samma nämnare.',
    '1.129': r'Multiplicera båda leden med \(x+1\). Kontrollera att svaret inte är \(x=-1\).',
    '1.132': r'Multiplicera alla termer med \((x-2)(x+1)\) och lös andragradsekvationen med pq-formeln.',
    '1.138': r'Sätt \(\frac{2a+1}{a-3}=5\) och multiplicera båda leden med \(a-3\).',
    '1.147': r'Vad händer med \(\frac{x^2-1}{x-1}\) när \(x=1\)? Går det att sätta in \(x=1\) i \(x+1\)?',
    '1.202': r'Vilka faktorer i nämnaren gör uttrycket odefinierat för \(x=0\), \(x=2\) och \(x=5\)? Vilken faktor i täljaren ger 0 när \(x=4\)?',
    '1.206': r'Multiplicera alla termer med \(3(x-2)(x+1)\). Glöm inte högerledet.',
    '1.258': r'Sätt \(\frac{4}{x}=x-1\) och multiplicera båda leden med \(x\). Lös andragradsekvationen med pq-formeln.',
    '1.292': 'Multiplicera båda leden med 6, så försvinner nämnarna.',
    '1.414': r'Multiplicera båda leden med \(x-2\). Svaret får inte vara \(x=2\).',
    '1.423': r'Efter omskrivning får du en andragradsekvation. Tänk både på dubbelrot och på fallet att en av rötterna är \(x=1\).',
    '1.429': r'Ett nollställe ger en faktor i täljaren, och de \(x\) där uttrycket inte är definierat ger faktorer i nämnaren.',
    '1.507': r'Multiplicera båda leden med \(x-1\). Vilken linjär ekvation blir kvar?',
    '1.532': r'Två bråk med täljaren 1 är lika när nämnarna är lika. Vad ska \(x-2\) vara?',
    '1.533': r'Multiplicera båda leden med \(x-1\) och samla \(x\)-termerna i ett led.',
    '1.535': r'Ett bråk är 0 när täljaren är 0. Vilka nollställen har \(x^2-4\), och gör något av dem nämnaren 0?',
    '1.992': r'Samma nämnare i båda leden ger \(x^2=9\). Vilken av lösningarna gör nämnaren 0?',
}
