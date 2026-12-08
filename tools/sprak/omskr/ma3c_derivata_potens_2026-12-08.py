"""Språkomskrivning Ma3c derivata_potens (8 december 2026), omgång 28.

2.10, 2.393, 2.394 och 2.395 hade ledtråden ”Skriv gärna om uttrycket med potenser först.” i själva frågan. 2.1221 och
2.1231 hade tabeller (”Villkor | Värde”, ”Storhet | Enhet”) för två villkor och två enheter, och 2.1221–2.1240 skrev
x, a, b, c, k, n och villkor som x > 0 som vanlig text. 2.1239 hade ”ges av” och ”ange alla svar exakt”, 2.1226
”Vilket påstående med motivering är korrekt?”. kgInstruktion i 2.1231–2.1236 hade ”Avrunda …” och ”Svara exakt.” fast
svaren är exakta tal (1,25 m/s, 4, 7,5 % och −3). Svaren ändras inte.
"""

BYT = {
    '2.10': [('<p>Skriv gärna \\(\\sqrt{x}\\) som en potens först.</p>', '')],
    '2.393': [('<p>Derivera funktionen. Skriv gärna om uttrycket med potenser först.</p>', '<p>Derivera funktionen.</p>')],
    '2.394': [('<p>Derivera funktionen. Skriv gärna om uttrycket med potenser först.</p>', '<p>Derivera funktionen.</p>')],
    '2.395': [('<p>Derivera funktionen. Skriv gärna om uttrycket med potenser först.</p>', '<p>Derivera funktionen.</p>')],
    '2.740': [('Vid vilket x-värde är tangentens lutning', r'</p><p>Vid vilket \(x\) har tangenten lutningen')],
    '2.744': [('Vilket påstående om tangenternas lutning är rätt när x < 0?</p>',
               r'</p><p>Vad gäller för tangentens lutning när \(x\lt0\)?</p>')],
    '2.1221': [(r'gäller att \(f(x)=ax^n\) för x &gt; 0. Tabellen anger både ett funktionsvärde och en derivata. Bestäm a och n.</p>',
                r'gäller att \(f(x)=ax^n\), \(x\gt0\). Det gäller också att \(f(1)=6\) och \(f^{\prime}(1)=9\).</p><p>Bestäm \(a\) och \(n\).</p>'),
               ('<table class="data" style="width:100%;max-width:440px;border-collapse:collapse;text-align:center"><thead><tr><th scope="col" style="padding:8px;border:1px solid #8796a5">Villkor</th><th scope="col" style="padding:8px;border:1px solid #8796a5">Värde</th></tr></thead><tbody><tr><td style="padding:8px;border:1px solid #8796a5">\\(f(1)\\)</td><td style="padding:8px;border:1px solid #8796a5">6</td></tr><tr><td style="padding:8px;border:1px solid #8796a5">\\(f\'(1)\\)</td><td style="padding:8px;border:1px solid #8796a5">9</td></tr></tbody></table>', '')],
    '2.1222': [(r'där n &gt; 0. Tangentens lutning vid x = 8 är 16 gånger lutningen vid x = 2. Bestäm n.</p>',
                r'där \(n\gt0\). Tangentens lutning i \(x=8\) är 16 gånger så stor som lutningen i \(x=2\).</p><p>Bestäm \(n\).</p>')],
    '2.1223': [('går genom (1, 6) och har en horisontell tangent där. Bestäm a och b.</p>',
                r'går genom punkten \((1,\,6)\) och har en horisontell tangent där.</p><p>Bestäm \(a\) och \(b\).</p>')],
    '2.1224': [(r'för x &gt; 0. Bestäm k så att grafen har en horisontell tangent vid x = 2.</p>',
                r'där \(x\gt0\).</p><p>Bestäm \(k\) så att grafen har en horisontell tangent i \(x=2\).</p>')],
    '2.1225': [('<p>För vilket positivt x-värde är grafens tangent horisontell?</p>',
                r'<p>För vilket positivt \(x\) har grafen till \(f\) en horisontell tangent?</p>')],
    '2.1226': [(r'för x &gt; 0. Vilket påstående med motivering är korrekt?</p>', r'där \(x\gt0\).</p><p>Vilket påstående stämmer?</p>')],
    '2.1227': [('skär x-axeln vid −9. Bestäm tangentpunktens x-koordinat exakt.</p>',
                r'skär \(x\)-axeln i \(x=-9\).</p><p>Bestäm tangeringspunktens \(x\)-koordinat.</p>')],
    '2.1228': [('i en punkt med positiv x-koordinat. Bestäm a exakt.</p>', r'i en punkt med positiv \(x\)-koordinat.</p><p>Bestäm \(a\).</p>')],
    '2.1229': [("där n är ett heltal och n ≥ 2. Det gäller att \\(f''(1)=20\\). Bestäm n.</p>",
                r'där \(n\) är ett heltal och \(n\ge2\). Det gäller att \(f^{\prime\prime}(1)=20\).</p><p>Bestäm \(n\).</p>')],
    '2.1230': [(r'och får felaktigt \(-1/(2\sqrt{x})\). Vid x = 1 råkar Adams värde bli rätt. Hur många gånger så stort som den riktiga derivatans belopp blir Adams belopp vid x = 4?</p>',
                r'och får felaktigt \(-\frac{1}{2\sqrt{x}}\). I \(x=1\) råkar Adams värde bli rätt.</p><p>Hur många gånger så stort som den riktiga derivatans belopp blir Adams belopp i \(x=4\)?</p>')],
    '2.1231': [(r'<p>En vagns läge ges av \(s(t)=20-80/t\) för t ≥ 4, där s mäts i meter och t i sekunder. Vilken hastighet har vagnen när dess läge är 10 m?</p>',
                r'<p>En vagns läge är \(s(t)=20-\frac{80}{t}\) m efter \(t\) sekunder, där \(t\ge4\).</p><p>Vilken hastighet har vagnen när \(s=10\)?</p>'),
               ('<table class="data" style="width:100%;max-width:440px;border-collapse:collapse;text-align:center"><thead><tr><th scope="col" style="padding:8px;border:1px solid #8796a5">Storhet</th><th scope="col" style="padding:8px;border:1px solid #8796a5">Enhet</th></tr></thead><tbody><tr><td style="padding:8px;border:1px solid #8796a5">s(t): läge</td><td style="padding:8px;border:1px solid #8796a5">m</td></tr><tr><td style="padding:8px;border:1px solid #8796a5">t: tid</td><td style="padding:8px;border:1px solid #8796a5">s</td></tr></tbody></table>', ''),
               ('Avrunda till två decimaler.', 'Svara i m/s.')],
    '2.1232': [('Vid vilket x-värde har tangenten', r'</p><p>Vid vilket \(x\) har tangenten'),
               ('sekanten genom (1, 1) och (9, 3)?', r'sekanten genom \((1,\,1)\) och \((9,\,3)\)?'), ('Svara exakt.', 'Svara med ett tal.')],
    '2.1233': [(r'där p är priset i kronor. Använd tangenten vid p = 100 för att uppskatta',
                r'där \(p\) är priset i kronor.</p><p>Använd tangenten i \(p=100\) för att uppskatta'),
               ('Avrunda till en decimal.', 'Svara i procent.')],
    '2.1234': [(r'för x &gt; 0. Kan deras tangenter vara parallella vid samma x-värde? Motivera ditt svar.</p>',
                r'där \(x\gt0\).</p><p>Kan graferna ha parallella tangenter för samma \(x\)? Motivera.</p>')],
    '2.1235': [(r'Tangentens lutning är −7 vid x = 1 och −1,25 vid x = 2. Bestäm a och b.</p>',
                r'Tangentens lutning är \(-7\) i \(x=1\) och \(-1{,}25\) i \(x=2\).</p><p>Bestäm \(a\) och \(b\).</p>')],
    '2.1236': [(r'för x &gt; 0.</p>', r'där \(x\gt0\).</p>'), ('Svara exakt.', 'Svara med ett tal.')],
    '2.1237': [(r'för x &gt; 0. Vilken beskrivning av derivatan f′ är korrekt?</p>',
                r'där \(x\gt0\).</p><p>Vilken beskrivning av derivatan \(f^{\prime}\) stämmer?</p>')],
    '2.1238': [(r'för x &gt; 0, där c &gt; 0. Funktionens minsta värde är 4. Bestäm c.</p>',
                r'där \(x\gt0\) och \(c\gt0\). Funktionens minsta värde är 4.</p><p>Bestäm \(c\).</p>')],
    '2.1239': [(r'<p>Funktionerna \(f\) och \(g\) ges av \(f(x)=x^3\) och \(g(x)=-3/x\), där x ≠ 0. Vid vilka x-värden är deras tangenter parallella med varandra? Jämför tangenter vid samma x-värde och ange alla svar exakt.</p>',
                r'<p>Funktionerna är \(f(x)=x^3\) och \(g(x)=-\frac{3}{x}\), där \(x\ne0\).</p><p>För vilka \(x\) har graferna till \(f\) och \(g\) tangenter med samma lutning?</p>')],
    '2.1240': [('dras i en punkt P med positiv x-koordinat.', r'dras i en punkt \(P\) med positiv \(x\)-koordinat.'),
               ('Bestäm triangelns area exakt.', 'Bestäm triangelns area.')],
}
