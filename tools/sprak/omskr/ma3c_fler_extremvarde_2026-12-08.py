"""Språkomskrivning Ma3c fler_extremvarde (8 december 2026), omgång 27.

3.98 hade ”Bestäm med derivata vilket x-värde …”, och 3.129 hade ”Arean av en rektangel med en viss fast omkrets kan
beskrivas av”. 3.161 bad eleven ”diskutera om modellen rimligen kan användas för alla x” med x som vanlig text. 3.68
frågade var K₂(x) ”överstiger värdet på K₁(x) med så mycket som möjligt”. 3.276 hade ”Antag att det större talet skrivs
först i differensen.” 3.383 avslutades med en metodinstruktion, och 3.460 hade svarsformen ”med två decimaler” i
frågan; den flyttas till kgInstruktion. 3.821 skrev ”x-värde” utan LaTeX, och 3.400 hade ”modellerar den genomsnittliga
kostnaden per producerad enhet”. Svaren ändras inte.
"""

BYT = {
    '3.98': [(r'<p>Bestäm med derivata vilket \(x\)-värde som ger störst vinst och ange den största vinsten enligt modellen.</p>',
              r'<p>Vilket värde på \(x\) ger störst vinst? Hur stor är vinsten då?</p>')],
    '3.129': [('<p>Arean av en rektangel med en viss fast omkrets kan beskrivas av</p>',
               r'<p>En rektangel har omkretsen 52 cm. Om den ena sidan är \(x\) cm är arean</p>'),
              (r'<p>Bestäm det värde på \(x\) som ger störst area.</p>', r'<p>Vilket värde på \(x\) ger störst area?</p>')],
    '3.161': [(r' Bestäm produktionen som maximerar vinsten och diskutera om modellen rimligen kan användas för alla x.</p>',
               r'</p><p>Hur många enheter ska tillverkas för att vinsten ska bli så stor som möjligt? Kan modellen gälla för alla \(x\)? Motivera.</p>')],
    '3.68': [(r'<p>På intervallet \(0\le x\le4\), för vilket \(x\) överstiger \(K_2(x)\) värdet på \(K_1(x)\) med så mycket som möjligt?</p>',
              r'<p>För vilket \(x\) i intervallet \(0\le x\le4\) är skillnaden \(K_2(x)-K_1(x)\) så stor som möjligt?</p>')],
    '3.276': [(' Bestäm talen så att produkten av talens produkt och deras differens blir så stor som möjligt. Antag att det större talet skrivs först i differensen.</p>',
               '</p><p>Talens produkt multipliceras med differensen mellan det större och det mindre talet. Bestäm talen så att resultatet blir så stort som möjligt.</p>')],
    '3.383': [(' Bestäm funktionens största värde på intervallet. Använd en teckentabell eller andraderivatan för att motivera.</p>',
               '</p><p>Bestäm funktionens största värde på intervallet. Motivera med en teckentabell.</p>')],
    '3.460': [(r'. a) Bestäm den minsta temperaturen under intervallet.<br>b) Bestäm den största temperaturen under intervallet med två decimaler.</p>',
               r'.</p><p>a) Bestäm den lägsta temperaturen under intervallet.<br>b) Bestäm den högsta temperaturen under intervallet.</p>')],
    '3.821': [(' Vid vilket x-värde är skillnaden', r'</p><p>Vid vilket \(x\) är skillnaden')],
    '3.400': [('<p>Ett företag modellerar den genomsnittliga kostnaden per producerad enhet med</p>',
               r'<p>När ett företag tillverkar \(x\) enheter är kostnaden per enhet</p>'),
              (r'<p>Bestäm den produktionsnivå \(x\) som ger lägst genomsnittlig kostnad.</p>',
               r'<p>Hur många enheter ska tillverkas för att kostnaden per enhet ska bli så låg som möjligt?</p>')],
}

KG = {'3.460': {'': 'Svara på b) med två decimaler.'}}
