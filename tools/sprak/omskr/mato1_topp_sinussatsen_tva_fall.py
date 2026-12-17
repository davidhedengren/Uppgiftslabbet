# Ma3c sinussatsen_tva_fall, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (80 kort);
# språket och sammanhangen (fyr, radar, mobilmast, segel, räls) är redan i gott skick. Punkter formelsatta.
AUTO = {
}
MAN = {
    '4.502': [(r'de två möjliga lägena för hörnet B.', r'de två möjliga lägena för hörnet \(B\).')],
    '4.505': [(r'är höjden från C mot strålen.', r'är avståndet från \(C\) till strålen från \(A\).')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
