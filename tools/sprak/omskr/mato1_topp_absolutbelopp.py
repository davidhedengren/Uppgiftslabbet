# Ma3c absolutbelopp, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (76 kort);
# sammanhangen (toleranser, temperaturer, avstånd) är redan realistiska. "Grafen visar", "x-värde",
# "För funktionen f(x) = …, bestäm", "Funktionen går genom punkterna" → "Grafen till … går genom", "För vilka a".
AUTO = {
    '1.481': [(' x-värde', ' \\(x\\)-värde')],
    '1.490': [(' x-värde', ' \\(x\\)-värde')],
}
MAN = {
    '1.176': [(r'<p>Grafen visar en funktion på formen', r'<p>Figuren visar grafen till en funktion på formen')],
    '1.85': [(r'<p>För funktionen \(f(x)=|x+1|+|x-3|\), bestäm', r'<p>För funktionen \(f\) gäller att \(f(x)=|x+1|+|x-3|\). Bestäm')],
    '1.194': [(r'<p>Funktionen \(f(x)=|x-a|\) går genom punkterna', r'<p>Grafen till \(f(x)=|x-a|\) går genom punkterna')],
    '1.240': [(r'\lt  4', r'\lt 4')],
    '1.413': [(r'<p>För vilka a saknar', r'<p>För vilka \(a\) saknar')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
