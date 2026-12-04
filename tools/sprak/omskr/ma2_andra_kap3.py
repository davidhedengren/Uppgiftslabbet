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

# likformighet
R.update({
    '3.398': {
        'ers': [
            ('<p>Trianglarna PQR och KLM är likformiga med P ↔ K, Q ↔ L och R ↔ M. PQ = 4 cm, QR = 6 cm, RP = 8 cm, KL = 10 cm och LM = 15 cm.</p>',
             '<p>Trianglarna \\(PQR\\) och \\(KLM\\) är likformiga med \\(P\\leftrightarrow K\\), \\(Q\\leftrightarrow L\\) och \\(R\\leftrightarrow M\\). \\(PQ=4\\) cm, \\(QR=6\\) cm, \\(RP=8\\) cm, \\(KL=10\\) cm och \\(LM=15\\) cm.</p>'),
            ('<p>a) Beräkna MK.</p>',
             '<p>a) Beräkna \\(MK\\).</p>'),
            ('<p>Beräkna MK.</p>',
             '<p>Beräkna \\(MK\\).</p>'),
        ],
    },
    '3.400': {
        'ers': [
            ('<p>Åns raka strandlinjer är parallella. C ligger på den bortre stranden och D på den närmare, så CD är vinkelrät mot strandlinjerna och är åns bredd. A och B ligger på land. A, D och C ligger på en rät linje, och likaså B, E och C. AB och DE är parallella. AD = 8 m, AB = 15 m och DE = 9 m.</p>',
             '<p>Åns raka strandlinjer är parallella. \\(C\\) ligger på den bortre stranden och \\(D\\) på den närmare, så \\(CD\\) är vinkelrät mot strandlinjerna och är åns bredd. \\(A\\) och \\(B\\) ligger på land. \\(A\\), \\(D\\) och \\(C\\) ligger på en rät linje, och likaså \\(B\\), \\(E\\) och \\(C\\). \\(AB\\) och \\(DE\\) är parallella. \\(AD=8\\) m, \\(AB=15\\) m och \\(DE=9\\) m.</p>'),
            ('<p>Bestäm åns bredd CD.</p>',
             '<p>Bestäm åns bredd \\(CD\\).</p>'),
        ],
    },
    '3.401': {
        'ers': [
            ('<p>I ett lodrätt tvärsnitt av ett tak är AB vågrät och AC lodrät. Taklinjen CB är rak. Två lodräta stöd står på AB: stödet DE går från E upp till D på taklinjen, och stödet FG går från F upp till G på taklinjen. AE = 4 m, EB = 6 m, EF = 3 m och DE = 3,6 m.</p>',
             '<p>I ett lodrätt tvärsnitt av ett tak är \\(AB\\) vågrät och \\(AC\\) lodrät. Taklinjen \\(CB\\) är rak. Två lodräta stöd står på \\(AB\\): stödet \\(DE\\) går från \\(E\\) upp till \\(D\\) på taklinjen, och stödet \\(FG\\) går från \\(F\\) upp till \\(G\\) på taklinjen. \\(AE=4\\) m, \\(EB=6\\) m, \\(EF=3\\) m och \\(DE=3{,}6\\) m.</p>'),
            ('<p>a) Beräkna takhöjden AC.</p>',
             '<p>a) Beräkna takhöjden \\(AC\\).</p>'),
            ('<p>b) Beräkna längden på det kortare stödet FG.</p>',
             '<p>b) Beräkna längden på det kortare stödet \\(FG\\).</p>'),
            ('<p>Beräkna takhöjden AC.</p>',
             '<p>Beräkna takhöjden \\(AC\\).</p>'),
            ('<p>Beräkna längden på det kortare stödet FG.</p>',
             '<p>Beräkna längden på det kortare stödet \\(FG\\).</p>'),
        ],
    },
    '3.402': {
        'ers': [
            ('<p>Ett snedtak visas i ett lodrätt tvärsnitt. AB är vågrät, AC och DE är lodräta, E ligger på AB och C, D, B ligger på samma raka taklinje. AC = 2,4 m, DE = 1,5 m och CD = 1,2 m. Måtten CD och DB mäts längs taklinjen.</p>',
             '<p>Ett snedtak visas i ett lodrätt tvärsnitt. \\(AB\\) är vågrät, \\(AC\\) och \\(DE\\) är lodräta, \\(E\\) ligger på \\(AB\\) och \\(C\\), \\(D\\), \\(B\\) ligger på samma raka taklinje. \\(AC=2{,}4\\) m, \\(DE=1{,}5\\) m och \\(CD=1{,}2\\) m. Måtten \\(CD\\) och \\(DB\\) mäts längs taklinjen.</p>'),
            ('<p>a) Beräkna DB.</p>',
             '<p>a) Beräkna \\(DB\\).</p>'),
            ('<p>b) Bestäm taklinjens hela längd CB.</p>',
             '<p>b) Bestäm taklinjens hela längd \\(CB\\).</p>'),
            ('<p>Beräkna DB.</p>',
             '<p>Beräkna \\(DB\\).</p>'),
            ('<p>Bestäm taklinjens hela längd CB.</p>',
             '<p>Bestäm taklinjens hela längd \\(CB\\).</p>'),
        ],
    },
    '3.404': {
        'ers': [
            ('<p>I triangeln ABC är DE parallell med AB. D ligger på AC och E på BC. CD = 6 cm och DA = 3 cm. Arean av triangeln CDE är 24 cm².</p>',
             '<p>I triangeln \\(ABC\\) är \\(DE\\) parallell med \\(AB\\). \\(D\\) ligger på \\(AC\\) och \\(E\\) på \\(BC\\). \\(CD=6\\) cm och \\(DA=3\\) cm. Arean av triangeln \\(CDE\\) är 24 cm².</p>'),
            ('<p>a) Beräkna arean av triangeln ABC.</p>',
             '<p>a) Beräkna arean av triangeln \\(ABC\\).</p>'),
            ('<p>b) Beräkna arean av fyrhörningen ADEB.</p>',
             '<p>b) Beräkna arean av fyrhörningen \\(ADEB\\).</p>'),
            ('<p>Beräkna arean av triangeln ABC.</p>',
             '<p>Beräkna arean av triangeln \\(ABC\\).</p>'),
            ('<p>Beräkna arean av fyrhörningen ADEB.</p>',
             '<p>Beräkna arean av fyrhörningen \\(ADEB\\).</p>'),
        ],
    },
    '3.409': {
        'ers': [
            ('<p>I triangeln ABC ska DE dras parallellt med AB så att triangeln CDE och fyrhörningen ADEB får lika stor area. D ligger på AC och E på BC. AC = 18 cm.</p>',
             '<p>I triangeln \\(ABC\\) ska \\(DE\\) dras parallellt med \\(AB\\) så att triangeln \\(CDE\\) och fyrhörningen \\(ADEB\\) får lika stor area. \\(D\\) ligger på \\(AC\\) och \\(E\\) på \\(BC\\). \\(AC=18\\) cm.</p>'),
            ('<p>a) Selma föreslår att D och E ska vara sidornas mittpunkter. Förklara varför det inte ger två lika stora areor.</p>',
             '<p>a) Selma föreslår att \\(D\\) och \\(E\\) ska vara sidornas mittpunkter. Förklara varför det inte ger två lika stora areor.</p>'),
            ('<p>b) Beräkna CD när areorna är lika.</p>',
             '<p>b) Beräkna \\(CD\\) när areorna är lika.</p>'),
            ('<p>c) Antag mer allmänt att fyrhörningens area ska vara m gånger den lilla triangelns area, där m &gt; 0. Härled ett uttryck för CD/CA.</p>',
             '<p>c) Antag mer allmänt att fyrhörningens area ska vara \\(m\\) gånger den lilla triangelns area, där \\(m&gt;0\\). Härled ett uttryck för \\(CD/CA\\).</p>'),
            ('<p>Selma föreslår att D och E ska vara sidornas mittpunkter. Förklara varför det inte ger två lika stora areor.</p>',
             '<p>Selma föreslår att \\(D\\) och \\(E\\) ska vara sidornas mittpunkter. Förklara varför det inte ger två lika stora areor.</p>'),
            ('<p>Beräkna CD när areorna är lika.</p>',
             '<p>Beräkna \\(CD\\) när areorna är lika.</p>'),
            ('<p>Antag mer allmänt att fyrhörningens area ska vara m gånger den lilla triangelns area, där m &gt; 0. Härled ett uttryck för CD/CA.</p>',
             '<p>Antag mer allmänt att fyrhörningens area ska vara \\(m\\) gånger den lilla triangelns area, där \\(m&gt;0\\). Härled ett uttryck för \\(CD/CA\\).</p>'),
        ],
    },
    '3.411': {
        'ers': [
            ('<p>Två parallella, lodräta väggar står 6,0 m från varandra på ett vågrätt golv. En rak stötta går från punkten A på den vänstra väggen, 8,0 m över golvet, ned till punkten B där den högra väggen möter golvet. En annan rak stötta går från punkten D där den vänstra väggen möter golvet, upp till punkten C på den högra väggen, 4,5 m över golvet. Stöttorna korsas i P.</p>',
             '<p>Två parallella, lodräta väggar står 6,0 m från varandra på ett vågrätt golv. En rak stötta går från punkten \\(A\\) på den vänstra väggen, 8,0 m över golvet, ned till punkten \\(B\\) där den högra väggen möter golvet. En annan rak stötta går från punkten \\(D\\) där den vänstra väggen möter golvet, upp till punkten \\(C\\) på den högra väggen, 4,5 m över golvet. Stöttorna korsas i \\(P\\).</p>'),
            ('<p>a) Beräkna höjden h från golvet till P.</p>',
             '<p>a) Beräkna höjden \\(h\\) från golvet till \\(P\\).</p>'),
            ('<p>Beräkna höjden h från golvet till P.</p>',
             '<p>Beräkna höjden \\(h\\) från golvet till \\(P\\).</p>'),
            ('<p>b) Visa att höjden inte beror på avståndet mellan väggarna om stöttornas höjder på väggarna, a och b, är oförändrade. Härled ett uttryck för h.</p>',
             '<p>b) Visa att höjden inte beror på avståndet mellan väggarna om stöttornas höjder på väggarna, \\(a\\) och \\(b\\), är oförändrade. Härled ett uttryck för \\(h\\).</p>'),
            ('<p>Visa att höjden inte beror på avståndet mellan väggarna om stöttornas höjder på väggarna, a och b, är oförändrade. Härled ett uttryck för h.</p>',
             '<p>Visa att höjden inte beror på avståndet mellan väggarna om stöttornas höjder på väggarna, \\(a\\) och \\(b\\), är oförändrade. Härled ett uttryck för \\(h\\).</p>'),
        ],
    },
    '3.412': {
        'ers': [
            ('<p>Triangeln ABC har basen AB = 12 cm och den vinkelräta höjden 9 cm. En rektangel PQRS placeras med PQ på AB, S på AC och R på BC. Rektangelns bredd är x cm och höjden y cm, där 0 &lt; y &lt; 9. Figuren visar en möjlig placering. Rektangelns area ska vara 24 cm².</p>',
             '<p>Triangeln \\(ABC\\) har basen \\(AB=12\\) cm och den vinkelräta höjden 9 cm. En rektangel \\(PQRS\\) placeras med \\(PQ\\) på \\(AB\\), \\(S\\) på \\(AC\\) och \\(R\\) på \\(BC\\). Rektangelns bredd är \\(x\\) cm och höjden \\(y\\) cm, där \\(0&lt;y&lt;9\\). Figuren visar en möjlig placering. Rektangelns area ska vara 24 cm².</p>'),
            ('Uttryck rektangelns bredd x med hjälp av höjden y.</p>',
             'Uttryck rektangelns bredd \\(x\\) med hjälp av höjden \\(y\\).</p>'),
            ('Bestäm alla möjliga höjder y som ger arean 24 cm². Ange höjderna i stigande ordning.</p>',
             'Bestäm alla möjliga höjder \\(y\\) som ger arean 24 cm².</p>'),
            ('<p>Bestäm rektangelns bredd när höjden är 3 cm respektive 6 cm. Ange bredderna i denna ordning i centimeter.</p>',
             '<p>Bestäm rektangelns bredd när höjden är 3 cm respektive 6 cm.</p>'),
        ],
        'd': {'b': {'kg': 'Ange höjderna i stigande ordning.'}, 'c': {'kg': 'Ange bredderna i denna ordning i centimeter.'}},
    },
    '3.639': {
        'ers': [
            ('<p>Bestäm längden av sidan EF.</p>',
             '<p>Bestäm längden av sidan \\(EF\\).</p>'),
        ],
    },
    '3.29': {
        'ers': [
            (' i den större triangeln exakt.</p>',
             ' i den större triangeln.</p>'),
        ],
    },
    '3.35': {
        'ers': [
            ('Hur lång är motsvarande sida i den stora triangeln?',
             'Bestäm längden av motsvarande sida i den stora triangeln.'),
        ],
    },
    '3.48': {
        'ers': [
            ('Hur lång blir motsvarande sida på den stora skylten?',
             'Bestäm längden av motsvarande sida på den stora skylten.'),
        ],
    },
    '3.245': {
        'ers': [
            ('Hur lång är motsvarande sida i den stora?',
             'Bestäm längden av motsvarande sida i den stora triangeln.'),
        ],
    },
    '3.297': {
        'ers': [
            ('Hur lång är motsvarande sida \\(PQ\\)?',
             'Bestäm längden av motsvarande sida \\(PQ\\).'),
        ],
    },
    '3.311': {
        'ers': [
            ('Hur lång är motsvarande sida \\(DF\\)?',
             'Bestäm längden av motsvarande sida \\(DF\\).'),
        ],
    },
    '3.312': {
        'ers': [
            ('Hur stor är areaskalan?',
             'Bestäm areaskalan.'),
        ],
    },
    '3.354': {
        'ers': [
            ('Hur lång är motsvarande sida i den större?',
             'Bestäm längden av motsvarande sida i den större triangeln.'),
        ],
    },
    '3.403': {
        'ers': [
            ('Hur lång är personens skugga?',
             'Bestäm längden av personens skugga.'),
            ('Hur lång blir skuggan då?',
             'Bestäm skuggans längd då.'),
        ],
    },
    '3.468': {
        'ers': [
            ('<p>Vilken sida motsvarar vilken? Bestäm \\(x\\).</p>',
             '<p>Avgör vilka sidor som motsvarar varandra och bestäm \\(x\\).</p>'),
        ],
    },
    '3.504': {
        'ers': [
            ('hos ett A4-ark i millimeter, avrundat till heltal.</p>',
             'hos ett A4-ark i millimeter.</p>'),
        ],
        'kg': 'Svara i millimeter. Avrunda till heltal.',
    },
    '3.638': {
        'ers': [
            ('Hur hög blir förstoringen?',
             'Bestäm förstoringens höjd.'),
        ],
    },
    '3.640': {
        'ers': [
            ('Hur långt är rummet i verkligheten?',
             'Bestäm rummets längd i verkligheten.'),
        ],
    },
    '3.641': {
        'ers': [
            ('Hur lång är den stora rektangeln?',
             'Bestäm den stora rektangelns längd.'),
        ],
    },
    '3.642': {
        'ers': [
            ('Hur stor är det stora landets omkrets?',
             'Bestäm det stora landets omkrets.'),
        ],
    },
    '3.643': {
        'ers': [
            ('Hur hög är flaggstången?',
             'Bestäm flaggstångens höjd.'),
        ],
    },
    '3.644': {
        'ers': [
            ('Hur högt är trädet?',
             'Bestäm trädets höjd.'),
        ],
    },
    '3.645': {
        'ers': [
            ('<p>Är trianglarna likformiga?</p>',
             '<p>Avgör om trianglarna är likformiga. Motivera ditt svar.</p>'),
        ],
    },
    '3.646': {
        'ers': [
            ('Hur stor är den stora figurens area?',
             'Bestäm den stora figurens area.'),
        ],
    },
    '6.08': {
        'ers': [
            ('Hur högt är trädet?',
             'Bestäm trädets höjd.'),
        ],
    },
    '3.2009': {
        'ers': [
            ('Hur hög är flaggstången?',
             'Bestäm flaggstångens höjd.'),
        ],
    },
    '3.2011': {
        'ers': [
            ('Hur lång är sidan \\(x\\)?',
             'Bestäm sidan \\(x\\).'),
        ],
    },
    '3.2013': {
        'ers': [
            ('Hur högt är trädet?',
             'Bestäm trädets höjd.'),
        ],
    },
    '3.2015': {
        'ers': [
            ('Hur lång är den verkliga bilen?',
             'Bestäm den verkliga bilens längd.'),
        ],
    },
    '3.2016': {
        'ers': [
            ('Hur lång är motsvarande sida i den större triangeln?',
             'Bestäm längden av motsvarande sida i den större triangeln.'),
        ],
    },
})

# topptriangel_transversal
R.update({
    '3.323': {
        'ers': [
            ('<p>I en triangel gäller \\(DE\\parallel BC\\). Punkten D är mittpunkt på AB och \\(DE=5\\). Bestäm \\(BC\\).</p>',
             '<p>I en triangel gäller \\(DE\\parallel BC\\). Punkten \\(D\\) är mittpunkt på \\(AB\\) och \\(DE=5\\). Bestäm \\(BC\\).</p>'),
        ],
    },
    '3.393': {
        'ers': [
            ('<p>I triangeln ABC ligger D på AC och E på BC. DE är parallell med AB. CD = 4 cm, DA = 6 cm och AB = 15 cm.</p>',
             '<p>I triangeln \\(ABC\\) ligger \\(D\\) på \\(AC\\) och \\(E\\) på \\(BC\\). \\(DE\\) är parallell med \\(AB\\). \\(CD=4\\) cm, \\(DA=6\\) cm och \\(AB=15\\) cm.</p>'),
            ('<p>Beräkna DE.</p>',
             '<p>Beräkna \\(DE\\).</p>'),
        ],
    },
    '3.394': {
        'ers': [
            ('<p>I triangeln ABC är DE parallell med AB. D ligger på AC och E på BC. CD = 5 cm, DA = 3 cm och CE = 7,5 cm.</p>',
             '<p>I triangeln \\(ABC\\) är \\(DE\\) parallell med \\(AB\\). \\(D\\) ligger på \\(AC\\) och \\(E\\) på \\(BC\\). \\(CD=5\\) cm, \\(DA=3\\) cm och \\(CE=7{,}5\\) cm.</p>'),
            ('<p>Beräkna EB.</p>',
             '<p>Beräkna \\(EB\\).</p>'),
        ],
    },
    '3.395': {
        'ers': [
            ('<p>D och E ligger på sidorna AC respektive BC i triangeln ABC. DE är parallell med AB. CD = 9 cm, DA = 6 cm och EB = 8 cm.</p>',
             '<p>\\(D\\) och \\(E\\) ligger på sidorna \\(AC\\) respektive \\(BC\\) i triangeln \\(ABC\\). \\(DE\\) är parallell med \\(AB\\). \\(CD=9\\) cm, \\(DA=6\\) cm och \\(EB=8\\) cm.</p>'),
            ('<p>Beräkna CE.</p>',
             '<p>Beräkna \\(CE\\).</p>'),
        ],
    },
    '3.396': {
        'ers': [
            ('<p>Triangeln ABC är rätvinklig i A. AB = 15 cm, AC = 20 cm och BC = 25 cm. D ligger på AB och E på AC. AD = 6 cm och DE är parallell med BC.</p>',
             '<p>Triangeln \\(ABC\\) är rätvinklig i \\(A\\). \\(AB=15\\) cm, \\(AC=20\\) cm och \\(BC=25\\) cm. \\(D\\) ligger på \\(AB\\) och \\(E\\) på \\(AC\\). \\(AD=6\\) cm och \\(DE\\) är parallell med \\(BC\\).</p>'),
            ('<p>a) Beräkna DE.</p>',
             '<p>a) Beräkna \\(DE\\).</p>'),
            ('<p>b) Beräkna EC.</p>',
             '<p>b) Beräkna \\(EC\\).</p>'),
            ('<p>Beräkna DE.</p>',
             '<p>Beräkna \\(DE\\).</p>'),
            ('<p>Beräkna EC.</p>',
             '<p>Beräkna \\(EC\\).</p>'),
        ],
    },
    '3.397': {
        'ers': [
            ('<p>I triangeln ABC är AB parallell med DE. E ligger på AC och D på BC. AE = 2x cm, EC = x cm och AB = 9 cm, där x &gt; 0.</p>',
             '<p>I triangeln \\(ABC\\) är \\(AB\\) parallell med \\(DE\\). \\(E\\) ligger på \\(AC\\) och \\(D\\) på \\(BC\\). \\(AE=2x\\) cm, \\(EC=x\\) cm och \\(AB=9\\) cm, där \\(x&gt;0\\).</p>'),
            ('<p>Beräkna DE och förklara varför svaret inte beror på värdet på x.</p>',
             '<p>Beräkna \\(DE\\) och förklara varför svaret inte beror på värdet på \\(x\\).</p>'),
            ('<p>Beräkna DE i centimeter.</p>',
             '<p>Beräkna \\(DE\\) i centimeter.</p>'),
        ],
    },
    '3.405': {
        'ers': [
            ('<p>I triangeln ABC ligger punkterna i ordningen C–D–F–A på AC och C–E–G–B på BC. DE, FG och AB är parallella. CD = 4 cm, DF = 3 cm, FA = 5 cm och DE = 6 cm.</p>',
             '<p>I triangeln \\(ABC\\) ligger punkterna i ordningen \\(C\\), \\(D\\), \\(F\\), \\(A\\) på \\(AC\\) och \\(C\\), \\(E\\), \\(G\\), \\(B\\) på \\(BC\\). \\(DE\\), \\(FG\\) och \\(AB\\) är parallella. \\(CD=4\\) cm, \\(DF=3\\) cm, \\(FA=5\\) cm och \\(DE=6\\) cm.</p>'),
            ('<p>a) Beräkna FG.</p>',
             '<p>a) Beräkna \\(FG\\).</p>'),
            ('<p>b) Beräkna AB.</p>',
             '<p>b) Beräkna \\(AB\\).</p>'),
            ('<p>Beräkna FG.</p>',
             '<p>Beräkna \\(FG\\).</p>'),
            ('<p>Beräkna AB.</p>',
             '<p>Beräkna \\(AB\\).</p>'),
        ],
    },
    '3.407': {
        'ers': [
            ('<p>I triangeln ABC är DE parallell med AB. D ligger på AC och E på BC. CD = 3 cm, DA = 6 cm och AB = 12 cm. Felix skriver: ”DE/12 = 3/6, alltså är DE = 6 cm.”</p>',
             '<p>I triangeln \\(ABC\\) är \\(DE\\) parallell med \\(AB\\). \\(D\\) ligger på \\(AC\\) och \\(E\\) på \\(BC\\). \\(CD=3\\) cm, \\(DA=6\\) cm och \\(AB=12\\) cm. Felix skriver: ”\\(\\dfrac{DE}{12}=\\dfrac{3}{6}\\), alltså är \\(DE=6\\) cm.”</p>'),
            ('<p>b) Beräkna det korrekta värdet på DE.</p>',
             '<p>b) Beräkna det korrekta värdet på \\(DE\\).</p>'),
            ('<p>Beräkna det korrekta värdet på DE.</p>',
             '<p>Beräkna det korrekta värdet på \\(DE\\).</p>'),
        ],
    },
    '3.408': {
        'ers': [
            ('<p>I triangeln ABC är DE parallell med AB. D ligger på AC och E på BC. CD = 6 cm, DA = (x + 2) cm, CE = 3 cm och EB = (x − 1) cm. Alla sträckor har positiv längd.</p>',
             '<p>I triangeln \\(ABC\\) är \\(DE\\) parallell med \\(AB\\). \\(D\\) ligger på \\(AC\\) och \\(E\\) på \\(BC\\). \\(CD=6\\) cm, \\(DA=(x+2)\\) cm, \\(CE=3\\) cm och \\(EB=(x-1)\\) cm. Alla sträckor har positiv längd.</p>'),
            ('<p>b) Bestäm AC och BC.</p>',
             '<p>b) Bestäm \\(AC\\) och \\(BC\\).</p>'),
            ('<p>Bestäm AC och BC.</p>',
             '<p>Bestäm \\(AC\\) och \\(BC\\).</p>'),
            ('<p>a) Bestäm x.</p>',
             '<p>a) Bestäm \\(x\\).</p>'),
            ('<p>Bestäm x.</p>',
             '<p>Bestäm \\(x\\).</p>'),
        ],
    },
    '3.101': {
        'ers': [
            ('Är \\(DE\\) parallell med \\(BC\\)? Motivera.</p>',
             'Avgör om \\(DE\\) är parallell med \\(BC\\). Motivera ditt svar.</p>'),
        ],
    },
    '3.102': {
        'ers': [
            ('Hur lång är \\(BC\\) om \\(AD=4\\), \\(DB=6\\) och \\(DE=5\\)?</p>',
             'Det gäller att \\(AD=4\\), \\(DB=6\\) och \\(DE=5\\). Bestäm \\(BC\\).</p>'),
        ],
    },
    '3.131': {
        'ers': [
            ('Hur lång är \\(BC\\)?</p>',
             'Bestäm \\(BC\\).</p>'),
        ],
    },
    '3.185': {
        'ers': [
            ('Hur lång är \\(BC\\)?</p>',
             'Bestäm \\(BC\\).</p>'),
        ],
    },
    '3.259': {
        'ers': [
            ('<p>Om \\(AD=3\\), \\(AB=9\\) och \\(DE=4\\), bestäm \\(BC\\).</p>',
             '<p>Det gäller att \\(AD=3\\), \\(AB=9\\) och \\(DE=4\\). Bestäm \\(BC\\).</p>'),
        ],
    },
    '3.260': {
        'ers': [
            ('Var på \\(AC\\) ligger \\(E\\)? Bestäm \\(AE\\).</p>',
             'Bestäm \\(AE\\).</p>'),
        ],
    },
    '3.262': {
        'ers': [
            ('Hur lång är \\(DE\\)?</p>',
             'Bestäm \\(DE\\).</p>'),
        ],
    },
    '3.298': {
        'ers': [
            ('Det gäller \\(AD=3\\)',
             'Det gäller att \\(AD=3\\)'),
        ],
    },
    '3.313': {
        'ers': [
            ('Hur lång är \\(BC\\)?</p>',
             'Bestäm \\(BC\\).</p>'),
        ],
    },
    '3.338': {
        'ers': [
            ('Hur lång är hela sidan \\(AC\\)?</p>',
             'Bestäm hela sidan \\(AC\\).</p>'),
        ],
    },
    '3.482': {
        'ers': [
            ('<p>Hur långt från toppen sitter staget, mätt längs benet? Kalla sträckan \\(x\\).</p>',
             '<p>Bestäm avståndet \\(x\\) från toppen till staget, mätt längs benet.</p>'),
        ],
    },
    '3.488': {
        'ers': [
            ('<p>Hur lång är sträckan \\(CD\\)?</p>',
             '<p>Bestäm sträckan \\(CD\\).</p>'),
        ],
    },
    '3.498': {
        'ers': [
            ('<strong>a)</strong> Hur högt sitter lampan?</p>',
             '<strong>a)</strong> Bestäm lampans höjd över marken.</p>'),
            ('Hur lång blir skuggan nu?</p>',
             'Bestäm skuggans nya längd.</p>'),
        ],
    },
    '3.513': {
        'ers': [
            ('Hur långt är bandet \\(DE\\)?',
             'Bestäm längden av bandet \\(DE\\).'),
        ],
    },
    '3.600': {
        'ers': [
            ('<p>Hur lång är \\(DE\\)?</p>',
             '<p>Bestäm \\(DE\\).</p>'),
        ],
    },
    '3.601': {
        'ers': [
            ('<p>Hur lång är tvärslån?</p>',
             '<p>Bestäm tvärslåns längd.</p>'),
        ],
    },
    '3.603': {
        'ers': [
            ('<p>Vilket förhållande stämmer enligt topptriangelsatsen?</p>',
             '<p>Avgör vilket av förhållandena nedan som stämmer enligt topptriangelsatsen.</p>'),
        ],
        'extra': {'visaAlternativ': True},
    },
    '3.605': {
        'ers': [
            ('<p>Hur lång är stödlinan?</p>',
             '<p>Bestäm stödlinans längd.</p>'),
        ],
    },
    '3.607': {
        'ers': [
            ('<p>Hur stort är \\(x\\)?</p>',
             '<p>Bestäm \\(x\\).</p>'),
        ],
    },
    '3.608': {
        'ers': [
            ('<p>Vilken kvot är lika med \\(\\dfrac{AD}{DB}\\)?</p>',
             '<p>Teckna den kvot av sträckor på sidan \\(AC\\) som är lika med \\(\\dfrac{AD}{DB}\\).</p>'),
        ],
    },
    '3.609': {
        'ers': [
            ('<p>Hur lång är \\(EC\\)?</p>',
             '<p>Bestäm \\(EC\\).</p>'),
        ],
    },
    '3.610': {
        'ers': [
            ('<p>Hur lång är vägsträckan \\(EC\\)?</p>',
             '<p>Bestäm vägsträckan \\(EC\\).</p>'),
        ],
    },
    '3.2019': {
        'ers': [
            ('Hur lång är personens skugga?</p>',
             'Bestäm längden av personens skugga.</p>'),
        ],
    },
    '3.2020': {
        'ers': [
            ('Hur lång blir bjälken?</p>',
             'Bestäm bjälkens längd.</p>'),
        ],
    },
    '3.2022': {
        'ers': [
            ('Vilken likhet stämmer?</p>',
             'Avgör vilken likhet som stämmer.</p>'),
        ],
    },
    '3.2140': {
        'ers': [
            ('Hur lång är randen?</p>',
             'Bestäm randens längd.</p>'),
        ],
    },
    '3.2141': {
        'ers': [
            ('Hur lång är \\(DE\\)?</p>',
             'Bestäm \\(DE\\).</p>'),
        ],
    },
    '3.2143': {
        'ers': [
            ('Hur lång är \\(EC\\)?</p>',
             'Bestäm \\(EC\\).</p>'),
        ],
    },
    '3.2145': {
        'ers': [
            ('Vilken av proportionerna är <strong>fel</strong>?</p>',
             'Avgör vilken av proportionerna som är <strong>fel</strong>.</p>'),
        ],
    },
    '3.2146': {
        'ers': [
            ('Hur lång är \\(BC\\)?</p>',
             'Bestäm \\(BC\\).</p>'),
        ],
    },
    '3.2172': {
        'ers': [
            ('Vilket samband mellan \\(a\\) och \\(b\\) stämmer?</p>',
             'Avgör vilket samband mellan \\(a\\) och \\(b\\) som stämmer.</p>'),
        ],
    },
})

# kordasatsen_biskarningssatsen
R.update({
    '3.59': {
        'ers': [
            ('<p>Två kordor skär varandra i punkten P.</p>',
             '<p>Två kordor skär varandra i punkten \\(P\\).</p>'),
            ('<p>Bestäm x exakt och förklara varför bara en lösning kan användas i figuren.</p>',
             '<p>Bestäm \\(x\\) och förklara varför bara en lösning kan användas i figuren.</p>'),
        ],
        'kg': 'Svara exakt.',
    },
    '3.70': {
        'ers': [
            ('<p>Två kordor skär varandra i punkten P.</p>',
             '<p>Två kordor skär varandra i punkten \\(P\\).</p>'),
            ('<p>Bestäm x.</p>',
             '<p>Bestäm \\(x\\).</p>'),
        ],
    },
    '3.122': {
        'ers': [
            ('<p>Två kordor skär varandra i punkten P. Längderna är markerade i figuren.</p>',
             '<p>Två kordor skär varandra i punkten \\(P\\). Längderna är markerade i figuren.</p>'),
            ('<p>Bestäm x. Redovisa varför bara en av ekvationens lösningar är möjlig som längd.</p>',
             '<p>Bestäm \\(x\\). Redovisa varför bara en av ekvationens lösningar är möjlig som längd.</p>'),
        ],
    },
    '3.166': {
        'ers': [
            ('<p>Två kordor skär varandra i punkten P.</p>',
             '<p>Två kordor skär varandra i punkten \\(P\\).</p>'),
            ('<p>Bestäm x.</p>',
             '<p>Bestäm \\(x\\).</p>'),
        ],
    },
    '3.179': {
        'ers': [
            ('<p>Två kordor skär varandra i en punkt P inne i en cirkel. På den ena kordan är de två delarna \\(x\\) och \\(x+5\\). På den andra kordan är delarna 6 och 14.</p>',
             '<p>Två kordor skär varandra i en punkt \\(P\\) inne i en cirkel. På den ena kordan är de två delarna \\(x\\) och \\(x+5\\). På den andra kordan är delarna 6 och 14.</p>'),
        ],
    },
    '3.204': {
        'ers': [
            ('<p>Två kordor skär varandra i punkten P. Längderna är markerade i figuren.</p>',
             '<p>Två kordor skär varandra i punkten \\(P\\). Längderna är markerade i figuren.</p>'),
            ('<p>Bestäm x med en algebraisk metod och förklara vilken lösning som är rimlig.</p>',
             '<p>Bestäm \\(x\\) med en algebraisk metod och förklara vilken lösning som är rimlig.</p>'),
        ],
    },
    '3.447': {
        'ers': [
            ('<p>Kordorna AB och CD i en cirkel skär varandra i punkten P.</p>',
             '<p>Kordorna \\(AB\\) och \\(CD\\) i en cirkel skär varandra i punkten \\(P\\).</p>'),
            ('<p>Ledning: dra kordorna AC och DB och visa att trianglarna APC och DPB är likformiga.</p>',
             '<p>Ledning: dra kordorna \\(AC\\) och \\(DB\\) och visa att trianglarna \\(APC\\) och \\(DPB\\) är likformiga.</p>'),
        ],
    },
    '3.448': {
        'ers': [
            ('<p>Punkten P ligger utanför en cirkel. Från P dras två räta linjer (sekanter) som skär cirkeln. Den ena skär cirkeln i A och B, den andra i C och D, där A och C ligger närmast P.</p>',
             '<p>Punkten \\(P\\) ligger utanför en cirkel. Från \\(P\\) dras två räta linjer (sekanter) som skär cirkeln. Den ena skär cirkeln i \\(A\\) och \\(B\\), den andra i \\(C\\) och \\(D\\), där \\(A\\) och \\(C\\) ligger närmast \\(P\\).</p>'),
            ('<p>a) Visa att \\(PA\\cdot PB=PC\\cdot PD\\). Använd trianglarna PAD och PCB.<br>b) Antag att \\(PA=4\\) cm, \\(AB=5\\) cm och \\(PC=3\\) cm. Bestäm längden av kordan CD.</p>',
             '<p>a) Visa att \\(PA\\cdot PB=PC\\cdot PD\\). Använd trianglarna \\(PAD\\) och \\(PCB\\).<br>b) Antag att \\(PA=4\\) cm, \\(AB=5\\) cm och \\(PC=3\\) cm. Bestäm längden av kordan \\(CD\\).</p>'),
            ('<p>Visa att \\(PA\\cdot PB=PC\\cdot PD\\). Använd trianglarna PAD och PCB.</p>',
             '<p>Visa att \\(PA\\cdot PB=PC\\cdot PD\\). Använd trianglarna \\(PAD\\) och \\(PCB\\).</p>'),
            ('<p>Antag att \\(PA=4\\) cm, \\(AB=5\\) cm och \\(PC=3\\) cm. Bestäm längden av kordan CD.</p>',
             '<p>Antag att \\(PA=4\\) cm, \\(AB=5\\) cm och \\(PC=3\\) cm. Bestäm längden av kordan \\(CD\\).</p>'),
        ],
    },
    '3.449': {
        'ers': [
            ('<p>Vid en utgrävning hittas en bit av en rund tallrik. Arkeologen mäter kordan AB till 24 cm. Från kordans mittpunkt M är det 8 cm vinkelrätt ut till tallrikens kant.</p>',
             '<p>Vid en utgrävning hittas en bit av en rund tallrik. Arkeologen mäter kordan \\(AB\\) till 24 cm. Från kordans mittpunkt \\(M\\) är det 8 cm vinkelrätt ut till tallrikens kant.</p>'),
        ],
    },
    '3.450': {
        'ers': [
            ('<p>En cirkel har medelpunkten O och radien 10 cm. Punkten P ligger inne i cirkeln, 6 cm från O. Genom P dras en korda AB.</p>',
             '<p>En cirkel har medelpunkten \\(O\\) och radien 10 cm. Punkten \\(P\\) ligger inne i cirkeln, 6 cm från \\(O\\). Genom \\(P\\) dras en korda \\(AB\\).</p>'),
            ('<p>a) Bestäm produkten \\(PA\\cdot PB\\). Förklara varför den blir densamma för alla kordor genom P.<br>b) Hur lång är den kortaste kordan genom P?<br>c) En korda genom P har \\(PA=5\\) cm. Hur lång är kordan?</p>',
             '<p>a) Bestäm produkten \\(PA\\cdot PB\\). Förklara varför den blir densamma för alla kordor genom \\(P\\).<br>b) Bestäm längden av den kortaste kordan genom \\(P\\).<br>c) En korda genom \\(P\\) har \\(PA=5\\) cm. Bestäm kordans längd.</p>'),
            ('<p>Bestäm produkten \\(PA\\cdot PB\\). Förklara varför den blir densamma för alla kordor genom P.</p>',
             '<p>Bestäm produkten \\(PA\\cdot PB\\). Förklara varför den blir densamma för alla kordor genom \\(P\\).</p>'),
            ('<p>Det gäller att \\(PA\\cdot PB=64\\ \\text{cm}^2\\) för varje korda AB genom P.</p>',
             '<p>Det gäller att \\(PA\\cdot PB=64\\ \\text{cm}^2\\) för varje korda \\(AB\\) genom \\(P\\).</p>'),
            ('<p>Hur lång är den kortaste kordan genom P?</p>',
             '<p>Bestäm längden av den kortaste kordan genom \\(P\\).</p>'),
            ('<p>En korda genom P har \\(PA=5\\) cm. Hur lång är kordan?</p>',
             '<p>En korda genom \\(P\\) har \\(PA=5\\) cm. Bestäm kordans längd.</p>'),
        ],
    },
    '3.451': {
        'ers': [
            ('<p>Kordorna AB och CD skär varandra i punkten P. Kordan AB är 14 cm lång. På den andra kordan är \\(PC=3\\) cm och \\(PD=15\\) cm.</p>',
             '<p>Kordorna \\(AB\\) och \\(CD\\) skär varandra i punkten \\(P\\). Kordan \\(AB\\) är 14 cm lång. På den andra kordan är \\(PC=3\\) cm och \\(PD=15\\) cm.</p>'),
            ('<p>Bestäm längderna av de två delar som P delar kordan AB i.</p>',
             '<p>Bestäm längderna av de två delar som \\(P\\) delar kordan \\(AB\\) i.</p>'),
        ],
    },
    '3.452': {
        'ers': [
            ('<p>Två kordor AB och CD i en cirkel är vinkelräta mot varandra och skär varandra i P. Det gäller att \\(PA=2\\), \\(PB=6\\), \\(PC=3\\) och \\(PD=4\\) (längdenheter).</p>',
             '<p>Två kordor \\(AB\\) och \\(CD\\) i en cirkel är vinkelräta mot varandra och skär varandra i \\(P\\). Det gäller att \\(PA=2\\), \\(PB=6\\), \\(PC=3\\) och \\(PD=4\\) (längdenheter).</p>'),
        ],
    },
    '3.453': {
        'ers': [
            ('<p>En bro har formen av en cirkelbåge med radien 25 m. Avståndet mellan brofästena A och B är 40 m. Bågen är mindre än en halvcirkel.</p>',
             '<p>En bro har formen av en cirkelbåge med radien 25 m. Avståndet mellan brofästena \\(A\\) och \\(B\\) är 40 m. Bågen är mindre än en halvcirkel.</p>'),
        ],
    },
    '3.454': {
        'ers': [
            ('<p>Från punkten P utanför en cirkel dras en tangent som tangerar cirkeln i T. En linje från P genom medelpunkten O skär cirkeln i A och B. Det gäller att \\(PT=12\\) cm och \\(PA=8\\) cm.</p>',
             '<p>Från punkten \\(P\\) utanför en cirkel dras en tangent som tangerar cirkeln i \\(T\\). En linje från \\(P\\) genom medelpunkten \\(O\\) skär cirkeln i \\(A\\) och \\(B\\). Det gäller att \\(PT=12\\) cm och \\(PA=8\\) cm.</p>'),
        ],
    },
    '3.30': {
        'ers': [
            ('\\(a=4,5\\) cm och \\(b=8,0\\) cm',
             '\\(a=4{,}5\\) cm och \\(b=8{,}0\\) cm'),
        ],
    },
    '3.79': {
        'ers': [
            ('<p>Hur lång är den andra sömmens längre del \\(x\\)?</p>',
             '<p>Bestäm längden \\(x\\) av den andra sömmens längre del.</p>'),
        ],
    },
    '3.167': {
        'ers': [
            ('Är påståendet korrekt?</p>',
             'Avgör om påståendet är korrekt. Motivera ditt svar.</p>'),
        ],
    },
    '3.171': {
        'ers': [
            ('<p>Två kordor skär varandra i en cirkel. Vilken ekvation använder kordasatsen om delsträckorna på den ena kordan är 4 och \\(x\\), och på den andra 6 och 8?</p>',
             '<p>Två kordor skär varandra i en cirkel. Delsträckorna på den ena kordan är 4 och \\(x\\), och på den andra 6 och 8. Teckna den ekvation som kordasatsen ger.</p>'),
        ],
    },
    '3.315': {
        'ers': [
            ('<p>Hur lång är den längre delen \\(x\\)?</p>',
             '<p>Bestäm längden \\(x\\) av den längre delen.</p>'),
        ],
    },
    '3.340': {
        'ers': [
            ('<p>Vad har Sara gjort fel? Bestäm \\(x\\).</p>',
             '<p>Förklara vad Sara har gjort fel och bestäm \\(x\\).</p>'),
        ],
    },
    '3.360': {
        'ers': [
            ('Segmenten på den ena kordan är 2 och 6. På den andra är segmenten 3 och \\(x\\).',
             'Delarna på den ena kordan är 2 och 6. På den andra är delarna 3 och \\(x\\).'),
        ],
    },
    '3.510': {
        'ers': [
            ('<p>Hur lång är bron \\(AB\\)?</p>',
             '<p>Bestäm längden av bron \\(AB\\).</p>'),
        ],
    },
    '3.524': {
        'ers': [
            ('<p>Hur långt från \\(B\\) når stigen vägen?</p>',
             '<p>Bestäm avståndet \\(BD\\) längs vägen.</p>'),
        ],
    },
    '3.525': {
        'ers': [
            ('<p>Är \\(AD\\) bisektris till vinkeln \\(A\\)? Motivera ditt svar.</p>',
             '<p>Avgör om \\(AD\\) är bisektris till vinkeln \\(A\\). Motivera ditt svar.</p>'),
        ],
    },
    '3.613': {
        'ers': [
            ('<p>Hur stor är produkten \\(PC\\cdot PD\\)?</p>',
             '<p>Bestäm produkten \\(PC\\cdot PD\\).</p>'),
        ],
    },
    '3.614': {
        'ers': [
            ('<p>Vilken likhet gäller enligt kordasatsen?</p>',
             '<p>Teckna den likhet som gäller enligt kordasatsen.</p>'),
        ],
    },
    '3.617': {
        'ers': [
            ('<p>Hur lång är den okända delen \\(x\\)?</p>',
             '<p>Bestäm \\(x\\).</p>'),
        ],
    },
    '3.618': {
        'ers': [
            ('<p>Hur lång är delen \\(x\\)?</p>',
             '<p>Bestäm \\(x\\).</p>'),
        ],
    },
    '3.619': {
        'ers': [
            ('<p>När gäller kordasatsen \\(PA\\cdot PB=PC\\cdot PD\\)?</p>',
             '<p>Figuren visar kordasatsen \\(PA\\cdot PB=PC\\cdot PD\\).</p>'),
            ('<p>Vilket påstående stämmer?</p>',
             '<p>Beskriv när kordasatsen gäller.</p>'),
        ],
    },
    '3.621': {
        'ers': [
            ('<p>Hur lång är \\(BD\\)?</p>',
             '<p>Bestäm \\(BD\\).</p>'),
        ],
    },
    '3.622': {
        'ers': [
            ('<p>Hur lång är \\(AC\\)?</p>',
             '<p>Bestäm \\(AC\\).</p>'),
        ],
    },
    '3.2115': {
        'ers': [
            ('Staket träffar \\(BC\\) i \\(D\\). Hur lång är \\(BD\\)?</p>',
             'Staketet träffar \\(BC\\) i \\(D\\). Bestäm \\(BD\\).</p>'),
        ],
    },
    '3.2116': {
        'ers': [
            ('Vilken likhet ger bisektrissatsen?</p>',
             'Avgör vilken likhet som bisektrissatsen ger.</p>'),
        ],
    },
    '3.2118': {
        'ers': [
            ('Hur stor var bordsskivans radie?</p>',
             'Bestäm bordsskivans radie.</p>'),
        ],
    },
    '3.2119': {
        'ers': [
            ('Hur lång är kordan \\(AB\\)?</p>',
             'Bestäm längden av kordan \\(AB\\).</p>'),
        ],
    },
    '3.2121': {
        'ers': [
            ('Hur lång är kordan?</p>',
             'Bestäm kordans längd.</p>'),
        ],
    },
})

# sats_bevis
R.update({
    '3.51': {
        'ers': [
            ('<p>A: \\(x^2=a^2\\)</p>',
             '<p>\\(A\\): \\(x^2=a^2\\)</p>'),
            ('<p>B: \\(x=a\\)</p>',
             '<p>\\(B\\): \\(x=a\\)</p>'),
            ('<p>är ekvivalenta för reella \\(x\\).</p>',
             '<p>är ekvivalenta för reella \\(x\\). Motivera ditt svar.</p>'),
        ],
    },
    '3.104': {
        'ers': [
            ('<p>A: \\(x\\gt 4\\) och B: \\(x^2\\gt 16\\).</p>',
             '<p>\\(A\\): \\(x\\gt 4\\) och \\(B\\): \\(x^2\\gt 16\\).</p>'),
            ('<p>Vilken eller vilka av implikationerna \\(A\\Rightarrow B\\) och \\(B\\Rightarrow A\\) är sanna?</p>',
             '<p>Avgör vilken eller vilka av implikationerna \\(A\\Rightarrow B\\) och \\(B\\Rightarrow A\\) som är sanna.</p>'),
        ],
    },
    '3.106': {
        'ers': [
            ('<p>A: \\(x\\gt 5\\) och B: \\(x\\gt 2\\).</p>',
             '<p>\\(A\\): \\(x\\gt 5\\) och \\(B\\): \\(x\\gt 2\\).</p>'),
            ('<p>Hur hänger A och B ihop?</p>',
             '<p>Avgör hur \\(A\\) och \\(B\\) hänger ihop.</p>'),
        ],
    },
    '3.124': {
        'ers': [
            ('<p>A: \\(x^2-6x+c=0\\)</p>',
             '<p>\\(A\\): \\(x^2-6x+c=0\\)</p>'),
            ('<p>B: \\(x=3\\)</p>',
             '<p>\\(B\\): \\(x=3\\)</p>'),
        ],
    },
    '3.125': {
        'ers': [
            ('<p>Fyrhörningen ABCD är delad med diagonalen AC.</p>',
             '<p>Fyrhörningen \\(ABCD\\) är delad med diagonalen \\(AC\\).</p>'),
        ],
    },
    '3.229': {
        'ers': [
            ('<p>CD är vinkelbisektris i triangeln. Bestäm vinkeln \\(\\angle CDB\\).</p>',
             '<p>\\(CD\\) är vinkelbisektris i triangeln. Bestäm vinkeln \\(\\angle CDB\\).</p>'),
        ],
    },
    '3.250': {
        'ers': [
            ('<p>P: \\(x=-3\\) och Q: \\(x^2=9\\).</p>',
             '<p>\\(P\\): \\(x=-3\\) och \\(Q\\): \\(x^2=9\\).</p>'),
            ('Vem har rätt?</p>',
             'Avgör vem som har rätt.</p>'),
        ],
    },
    '3.428': {
        'ers': [
            ('<p>Så här kan man bevisa att vinkelsumman i en triangel är \\(180^\\circ\\). Genom C dras linjen \\(l\\) parallell med AB.</p>',
             '<p>Så här kan man bevisa att vinkelsumman i en triangel är \\(180^\\circ\\). Genom \\(C\\) dras linjen \\(l\\) parallell med \\(AB\\).</p>'),
        ],
    },
    '3.430': {
        'ers': [
            ('<p>Linjerna \\(l_1\\) och \\(l_2\\) är parallella. Punkten P ligger mellan linjerna.</p>',
             '<p>Linjerna \\(l_1\\) och \\(l_2\\) är parallella. Punkten \\(P\\) ligger mellan linjerna.</p>'),
        ],
    },
    '3.431': {
        'ers': [
            ('<p>Vinklarna \\(u\\) och \\(v\\) är sidovinklar: de har vinkelbenet OC gemensamt, och deras andra vinkelben bildar en rät linje. OD är bisektris till \\(u\\), och OE är bisektris till \\(v\\). En bisektris delar en vinkel i två lika stora delar.</p>',
             '<p>Vinklarna \\(u\\) och \\(v\\) är sidovinklar: de har vinkelbenet \\(OC\\) gemensamt, och deras andra vinkelben bildar en rät linje. \\(OD\\) är bisektris till \\(u\\), och \\(OE\\) är bisektris till \\(v\\). En bisektris delar en vinkel i två lika stora delar.</p>'),
        ],
    },
    '3.432': {
        'ers': [
            ('<p>I triangeln ABC är \\(\\angle A=(x+20)^\\circ\\) och \\(\\angle B=2x^\\circ\\). Sidan BC är förlängd förbi C, och yttervinkeln vid C är \\(110^\\circ\\).</p>',
             '<p>I triangeln \\(ABC\\) är \\(\\angle A=(x+20)^\\circ\\) och \\(\\angle B=2x^\\circ\\). Sidan \\(BC\\) är förlängd förbi \\(C\\), och yttervinkeln vid \\(C\\) är \\(110^\\circ\\).</p>'),
            ('<p>a) Bestäm \\(x\\).<br>b) Bestäm triangelns vinkel vid C.</p>',
             '<p>a) Bestäm \\(x\\).<br>b) Bestäm triangelns vinkel vid \\(C\\).</p>'),
            ('<p>Bestäm triangelns vinkel vid C.</p>',
             '<p>Bestäm triangelns vinkel vid \\(C\\).</p>'),
        ],
    },
    '3.434': {
        'ers': [
            ('<p>Femhörningen ABCDE är konvex. Från hörnet A dras alla diagonaler som går att dra.</p>',
             '<p>Femhörningen \\(ABCDE\\) är konvex. Från hörnet \\(A\\) dras alla diagonaler som går att dra.</p>'),
        ],
    },
    '3.435': {
        'ers': [
            ('<p>ABCD är en parallellogram, alltså är \\(AB\\parallel DC\\) och \\(AD\\parallel BC\\).</p>',
             '<p>\\(ABCD\\) är en parallellogram, det vill säga \\(AB\\parallel DC\\) och \\(AD\\parallel BC\\).</p>'),
            ('<p>Visa att motstående vinklar är lika stora, alltså att \\(\\angle A=\\angle C\\). Motivera varje steg.</p>',
             '<p>Visa att motstående vinklar är lika stora, det vill säga att \\(\\angle A=\\angle C\\). Motivera varje steg.</p>'),
        ],
    },
    '3.11': {
        'ers': [
            ('<p>Är det omvända påståendet sant? Förklara.</p>',
             '<p>Avgör om det omvända påståendet är sant. Motivera ditt svar.</p>'),
        ],
    },
    '3.21': {
        'ers': [
            ('<p>Är påståendet sant?</p><p>”Om en fyrhörning är en kvadrat, så är den en rektangel.”</p>',
             '<p>Påståendet är: ”Om en fyrhörning är en kvadrat, så är den en rektangel.”</p><p>Avgör om påståendet är sant. Motivera ditt svar.</p>'),
        ],
    },
    '3.40': {
        'ers': [
            ('<p>Vilket samband gäller mellan påståendena',
             '<p>Avgör vilket samband som gäller mellan påståendena'),
        ],
    },
    '3.71': {
        'ers': [
            ('<p>Är det omvända påståendet också alltid sant?</p>',
             '<p>Avgör om det omvända påståendet också alltid är sant. Motivera ditt svar.</p>'),
        ],
    },
    '3.72': {
        'ers': [
            ('Vad kan han säkert säga?</p>',
             'Avgör vad han säkert kan säga.</p>'),
        ],
    },
    '3.83': {
        'ers': [
            ('<p>Vilken symbol gör påståendet korrekt?</p>',
             '<p>Avgör vilken av symbolerna \\(\\Rightarrow\\), \\(\\Leftarrow\\) och \\(\\Leftrightarrow\\) som gör påståendet korrekt.</p>'),
        ],
    },
    '3.105': {
        'ers': [
            ('är ekvivalenta för reella \\(x\\). Motivera.</p>',
             'är ekvivalenta för reella \\(x\\). Motivera ditt svar.</p>'),
        ],
    },
    '3.107': {
        'ers': [
            ('<p>Är påståendet sant?</p><p>”Om ett heltal är delbart med 6, så är det delbart med 3.”</p>',
             '<p>Påståendet är: ”Om ett heltal är delbart med 6, så är det delbart med 3.”</p><p>Avgör om påståendet är sant. Motivera ditt svar.</p>'),
        ],
    },
    '3.117': {
        'ers': [
            ('<p>Vilket alternativ beskriver bäst ett matematiskt bevis?</p>',
             '<p>Avgör vilket alternativ som bäst beskriver ett matematiskt bevis.</p>'),
            ('<p>A) Man mäter noggrant i en figur.<br>B) Man kontrollerar många exempel.<br>C) Man utgår från givna fakta och kända satser och visar steg för steg varför slutsatsen följer.<br>D) Man väljer det svar som verkar rimligast.</p>',
             ''),
        ],
    },
    '3.118': {
        'ers': [
            ('<p>Motivera.</p>',
             '<p>Motivera ditt svar.</p>'),
        ],
    },
    '3.136': {
        'ers': [
            ('<p>Är Adams slutsats korrekt? Motivera.</p>',
             '<p>Avgör om Adams slutsats är korrekt. Motivera ditt svar.</p>'),
        ],
    },
    '3.137': {
        'ers': [
            ('<p>Varför räcker inte det som bevis?</p>',
             '<p>Förklara varför det inte räcker som bevis.</p>'),
        ],
    },
    '3.196': {
        'ers': [
            ('<p>Vad är satsens <em>antagande</em>?</p>',
             '<p>Ange satsens <em>antagande</em>.</p>'),
        ],
    },
    '3.207': {
        'ers': [
            ('<p>Är följande påstående en ekvivalens?</p>',
             '<p>Avgör om följande påstående är en ekvivalens. Motivera ditt svar.</p>'),
        ],
    },
    '3.231': {
        'ers': [
            ('<p>Du ska bestämma alla vinklar i en triangel. Vilken information är i sig tillräcklig?</p>',
             '<p>Du ska bestämma alla vinklar i en triangel. Avgör vilken av uppgifterna nedan som räcker för det.</p>'),
        ],
        'extra': {'visaAlternativ': True},
    },
    '3.236': {
        'ers': [
            ('Vilket samband använder du för att bestämma den tredje vinkeln?</p>',
             'Ange det samband som du använder för att bestämma den tredje vinkeln.</p>'),
        ],
    },
    '3.237': {
        'ers': [
            ('<p>Vilka heltalsvärden kan \\(x\\) ha? Motivera.</p>',
             '<p>Bestäm vilka heltalsvärden \\(x\\) kan ha. Motivera ditt svar.</p>'),
        ],
    },
    '3.248': {
        'ers': [
            ('<p>Är påståendet sant eller falskt?</p><p>”Om två vinklar är vertikalvinklar, så är de lika stora.”</p>',
             '<p>Påståendet är: ”Om två vinklar är vertikalvinklar, så är de lika stora.”</p><p>Avgör om påståendet är sant eller falskt. Motivera ditt svar.</p>'),
        ],
    },
    '3.249': {
        'ers': [
            ('Är det omvända påståendet sant?</p>',
             'Avgör om det omvända påståendet är sant. Motivera ditt svar.</p>'),
        ],
    },
    '3.251': {
        'ers': [
            ('<p>Vilken symbol passar?</p>',
             '<p>Avgör vilken av symbolerna \\(\\Rightarrow\\), \\(\\Leftarrow\\) och \\(\\Leftrightarrow\\) som passar på den tomma platsen.</p>'),
            ('<p>Välj \\(\\Rightarrow\\), \\(\\Leftarrow\\) eller \\(\\Leftrightarrow\\).</p>',
             ''),
        ],
    },
    '3.252': {
        'ers': [
            ('Vilken del är <em>antagandet</em>?</p>',
             'Ange påståendets <em>antagande</em>.</p>'),
        ],
    },
    '3.277': {
        'ers': [
            ('<p>Vilken symbol betyder <em>medför</em>?</p>',
             '<p>Ange den symbol som betyder <em>medför</em>.</p>'),
        ],
    },
    '3.278': {
        'ers': [
            ('<p>Vilken symbol betyder <em>om och endast om</em>?</p>',
             '<p>Ange den symbol som betyder <em>om och endast om</em>.</p>'),
        ],
    },
    '3.279': {
        'ers': [
            ('<p>Vilket samband är sant för alla heltal \\(n\\)?</p>',
             '<p>Avgör vilket av sambanden nedan som är sant för alla heltal \\(n\\).</p>'),
        ],
        'extra': {'visaAlternativ': True},
    },
    '3.280': {
        'ers': [
            ('<p>För reella tal gäller \\(x=5\\). Vilket påstående följer säkert?</p>',
             '<p>För ett reellt tal gäller att \\(x=5\\). Avgör vilket av påståendena nedan som säkert följer.</p>'),
        ],
        'extra': {'visaAlternativ': True},
    },
    '3.281': {
        'ers': [
            ('<p>Är påståendena \\(x^2=4x\\) och \\(x=4\\) ekvivalenta för reella \\(x\\)?</p>',
             '<p>Avgör om påståendena \\(x^2=4x\\) och \\(x=4\\) är ekvivalenta för reella \\(x\\). Motivera ditt svar.</p>'),
        ],
    },
    '3.300': {
        'ers': [
            ('<p>Är påståendet sant?</p><p>”Om ett heltal slutar på siffran 0, så är det delbart med 5.”</p>',
             '<p>Påståendet är: ”Om ett heltal slutar på siffran 0, så är det delbart med 5.”</p><p>Avgör om påståendet är sant. Motivera ditt svar.</p>'),
        ],
    },
    '3.304': {
        'ers': [
            ('<p>Vad räcker för att visa att ett generellt påstående av typen ”alla ...” är falskt?</p>',
             '<p>Beskriv vad som räcker för att visa att ett generellt påstående av typen ”alla …” är falskt.</p>'),
        ],
    },
    '3.305': {
        'ers': [
            ('<p>Är påståendet sant?</p><p>”Om \\(x=2\\), så är \\(x^2=4\\).”</p>',
             '<p>Påståendet är: ”Om \\(x=2\\), så är \\(x^2=4\\).”</p><p>Avgör om påståendet är sant. Motivera ditt svar.</p>'),
        ],
    },
    '3.324': {
        'ers': [
            ('<p>Är implikationen sann för reella \\(x\\)?</p>',
             '<p>Avgör om implikationen nedan är sann för reella \\(x\\). Motivera ditt svar.</p>'),
        ],
    },
    '3.328': {
        'ers': [
            ('<p>Vilket av följande skulle räcka för att motbevisa påståendet',
             '<p>Avgör vilket av följande som skulle räcka för att motbevisa påståendet'),
            ('fyra lika stora sidor”?</p>',
             'fyra lika stora sidor”.</p>'),
        ],
    },
    '3.329': {
        'ers': [
            ('Har hon rätt?</p>',
             'Avgör om hon har rätt. Motivera ditt svar.</p>'),
        ],
    },
    '3.348': {
        'ers': [
            ('Vilket är det minsta positiva heltal \\(n\\) som är ett motexempel till hennes påstående?</p>',
             'Bestäm det minsta positiva heltal \\(n\\) som är ett motexempel till hennes påstående.</p>'),
        ],
    },
    '3.356': {
        'ers': [
            ('<p>Är följande implikation sann för reella \\(x\\)?</p>',
             '<p>Avgör om följande implikation är sann för reella \\(x\\). Motivera ditt svar.</p>'),
        ],
    },
    '3.426': {
        'ers': [
            ('<p>Vilket alternativ anger satsens omvändning och avgör rätt om omvändningen är sann?</p>',
             '<p>Avgör vilket alternativ som anger satsens omvändning och samtidigt bedömer rätt om omvändningen är sann.</p>'),
        ],
    },
    '3.427': {
        'ers': [
            ('a) Vilken höjd måste triangel 2 ha för att få samma area som triangel 1?',
             'a) Bestäm den höjd som triangel 2 måste ha för att få samma area som triangel 1.'),
            ('<p>Vilken höjd måste triangel 2 ha för att få samma area som triangel 1?</p>',
             '<p>Bestäm den höjd som triangel 2 måste ha för att få samma area som triangel 1.</p>'),
        ],
    },
    '3.433': {
        'ers': [
            ('för varje konvex n-hörning.',
             'för varje konvex \\(n\\)-hörning.'),
            ('vinkelsumman i en n-hörning är',
             'vinkelsumman i en \\(n\\)-hörning är'),
        ],
    },
    '3.436': {
        'ers': [
            ('<p>Vilket alternativ ger rätt motivering till att',
             '<p>Avgör vilket alternativ som ger rätt motivering till att'),
            ('\\(\\angle 1=\\angle 2\\)?</p>',
             '\\(\\angle 1=\\angle 2\\).</p>'),
        ],
    },
    '3.437': {
        'ers': [
            ('<p>Vilket alternativ är ett motexempel som visar att påståendet är falskt?</p>',
             '<p>Avgör vilket alternativ som är ett motexempel som visar att påståendet är falskt.</p>'),
        ],
    },
    '3.506': {
        'ers': [
            ('a) Är påstående I sant eller falskt?<br>b) Är påstående II sant eller falskt? Ge ett motexempel om påståendet är falskt.<br>c) Formulera omvändningen till påstående I. Är omvändningen sann? Motivera ditt svar.',
             'a) Avgör om påstående I är sant eller falskt.<br>b) Avgör om påstående II är sant eller falskt. Ge ett motexempel om påståendet är falskt.<br>c) Formulera omvändningen till påstående I och avgör om den är sann. Motivera ditt svar.'),
            ('<p>Är påstående I sant eller falskt?</p>',
             '<p>Avgör om påstående I är sant eller falskt.</p>'),
            ('<p>Är påstående II sant eller falskt? Ge ett motexempel om påståendet är falskt.</p>',
             '<p>Avgör om påstående II är sant eller falskt. Ge ett motexempel om påståendet är falskt.</p>'),
            ('<p>Formulera omvändningen till påstående I. Är omvändningen sann? Motivera ditt svar.</p>',
             '<p>Formulera omvändningen till påstående I och avgör om den är sann. Motivera ditt svar.</p>'),
        ],
    },
    '3.2122': {
        'ers': [
            ('Vilket tal är ett motexempel som visar att påståendet är falskt?</p>',
             'Avgör vilket av talen som är ett motexempel som visar att påståendet är falskt.</p>'),
        ],
    },
    '3.2123': {
        'ers': [
            ('Vilket är det omvända påståendet?</p>',
             'Avgör vilket som är det omvända påståendet.</p>'),
        ],
    },
    '3.2124': {
        'ers': [
            ('Vilken fyrhörning är ett motexempel till det omvända påståendet?</p>',
             'Avgör vilken fyrhörning som är ett motexempel till det omvända påståendet.</p>'),
        ],
    },
    '3.2125': {
        'ers': [
            ('Vilket steg avslutar beviset?</p>',
             'Avgör vilket steg som avslutar beviset.</p>'),
        ],
    },
    '3.2126': {
        'ers': [
            ('Vilket alternativ är ett bevis för påståendet?</p>',
             'Avgör vilket alternativ som är ett bevis för påståendet.</p>'),
        ],
    },
    '3.2127': {
        'ers': [
            ('<p>Villkoret är att en fyrhörning har fyra räta vinklar. Vad gäller om villkoret när frågan är om fyrhörningen är en kvadrat?</p>',
             '<p>Villkoret är att en fyrhörning har fyra räta vinklar. Avgör om villkoret är nödvändigt eller tillräckligt för att fyrhörningen ska vara en kvadrat.</p>'),
        ],
    },
    '3.2128': {
        'ers': [
            ('Hur stor är vinkelsumman i en sexhörning?</p>',
             'Bestäm vinkelsumman i en sexhörning.</p>'),
        ],
    },
    '3.2129': {
        'ers': [
            ('Vilket av alternativen ger ett korrekt bevis?</p>',
             'Avgör vilket av alternativen som ger ett korrekt bevis.</p>'),
        ],
    },
    '3.2130': {
        'ers': [
            ('<p>I vilket steg blir det fel?</p>',
             '<p>Avgör i vilket steg det blir fel.</p>'),
        ],
    },
    '3.2166': {
        'ers': [
            ('<p>Hur ska beviset bedömas?</p>',
             '<p>Avgör hur beviset ska bedömas.</p>'),
        ],
    },
    '3.2167': {
        'ers': [
            ('<p>Vilken pil ska stå mellan de två påståendena, där det vänstra står först?</p>',
             '<p>Avgör vilken pil som ska stå mellan de två påståendena, där det vänstra står först.</p>'),
        ],
    },
    '3.2168': {
        'ers': [
            ('Vem har rätt?</p>',
             'Avgör vem som har rätt.</p>'),
        ],
    },
})

# koordinatgeometri_problemlosning
R.update({
    '3.53': {
        'ers': [
            ('<p>Punkten \\(A=(2,-1)\\) är ena ändpunkten på en sträcka AB som är 10 längdenheter lång. Mittpunkten på AB ligger på linjen \\(y=x\\). Punkten B ligger ovanför A.</p>',
             '<p>Punkten \\(A=(2,-1)\\) är ena ändpunkten på en sträcka \\(AB\\) som är 10 längdenheter lång. Mittpunkten på \\(AB\\) ligger på linjen \\(y=x\\). Punkten \\(B\\) ligger ovanför \\(A\\).</p>'),
            ('<p>Bestäm koordinaterna för B.</p>',
             '<p>Bestäm koordinaterna för \\(B\\).</p>'),
        ],
    },
    '3.269': {
        'ers': [
            ('<p>Punkterna \\(A=(2,3)\\) och \\(B=(8,3)\\) är två hörn i en rektangel. Hur lång är sidan AB?</p>',
             '<p>Punkterna \\(A=(2,3)\\) och \\(B=(8,3)\\) är två hörn i en rektangel. Bestäm längden av sidan \\(AB\\).</p>'),
        ],
    },
    '3.289': {
        'ers': [
            ('<p>Sträckan AB har ändpunkterna \\(A=(-3,4)\\) och \\(B=(5,4)\\). Bestäm mittpunkten.</p>',
             '<p>Sträckan \\(AB\\) har ändpunkterna \\(A=(-3,4)\\) och \\(B=(5,4)\\). Bestäm mittpunkten.</p>'),
        ],
    },
    '3.290': {
        'ers': [
            ('<p>Punkterna \\(A=(0,0)\\), \\(B=(6,0)\\) och \\(C=(3,4)\\) bildar en triangel. Bestäm triangelns höjd mot basen AB.</p>',
             '<p>Punkterna \\(A=(0,0)\\), \\(B=(6,0)\\) och \\(C=(3,4)\\) bildar en triangel. Bestäm triangelns höjd mot basen \\(AB\\).</p>'),
        ],
    },
    '3.2109': {
        'ers': [
            ('<p>Koordinaterna är angivna i km. Linnea bor i \\((1,\\ 2)\\). Butik A ligger i \\((7,\\ 5)\\) och butik B i \\((-3,\\ 8)\\). Hur mycket närmare fågelvägen ligger den närmaste butiken?</p>',
             '<p>Koordinaterna är angivna i km. Linnea bor i \\((1,\\ 2)\\). Butik \\(A\\) ligger i \\((7,\\ 5)\\) och butik \\(B\\) i \\((-3,\\ 8)\\). Hur mycket närmare fågelvägen ligger den närmaste butiken?</p>'),
        ],
    },
    '3.88': {
        'ers': [
            ('<p>Tre hörn i en parallellogram är A=(1,2), B=(7,2) och C=(9,6). Punkterna ligger i ordningen A-B-C-D.</p>',
             '<p>Tre hörn i en parallellogram är \\(A=(1,2)\\), \\(B=(7,2)\\) och \\(C=(9,6)\\). Hörnen kommer i ordningen \\(A\\), \\(B\\), \\(C\\), \\(D\\).</p>'),
            ('<p>Bestäm koordinaterna för D.</p>',
             '<p>Bestäm koordinaterna för \\(D\\).</p>'),
        ],
    },
    '3.126': {
        'ers': [
            ('<p>En punkt P ligger på linjen \\(y=x+1\\). Punkten ska ligga lika långt från A=(1,7) som från B=(7,3). Bestäm koordinaterna för P.</p>',
             '<p>En punkt \\(P\\) ligger på linjen \\(y=x+1\\). Punkten ska ligga lika långt från \\(A=(1,7)\\) som från \\(B=(7,3)\\). Bestäm koordinaterna för \\(P\\).</p>'),
        ],
    },
    '3.319': {
        'ers': [
            ('<p>Hur stor är poolens yta?</p>',
             '<p>Bestäm poolens area.</p>'),
        ],
    },
    '3.344': {
        'ers': [
            ('Är triangeln likbent?</p>',
             'Avgör om triangeln är likbent. Motivera ditt svar.</p>'),
        ],
    },
    '3.413': {
        'ers': [
            ('<p>På en karta finns två sändare i punkterna A = (0,0) och B = (8,0). Koordinaterna mäts i meter. En mottagare finns i en punkt P som ligger exakt 5 m från båda sändarna.</p>',
             '<p>På en karta finns två sändare i punkterna \\(A=(0,0)\\) och \\(B=(8,0)\\). Koordinaterna mäts i meter. En mottagare finns i en punkt \\(P\\) som ligger exakt 5 m från båda sändarna.</p>'),
            ('<p><strong>a)</strong> Vilka koordinater kan P ha? Ange alla möjliga punkter. Skriv först punkten med negativ y-koordinat och sedan punkten med positiv y-koordinat.</p>',
             '<p><strong>a)</strong> Bestäm alla möjliga koordinater för \\(P\\).</p>'),
            ('<p><strong>b)</strong> En tredje sändare finns i C = (4,8). Avståndet från P till C är 11 m. Vilken punkt är då rätt? Förklara varför det nu bara finns ett möjligt svar.</p>',
             '<p><strong>b)</strong> En tredje sändare finns i \\(C=(4,8)\\). Avståndet från \\(P\\) till \\(C\\) är 11 m. Bestäm vilken punkt som då är rätt och förklara varför det nu bara finns ett möjligt svar.</p>'),
            ('<p>Bestäm alla möjliga koordinater för P. Ange punkten med negativ y-koordinat först och punkten med positiv y-koordinat sedan.</p>',
             '<p>Bestäm alla möjliga koordinater för \\(P\\).</p>'),
            ('<p>Bestäm mottagarens koordinater när även avståndet till C = (4,8) är 11 m.</p>',
             '<p>Bestäm mottagarens koordinater när även avståndet till \\(C=(4,8)\\) är 11 m.</p>'),
        ],
        'd': {'a': {'kg': 'Ange punkten med negativ y-koordinat först och punkten med positiv y-koordinat sedan.'}},
    },
    '3.515': {
        'ers': [
            ('Hur lång blir promenaden om hon hämtar vattnet i punkten \\(P=(4,0)\\)?',
             'Bestäm promenadens längd om hon hämtar vattnet i punkten \\(P=(4,0)\\).'),
            ('ger den kortaste promenaden, och hur lång den promenaden blir i meter.',
             'ger den kortaste promenaden och promenadens längd i meter.'),
        ],
    },
    '3.662': {
        'ers': [
            ('<p>Hur stor är rektangelns area?</p>',
             '<p>Bestäm rektangelns area.</p>'),
        ],
    },
    '3.663': {
        'ers': [
            ('på y-axeln och \\(C=(7,0)\\) på x-axeln.',
             'på \\(y\\)-axeln och \\(C=(7,0)\\) på \\(x\\)-axeln.'),
        ],
    },
    '3.666': {
        'ers': [
            ('<p>Triangeln har basen längs x-axeln',
             '<p>Triangeln har basen längs \\(x\\)-axeln'),
            ('<p>Hur stor är triangelns höjd mot basen?</p>',
             '<p>Bestäm triangelns höjd mot basen.</p>'),
        ],
    },
    '3.667': {
        'ers': [
            ('<p>Vilken av punkterna ligger på y-axeln?</p>',
             '<p>Ange vilken av punkterna i figuren som ligger på \\(y\\)-axeln.</p>'),
        ],
    },
    '3.668': {
        'ers': [
            ('<p>Hur långt är det från \\(P\\) till x-axeln?</p>',
             '<p>Bestäm avståndet från \\(P\\) till \\(x\\)-axeln.</p>'),
        ],
    },
    '3.669': {
        'ers': [
            ('<p>I vilken kvadrant ligger punkten?</p>',
             '<p>Ange vilken kvadrant punkten ligger i.</p>'),
        ],
    },
    '3.670': {
        'ers': [
            ('<p>Hur lång är sträckan \\(AB\\)?</p>',
             '<p>Bestäm längden av sträckan \\(AB\\).</p>'),
        ],
    },
    '3.672': {
        'ers': [
            ('<p>Hur stor är parallellogrammets area?</p>',
             '<p>Bestäm parallellogrammets area.</p>'),
        ],
    },
    '3.673': {
        'ers': [
            ('<p>Är triangeln rätvinklig?</p>',
             '<p>Avgör om triangeln är rätvinklig. Motivera ditt svar.</p>'),
        ],
    },
    '3.2043': {
        'ers': [
            ('Bestäm triangelns area exakt.</p>',
             'Bestäm triangelns area.</p>'),
        ],
    },
    '3.2107': {
        'ers': [
            ('Hur långt är det fågelvägen mellan dem?</p>',
             'Bestäm avståndet fågelvägen mellan dem.</p>'),
        ],
    },
    '3.2110': {
        'ers': [
            ('Ligger punkten \\((5,\\ 3)\\) på cirkeln?</p>',
             'Avgör om punkten \\((5,\\ 3)\\) ligger på cirkeln. Motivera ditt svar.</p>'),
        ],
    },
    '3.2111': {
        'ers': [
            ('Hur lång är promenaden?</p>',
             'Bestäm promenadens längd.</p>'),
        ],
    },
    '3.2114': {
        'ers': [
            ('Är vinkeln vid \\(B\\) rät?</p>',
             'Avgör om vinkeln vid \\(B\\) är rät. Motivera ditt svar.</p>'),
        ],
    },
})

# bevis_likformighet
R.update({
    '3.22': {
        'ers': [
            ('<p>I triangeln ABC ligger D på AB och E på AC. Det gäller att DE är parallell med BC. Sätt \\(k=AD/AB\\). Visa att arean av fyrhörningen DBCE är \\((1-k^2)\\) gånger arean av triangeln ABC.</p>',
             '<p>I triangeln \\(ABC\\) ligger \\(D\\) på \\(AB\\) och \\(E\\) på \\(AC\\). Det gäller att \\(DE\\) är parallell med \\(BC\\). Sätt \\(k=AD/AB\\). Visa att arean av fyrhörningen \\(DBCE\\) är \\((1-k^2)\\) gånger arean av triangeln \\(ABC\\).</p>'),
        ],
    },
    '3.52': {
        'ers': [
            ('<p>De markerade vinklarna vid A och D är lika stora. I triangeln ABC är AB = 6 och AC = 10. I triangeln DEF är DE = 9 och DF = 15.</p>',
             '<p>De markerade vinklarna vid \\(A\\) och \\(D\\) är lika stora. I triangeln \\(ABC\\) är \\(AB=6\\) och \\(AC=10\\). I triangeln \\(DEF\\) är \\(DE=9\\) och \\(DF=15\\).</p>'),
            ('<p>Visa att trianglarna är likformiga. Förklara också varför du inte behöver veta hur långa sidorna BC och EF är.</p>',
             '<p>Visa att trianglarna är likformiga. Förklara också varför du inte behöver veta hur långa sidorna \\(BC\\) och \\(EF\\) är.</p>'),
        ],
    },
    '3.148': {
        'ers': [
            ('<p>I triangeln \\(ABC\\) ligger D på AB och E på AC. Det är känt att \\(AD/AB=AE/AC=0,6\\). Visa att \\(DE\\parallel BC\\).</p>',
             '<p>I triangeln \\(ABC\\) ligger \\(D\\) på \\(AB\\) och \\(E\\) på \\(AC\\). Det är känt att \\(AD/AB=AE/AC=0{,}6\\). Visa att \\(DE\\parallel BC\\).</p>'),
        ],
    },
    '3.151': {
        'ers': [
            ('<p>Triangel ABC har sidorna 6, 8 och 10. Triangel DEF har sidorna 9, 12 och 15.</p>',
             '<p>Triangel \\(ABC\\) har sidorna 6, 8 och 10. Triangel \\(DEF\\) har sidorna 9, 12 och 15.</p>'),
            ('<p>Bestäm längdskalan från ABC till DEF.</p>',
             '<p>Bestäm längdskalan från \\(ABC\\) till \\(DEF\\).</p>'),
            ('<p>Är trianglarna likformiga?</p>',
             '<p>Avgör om trianglarna är likformiga.</p>'),
        ],
    },
    '3.152': {
        'ers': [
            ('<p>I triangeln \\(ABC\\) ligger D på AB och E på AC. Det gäller att \\(DE\\parallel BC\\).</p>',
             '<p>I triangeln \\(ABC\\) ligger \\(D\\) på \\(AB\\) och \\(E\\) på \\(AC\\). Det gäller att \\(DE\\parallel BC\\).</p>'),
        ],
    },
    '3.254': {
        'ers': [
            ('<p>I triangeln ABC ligger D på AB och E på AC. Det gäller att DE är parallell med BC. Vilken vinkel i den stora triangeln är lika stor som den markerade vinkeln \\(\\angle ADE\\)?</p>',
             '<p>I triangeln \\(ABC\\) ligger \\(D\\) på \\(AB\\) och \\(E\\) på \\(AC\\). Det gäller att \\(DE\\) är parallell med \\(BC\\). Ange den vinkel i den stora triangeln som är lika stor som den markerade vinkeln \\(\\angle ADE\\).</p>'),
        ],
    },
    '3.255': {
        'ers': [
            ('<p>I triangeln ABC ligger D på AB och E på AC, och \\(DE\\parallel BC\\). Vilket påstående är korrekt?</p>',
             '<p>I triangeln \\(ABC\\) ligger \\(D\\) på \\(AB\\) och \\(E\\) på \\(AC\\), och \\(DE\\parallel BC\\). Avgör vilket av påståendena nedan som är korrekt.</p>'),
        ],
        'extra': {'visaAlternativ': True},
    },
    '3.256': {
        'ers': [
            ('<p>Trianglarna ABC och DEF är likformiga. Sidorna AB och DE motsvarar varandra, liksom AC och DF. Vilken proportion är korrekt?</p>',
             '<p>Trianglarna \\(ABC\\) och \\(DEF\\) är likformiga. Sidorna \\(AB\\) och \\(DE\\) motsvarar varandra, liksom \\(AC\\) och \\(DF\\). Teckna en proportion mellan de fyra sidorna.</p>'),
        ],
    },
    '3.284': {
        'ers': [
            ('<p>Trianglarna ABC och DEF är likformiga med \\(A\\leftrightarrow D\\), \\(B\\leftrightarrow E\\) och \\(C\\leftrightarrow F\\). Vilken sida motsvarar BC?</p>',
             '<p>Trianglarna \\(ABC\\) och \\(DEF\\) är likformiga med \\(A\\leftrightarrow D\\), \\(B\\leftrightarrow E\\) och \\(C\\leftrightarrow F\\). Ange den sida i triangeln \\(DEF\\) som motsvarar \\(BC\\).</p>'),
        ],
    },
    '3.406': {
        'ers': [
            ('<p>Sträckorna AC och BD korsar varandra i P. AB är parallell med CD. AB = 5 cm, CD = 12,5 cm och AP = 4 cm.</p>',
             '<p>Sträckorna \\(AC\\) och \\(BD\\) korsar varandra i \\(P\\). \\(AB\\) är parallell med \\(CD\\). \\(AB=5\\) cm, \\(CD=12{,}5\\) cm och \\(AP=4\\) cm.</p>'),
            ('<p>a) Visa att trianglarna PAB och PCD är likformiga.</p>',
             '<p>a) Visa att trianglarna \\(PAB\\) och \\(PCD\\) är likformiga.</p>'),
            ('<p>b) Beräkna PC.</p>',
             '<p>b) Beräkna \\(PC\\).</p>'),
            ('<p>Visa att trianglarna PAB och PCD är likformiga.</p>',
             '<p>Visa att trianglarna \\(PAB\\) och \\(PCD\\) är likformiga.</p>'),
            ('<p>Beräkna PC.</p>',
             '<p>Beräkna \\(PC\\).</p>'),
        ],
    },
    '3.410': {
        'ers': [
            ('<p>ABCD är en parallelltrapets med AB parallell med CD. AB = 18 cm och CD = 8 cm. Diagonalerna AC och BD skär varandra i P. Triangeln ABP har arean 81 cm².</p>',
             '<p>\\(ABCD\\) är en parallelltrapets med \\(AB\\) parallell med \\(CD\\). \\(AB=18\\) cm och \\(CD=8\\) cm. Diagonalerna \\(AC\\) och \\(BD\\) skär varandra i \\(P\\). Triangeln \\(ABP\\) har arean 81 cm².</p>'),
            ('<p>a) Visa att AP/PC = 9/4.</p>',
             '<p>a) Visa att \\(AP/PC=9/4\\).</p>'),
            ('<p>b) Beräkna arean av triangeln CDP.</p>',
             '<p>b) Beräkna arean av triangeln \\(CDP\\).</p>'),
            ('<p>Visa att AP/PC = 9/4.</p>',
             '<p>Visa att \\(AP/PC=9/4\\).</p>'),
            ('<p>Beräkna arean av triangeln CDP.</p>',
             '<p>Beräkna arean av triangeln \\(CDP\\).</p>'),
        ],
    },
    '3.438': {
        'ers': [
            ('<p>I triangeln ABC är AD bisektris till vinkeln A. Den delar alltså vinkeln A i två lika stora vinklar \\(v\\).</p>',
             '<p>I triangeln \\(ABC\\) är \\(AD\\) bisektris till vinkeln \\(A\\). Den delar vinkeln \\(A\\) i två lika stora vinklar \\(v\\).</p>'),
            ('<p>Ledning: dra en linje genom B som är parallell med AC. Den möter förlängningen av AD i punkten E (streckat i figuren).</p>',
             '<p>Ledning: dra en linje genom \\(B\\) som är parallell med \\(AC\\). Den möter förlängningen av \\(AD\\) i punkten \\(E\\) (streckat i figuren).</p>'),
        ],
    },
    '3.439': {
        'ers': [
            ('<p>I triangeln ABC är \\(AB=12\\) cm, \\(AC=8\\) cm och \\(BC=15\\) cm. Bisektrisen till vinkeln A möter BC i D. Bisektrisen till vinkeln B möter AD i I.</p>',
             '<p>I triangeln \\(ABC\\) är \\(AB=12\\) cm, \\(AC=8\\) cm och \\(BC=15\\) cm. Bisektrisen till vinkeln \\(A\\) möter \\(BC\\) i \\(D\\). Bisektrisen till vinkeln \\(B\\) möter \\(AD\\) i \\(I\\).</p>'),
            ('<p>a) Bestäm BD.<br>b) Bestäm förhållandet \\(\\frac{AI}{ID}\\).</p>',
             '<p>a) Bestäm \\(BD\\).<br>b) Bestäm förhållandet \\(\\frac{AI}{ID}\\).</p>'),
            ('<p>Bestäm BD.</p>',
             '<p>Bestäm \\(BD\\).</p>'),
        ],
    },
    '3.440': {
        'ers': [
            ('<p>ABCD är en parallellogram. En rät linje genom A skär sidan DC i E och förlängningen av sidan BC i F.</p>',
             '<p>\\(ABCD\\) är en parallellogram. En rät linje genom \\(A\\) skär sidan \\(DC\\) i \\(E\\) och förlängningen av sidan \\(BC\\) i \\(F\\).</p>'),
            ('<p>a) Visa att trianglarna ADE och FBA är likformiga, och använd det för att visa att \\(DE\\cdot BF=AB\\cdot AD\\).<br>b) Antag att \\(AB=10\\) cm, \\(AD=6\\) cm och \\(DE=8\\) cm. Bestäm BF.</p>',
             '<p>a) Visa att trianglarna \\(ADE\\) och \\(FBA\\) är likformiga, och använd det för att visa att \\(DE\\cdot BF=AB\\cdot AD\\).<br>b) Antag att \\(AB=10\\) cm, \\(AD=6\\) cm och \\(DE=8\\) cm. Bestäm \\(BF\\).</p>'),
            ('<p>Visa att trianglarna ADE och FBA är likformiga, och använd det för att visa att \\(DE\\cdot BF=AB\\cdot AD\\).</p>',
             '<p>Visa att trianglarna \\(ADE\\) och \\(FBA\\) är likformiga, och använd det för att visa att \\(DE\\cdot BF=AB\\cdot AD\\).</p>'),
            ('<p>Antag att \\(AB=10\\) cm, \\(AD=6\\) cm och \\(DE=8\\) cm. Bestäm BF.</p>',
             '<p>Antag att \\(AB=10\\) cm, \\(AD=6\\) cm och \\(DE=8\\) cm. Bestäm \\(BF\\).</p>'),
        ],
    },
    '3.443': {
        'ers': [
            ('<p>I triangeln ABC är D mittpunkt på BC och E mittpunkt på AC. Sträckorna AD och BE kallas medianer. De skär varandra i punkten T.</p>',
             '<p>I triangeln \\(ABC\\) är \\(D\\) mittpunkt på \\(BC\\) och \\(E\\) mittpunkt på \\(AC\\). Sträckorna \\(AD\\) och \\(BE\\) kallas medianer. De skär varandra i punkten \\(T\\).</p>'),
            ('<p>Visa att T delar medianen AD i förhållandet \\(2:1\\), alltså att \\(AT=2\\cdot TD\\).</p>',
             '<p>Visa att \\(T\\) delar medianen \\(AD\\) i förhållandet \\(2:1\\), det vill säga att \\(AT=2\\cdot TD\\).</p>'),
        ],
    },
    '3.444': {
        'ers': [
            ('<p>ABCD är en kvadrat och M är mittpunkten på sidan BC. Diagonalen AC och sträckan DM skär varandra i P.</p>',
             '<p>\\(ABCD\\) är en kvadrat och \\(M\\) är mittpunkten på sidan \\(BC\\). Diagonalen \\(AC\\) och sträckan \\(DM\\) skär varandra i \\(P\\).</p>'),
            ('<p>a) Visa att P delar diagonalen AC i förhållandet \\(2:1\\), alltså att \\(AP:PC=2:1\\).<br>b) Kvadratens sida är 6 cm. Bestäm arean av den markerade triangeln APD.</p>',
             '<p>a) Visa att \\(P\\) delar diagonalen \\(AC\\) i förhållandet \\(2:1\\), det vill säga att \\(AP:PC=2:1\\).<br>b) Kvadratens sida är 6 cm. Bestäm arean av den markerade triangeln \\(APD\\).</p>'),
            ('<p>Visa att P delar diagonalen AC i förhållandet \\(2:1\\), alltså att \\(AP:PC=2:1\\).</p>',
             '<p>Visa att \\(P\\) delar diagonalen \\(AC\\) i förhållandet \\(2:1\\), det vill säga att \\(AP:PC=2:1\\).</p>'),
            ('<p>Kvadratens sida är 6 cm. Bestäm arean av den markerade triangeln APD.</p>',
             '<p>Kvadratens sida är 6 cm. Bestäm arean av den markerade triangeln \\(APD\\).</p>'),
        ],
    },
    '3.445': {
        'ers': [
            ('<p><em>”I trianglarna ABC och DEF är \\(\\frac{AB}{DE}=\\frac{AC}{DF}=2\\) och \\(\\angle B=\\angle E\\). Alltså är trianglarna likformiga.”</em></p>',
             '<p><em>”I trianglarna \\(ABC\\) och \\(DEF\\) är \\(\\frac{AB}{DE}=\\frac{AC}{DF}=2\\) och \\(\\angle B=\\angle E\\). Alltså är trianglarna likformiga.”</em></p>'),
            ('<p>Vilket alternativ bedömer Novas slutsats rätt?</p>',
             '<p>Avgör vilket alternativ som bedömer Novas slutsats rätt.</p>'),
        ],
    },
    '3.446': {
        'ers': [
            ('<p>I triangeln ABC är CH höjd mot sidan AB, och H ligger mellan A och B. Sätt \\(AH=p\\), \\(HB=q\\) och \\(CH=h\\).</p>',
             '<p>I triangeln \\(ABC\\) är \\(CH\\) höjd mot sidan \\(AB\\), och \\(H\\) ligger mellan \\(A\\) och \\(B\\). Sätt \\(AH=p\\), \\(HB=q\\) och \\(CH=h\\).</p>'),
            ('<p><em>Om \\(h^2=pq\\), så är vinkeln vid C rät.</em></p>',
             '<p><em>Om \\(h^2=pq\\), så är vinkeln vid \\(C\\) rät.</em></p>'),
            ('om h är höjden mot hypotenusan.',
             'om \\(h\\) är höjden mot hypotenusan.'),
        ],
    },
    '3.480': {
        'ers': [
            ('<p>Ett strykbräde står på golvet. Benen AC och BD är raka och korsar varandra i leden P. Brädan är parallell med golvet. Under brädan är benen fästa i A och B, 40 cm från varandra. Fötterna C och D står 60 cm från varandra. Benet BD är 110 cm långt.</p>',
             '<p>Ett strykbräde står på golvet. Benen \\(AC\\) och \\(BD\\) är raka och korsar varandra i leden \\(P\\). Brädan är parallell med golvet. Under brädan är benen fästa i \\(A\\) och \\(B\\), 40 cm från varandra. Fötterna \\(C\\) och \\(D\\) står 60 cm från varandra. Benet \\(BD\\) är 110 cm långt.</p>'),
            ('<p>Hur långt från fästpunkten B sitter leden? Bestäm \\(x=BP\\).</p>',
             '<p>Bestäm avståndet \\(x=BP\\) från fästpunkten \\(B\\) till leden.</p>'),
        ],
    },
    '3.487': {
        'ers': [
            ('<p>I triangeln ABC ligger punkten D på sidan AC. De markerade vinklarna \\(\\angle ABD\\) och \\(\\angle ACB\\) är lika stora. Det är givet att AD = 4 och AC = 9.</p>',
             '<p>I triangeln \\(ABC\\) ligger punkten \\(D\\) på sidan \\(AC\\). De markerade vinklarna \\(\\angle ABD\\) och \\(\\angle ACB\\) är lika stora. Det är givet att \\(AD=4\\) och \\(AC=9\\).</p>'),
        ],
    },
    '3.177': {
        'ers': [
            ('trapezoiden',
             'parallelltrapetsen'),
            ('<p>b) Om \\(AB=15\\) cm, bestäm \\(AD\\).</p>',
             '<p>b) Det gäller att \\(AB=15\\) cm. Bestäm \\(AD\\).</p>'),
            ('är 0,4. Om \\(AB=15\\) cm, bestäm \\(AD\\).</p>',
             'är 0,4 och \\(AB=15\\) cm. Bestäm \\(AD\\).</p>'),
        ],
    },
    '3.253': {
        'ers': [
            ('Vilken likformighetsidé visar direkt att trianglarna är likformiga?</p>',
             'Ange det likformighetsfall som direkt visar att trianglarna är likformiga.</p>'),
        ],
    },
    '3.257': {
        'ers': [
            ('Är trianglarna likformiga?</p>',
             'Avgör om trianglarna är likformiga. Motivera ditt svar.</p>'),
        ],
    },
    '3.258': {
        'ers': [
            ('Behöver du kontrollera den tredje vinkeln för att kunna avgöra om trianglarna är likformiga?</p>',
             'Undersök om du behöver kontrollera den tredje vinkeln för att kunna avgöra om trianglarna är likformiga. Motivera ditt svar.</p>'),
        ],
    },
    '3.282': {
        'ers': [
            ('Vilken sats räcker för att visa att de är likformiga?</p>',
             'Ange det likformighetsfall som räcker för att visa att de är likformiga.</p>'),
        ],
    },
    '3.283': {
        'ers': [
            ('Vilken vinkel är lika stor som den markerade vinkeln \\(\\angle AED\\)?</p>',
             'Ange den vinkel i triangeln \\(ABC\\) som är lika stor som den markerade vinkeln \\(\\angle AED\\).</p>'),
        ],
    },
    '3.285': {
        'ers': [
            ('Hur lång är motsvarande sida i den större?</p>',
             'Bestäm längden av motsvarande sida i den större triangeln.</p>'),
        ],
    },
    '3.286': {
        'ers': [
            ('Vad behöver du dessutom visa om vinklarna?</p>',
             'Beskriv vad du dessutom behöver visa om vinklarna.</p>'),
        ],
    },
    '3.314': {
        'ers': [
            ('Vilket kriterium visar direkt att trianglarna är likformiga?</p>',
             'Ange det likformighetsfall som direkt visar att trianglarna är likformiga.</p>'),
        ],
    },
    '3.441': {
        'ers': [
            ('Hur lång är skuggan när personen står 6 m från lampan?',
             'Bestäm skuggans längd när personen står 6 m från lampan.'),
        ],
    },
    '3.471': {
        'ers': [
            ('<p>Är trianglarna likformiga?</p>',
             '<p>Avgör om trianglarna är likformiga.</p>'),
        ],
    },
    '3.472': {
        'ers': [
            ('<p>Är trianglarna likformiga?</p>',
             '<p>Avgör om trianglarna är likformiga.</p>'),
        ],
    },
    '3.483': {
        'ers': [
            ('<p>Hur lång kan lådans sida \\(x\\) högst vara?</p>',
             '<p>Bestäm den största möjliga längden av lådans sida \\(x\\).</p>'),
        ],
    },
    '3.686': {
        'ers': [
            ('<p>Är trianglarna likformiga?</p>',
             '<p>Avgör om trianglarna är likformiga. Motivera ditt svar.</p>'),
        ],
    },
    '3.687': {
        'ers': [
            ('<p>Är trianglarna likformiga?</p>',
             '<p>Avgör om trianglarna är likformiga. Motivera ditt svar.</p>'),
        ],
    },
    '3.688': {
        'ers': [
            ('<p>Är trianglarna likformiga?</p>',
             '<p>Avgör om trianglarna är likformiga. Motivera ditt svar.</p>'),
        ],
    },
    '3.693': {
        'ers': [
            ('<p>Är trianglarna likformiga?</p>',
             '<p>Avgör om trianglarna är likformiga. Motivera ditt svar.</p>'),
        ],
    },
    '3.696': {
        'ers': [
            ('<p>Är trianglarna likformiga?</p>',
             '<p>Avgör om trianglarna är likformiga. Motivera ditt svar.</p>'),
        ],
    },
    '3.689': {
        'ers': [
            (' Kan det stora seglet vara en förstoring av det lilla?</p>',
             '</p>'),
            ('<p>Är de två seglen likformiga?</p>',
             '<p>Avgör om det stora seglet kan vara en förstoring av det lilla. Motivera ditt svar.</p>'),
        ],
    },
    '3.690': {
        'ers': [
            ('<p>Varför är vinklarna vid \\(S\\) i de två trianglarna lika stora?</p>',
             '<p>Förklara varför vinklarna vid \\(S\\) i de två trianglarna är lika stora.</p>'),
        ],
    },
    '3.691': {
        'ers': [
            ('<p>Hur lång är \\(DF\\)?</p>',
             '<p>Bestäm \\(DF\\).</p>'),
        ],
    },
    '3.692': {
        'ers': [
            ('<p>Hur stor är vinkeln \\(Q\\)?</p>',
             '<p>Bestäm vinkeln \\(Q\\).</p>'),
        ],
    },
    '3.695': {
        'ers': [
            ('<p>Vilken sida i \\(XYZ\\) motsvarar sidan \\(BC\\)?</p>',
             '<p>Avgör vilken sida i \\(XYZ\\) som motsvarar sidan \\(BC\\).</p>'),
        ],
    },
    '3.697': {
        'ers': [
            ('<p>Hur lång är den stora triangelns hypotenusa?</p>',
             '<p>Bestäm den stora triangelns hypotenusa.</p>'),
        ],
    },
    '3.2082': {
        'ers': [
            ('Vilket likformighetsfall visar att trianglarna är likformiga?</p>',
             'Avgör vilket likformighetsfall som visar att trianglarna är likformiga.</p>'),
        ],
    },
    '3.2085': {
        'ers': [
            ('Vilket påstående är korrekt?</p>',
             'Avgör vilket av påståendena nedan som är korrekt.</p>'),
        ],
        'extra': {'visaAlternativ': True},
    },
    '3.2087': {
        'ers': [
            ('Hur hög blir bilden av personen?</p>',
             'Bestäm bildens höjd.</p>'),
        ],
    },
    '3.2088': {
        'ers': [
            ('Vad saknas i beviset?</p>',
             'Avgör vad som saknas i beviset.</p>'),
        ],
    },
    '3.2092': {
        'ers': [
            ('<p>Vilka av villkoren räcker för att trianglarna',
             '<p>Avgör vilka av villkoren nedan som räcker för att trianglarna'),
            ('och \\(C\\leftrightarrow F\\)?</p>',
             'och \\(C\\leftrightarrow F\\).</p>'),
        ],
        'extra': {'visaAlternativ': True},
    },
    '3.2093': {
        'ers': [
            ('Hur stor är vinkeln \\(D\\)?</p>',
             'Bestäm vinkeln \\(D\\).</p>'),
        ],
    },
})

# geometri_problemlosning
R.update({
    '3.484': {
        'ers': [
            ('<p>Hur långt från den vänstra änden av bjälken står stödet? Kalla sträckan \\(x\\).</p>',
             '<p>Bestäm avståndet \\(x\\) från bjälkens vänstra ände till stödet.</p>'),
        ],
    },
    '3.531': {
        'ers': [
            ('<p>Hur lång är sidan \\(BC\\)?</p>',
             '<p>Bestäm sidan \\(BC\\).</p>'),
        ],
    },
    '3.532': {
        'ers': [
            ('<p>Hur stor är vinkeln \\(ADC\\)?</p>',
             '<p>Bestäm vinkeln \\(ADC\\).</p>'),
        ],
    },
    '3.534': {
        'ers': [
            ('<p>Hur lång är höjden \\(AH\\)?</p>',
             '<p>Bestäm höjden \\(AH\\).</p>'),
        ],
    },
    '3.535': {
        'ers': [
            ('<p>Hur lång är sträckan \\(BD\\)?</p>',
             '<p>Bestäm sträckan \\(BD\\).</p>'),
        ],
    },
    '3.536': {
        'ers': [
            ('<p>Hur långt är det från \\(O\\) till sidan \\(CD\\)? Avståndet mäts vinkelrätt mot \\(CD\\).</p>',
             '<p>Bestäm det vinkelräta avståndet från \\(O\\) till sidan \\(CD\\).</p>'),
        ],
    },
    '3.537': {
        'ers': [
            ('<p>Hur stor är vinkeln \\(OAB\\)?</p>',
             '<p>Bestäm vinkeln \\(OAB\\).</p>'),
        ],
    },
    '3.538': {
        'ers': [
            ('<p>Vilken är den största area rektangeln kan ha?</p>',
             '<p>Bestäm den största area som rektangeln kan ha.</p>'),
        ],
    },
    '3.539': {
        'ers': [
            ('<p>Hur stor är vinkeln \\(ACB\\)?</p>',
             '<p>Bestäm vinkeln \\(ACB\\).</p>'),
        ],
    },
    '3.540': {
        'ers': [
            ('<p>Hur långt är avståndet \\(OH\\)?</p>',
             '<p>Bestäm avståndet \\(OH\\).</p>'),
        ],
    },
    '3.541': {
        'ers': [
            ('<p>Hur lång är hela kordan \\(CD\\)?</p>',
             '<p>Bestäm längden av hela kordan \\(CD\\).</p>'),
        ],
    },
    '3.543': {
        'ers': [
            ('<p>Hur stor är rektangelns area?</p>',
             '<p>Bestäm rektangelns area.</p>'),
        ],
    },
    '3.544': {
        'ers': [
            ('<p>Hur stor är cirkelns radie?</p>',
             '<p>Bestäm cirkelns radie.</p>'),
        ],
    },
    '3.545': {
        'ers': [
            ('<p>Hur stor är vinkeln \\(BAT\\), markerad med \\(x\\)?</p>',
             '<p>Bestäm vinkeln \\(x=\\angle BAT\\).</p>'),
        ],
    },
    '3.546': {
        'ers': [
            ('<p>Hur stor är arean av den färgade trapetsen?</p>',
             '<p>Bestäm arean av den färgade trapetsen.</p>'),
        ],
    },
    '3.548': {
        'ers': [
            ('<p>Hur stor är rombens area?</p>',
             '<p>Bestäm rombens area.</p>'),
        ],
    },
    '3.549': {
        'ers': [
            ('<p>Hur stor är arean av den färgade triangeln \\(ABD\\)?</p>',
             '<p>Bestäm arean av den färgade triangeln \\(ABD\\).</p>'),
        ],
    },
    '3.550': {
        'ers': [
            ('<p>Hur stor är cirkelns radie?</p>',
             '<p>Bestäm cirkelns radie.</p>'),
        ],
    },
    '3.551': {
        'ers': [
            ('\\(A=(-2;1)\\), \\(B=(6;1)\\) och \\(C=(2;7)\\)',
             '\\(A=(-2,1)\\), \\(B=(6,1)\\) och \\(C=(2,7)\\)'),
        ],
    },
    '3.552': {
        'ers': [
            ('<p>Hur stor är vinkeln \\(AIB\\), markerad med \\(x\\)?</p>',
             '<p>Bestäm vinkeln \\(x=\\angle AIB\\).</p>'),
        ],
    },
    '3.554': {
        'ers': [
            ('<p>Hur lång är sträckan \\(AE\\)?</p>',
             '<p>Bestäm sträckan \\(AE\\).</p>'),
        ],
    },
    '3.650': {
        'ers': [
            ('<p>Hur stor är vinkeln vid \\(B\\)?</p>',
             '<p>Bestäm vinkeln vid \\(B\\).</p>'),
        ],
    },
    '3.651': {
        'ers': [
            ('<p>Hur stor är randvinkeln \\(x\\)?</p>',
             '<p>Bestäm randvinkeln \\(x\\).</p>'),
        ],
    },
    '3.652': {
        'ers': [
            ('<p>En rät linje rör cirkeln i punkten \\(A\\). Linjen är alltså en tangent.',
             '<p>En rät linje rör cirkeln i punkten \\(A\\), det vill säga linjen är en tangent.'),
            ('<p>Hur stor är vinkeln mellan radien \\(OA\\) och tangenten?</p>',
             '<p>Bestäm vinkeln mellan radien \\(OA\\) och tangenten.</p>'),
        ],
    },
    '3.653': {
        'ers': [
            ('<p>Hur stor är tomtens area?</p>',
             '<p>Bestäm tomtens area.</p>'),
        ],
    },
    '3.654': {
        'ers': [
            ('<p>Hur stor är arean av den färgade triangeln \\(ABC\\)?</p>',
             '<p>Bestäm arean av den färgade triangeln \\(ABC\\).</p>'),
        ],
    },
    '3.655': {
        'ers': [
            ('<p>Hur stor är en basvinkel \\(x\\)?</p>',
             '<p>Bestäm basvinkeln \\(x\\).</p>'),
        ],
    },
    '3.656': {
        'ers': [
            ('<p>Hur stor är den fjärde vinkeln \\(x\\)?</p>',
             '<p>Bestäm den fjärde vinkeln \\(x\\).</p>'),
        ],
    },
    '3.657': {
        'ers': [
            ('<p>Hur stor är vinkeln \\(x\\)?</p>',
             '<p>Bestäm vinkeln \\(x\\).</p>'),
        ],
    },
    '3.659': {
        'ers': [
            ('<p>Vilken sats är enklast att använda?</p>',
             '<p>Ange vilken sats som är enklast att använda.</p>'),
        ],
    },
    '3.660': {
        'ers': [
            ('<p>Vilken sats ska du använda?</p>',
             '<p>Ange vilken sats du ska använda.</p>'),
        ],
    },
    '3.661': {
        'ers': [
            ('<p>Hur lång är rektangelns diagonal?</p>',
             '<p>Bestäm rektangelns diagonal.</p>'),
        ],
    },
    '3.2052': {
        'ers': [
            ('Vilken sats använder du?</p>',
             'Ange vilken sats du använder.</p>'),
        ],
    },
    '3.2097': {
        'ers': [
            ('Hur stor är vinkeln \\(x\\) i nocken, högst upp?</p>',
             'Bestäm vinkeln \\(x\\) i nocken, högst upp.</p>'),
        ],
    },
    '3.2098': {
        'ers': [
            ('Hur stor är drakens area?</p>',
             'Bestäm drakens area.</p>'),
        ],
    },
    '3.2100': {
        'ers': [
            ('Hur stor är glasytan?</p>',
             'Bestäm glasytans area.</p>'),
        ],
    },
    '3.2101': {
        'ers': [
            ('Skivan får alltså inte lutas bakåt genom dörren. Går det?</p>',
             'Skivan får inte lutas bakåt genom dörren. Avgör om det går. Motivera ditt svar.</p>'),
        ],
    },
    '3.2157': {
        'ers': [
            ('<p>Hur stor är den minsta vinkeln mellan timvisaren och minutvisaren när klockan är exakt 5?</p>',
             '<p>Bestäm den minsta vinkeln mellan timvisaren och minutvisaren när klockan är exakt 5.</p>'),
        ],
    },
    '3.2159': {
        'ers': [
            ('Hur stor är triangelns area?</p>',
             'Bestäm triangelns area.</p>'),
        ],
    },
})
