# Ma3c problemlosning_derivata, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (83 kort).
# x och a utan formelsättning, "För funktionerna (f(x) = …), bestäm …", modeller utan sammanhang
# ("En intäktsmodell är", "En kostnadsmodell är", "Temperaturen modelleras av"), "Kurvan är y = …",
# en mening som börjar med en formel, och "vid x = …" → "i punkten där x = …". Facit och tal oförändrade.
AUTO = {
    '2.530': [(' x-värde', ' \\(x\\)-värde')],
    '2.531': [(' x-värde', ' \\(x\\)-värde')],
    '3.728': [(' x-axeln', ' \\(x\\)-axeln')],
    '2.576': [(' x-värde', ' \\(x\\)-värde')],
}
MAN = {
    '2.530': [(r'<p>För funktionerna gäller</p>', r'<p>För funktionerna \(f\) och \(g\) gäller att</p>'), (r'Bestäm de värden på x där', r'Bestäm de värden på \(x\) där')],
    '2.531': [(r'<p>Bestäm de värden på x för vilka', r'<p>Bestäm de värden på \(x\) för vilka')],
    '2.576': [(r'<p>För funktionerna \(f(x)=12x^2\) och \(g(x)=x^3-27x\), bestäm de x-värden där graferna har samma lutning.</p>',
               r'<p>Bestäm de \(x\)-värden där graferna till \(f(x)=12x^2\) och \(g(x)=x^3-27x\) har samma lutning.</p>')],
    '3.728': [(r'<p>Bestäm a så att', r'<p>Bestäm \(a\) så att')],
    '3.650': [(r'<p>Temperaturen modelleras av \(T(t)=20+6t-0{,}5t^2\) °C.', r'<p>Temperaturen i ett växthus modelleras av \(T(t)=20+6t-0{,}5t^2\) °C, där \(t\) är tiden i timmar.')],
    '3.651': [(r'<p>En intäktsmodell är \(R(x)=100x-0{,}5x^2\) kronor.', r'<p>Intäkten när ett företag säljer \(x\) enheter av en vara är \(R(x)=100x-0{,}5x^2\) kronor.')],
    '3.652': [(r'modelleras av \(V(t)=50+12t-0{,}8t^2\) liter.', r'modelleras av \(V(t)=50+12t-0{,}8t^2\) liter, där \(t\) mäts i minuter.')],
    '3.654': [(r'<p>En kostnadsmodell är \(C(x)=0{,}02x^3-1{,}2x^2+30x+500\).', r'<p>Kostnaden i kronor för att tillverka \(x\) enheter av en vara är \(C(x)=0{,}02x^3-1{,}2x^2+30x+500\).')],
    '3.1248': [(r'<p>Kurvan är \(y=x^2-2x\). Tangenterna i punkterna där \(x=3\) och \(x=-1\) skär varandra.', r'<p>Tangenterna till kurvan \(y=x^2-2x\) i punkterna där \(x=3\) och \(x=-1\) skär varandra.')],
    '3.1444': [(r'<p>\(f(x)\) är antalet liter bensin som en bil har förbrukat när den har kört \(x\) mil.</p>', r'<p>En bil har förbrukat \(f(x)\) liter bensin när den har kört \(x\) mil.</p>')],
    '2.776': [(r'riktningskoefficient vid \(x=-1\).', r'riktningskoefficient i punkten där \(x=-1\).')],
    '2.777': [(r'riktningskoefficient vid \(x=1\).', r'riktningskoefficient i punkten där \(x=1\).')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
