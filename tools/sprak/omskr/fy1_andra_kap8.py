# Fy1 kapitel 8 (elläran), andra språkgenomläsningen (2026-12-04, användaren: ”börja med fysik 1”).
# Stilguiden i agent/SPRAKOMSKRIVNING_INSTRUKTION.md, avsnittet ”Korpusjämförelse … (2026-12-04)”: flytet är det
# viktigaste; upprepade mallmeningar, meningar som börjar med ett tal och parentesbeteckningar skrivs om.
# Facit, svar och ID:n ändras inte. Logg: agent/FY1_SPRAK_ANDRA_2026-12-04.md
R = {
    # strom: samma mall ”Genom en ledning går den konstanta strömmen …” i fem uppgifter
    '8.83': {'ers': [
        (r'Genom en ledning går den konstanta strömmen 0,8 A under 180 s.',
         r'Motorn i en dammsugarrobot drar den konstanta strömmen 0,8 A under 180 s.'),
        (r'Hur stor laddning passerar ledningen?', r'Hur stor laddning passerar genom motorn?'),
        (r'Hur många elektroner passerar ledningen under den tiden?', r'Hur många elektroner passerar genom motorn under den tiden?')]},
    '8.110': {'ers': [
        (r'Genom en ledning går den konstanta strömmen 0,35 A under 120 s.',
         r'En cykellampa lyser i 120 s, och strömmen genom den är 0,35 A.'),
        (r'Hur stor laddning passerar ledningen?', r'Hur stor laddning passerar genom lampan?'),
        (r'Hur många elektroner passerar ledningen under den tiden?', r'Hur många elektroner passerar genom lampan under den tiden?')]},
    '8.197': {'ers': [(r'<p>Genom en ledning går den konstanta strömmen 0,90 A under 150 s.</p><p>Hur stor laddning passerar?</p>',
                       r'<p>En mobilladdare ger den konstanta strömmen 0,90 A under 150 s.</p><p>Hur stor laddning passerar genom laddsladden?</p>')]},
    '8.199': {'ers': [(r'<p>Genom en ledning går den konstanta strömmen 0,60 A under 210 s.</p><p>Hur stor laddning passerar?</p>',
                       r'<p>En leksaksbil kör i 210 s, och motorn drar då den konstanta strömmen 0,60 A.</p><p>Hur stor laddning har passerat genom motorn?</p>')]},
    '8.26': {'ers': [(r'<p>Hur stor är strömmen i kabeln?</p>', r'<p>Beräkna strömmen i kabeln.</p>')]},
    '8.466': {'ers': [(r'<p>Hur stor är medelströmmen?</p>', r'<p>Beräkna medelströmmen.</p>')]},
    '8.86': {'ers': [
        (r'Hur kopplar man in en amperemeter? Förklara med ord.', r'Hur kopplar man in en amperemeter?'),
        (r'Hur kopplar man in en voltmeter för att mäta spänningen över motståndet?', r'Hur kopplar man in en voltmeter?')]},
    '8.464': {'ers': [(r'1 200 natriumjoner (+e) passerar ett cellmembran på 3,7 µs. Hur stor ström motsvarar det?',
                       r'Genom ett cellmembran passerar 1 200 natriumjoner med laddningen +e på 3,7 µs. Hur stor ström motsvarar det?')]},
    '8.471': {'ers': [(r'<p>\(9{,}5\cdot10^{10}\) elektroner färdas runt en cirkulär bana',
                       r'<p>I en ringaccelerator färdas \(9{,}5\cdot10^{10}\) elektroner runt en cirkulär bana')]},
}
