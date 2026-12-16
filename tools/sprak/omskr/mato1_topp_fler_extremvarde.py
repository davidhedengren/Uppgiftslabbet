# Ma3c fler_extremvarde, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (94 kort);
# tillämpningarna är redan i gott skick. "Grafen visar" i början av meningen, modeller där en variabel saknar
# betydelse (t, x), "Två modeller ges av", "i x = 5" → "där x = 5", "För f(x) = … gäller".
AUTO = {
}
MAN = {
    '3.165': [(r'<p>En bolls höjd modelleras av \(h(t)=-5t^2+18t+1{,}5\).', r'<p>En bolls höjd modelleras av \(h(t)=-5t^2+18t+1{,}5\), där \(h\) mäts i meter och \(t\) i sekunder.')],
    '3.379': [(r'modelleras under en period av \(H(t)=-0{,}1t^2+2t+4\).', r'modelleras under en period av \(H(t)=-0{,}1t^2+2t+4\), där \(t\) är tiden i veckor.')],
    '3.382': [(r'<p>Ljudnivån beskrivs av', r'<p>Ljudnivån i en lokal beskrivs av')],
    '3.453': [(r'<p>Vinsten från en produkt modelleras av \(V(x)=-0{,}5x^2+60x-500\).</p>', r'<p>Vinsten från en produkt modelleras av \(V(x)=-0{,}5x^2+60x-500\), där \(x\) är antalet sålda enheter.</p>')],
    '3.797': [(r'<p>Höjden för en boll modelleras av \(h(t)=-(t-3)^2+10\) meter.', r'<p>Höjden för en boll modelleras av \(h(t)=-(t-3)^2+10\) meter, där \(t\) är tiden i sekunder.')],
    '3.821': [(r'<p>Två modeller ges av', r'<p>Två modeller är')],
    '3.1498': [(r'<p>Grafen visar vinsten', r'<p>Figuren visar vinsten')],
    '3.1507': [(r'<p>Grafen visar kostnaden', r'<p>Figuren visar kostnaden')],
    '3.1499': [(r'<p>Derivatan \(f^{\prime}(x)\) byter tecken från positiv till negativ när \(x=3\).</p>', r'<p>Derivatan till funktionen \(f\) byter tecken från positiv till negativ där \(x=3\).</p>')],
    '3.1503': [(r'<p>Vad har grafen till \(f\) i \(x=5\)?</p>', r'<p>Vad har grafen till \(f\) i punkten där \(x=5\)?</p>')],
    '3.1518': [(r'<p>För \(f(x)=x^3\) gäller att', r'<p>För funktionen \(f(x)=x^3\) gäller att'), (r'en extrempunkt i \(x=0\)?', r'en extrempunkt där \(x=0\)?')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
