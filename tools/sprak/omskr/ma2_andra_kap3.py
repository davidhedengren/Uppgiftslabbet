# Ma2 kapitel 3 (geometri), andra språkgenomläsningen (2026-12-04, användarbeslut: Ma2 först, ett område i taget).
# Förmågorna för samma uppgifter står i tools/fixtures/matematik-formagor-2026-12-04.json.
# Logg: agent/SPRAK_FORMAGOR_ANDRA_2026-12-04.md
R = {}

# geometriska_begrepp_definitioner
R.update({
    '3.31': {'ers': [(r'<p>Vilken beskrivning stämmer bäst för en <strong>transversal</strong>?</p>', r'<p>Beskriv vad som menas med en <strong>transversal</strong>.</p>')]},
    '3.93': {'ers': [(r'<p>Vilken beskrivning stämmer bäst för <strong>likbelägna vinklar</strong> när en transversal skär två parallella linjer?</p>',
                      r'<p>En transversal skär två parallella linjer. Beskriv vad som menas med <strong>likbelägna vinklar</strong>.</p>')]},
    '3.94': {'ers': [(r'<p>Vilken beskrivning stämmer bäst för <strong>alternatvinklar</strong>?</p>', r'<p>Beskriv vad som menas med <strong>alternatvinklar</strong>.</p>')]},
    '3.96': {'ers': [(r'<p>Vilket påstående kännetecknar <strong>likformiga figurer</strong>?</p>', r'<p>Beskriv vad som kännetecknar <strong>likformiga figurer</strong>.</p>')]},
    '3.191': {'ers': [(r'<p>Vilket påstående beskriver skillnaden mellan en radie och en diameter?</p>', r'<p>Beskriv skillnaden mellan en radie och en diameter i en cirkel.</p>')]},
    '3.213': {'ers': [(r'<p>Vilken beskrivning av en diagonal i en månghörning är korrekt?</p>', r'<p>Beskriv vad en diagonal i en månghörning är.</p>')]},
    '3.219': {'ers': [(r'<p>Vilken egenskap kännetecknar en likbent triangel?</p>', r'<p>Beskriv vad som kännetecknar en likbent triangel.</p>')]},
    '3.2077': {'ers': [(r'<p>Vilka påståenden är sanna?</p>', r'<p>Avgör vilka av påståendena som är sanna.</p>')], 'extra': {'visaAlternativ': True}},
    '3.215': {'ers': [(r'Den ena är \(68^\circ\). Hur stor är den andra?</p>', r'Den ena är \(68^\circ\). Bestäm den andra vinkeln.</p>')]},
    '3.216': {'ers': [(r'Hur stor är vertikalvinkeln mitt emot?</p>', r'Bestäm vertikalvinkeln till denna vinkel.</p>')]},
    '3.217': {'ers': [(r'Hur stor är den alternatvinkel som hör ihop med den?</p>', r'Bestäm vinkelns alternatvinkel.</p>')]},
    '3.218': {'ers': [(r'Hur stor är den likbelägna vinkeln?</p>', r'Bestäm den likbelägna vinkeln.</p>')]},
    '3.327': {'ers': [(r'Den ena är \(35^\circ\). Hur stor är den andra vinkeln?</p>', r'Den ena är \(35^\circ\). Bestäm den andra vinkeln.</p>')]},
    '3.347': {'ers': [(r'<p>Hur stor är vinkeln \(x\)?</p>', r'<p>Bestäm vinkeln \(x\).</p>')]},
    '6.07': {'ers': [(r'Vinkeln vid A är 50°. Hur stor är vinkeln vid B?</p>', r'Vinkeln vid \(A\) är 50°. Bestäm vinkeln vid \(B\).</p>')]},
    '3.2075': {'ers': [(r'Hur stor är den större vinkeln?</p>', r'Bestäm den större vinkeln.</p>')]},
    '3.495': {'ers': [(r'<p>Hur stor är vinkeln?</p>', r'<p>Bestäm vinkeln.</p>')]},
    '3.496': {'ers': [(r'<p>Hur många hörn har var och en?</p>', r'<p>Bestäm antalet hörn i var och en av månghörningarna.</p>')]},
    '3.2073': {'ers': [(r'Hur stor är vinkelsumman i en femhörning?</p>', r'Bestäm vinkelsumman i en femhörning.</p>')]},
    '3.2079': {'ers': [(r'Hur stor är vinkeln \(x\) mellan bisektriserna?</p>', r'Bestäm vinkeln \(x\) mellan bisektriserna.</p>')]},
})

# yttervinkelsatsen
R.update({
    '3.16': {'ers': [(r'<p><strong>Endast svar.</strong></p>', r'<p><strong>Endast svar krävs.</strong></p>')]},
    '3.32': {'ers': [(r'De två motstående inre vinklarna skiljer 22°.</p>', r'Skillnaden mellan de två motstående inre vinklarna är 22°.</p>')]},
    '3.276': {'ers': [(r'<p>Vilket påstående beskriver yttervinkelsatsen för en triangel?</p>', r'<p>Beskriv vad yttervinkelsatsen säger om en triangel.</p>')]},
    '3.292': {'ers': [(r'är 55°. Bestäm den andra.</p>', r'är 55°. Bestäm den andra motstående inre vinkeln.</p>')]},
    '3.346': {'ers': [(r'är \(50^\circ\). Bestäm den andra.</p>', r'är \(50^\circ\). Bestäm den andra motstående inre vinkeln.</p>')]},
    '3.306': {'ers': [(r'<p>Hur stor är vinkeln \(x\) mellan förlängningen och sidan \(GI\)?</p>', r'<p>Bestäm vinkeln \(x\) mellan förlängningen och sidan \(GI\).</p>')]},
    '3.322': {'ers': [(r'<p>I triangeln är vinkeln vid A 45°. Yttervinkeln vid B är 120°. Hur stor är vinkeln vid C?</p>',
                       r'<p>I triangeln är vinkeln vid \(A\) 45° och yttervinkeln vid \(B\) 120°. Bestäm vinkeln vid \(C\).</p>')]},
    '3.383': {'ers': [(r'<p>Hur stor är vinkeln \(x\) i tältets topp?</p>', r'<p>Bestäm vinkeln \(x\) i tältets topp.</p>')]},
    '3.389': {'ers': [(r'Bestäm \(x\) och yttervinkelns storlek. Vilken sorts triangel är det?</p>', r'Bestäm \(x\) och yttervinkelns storlek. Avgör också vilken sorts triangel det är.</p>')]},
    '3.555': {'ers': [(r'<p>Punkten D ligger på sidan BC.', r'<p>Punkten \(D\) ligger på sidan \(BC\).')]},
    '3.559': {'ers': [(r'<p>Punkten D ligger på sidan BC.', r'<p>Punkten \(D\) ligger på sidan \(BC\).')]},
    '3.556': {'ers': [(r'<p>Punkten D ligger inne i triangeln ABC.', r'<p>Punkten \(D\) ligger inne i triangeln \(ABC\).')]},
    '3.560': {'ers': [(r'<p>Punkten D ligger inne i triangeln ABC.', r'<p>Punkten \(D\) ligger inne i triangeln \(ABC\).')]},
    '3.557': {'ers': [(r'<p>Sidan CA är förlängd förbi A. Bestäm yttervinkeln \(x\) vid A.</p>', r'<p>Sidan \(CA\) är förlängd förbi \(A\). Bestäm yttervinkeln \(x\) vid \(A\).</p>')]},
    '3.558': {'ers': [(r'<p>Bestäm yttervinkeln \(x\) vid B.</p>', r'<p>Bestäm yttervinkeln \(x\) vid \(B\).</p>')]},
    '3.562': {'ers': [(r'<p>Bestäm vinkeln \(x\) vid A.</p>', r'<p>Bestäm vinkeln \(x\) vid \(A\).</p>')]},
    '3.2053': {'ers': [(r'Hur stor är yttervinkeln \(x\) vid \(C\)?</p>', r'Bestäm yttervinkeln \(x\) vid \(C\).</p>')]},
    '3.2056': {'ers': [(r'Hur stor är yttervinkeln \(x\) vid \(A\)?</p>', r'Bestäm yttervinkeln \(x\) vid \(A\).</p>')]},
    '3.2060': {'ers': [(r'Hur stor är den största av de två inre vinklarna?</p>', r'Bestäm den större av de två inre vinklarna.</p>')]},
    '3.2061': {'ers': [(r'<p>Kan en yttervinkel i en triangel vara mindre än en av de två motstående inre vinklarna?</p>',
                        r'<p>Avgör om en yttervinkel i en triangel kan vara mindre än en av de två motstående inre vinklarna. Motivera ditt svar.</p>')]},
    '3.2165': {'ers': [(r'<p>Utgå från figuren. Vilket samband mellan \(u\) och \(v\) stämmer?</p>', r'<p>Teckna med hjälp av figuren ett samband mellan \(u\) och \(v\).</p>')]},
})

# randvinkel_medelpunkt
R.update({
    '3.33': {
        'ers': [
            ('<p>AB är en diameter i en cirkel och C ligger på cirkeln.</p>',
             '<p>\\(AB\\) är en diameter i en cirkel och \\(C\\) ligger på cirkeln.</p>'),
        ],
    },
    '3.78': {
        'ers': [
            ('<p>I en cirkel är \\(AB\\) en diameter och \\(\\angle BAC=34^\\circ\\). M är cirkelns medelpunkt.</p>',
             '<p>I en cirkel är \\(AB\\) en diameter och \\(\\angle BAC=34^\\circ\\). \\(M\\) är cirkelns medelpunkt.</p>'),
        ],
    },
    '3.114': {
        'ers': [
            ('<p>Punkterna A, B, C och D ligger på cirkelns rand.</p>',
             '<p>Punkterna \\(A\\), \\(B\\), \\(C\\) och \\(D\\) ligger på cirkelns rand.</p>'),
            ('<p>Visa med hjälp av randvinkelsatsen att de motstående vinklarna i fyrhörningen ABCD tillsammans är \\(180^\\circ\\).</p>',
             '<p>Visa med hjälp av randvinkelsatsen att de motstående vinklarna i fyrhörningen \\(ABCD\\) tillsammans är \\(180^\\circ\\).</p>'),
        ],
    },
    '3.158': {
        'ers': [
            ('<p>AB är en diameter i en cirkel och C är en annan punkt på cirkeln. Vinkeln \\(\\angle BAC=34^\\circ\\). Bestäm vinklarna \\(\\angle ACB\\) och \\(\\angle ABC\\).</p>',
             '<p>\\(AB\\) är en diameter i en cirkel och \\(C\\) är en annan punkt på cirkeln. Vinkeln \\(\\angle BAC=34^\\circ\\). Bestäm vinklarna \\(\\angle ACB\\) och \\(\\angle ABC\\).</p>'),
        ],
    },
    '3.208': {
        'ers': [
            ('<p>I figuren är M cirkelns medelpunkt. De två medelpunktsvinklarna är \\(138^\\circ\\) och \\(76^\\circ\\).</p>',
             '<p>I figuren är \\(M\\) cirkelns medelpunkt. De två medelpunktsvinklarna är \\(138^\\circ\\) och \\(76^\\circ\\).</p>'),
        ],
    },
    '3.308': {
        'ers': [
            ('<p>AB är en diameter i en cirkel och C ligger på cirkeln. Bestäm \\(\\angle ACB\\).</p>',
             '<p>\\(AB\\) är en diameter i en cirkel och \\(C\\) ligger på cirkeln. Bestäm \\(\\angle ACB\\).</p>'),
        ],
    },
    '3.414': {
        'ers': [
            ('<p>I figuren är M cirkelns medelpunkt och medelpunktsvinkeln \\(\\angle AMB=110^\\circ\\). Punkten C ligger på den mindre bågen AB.</p>',
             '<p>I figuren är \\(M\\) cirkelns medelpunkt och medelpunktsvinkeln \\(\\angle AMB=110^\\circ\\). Punkten \\(C\\) ligger på den mindre bågen \\(AB\\).</p>'),
        ],
    },
    '3.415': {
        'ers': [
            ('<p>Fyrhörningen ABCD är inskriven i en cirkel, alltså ligger alla fyra hörnen på cirkeln. \\(\\angle A=72^\\circ\\) och \\(\\angle B=95^\\circ\\).</p>',
             '<p>Fyrhörningen \\(ABCD\\) är inskriven i en cirkel, det vill säga alla fyra hörnen ligger på cirkeln. \\(\\angle A=72^\\circ\\) och \\(\\angle B=95^\\circ\\).</p>'),
        ],
    },
    '3.416': {
        'ers': [
            ('<p>I figuren är M cirkelns medelpunkt. Punkterna A, B och C ligger på cirkeln och \\(\\angle MAB=22^\\circ\\).</p>',
             '<p>I figuren är \\(M\\) cirkelns medelpunkt. Punkterna \\(A\\), \\(B\\) och \\(C\\) ligger på cirkeln och \\(\\angle MAB=22^\\circ\\).</p>'),
        ],
    },
    '3.417': {
        'ers': [
            ('<p>Punkterna A, B, C och D ligger på en cirkel med medelpunkten M. C och D ligger på samma sida om kordan AB, så randvinklarna \\(\\angle ACB\\) och \\(\\angle ADB\\) står på samma båge AB.</p>',
             '<p>Punkterna \\(A\\), \\(B\\), \\(C\\) och \\(D\\) ligger på en cirkel med medelpunkten \\(M\\). \\(C\\) och \\(D\\) ligger på samma sida om kordan \\(AB\\), så randvinklarna \\(\\angle ACB\\) och \\(\\angle ADB\\) står på samma båge \\(AB\\).</p>'),
            ('<p>Punkterna A, B och C ligger på en cirkel med medelpunkten M. Randvinkeln \\(\\angle ACB=58^\\circ\\) står på den mindre bågen AB.</p>',
             '<p>Punkterna \\(A\\), \\(B\\) och \\(C\\) ligger på en cirkel med medelpunkten \\(M\\). Randvinkeln \\(\\angle ACB=58^\\circ\\) står på den mindre bågen \\(AB\\).</p>'),
            ('b) Hur stor är medelpunktsvinkeln \\(\\angle AMB\\)?</p>',
             'b) Bestäm medelpunktsvinkeln \\(\\angle AMB\\).</p>'),
        ],
    },
    '3.418': {
        'ers': [
            ('<p>I figuren är AB en diameter i cirkeln med medelpunkten M. Punkterna C och D ligger på cirkeln och \\(\\angle CAB=36^\\circ\\).</p>',
             '<p>I figuren är \\(AB\\) en diameter i cirkeln med medelpunkten \\(M\\). Punkterna \\(C\\) och \\(D\\) ligger på cirkeln och \\(\\angle CAB=36^\\circ\\).</p>'),
        ],
    },
    '3.419': {
        'ers': [
            ('<p>En fotbollsspelare står i punkten P och ser målet AB under vinkeln \\(\\angle APB=28^\\circ\\). Cirkeln går genom A, B och P. Punkten Q ligger på samma cirkelbåge som P, och punkten R ligger innanför cirkeln, på samma sida om målet.</p>',
             '<p>En fotbollsspelare står i punkten \\(P\\) och ser målet \\(AB\\) under vinkeln \\(\\angle APB=28^\\circ\\). Cirkeln går genom \\(A\\), \\(B\\) och \\(P\\). Punkten \\(Q\\) ligger på samma cirkelbåge som \\(P\\), och punkten \\(R\\) ligger innanför cirkeln, på samma sida om målet.</p>'),
            ('<p>a) Under hur stor vinkel ser en spelare i Q målet?<br>b) Visa att en spelare i R ser målet under en vinkel som är större än \\(28^\\circ\\).</p>',
             '<p>a) Bestäm vinkeln under vilken en spelare i \\(Q\\) ser målet.<br>b) Visa att en spelare i \\(R\\) ser målet under en vinkel som är större än \\(28^\\circ\\).</p>'),
            ('<p>Under hur stor vinkel ser en spelare i Q målet?</p>',
             '<p>Under hur stor vinkel ser en spelare i \\(Q\\) målet?</p>'),
            ('<p>Visa att en spelare i R ser målet under en vinkel som är större än \\(28^\\circ\\).</p>',
             '<p>Visa att en spelare i \\(R\\) ser målet under en vinkel som är större än \\(28^\\circ\\).</p>'),
        ],
    },
    '3.420': {
        'ers': [
            ('<p>Femhörningen ABCDE är regelbunden, alltså är alla sidor lika långa och alla vinklar lika stora. Den är inskriven i en cirkel med medelpunkten M. I figuren är diagonalerna AC och AD utritade.</p>',
             '<p>Femhörningen \\(ABCDE\\) är regelbunden, det vill säga alla sidor är lika långa och alla vinklar lika stora. Den är inskriven i en cirkel med medelpunkten \\(M\\). I figuren är diagonalerna \\(AC\\) och \\(AD\\) utritade.</p>'),
        ],
    },
    '3.421': {
        'ers': [
            ('<p>I figuren är M cirkelns medelpunkt och BC en diameter. Punkten A ligger på cirkeln. Randvinkeln \\(\\angle ABC=v\\) och medelpunktsvinkeln \\(\\angle AMC=w\\) står på samma båge AC.</p>',
             '<p>I figuren är \\(M\\) cirkelns medelpunkt och \\(BC\\) en diameter. Punkten \\(A\\) ligger på cirkeln. Randvinkeln \\(\\angle ABC=v\\) och medelpunktsvinkeln \\(\\angle AMC=w\\) står på samma båge \\(AC\\).</p>'),
        ],
    },
    '3.422': {
        'ers': [
            ('<p>Fyrhörningen ABCD är inskriven i en cirkel. Vinklarna är \\(\\angle A=(2x+10)^\\circ\\), \\(\\angle B=(x+60)^\\circ\\) och \\(\\angle C=(3x-5)^\\circ\\).</p>',
             '<p>Fyrhörningen \\(ABCD\\) är inskriven i en cirkel. Vinklarna är \\(\\angle A=(2x+10)^\\circ\\), \\(\\angle B=(x+60)^\\circ\\) och \\(\\angle C=(3x-5)^\\circ\\).</p>'),
        ],
    },
    '3.423': {
        'ers': [
            ('<p>I figuren är AB en diameter i cirkeln med medelpunkten M, och C ligger på cirkeln. Sträckan MC är utritad.</p>',
             '<p>I figuren är \\(AB\\) en diameter i cirkeln med medelpunkten \\(M\\), och \\(C\\) ligger på cirkeln. Sträckan \\(MC\\) är utritad.</p>'),
            ('<p>Visa att \\(\\angle ACB=90^\\circ\\) utan att använda randvinkelsatsen. Använd i stället att MA, MB och MC är radier.</p>',
             '<p>Visa att \\(\\angle ACB=90^\\circ\\) utan att använda randvinkelsatsen. Använd i stället att \\(MA\\), \\(MB\\) och \\(MC\\) är radier.</p>'),
        ],
    },
    '3.424': {
        'ers': [
            ('<p>Punkterna A, B, C och D ligger på en cirkel. Kordorna AC och BD skär varandra i punkten P. Det gäller att \\(\\angle DAC=25^\\circ\\) och \\(\\angle ADB=35^\\circ\\).</p>',
             '<p>Punkterna \\(A\\), \\(B\\), \\(C\\) och \\(D\\) ligger på en cirkel. Kordorna \\(AC\\) och \\(BD\\) skär varandra i punkten \\(P\\). Det gäller att \\(\\angle DAC=25^\\circ\\) och \\(\\angle ADB=35^\\circ\\).</p>'),
        ],
    },
    '3.61': {
        'ers': [
            ('<p>Vilket alternativ stämmer?</p>',
             '<p>Avgör vilka av beskrivningarna nedan som är korrekta.</p>'),
        ],
    },
    '3.91': {
        'ers': [
            ('<p>Vilken beskrivning stämmer för en <strong>diameter</strong>?</p>',
             '<p>Beskriv vad som menas med en <strong>diameter</strong>.</p>'),
        ],
    },
    '3.95': {
        'ers': [
            ('<p>Vilken beskrivning stämmer för en <strong>korda</strong>?</p>',
             '<p>Beskriv vad som menas med en <strong>korda</strong>.</p>'),
        ],
    },
    '3.92': {
        'ers': [
            ('<p>Vilken mening använder begreppen korrekt?</p>',
             '<p>Avgör vilken av meningarna som använder begreppen korrekt.</p>'),
        ],
    },
    '3.180': {
        'ers': [
            ('där \\(M\\) är cirkelns medelpunkt. Motivera.</p>',
             'där \\(M\\) är cirkelns medelpunkt. Motivera dina svar.</p>'),
        ],
    },
    '3.293': {
        'ers': [
            ('<p>Hur stor är randvinkeln \\(x\\) i figuren? \\(M\\) är cirkelns medelpunkt.</p>',
             '<p>\\(M\\) är cirkelns medelpunkt. Bestäm randvinkeln \\(x\\) i figuren.</p>'),
        ],
    },
    '3.331': {
        'ers': [
            ('Hur stor är vinkeln \\(ACB\\)?</p>',
             'Bestäm vinkeln \\(ACB\\).</p>'),
        ],
    },
    '3.332': {
        'ers': [
            ('Hur stor är vinkeln mittemot diametern?</p>',
             'Bestäm vinkeln mittemot diametern.</p>'),
        ],
    },
    '3.345': {
        'ers': [
            ('Hur stor är medelpunktsvinkeln som står på samma båge?</p>',
             'Bestäm medelpunktsvinkeln som står på samma båge.</p>'),
        ],
    },
    '3.361': {
        'ers': [
            ('Hur stora blir vinklarna \\(ACB\\), \\(ADB\\) och \\(AEB\\)?</p>',
             'Bestäm vinklarna \\(ACB\\), \\(ADB\\) och \\(AEB\\).</p>'),
        ],
    },
    '3.366': {
        'ers': [
            ('Hur stora är vinklarna \\(x\\) och \\(y\\) i figuren?</p>',
             'Bestäm vinklarna \\(x\\) och \\(y\\) i figuren.</p>'),
        ],
    },
    '3.371': {
        'ers': [
            ('Hur stora är vinklarna \\(x\\) och \\(y\\)?</p>',
             'Bestäm vinklarna \\(x\\) och \\(y\\).</p>'),
        ],
    },
    '3.369': {
        'ers': [
            ('Hur stor är vinkeln \\(x\\) mellan gångarna från \\(D\\), och hur stor är vinkeln \\(y\\) vid fontänen?</p>',
             'Bestäm vinkeln \\(x\\) mellan gångarna från \\(D\\) och vinkeln \\(y\\) vid fontänen.</p>'),
        ],
    },
    '3.372': {
        'ers': [
            ('Bestäm \\(x\\) och \\(y\\). Vad har Kim gjort fel?</p>',
             'Bestäm \\(x\\) och \\(y\\). Förklara vad Kim har gjort fel.</p>'),
        ],
    },
    '3.2132': {
        'ers': [
            ('Hur stor är vinkeln \\(x\\) vid 5?</p>',
             'Bestäm vinkeln \\(x\\) vid 5.</p>'),
        ],
    },
})

# pythagoras
R.update({
    '3.456': {
        'ers': [
            ('<p>En myra sitter i hörnet A på en tegelsten som är 24 cm lång, 12 cm bred och 6 cm hög. Den vill gå till det motsatta hörnet G. Myran kan bara gå på stenens yta.</p>',
             '<p>En myra sitter i hörnet \\(A\\) på en tegelsten som är 24 cm lång, 12 cm bred och 6 cm hög. Den vill gå till det motsatta hörnet \\(G\\). Myran kan bara gå på stenens yta.</p>'),
        ],
    },
    '3.457': {
        'ers': [
            ('<p>År 1876 hittade James Garfield, som senare blev USA:s president, ett eget bevis för Pythagoras sats. Det bygger på figuren nedan. Två likadana rätvinkliga trianglar med kateterna \\(a\\) och \\(b\\) och hypotenusan \\(c\\) läggs så att de tillsammans med en tredje triangel bildar en parallelltrapets.</p>',
             '<p>År 1876 hittade James Garfield, som senare blev \\(USA\\):s president, ett eget bevis för Pythagoras sats. Det bygger på figuren nedan. Två likadana rätvinkliga trianglar med kateterna \\(a\\) och \\(b\\) och hypotenusan \\(c\\) läggs så att de tillsammans med en tredje triangel bildar en parallelltrapets.</p>'),
            ('<p>a) Visa att vinkeln vid M i den mittersta triangeln är rät.<br>b) Beräkna parallelltrapetsens area på två sätt och visa att \\(a^2+b^2=c^2\\).</p>',
             '<p>a) Visa att vinkeln vid \\(M\\) i den mittersta triangeln är rät.<br>b) Beräkna parallelltrapetsens area på två sätt och visa att \\(a^2+b^2=c^2\\).</p>'),
        ],
    },
    '3.459': {
        'ers': [
            ('<p>Triangeln ABC har sidorna \\(AB=14\\) cm, \\(AC=13\\) cm och \\(BC=15\\) cm. Höjden från C träffar AB i punkten H.</p>',
             '<p>Triangeln \\(ABC\\) har sidorna \\(AB=14\\) cm, \\(AC=13\\) cm och \\(BC=15\\) cm. Höjden från \\(C\\) träffar \\(AB\\) i punkten \\(H\\).</p>'),
        ],
    },
    '3.62': {
        'ers': [
            ('<p><strong>Endast svar.</strong></p>',
             '<p><strong>Endast svar krävs.</strong></p>'),
        ],
    },
    '3.142': {
        'ers': [
            ('<p>Hur lång är hypotenusan \\(c\\)?</p>',
             '<p>Bestäm hypotenusan \\(c\\).</p>'),
        ],
    },
    '3.302': {
        'ers': [
            ('Hur lång är den tredje sidan?</p>',
             'Bestäm den tredje sidans längd.</p>'),
        ],
    },
    '3.2001': {
        'ers': [
            ('Hur lång är hypotenusan?</p>',
             'Bestäm hypotenusans längd.</p>'),
        ],
    },
    '3.2007': {
        'ers': [
            ('Hur lång är kvadratens diagonal?</p>',
             'Bestäm kvadratens diagonal.</p>'),
        ],
    },
    '3.2152': {
        'ers': [
            ('Hur stor är tomtens area?</p>',
             'Bestäm tomtens area.</p>'),
        ],
    },
    '3.334': {
        'ers': [
            ('<p>Har en triangel med sidlängderna 7, 24 och 25 en rät vinkel?</p>',
             '<p>Avgör om en triangel med sidlängderna 7, 24 och 25 har en rät vinkel. Motivera ditt svar.</p>'),
        ],
    },
    '3.464': {
        'ers': [
            ('och 15 cm. Är den rätvinklig?</p>',
             'och 15 cm. Avgör om triangeln är rätvinklig. Motivera ditt svar.</p>'),
        ],
    },
    '3.465': {
        'ers': [
            ('mäter diagonalen till 99 cm. Är hörnen räta?</p>',
             'mäter diagonalen till 99 cm. Avgör om hörnen är räta. Motivera ditt svar.</p>'),
        ],
    },
    '3.633': {
        'ers': [
            ('<p>Är triangeln rätvinklig?</p>',
             '<p>Avgör om triangeln är rätvinklig. Motivera ditt svar.</p>'),
        ],
    },
    '3.634': {
        'ers': [
            ('<p>Blir triangeln rätvinklig?</p>',
             '<p>Avgör om triangeln blir rätvinklig. Motivera ditt svar.</p>'),
        ],
    },
    '3.2003': {
        'ers': [
            ('Vad kan hon dra för slutsats om vinkeln i hörnet?</p>',
             'Vilken slutsats kan hon dra om vinkeln i hörnet? Motivera ditt svar.</p>'),
        ],
    },
    '3.2008': {
        'ers': [
            ('<p>Vilka av trianglarna med de angivna sidlängderna är rätvinkliga?</p>',
             '<p>Avgör vilka av trianglarna med sidlängderna nedan som är rätvinkliga.</p>'),
        ],
    },
    '3.455': {
        'ers': [
            ('Hur lång är bottendiagonalen, alltså den streckade sträckan',
             'Hur lång är bottendiagonalen, det vill säga den streckade sträckan'),
        ],
    },
    '3.462': {
        'ers': [
            ('Sidorna kan alltså skrivas',
             'Sidorna kan därför skrivas'),
        ],
    },
    '3.627': {
        'ers': [
            ('<p>Vilken likhet stämmer enligt Pythagoras sats?</p>',
             '<p>Teckna sambandet mellan \\(p\\), \\(q\\) och \\(r\\) enligt Pythagoras sats.</p>'),
        ],
    },
})

# avstandsformeln_mittpunktsformeln
R.update({
    '3.06': {
        'ers': [
            ('<p>Punkterna är \\(A=(-2,5)\\) och \\(B=(6,1)\\). Punkten \\(P\\) ligger på \\(x\\)-axeln och har lika långt till A som till B.</p>',
             '<p>Punkterna är \\(A=(-2,5)\\) och \\(B=(6,1)\\). Punkten \\(P\\) ligger på \\(x\\)-axeln och har lika långt till \\(A\\) som till \\(B\\).</p>'),
        ],
    },
    '3.84': {
        'ers': [
            ('<p>Punkten M=(4,1) är mittpunkt på sträckan AB. Ena ändpunkten är A=(-2,5). Bestäm koordinaterna för B.</p>',
             '<p>Punkten \\(M=(4,1)\\) är mittpunkt på sträckan \\(AB\\). Den ena ändpunkten är \\(A=(-2,5)\\). Bestäm koordinaterna för \\(B\\).</p>'),
        ],
    },
    '3.265': {
        'ers': [
            ('<p>Punkten \\(M=(3,5)\\) är mittpunkt på AB. Om \\(A=(1,2)\\), bestäm B.</p>',
             '<p>Punkten \\(M=(3,5)\\) är mittpunkt på sträckan \\(AB\\). Den ena ändpunkten är \\(A=(1,2)\\). Bestäm koordinaterna för \\(B\\).</p>'),
        ],
    },
    '6.15': {
        'ers': [
            ('<p>Punkten \\(M=(4,2)\\) är mittpunkt på sträckan AB. Punkten \\(A=(1,-3)\\). Bestäm koordinaterna för B.</p>',
             '<p>Punkten \\(M=(4,2)\\) är mittpunkt på sträckan \\(AB\\). Den ena ändpunkten är \\(A=(1,-3)\\). Bestäm koordinaterna för \\(B\\).</p>'),
        ],
    },
    '3.263': {
        'ers': [
            ('och \\(B=(8,10)\\). Ange koordinaterna som (x, y).</p>',
             'och \\(B=(8,10)\\).</p>'),
        ],
        'kg': 'Ange koordinaterna som \\((x,y)\\).',
    },
    '3.295': {
        'ers': [
            ('<p>Mittpunkten ligger mellan \\(A=(2,1)\\) och \\(B=(8,5)\\).</p>',
             '<p>Punkterna \\(A=(2,1)\\) och \\(B=(8,5)\\) är givna.</p>'),
            ('<p>Bestäm mittpunktens x-koordinat.</p>',
             '<p>Bestäm \\(x\\)-koordinaten för mittpunkten på sträckan \\(AB\\).</p>'),
        ],
    },
    '3.326': {
        'ers': [
            ('<p>Vad har Elin gjort fel? Bestäm avståndet.</p>',
             '<p>Förklara vad Elin har gjort fel och bestäm avståndet.</p>'),
        ],
    },
    '3.343': {
        'ers': [
            ('Var hamnar hon?</p>',
             'Bestäm koordinaterna för den punkt där hon hamnar.</p>'),
        ],
    },
    '3.508': {
        'ers': [
            ('<p>Visa att triangeln är likbent. Ange längden av de två lika långa sidorna exakt.</p>',
             '<p>Visa att triangeln är likbent och bestäm längden av de två lika långa sidorna.</p>'),
        ],
        'kg': 'Svara exakt.',
    },
    '3.675': {
        'ers': [
            ('<p>Hur långt är det mellan \\(A\\) och \\(B\\)?</p>',
             '<p>Bestäm avståndet mellan \\(A\\) och \\(B\\).</p>'),
        ],
    },
    '3.677': {
        'ers': [
            ('<p>Hur långt från origo ligger punkten \\(P=(9,12)\\)?</p>',
             '<p>Bestäm avståndet från origo till punkten \\(P=(9,12)\\).</p>'),
        ],
    },
    '3.679': {
        'ers': [
            ('på y-axeln till \\(B=(6,0)\\) på x-axeln.</p>',
             'på \\(y\\)-axeln till \\(B=(6,0)\\) på \\(x\\)-axeln.</p>'),
            ('<p>Var ligger sträckans mittpunkt?</p>',
             '<p>Bestäm sträckans mittpunkt.</p>'),
        ],
    },
    '3.681': {
        'ers': [
            ('<p>Vilken formel ger avståndet \\(d\\) mellan punkterna',
             '<p>Ange en formel för avståndet \\(d\\) mellan punkterna'),
            ('och \\((x_2,y_2)\\)?</p>',
             'och \\((x_2,y_2)\\).</p>'),
        ],
    },
    '3.682': {
        'ers': [
            ('<p>Hur beräknas mittpunkten \\(M\\) på sträckan mellan \\((x_1,y_1)\\) och \\((x_2,y_2)\\)?</p>',
             '<p>Ange en formel för mittpunkten \\(M\\) på sträckan mellan \\((x_1,y_1)\\) och \\((x_2,y_2)\\).</p>'),
        ],
    },
    '3.684': {
        'ers': [
            ('<p>Hur stor är cirkelns radie?</p>',
             '<p>Bestäm cirkelns radie.</p>'),
        ],
    },
    '3.2035': {
        'ers': [
            ('<p>Punkten \\(P\\) ligger på x-axeln',
             '<p>Punkten \\(P\\) ligger på \\(x\\)-axeln'),
            ('Bestäm \\(P\\):s x-koordinat.</p>',
             'Bestäm \\(x\\)-koordinaten för \\(P\\).</p>'),
        ],
    },
    '3.2036': {
        'ers': [
            ('Vilken typ av triangel är det?</p>',
             'Avgör vilken typ av triangel det är.</p>'),
        ],
    },
})
