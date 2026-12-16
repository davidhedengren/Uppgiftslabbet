# Ma3c extremvarde_modellering, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (149 kort);
# optimeringsproblemen är redan i gott skick. x och y utan formelsättning ("x-axeln", "y-axeln", "y-led",
# "Vilket x-värde", "det x som"), "grafen y = …" → "kurvan y = …", "Funktionerna … är givna",
# "Bestäm största area", "maxarean i termer av a".
# Fråga läraren: drillmallen "En rektangel har omkretsen … Om ena sidan är x cm …" finns i sju exemplar
# (2.689, 3.868, 3.879, 3.883, 3.933, 3.935, 3.1049), hagen mot en vägg i fyra (3.885, 3.911, 3.1065, 3.345).
AUTO = {
    '3.86': [(' x-axeln', ' \\(x\\)-axeln'), (' y-axeln', ' \\(y\\)-axeln')],
    '3.181': [(' x-axeln', ' \\(x\\)-axeln'), (' y-axeln', ' \\(y\\)-axeln')],
    '3.234': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.440': [(' y-led', ' \\(y\\)-led')],
    '3.558': [(' x-axeln', ' \\(x\\)-axeln'), (' y-axeln', ' \\(y\\)-axeln')],
    '3.868': [(' x-värde', ' \\(x\\)-värde')],
    '3.879': [(' x-värde', ' \\(x\\)-värde')],
    '3.883': [(' x-värde', ' \\(x\\)-värde')],
    '3.906': [('Bestäm det x som', 'Bestäm det \\(x\\) som')],
    '3.933': [(' x-värde', ' \\(x\\)-värde')],
    '3.935': [(' x-värde', ' \\(x\\)-värde')],
    '3.1002': [('Bestäm det x som', 'Bestäm det \\(x\\) som')],
    '3.1049': [(' x-värde', ' \\(x\\)-värde')],
}
MAN = {
    '3.169': [(r'Bestäm största area.</p>', r'Bestäm rektangelns största möjliga area.</p>')],
    '3.189': [(r'Visa att maximum alltid fås av en kvadrat och ange maxarean i termer av \(a\).', r'Visa att den största arean alltid fås för en kvadrat, och ange den största arean uttryckt i \(a\).')],
    '3.304': [(r'<p>Bestäm den punkt på grafen till \(y=x^2+1\)', r'<p>Bestäm den punkt på kurvan \(y=x^2+1\)')],
    '3.402': [(r'<p>Bestäm de punkter på grafen \(y=x^2\)', r'<p>Bestäm de punkter på kurvan \(y=x^2\)')],
    '3.440': [(r'<p>Funktionerna \(f(x)=x^3-4x+2\) och \(g(x)=2x^2-1\) är givna.</p>', r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^3-4x+2\) och \(g(x)=2x^2-1\).</p>')],
    '3.408': [(r'Dessutom ska en skiljevägg dras', r'En skiljevägg ska också dras')],
    '3.1274': [(r'Tabellen visar vad just den första, andra, tredje och fjärde beställningen kostar extra att utföra.', r'I tabellen visas vad just den första, andra, tredje och fjärde beställningen kostar extra att utföra.')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
