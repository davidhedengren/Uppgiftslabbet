# Ma3c rationella_uttryck, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (77 kort).
# T, v och x utan formelsättning, "x-värden", punkt efter displayformler som saknade den (9 kort; 1.424 är låst av ma3-rationella-uttryck-2026-12-07), "Man vet att".
AUTO = {
    '1.530': [(' x-värde', ' \\(x\\)-värde')],
    '1.913': [(' x-värde', ' \\(x\\)-värde')],
    '1.915': [(' x-värde', ' \\(x\\)-värde')],
    '1.972': [(' x-värde', ' \\(x\\)-värde')],
}
PUNKT = ['1.1273', '1.1276', '1.1278', '1.1284', '1.1289', '1.425', '1.426', '1.427', '1.428']
MAN = {
    '1.73': [(r'Restiden T mäts i timmar och farten v i km/h.', r'Restiden \(T\) mäts i timmar och farten \(v\) i km/h.')],
    '1.78': [(r'Tiden T mäts i sekunder och överföringshastigheten v i MB/s.', r'Tiden \(T\) mäts i sekunder och överföringshastigheten \(v\) i MB/s.')],
    '1.916': [(r'reella x utom', r'reella \(x\) utom')],
    '1.1300': [(r'Man vet att \(f(0)=-1\)', r'Det gäller också att \(f(0)=-1\)')],
}
for uid in PUNKT:
    MAN.setdefault(uid, []).append((r'}\]</p>', r'}.\]</p>'))

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
