"""Språkomskrivning Ma3c kontinuitet (8 december 2026), omgång 23.

Sex kort hade det förbjudna ”dessutom” (1.89, 1.142, 1.228, 3.21, 3.798, 3.817). 1.59, 1.64, 1.416 och 1.278
började med ”Funktionen definieras av” / ”Funktionen är definierad av” och 1.260 med en ofullständig mening
(”Den styckvis definierade funktionen”). Läraren skriver ”För funktionen f gäller att”. 1.259 hade ”Zooma in”
och 1.263 ”Hitta flera par”. Svaren ändras inte.
"""

DEF = [('<p>Funktionen definieras av</p>', r'<p>För funktionen \(f\) gäller att</p>')]

BYT = {
    '1.59': DEF, '1.64': DEF, '1.416': DEF,
    '1.278': [('<p>Funktionen är definierad av</p>', r'<p>För funktionen \(f\) gäller att</p>')],
    '1.260': [('<p>Den styckvis definierade funktionen</p>', r'<p>För funktionen \(f\) gäller att</p>'),
              (r'Bestäm det värde på \(a\) som gör funktionen kontinuerlig vid \(x=2\). Kontrollera sedan algebraiskt.',
               r'Bestäm \(a\) så att funktionen blir kontinuerlig vid \(x=2\). Kontrollera sedan svaret algebraiskt.')],
    '1.89': [('och dessutom har vänsterdelens lutning samma som högerdelens tangentlutning där.',
              'och så att de två delarna har samma lutning där.')],
    '1.142': [(r'och dessutom uppfyller \(f(0)=1\).', r'och så att \(f(0)=1\).')],
    '1.228': [(r'och dessutom uppfyller \(f(0)=0\).', r'och så att \(f(0)=0\).')],
    '3.21': [(r'är kontinuerlig vid \(x=1\) och dessutom gäller \(f(0)=1\).', r'är kontinuerlig vid \(x=1\), och \(f(0)=1\).')],
    '3.798': [(r'Dessutom är \(f(0)=3\).', r'Det gäller också att \(f(0)=3\).')],
    '3.817': [(r', och dessutom är \(f(2)=7\).', r', och \(f(2)=7\).')],
    '1.259': [(r'Zooma in kring \(x=3\) och uppskatta', r'Undersök grafen nära \(x=3\) och uppskatta')],
    '1.263': [(r'Hitta flera par \((a,b)\) som ger en kontinuerlig funktion.',
               r'Ge några exempel på par \((a,\,b)\) som gör funktionen kontinuerlig.')],
}

KG = {}
