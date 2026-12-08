"""Språkomskrivning Ma3c derivata_a_x (8 december 2026), omgång 15.

Avrundningskrav i uppgiftstexten (”Bestäm k med tre decimaler.”, ”Avrunda k till …”) flyttas till kgInstruktion i
2.04, 2.28, 2.32, 2.36, 2.40, 2.503 och 2.824. 2.04 tappar ”alltså”, och 2.154 skrivs som en vanlig uppgift med
villkoret a > 1 i en bisats. Svaren ändras inte.
"""

TRE = [(r' Bestäm \(k\) med tre decimaler.</p>', r' Bestäm \(k\).</p>')]

BYT = {
    '2.04': [(r', alltså på formen \(N(t)=150e^{kt}\), och bestäm \(k\) med fyra decimaler.</p>',
              r' på formen \(N(t)=150e^{kt}\), och bestäm \(k\).</p>')],
    '2.154': [(r'<p>Bestäm \(a&gt;1\) om \(f(x)=a^x\) och \(f^{\prime}(0)=\ln4\).</p>',
               r'<p>För funktionen \(f(x)=a^x\), där \(a\gt1\), gäller att \(f^{\prime}(0)=\ln4\).</p><p>Bestäm \(a\).</p>')],
    '2.503': [(r' Bestäm \(k\) med fyra decimaler.</p>', r' Bestäm \(k\).</p>')],
    '2.824': [(r' Avrunda \(k\) till tre decimaler och \(x\) till två decimaler.</p>', '</p>')],
}
for _id in ('2.28', '2.32', '2.36', '2.40'):
    BYT[_id] = TRE

KG = {
    '2.04': {'': 'Ange k i c) med fyra decimaler.'},
    '2.28': {'': 'Avrunda till tre decimaler.'},
    '2.32': {'': 'Avrunda till tre decimaler.'},
    '2.36': {'': 'Avrunda till tre decimaler.'},
    '2.40': {'': 'Avrunda till tre decimaler.'},
    '2.503': {'': 'Avrunda till fyra decimaler.'},
    '2.824': {'': 'Avrunda k till tre decimaler och x till två decimaler.'},
}
