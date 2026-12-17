# Ma3c polynomekvationer, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (82 kort).
# "Grafen/Tabellen visar", "Ange gränsvärdena exakt" (inget gränsvärde) → "Ange gränserna exakt", kubens
# mått utan enheter, "Det gäller att" två gånger i rad, punkt efter displayformler (13 kort), x formelsatt.
AUTO = {
    '1.910': [(' x-koordinat', ' \\(x\\)-koordinat')],
    '1.1192': [(' x-koordinat', ' \\(x\\)-koordinat')],
}
PUNKT = ['1.1177', '1.1178', '1.1179', '1.1183', '1.1188', '1.1189', '1.1190', '1.1191', '1.1196', '1.1197', '1.1199', '1.1204', '1.1206']
MAN = {
    '1.907': [(r'<p>Grafen visar \(y=p(x)\).', r'<p>Figuren visar grafen till \(y=p(x)\).')],
    '1.1182': [(r'<p>Tabellen visar några värden', r'<p>I tabellen visas några värden')],
    '1.137': [(r'har sidlängden \(x+2\) och volymen \(125\).', r'har sidlängden \(x+2\) cm och volymen 125 cm³.')],
    '1.218': [(r'</p><p>Det gäller att</p><p>\[f(2)+f(5)', r'</p><p>Det gäller också att</p><p>\[f(2)+f(5)')],
    '1.246': [(r'Ange gränsvärdena exakt.', r'Ange gränserna exakt.')],
}
SLUT = {'1.1179': '54', '1.1183': '16', '1.1191': 'x^2'}
for uid in PUNKT:
    e = SLUT.get(uid, '=0')
    MAN.setdefault(uid, []).append((e + r'\]</div>', e + r'.\]</div>'))

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
