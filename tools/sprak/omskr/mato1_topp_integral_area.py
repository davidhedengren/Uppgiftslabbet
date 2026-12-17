# Ma3c integral_area, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (76 kort).
# Integralregler med funktioner som aldrig nämns ("Du vet att ∫ f(x) dx = …", "Det är känt att"), "Grafen visar",
# "Funktionen f ligger under x-axeln" → "Grafen till f ligger …", "Dessutom är/gäller", "För f(x) = x − 2, beräkna",
# dubbla mellanslag, f utan formelsättning, "Inuti rektangeln finns grafen y = x".
AUTO = {
    '3.87': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.251': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.430': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.473': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.478': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.479': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1073': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1128': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1129': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1130': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1131': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1132': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1133': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1136': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1137': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1142': [(' x-axeln', ' \\(x\\)-axeln')],
    '5.13': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1252': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1256': [(' x-axeln', ' \\(x\\)-axeln')],
}
EN_F = r'För en funktion \(f\) gäller att'
FG = r'För funktionerna \(f\) och \(g\) gäller att'
DUBBEL = ['3.830', '3.831', '3.968', '3.1071']
MAN = {
    '3.87': [(r'<p>För \(f(x)=x-2\), beräkna</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=x-2\). Beräkna</p>')],
    '3.429': [(r'<p>Det är känt att</p>', '<p>' + EN_F + '</p>')],
    '3.476': [(r'<p>Det är känt att</p>', '<p>' + EN_F + '</p>')],
    '3.472': [(r'<p>Grafen till en icke-negativ funktion består', r'<p>Grafen till en icke-negativ funktion \(f\) består')],
    '3.473': [(r'<p>Dessutom är</p>', r'<p>Det gäller också att</p>')],
    '3.477': [(r'<p>För en kontinuerlig funktion \(f\) gäller</p>', r'<p>För en kontinuerlig funktion \(f\) gäller att</p>')],
    '3.478': [(r'<p>Grafen visar \(f(x)=x^3-4x\)', r'<p>Figuren visar grafen till \(f(x)=x^3-4x\)')],
    '3.479': [(r'<p>Grafen visar \(f(x)=x^2-4\)', r'<p>Figuren visar grafen till \(f(x)=x^2-4\)')],
    '3.552': [(r'<p>Grafen visar en icke-negativ funktion', r'<p>Figuren visar grafen till en icke-negativ funktion')],
    '3.642': [(r'<p>Grafen visar en funktion \(f\).', r'<p>Figuren visar grafen till en funktion \(f\).')],
    '3.591': [(r'<p>Du vet att</p>', r'<p>Det gäller att</p>')],
    '3.1068': [(r'<p>Du vet att \(', '<p>' + EN_F + r' \(')],
    '3.1069': [(r'<p>Du vet att \(', '<p>' + EN_F + r' \(')],
    '3.1120': [(r'<p>Du vet att</p>', '<p>' + EN_F + '</p>')],
    '3.1121': [(r'<p>Du vet att \(', '<p>' + EN_F + r' \(')],
    '3.1122': [(r'<p>Du vet att</p>', '<p>' + FG + '</p>')],
    '3.1123': [(r'<p>Du vet att</p>', '<p>' + EN_F + '</p>')],
    '3.1126': [(r'<p>Du vet att \(', '<p>' + EN_F + r' \(')],
    '3.713': [(r'<p>Det gäller att</p>', '<p>' + FG + '</p>')],
    '3.1140': [(r'<p>Det gäller att</p>', '<p>' + FG + '</p>')],
    '3.1127': [(r'<p>Det gäller att \(f(x)\ge0\)', '<p>' + EN_F + r' \(f(x)\ge0\)')],
    '3.732': [(r'<p>Grafen till f bildar', r'<p>Grafen till \(f\) bildar')],
    '3.762': [(r'<p>Funktionen \(f(x)=-0{,}75x^2+3\) ligger i rektangeln', r'<p>Grafen till \(f(x)=-0{,}75x^2+3\) ligger i rektangeln')],
    '3.1142': [(r'<p>Funktionen \(f\) ligger under', r'<p>Grafen till funktionen \(f\) ligger under')],
    '3.1138': [(r'Inuti rektangeln finns grafen \(y=x\). Bestäm arean av den del av rektangeln som ligger ovanför grafen.', r'Linjen \(y=x\) delar rektangeln i två delar. Bestäm arean av den del av rektangeln som ligger ovanför linjen.')],
    '3.1600': [(r'Dessutom gäller</p>', r'Det gäller också att</p>')],
    '3.1254': [(r'\right)dx', r'\right)\,dx')],
}
for uid in DUBBEL:
    MAN.setdefault(uid, []).append((r'Beräkna  \(', r'Beräkna \('))

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
