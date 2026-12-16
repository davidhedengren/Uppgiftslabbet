# Ma3c deriveringsregler, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (143 kort).
# 15 kort med omvänd ordföljd "För f(x)=…, bestäm f'(a)." får tre växlande läroboksformer. Övrigt: "ges av",
# "Grafen visar f(x)=…", "Bestäm värdet." utan innehåll (2.210), "För polynomfunktionen gäller", "Funktionen kan
# skrivas", "För x≠0 gäller". I drillserien 2.285–2.300 ("Bestäm f'(x) då …") växlar varannan till "Derivera".
OMVAND = [
    ('2.30', r'2 x^{3} - 5 x', '2'), ('2.34', r'x^{4} - 2 x^{2}', '-1'), ('2.38', r'3 x^{2} + 4 x - 1', '3'),
    ('2.132', r'x \left(3 x^{2} - 2\right)', '2'), ('2.137', r'x^{2} \left(x^{2} - 4\right)', '1'),
    ('2.142', r'2 x^{5} + x', '-1'), ('2.147', r'x \left(5 x - 3\right)', '4'), ('2.152', r'x \left(x^{2} + 6\right)', '0'),
    ('2.157', r'\sqrt{x}', '4'), ('2.162', r'x^{\frac{3}{2}}', '4'), ('2.167', r'\frac{1}{x}', '2'),
    ('2.172', r'3 x + \frac{2}{x^{2}}', '1'), ('2.177', r'5 x^{3} - 7', '-2'), ('2.184', r'x^{5/2}-5x^{1/2}', '4'),
    ('2.222', r'3\sqrt{x}-\frac{x}{2}', '9'),
]
FORMER = [
    r'<p>Bestäm \(f^{\prime}(%s)\) för \(f(x)=%s\).</p>',
    r'<p>För funktionen \(f\) gäller att \(f(x)=%s\).</p><p>Beräkna \(f^{\prime}(%s)\).</p>',
    r'<p>Beräkna \(f^{\prime}(%s)\) när \(f(x)=%s\).</p>',
]
R = {}
for n, (i, x, a) in enumerate(OMVAND):
    gam = r'<p>För \(f(x)=%s\), bestäm \(f^{\prime}(%s)\).</p>' % (x, a)
    form = FORMER[n % 3]
    ny = form % ((x, a) if n % 3 == 1 else (a, x))
    R[i] = {'ers': [(gam, ny)]}
for i in ['2.286', '2.288', '2.290', '2.292', '2.294', '2.296', '2.298', '2.300']:
    R[i] = {'ers': [(r'<p>Bestäm \(f^{\prime}(x)\) då</p>', r'<p>Derivera</p>')]}
R.update({
    '2.210': {'ers': [(r'<p>Bestäm värdet.</p><p>a) Om', r'<p>a) Om'),
                      (r'<p>Bestäm värdet.</p><div class="spel-en-del">', r'<div class="spel-en-del">'),
                      (r'Om \(f(x)=x^3+x^2-7\), bestäm \(f^{\prime}(1)\)', r'Bestäm \(f^{\prime}(1)\) om \(f(x)=x^3+x^2-7\)'),
                      (r'Om \(g(x)=3\sqrt{x}\), bestäm \(g^{\prime}(4)\)', r'Bestäm \(g^{\prime}(4)\) om \(g(x)=3\sqrt{x}\)'),
                      (r'Om \(h(x)=2/x^2\), bestäm \(h^{\prime}(1)\)', r'Bestäm \(h^{\prime}(1)\) om \(h(x)=2/x^2\)')]},
    '2.306': {'ers': [(r'För \(x\ne0\) gäller \(f(x)=\frac{2x^4+6x^2}{x^2}\).', r'För funktionen \(f\) gäller att \(f(x)=\frac{2x^4+6x^2}{x^2}\), där \(x\ne0\).')]},
    '2.557': {'ers': [(r'<p>För polynomfunktionen gäller</p>', r'<p>För funktionen \(f\) gäller att</p>')]},
    '2.623': {'ers': [(r'Funktionerna \(f\) och \(g\) ges av \(f(x)=x^2+7\) och \(g(x)=x^2-4\).', r'För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^2+7\) och \(g(x)=x^2-4\).')]},
    '2.1169': {'ers': [(r'Funktionerna \(f\) och \(g\) ges av \(f(x)=x^2\) och \(g(x)=x^2+4\).', r'För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^2\) och \(g(x)=x^2+4\).')]},
    '2.761': {'ers': [(r"Funktionen kan skrivas \(f(x)=3x^2+3x^2\). Bestäm \(f'(1)\).",
                       r"För funktionen \(f\) gäller att \(f(x)=3x^2+3x^2\). Förenkla och bestäm \(f'(1)\).")]},
    '2.1166': {'ers': [(r'Grafen visar \(f(x)=-3x+5\).', r'Figuren visar grafen till \(f(x)=-3x+5\).')]},
    '2.1172': {'ers': [(r'<p>Rektangeln har sidorna', r'<p>Rektangeln i figuren har sidorna')]},
})
