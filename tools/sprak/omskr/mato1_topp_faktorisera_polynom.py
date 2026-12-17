# Ma3c faktorisera_polynom, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (78 kort);
# språket är redan i gott skick. "Grafen visar ett tredjegradspolynom … Den tangerar x-axeln", x och y formelsatta.
AUTO = {
    '1.847': [(' y-axeln', ' \\(y\\)-axeln')],
    '1.904': [(' x-axeln', ' \\(x\\)-axeln')],
    '1.1322': [(' y-axeln', ' \\(y\\)-axeln')],
    '1.1334': [(' x-axeln', ' \\(x\\)-axeln')],
}
MAN = {
    '1.904': [(r'<p>Grafen visar ett tredjegradspolynom där koefficienten framför \(x^3\) är 1. Den tangerar x-axeln',
               r'<p>Figuren visar grafen till ett tredjegradspolynom där koefficienten framför \(x^3\) är 1. Grafen tangerar \(x\)-axeln')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
