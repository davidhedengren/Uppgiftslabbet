# Ma3c algebra_polynom, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (78 kort);
# språket är redan i gott skick. "x = 2,7" → "2{,}7", "Man vet att" → "Det gäller också att", "Ett kvadratiskt land".
AUTO = {
}
MAN = {
    '1.459': [(r'då \(x=2,7\).', r'då \(x=2{,}7\).')],
    '1.1254': [(r'Man vet att \(p(2)=6\).', r'Det gäller också att \(p(2)=6\).')],
    '1.1267': [(r'Man vet att \(p(1)=0\) och \(p(2)=0\).', r'Det gäller också att \(p(1)=0\) och \(p(2)=0\).')],
    '1.1270': [(r'Man vet att \(p(1)=4\) och \(p(-1)=8\).', r'Det gäller också att \(p(1)=4\) och \(p(-1)=8\).')],
    '1.1264': [(r'<p>Ett kvadratiskt land har sidan', r'<p>Ett kvadratiskt odlingsland har sidan')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
