# Ma2 kapitel 1, andra språkgenomläsningen (2026-12-04, användarbeslut: Ma2 först, ett område i taget).
# Förmågorna för samma uppgifter står i tools/fixtures/matematik-formagor-2026-12-04.json.
# Logg: agent/SPRAK_FORMAGOR_ANDRA_2026-12-04.md
R = {
    # multiplicera_parenteser
    '1.83': {'ers': [(r'<strong>Endast svar.</strong>', r'<strong>Endast svar krävs.</strong>')]},
    '1.1004': {'ers': [(r'När du utvecklar \((x+5)(x-3)\), vilken blir x-termen?',
                        r'Vilken \(x\)-term får du när du utvecklar \((x+5)(x-3)\)?')]},
    '1.1007': {'ers': [(r'Skriv rabattens area (i m²) som ett förenklat polynom.',
                        r'Skriv rabattens area som ett förenklat polynom.')]},
    '1.1092': {'ers': [(r'som ett förenklat polynom (i m²).', r'som ett förenklat polynom.')]},
    '1.1100': {'ers': [(r'Teckna ramens area (bara ramen) som ett förenklat polynom.',
                        r'Teckna ett förenklat polynom för arean av bara ramen, utan tavlan.')]},
}
R.update({
    # konjugatregeln
    '1.338': {'ers': [(r'<p>Beräkna utan miniräknare</p>', r'<p>Beräkna utan räknare</p>')]},
    '1.339': {'ers': [(r'Bestäm de två primtalen utan miniräknare.', r'Bestäm de två primtalen utan räknare.')]},
    '1.1115': {'ers': [(r'utan miniräknare med hjälp av konjugatregeln.', r'utan räknare med hjälp av konjugatregeln.')]},
    '1.1117': {'ers': [(r'\(2026^2-2024^2\) utan miniräknare.', r'\(2026^2-2024^2\) utan räknare.')]},
    '1.1219': {'ers': [(r'Hur kan du snabbt räkna ut \(1{,}1\cdot0{,}9\) med konjugatregeln? Ange produkten.',
                        r'Beräkna \(1{,}1\cdot0{,}9\) med hjälp av konjugatregeln.')]},
    '1.333': {'ers': [(r'Bestäm båda lösningarna. Ange först lösningen med det största \(x\)-värdet.',
                       r'Bestäm båda lösningarna.')],
              'kg': 'Skriv först lösningen med det största \\(x\\)-värdet.'},
})
R.update({
    # rata_linjens_ekvation
    '1.66': {'ers': [(r'<strong>Endast svar.</strong>', r'<strong>Endast svar krävs.</strong>')]},
    '1.58': {'ers': [(r'Bestäm alla möjliga värden på \(k\). Motivera.</p>', r'Bestäm alla möjliga värden på \(k\). Motivera ditt svar.</p>')]},
    '1.1083': {'ers': [(r'på linjen \(y=2x-1\)?</p>', r'på linjen \(y=2x-1\)? Motivera ditt svar.</p>')]},
})
R.update({
    # bestamma_linjara_funktioner
    '1.1071': {'ers': [(r'För funktionen \(f\) gäller \(f(1)=7\) och \(f(4)=1\). Funktionen är linjär. Ta fram ett uttryck för \(f(x)\).',
                        r'För den linjära funktionen \(f\) gäller att \(f(1)=7\) och \(f(4)=1\). Bestäm \(f(x)\).')]},
    '1.138': {'ers': [(r'b) Vilket abonnemang är billigast om man ringer mer än så? Motivera.</p>',
                       r'b) Vilket abonnemang är billigast om man ringer mer än så? Motivera ditt svar.</p>')]},
    '1.1067': {'ers': [(r'Priset är ett linjärt samband med sträckan.', r'Priset beror linjärt på sträckan.')]},
})
R.update({
    # linjara_representationer
    '1.123': {'ers': [(r'och ange funktionens formel. Motivera.</p>', r'och ange funktionens formel. Motivera ditt svar.</p>')]},
    '1.232': {'ers': [(r'<p>Funktionen \(f\) är linjär.</p>', r'<p>Tabellen visar några värden för den linjära funktionen \(f\).</p>')]},
    '1.1058': {'ers': [(r'Tabellen visar hur y beror av x. Sambandet är linjärt.', r'Tabellen visar hur \(y\) beror på \(x\). Sambandet är linjärt.'),
                       (r'Bestäm en formel för y.', r'Bestäm en formel för \(y\).')]},
    '1.1238': {'ers': [(r'hur många timmar brinner det sammanlagt?', r'hur många timmar brinner det totalt?')]},
    '1.1240': {'ers': [(r'Funktionen \(g\) är \(g(x)=x+1\).', r'Funktionen \(g\) ges av \(g(x)=x+1\).')]},
})
R.update({
    # kvadreringsreglerna
    '1.222': {'ers': [(r'<strong>Endast svar.</strong>', r'<strong>Endast svar krävs.</strong>')]},
    '1.1021': {'ers': [(r'Beräkna \(31^2\) utan miniräknare.', r'Beräkna \(31^2\) utan räknare.')]},
    '1.1022': {'ers': [(r'\(49\cdot51\) utan miniräknare', r'\(49\cdot51\) utan räknare')]},
    '1.1023': {'ers': [(r'Beräkna \(19^2\) utan miniräknare.', r'Beräkna \(19^2\) utan räknare.')]},
    '1.1106': {'ers': [(r'\(1001^2\) utan miniräknare', r'\(1001^2\) utan räknare')]},
})
R.update({
    # linjara_ekvationssystem
    '1.198': {'ers': [(r'<p>Har Maja rätt? Motivera.</p>', r'<p>Har Maja rätt? Motivera ditt svar.</p>')]},
    '1.936': {'ers': [(r'en lösning till systemet?</p>', r'en lösning till systemet? Motivera ditt svar.</p>')]},
    '1.937': {'ers': [(r'en lösning till systemet?</p>', r'en lösning till systemet? Motivera ditt svar.</p>')]},
    '1.946': {'ers': [(r'<p>Bestäm x och y så att', r'<p>Bestäm \(x\) och \(y\) så att')]},
    '1.1194': {'ers': [(r'<p>Vilka värden på x och y uppfyller', r'<p>Vilka värden på \(x\) och \(y\) uppfyller')]},
    '1.1195': {'ers': [(r'Om man tar femdubbla det första talet och drar bort det andra får man 23.',
                        r'Fem gånger det första talet minus det andra talet är 23.')]},
})
R.update({
    # substitutionsmetoden
    '1.60': {'ers': [(r'avgör sedan om systemet har någon annan lösning.</p>', r'avgör sedan om systemet har någon annan lösning. Motivera ditt svar.</p>')]},
    '1.318': {'ers': [(r'Bestäm k.</p>', r'Bestäm \(k\).</p>')]},
    '1.320': {'ers': [(r'saknar lösning för alla värden på b utom ett. För vilket värde på b har',
                       r'saknar lösning för alla värden på \(b\) utom ett. För vilket värde på \(b\) har')]},
    '1.904': {'ers': [(r'när hon sätter in y = 2x i den andra ekvationen?', r'när hon sätter in \(y=2x\) i den andra ekvationen?')]},
    '1.905': {'ers': [(r'<p>Bestäm x i lösningen till systemet.</p>', r'<p>Bestäm \(x\) i lösningen till systemet.</p>')]},
    '1.909': {'ers': [(r'<p>Vilket värde har y?</p>', r'<p>Vilket värde har \(y\)?</p>')]},
    '1.911': {'ers': [(r'<p>Vad blir y när du löser ut y ur ekvationen', r'<p>Vad blir \(y\) när du löser ut \(y\) ur ekvationen')]},
    '1.913': {'ers': [(r'<p>Bestäm den punkt (x, y) som uppfyller båda ekvationerna. Använd substitution.</p>',
                       r'<p>Bestäm den punkt \((x,y)\) som uppfyller båda ekvationerna. Använd substitutionsmetoden.</p>')]},
    '1.915': {'ers': [(r'<p>Bestäm a.</p>', r'<p>Bestäm \(a\).</p>')]},
    '1.916': {'ers': [(r'en lösning till systemet?</p>', r'en lösning till systemet? Motivera ditt svar.</p>')]},
    '1.1210': {'ers': [(r'<p>Bestäm x-koordinaterna för', r'<p>Bestäm \(x\)-koordinaterna för')]},
})
R.update({
    # additionsmetoden
    '1.145': {'ers': [(r'<p>Betrakta systemet</p>', r'<p>Ahmed och Sara ska lösa systemet</p>')]},
    '1.920': {'ers': [(r'<p>Vilka värden på x och y gör att', r'<p>Vilka värden på \(x\) och \(y\) gör att')]},
    '1.923': {'ers': [(r'för att x ska försvinna när', r'för att \(x\) ska försvinna när')]},
    '1.926': {'ers': [(r'<p>Eliminera y genom att addera', r'<p>Eliminera \(y\) genom att addera')]},
    '1.930': {'ers': [(r'för att y ska försvinna när', r'för att \(y\) ska försvinna när')]},
    '1.933': {'ers': [(r'<p>Hitta talen x och y som uppfyller båda villkoren.</p>', r'<p>Bestäm \(x\) och \(y\) så att båda ekvationerna stämmer.</p>')]},
    '1.935': {'ers': [(r'<p>Summan av två tal x och y är 0, och skillnaden x − y är 6.</p>', r'<p>Summan av två tal \(x\) och \(y\) är 0, och skillnaden \(x-y\) är 6.</p>'),
                      (r'<p>Bestäm x och y.</p>', r'<p>Bestäm \(x\) och \(y\).</p>')]},
})
R.update({
    # grafisk_losning_ekvationssystem
    '1.225': {'ers': [(r'skärningspunkten har y-koordinaten 82. Bestäm \(k\) utan att läsa av x-koordinaten från grafen.',
                       r'skärningspunkten har \(y\)-koordinaten 82. Bestäm \(k\) utan att läsa av \(x\)-koordinaten från grafen.')]},
    '1.992': {'ers': [(r'<p>Stämmer avläsningen?</p>', r'<p>Stämmer avläsningen? Motivera ditt svar.</p>')]},
    '1.1179': {'ers': [(r'Bestäm x-koordinaten exakt.', r'Bestäm \(x\)-koordinaten exakt.')]},
    '1.1181': {'ers': [(r'tillsammans med x-axeln en triangel.', r'tillsammans med \(x\)-axeln en triangel.')]},
    '1.1232': {'ers': [(r'i en punkt på x-axeln.', r'i en punkt på \(x\)-axeln.')]},
})
R.update({
    # speciella_ekvationssystem
    '1.89': {'ers': [(r'<p>Betrakta ekvationssystemet</p>', r'<p>Ekvationssystemet nedan innehåller konstanten \(a\).</p>')]},
    '1.323': {'ers': [(r'<p>För vilket värde på a saknar systemet', r'<p>För vilket värde på \(a\) saknar systemet')]},
    '1.324': {'ers': [(r'Vilket värde har c?</p>', r'Vilket värde har \(c\)?</p>')]},
    '1.693': {'ers': [(r'Kan man bestämma priset på ett äpple?</p>', r'Kan man bestämma priset på ett äpple? Motivera ditt svar.</p>')]},
    '1.1163': {'ers': [(r'men olika m-värden.', r'men olika \(m\)-värden.')]},
})
R.update({
    # ekvationssystem_tre_obekanta
    '1.131': {'ers': [(r'<p>Betrakta systemet</p>', r'<p>Ekvationssystemet nedan innehåller konstanten \(c\).</p>')]},
    '1.272': {'ers': [(r'<p>Lös systemet med algebraisk metod.</p>', r'<p>Lös systemet algebraiskt.</p>')]},
    '1.972': {'ers': [(r'en lösning till systemet?</p>', r'en lösning till systemet? Motivera ditt svar.</p>')]},
    '1.973': {'ers': [(r'en lösning till systemet?</p>', r'en lösning till systemet? Motivera ditt svar.</p>')]},
    '1.976': {'ers': [(r'<p>Bestäm z i lösningen till systemet.</p>', r'<p>Bestäm \(z\) i lösningen till systemet.</p>')]},
    '1.979': {'ers': [(r'<p>Tre tal a, b och c har summan 24. Talet b är 8, och c är 4 större än a. Bestäm a och c.</p>',
                       r'<p>Tre tal \(a\), \(b\) och \(c\) har summan 24. Talet \(b\) är 8, och \(c\) är 4 större än \(a\). Bestäm \(a\) och \(c\).</p>')]},
    '1.1183': {'ers': [(r'<p>I systemet nedan är x och z kända. Bestäm y.</p>', r'<p>I systemet nedan är \(x\) och \(z\) kända. Bestäm \(y\).</p>')]},
})
R.update({
    # ekvationssystem_tillampningar
    '1.38': {'ers': [(r'fortfarande ska vara 18 liter? Motivera.</p>', r'fortfarande ska vara 18 liter? Motivera ditt svar.</p>')]},
    '1.951': {'ers': [(r'Låt x vara antalet vuxenbiljetter och y antalet barnbiljetter.', r'Låt \(x\) vara antalet vuxenbiljetter och \(y\) antalet barnbiljetter.')]},
    '1.960': {'ers': [(r'Kostnaden y kr för x besök ges av', r'Kostnaden \(y\) kr för \(x\) besök ges av')]},
    '1.963': {'ers': [(r'månadskostnaden y kr för två mobilabonnemang när man använder x GB data.', r'månadskostnaden \(y\) kr för två mobilabonnemang när man använder \(x\) GB data.')]},
    '1.966': {'ers': [(r'Vad betyder x?</p>', r'Vad betyder \(x\)?</p>')]},
})
R.update({
    # faktorisering
    '1.280': {'ers': [(r'<strong>Endast svar.</strong>', r'<strong>Endast svar krävs.</strong>')]},
    '1.307': {'ers': [(r'Lös uppgiften utan miniräknare.</p>', r'Lös uppgiften utan räknare.</p>')]},
    '1.1040': {'ers': [(r'genom att bryta ut x.</p>', r'genom att bryta ut \(x\).</p>')]},
    '1.1045': {'ers': [(r'utan miniräknare genom att faktorisera', r'utan räknare genom att faktorisera')]},
    '1.1131': {'ers': [(r'\(3\cdot17^2-3\cdot13^2\) utan miniräknare.', r'\(3\cdot17^2-3\cdot13^2\) utan räknare.')]},
})
