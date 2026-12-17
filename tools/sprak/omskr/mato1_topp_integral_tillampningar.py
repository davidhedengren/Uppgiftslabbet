# Ma3c integral_tillampningar, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (155 kort);
# sammanhangen är redan realistiska. "Grafen visar/motsvarar" i början av meningen (12 kort), t, x och D
# utan formelsättning, olikheter som 0≤t≤6 i löptext, dx/dt utan tunt mellanrum, "r = 0,2" → "0{,}2",
# t odefinierad i 3.18 och 3.24, "Flödet av vatten beskrivs av", "Om Q(0) = 10, bestäm".
AUTO = {
}
MAN = {
    '3.18': [(r'<p>Flödet av vatten beskrivs av</p>', r'<p>Vattenflödet genom en ledning beskrivs av</p>'),
             (r'där \(q\) mäts i m³/min.', r'där \(q\) mäts i m³/min och \(t\) är tiden i minuter.')],
    '3.24': [(r'<p>Flödet av läkemedelslösning beskrivs av</p>', r'<p>Flödet av läkemedelslösning i ett dropp beskrivs av</p>'),
             (r'där \(q\) mäts i ml/min.', r'där \(q\) mäts i ml/min och \(t\) är tiden i minuter.')],
    '3.54': [(r'\int_{15}^{45}r(t)dt', r'\int_{15}^{45}r(t)\,dt')],
    '3.156': [(r'där x är körd sträcka i mil. Ställ upp en integral som ger bränsleåtgången efter D mil.', r'där \(x\) är körd sträcka i mil. Ställ upp en integral som ger bränsleåtgången efter \(D\) mil.')],
    '3.160': [(r'mellan grafen och t-axeln', r'mellan grafen och \(t\)-axeln')],
    '3.172': [(r'\(\int_0^6v(t)dt\), trots att v(t) är negativ', r'\(\int_0^6v(t)\,dt\), trots att \(v(t)\) är negativ')],
    '3.196': [(r'maximal körsträcka D och', r'maximal körsträcka \(D\) och')],
    '3.200': [(r'\int_0^{10}r(t)dt=0', r'\int_0^{10}r(t)\,dt=0')],
    '3.256': [(r'<p>Grafen visar förändringshastigheten', r'<p>Figuren visar grafen till förändringshastigheten'),
              (r'<p>Om \(Q(0)=10\), bestäm \(Q(6)\).</p>', r'<p>Det gäller att \(Q(0)=10\). Bestäm \(Q(6)\).</p>')],
    '3.292': [(r'<p>Grafen visar förändringshastigheten \(Q^{\prime}(t)\) i enheten kg/min.</p>', r'<p>Figuren visar grafen till förändringshastigheten \(Q^{\prime}(t)\) i kg/min.</p>')],
    '3.329': [(r'<p>Vattnet strömmar in', r'<p>Vatten strömmar in')],
    '3.487': [(r'\(r=0,2\) m och \(r=1,0\) m', r'\(r=0{,}2\) m och \(r=1{,}0\) m')],
    '3.488': [(r'Vid t=1 s är hastigheten 5 m/s. Bestäm sträckan mellan t=1 s och t=4 s.', r'Vid \(t=1\) s är hastigheten 5 m/s. Bestäm sträckan mellan \(t=1\) s och \(t=4\) s.')],
    '3.495': [(r'under 0≤t≤6.', r'under \(0\le t\le6\).')],
    '3.497': [(r'för 0≤t≤5.', r'för \(0\le t\le5\).')],
    '3.499': [(r'<p>Ett föremåls acceleration visas i grafen.', r'<p>Figuren visar ett föremåls acceleration.')],
    '3.541': [(r'Grafen visar hastigheten.', r'Figuren visar robotens hastighet.')],
    '3.542': [(r'<p>Grafen visar vattenflödet', r'<p>Figuren visar vattenflödet')],
    '3.543': [(r'<p>Grafen visar en maskins effekt. Bestäm energin som utvecklas under de första 7 sekunderna om effekten anges i kW.</p>', r'<p>Figuren visar en maskins effekt i kW. Bestäm energin som utvecklas under de första 7 sekunderna.</p>')],
    '3.544': [(r'<p>Grafen visar en cyklists hastighet.', r'<p>Figuren visar en cyklists hastighet.')],
    '3.545': [(r'<p>Grafen visar inflödet', r'<p>Figuren visar inflödet')],
    '3.556': [(r'<p>Grafen visar hastigheten', r'<p>Figuren visar hastigheten')],
    '3.647': [(r'<p>Grafen visar nettoflödet', r'<p>Figuren visar nettoflödet')],
    '3.729': [(r'där x är sträckan i mil', r'där \(x\) är sträckan i mil')],
    '3.731': [(r'där t är tiden i sekunder', r'där \(t\) är tiden i sekunder')],
    '3.735': [(r'vid tiden t minuter', r'vid tiden \(t\) minuter')],
    '3.785': [(r'<p>Grafen visar en förändringshastighet', r'<p>Figuren visar en förändringshastighet')],
    '3.789': [(r'<p>Grafen motsvarar nettoflödet', r'<p>Figuren visar grafen till nettoflödet')],
}

R = {}
for uid in list(AUTO) + [u for u in MAN if u not in AUTO]:
    R[uid] = {'ers': MAN.get(uid, []) + AUTO.get(uid, [])}
