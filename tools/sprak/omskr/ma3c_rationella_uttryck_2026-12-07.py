"""Ma3c rationella uttryck, språkgenomläsning 2026-12-07 (agent/MA3_RATIONELLA_UTTRYCK_2026-12-07.md).

Felrapporten för Ma3 1.28 (2026-12-02) gav formuleringen ”Ange för vilka x uttrycket inte är definierat.” i ett eget
stycke efter uttrycket. Banken hade fortfarande ”Det rationella uttrycket är (x+1)/(x−4). Bestäm summan av alla
reella x-värden för vilka …” (1.424–1.428), ”Undersök funktionen … när parametern a varierar” (1.257), ett kort utan
fråga (1.491) och ”gör … odefinierat” (1.913). Summafrågorna står kvar där svaret är en summa, men med uttrycket i
ett eget stycke. Bara uppgiftstexten ändras, aldrig facit eller svar.

  python tools/sprak/byt_falt.py mato1 tools/sprak/omskr/ma3c_rationella_uttryck_2026-12-07.py [--skriv]
"""

SUMMA = '<p>Bestäm summan av alla reella x-värden för vilka uttrycket inte är definierat.</p>'
SUMMA_NY = r'<p>Bestäm de värden på \(x\) för vilka uttrycket inte är definierat. Vad blir summan av värdena?</p>'

BYT = {
    '1.424': [(r'<p>Det rationella uttrycket är \((x+1)/(x-4)\).</p><p>Bestäm summan av alla reella x-värden för vilka uttrycket inte är definierat.</p>',
               r'<p>Uttrycket är \[\frac{x+1}{x-4}\]</p><p>Ange för vilka \(x\) uttrycket inte är definierat.</p>')],
    '1.425': [(r'<p>Det rationella uttrycket är \((2x-3)/(x^2-9)\).</p>', r'<p>Uttrycket är \[\frac{2x-3}{x^2-9}\]</p>'), (SUMMA, SUMMA_NY)],
    '1.426': [(r'<p>Det rationella uttrycket är \((x^2+1)/(x^2-5x+6)\).</p>', r'<p>Uttrycket är \[\frac{x^2+1}{x^2-5x+6}\]</p>'), (SUMMA, SUMMA_NY)],
    '1.427': [(r'<p>Det rationella uttrycket är \((x-7)/(x^2+x-12)\).</p>', r'<p>Uttrycket är \[\frac{x-7}{x^2+x-12}\]</p>'), (SUMMA, SUMMA_NY)],
    '1.428': [(r'<p>Det rationella uttrycket är \((x+2)/(x^3-x)\).</p>', r'<p>Uttrycket är \[\frac{x+2}{x^3-x}\]</p>'), (SUMMA, SUMMA_NY)],
    '1.257': [(r'<p>Undersök funktionen \(f_a(x)=\frac{1}{x-a}+2\) när parametern \(a\) varierar.</p><p>Beskriv hur grafen förändras och ange det \(x\)-värde som saknas i definitionsmängden.</p>',
               r'<p>För funktionen \(f_a\) gäller att \(f_a(x)=\frac{1}{x-a}+2\), där \(a\) är en konstant.</p><p>Hur förändras grafen när \(a\) ändras? Vilket \(x\)-värde ingår inte i definitionsmängden?</p>')],
    '1.491': [(r'<p>Uttrycket \(R(x)=\frac{x+1}{(x-5)(x+2)}\) är inte definierat för två reella x-värden.</p>',
               r'<p>Uttrycket \(R(x)=\frac{x+1}{(x-5)(x+2)}\) är inte definierat för två värden på \(x\). Vilka är de?</p>')],
    '1.913': [(r'<p>Vilket av x-värdena i tabellen gör \(\dfrac4{x-3}\) odefinierat?</p>',
               r'<p>För vilket av x-värdena i tabellen är uttrycket \(\dfrac4{x-3}\) inte definierat?</p>')],
}

KG = {}
