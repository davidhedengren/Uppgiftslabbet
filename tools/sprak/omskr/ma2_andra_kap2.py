# Ma2 kapitel 2, andra språkgenomläsningen (2026-12-04, användarbeslut: Ma2 först, ett område i taget).
# Förmågorna för samma uppgifter står i tools/fixtures/matematik-formagor-2026-12-04.json.
# Logg: agent/SPRAK_FORMAGOR_ANDRA_2026-12-04.md
R = {}
R.update({
    # losningsformel_andragrad
    '2.132': {'ers': [(r'<p>Lös ekvationen med pq-formeln och svara exakt.</p>', r'<p>Lös ekvationen med pq-formeln.</p>')],
              'kg': 'Svara exakt.'},
    '2.1015': {'ers': [(r'<p>Bestäm alla x som uppfyller', r'<p>Bestäm alla \(x\) som uppfyller')]},
})
R.update({
    # andragradsfunktioner
    '2.05': {'ers': [(r'<p>För \(g(x)=-x^2+8x-12\):</p>', r'<p>För funktionen \(g\) gäller att \(g(x)=-x^2+8x-12\).</p>')]},
    '2.48': {'ers': [(r'<p>För \(f(x)=-x^2+6x+7\):</p><p>a) bestäm \(f(0)\),<br>b) bestäm \(f(3)\),<br>c) avgör om punkten \((7,0)\) ligger på grafen.</p>',
                      r'<p>För funktionen \(f\) gäller att \(f(x)=-x^2+6x+7\).</p><p>a) Bestäm \(f(0)\).<br>b) Bestäm \(f(3)\).<br>c) Avgör om punkten \((7,0)\) ligger på grafen.</p>')]},
    '2.148': {'ers': [(r'<p>För \(f(x)=-x^2+2x+8\):</p><p>a) bestäm \(f(0)\),<br>b) bestäm \(f(3)\),<br>c) avgör om punkten \((4,0)\) ligger på grafen.</p>',
                       r'<p>För funktionen \(f\) gäller att \(f(x)=-x^2+2x+8\).</p><p>a) Bestäm \(f(0)\).<br>b) Bestäm \(f(3)\).<br>c) Avgör om punkten \((4,0)\) ligger på grafen.</p>'),
                      (r'<p>\(f(x)=-x^2+2x+8\).</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=-x^2+2x+8\).</p>')]},
    '2.245': {'ers': [(r'<p>För \(f(x)=x^2-5x+6\):</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-5x+6\).</p>'),
                      (r'<p>\(f(x)=x^2-5x+6\).</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-5x+6\).</p>')]},
    '2.137': {'ers': [(r'<p>Funktionen har nollställena −4 och 3 och ledande koefficient 1.</p>',
                       r'<p>En andragradsfunktion har nollställena −4 och 3, och koefficienten framför \(x^2\) är 1.</p>')]},
    '2.295': {'ers': [(r'<p>För \(g(x)=-x^2+6x-5\), bestäm alla \(x\) där \(g(x)=3\).</p>',
                       r'<p>För funktionen \(g\) gäller att \(g(x)=-x^2+6x-5\). Bestäm alla \(x\) där \(g(x)=3\).</p>')]},
    '2.302': {'ers': [(r'<p>För \(f(x)=x^2-6x+8\): bestäm nollställena, symmetrilinjen och det minsta värdet.</p><p>Ange nollställena i stigande ordning.</p>',
                       r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-6x+8\). Bestäm nollställena, symmetrilinjen och det minsta värdet.</p>')],
              'kg': 'Ange nollställena i stigande ordning.'},
    '2.723': {'ers': [(r'Bestäm a.</p>', r'Bestäm \(a\).</p>')]},
    '2.724': {'ers': [(r'<p>För vilka värden på c har', r'<p>För vilka värden på \(c\) har')]},
    '2.1161': {'ers': [(r'y-axeln? Ange y-värdet.</p>', r'\(y\)-axeln? Ange \(y\)-värdet.</p>')]},
    '2.1162': {'ers': [(r'x-axeln?</p>', r'\(x\)-axeln?</p>')]},
    '2.1163': {'ers': [(r'på grafen till \(y=x^2-1\)?</p>', r'på grafen till \(y=x^2-1\)? Motivera ditt svar.</p>')]},
})
R.update({
    # andragradsfunktion_graf
    '2.45': {'ers': [(r'<p>En parabel skär x-axeln vid \(x=-3\) och \(x=5\). Dess maximipunkt har y-koordinaten 16.</p>',
                      r'<p>En parabel skär \(x\)-axeln vid \(x=-3\) och \(x=5\). Dess maximipunkt har \(y\)-koordinaten 16.</p>')]},
    '2.83': {'ers': [(r'<p>Utgå från grafen till \(f\) i uppgiften.</p>', r'<p>Utgå från grafen till \(f\).</p>')]},
    '2.139': {'ers': [(r'i förhållande till x-axeln.</p>', r'i förhållande till \(x\)-axeln.</p>')]},
    '2.239': {'ers': [(r'från varandra i x-led.</p>', r'från varandra i \(x\)-led.</p>')]},
    '2.244': {'ers': [(r'och de x-värden där funktionen är positiv.</p>', r'och de \(x\)-värden där funktionen är positiv.</p>'),
                      (r'<p>För vilka x-värden är funktionen positiv?</p>', r'<p>För vilka \(x\)-värden är funktionen positiv?</p>')]},
    '2.310': {'ers': [(r'b) Bestäm x-koordinaten för maximipunkten.</p>', r'b) Bestäm \(x\)-koordinaten för maximipunkten.</p>'),
                      (r'<p>Bestäm maximipunktens x-koordinat.</p>', r'<p>Bestäm maximipunktens \(x\)-koordinat.</p>')]},
})
R.update({
    # fran_graf_till_formel
    '2.47': {'ers': [(r'och skär x-axeln vid \(x=0\).', r'och skär \(x\)-axeln vid \(x=0\).')]},
    '2.327': {'ers': [(r'Grafen skär y-axeln i punkten', r'Grafen skär \(y\)-axeln i punkten')]},
    '2.329': {'ers': [(r'skär y-axeln vid 6', r'skär \(y\)-axeln vid 6')]},
    '2.1058': {'ers': [(r'Vilket x-värde har parabelns symmetrilinje?', r'Vilket \(x\)-värde har parabelns symmetrilinje?')]},
    '2.1059': {'ers': [(r'Den skär y-axeln i 8.', r'Den skär \(y\)-axeln i 8.')]},
})
R.update({
    # symmetrilinje_extrempunkt
    '2.319': {'ers': [(r'<p>Bestäm symmetrilinjens x-värde.</p>', r'<p>Bestäm symmetrilinjens \(x\)-värde.</p>')]},
    '2.735': {'ers': [(r'Bestäm \(b\) och \(c\) för båda. Ange först den där \(b\) är positivt.</p>', r'Bestäm \(b\) och \(c\) för båda.</p>')],
              'kg': 'Ange först funktionen där \\(b\\) är positivt.'},
    '2.1061': {'ers': [(r'Vilket x-värde har symmetrilinjen?', r'Vilket \(x\)-värde har symmetrilinjen?')]},
    '2.1069': {'ers': [(r'som skär x-axeln i', r'som skär \(x\)-axeln i'),
                       (r'<p>Vilken x-koordinat har parabelns lägsta punkt?</p>', r'<p>Vilken \(x\)-koordinat har parabelns lägsta punkt?</p>')]},
    '2.1070': {'ers': [(r'Vilket x-värde har symmetrilinjen?', r'Vilket \(x\)-värde har symmetrilinjen?')]},
})
R.update({
    # exponentialfunktioner
    '2.459': {'ers': [(r'Skriv en modell \(V(t)\), där t är antalet år från start och V(t) värdet i kronor.',
                       r'Skriv en modell \(V(t)\), där \(t\) är antalet år från start och \(V(t)\) värdet i kronor.')]},
    '2.460': {'ers': [(r'Skriv modellen \(N(t)\), där t är antalet tidsenheter från start.',
                       r'Skriv modellen \(N(t)\), där \(t\) är antalet tidsenheter från start.')]},
    '2.461': {'ers': [(r'<p>För \(P(t)=850\cdot1{,}04^t\): bestäm startvärdet.</p>',
                       r'<p>En mängd beskrivs av \(P(t)=850\cdot1{,}04^t\). Bestäm startvärdet.</p>'),
                      (r'<p>För \(P(t)=850\cdot1{,}04^t\): hur många procent ökar värdet per tidsenhet?</p>',
                       r'<p>En mängd beskrivs av \(P(t)=850\cdot1{,}04^t\). Hur många procent ökar värdet per tidsenhet?</p>')]},
    '2.557': {'ers': [(r'I en tabell ökar y-värdena så här: 6, 12, 24, 48 när x ökar med 1 varje gång.',
                       r'I en tabell ökar \(y\)-värdena så här: 6, 12, 24, 48 när \(x\) ökar med 1 varje gång.')]},
})
R.update({
    # exponentialgraf
    '2.52': {'ers': [(r'närmar sig en horisontell linje när x minskar.', r'närmar sig en horisontell linje när \(x\) minskar.')]},
    '2.90': {'ers': [(r'<p>Bestäm exakt y-koordinaten för grafens skärningspunkt med y-axeln.</p>',
                      r'<p>Bestäm exakt \(y\)-koordinaten för grafens skärningspunkt med \(y\)-axeln.</p>')]},
    '2.101': {'ers': [(r'för att avgöra när f blir större än g.</p>', r'för att avgöra när \(f\) blir större än \(g\).</p>')]},
    '2.365': {'ers': [(r'Bestäm y-koordinaten där grafen skär y-axeln.', r'Bestäm \(y\)-koordinaten där grafen skär \(y\)-axeln.')]},
    '2.493': {'ers': [(r'<p>Betrakta funktionen \(f(x)=3\cdot 1{,}5^x\).</p><ol><li>Bestäm \(f(0)\).</li><li>Avgör om funktionen är växande eller avtagande.</li></ol>',
                       r'<p>För funktionen \(f\) gäller att \(f(x)=3\cdot 1{,}5^x\).</p><p>a) Bestäm \(f(0)\).<br>b) Avgör om funktionen är växande eller avtagande.</p>'),
                      (r'<p>För \(f(x)=3\cdot1{,}5^x\), bestäm \(f(0)\).</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=3\cdot1{,}5^x\). Bestäm \(f(0)\).</p>')]},
    '2.495': {'ers': [(r'<p>Betrakta funktionen \(g(x)=8\cdot0{,}75^x\).</p>', r'<p>För funktionen \(g\) gäller att \(g(x)=8\cdot0{,}75^x\).</p>'),
                      (r'<p>För \(g(x)=8\cdot0{,}75^x\), bestäm \(g(0)\).</p>', r'<p>För funktionen \(g\) gäller att \(g(x)=8\cdot0{,}75^x\). Bestäm \(g(0)\).</p>')]},
    '2.1198': {'ers': [(r'skär y-axeln i 3.', r'skär \(y\)-axeln i 3.')]},
    '2.1223': {'ers': [(r'de markerade punkterna (0, 400) och (2, 289), där', r'de markerade punkterna \((0,\ 400)\) och \((2,\ 289)\), där')]},
})
R.update({
    # logaritmbegreppet
    '2.186': {'ers': [(r'<strong>Endast svar.</strong>', r'<strong>Endast svar krävs.</strong>')]},
    '2.216': {'ers': [(r'<p>Bestäm \(\lg(0,001)\).</p><p><strong>Endast svar.</strong></p>', r'<p>Bestäm \(\lg 0{,}001\).</p><p><strong>Endast svar krävs.</strong></p>')]},
    '2.739': {'ers': [(r'\]</p><p>Svara med lg.</p>', r'\]</p>')], 'kg': 'Skriv lösningarna med lg.'},
    '2.1101': {'ers': [(r'utan miniräknare.', r'utan räknare.')]},
    '2.1103': {'ers': [(r'utan miniräknare.', r'utan räknare.')]},
})
R.update({
    # exponentialekvationer
    '2.261': {'ers': [(r'<p>a) Bestäm startvärdet C.</p><p>b) Bestäm förändringsfaktorn a.</p>', r'<p>a) Bestäm startvärdet \(C\).</p><p>b) Bestäm förändringsfaktorn \(a\).</p>')]},
    '2.622': {'ers': [(r'samtidigt?</p><p>Avrunda tider till tiondels minuter och temperaturen till hela grader.</p>', r'samtidigt?</p>')],
              'kg': 'Avrunda tider till tiondels minuter och temperaturen till hela grader.'},
    '2.712': {'ers': [(r'Hur många körningar får Arvid då som svar?', r'Hur många körningar får hon då som svar?')]},
    '2.713': {'ers': [(r'Tiden t mäts i veckor', r'Tiden \(t\) mäts i veckor')]},
})
R.update({
    # regressionsanalys_olika_modeller
    '2.17': {'ers': [(r'vid \(x=50\)? Motivera.</p>', r'vid \(x=50\)? Motivera ditt svar.</p>')]},
    '2.58': {'ers': [(r'<p>Följande värden är 4, 8, 16, 32, 64 när x ökar med 1.</p>', r'<p>Följande värden är 4, 8, 16, 32, 64 när \(x\) ökar med 1.</p>')]},
    '2.92': {'ers': [(r'linjär eller exponentiell? Motivera.</p>', r'linjär eller exponentiell? Motivera ditt svar.</p>')]},
    '2.367': {'ers': [(r'<p>Vilken modell verkar bäst? Motivera.</p>', r'<p>Vilken modell verkar bäst? Motivera ditt svar.</p>')]},
    '2.370': {'ers': [(r'Hur mycket ökar modellens y-värde när x ökar med 1?', r'Hur mycket ökar modellens \(y\)-värde när \(x\) ökar med 1?')]},
    '2.374': {'ers': [(r'<p>Avgör om en linjär eller andragradsmodell är rimligast.</p>', r'<p>Avgör om en linjär modell eller en andragradsmodell är rimligast. Motivera ditt svar.</p>')]},
    '2.581': {'ers': [(r'Hur mycket ökar modellens y-värde när x ökar med 1?', r'Hur mycket ökar modellens \(y\)-värde när \(x\) ökar med 1?')]},
    '2.582': {'ers': [(r'En tabell har y-värdena 5, 8, 11, 14, 17 när x ökar med 1 varje gång.', r'En tabell har \(y\)-värdena 5, 8, 11, 14, 17 när \(x\) ökar med 1 varje gång.')]},
    '2.583': {'ers': [(r'En tabell har y-värdena 10, 15, 22,5, 33,75 när x ökar med 1 varje gång.', r'En tabell har \(y\)-värdena 10; 15; 22,5 och 33,75 när \(x\) ökar med 1 varje gång.')]},
    '2.600': {'ers': [(r'<p>För y-värdena 2, 6, 12, 20, 30 är', r'<p>För \(y\)-värdena 2, 6, 12, 20, 30 är')]},
    '2.711': {'ers': [(r'I ett försök har man mätt värdena y = 1, 2 och 4 när x = 0, 1 respektive 2.', r'I ett försök har man mätt \(y\)-värdena 1, 2 och 4 när \(x\) är 0, 1 respektive 2.'),
                      (r'Bestäm a, b och c så att Q stämmer med alla tre mätpunkterna.', r'Bestäm \(a\), \(b\) och \(c\) så att \(Q\) stämmer med alla tre mätpunkterna.'),
                      (r'Vad ger modellerna för värden när x = 3?', r'Vad ger modellerna för värden när \(x=3\)?'),
                      (r'<p>Bestäm a, b och c så att andragradsmodellen', r'<p>Bestäm \(a\), \(b\) och \(c\) så att andragradsmodellen'),
                      (r'<p>Anpassa Q till de tre givna punkterna och beräkna sedan E(3) och Q(3).', r'<p>Anpassa \(Q\) till de tre givna punkterna och beräkna sedan \(E(3)\) och \(Q(3)\).')]},
    '2.769': {'ers': [(r'hur livslängden \(y\) km beror av trycket', r'hur livslängden \(y\) km beror på trycket')]},
})
R.update({
    # rotekvationer
    '2.70': {'ers': [(r'Ange x exakt.</p>', r'Ange \(x\) exakt.</p>')]},
    '2.515': {'ers': [(r'<p>En punkt \(P=(x,0)\) ligger på x-axeln. Avståndet från P till \(A=(1,3)\) är exakt 2 längdenheter större än avståndet från P till \(B=(7,3)\).</p><p>Bestäm x-koordinaten för P.</p>',
                       r'<p>En punkt \(P=(x,0)\) ligger på \(x\)-axeln. Avståndet från \(P\) till \(A=(1,3)\) är exakt 2 längdenheter större än avståndet från \(P\) till \(B=(7,3)\).</p><p>Bestäm \(x\)-koordinaten för \(P\).</p>')]},
    '2.1211': {'ers': [(r'en lösning till \(\sqrt{x+2}=x-4\)?</p>', r'en lösning till \(\sqrt{x+2}=x-4\)? Motivera ditt svar.</p>')]},
})
R.update({
    # kvadratkomplettering
    '2.718': {'ers': [(r'för alla x mellan −3 och 3.', r'för alla \(x\) mellan −3 och 3.'),
                      (r'Vilket är det minsta möjliga k? I vilken punkt nuddar linjen då kurvan? Ange först k och sedan punktens x- och y-koordinat. Lös uppgiften utan derivata.',
                       r'Vilket är det minsta möjliga \(k\)? I vilken punkt nuddar linjen då kurvan? Lös uppgiften utan derivata.'),
                      (r'Jasmin kontrollerar bara vid x = −3 och x = 3 och får att k = 6 räcker.', r'Jasmin kontrollerar bara vid \(x=-3\) och \(x=3\) och får att \(k=6\) räcker.'),
                      (r'Hur långt under kurvan ligger linjen som mest när k = 6?', r'Hur långt under kurvan ligger linjen som mest när \(k=6\)?'),
                      (r'Bestäm det minsta k som gör att linjen', r'Bestäm det minsta \(k\) som gör att linjen'),
                      (r'Ange först k och sedan beröringspunktens x- och y-koordinat.', r'Ange först \(k\) och sedan beröringspunktens \(x\)- och \(y\)-koordinat.'),
                      (r'<p>När k = 6, hur långt', r'<p>När \(k=6\), hur långt')]},
    '2.1003': {'ers': [(r'<p>Kvadratkomplettera \(x^2+2x+5\), alltså skriv uttrycket som en jämn kvadrat plus ett tal.</p>', r'<p>Skriv \(x^2+2x+5\) som en jämn kvadrat plus ett tal.</p>')]},
    '2.1004': {'ers': [(r'<p>Uttrycket \(x^2-4x+7\) ska skrivas på kvadratkompletterad form. Hur ser det ut då?</p>', r'<p>Skriv \(x^2-4x+7\) på kvadratkompletterad form.</p>')]},
    '2.1006': {'ers': [(r'så att x bara finns på ett ställe, i en kvadrat.', r'så att \(x\) bara finns på ett ställe, i en kvadrat.')]},
    '2.1233': {'ers': [(r'<p>Grafen visar funktionen \(f(x)=x^2+bx+c\). Grafens minimipunkt är markerad.</p>', r'<p>Figuren visar grafen till funktionen \(f(x)=x^2+bx+c\), där minimipunkten är markerad.</p>')]},
})
