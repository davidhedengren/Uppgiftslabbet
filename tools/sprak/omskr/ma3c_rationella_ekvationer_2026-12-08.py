"""Språkomskrivning Ma3c rationella_ekvationer (8 december 2026), omgång 24.

1.120, 1.123 och 1.126 började med ”Lös ekvationen och kontrollera att lösningen är tillåten:”, och 1.129 slutade med
”Värdet x = −1 är inte tillåtet.” Läraren skriver bara ”Lös ekvationen”, och kontrollen hör till lösningen. 1.153 och
1.207 hade ”som dessutom är tillåten” / ”exakt en tillåten reell lösning”. 1.492, 1.509, 1.510, 1.557 och 1.558 hade
”En (kostnads)modell ges av” utan sammanhang, och 1.256 hade ”Zooma”. 1.207 frågade efter ”vilket värde” fast facit
har två värden (a = −2 och a = −9/4). Svaren ändras inte.
"""

TIL = [('<p>Lös ekvationen och kontrollera att lösningen är tillåten:</p>', '<p>Lös ekvationen</p>')]
MOD = [('<p>En modell ges av', r'<p>För funktionen \(K\) gäller att')]

BYT = {
    '1.120': TIL, '1.123': TIL, '1.126': TIL,
    '1.129': [(r'Lös ekvationen \(\frac{3x}{x+1}=2\). Värdet \(x=-1\) är inte tillåtet.', r'Lös ekvationen \(\frac{3x}{x+1}=2\).')],
    '1.153': [('har exakt en reell lösning som dessutom är tillåten.', 'har exakt en lösning.')],
    '1.207': [(r'<p>För vilket reellt värde på \(a\) har ekvationen</p>', r'<p>För vilka värden på \(a\) har ekvationen</p>'),
              ('exakt en tillåten reell lösning?', 'exakt en lösning?')],
    '1.256': [(r'Zooma kring \(x=2\).', r'Undersök graferna nära \(x=2\).')],
    '1.492': [('<p>En kostnadsmodell ges av', r'<p>För funktionen \(K\) gäller att')],
    '1.509': MOD, '1.510': MOD, '1.557': MOD, '1.558': MOD,
}

KG = {}
