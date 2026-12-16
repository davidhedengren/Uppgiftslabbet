# Ma3c andraderivatan, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (83 kort).
# Åtta identiska texter (2.85–2.120, "Figuren visar grafen till f. a) Bestäm ungefär var f'(x)=0 …") får två inledningar
# och fyra frågeformuleringar, så att alla åtta blir olika (2.85 behåller originalet). Dessutom: "Grafen visar f" → "Figuren visar grafen till f",
# x utan formelsättning, "Dessutom är", "Funktionen … är given", "Tabellen visar", "gäller" → "gäller att".
# Fråga läraren: 2.85–2.120, 2.266, 2.273, 2.374, 2.380, 2.418, 3.221, 3.245, 3.611 och 3.612 handlar om
# växande/avtagande och extrempunkter snarare än andraderivatan.
FIG_A = r'<p>Figuren visar grafen till \(f\).</p>'
FRAGA = r'<p>a) Bestäm ungefär var \(f^{\prime}(x)=0\).<br>b) Ange, inom det visade området, intervall där \(f\) är växande respektive avtagande.</p>'
OPPNING = [FIG_A, r'<p>I figuren visas grafen till funktionen \(f\).</p>']
FRAGOR = [
    FRAGA,
    r'<p>a) Avläs ungefär var \(f^{\prime}(x)=0\).<br>b) På vilka intervall är \(f\) växande och på vilka är den avtagande, inom det visade området?</p>',
    r'<p>a) Ange ungefär för vilka \(x\) grafen har horisontell tangent.<br>b) Ange, inom det visade området, de intervall där \(f\) växer respektive avtar.</p>',
    r'<p>a) För vilka \(x\) är ungefär \(f^{\prime}(x)=0\)?<br>b) Ange inom det visade området var \(f\) är växande respektive avtagande.</p>',
]
SERIE = ['2.85', '2.90', '2.95', '2.100', '2.105', '2.110', '2.115', '2.120']

def e(*par):
    return {'ers': list(par)}

R = {}
for i, uid in enumerate(SERIE):
    o, q = OPPNING[i // 4], FRAGOR[i % 4]
    par = []
    if o != FIG_A:
        par.append((FIG_A, o))
    if q != FRAGA:
        par.append((FRAGA, q))
    if par:
        R[uid] = e(*par)

R.update({
    '2.160': e((r'<p>För en funktion gäller</p>', r'<p>För funktionen \(f\) gäller att</p>'), (r'extrempunkternas x-koordinater', r'extrempunkternas \(x\)-koordinater')),
    '2.175': e((r'<p>Grafen visar \(f\). Bestäm', r'<p>Figuren visar grafen till \(f\). Bestäm')),
    '2.180': e((r'<p>Grafen visar \(f(x)=x^3\). Vid \(x=0\) är tangentens lutning 0. Förklara varför den inte är en maximi- eller minimipunkt.</p>',
                r'<p>Figuren visar grafen till \(f(x)=x^3\). I punkten där \(x=0\) är tangenten horisontell. Förklara varför punkten ändå inte är en maximi- eller minimipunkt.</p>')),
    '2.266': e((r'Ange x-koordinaterna och karaktären', r'Ange \(x\)-koordinaterna och karaktären')),
    '2.273': e((r'<p>Grafen visar funktionen \(f\).</p>', r'<p>Figuren visar grafen till funktionen \(f\).</p>')),
    '2.380': e((r'<p>Grafen visar \(f^{\prime}\).</p>', r'<p>Figuren visar grafen till \(f^{\prime}\).</p>')),
    '2.536': e((r'<p>För en tredjegradsfunktion f gäller</p>', r'<p>För en tredjegradsfunktion \(f\) gäller att</p>')),
    '3.19': e((r'Ungefär för vilka x-värden', r'Ungefär för vilka \(x\)-värden')),
    '3.221': e((r'Vilka x-koordinater har', r'Vilka \(x\)-koordinater har')),
    '3.241': e((r'<p>För en polynomfunktion \(f\) gäller \[f^{\prime}(0)=-2,\qquad f^{\prime}(4)=1.\]</p><p>Dessutom är \(f^{\prime\prime}(x)\gt0\) för alla \(x\gt0\).',
                r'<p>För en polynomfunktion \(f\) gäller att \(f^{\prime}(0)=-2\) och \(f^{\prime}(4)=1\).</p><p>Andraderivatan uppfyller \(f^{\prime\prime}(x)\gt0\) för alla \(x\gt0\).')),
    '3.245': e((r'<p>Figuren visar \(f^{\prime}\).</p>', r'<p>Figuren visar grafen till \(f^{\prime}\).</p>')),
    '3.612': e((r'Vid vilka x-värden är', r'Vid vilka \(x\)-värden är')),
    '2.638': e((r'funktion gäller \(f', r'funktion gäller att \(f')),
    '2.639': e((r'funktion gäller \(f', r'funktion gäller att \(f')),
    '3.1150': e((r'För en funktion gäller \(', r'För en funktion gäller att \(')),
    '3.1151': e((r'För en funktion gäller \(', r'För en funktion gäller att \(')),
    '3.1174': e((r'För en funktion gäller \(', r'För en funktion gäller att \(')),
    '3.1175': e((r'För en funktion gäller \(', r'För en funktion gäller att \(')),
    '3.1205': e((r'av följande x-värden', r'av följande \(x\)-värden')),
    '3.1406': e((r'<p>Funktionen \(f(x)=5x^2-3x+2\) är given.', r'<p>För funktionen \(f\) gäller att \(f(x)=5x^2-3x+2\).')),
    '3.1413': e((r'Tabellen visar några av dess värden.', r'I tabellen visas några av dess värden.')),
    '3.1430': e((r'Både \(f^{\prime}(0)=0\) och', r'Det gäller att både \(f^{\prime}(0)=0\) och')),
})
