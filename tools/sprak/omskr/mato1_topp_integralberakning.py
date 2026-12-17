# Ma3c integralberakning, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (188 kort).
# Onödiga parenteser kring integranden ("\int_0^4 (\sqrt{x})\,dx"), dx utan tunt mellanrum, dubbla mellanslag,
# "graferna y = x och y = x²" → "linjen y = x och kurvan y = x²", "Grafen visar f(x) = …" → "Figuren visar
# grafen till …", funktioner utan namn ("Det gäller att f(1) = 2", "Funktionen definieras av"),
# "Man vet att", "Dessutom gäller", "Tabellen visar:", "Är formuleringen korrekt?", 3.35 skild från 3.29, "I = 4,5" → "I = 4{,}5".
AUTO = {
    '3.53': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.71': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.155': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.183': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.263': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.420': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.536': [(' y-axeln', ' \\(y\\)-axeln')],
    '3.778': [(' y-axeln', ' \\(y\\)-axeln')],
    '3.805': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.949': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1022': [(' x-axeln', ' \\(x\\)-axeln')],
    '3.1139': [(' x-axeln', ' \\(x\\)-axeln')],
    '5.07': [(' x-axeln', ' \\(x\\)-axeln')],
}
PAR = {
    '3.107': r'x^{2}', '3.127': r'3 x^{2}', '3.131': r'x \left(x^{2} - 2\right)', '3.135': r'\sqrt{x}', '3.632': r'\sqrt{x}',
    '3.139': r'x^{\frac{3}{2}}', '3.143': r'e^{x}', '3.627': r'e^{x}', '3.147': r'2^{x}', '3.629': r'2^{x}',
    '3.628': r'e^{2 x}', '3.630': r'\frac{1}{x^{2}}', '3.631': r'5',
}
DX = ['3.163', '3.179', '3.187', '3.191', '3.199', '3.462']
DUBBEL = ['3.827', '3.833', '3.847', '3.887', '3.958', '3.959', '3.991', '3.992', '3.993', '3.994', '3.1009']
MAN = {
    '3.35': [(r'<p>Beräkna arean av det markerade området.</p>', r'<p>Hur stor är arean av det markerade området?</p>')],
    '3.175': [(r'\frac1{\sqrt{x}}dx', r'\frac1{\sqrt{x}}\,dx')],
    '3.171': [(r'x^3dx=0', r'x^3\,dx=0'), (r'Är formuleringen korrekt? Motivera ditt svar.', r'Har Leo rätt? Motivera ditt svar.')],
    '3.179': [(r'<p>F är en primitiv funktion till f och \(F(2)=5\), \(F(7)=1\).', r'<p>Funktionen \(F\) är en primitiv funktion till \(f\), och \(F(2)=5\) och \(F(7)=1\).')],
    '3.187': [(r'Man vet att', r'Det gäller att'), (r'det finns minst ett \(0\le c\le4\) där', r'det finns minst ett tal \(c\) i intervallet \(0\le c\le4\) där')],
    '3.199': [(r'<p>En kontinuerlig funktion har', r'<p>För en kontinuerlig funktion \(f\) gäller att')],
    '3.53': [(r'<p>Grafen till \(f(x)=x-1\) visas nedan.</p>', r'<p>Figuren visar grafen till \(f(x)=x-1\).</p>')],
    '3.263': [(r'<p>Figuren visar \(f(x)=4-x^2\).</p>', r'<p>Figuren visar grafen till \(f(x)=4-x^2\).</p>')],
    '3.319': [(r'<p>Grafen visar \(f(x)=x + 2\).</p>', r'<p>Figuren visar grafen till \(f(x)=x + 2\).</p>')],
    '3.320': [(r'<p>Grafen visar \(f(x)=4 - x\).</p>', r'<p>Figuren visar grafen till \(f(x)=4 - x\).</p>')],
    '3.321': [(r'<p>Grafen visar \(f(x)=x^{2}\).</p>', r'<p>Figuren visar grafen till \(f(x)=x^{2}\).</p>')],
    '3.322': [(r'Dessutom gäller \(f(0)=3\).', r'Det gäller att \(f(0)=3\).')],
    '3.287': [(r'Tabellen visar:</p>', r'I tabellen visas några värden för \(F\).</p>')],
    '3.419': [(r'<p>Grafen visar funktionen \(f\). Definiera</p>', r'<p>Figuren visar grafen till funktionen \(f\). Funktionen \(A\) är</p>')],
    '3.470': [(r'B. \(I=4,5\)', r'B. \(I=4{,}5\)')],
    '3.475': [(r'<p>Funktionen</p><p>\[A(x)=\int_0^x(t^2+1)\,dt\]</p><p>är given. Bestäm', r'<p>För funktionen \(A\) gäller att</p><p>\[A(x)=\int_0^x(t^2+1)\,dt.\]</p><p>Bestäm')],
    '3.701': [(r'<p>Det gäller att \(f(1)=2\)', r'<p>För en funktion \(f\) gäller att \(f(1)=2\)')],
    '3.703': [(r'<p>Det gäller att \(f(a)=7\)', r'<p>För en funktion \(f\) gäller att \(f(a)=7\)')],
    '3.716': [(r'<p>Funktionen definieras av</p>', r'<p>Funktionen \(F\) är</p>')],
    '3.717': [(r'<p>Funktionen definieras av</p>', r'<p>För funktionen \(G\) gäller att</p>')],
    '3.814': [(r'Man vet att', r'Det gäller att')],
    '3.65': [(r'mellan graferna till \(y=2x\) och \(y=x^2\)', r'mellan linjen \(y=2x\) och kurvan \(y=x^2\)')],
    '3.167': [(r'mellan graferna till \(y=x+2\) och \(y=x^2\)', r'mellan linjen \(y=x+2\) och parabeln \(y=x^2\)')],
    '3.255': [(r'<p>Figuren visar graferna \(y=x+2\) och \(y=x^2\).</p>', r'<p>Figuren visar linjen \(y=x+2\) och kurvan \(y=x^2\).</p>'), (r'arean mellan graferna från', r'arean mellan linjen och kurvan från')],
    '3.537': [(r'mellan graferna \(y=x^2\) och \(y=2x+3\)', r'mellan kurvan \(y=x^2\) och linjen \(y=2x+3\)')],
    '3.539': [(r'mellan graferna \(y=e^{0{,}3x}\) och \(y=3x\)', r'mellan kurvan \(y=e^{0{,}3x}\) och linjen \(y=3x\)')],
    '3.590': [(r'mellan graferna \(y=e^{0{,}2x}\) och \(y=1\)', r'mellan kurvan \(y=e^{0{,}2x}\) och linjen \(y=1\)')],
    '3.646': [(r'mellan graferna \(y=x\) och \(y=x^2\)', r'mellan linjen \(y=x\) och kurvan \(y=x^2\)')],
    '3.1135': [(r'mellan graferna \(y=x\) och \(y=x^2\)', r'mellan linjen \(y=x\) och parabeln \(y=x^2\)')],
    '3.725': [(r'mellan graferna \(y=4-x^2\) och \(y=x+2\)', r'mellan kurvan \(y=4-x^2\) och linjen \(y=x+2\)')],
    '3.819': [(r'mellan graferna \(y=4\) och \(y=x^2\)', r'mellan linjen \(y=4\) och kurvan \(y=x^2\)')],
    '3.820': [(r'mellan graferna \(y=2x\) och \(y=x^2\)', r'mellan linjen \(y=2x\) och kurvan \(y=x^2\)')],
    '3.805': [(r'mellan grafen \(y=4x\),', r'mellan linjen \(y=4x\),')],
    '5.07': [(r'mellan grafen \(y=2x+1\),', r'mellan linjen \(y=2x+1\),')],
}
for uid, u in PAR.items():
    MAN.setdefault(uid, []).append(('(' + u + r')\,dx', u + r'\,dx'))
for uid in DX:
    MAN.setdefault(uid, []).append((r')dx', r')\,dx'))
for uid in DUBBEL:
    MAN.setdefault(uid, []).append((r'Beräkna  \(', r'Beräkna \('))

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
