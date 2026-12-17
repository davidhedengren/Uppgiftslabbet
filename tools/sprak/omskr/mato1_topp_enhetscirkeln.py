# Ma3c enhetscirkeln, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (98 kort);
# språket är redan i gott skick. Decimalkomma i formler ("0,8" → "0{,}8"), koordinater "(0,64;0,77)", x och y formelsatta.
AUTO = {
    '4.575': [(' x-koordinat', ' \\(x\\)-koordinat'), (' y-koordinat', ' \\(y\\)-koordinat')],
}
MAN = {
    '4.91': [(r'\(\sin v=0,8\)', r'\(\sin v=0{,}8\)')],
    '4.427': [(r'\(\sin v=0,8\)', r'\(\sin v=0{,}8\)')],
    '4.174': [(r'\(\cos v=0,6\)', r'\(\cos v=0{,}6\)')],
    '4.422': [(r'\((0,64;0,77)\)', r'\((0{,}64;\ 0{,}77)\)')],
    '4.423': [(r'\((0,64;0,77)\)', r'\((0{,}64;\ 0{,}77)\)')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
