"""Språkomskrivning Ma2 andragradsfunktion_graf (8 december 2026), omgång 3 i den löpande Ma2-påfyllnaden.

2.310 började passivt: ”Grafen till en andragradsfunktion visas.” 2.694 hade frågorna före figuren. Svaren ändras
inte.
"""

FRAGOR = r'<p>a) Bestäm funktionens nollställen.<br>b) Bestäm symmetrilinjens ekvation.<br>c) Bestäm minimipunkten.</p>'

BYT = {
    '2.310': [('Grafen till en andragradsfunktion visas.', 'Figuren visar grafen till en andragradsfunktion.')],
    '2.694': [(r'<p>Grafen visar funktionen \(f\).</p>' + FRAGOR + '<span', r'<p>Grafen visar funktionen \(f\).</p><span'),
              ('</svg></span>', '</svg></span>' + FRAGOR)],
}
