# Ma3c polynom, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (82 kort).
# "Grafen visar/hör till", "Tabellen visar/hör till/kommer från", meningar som börjar med en symbol
# ("p och q är två polynom"), "Polynomfunktionen är g(x) = …", "A-E" → "A–E", "sidan (x + 3) cm".
AUTO = {
}
MAN = {
    '1.449': [(r'alternativen A-E', r'alternativen A–E')],
    '1.464': [(r'<p>Polynomfunktionen är</p>', r'<p>För polynomfunktionen \(g\) gäller att</p>')],
    '1.835': [(r'<p>Grafen visar ett polynom.', r'<p>Figuren visar grafen till ett polynom.')],
    '1.840': [(r'<p>\(p\) och \(q\) är två polynom av grad 3.', r'<p>Polynomen \(p\) och \(q\) har båda graden 3.')],
    '1.868': [(r'<p>Tabellen hör till polynomet', r'<p>I tabellen visas några värden för polynomet')],
    '1.871': [(r'<p>Grafen hör till \(p(x)=ax^3+bx^2+cx+d\).', r'<p>Figuren visar grafen till \(p(x)=ax^3+bx^2+cx+d\).')],
    '1.896': [(r'<p>Grafen hör till \(p(x)=a(x+2)(x-1)(x-3)\) och går genom', r'<p>Figuren visar grafen till \(p(x)=a(x+2)(x-1)(x-3)\), som går genom')],
    '1.897': [(r'<p>Tabellen visar koefficienterna', r'<p>I tabellen visas koefficienterna')],
    '1.898': [(r'<p>Tabellen kommer från ett okänt polynom.', r'<p>Värdena i tabellen kommer från ett okänt polynom.')],
    '1.899': [(r'<p>Tabellen visar tre värden', r'<p>I tabellen visas tre värden')],
    '1.1411': [(r'har sidan \((x+3)\) cm.', r'har sidan \(x+3\) cm.')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
