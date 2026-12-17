# Ma3c polynomfunktioner, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (84 kort).
# Funktioner som saknar namn men där f(x) efterfrågas ("En andragradsfunktion har …  Bestäm f(x)", 1.1064–1.1069),
# "x = −2, x = 1" i samma formel, "Grafen/Tabellen visar", "Se figur.", x och y formelsatta.
AUTO = {
    '1.42': [(' x-axeln', ' \\(x\\)-axeln'), (' y-axeln', ' \\(y\\)-axeln')],
    '1.47': [(' y-axeln', ' \\(y\\)-axeln')],
    '1.81': [(' x-axeln', ' \\(x\\)-axeln'), (' y-axeln', ' \\(y\\)-axeln')],
    '1.86': [(' y-axeln', ' \\(y\\)-axeln')],
    '1.197': [(' x-axeln', ' \\(x\\)-axeln')],
    '1.1167': [(' x-koordinat', ' \\(x\\)-koordinat')],
    '1.1173': [(' x-axeln', ' \\(x\\)-axeln')],
    '1.1175': [(' x-axeln', ' \\(x\\)-axeln')],
}
NAMN = ['1.1064', '1.1065', '1.1066', '1.1067', '1.1068', '1.1069']
MAN = {
    '1.76': [(r'<p>En tredjegradsfunktion har nollställena \(x=-2, x=1\) och \(x=3\).', r'<p>En tredjegradsfunktion \(f\) har nollställena \(x=-2\), \(x=1\) och \(x=3\).'),
             (r'<p>Bestäm ett uttryck för funktionen.</p>', r'<p>Bestäm ett uttryck för \(f(x)\).</p>')],
    '1.86': [(r'<p>En tredjegradsfunktion har nollställena \(x=-3, x=1\) och \(x=2\).', r'<p>En tredjegradsfunktion \(f\) har nollställena \(x=-3\), \(x=1\) och \(x=2\).'),
             (r'<p>Bestäm funktionen.</p>', r'<p>Bestäm \(f(x)\).</p>')],
    '1.197': [(r'<p>En polynomfunktion av lägsta möjliga grad har', r'<p>En polynomfunktion \(f\) av lägsta möjliga grad har')],
    '1.977': [(r'<p>Grafen visar en andragradsfunktion \(f\).', r'<p>Figuren visar grafen till en andragradsfunktion \(f\).')],
    '1.1154': [(r'<p>Tabellen visar några värden', r'<p>I tabellen visas några värden')],
    '1.1169': [(r'Hon har 30 m stängsel. Se figur.</p>', r'Hon har 30 m stängsel.</p>')],
}
for uid in NAMN:
    MAN.setdefault(uid, []).extend([(r'En andragradsfunktion har', r'En andragradsfunktion \(f\) har'), (r'En tredjegradsfunktion har', r'En tredjegradsfunktion \(f\) har')])

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
