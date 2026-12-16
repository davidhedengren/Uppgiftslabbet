# Ma3c deriverbarhet, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (91 kort).
# "deriverbar i x = 1" → "deriverbar där x = 1" (15 kort, så som resten av området redan skriver),
# "Grafen/Tabellen visar" i början av meningen, "Figuren visar f(x) = …" → "Figuren visar grafen till …",
# "Du vet att", "Funktionen f är f(x) = …", f och x utan formelsättning i 3.1191.
AUTO = {
}
I_X = ['3.1143', '3.1160', '3.1161', '3.1163', '3.1164', '3.1192', '3.1193', '3.1269', '3.1285', '3.1287',
       '3.1392', '3.1395', '3.1397', '3.1399', '3.1400']
MAN = {
    '3.1160': [(r'<p>Figuren visar \(f(x)=|x|\).', r'<p>Figuren visar grafen till \(f(x)=|x|\).')],
    '3.1164': [(r'<p>Figuren visar \(f(x)=\sqrt[3]{x}\).', r'<p>Figuren visar grafen till \(f(x)=\sqrt[3]{x}\).')],
    '3.1190': [(r'<p>Grafen visar en bils hastighet', r'<p>Figuren visar en bils hastighet')],
    '3.1191': [(r'<p>Tabellen visar vilket värde', r'<p>I tabellen visas vilket värde'),
               (r'Funktionen f är kontinuerlig vid x = 1.', r'Funktionen \(f\) är kontinuerlig där \(x=1\).')],
    '3.1207': [(r'<p>Grafen visar vattennivån', r'<p>Figuren visar vattennivån')],
    '3.1208': [(r'<p>Grafen består av två räta sträckor. Bestäm', r'<p>Figuren visar grafen till \(f\), som består av två räta sträckor. Bestäm')],
    '3.1209': [(r"<p>Du vet att \(f'(3)=-4\).", r"<p>För en funktion \(f\) gäller att \(f'(3)=-4\).")],
    '3.1214': [(r'<p>För \(f(x)=|x|\) beräknar Sami', r'<p>För funktionen \(f(x)=|x|\) beräknar Sami')],
    '3.1281': [(r'<p>Grafen visar portot', r'<p>Figuren visar portot')],
    '3.1282': [(r'Grafen visar sträckan \(s(t)\) km', r'Figuren visar sträckan \(s(t)\) km')],
    '3.1283': [(r'<p>Grafen visar temperaturen', r'<p>Figuren visar temperaturen')],
    '3.1382': [(r'<p>Grafen visar sträckan', r'<p>Figuren visar sträckan')],
    '3.1383': [(r'<p>Funktionen \(f\) är \(f(x)=x^2\) för', r'<p>För funktionen \(f\) gäller att \(f(x)=x^2\) för')],
    '3.1386': [(r'<p>Tabellen visar differenskvoten', r'<p>I tabellen visas differenskvoten')],
    '3.1387': [(r'Grafen visar vattennivån \(h(t)\) cm', r'Figuren visar vattennivån \(h(t)\) cm')],
}
for uid in I_X:
    MAN.setdefault(uid, []).append((r' i \(x=', r' där \(x='))

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
