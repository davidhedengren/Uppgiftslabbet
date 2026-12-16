# Ma3c derivata_potens, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (142 kort).
# "Funktionen … går genom punkten" (det är grafen), "tangent till y=…" utan "kurvan", "Funktionerna är …",
# "horisontell tangent i x=2", "x-axeln" utan formelsättning, "Identifiera felet", "Efterfrågan beskrivs av",
# och ett sammanhangslöst föremål (2.1545 blir en hockeypuck som bromsas, farten 3 m/s efter 1 s).
# Noterat, inte ändrat: mallserien 2.62/2.66/2.70/2.74/2.78 (samma polynom, bara två koefficienter byts)
# och de fyra "Derivera. Endast svar krävs."-korten 2.14–2.26; nya tal kräver nya facit – fråga läraren.
KURVAN = {
    '2.1227': (r'En tangent till \(y=\sqrt{x}\)', r'En tangent till kurvan \(y=\sqrt{x}\)'),
    '2.1552': (r'Tangenten till \(y=\dfrac1x\)', r'Tangenten till kurvan \(y=\dfrac1x\)'),
    '2.1553': (r'tangenten till \(y=\sqrt{x}\)', r'tangenten till kurvan \(y=\sqrt{x}\)'),
    '2.1557': (r'tangenten till \(y=\sqrt{x}\)', r'tangenten till kurvan \(y=\sqrt{x}\)'),
    '2.1561': (r'Tangenten till \(y=\sqrt{x}\)', r'Tangenten till kurvan \(y=\sqrt{x}\)'),
    '2.1895': (r'tangenten till \(y=\dfrac1x\)', r'tangenten till kurvan \(y=\dfrac1x\)'),
    '2.1903': (r'tangenten till \(y=x^2+\dfrac3x\)', r'tangenten till kurvan \(y=x^2+\dfrac3x\)'),
    '2.1904': (r'Tangenten till \(y=\dfrac{10}{x}\)', r'Tangenten till kurvan \(y=\dfrac{10}{x}\)'),
    '2.1912': (r'En tangent till \(y=\dfrac1x\)', r'En tangent till kurvan \(y=\dfrac1x\)'),
    '2.1918': (r'Tangenten till \(y=\dfrac7x\)', r'Tangenten till kurvan \(y=\dfrac7x\)'),
}
R = {i: {'ers': [p]} for i, p in KURVAN.items()}
R.update({
    '2.190': {'ers': [(r'Identifiera felet och ge rätt derivata.', r'Vad har Hugo gjort för fel, och vilken är den rätta derivatan?')]},
    '2.812': {'ers': [(r'på x-axeln', r'på \(x\)-axeln')]},
    '2.1222': {'ers': [(r'Tangentens lutning i \(x=8\) är 16 gånger så stor som lutningen i \(x=2\).',
                        r'Tangentens lutning i punkten där \(x=8\) är 16 gånger så stor som i punkten där \(x=2\).')]},
    '2.1223': {'ers': [(r'Funktionen \(f(x)=a\sqrt{x}+\frac b x\) går genom punkten', r'Grafen till \(f(x)=a\sqrt{x}+\frac b x\) går genom punkten')]},
    '2.1224': {'ers': [(r'har en horisontell tangent i \(x=2\)', r'har en horisontell tangent där \(x=2\)')]},
    '2.1233': {'ers': [(r'Efterfrågan beskrivs av \(D(p)=120000p^{-1{,}5}\), där \(p\) är priset i kronor.',
                        r'Efterfrågan på en vara är \(D(p)=120000p^{-1{,}5}\) sålda exemplar när priset är \(p\) kronor.')]},
    '2.1234': {'ers': [(r'Två funktioner är \(f(x)=\sqrt{x}-2/x\) och \(g(x)=\sqrt{x}+3/x\) där \(x\gt0\).',
                        r'För funktionerna \(f\) och \(g\) gäller att \(f(x)=\sqrt{x}-2/x\) och \(g(x)=\sqrt{x}+3/x\), där \(x\gt0\).')]},
    '2.1239': {'ers': [(r'Funktionerna är \(f(x)=x^3\) och \(g(x)=-\frac{3}{x}\), där \(x\ne0\).',
                        r'För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^3\) och \(g(x)=-\frac{3}{x}\), där \(x\ne0\).')]},
    '2.1240': {'ers': [(r'En tangent till \(f(x)=1/x\) dras', r'En tangent till kurvan \(y=1/x\) dras')]},
    '2.1545': {'ers': [(r'Ett föremål har efter \(t\) sekunder rört sig sträckan \(s(t)=6\sqrt{t}\) m.',
                        r'En hockeypuck glider på isen och bromsas in. Efter \(t\) sekunder har den glidit \(s(t)=6\sqrt{t}\) m.')]},
    '2.1564': {'ers': [(r'<p>Funktionerna är \(f(x)=4\sqrt{x}\) och \(g(x)=-\dfrac{16}{x}\), där \(x\gt0\).</p>',
                        r'<p>Graferna till \(f(x)=4\sqrt{x}\) och \(g(x)=-\dfrac{16}{x}\), där \(x\gt0\), ritas i samma koordinatsystem.</p>')]},
    '2.1921': {'ers': [(r'För \(f(x)=x^n\), där \(n\gt0\), dras tangenten i punkten \((1,\,1)\).', r'Tangenten till kurvan \(y=x^n\), där \(n\gt0\), dras i punkten \((1,\,1)\).')]},
})
