# Ma3c primitiva_villkor, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (94 kort).
# Meningar som börjar med en symbol ("F är en primitiv funktion …", "F och G är …"), funktioner utan namn
# ("En funktion uppfyller F'(x) = …"), "Om F vet man att", "Man vet att", "Grafen/Tabellen visar",
# "primitiv funktion till 2x", "gäller f'(x)" → "gäller att f'(x)".
AUTO = {
}
SYMB = ['3.874', '3.1010', '3.1011', '3.1012', '3.1013']
GALLER = ['3.1259', '5.11', '3.1260']
MAN = {
    '3.220': [(r'<p>För \(a&gt;0\) gäller</p>', r'<p>För funktionen \(f\) och konstanten \(a&gt;0\) gäller att</p>')],
    '3.616': [(r"<p>Det gäller att \(F'(x)=6x^2+3\)", r"<p>För funktionen \(F\) gäller att \(F'(x)=6x^2+3\)")],
    '5.08': [(r"<p>En funktion uppfyller \(F'(x)=4x+3\)", r"<p>En funktion \(F\) uppfyller \(F'(x)=4x+3\)")],
    '3.1198': [(r'<p>För en funktion gäller \(F^{\prime}(x)=ax+2\)', r'<p>För en funktion \(F\) gäller att \(F^{\prime}(x)=ax+2\)')],
    '3.1468': [(r'<p>Grafen visar en primitiv funktion', r'<p>Figuren visar grafen till en primitiv funktion')],
    '3.1472': [(r'<p>Tabellen visar några värden', r'<p>I tabellen visas några värden')],
    '3.1485': [(r'<p>Om \(F\) vet man att', r'<p>För funktionen \(F\) gäller att')],
    '3.1469': [(r'är en primitiv funktion till \(2x\).', r'är en primitiv funktion till \(f(x)=2x\).')],
    '3.422': [(r'Man vet att \(F(3)=5\).', r'Det gäller att \(F(3)=5\).')],
    '3.825': [(r'Man vet att \(F(1)=5\).', r'Det är känt att \(F(1)=5\).')],
    '3.1156': [(r'Man vet att \(F(0)=4\).', r'Det gäller att \(F(0)=4\).')],
    '3.1195': [(r'<p>De tre kurvorna är primitiva funktioner till', r'<p>De tre kurvorna i figuren är grafer till primitiva funktioner till')],
    '3.1262': [(r'<p>\(F\) och \(G\) är två primitiva', r'<p>Funktionerna \(F\) och \(G\) är två primitiva')],
    '3.1491': [(r'<p>\(F\) och \(G\) är två primitiva', r'<p>Funktionerna \(F\) och \(G\) är två primitiva')],
}
for uid in SYMB:
    MAN.setdefault(uid, []).append((r'<p>\(F\) är en primitiv funktion till', r'<p>Funktionen \(F\) är en primitiv funktion till'))
for uid in GALLER:
    MAN.setdefault(uid, []).append((r' gäller \(', r' gäller att \('))

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
