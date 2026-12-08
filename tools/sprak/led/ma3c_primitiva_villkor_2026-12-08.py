"""Ledtrådar Ma3c primitiva_villkor (8 december 2026), omgång 26.

Sju kort hade exakt samma mall: ”Bestäm först en primitiv funktion med konstanten C. Sätt sedan in villkoret … för att
bestämma konstanten.” Tre hade ”Höj exponenten med 1 och dividera med den nya exponenten. Använd sedan villkoret för
C.”, tre ”Integrera potensfunktionen och bestäm sedan integrationskonstanten från startvärdet.” och fem en variant av
”Bestäm först den allmänna primitiva funktionen och använd sedan …”. 3.240 hade en lång allmän regeltext. Flera hade
x, F och C som vanlig text. Varje kort får en ledtråd för just sin funktion och sitt villkor.
"""

L = {
    '3.22': r'En primitiv funktion till \(3x^2\) är \(x^3\). Vad blir \(F(0)\) med konstanten kvar?',
    '3.28': r'Skriv \(F(x)=x^2+3x+C\) och sätt in \(x=1\). Summan ska bli 0.',
    '3.34': r'När du tar fram en primitiv funktion till \(e^{2x}\) delar du med 2. Tänk på att \(e^0=1\).',
    '3.81': r'Skriv \(F(x)=x^2-3x+C\) och sätt in \(x=2\). Värdet ska bli 5.',
    '3.88': r'Ta fram \(F\) term för term med \(C\) kvar. Vad blir \(F(1)\)?',
    '3.154': r'Vad blir \(F(1)\) om \(F(x)=x^2+3x+C\)? Sätt det lika med 5.',
    '3.166': r'\(2e^x\) är sin egen primitiva funktion, frånsett konstanten. Vad blir \(F(0)\)?',
    '3.240': r'Bestäm \(C\) med \(F(0)=1\). Räkna sedan ut \(F(2)\) och jämför med 1.',
    '3.310': r'Vilken funktion har derivatan \(6x-2\)? Bestäm sedan \(C\) med \(F(1)=5\).',
    '3.313': r'Var har \(F\) sitt lokala minimum? Lös \(F^{\prime}(x)=0\) och undersök tecknet.',
    '3.314': r'Punkten \((2,\,5)\) betyder att \(F(2)=5\). Ta fram \(F\) med \(C\) kvar först.',
    '3.354': r'Punkten \((1,\,2)\) ger \(F(1)=2\). Vilken funktion har derivatan \(3x^2\)?',
    '3.418': r'Ta fram \(F(x)=x^3-2x^2+C\) och sätt in punktens koordinater.',
    '3.615': r'Villkoret \(F(0)=0\) gör det lätt: vad blir \(C\) när alla termer med \(x\) är 0?',
    '3.741': r'En primitiv funktion till \(x^2\) har nämnaren 3. Vad blir \(F(0)\)?',
    '3.800': r'Vilken funktion har derivatan \(4x\)? Sätt in \(x=0\) och använd \(F(0)=2\).',
    '3.825': r'Sätt in \(x=1\) i \(F(x)=3x^2+C\) och sätt värdet lika med 5.',
    '3.832': r'Skriv \(F(x)=x^2+C\). Villkoret \(F(0)=1\) ger \(C\) direkt.',
    '3.861': r'Bestäm \(C\) med \(F(0)=2\) och sätt sedan in \(x=1\) i \(F(x)=x^2+C\).',
    '3.862': r'En primitiv funktion till \(9x^2\) är \(3x^3\). Startvärdet \(F(0)=-1\) ger konstanten.',
    '3.874': r'Ta fram \(F\) term för term med \(C\) kvar. Använd \(F(1)=7\) och sätt sedan in \(x=2\).',
    '3.875': r'Skriv \(F(x)=x^3+C\). Vad blir \(C\) när \(F(0)=-1\)?',
    '3.945': r'Skriv \(F(x)=3x^3+C\) och använd \(F(0)=2\). Sätt sedan in \(x=1\).',
    '3.1010': r'Skriv \(F(x)=x^4+C\) och bestäm \(C\) med villkoret innan du sätter in \(x=2\).',
    '3.1012': r'Skriv \(F(x)=2x^3-x^2+C\). Villkoret \(F(1)=2\) ger \(C\).',
    '3.1013': r'Bestäm \(C\) med \(F(1)=3\) innan du sätter in \(x=2\) i \(F(x)=x^4+C\).',
    '3.1074': r'Med \(F(x)=x^2+C\) ger \(F(0)=2\) konstanten direkt. Sätt sedan in \(x=2\).',
    '3.1156': r'Sätt in \(x=0\) i \(F(x)=x^2+C\). Vad återstår av uttrycket?',
    '3.1195': r'Läs av var kurvorna skär \(y\)-axeln, där \(x=0\).',
    '3.1196': r'Derivatan är 2 överallt. Hur mycket ändras \(F\) när \(x\) ökar från 3 till 4?',
    '3.1198': r'Du behöver bestämma både \(a\) och integrationskonstanten. Använd båda punkterna.',
    '3.1199': r'Skriv \(F(x)=x^2+C\) och beräkna integralen från 0 till 2 med \(C\) kvar.',
    '3.1259': r'Ta fram \(f(x)\) med en konstant \(C\). Punkten \((2,\,5)\) ger ett villkor för \(C\).',
    '5.08': r'Villkoret \(F(1)=10\) bestämmer den annars fria konstanten.',
}
