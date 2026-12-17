# Ma3c linjar_optimering, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (82 kort); sammanhangen
# (bageri, snickeri, skolkök, foder) är redan realistiska. Hörnpunkter och variabler som stod som vanlig text är formelsatta.
AUTO = {
    '4.265': [(' x-koordinat', ' \\(x\\)-koordinat')],
    '4.452': [(' x-koordinat', ' \\(x\\)-koordinat')],
}
MAN = {
    '4.44': [(r'hörnpunkterna (0,0), (0,6), (4,4), (8,0).', r'hörnpunkterna \((0,0)\), \((0,6)\), \((4,4)\) och \((8,0)\).')],
    '4.74': [(r'hörnpunkterna (0,0), (0,6), (4,4), (8,0).', r'hörnpunkterna \((0,0)\), \((0,6)\), \((4,4)\) och \((8,0)\).')],
    '4.262': [(r'hörnpunkterna (0; 0), (0; 4), (3; 4), (5; 0).', r'hörnpunkterna \((0;0)\), \((0;4)\), \((3;4)\) och \((5;0)\).')],
    '4.263': [(r'hörnpunkterna (0; 0), (0; 6), (2; 6), (6; 0).', r'hörnpunkterna \((0;0)\), \((0;6)\), \((2;6)\) och \((6;0)\).')],
    '4.452': [(r'Bestäm punktens x-koordinat.', r'Bestäm punktens \(x\)-koordinat.')],
    '4.265': [(r'b) x-koordinaten för en optimal hörnpunkt', r'b) \(x\)-koordinaten för en optimal hörnpunkt')],
    '4.260': [(r'<p>Låt x och y vara antalet portioner', r'<p>Låt \(x\) och \(y\) vara antalet portioner')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
