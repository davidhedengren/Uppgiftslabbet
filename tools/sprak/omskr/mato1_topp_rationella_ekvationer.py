# Ma3c rationella_ekvationer, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (90 kort);
# sammanhangen (resor, pumpar, kostnader) är redan realistiska. x utan formelsättning, "För R(x) = …, bestäm",
# "Figuren visar y = 6/x" → "Figuren visar graferna till …", "Tabellen visar", "Ekvationen … har en konstant a"
# → "I ekvationen … är a en konstant", "Rita funktionerna", "Lös \(…\)" → "Lös ekvationen".
AUTO = {
    '1.212': [(' x-värde', ' \\(x\\)-värde')],
    '1.214': [(' x-värde', ' \\(x\\)-värde')],
}
MAN = {
    '1.88': [(r'för alla x där båda leden', r'för alla \(x\) där båda leden')],
    '1.212': [(r'för alla x där båda leden', r'för alla \(x\) där båda leden')],
    '1.147': [(r'för nästan alla x.', r'för nästan alla \(x\).')],
    '1.138': [(r'<p>För \(R(x)=\frac{2x+1}{x-3}\), bestäm \(a\)', r'<p>För funktionen \(R\) gäller att \(R(x)=\frac{2x+1}{x-3}\). Bestäm \(a\)')],
    '1.150': [(r'<p>Lös \(\frac{x}{x-1}', r'<p>Lös ekvationen \(\frac{x}{x-1}')],
    '1.256': [(r'<p>Rita funktionerna', r'<p>Rita graferna till funktionerna')],
    '1.933': [(r'<p>Figuren visar \(y=6/x\) och \(y=2\).', r'<p>Figuren visar graferna till \(y=6/x\) och \(y=2\).')],
    '1.934': [(r'Tabellen visar hela kostnaden', r'I tabellen visas hela kostnaden')],
    '1.1492': [(r'<p>Ekvationen \(\dfrac{x+a}{x-4}=3\) har en konstant \(a\).</p>', r'<p>I ekvationen \(\dfrac{x+a}{x-4}=3\) är \(a\) en konstant.</p>')],
    '1.1495': [(r'<p>Ekvationen \(\dfrac{k}{x}=x-2\) har en konstant \(k\).</p>', r'<p>I ekvationen \(\dfrac{k}{x}=x-2\) är \(k\) en konstant.</p>')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
