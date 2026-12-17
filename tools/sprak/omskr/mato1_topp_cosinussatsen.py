# Ma3c cosinussatsen, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (91 kort); sammanhangen
# (stigar, båtar, drönare, klocka, mast) är redan realistiska. 4.419 var otydlig om vilka vinklar som är givna. Fråga läraren: 90°-drillen 4.430, 4.446, 4.447, 4.461, 4.464.
AUTO = {
}
MAN = {
    '4.419': [(r'<p>I en triangel är två sidor 13,30 m och 9,86 m. De två andra vinklarna är \(31^\circ\) och \(44^\circ\).</p>',
               r'<p>I en triangel är två av sidorna 13,30 m och 9,86 m. Triangelns två vinklar som inte ligger mellan dessa sidor är \(31^\circ\) och \(44^\circ\).</p>')],
    # 4.288/4.523/4.848 och 4.289/4.837 hade samma text med olika figurer.
    '4.523': [(r'<p>Bestäm vinkeln \(v\).</p>', r'<p>Bestäm vinkeln \(v\) med hjälp av måtten i figuren.</p>')],
    '4.848': [(r'<p>Bestäm vinkeln \(v\).</p>', r'<p>Hur stor är vinkeln \(v\)?</p>')],
    '4.837': [(r'<p>Bestäm vinkeln \(v\) i triangeln.</p>', r'<p>Beräkna vinkeln \(v\) i triangeln.</p>')],
    '4.521': [(r'Hur långt är det rakt mellan personerna?', r'Hur långt är det fågelvägen mellan personerna?')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
