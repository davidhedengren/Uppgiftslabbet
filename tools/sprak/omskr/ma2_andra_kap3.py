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
