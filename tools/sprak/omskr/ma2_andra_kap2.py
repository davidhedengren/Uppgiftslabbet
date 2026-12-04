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

# funktionsskrivsatt_rep
R.update({
    '2.176': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.177': {'ers': [
        (r'<p>För \(f(x)=x^2-2x\), jämför \(f(-2)\) och \(f(2)\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-2x\). Jämför \(f(-2)\) och \(f(2)\).</p>'),
    ]},
    '2.178': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.179': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
        (r'<p>\(f(x)=3x^2-2\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=3x^2-2\).</p>'),
    ]},
    '2.180': {'ers': [
        (r'<p>Tabellen visar ',
         r'<p>I tabellen visas '),
    ]},
    '2.205': {'ers': [
        (r'<p>För \(g(x)=x^2+4x-5\):</p>',
         r'<p>För funktionen \(g\) gäller att \(g(x)=x^2+4x-5\).</p>'),
        (r'<p>\(g(x)=x^2+4x-5\).</p>',
         r'<p>För funktionen \(g\) gäller att \(g(x)=x^2+4x-5\).</p>'),
    ]},
    '2.206': {'ers': [
        (r'Funktionerna \(f\) och \(g\) ges av',
         r'För funktionerna \(f\) och \(g\) gäller att'),
        (r'<p>\(f(x)=3x-5\) och \(g(x)=2x+4\).</p>',
         r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=3x-5\) och \(g(x)=2x+4\).</p>'),
    ]},
    '2.207': {'ers': [
        (r'<p>För \(f(x)=2x^2-3x+1\):</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=2x^2-3x+1\).</p>'),
        (r'<p>\(f(x)=2x^2-3x+1\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=2x^2-3x+1\).</p>'),
    ]},
    '2.209': {'ers': [
        (r'Funktionen \(g\) ges av \(g(x)=',
         r'För funktionen \(g\) gäller att \(g(x)='),
    ]},
    '2.210': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
    ]},
    '2.255': {'ers': [
        (r'Bestäm x då',
         r'Bestäm \(x\) då'),
        (r'<p>För \(f(x)=3x-5\):</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=3x-5\).</p>'),
        (r'<p>\(f(x)=3x-5\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=3x-5\).</p>'),
    ]},
    '2.383': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
        (r' Grafen visas nedan.',
         r' Figuren visar grafen.'),
    ]},
    '2.385': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.386': {'ers': [
        (r'<p>För \(f(x)=x^2-9\), bestäm alla \(x\) där \(f(x)=0\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-9\). Bestäm alla \(x\) där \(f(x)=0\).</p>'),
    ]},
    '2.387': {'ers': [
        (r'<p>Grafen visar höjden \(H(t)\) meter för ett föremål \(t\) sekunder efter start.</p>',
         r'<p>Figuren visar höjden \(H(t)\) meter för ett föremål \(t\) sekunder efter start.</p>'),
        (r'<p>Grafen visar höjden H(t) i meter, t sekunder efter start.</p>',
         r'<p>Figuren visar höjden \(H(t)\) meter för ett föremål \(t\) sekunder efter start.</p>'),
    ]},
    '2.388': {'ers': [
        (r'Funktionen \(g\) ges av \(g(x)=',
         r'För funktionen \(g\) gäller att \(g(x)='),
    ]},
    '2.389': {'ers': [
        (r'när x ökar med 1',
         r'när \(x\) ökar med 1'),
        (r'<p>För \(f(x)=3x+1\), lös \(f(2x)=f(x)+15\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=3x+1\). Lös \(f(2x)=f(x)+15\).</p>'),
    ]},
    '2.390': {'ers': [
        (r'<p>För \(g(x)=2x^2-x+4\):</p>',
         r'<p>För funktionen \(g\) gäller att \(g(x)=2x^2-x+4\).</p>'),
        (r'<p>För \(g(x)=2x^2-x+4\), bestäm \(g(-2)\).</p>',
         r'<p>För funktionen \(g\) gäller att \(g(x)=2x^2-x+4\). Bestäm \(g(-2)\).</p>'),
        (r'<p>För \(g(x)=2x^2-x+4\), bestäm \(g(1)\).</p>',
         r'<p>För funktionen \(g\) gäller att \(g(x)=2x^2-x+4\). Bestäm \(g(1)\).</p>'),
    ]},
    '2.391': {'ers': [
        (r'a) Är kostnaden en funktion av parkeringstiden?<br>b) Är parkeringstiden en funktion av kostnaden? Motivera båda svaren.',
         r'a) Avgör om kostnaden är en funktion av parkeringstiden.<br>b) Avgör om parkeringstiden är en funktion av kostnaden.<br>Motivera dina svar.'),
    ]},
    '2.392': {'ers': [
        (r'<p>För \(f(x)=x^2+2x\), bestäm \(f(3)-f(1)\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=x^2+2x\). Bestäm \(f(3)-f(1)\).</p>'),
    ]},
    '2.393': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.395': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.397': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.398': {'ers': [
        (r'<p>För \(h(x)=x^2-16\), bestäm alla \(x\) där \(h(x)=0\).</p>',
         r'<p>För funktionen \(h\) gäller att \(h(x)=x^2-16\). Bestäm alla \(x\) där \(h(x)=0\).</p>'),
    ]},
    '2.399': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.401': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
        (r'<p>För \(f(x)=x^2+2\), bestäm \(f(4)\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=x^2+2\). Bestäm \(f(4)\).</p>'),
        (r'<p>För \(f(x)=x^2+2\), lös \(f(x)=18\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=x^2+2\). Lös \(f(x)=18\).</p>'),
    ]},
    '2.402': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.403': {'ers': [
        (r'<p>Följande par av x- och y-värden är givna:</p>',
         r'<p>Följande par av \(x\)- och \(y\)-värden är givna:</p>'),
        (r'<p>Finns det något värde på \(a\) som gör att \(y\) kan beskrivas som en funktion av \(x\)? Motivera.</p>',
         r'<p>Undersök om det finns något värde på \(a\) som gör att \(y\) kan beskrivas som en funktion av \(x\). Motivera ditt svar.</p>'),
    ]},
    '2.404': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.406': {'ers': [
        (r'<p>Beskriver sambandet en funktion av det första talet?</p>',
         r'<p>Avgör om sambandet är en funktion av det första talet. Motivera ditt svar.</p>'),
    ]},
    '2.407': {'ers': [
        (r'. Det gäller att \(f(g(2))=11\)',
         r'. Dessutom är \(f(g(2))=11\)'),
        (r'<p>\(f(x)=ax+b\), \(g(x)=2x-1\), \(f(g(2))=11\) och \(g(f(1))=9\). Bestäm',
         r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=ax+b\) och \(g(x)=2x-1\). Dessutom är \(f(g(2))=11\) och \(g(f(1))=9\). Bestäm'),
        (r'<p>För \(f(x)=3x+2\) och \(g(x)=2x-1\), beräkna',
         r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=3x+2\) och \(g(x)=2x-1\). Beräkna'),
        (r'Funktionerna \(f\) och \(g\) ges av',
         r'För funktionerna \(f\) och \(g\) gäller att'),
    ]},
    '2.411': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.413': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
        (r' Grafen visar bara \(-2\le x\le2\).',
         r' Figuren visar grafen för \(-2\le x\le2\).'),
        (r'<p>För \(f(x)=x^2-1\), bestäm \(f(f(0))\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-1\). Bestäm \(f(f(0))\).</p>'),
        (r'<p>För \(f(x)=x^2-1\), bestäm \(f(f(2))\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-1\). Bestäm \(f(f(2))\).</p>'),
    ]},
    '2.414': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.416': {'ers': [
        (r'Grafen visar funktionen \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.417': {'ers': [
        (r'Har Omar rätt? Motivera.</p>',
         r'Har Omar rätt? Motivera ditt svar.</p>'),
    ]},
    '2.419': {'ers': [
        (r'<p>\(f(x)=2x-1\), \(g(x)=-x+5\). ',
         r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=2x-1\) och \(g(x)=-x+5\). '),
        (r'Funktionerna \(f\) och \(g\) ges av',
         r'För funktionerna \(f\) och \(g\) gäller att'),
        (r' Graferna visas nedan.',
         r' Figuren visar graferna.'),
    ]},
    '2.420': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
        (r' En del av grafen visas.',
         r' Figuren visar en del av grafen.'),
        (r'<p>För \(f(x)=2x-1\), bestäm \(f(4)\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=2x-1\). Bestäm \(f(4)\).</p>'),
    ]},
    '2.421': {'ers': [
        (r'=2,5\)',
         r'=2{,}5\)'),
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.422': {'ers': [
        (r'<p>För funktionen \(f(x)=3x+2\), skriv',
         r'<p>För funktionen \(f\) gäller att \(f(x)=3x+2\). Skriv'),
    ]},
    '2.423': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.425': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.426': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
        (r'<p>För \(f(x)=-4x+9\), bestäm \(f(2)\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=-4x+9\). Bestäm \(f(2)\).</p>'),
        (r'<p>För \(f(x)=-4x+9\), bestäm \(f(-1)\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=-4x+9\). Bestäm \(f(-1)\).</p>'),
        (r'<p>För \(f(x)=-4x+9\), lös \(f(x)=5\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=-4x+9\). Lös \(f(x)=5\).</p>'),
    ]},
    '2.427': {'ers': [
        (r'Grafen visar funktionen \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.428': {'ers': [
        (r'Bestäm f(3).</p>',
         r'Bestäm \(f(3)\).</p>'),
        (r'<p>Vilket x-värde ger f(x) = 4?</p>',
         r'<p>Vilket \(x\)-värde ger \(f(x)=4\)?</p>'),
        (r'<p>Tabellen visar värden för funktionen f.</p>',
         r'<p>I tabellen visas några värden för funktionen \(f\).</p>'),
        (r'<p>Tabellen visar ',
         r'<p>I tabellen visas '),
    ]},
    '2.429': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.430': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
        (r' Grafen visar bara en del av funktionen.',
         r' Figuren visar bara en del av grafen.'),
        (r'<p>För \(f(x)=3x-1\), bestäm \(f(4)\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=3x-1\). Bestäm \(f(4)\).</p>'),
    ]},
    '2.431': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.433': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
        (r'<p>För \(f(x)=5-3x\), bestäm \(f(-2)\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=5-3x\). Bestäm \(f(-2)\).</p>'),
        (r'<p>För \(f(x)=5-3x\), bestäm \(f(4)\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=5-3x\). Bestäm \(f(4)\).</p>'),
        (r'<p>För \(f(x)=5-3x\), lös \(f(x)=2\).</p>',
         r'<p>För funktionen \(f\) gäller att \(f(x)=5-3x\). Lös \(f(x)=2\).</p>'),
    ]},
    '2.434': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.435': {'ers': [
        (r'<p>Kan motståndet i tabellen ses som en funktion av temperaturen?</p>',
         r'<p>Avgör om motståndet kan ses som en funktion av temperaturen. Motivera ditt svar.</p>'),
        (r'<p>Tabellen visar ',
         r'<p>I tabellen visas '),
    ]},
    '2.436': {'ers': [
        (r'Ange x- och y-koordinat.',
         r'Ange \(x\)- och \(y\)-koordinat.'),
        (r'<p>Tabellen visar ',
         r'<p>I tabellen visas '),
    ]},
    '2.437': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.439': {'ers': [
        (r'Grafen visar \(y=f(x)\).',
         r'Figuren visar grafen till funktionen \(f\).'),
    ]},
    '2.530': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
    ]},
    '2.550': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
    ]},
    '2.589': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
    ]},
    '2.591': {'ers': [
        (r'<p>Tabellen visar ',
         r'<p>I tabellen visas '),
    ]},
    '2.592': {'ers': [
        (r'Funktionen \(f\) ges av \(f(x)=',
         r'För funktionen \(f\) gäller att \(f(x)='),
    ]},
    '2.593': {'ers': [
        (r'<p>\(f(x)=x+3\) och \(g(x)=2x\).</p>',
         r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=x+3\) och \(g(x)=2x\).</p>'),
    ]},
})

# andragradsekvationer_tillampningar
R.update({
    '2.286': {'ers': [(r'En rektangel har area 180 cm²', r'En rektangel har arean 180 cm²')]},
    '2.488': {'ers': [(r'En rektangel har area 48 cm\(^2\).', r'En rektangel har arean 48 cm².')]},
    '2.569': {'ers': [(r'<p>Vilket uttryck beskriver arean?</p>', r'<p>Teckna ett uttryck för rektangelns area.</p>')]},
    '2.706': {'ers': [
        (r'Ramens bredd är x cm.</p>', r'Ramens bredd är \(x\) cm.</p>'),
        (r'<strong>a)</strong> Hur bred ska ramen vara? Ställ upp en ekvation och kontrollera att ditt svar ger rätt area.',
         r'<strong>a)</strong> Ställ upp en ekvation och bestäm ramens bredd.'),
        (r'Förklara varför den större lösningen inte fungerar för ramen, trots att den stämmer i ekvationen.',
         r'Förklara varför den större lösningen inte kan vara ramens bredd.'),
        (r'<p>Bestäm den geometriskt möjliga bredden på ramen.</p>', r'<p>Bestäm ramens bredd.</p>'),
    ]},
    '2.709': {'ers': [
        (r'<strong>a)</strong> Bestäm seglets tre sidlängder. Ange dem från kortast till längst. Visa hur du använder arean, omkretsen och Pythagoras sats.',
         r'<strong>a)</strong> Bestäm seglets tre sidlängder.'),
        (r'<p>Bestäm det rätvinkliga seglets tre sidlängder från arean och omkretsen. Ange dem i stigande ordning i meter.</p><p>Visa hur du använder arean, omkretsen och Pythagoras sats.</p>',
         r'<p>Bestäm seglets tre sidlängder.</p>'),
        (r'<p>Tillverkaren vill öka alla längder med samma skalfaktor så att arean blir 45 m². Hur mycket kantband behövs då?</p>',
         r'<p>Seglet ska förstoras så att arean blir 45 m². Alla sidlängder ska multipliceras med samma tal. Hur mycket band behövs runt det större seglet?</p>'),
    ], 'd': {'a': {'kg': 'Ange sidlängderna i meter, från kortast till längst.'}}},
    '2.717': {'ers': [
        (r'<strong>a)</strong> Bestäm kvadratens sida och cirkelns radie. Ange först sidan och sedan radien med två decimaler i cm.',
         r'<strong>a)</strong> Bestäm kvadratens sida och cirkelns radie.'),
        (r'<p>Bestäm kvadratens sida och cirkelns radie. Ange först sidan och sedan radien med två decimaler i cm.</p>',
         r'<p>Bestäm kvadratens sida och cirkelns radie.</p>'),
        (r'Gustav delar i stället tråden i två lika långa delar och säger att formerna då får lika stor area. Vilken form får störst area? Med hur många procent är den större än den mindre? Förklara.',
         r'Gustav delar i stället tråden i två lika långa delar. Han säger att formerna då får lika stor area. Undersök om Gustav har rätt och bestäm med hur många procent den större arean är större än den mindre.'),
    ], 'd': {'a': {'kg': 'Ange först sidan och sedan radien i cm, med två decimaler.'}}},
    '6.19': {'ers': [(r'Hur bred är gången?</p>', r'Bestäm gångens bredd.</p>')]},
    '2.1073': {'ers': [(r'Hur lång är sidan?</p>', r'Bestäm mattans sidlängd.</p>')]},
    '2.1075': {'ers': [(r'<p>Ett tal i kvadrat är 81. Vilka tal kan det vara?</p>', r'<p>Kvadraten av ett tal är 81. Bestäm vilka värden talet kan ha.</p>')]},
    '2.1076': {'ers': [(r'är 40. Vilket kan talet vara?</p>', r'är 40. Bestäm vilka värden talet kan ha.</p>')]},
    '2.1077': {'ers': [(r'Hur stor är radien?</p>', r'Bestäm radien.</p>')]},
    '2.1081': {'ers': [(r'får man 10. Vilket kan talet vara?</p>', r'får man 10. Bestäm vilka värden talet kan ha.</p>')]},
    '2.1084': {'ers': [(r'Hur lång är sidan?</p>', r'Bestäm dukens sidlängd.</p>')]},
})

# samband_roter_koefficienter
R.update({
    '2.75': {'ers': [(r'har heltalsrötter som skiljer 3 från varandra.', r'har två heltalsrötter vars skillnad är 3.')]},
    '2.104': {'ers': [(r'har två positiva heltalsrötter som skiljer 5 från varandra.', r'har två positiva heltalsrötter vars skillnad är 5.')]},
    '2.114': {'ers': [(r'har två positiva heltalsrötter som skiljer 2 från varandra.', r'har två positiva heltalsrötter vars skillnad är 2.')]},
    '2.272': {'ers': [(r'har heltalsrötter som skiljer 1 från varandra.', r'har två heltalsrötter vars skillnad är 1.')]},
    '2.492': {'ers': [(r'har två rötter som skiljer sig med 2 och tillsammans har summan 10.', r'har två rötter vars skillnad är 2 och vars summa är 10.')]},
    '2.154': {'ers': [(r'<p>Visa att symmetrilinjen alltid ligger mitt emellan nollställena, alltså vid</p>', r'<p>Visa att symmetrilinjen ligger mitt emellan nollställena, det vill säga att den är</p>')]},
    '2.610': {'ers': [(r'<p>Vilken andragradsekvation har rötterna 2 och 5?</p>', r'<p>Bestäm en andragradsekvation som har rötterna 2 och 5.</p>')]},
    '2.793': {'ers': [(r'<p>Figuren visar \(y=x^2+px+q\). Grafen', r'<p>Figuren visar grafen till \(y=x^2+px+q\). Grafen')]},
    '2.794': {'ers': [(r'Vilken \(x\)-koordinat har parabelns symmetrilinje (mitt emellan rötterna)? Lös utan att bestämma rötterna.</p>',
                       r'Bestäm, utan att lösa ekvationen, symmetrilinjens \(x\)-koordinat för grafen till \(y=x^2-10x+21\).</p>')]},
    '2.795': {'ers': [(r'Vad kan du säga om rötterna utan att lösa ekvationen?</p>',
                       r'Avgör, utan att lösa ekvationen, om rötterna är positiva eller negativa. Motivera ditt svar.</p>')]},
    '2.796': {'ers': [(r'<p>Figuren visar \(y=x^2-6x+5\) (heldragen)', r'<p>Figuren visar graferna till \(y=x^2-6x+5\) (heldragen)')]},
    '2.1027': {'ers': [(r'har dubbelroten 3, alltså bara lösningen \(x=3\).', r'har dubbelroten 3, det vill säga bara lösningen \(x=3\).')]},
    '2.1028': {'ers': [(r'<p>Vad är produkten av rötterna till \(x^2+3x-10=0\)? (Lös inte ekvationen.)</p>',
                        r'<p>Bestäm produkten av rötterna till ekvationen \(x^2+3x-10=0\) utan att lösa den.</p>')]},
    '2.1029': {'ers': [(r'<p>Vad är summan av rötterna till \(x^2+5x+2=0\)? (Lös inte ekvationen.)</p>',
                        r'<p>Bestäm summan av rötterna till ekvationen \(x^2+5x+2=0\) utan att lösa den.</p>')]},
    '2.1030': {'ers': [(r'har två rötter. Vilken är deras produkt?</p>', r'har två rötter. Bestäm rötternas produkt.</p>')]},
    '2.1031': {'ers': [(r'<p>Vilken ekvation har rötterna \(-2\) och \(-5\)?</p>', r'<p>Bestäm en ekvation på formen \(x^2+px+q=0\) som har rötterna \(-2\) och \(-5\).</p>')]},
    '2.1034': {'ers': [(r'skär x-axeln i', r'skär \(x\)-axeln i'), (r'<p>Vilket värde har \(q\)?</p>', r'<p>Bestäm \(q\).</p>')]},
    '2.1035': {'ers': [(r'har två rötter. Vad kan du säga om dem utan att lösa ekvationen?</p>',
                        r'har två rötter. Avgör, utan att lösa ekvationen, om rötterna är positiva eller negativa. Motivera ditt svar.</p>')]},
})

# andragradsfunktioner_tillampningar
R.update({
    '2.80': {'ers': [
        (r'bort. Går bollen under ribban?</p>', r'bort. Avgör om bollen går under ribban. Motivera ditt svar.</p>'),
        (r'hög. Går bollen under ribban?</p>', r'hög. Avgör om bollen går under ribban.</p>'),
    ]},
    '2.120': {'ers': [(r'<p>En fyrverkeripjäs höjd modelleras med \(h(t)=-5t^2+30t+10\).</p><p>När är höjden 35 m?</p>',
                       r'<p>En fyrverkeripjäs höjd modelleras med \(h(t)=-5t^2+30t+10\), där \(h\) är höjden i meter och \(t\) är tiden i sekunder efter uppskjutningen.</p><p>Bestäm när höjden är 35 m.</p>')]},
    '2.267': {'ers': [(r'<p>Mellan vilka \(x\)-värden är höjden minst 5?</p>', r'<p>Bestäm mellan vilka \(x\)-värden höjden är minst 5.</p>')]},
    '2.338': {'ers': [(r'där h mäts i meter och t är tiden', r'där \(h\) mäts i meter och \(t\) är tiden'),
                      (r'<p>När träffar bollen marken?</p>', r'<p>Bestäm när bollen träffar marken.</p>')]},
    '2.343': {'ers': [(r'där \(x\) är antal producerade enheter.', r'där \(x\) är antalet producerade enheter.'),
                      (r'<p>Vid vilka produktionsnivåer är vinsten 600 kr?</p>', r'<p>Bestäm vid vilka produktionsnivåer vinsten är 600 kr.</p>')]},
    '2.517': {'ers': [(r'<p>En kastbana modelleras med \(h(x)=-0{,}5x^2+4x+1\). Ett nät är 6 m högt.</p>',
                       r'<p>En kastbana modelleras med \(h(x)=-0{,}5x^2+4x+1\), där \(x\) är det vågräta avståndet och \(h\) är höjden, båda i meter. Ett nät är 6 m högt.</p>'),
                      (r'<p>För vilka horisontella lägen ligger banan över nätets höjd?</p>', r'<p>Bestäm för vilka \(x\) banan ligger högre än nätet.</p>')]},
    '2.614': {'ers': [(r'Hur stort det minsta värdet är beror alltså på \(k\).', r'Hur stort det minsta värdet är beror på \(k\).')]},
    '2.703': {'ers': [(r'där \(t\) mäts i sekunder.</p><p>När träffar föremålet marken igen efter starten?</p>',
                       r'där \(h\) är höjden i meter och \(t\) är tiden i sekunder.</p><p>Bestäm när föremålet träffar marken igen.</p>')]},
    '2.707': {'ers': [
        (r'<strong>a)</strong> Vilket biljettpris ger störst biljettintäkt när alla väntade besökare måste få plats? Ange först priset och sedan den totala biljettintäkten i kronor. Visa hur du vet vilket alternativ som är bäst.',
         r'<strong>a)</strong> Bestäm det biljettpris som ger störst biljettintäkt när alla väntade besökare ska få plats, och hur stor intäkten då blir. Motivera ditt svar.'),
        (r'<p>Bestäm biljettpriset som ger störst intäkt samtidigt som alla förväntade besökare ryms. Ange först pris och sedan intäkt i kronor.</p>',
         r'<p>Bestäm det biljettpris som ger störst biljettintäkt när alla väntade besökare ska få plats, och hur stor intäkten då blir.</p>'),
    ], 'd': {'a': {'kg': 'Ange först priset och sedan biljettintäkten i kronor.'}}},
    '2.708': {'ers': [
        (r'Talet x anger läget åt sidan, med x = 0 mitt i öppningen. Höjden h mäts från vägen.',
         r'Talet \(x\) anger läget åt sidan, med \(x=0\) mitt i öppningen. Höjden \(h\) mäts från vägen.'),
        (r'<strong>a)</strong> Får fordonet plats om det kör mitt i öppningen? Hur stort är det minsta avståndet mellan taket och valvet? Förklara var du behöver kontrollera höjden.',
         r'<strong>a)</strong> Avgör om fordonet får plats när det kör mitt i öppningen, och bestäm det minsta avståndet mellan fordonets tak och valvet. Förklara var du behöver kontrollera höjden.'),
    ]},
    '2.710': {'ers': [
        (r'där t är tiden i minuter', r'där \(t\) är tiden i minuter'),
        (r'med samma tal d under hela tiden', r'med samma tal \(d\) under hela tiden'),
        (r'\(M_d(t)=M(t)+d\), där d ≥ 0.', r'\(M_d(t)=M(t)+d\), där \(d\ge0\).'),
        (r'om värdet inte höjs, alltså om d = 0?', r'om värdet inte höjs, det vill säga om \(d=0\)?'),
        (r'<p>Hur länge varar avbrottet om värdet inte höjs, alltså när d = 0? Ange tiden i minuter.</p>',
         r'<p>Hur länge varar avbrottet om värdet inte höjs, det vill säga om \(d=0\)?</p>'),
        (r'<strong>b)</strong> Vilket är det minsta d som gör att avbrottet varar högst en minut?',
         r'<strong>b)</strong> Bestäm det minsta värdet på \(d\) som gör att avbrottet varar högst en minut.'),
        (r'<p>Bestäm det minsta värdet på d som', r'<p>Bestäm det minsta värdet på \(d\) som'),
    ], 'd': {'a': {'kg': 'Svara i minuter.'}}},
    '6.12': {'ers': [(r'Vilket värde på \(x\) ger störst area?</p>', r'Bestäm det värde på \(x\) som ger störst area.</p>')]},
    '2.1087': {'ers': [(r'<p>Grafen visar en bolls höjd', r'<p>Figuren visar en bolls höjd')]},
    '2.1089': {'ers': [(r'Hur stor kan arean bli som mest?</p>', r'Bestäm den största möjliga arean.</p>')]},
    '2.1091': {'ers': [(r'För vilka \(x\) ligger bågen ovanför marken, alltså \(h(x)>0\)?</p>',
                        r'Bestäm för vilka \(x\) bågen ligger ovanför marken, det vill säga där \(h(x)>0\).</p>')]},
    '2.1093': {'ers': [(r'Hur stor kan arean bli som mest?</p>', r'Bestäm den största möjliga arean.</p>')]},
    '2.1095': {'ers': [(r'Mellan vilka tidpunkter är bollen högre än 15 m?</p>', r'Bestäm mellan vilka tidpunkter bollen är högre än 15 m.</p>')]},
})

# logaritmlagar
R.update({
    '2.94': {'ers': [(r'\(\lg20+\lg5\) utan miniräknare.', r'\(\lg20+\lg5\) utan räknare.')]},
    '2.471': {'ers': [(r'\(2\lg2+\lg25\) utan miniräknare.', r'\(2\lg2+\lg25\) utan räknare.')]},
    '2.602': {'ers': [(r'\(\lg4+\lg25\) utan miniräknare.', r'\(\lg4+\lg25\) utan räknare.')]},
    '2.468': {'ers': [(r'<p><strong>Endast svar.</strong></p>', r'<p><strong>Endast svar krävs.</strong></p>')]},
    '2.696': {'ers': [(r'<p>Om \(\lg(5a)=4\), bestäm \(\lg(500a)\).</p>', r'<p>Det gäller att \(\lg(5a)=4\). Bestäm \(\lg(500a)\).</p>')]},
    '2.698': {'ers': [(r'<p>Lös systemet för positiva \(x\) och \(y\):</p>', r'<p>Lös ekvationssystemet, där \(x>0\) och \(y>0\).</p>')]},
})

# jamfora_exponential_potens
R.update({
    '2.202': {'ers': [(r'<p>Vilken modell ger störst värde när \(t=5\) respektive \(t=15\)?</p>',
                       r'<p>Avgör vilken modell som ger störst värde när \(t=5\) respektive \(t=15\).</p>')]},
    '2.444': {'ers': [(r'<p>Lös ekvationerna och avrunda till en decimal:</p>', r'<p>Lös ekvationerna.</p>')],
              'kg': 'Avrunda till en decimal.'},
    '2.512': {'ers': [(r'<p>Vilken växer snabbast på lång sikt: \(x^4\) eller \(1{,}5^x\)? Förklara.</p>',
                       r'<p>Avgör vilken av \(x^4\) och \(1{,}5^x\) som växer snabbast på lång sikt. Motivera ditt svar.</p>')]},
    '2.757': {'ers': [(r'<p>Bestäm det intervall där \(x^3&gt;2^x\). Ange gränserna med två decimaler.</p>',
                       r'<p>Bestäm det intervall där \(x^3&gt;2^x\).</p>')],
              'kg': 'Avrunda gränserna till två decimaler.'},
    '2.798': {'ers': [(r'<p>Figuren visar \(y=x^2\) och \(y=2^x\). För vilka \(x\) i intervallet \(0\le x\le6\) gäller \(2^x\lt x^2\)?</p>',
                       r'<p>Figuren visar graferna till \(y=x^2\) och \(y=2^x\). Bestäm för vilka \(x\) i intervallet \(0\le x\le6\) som \(2^x\lt x^2\).</p>')]},
    '2.799': {'ers': [(r'<p>Tabellen visar tre funktioner A, B och C. En av dem är en exponentialfunktion. Vilken?</p>',
                       r'<p>I tabellen visas värden för tre funktioner A, B och C. En av dem är en exponentialfunktion. Avgör vilken.</p>')]},
})

# mer_om_andragradsekvationer
R.update({
    '2.153': {'ers': [(r'<p>För vilka värden på konstanten \(a\) har ekvationen</p>', r'<p>Bestäm för vilka värden på konstanten \(a\) som ekvationen</p>'),
                      (r'<p>två olika positiva rötter?</p>', r'<p>har två olika positiva rötter.</p>')]},
    '2.168': {'ers': [(r'<p>För vilket värde på \(a\) har ekvationen \(x^2-6x+a=0\) exakt en reell lösning?</p>',
                       r'<p>Bestäm \(a\) så att ekvationen \(x^2-6x+a=0\) har exakt en reell lösning.</p>')]},
    '2.451': {'ers': [(r'<p>För vilka heltal \(k\) har ekvationen \(x^2-kx+12=0\) två positiva heltalsrötter?</p>',
                       r'<p>Bestäm alla heltal \(k\) för vilka ekvationen \(x^2-kx+12=0\) har två positiva heltalsrötter.</p>')]},
    '2.620': {'ers': [(r'<p>Bestäm deras lutningar \(k\) exakt. Börja med att sätta linjens och parabelns uttryck lika.</p>',
                       r'<p>Bestäm de två linjernas lutningar \(k\).</p>')],
              'd': {'c': {'kg': 'Svara exakt.'}}},
    '2.630': {'ers': [(r'<p>Funktionerna</p><p>\[f(x)=x^2-6x+5\]</p><p>och</p><p>\[g(x)=kx-4\]</p><p>beror på parametern \(k\).</p>',
                       r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^2-6x+5\) och \(g(x)=kx-4\), där \(k\) är en konstant.</p>'),
                      (r'<p>\(f(x)=x^2-6x+5\) och \(g(x)=kx-4\).</p>',
                       r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^2-6x+5\) och \(g(x)=kx-4\), där \(k\) är en konstant.</p>')]},
    '2.787': {'ers': [(r'<p>Figuren visar \(y=x^2-4x+1\) med vertex i \((2,\,-3)\). För vilka värden på \(k\) har ekvationen \(x^2-4x+1=k\) två lösningar?</p>',
                       r'<p>Figuren visar grafen till \(y=x^2-4x+1\), som har sin minimipunkt i \((2,\,-3)\). Bestäm för vilka värden på \(k\) som ekvationen \(x^2-4x+1=k\) har två lösningar.</p>')]},
    '2.789': {'ers': [(r'och får \(x=6\). Vad är fel?</p>', r'och får \(x=6\). Förklara vad Viktor gör fel.</p>')]},
    '2.791': {'ers': [(r'Vid vilka tidpunkter är bollen 16 m över marken?</p>', r'Bestäm vid vilka tidpunkter bollen är 16 m över marken.</p>')]},
    '6.14': {'ers': [(r'<p>Vilket värde ska \(k\) ha för att \(x^2-8x+k=0\) ska ha exakt en reell lösning?</p>',
                      r'<p>Bestäm \(k\) så att ekvationen \(x^2-8x+k=0\) har exakt en reell lösning.</p>')]},
    '2.1041': {'ers': [(r'<p>Vilka värden på x uppfyller \((x+2)^2=25\)?</p>', r'<p>Lös ekvationen \((x+2)^2=25\).</p>')]},
    '2.1042': {'ers': [(r'<p>För vilka x blir produkten \((2x-1)(x+3)\) lika med noll?</p>', r'<p>Bestäm för vilka \(x\) produkten \((2x-1)(x+3)\) är lika med noll.</p>')]},
    '2.1045': {'ers': [(r'nudda x-axeln', r'nudda \(x\)-axeln')]},
})

# nollproduktmetoden
R.update({
    '2.122': {'ers': [(r'<p>Funktionen ges av \(f(x)=2(x+3)(x-5)\).</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=2(x+3)(x-5)\).</p>'),
                      (r'<p>\(f(x)=2(x+3)(x-5)\).</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=2(x+3)(x-5)\).</p>')]},
    '2.126': {'ers': [(r'<p>Vilken faktoriserad andragradsekvation har lösningarna \(x=-2\) och \(x=7\) och koefficienten 1 framför \(x^2\)?</p>',
                       r'<p>Bestäm en andragradsekvation i faktoriserad form som har lösningarna \(x=-2\) och \(x=7\) och koefficienten 1 framför \(x^2\).</p>')]},
    '2.1140': {'ers': [(r'<p>Ange alla x som gör att \((3x-6)(x+2)=0\).</p>', r'<p>Lös ekvationen \((3x-6)(x+2)=0\).</p>')]},
    '2.1142': {'ers': [(r'Hjälp henne att hitta alla lösningar utan att dela båda leden med \(x-2\).</p>',
                        r'Bestäm alla lösningar utan att dividera båda leden med \(x-2\).</p>')]},
    '2.1145': {'ers': [(r'Arean är lika stor som \(4x\) cm².', r'Arean är \(4x\) cm².')]},
    '2.1146': {'ers': [(r'som inte är 0. Vilka värden kan \(a\) ha?</p>', r'som inte är 0. Bestäm vilka värden \(a\) kan ha.</p>')]},
    '2.1148': {'ers': [(r'eller \(x-3=5\). Vad är fel?</p>', r'eller \(x-3=5\). Förklara vad Sara gör fel.</p>')]},
})

# potensregler
R.update({
    '2.684': {'ers': [(r'<p>Man vet att \(x^3=5\) och \(x>0\). Bestäm exakt värdet av</p>', r'<p>Det gäller att \(x^3=5\) och \(x>0\). Bestäm värdet av</p>')]},
    '2.689': {'ers': [(r'<p>Positiva tal \(a\) och \(b\) uppfyller</p>', r'<p>De positiva talen \(a\) och \(b\) uppfyller</p>')]},
    '2.690': {'ers': [(r'<p>Positiva tal \(a\) och \(b\) uppfyller</p>', r'<p>De positiva talen \(a\) och \(b\) uppfyller</p>')]},
    '2.691': {'ers': [(r'<p>Positiva tal \(x\) och \(y\) uppfyller</p>', r'<p>De positiva talen \(x\) och \(y\) uppfyller</p>')]},
})

# potensekvationer
R.update({
    '2.265': {'ers': [(r'har exakt två reella lösningar som skiljer 10 från varandra.', r'har exakt två reella lösningar vars skillnad är 10.')]},
    '2.349': {'ers': [(r'<p>Lös ekvationen \(x^8=16x^4\) och svara exakt.</p>', r'<p>Lös ekvationen \(x^8=16x^4\).</p>')]},
    '2.601': {'ers': [(r'har arean 72 m². Hur lång är en sida?</p>', r'har arean 72 m². Bestäm tomtens sidlängd.</p>')]},
    '2.625': {'ers': [(r'<br>c) Vilket är det minsta antalet kulor som ger en total yta som är minst 2,5 gånger så stor som den stora kulans yta?</p>',
                       r'<br>c) Bestäm det minsta antalet kulor som ger en total yta som är minst 2,5 gånger så stor som den stora kulans yta.</p>')]},
    '2.1151': {'ers': [(r'<p>Vilket x uppfyller \(2(x-1)^3=-16\)?</p>', r'<p>Lös ekvationen \(2(x-1)^3=-16\).</p>')]},
    '2.1152': {'ers': [(r'<p>Ett klot har volymen 1 000 cm³. Volymen är \(V=\dfrac{4\pi r^3}{3}\). Bestäm radien.</p>',
                        r'<p>För ett klot med radien \(r\) gäller att volymen är \(V=\dfrac{4\pi r^3}{3}\). Bestäm radien för ett klot med volymen 1 000 cm³.</p>')]},
})

# potensfunktioner
_I2463 = r'<p>En testdel skrivs ut med en 3D-skrivare i olika storlekar. Materialåtgången \(m\) gram kan beskrivas med modellen \(m(s)=Cs^a\), där \(s\) är skalan. Vid \(s=2\) går det åt 18 g material och vid \(s=4\) går det åt 144 g.</p>'
_F2464 = r'<p>För funktionen \(f\) gäller att \(f(x)=2{,}5x^3\).</p>'
R.update({
    '2.277': {'ers': [(r'<p>Tabellen beskriver en potensfunktion \(y=ax^n\).</p>', r'<p>I tabellen visas värden för en potensfunktion \(y=ax^n\).</p>')]},
    '2.1179': {'ers': [(r'<p>Tabellen visar en potensfunktion \(y=ax^n\).</p>', r'<p>I tabellen visas värden för en potensfunktion \(y=ax^n\).</p>')]},
    '2.356': {'ers': [(r'har formen \(y=ax^n\). Tabellen visar:</p>', r'har formen \(y=ax^n\). I tabellen visas några av funktionens värden.</p>')]},
    '2.351': {'ers': [(r'vilken som är störst för stora x.</p>', r'vilken som är störst för stora \(x\).</p>')]},
    '2.352': {'ers': [(r'<p>Funktionen \(f\) ges av \(f(x)=3x^2\).</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=3x^2\).</p>')]},
    '2.553': {'ers': [(r'<p>Funktionen \(f\) ges av \(f(x)=4x^3\).', r'<p>För funktionen \(f\) gäller att \(f(x)=4x^3\).')]},
    '2.1174': {'ers': [(r'<p>Funktionen \(f\) ges av \(f(x)=0{,}5x^4\).', r'<p>För funktionen \(f\) gäller att \(f(x)=0{,}5x^4\).')]},
    '2.1175': {'ers': [(r'<p>Funktionen \(f\) ges av \(f(x)=2x^2\), där \(x\gt 0\). För vilket \(x\) är \(f(x)=50\)?</p>',
                        r'<p>För funktionen \(f\) gäller att \(f(x)=2x^2\), där \(x\gt 0\). Lös ekvationen \(f(x)=50\).</p>')]},
    '2.354': {'ers': [(r'Bestäm det positiva x-värdet som ger', r'Bestäm det positiva \(x\)-värdet som ger')]},
    '2.355': {'ers': [(r'När x ökar från 4 till 12 blir y nio gånger så stort.', r'När \(x\) ökar från 4 till 12 blir \(y\) nio gånger så stort.')]},
    '2.357': {'ers': [(r'<p>En kvadrat har sida x och area \(A=x^2\). En likformig kub har sida x och volym \(V=x^3\).</p><p>Jämför hur A och V förändras när x ökar med 50 %.</p>',
                       r'<p>En kvadrat har sidan \(x\) och arean \(A=x^2\). En kub har kanten \(x\) och volymen \(V=x^3\).</p><p>Jämför hur \(A\) och \(V\) förändras när \(x\) ökar med 50 %.</p>')]},
    '2.358': {'ers': [(r'fördubblas blir Q åtta gånger så stor.</p><p>Alice hävdar att Q därför', r'fördubblas blir \(Q\) åtta gånger så stor.</p><p>Alice hävdar att \(Q\) därför')]},
    '2.463': {'ers': [
        (r'<p>För en geometriskt likformig 3D-utskriven testdel används modellen \(m(s)=Cs^a\), där \(s\) är längdskalan. Vid \(s=2\) används 18 g material och vid \(s=4\) används 144 g.</p>', _I2463),
        (r'<p>En likformig testdel använder 18 g vid längdskala 2 och 144 g vid längdskala 4. I modellen \(m=Cs^a\), bestäm \(a\).</p>',
         _I2463 + r'<p>Bestäm exponenten \(a\).</p>'),
        (r'<p>I modellen \(m=Cs^3\) används 18 g när \(s=2\). Bestäm \(C\).</p>',
         _I2463 + r'<p>Exponenten är \(a=3\). Bestäm konstanten \(C\).</p>'),
        (r'<p>Modellen är \(m(s)=2{,}25s^3\). Vilket \(s\) ger 80 g?</p>',
         _I2463 + r'<p>Modellen är \(m(s)=2{,}25s^3\). Uppskatta vilket \(s\) som ger 80 g material.</p>'),
    ]},
    '2.464': {'ers': [
        (r'<p>En potensfunktion är \(f(x)=2{,}5x^3\).</p>', _F2464),
        (r'b) Hur förändras funktionsvärdet om x fördubblas?</p>', r'b) Bestäm med vilken faktor funktionsvärdet ändras om \(x\) fördubblas.</p>'),
        (r'<p>För \(f(x)=2{,}5x^3\), bestäm \(f(2)\).</p>', _F2464 + r'<p>Bestäm \(f(2)\).</p>'),
        (r'<p>För en potensfunktion proportionell mot \(x^3\): med vilken faktor ändras funktionsvärdet när \(x\) fördubblas?</p>',
         _F2464 + r'<p>Bestäm med vilken faktor funktionsvärdet ändras om \(x\) fördubblas.</p>'),
    ]},
    '2.573': {'ers': [(r'<p>Potensfunktionen är \(f(x)=2x^3\).', r'<p>För funktionen \(f\) gäller att \(f(x)=2x^3\).')]},
    '2.574': {'ers': [(r'Med vilken faktor förändras y när x fördubblas?</p>', r'Med vilken faktor förändras \(y\) när \(x\) fördubblas?</p>')]},
    '2.595': {'ers': [(r'<p>För \(f(x)=x^2\): hur många gånger större blir funktionsvärdet när x fördubblas?</p>',
                       r'<p>För funktionen \(f\) gäller att \(f(x)=x^2\). Hur många gånger större blir funktionsvärdet när \(x\) fördubblas?</p>')]},
    '2.1176': {'ers': [(r'<p>För \(f(x)=3x^2\): hur många gånger större blir funktionsvärdet när \(x\) tredubblas?</p>',
                        r'<p>För funktionen \(f\) gäller att \(f(x)=3x^2\). Hur många gånger större blir funktionsvärdet när \(x\) tredubblas?</p>')]},
})
