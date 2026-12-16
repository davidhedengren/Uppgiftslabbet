# Ma3c primitiva, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (100 kort).
# F, G, f, x, a, b, k, C och K utan formelsättning (främst 3.1215–3.1232), meningar som börjar med en
# symbol ("F är en primitiv funktion …" → "Funktionen F är …"), "för x > 0" i löptext, "Dessutom är",
# "Grafen visar", "Funktionen … är given", "Två funktioner ges av", "Du vet att".
AUTO = {
    '3.244': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.356': [(' x-värde', ' \\(x\\)-värde')],
    '3.1215': [('reella x.', 'reella \\(x\\).')],
}
FOR_X = ['3.1217', '3.1218', '3.1219', '3.1221', '3.1223', '3.1229']
MAN = {
    '3.178': [(r'Två funktioner F och G är båda primitiva funktioner på samma intervall till samma funktion f. Vad kan du säga om F−G?',
               r'Två funktioner \(F\) och \(G\) är båda primitiva funktioner på samma intervall till samma funktion \(f\). Vad kan du säga om \(F-G\)?')],
    '3.213': [(r'för alla x. Dessutom är \(f(0)=2\) och \(g(0)=-1\).', r'för alla \(x\), och det gäller att \(f(0)=2\) och \(g(0)=-1\).')],
    '3.921': [(r'<p>F är en primitiv funktion till \(f(x)=e^x\). Hur mycket större är F(1) än F(0)?</p>', r'<p>Funktionen \(F\) är en primitiv funktion till \(f(x)=e^x\). Hur mycket större är \(F(1)\) än \(F(0)\)?</p>')],
    '3.1052': [(r'<p>F är en primitiv funktion till \(f(x)=e^x\) och F(1) = 6. Bestäm F(0).</p>', r'<p>Funktionen \(F\) är en primitiv funktion till \(f(x)=e^x\), och \(F(1)=6\). Bestäm \(F(0)\).</p>')],
    '3.1057': [(r'<p>F och G är primitiva funktioner till samma funktion. G:s graf ligger 3 enheter ovanför F:s graf. F(0) = 7. Vad är G(0)?</p>',
                r'<p>Funktionerna \(F\) och \(G\) är primitiva funktioner till samma funktion. Grafen till \(G\) ligger 3 enheter ovanför grafen till \(F\), och \(F(0)=7\). Bestäm \(G(0)\).</p>')],
    '3.1063': [(r'<p>F är en primitiv funktion till', r'<p>Funktionen \(F\) är en primitiv funktion till')],
    '3.1215': [(r'<p>Funktionerna F och G ska vara primitiva funktioner till samma funktion för alla reella x. Bestäm a och b.</p>',
                r'<p>Funktionerna \(F\) och \(G\) ska vara primitiva funktioner till samma funktion för alla reella \(x\). Bestäm \(a\) och \(b\).</p>')],
    '3.1216': [(r'<p>F och G är primitiva funktioner till \(f(x)=6x-4\) på hela tallinjen. Tabellen anger ett värde på vardera funktionen.',
                r'<p>Funktionerna \(F\) och \(G\) är primitiva funktioner till \(f(x)=6x-4\) på hela tallinjen. I tabellen anges ett värde för vardera funktionen.')],
    '3.1219': [(r'Bestäm a och b.</p>', r'Bestäm \(a\) och \(b\).</p>')],
    '3.1222': [(r'<p>Bestäm a och b.</p>', r'<p>Bestäm \(a\) och \(b\).</p>')],
    '3.1223': [(r'<p>F är en primitiv funktion till', r'<p>Funktionen \(F\) är en primitiv funktion till'),
               (r'genom punkterna (1, F(1)) och (9, F(9)).</p><p>Figuren visar f, inte F.</p>', r'genom punkterna \((1,\,F(1))\) och \((9,\,F(9))\).</p><p>Figuren visar grafen till \(f\), inte till \(F\).</p>')],
    '3.1224': [(r'<p>F är en primitiv funktion till \(f(x)=6x^2\). En ny funktion definieras av', r'<p>Funktionen \(F\) är en primitiv funktion till \(f(x)=6x^2\). En ny funktion är')],
    '3.1225': [(r'C får vara vilket reellt tal som helst.', r'\(C\) får vara vilket reellt tal som helst.')],
    '3.1226': [(r'är definierad för x ≠ 0.', r'är definierad för \(x\ne0\).')],
    '3.1227': [(r'<p>F och G är primitiva funktioner till f respektive g på hela tallinjen.', r'<p>Funktionerna \(F\) och \(G\) är primitiva funktioner till \(f\) respektive \(g\) på hela tallinjen.')],
    '3.1228': [(r'C och K får vara vilka reella tal som helst.', r'\(C\) och \(K\) får vara vilka reella tal som helst.')],
    '3.1230': [(r'<p>F är en primitiv funktion till \(f(x)=kx^2\). För alla reella x gäller</p>', r'<p>Funktionen \(F\) är en primitiv funktion till \(f(x)=kx^2\). För alla reella \(x\) gäller</p>'),
               (r'<p>Bestäm k.</p>', r'<p>Bestäm \(k\).</p>')],
    '3.1231': [(r'<p>F är en primitiv funktion till \(f(x)=x^2-1\). F har en lokal maximipunkt vid x = −1 och en lokal minimipunkt vid x = 1. Hur stor är skillnaden mellan dessa två funktionsvärden hos F?</p><p>Figuren visar f, inte F.</p>',
                r'<p>Funktionen \(F\) är en primitiv funktion till \(f(x)=x^2-1\). Grafen till \(F\) har en lokal maximipunkt där \(x=-1\) och en lokal minimipunkt där \(x=1\). Hur stor är skillnaden mellan funktionsvärdena i de två punkterna?</p><p>Figuren visar grafen till \(f\), inte till \(F\).</p>')],
    '3.1232': [(r'<p>F är en primitiv funktion till \(f(x)=4x^3-12x\). Bestäm skillnaden mellan F:s lokala maximivärde och dess minsta värde.</p><p>Figuren visar f, inte F.</p>',
                r'<p>Funktionen \(F\) är en primitiv funktion till \(f(x)=4x^3-12x\). Bestäm skillnaden mellan det lokala maximivärdet och det minsta värdet för \(F\).</p><p>Figuren visar grafen till \(f\), inte till \(F\).</p>')],
    '3.1593': [(r'<p>\(F\) och \(G\) är primitiva funktioner till \(f(x)=3x^2-4\). Du vet att', r'<p>Funktionerna \(F\) och \(G\) är primitiva funktioner till \(f(x)=3x^2-4\). Det gäller att')],
    '3.1594': [(r'<p>\(F\) är en primitiv funktion till', r'<p>Funktionen \(F\) är en primitiv funktion till')],
    '3.1596': [(r'<p>\(F\) är en primitiv funktion till', r'<p>Funktionen \(F\) är en primitiv funktion till')],
    '3.863': [(r'<p>\(F\) är en primitiv funktion till', r'<p>Funktionen \(F\) är en primitiv funktion till')],
    '3.355': [(r'<p>Två funktioner ges av</p>', r'<p>Två funktioner är</p>'), (r'till samma funktion f, och', r'till samma funktion \(f\), och')],
    '3.421': [(r'<p>Två funktioner ges av</p>', r'<p>Två funktioner är</p>')],
    '3.356': [(r'<p>Grafen visar en primitiv funktion', r'<p>Figuren visar grafen till en primitiv funktion')],
    '3.352': [(r'<p>Funktionen \(f(x)=2x\) är given.</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=2x\).</p>')],
    '3.198': [(r'<p>En graf till en primitiv funktion \(F\) är växande', r'<p>En primitiv funktion \(F\) är växande')],
}
for uid in FOR_X:
    MAN.setdefault(uid, []).append((r'för x &gt; 0', r'för \(x\gt 0\)'))

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
