"""Ma3c algebra med polynom, språkgenomläsning 2026-12-07 (agent/MA3_ALGEBRA_POLYNOM_2026-12-07.md).

NP Ma3c och lärarens prov skriver ”Förenkla så långt som möjligt” och ”Utveckla och förenkla” följt direkt av
uttrycket, utan kolon. Banken hade kolon i nio kort, ”Förenkla polynomuttrycket:”, ”ges av” och två par nästan
likadana kort (1.537/1.555 och 1.542/1.556) som här får olika formuleringar. Mängdträningskorten 1.1004–1.1011 står
kvar med flit. Bara uppgiftstexten ändras, aldrig facit eller svar.

  python tools/sprak/byt_falt.py mato1 tools/sprak/omskr/ma3c_algebra_polynom_2026-12-07.py [--skriv]
"""

BYT = {
    '1.16': [('<p>Förenkla polynomuttrycket:</p>', '<p>Förenkla så långt som möjligt.</p>')],
    '1.101': [('<p>Förenkla uttrycket:</p>', '<p>Förenkla</p>')],
    '1.104': [('<p>Förenkla uttrycket:</p>', '<p>Förenkla så långt som möjligt.</p>')],
    '1.107': [('<p>Utveckla och förenkla:</p>', '<p>Utveckla och förenkla</p>')],
    '1.110': [('<p>Utveckla och förenkla:</p>', '<p>Multiplicera ut parenteserna och förenkla.</p>')],
    '1.439': [('<p>Förenkla uttrycket:</p>', '<p>Förenkla</p>')],
    '1.443': [('<p>Förenkla så långt som möjligt:</p>', '<p>Förenkla så långt som möjligt.</p>')],
    '1.444': [('<p>Förenkla så långt som möjligt:</p>', '<p>Förenkla så långt som möjligt.</p>')],
    '1.446': [('<p>Förenkla så långt som möjligt:</p>', '<p>Förenkla så långt som möjligt.</p>')],
    '1.555': [(r'<p>Förenkla \(4x+2x-2\). Vilken koefficient får \(x\) i det förenklade uttrycket?</p>',
               r'<p>Uttrycket \(4x+2x-2\) skrivs så enkelt som möjligt. Vilket tal står då framför \(x\)?</p>')],
    '1.556': [(r'<p>Förenkla \(3(x+2)-2x\). Vilken koefficient får \(x\) i det förenklade uttrycket?</p>',
               r'<p>Multiplicera in och förenkla \(3(x+2)-2x\). Vilken koefficient har \(x\)-termen?</p>')],
    '1.860': [(r'<p>Polynomet \(p\) ges av \(p(x)=2x^3-x^2+4\). Beräkna \(p(-2)\).</p>',
               r'<p>För polynomet \(p\) gäller att \(p(x)=2x^3-x^2+4\). Beräkna \(p(-2)\).</p>')],
}

KG = {}
