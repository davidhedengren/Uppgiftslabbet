# Ma3c geometriska_summor, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (102 kort); sammanhangen
# (sparande, studsande boll, läkemedel, klor, låtar) är redan realistiska. Kvoten heter k som i resten av området.
AUTO = {
}
MAN = {
    '4.440': [(r'Bestäm kvoten \(q\).', r'Bestäm kvoten \(k\).')],
    '4.75': [(r'<p>Hur stor är summan av de fem första maxhöjderna efter studsar?</p>', r'<p>Hur stor är summan av bollens maxhöjder efter de fem första studsarna?</p>')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
