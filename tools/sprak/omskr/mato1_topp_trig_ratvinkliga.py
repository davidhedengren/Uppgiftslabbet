# Ma3c trig_ratvinkliga, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (103 kort); sammanhangen
# (ramp, stege, fyr, drake, rulltrappa, linbana) är redan realistiska. Punkter formelsatta, "Tornets topp syns",
# "Vajern bildar 52°".
AUTO = {
}
MAN = {
    '4.491': [(r'<p>Från punkten A ser man', r'<p>Från punkten \(A\) ser man'), (r'Från punkten B, som ligger', r'Från punkten \(B\), som ligger')],
    '4.981': [(r'Från punkten A syns ballongen', r'Från punkten \(A\) syns ballongen'), (r'till punkten B, där', r'till punkten \(B\), där')],
    '4.102': [(r'<p>Tornets topp syns under höjdvinkeln 38° från en punkt på marken 30 m från tornet. Bestäm tornets höjd.</p>',
               r'<p>Från en punkt på marken 30 m från ett torn syns tornets topp under höjdvinkeln 38°. Bestäm tornets höjd.</p>')],
    '4.118': [(r'Vajern bildar 52° med marken.', r'Vajern bildar vinkeln 52° med marken.')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
