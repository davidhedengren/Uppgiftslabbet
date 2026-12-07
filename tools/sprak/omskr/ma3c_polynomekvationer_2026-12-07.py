"""Ma3c polynomekvationer, språkgenomläsning 2026-12-07 (agent/MA3_POLYNOMEKVATIONER_2026-12-07.md).

Jämfört med NP Ma3c och lärarens prov (”Lös ekvationen”, ”För funktionen f gäller att”): kolon efter ”Lös
ekvationen”, ”ges av”, ”beror på parametern … för ett godtyckligt reellt a”, ”Undersök … när parametern k varierar”,
en uppmaning att använda GeoGebra och svarsinstruktioner om decimaler i uppgiftstexten (de flyttas till
kgInstruktion). Bara uppgiftstexten ändras, aldrig facit eller svar.

  python tools/sprak/byt_falt.py mato1 tools/sprak/omskr/ma3c_polynomekvationer_2026-12-07.py [--skriv]
"""

BYT = {
    '1.11': [('<p>Lös ekvationen algebraiskt:</p>', '<p>Lös ekvationen algebraiskt.</p>')],
    '1.119': [('<p>Lös ekvationen:</p>', '<p>Lös ekvationen</p>')],
    '1.122': [('<p>Lös ekvationen:</p>', '<p>Lös ekvationen</p>')],
    '1.128': [('<p>Lös genom gruppering:</p>', '<p>Lös ekvationen genom att gruppera termerna två och två.</p>')],
    '1.131': [(r'<p>Lös med substitutionen \(u=x^2\):</p>', r'<p>Lös ekvationen. Sätt till exempel \(u=x^2\).</p>')],
    '1.218': [('<p>Två andragradsfunktioner ges av</p>', r'<p>För andragradsfunktionerna \(f\) och \(g\) gäller att</p>')],
    '1.244': [(' Ange svar med tre decimaler.', '')],
    '1.245': [(' Ange svar med tre decimaler.', '')],
    '1.247': [('Bestäm deras skärningspunkter med två decimaler.', 'Bestäm koordinaterna för grafernas skärningspunkter.')],
    '1.248': [(r'<p>Undersök funktionen \(q(x)=x^2+kx+9\) när parametern \(k\) varierar. Bestäm de två värden på \(k\) för vilka grafen precis tangerar \(x\)-axeln.</p>',
               r'<p>Bestäm de två värden på \(k\) som gör att grafen till \(q(x)=x^2+kx+9\) tangerar \(x\)-axeln.</p>')],
    '1.527': [(r'<p>Polynomet \(P(x)=x^2-2ax+a^2\) beror på parametern \(a\). Hur många olika reella nollställen har \(P\) för ett godtyckligt reellt \(a\)?</p>',
               r'<p>Hur många olika nollställen har polynomet \(P(x)=x^2-2ax+a^2\), oavsett vilket värde konstanten \(a\) har?</p>')],
    '1.564': [(r'<p>Ekvationen \((x-2)(x+2)=0\) har en positiv lösning. Vilken?</p>',
               r'<p>Ekvationen \((x-2)(x+2)=0\) har en positiv och en negativ lösning. Vilken är den positiva?</p>')],
    '1.910': [(r'<p>Funktionerna \(f\) och \(g\) ges av \(f(x)=x^3-3x^2\) och \(g(x)=4x-12\). Bestäm exakt de tre x-koordinater där graferna skär varandra.</p>',
               r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^3-3x^2\) och \(g(x)=4x-12\). Graferna skär varandra i tre punkter. Bestäm punkternas x-koordinater exakt.</p>')],
    '1.911': [(' Du får använda GeoGebra för ekvationen.', '')],
    '1.912': [(r'Polynomet \(p\) ges av \(p(x)=(x-a)(x+2)(x-4)\).', r'För polynomet \(p\) gäller att \(p(x)=(x-a)(x+2)(x-4)\).')],
    '1.541': [(r'<p>Polynomet \(P(x)=x^2-8x+12\) har två heltalsnollställen. Bestäm det största nollstället.</p>',
               r'<p>Polynomet \(P(x)=x^2-8x+12\) har två nollställen. Bestäm det största av dem.</p>')],
}
KG = {'1.244': {'': 'Svara med tre decimaler.'}, '1.245': {'': 'Svara med tre decimaler.'},
      '1.247': {'': 'Svara med två decimaler.'}}
