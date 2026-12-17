# Ma3c trig_ekvationer, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (96 kort); språket och
# sammanhangen (pariserhjul, vindkraftverk, cykelventil, boj, hamndjup) är redan i gott skick. 4.900: "öppen vinkeln v".
AUTO = {
}
MAN = {
    '4.900': [(r'När dörren är öppen vinkeln \(v\) är ytterkanten', r'När dörren står öppen i vinkeln \(v\) är ytterkanten')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
