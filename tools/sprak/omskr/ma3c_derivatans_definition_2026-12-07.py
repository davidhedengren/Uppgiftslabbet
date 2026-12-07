"""Ma3c derivatans definition, språkgenomläsning 2026-12-07 (agent/MA3_DERIVATANS_DEFINITION_2026-12-07.md).

NP Ma3c skriver ”Bestäm f′(3) med hjälp av derivatans definition”. Banken hade nästan överallt den längre
”Använd derivatans definition för att bestämma … när …” (2.801–2.804, 2.806–2.808, 2.1279) eller ”Använd derivatans
definition och bestäm …” (2.1292, 2.1293, 2.1296). Andra kort hade ”vi”-formuleringar (2.1144, 2.1147), ett kolon mitt i
frågan (2.1126), \\prime i stället för ′ (2.1146–2.1148), ”approximera” (2.25, 2.73), en svarsinstruktion i
uppgiftstexten (2.25, står kvar i delkorten) och ”Eleven skriver” efter ett namn (2.1299). Bara uppgiftstexten ändras,
aldrig facit eller svar.

  python tools/sprak/byt_falt.py mato1 tools/sprak/omskr/ma3c_derivatans_definition_2026-12-07.py [--skriv]
"""


def anv(ett, fx):
    """”Använd derivatans definition för att bestämma f'(a) när f(x)=…” → NP:s ordning."""
    return (rf'<p>Använd derivatans definition för att bestämma \({ett}\) när \(f(x)={fx}\).</p>',
            rf'<p>Bestäm \({ett}\) med hjälp av derivatans definition om \(f(x)={fx}\).</p>')


BYT = {
    '2.25': [(r'<p>Derivatan \(f^{\prime}(a)\) kan approximeras med en framåtriktad differenskvot:</p>',
              r'<p>Derivatan \(f^{\prime}(a)\) kan uppskattas med en framåtriktad differenskvot.</p>'),
             (r'<p>a) Vilket uttryck ska stå i rutan i täljaren? Svara med \(f\), \(a\) och \(h\).<br>b) Använd sedan differenskvoten för att approximera derivatan av \(f(x)=x^2+1\) i punkten \(x=3\) med \(h=0,1\).</p>',
              r'<p>a) Vilket uttryck ska stå i rutan i täljaren?<br>b) Beräkna ett närmevärde till \(f^{\prime}(3)\) med differenskvoten när \(f(x)=x^2+1\) och \(h=0{,}1\).</p>')],
    '2.73': [(r'<p>En symmetrisk differenskvot kan användas för att approximera derivatan:</p><p>\[D_h=\frac{f(x+h)-f(x-h)}{2h}.\]</p><p>Förklara varför ett mindre värde på \(h\) ofta ger en bättre approximation. Förklara också varför ett extremt litet \(h\) kan ge problem vid numeriska beräkningar.</p>',
              r'<p>Den symmetriska differenskvoten</p><p>\[D_h=\frac{f(x+h)-f(x-h)}{2h}\]</p><p>ger ett närmevärde till derivatan. Förklara varför ett mindre värde på \(h\) oftast ger ett bättre närmevärde. Varför kan ett mycket litet \(h\) ändå ge problem när en räknare eller dator gör beräkningen?</p>')],
    '2.801': [anv("f'(3)", 'x^2')],
    '2.802': [anv("f'(4)", '5x+2')],
    '2.803': [anv("f'(1)", '2x^2-x')],
    '2.804': [anv("f'(1)", 'x^3')],
    '2.806': [anv("f'(2)", r'\dfrac1x')],
    '2.807': [anv("f'(4)", r'\sqrt x')],
    '2.808': [(r'<p>Använd derivatans definition för att bestämma bollens hastighet vid \(t=1\).</p>',
               r'<p>Bestäm bollens hastighet efter 1 sekund med hjälp av derivatans definition.</p>')],
    '2.809': [('Bestäm gränsvärdets värde.</p>', 'Bestäm gränsvärdet.</p>')],
    '2.1126': [(r'<p>För \(f(x)=x^2\) och \(a=3\): beräkna differenskvoten \(\dfrac{f(3+h)-f(3)}{h}\) när \(h=0{,}1\).</p>',
                r'<p>För funktionen \(f\) gäller att \(f(x)=x^2\). Beräkna differenskvoten \(\dfrac{f(3+h)-f(3)}{h}\) när \(h=0{,}1\).</p>')],
    '2.1129': [(r"<p>Med derivatans definition får en elev \(f'(a)=\displaystyle\lim_{h\to0}\frac{h^2+6h}{h}\). Bestäm \(f'(a)\).</p>",
                r"<p>En elev använder derivatans definition och kommer fram till \(f'(a)=\displaystyle\lim_{h\to0}\frac{h^2+6h}{h}\). Bestäm \(f'(a)\).</p>")],
    '2.1144': [(r'I derivatans definition skriver vi punkternas x-koordinater som \(a\) och \(a+h\). P motsvarar \(a\). Vilket värde har \(h\)?',
                r'I derivatans definition har P x-koordinaten \(a\) och Q x-koordinaten \(a+h\). Vilket värde har \(h\)?')],
    '2.1146': [(r'<p>För funktionen \(f\) gäller att \(f(x)=7\) för alla x. Bestäm \(f\prime(3)\) med derivatans definition.</p>',
                r"<p>För funktionen \(f\) gäller att \(f(x)=7\) för alla \(x\). Bestäm \(f'(3)\) med hjälp av derivatans definition.</p>")],
    '2.1147': [(r'<p>För \(f(x)=2x^2\) ska vi bestämma \(f\prime(1)\) med derivatans definition. Vilken differenskvot ska vi ta gränsvärdet av när \(h\to0\)?</p>',
                r"<p>För \(f(x)=2x^2\) ska \(f'(1)\) bestämmas med derivatans definition. Vilken differenskvot ska man bestämma gränsvärdet av när \(h\to0\)?</p>")],
    '2.1148': [(r'Vilket värde verkar \(f\prime(2)\) ha?', r"Vilket värde verkar \(f'(2)\) ha?")],
    '2.1279': [anv("f'(2)", 'x^2+3x')],
    '2.1292': [(r"<p>Använd derivatans definition och bestäm \(L'(4)\).</p>", r"<p>Bestäm \(L'(4)\) med hjälp av derivatans definition.</p>")],
    '2.1293': [(r"<p>Använd derivatans definition och bestäm \(A'(7)\).</p>", r"<p>Bestäm \(A'(7)\) med hjälp av derivatans definition.</p>")],
    '2.1296': [('<p>Använd derivatans definition och bestäm bilens fart efter 3 sekunder.</p>',
                '<p>Bestäm bilens fart efter 3 sekunder med hjälp av derivatans definition.</p>')],
    '2.1299': [(r'med derivatans definition. Eleven skriver \(f(3+h)=3+h^2\).',
                r'med derivatans definition och börjar med att skriva \(f(3+h)=3+h^2\).')],
}

KG = {}
