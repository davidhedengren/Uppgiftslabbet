# Ma3c rakna_rationella, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (79 kort);
# språket och sammanhangen (rep, båt, resistorer, lins) är redan i gott skick. Punkt efter displayformler som saknade den.
AUTO = {
}
MAN = {
    '1.135': [(r'\div\frac{x+2}{x-1}\]</p>', r'\div\frac{x+2}{x-1}.\]</p>')],
    '1.885': [(r'\div\frac{x-3}{x+2}\]</p>', r'\div\frac{x-3}{x+2}.\]</p>')],
    '1.204': [(r'-\frac{1}{x+2}}\]</p>', r'-\frac{1}{x+2}}.\]</p>')],
    '1.994': [(r'\div\frac{x-2}{x^2-9}\]</p>', r'\div\frac{x-2}{x^2-9}.\]</p>')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
