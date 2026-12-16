# Ma3c storsta_minsta, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (98 kort).
# x utan formelsättning ("x-värde", "x-koordinaten", "x-axeln"), "Bestäm största värdet" → "Bestäm det största
# värdet", "En kostnadsmodell är", "med definitionsintervallet …, bestäm", "grafen till f(x)".
# Fråga läraren: drillmallarna "f(x) = −(x − a)² + b, vilket är funktionens största värde?" och "Ange värdemängden
# till f(x) = −(x − a)² + b" finns i 5–6 nästan likadana exemplar vardera.
AUTO = {
    '3.333': [(' x-koordinat', ' \\(x\\)-koordinat')],
    '3.334': [(' x-koordinat', ' \\(x\\)-koordinat')],
    '3.648': [(' x-värde', ' \\(x\\)-värde')],
    '3.822': [(' x-värde', ' \\(x\\)-värde')],
    '3.845': [(' x-värde', ' \\(x\\)-värde')],
    '3.848': [(' x-värde', ' \\(x\\)-värde')],
    '3.867': [(' x-värde', ' \\(x\\)-värde')],
    '3.882': [(' x-värde', ' \\(x\\)-värde')],
    '3.893': [(' x-värde', ' \\(x\\)-värde')],
    '3.908': [(' x-värde', ' \\(x\\)-värde')],
    '3.919': [(' x-värde', ' \\(x\\)-värde')],
    '3.920': [(' x-värde', ' \\(x\\)-värde')],
    '3.934': [(' x-värde', ' \\(x\\)-värde')],
    '3.937': [(' x-värde', ' \\(x\\)-värde')],
    '3.1064': [(' x-värde', ' \\(x\\)-värde')],
    '3.1568': [(' x-värde', ' \\(x\\)-värde')],
    '3.1582': [(' x-axeln', ' \\(x\\)-axeln')],
}
MAN = {
    '3.121': [(r'<p>Bestäm största värdet av', r'<p>Bestäm det största värdet av')],
    '3.125': [(r'<p>Bestäm minsta värdet av', r'<p>Bestäm det minsta värdet av')],
    '3.141': [(r'<p>Bestäm största och minsta värde för', r'<p>Bestäm det största och det minsta värdet av')],
    '3.452': [(r'<p>En kostnadsmodell är</p>', r'<p>Kostnaden för att tillverka \(x\) enheter av en vara beskrivs av</p>')],
    '3.730': [(r'<p>För funktionen</p><p>\[f(x)=x^3-3x^2+2\]</p><p>med definitionsintervallet \(0\le x\le4\), bestäm funktionens minsta och största värde.</p>',
               r'<p>För funktionen \(f\) gäller att</p><p>\[f(x)=x^3-3x^2+2,\qquad 0\le x\le4.\]</p><p>Bestäm funktionens minsta och största värde.</p>')],
    '3.1330': [(r'<p>Figuren visar grafen till \(f(x)\) när', r'<p>Figuren visar grafen till \(f\) när')],
    '3.1561': [(r'<p>Varje funktion är antingen växande eller avtagande i hela intervallet.</p>', r'<p>Var och en av funktionerna är antingen växande eller avtagande i hela intervallet.</p>')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
