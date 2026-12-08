"""Ledtrådar Ma3c kontinuitet (8 december 2026), omgång 23.

Elva kort hade ordagrant samma ledtråd (”Jämför vänstergränsvärde, högergränsvärde och funktionsvärde i den aktuella
punkten. För kontinuitet måste alla tre finnas och vara lika.”), och fem hade en lång mall som började med ”Tänk så
här:” eller ”Viktigt steg:”. 1.19 började med ”Begrepp:”, 1.260 och 1.278 hade samma ledtråd med ”dessutom”, och 1.160
avslöjade svaret (”Nej.”). Varje kort får en ledtråd för just sin uppgift.
"""

L = {
    '1.24': r'Gränsvärdet när \(x\to\infty\) bestäms av \(x^2\)-termerna. För att hålet vid \(x=1\) ska gå att fylla måste täljaren vara 0 där.',
    '1.59': r'Den vänstra delen ger \(2\cdot1+3\) när \(x\) närmar sig 1. Vilket \(c\) gör att den högra delen ger samma värde?',
    '1.64': r'Vilket värde närmar sig \(x-2\) när \(x\) går mot 1? Det ska vara lika med \(1^2+c\).',
    '1.69': 'Gränsvärdet ser du på var grafen pekar mot hålet. Funktionsvärdet är den fyllda punkten.',
    '1.74': r'Följ grafen mot hålet vid \(x=-1\) från båda håll. Ligger den fyllda punkten på samma höjd som hålet?',
    '1.79': r'Faktorisera täljaren med konjugatregeln och förkorta. Vad blir kvar när \(x\) går mot \(a\)?',
    '1.99': r'Faktorisera \(x^2-4\) med konjugatregeln och förkorta bort \(x-2\).',
    '1.259': r'Vilket \(y\)-värde närmar sig grafen när \(x\) kommer nära 3? Jämför med det förkortade uttrycket.',
    '1.262': r'Nämnaren \(x^2-4\) är 0 för två värden på \(x\). Kan någon av dess faktorer förkortas bort mot täljaren?',
    '1.263': r'Sätt in \(x=1\) i båda uttrycken. Vilket samband mellan \(a\) och \(b\) gör att de ger samma värde?',
    '1.416': r'Vilket värde närmar sig \(ax+1\) när \(x\) går mot 2? Det ska vara lika med 7.',
    '1.484': r'Vilket värde närmar sig \(x+2\) när \(x\) går mot 1 från vänster? Jämför med \(f(1)=3\).',
    '1.118': r'Faktorisera \(x^2-9\) och förkorta. Vilket värde närmar sig uttrycket när \(x\) går mot 3?',
    '1.124': r'Jämför funktionsvärdet \(f(a)\) med det värde som \(f(x)\) närmar sig när \(x\) går mot \(a\).',
    '1.127': r'Gränsvärdet beror på var grafen pekar, inte på den fyllda punkten. Vilken punkt visar \(f(1)\)?',
    '1.133': r'Vilket värde närmar sig \(x^2+1\) när \(x\) går mot 2? Vilket \(a\) gör att \(ax-1\) får samma värde?',
    '1.142': r'Villkoret \(f(0)=1\) ger \(b\) direkt. Använd sedan att delarna ska mötas vid \(x=1\).',
    '1.19': r'Gränsvärdet avgörs av var grafen pekar när \(x\) närmar sig 2. Jämför det med den fyllda punkten.',
    '1.260': r'Sätt in \(x=2\) i \(x^2+1\). Vilket \(a\) gör att \(ax-1\) ger samma värde?',
    '1.278': r'Den högra delen ska närma sig \(f(2)=2^2+1\) när \(x\) går mot 2. Lös ut \(a\).',
    '1.279': r'Använd en skarv i taget. Vid \(x=3\) finns bara \(a\) som okänd, så börja där.',
    '1.160': r'Räcker det att båda värdena finns? Föreställ dig en graf med ett hål och en fylld punkt på olika höjd.',
}
