# Ma3c areasatsen, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (78 kort); sammanhangen
# (segel, gräsmatta, skylt, tygstycke, tomt) är redan realistiska. "Grafen visar", "mittemot", punkter formelsatta.
AUTO = {
}
MAN = {
    '4.140': [(r'när vinkeln C är trubbig', r'när vinkeln \(C\) är trubbig')],
    '4.516': [(r'Diagonalen AC delar den i två trianglar. Bestäm arean av triangeln ABC.', r'Diagonalen \(AC\) delar den i två trianglar. Bestäm arean av triangeln \(ABC\).')],
    '4.517': [(r'Grafen visar hur arean beror', r'Figuren visar hur arean beror')],
    '4.424': [(r'Sidan mittemot \(120^\circ\) är 6,6 cm och sidan mittemot \(42^\circ\)', r'Sidan mitt emot \(120^\circ\) är 6,6 cm och sidan mitt emot \(42^\circ\)')],
    '4.119': [(r'<p>Två sidor är 9 cm och 13 cm och arean är 40 cm². Bestäm möjliga värden på vinkeln mellan sidorna.</p>',
               r'<p>Två sidor i en triangel är 9 cm och 13 cm, och arean är 40 cm². Bestäm de möjliga värdena på vinkeln mellan sidorna.</p>')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
