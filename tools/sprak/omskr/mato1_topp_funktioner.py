# Ma3c funktioner, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (117 kort).
# "Låt f(x) = …" och "För f(x) = …, förenkla" → "För funktionen f gäller att f(x) = …", "Grafen visar" och
# "Tabellen visar/hör till", "ges av", "Dessutom är", "Du vet att", funktioner utan namn ("En andragradsfunktion
# har …"), formler och variabler i löptext utan formelsättning (1.233, 1.274, 1.950–1.964), 1.32 skild från 1.27.
AUTO = {
    '1.222': [(' x-axeln', ' \\(x\\)-axeln')],
    '1.956': [(' x-värde', ' \\(x\\)-värde')],
    '1.964': [(' x-värde', ' \\(x\\)-värde')],
}
LAT_F = ['1.12', '1.17', '1.22', '1.1113', '1.1124', '1.1131', '1.1140']
FOR_F = ['1.231', '1.232']
MAN = {
    '1.07': [(r'<p>Grafen visar en tredjegradsfunktion \(f\).', r'<p>Figuren visar grafen till en tredjegradsfunktion \(f\).')],
    '1.179': [(r'<p>Grafen visar en funktion \(f\).</p>', r'<p>Figuren visar grafen till en funktion \(f\).</p>')],
    '1.229': [(r'<p>Grafen visar funktionen \(f\).</p>', r'<p>Figuren visar grafen till funktionen \(f\).</p>')],
    '1.230': [(r'<p>Grafen visar funktionen \(f\).</p>', r'<p>Figuren visar grafen till funktionen \(f\).</p>')],
    '1.32': [(r'<p>Figuren visar grafen till \(f\).</p>', r'<p>I figuren visas grafen till en funktion \(f\).</p>')],
    '1.161': [(r'<p>Tabellen visar några värden', r'<p>I tabellen visas några värden')],
    '1.191': [(r'<p>Tabellen visar funktionsvärden', r'<p>I tabellen visas funktionsvärden')],
    '1.1116': [(r'<p>Tabellen hör till \(p(t)=t^3-2\).', r'<p>I tabellen visas några värden för \(p(t)=t^3-2\).')],
    '1.72': [(r'<p>För en andragradsfunktion gäller \(f(1)=4\)', r'<p>För en andragradsfunktion \(f\) gäller att \(f(1)=4\)')],
    '1.77': [(r'Dessutom är \(f(0)=18\).', r'Det gäller också att \(f(0)=18\).')],
    '1.87': [(r'<p>En andragradsfunktion ges av \(f(x)=', r'<p>För andragradsfunktionen \(f\) gäller att \(f(x)=')],
    '1.97': [(r'<p>En andragradsfunktion ges av \(f(x)=', r'<p>För andragradsfunktionen \(f\) gäller att \(f(x)=')],
    '1.177': [(r'<p>Funktionerna \(f\) och \(g\) ges av \(f(x)=x^2-1\) och tabellen</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-1\). I tabellen visas några värden för funktionen \(g\).</p>')],
    '1.183': [(r'<p>Funktionerna \(f\) och \(g\) ges av', r'<p>För funktionerna \(f\) och \(g\) gäller att')],
    '1.185': [(r'Dessutom är \(f(2)=7\)', r'Det gäller också att \(f(2)=7\)')],
    '1.189': [(r'<p>En tredjegradsfunktion har nollställena', r'<p>En tredjegradsfunktion \(f\) har nollställena'), (r'Dessutom gäller \(f(0)=16\).', r'Det gäller också att \(f(0)=16\).')],
    '1.181': [(r'<p>En andragradsfunktion har symmetrilinjen', r'<p>En andragradsfunktion \(f\) har symmetrilinjen')],
    '1.222': [(r'<p>Figuren visar en polynomfunktion \(g\).</p>', r'<p>Figuren visar grafen till en polynomfunktion \(g\).</p>')],
    '1.233': [(r'<p>Bestäm a och b så att \(f(x)=ax^2+b\) uppfyller f(1) = 5 och f(3) = 17.</p>', r'<p>Bestäm \(a\) och \(b\) så att funktionen \(f(x)=ax^2+b\) uppfyller \(f(1)=5\) och \(f(3)=17\).</p>')],
    '1.253': [(r'<p>Rita \(f(x)=x^3-4x\).', r'<p>Rita grafen till \(f(x)=x^3-4x\).')],
    '1.274': [(r'beror på parametern a. Bestäm alla värden på a som', r'beror på parametern \(a\). Bestäm alla värden på \(a\) som')],
    '1.487': [(r'<p>En linjär funktion uppfyller', r'<p>En linjär funktion \(f\) uppfyller')],
    '1.950': [(r'är definierad för 0 ≤ x ≤ 4. En ny funktion är g(t) = f(t+1). Bestäm definitionsmängdens och värdemängdens undre och övre gränser för g.',
               r'är definierad för \(0\le x\le4\). En ny funktion är \(g(t)=f(t+1)\). Bestäm definitionsmängdens och värdemängdens undre och övre gränser för \(g\).')],
    '1.951': [(r'<p>Två funktioner ges av</p>', r'<p>Två funktioner är</p>')],
    '1.953': [(r'<p>Funktionen f är kontinuerlig och har värdemängden −2 ≤ f(x) ≤ 5. Funktionen g ges av g(x) = 3−2f(x). Bestäm det minsta och största värdet på g.</p>',
               r'<p>Funktionen \(f\) är kontinuerlig och har värdemängden \(-2\le f(x)\le5\). För funktionen \(g\) gäller att \(g(x)=3-2f(x)\). Bestäm det minsta och det största värdet för \(g\).</p>')],
    '1.954': [(r'med formeln f(x) = x²+1. Räcker tabellen för att veta att formeln gäller för alla reella x?', r'med formeln \(f(x)=x^2+1\). Räcker tabellen för att veta att formeln gäller för alla reella \(x\)?')],
    '1.955': [(r'<p>Portot P för ett paket med vikten m kg ges av</p>', r'<p>Portot \(P\) kronor för ett paket med vikten \(m\) kg är</p>')],
    '1.956': [(r'En av sidorna är x cm. För vilka x-värden', r'En av sidorna är \(x\) cm. För vilka \(x\)-värden')],
    '1.957': [(r'För alla reella x gäller f(x)+f(−x) = 8. Dessutom är f(1) = 7. Bestäm a och b.</p>', r'För alla reella \(x\) gäller att \(f(x)+f(-x)=8\). Det gäller också att \(f(1)=7\). Bestäm \(a\) och \(b\).</p>')],
    '1.960': [(r'<p>Grafen består av räta sträckor mellan de markerade punkterna. Funktionen är bara definierad för −2 ≤ x ≤ 4.</p><p>Vilket är det största värdet på k som gör att ekvationen f(x) = k har exakt tre olika lösningar?</p>',
               r'<p>Figuren visar grafen till en funktion \(f\). Grafen består av räta sträckor mellan de markerade punkterna, och funktionen är bara definierad för \(-2\le x\le4\).</p><p>Vilket är det största värdet på \(k\) som gör att ekvationen \(f(x)=k\) har exakt tre olika lösningar?</p>')],
    '1.963': [(r'<p>Linjen y = kx+1 ska ha exakt en gemensam punkt med parabeln y = x²+4x+5. Bestäm alla möjliga värden på k.</p><p>Figuren visar parabeln och P = (0, 1), som alla linjerna går genom.</p>',
               r'<p>Linjen \(y=kx+1\) ska ha exakt en gemensam punkt med parabeln \(y=x^2+4x+5\). Bestäm alla möjliga värden på \(k\).</p><p>Figuren visar parabeln och punkten \(P=(0,\,1)\), som alla linjerna går genom.</p>')],
    '1.964': [(r'<p>Funktionerna är \(f(x)=\sqrt{x+1}\) och g(x) = 2−x.', r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=\sqrt{x+1}\) och \(g(x)=2-x\).')],
    '1.1101': [(r'<p>För funktionen \(g(t)=5-3t\), förenkla', r'<p>För funktionen \(g\) gäller att \(g(t)=5-3t\). Förenkla')],
    '1.1102': [(r'<p>Låt \(p(x)=x^2+x-2\).', r'<p>För polynomet \(p\) gäller att \(p(x)=x^2+x-2\).')],
    '1.1103': [(r'<p>För \(f(x)=x^2-4x+1\), förenkla', r'<p>För funktionen \(f\) gäller att \(f(x)=x^2-4x+1\). Förenkla')],
    '1.1109': [(r'<p>För \(f(x)=3x^2+x\) har Alva', r'<p>För funktionen \(f(x)=3x^2+x\) har Alva')],
    '1.1110': [(r'<p>En andragradsfunktion har ändringskvoten', r'<p>En andragradsfunktion \(f\) har ändringskvoten'), (r'Dessutom är \(f(1)=2\).', r'Det gäller också att \(f(1)=2\).')],
    '1.1114': [(r'<p>En funktion uppfyller', r'<p>En funktion \(f\) uppfyller'), (r'Du vet att \(f(-1)=4\).', r'Det gäller också att \(f(-1)=4\).')],
    '1.1117': [(r'<p>Låt \(f(x)=x^2-1\) och \(g(x)=3x+1\).', r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^2-1\) och \(g(x)=3x+1\).')],
    '1.1120': [(r'<p>Du vet att \(f(-2)=5\)', r'<p>För en funktion \(f\) gäller att \(f(-2)=5\)')],
    '1.1122': [(r'<p>För \(p(x)=3x^2-2x+1\) ligger', r'<p>För polynomet \(p(x)=3x^2-2x+1\) ligger')],
    '1.1126': [(r'<p>För \(f(x)=2x^2-3x\) mäts', r'<p>För funktionen \(f(x)=2x^2-3x\) mäts')],
    '1.1130': [(r'<p>För \(g(t)=7-2t\) gäller det att förenkla \(g(t+h)-g(t)\).</p>', r'<p>För funktionen \(g\) gäller att \(g(t)=7-2t\). Förenkla \(g(t+h)-g(t)\).</p>')],
    '1.1135': [(r'<p>Polynomet \(p(x)=x^2+4x+7\) är givet.', r'<p>För polynomet \(p\) gäller att \(p(x)=x^2+4x+7\).')],
    '1.1142': [(r'<p>För \(g(x)=2x^2-x+4\), förenkla', r'<p>För funktionen \(g\) gäller att \(g(x)=2x^2-x+4\). Förenkla')],
}
for uid in LAT_F:
    MAN.setdefault(uid, []).append((r'<p>Låt \(f(x)=', r'<p>För funktionen \(f\) gäller att \(f(x)='))
for uid in FOR_F:
    MAN.setdefault(uid, []).extend([(r'<p>För funktionen \(f(x)=', r'<p>För funktionen \(f\) gäller att \(f(x)='), (r'\), bestäm</p>', r'\). Bestäm</p>')])

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
