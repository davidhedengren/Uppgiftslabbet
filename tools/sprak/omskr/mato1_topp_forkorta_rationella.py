# Ma3c forkorta_rationella, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (93 kort);
# språket är redan i gott skick. "Grafen visar R(x) = …" och punkt efter displayformler som saknade den.
AUTO = {
}
MAN = {
    '1.970': [(r'<p>Grafen visar \(R(x)=\dfrac{x^2-1}{x-1}\).', r'<p>Figuren visar grafen till \(R(x)=\dfrac{x^2-1}{x-1}\).')],
    '1.1385': [(r'\[\frac{x^2-25}{x^2+5x}\]</p>', r'\[\frac{x^2-25}{x^2+5x}.\]</p>')],
    '1.1391': [(r'\[\frac{2x^2-8}{x^2+x-6}\]</p>', r'\[\frac{2x^2-8}{x^2+x-6}.\]</p>')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
