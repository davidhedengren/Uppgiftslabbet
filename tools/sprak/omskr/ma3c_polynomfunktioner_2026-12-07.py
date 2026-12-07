"""Ma3c polynomfunktioner, språkgenomläsning 2026-12-07 (agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md).

Jämfört med NP Ma3c och lärarens prov lät områdets äldre texter maskinskrivna: ”Dessutom är …” i varannan uppgift,
”Låt f(x) = …”, ”används endast för”, ”En ny funktion definieras av”, ”parametern” och samma mening med nya tal i
kort efter kort. Bara uppgiftstexten ändras, aldrig facit eller svar.

  python tools/sprak/byt_falt.py mato1 tools/sprak/omskr/ma3c_polynomfunktioner_2026-12-07.py [--skriv]
"""

BYT = {
    '1.37': [(r'En andragradsfunktion har nollställena \(x=-2\) och \(x=1\). Dessutom är \(f(0)=2\).',
              r'Andragradsfunktionen \(f\) har nollställena \(x=-2\) och \(x=1\), och \(f(0)=2\).')],
    '1.42': [(r'En andragradsfunktion har nollställena \(x=-1\) och \(x=3\). Dessutom är \(f(0)=-3\).',
              r'Grafen till andragradsfunktionen \(f\) skär x-axeln där \(x=-1\) och \(x=3\) och y-axeln i \((0,\ -3)\).')],
    '1.47': [(r'En andragradsfunktion har nollställena \(x=1\) och \(x=4\). Dessutom är \(f(0)=5\).',
              r'En andragradsfunktion \(f\) har nollställena \(x=1\) och \(x=4\). Grafen skär y-axeln i \((0,\ 5)\).')],
    '1.57': [('Bestäm symmetrilinje, extrempunkt och om extrempunkten är en maximi- eller minimipunkt.',
              'Bestäm grafens symmetrilinje och extrempunkt. Är extrempunkten en maximi- eller en minimipunkt?')],
    '1.62': [('Bestäm symmetrilinje, extrempunkt och om extrempunkten är en maximi- eller minimipunkt.',
              'Ange symmetrilinjen och koordinaterna för extrempunkten. Avgör också om det är en maximi- eller minimipunkt.')],
    '1.67': [('Bestäm symmetrilinje, extrempunkt och om extrempunkten är en maximi- eller minimipunkt.',
              'Grafen till \\(f\\) har en extrempunkt. Bestäm dess koordinater och grafens symmetrilinje. Vilken sorts extrempunkt är det?')],
    '1.76': [(r'Grafen går dessutom genom punkten \((0,6)\).</p><p>Bestäm ett funktionsuttryck.',
              r'Grafen går genom punkten \((0,\ 6)\).</p><p>Bestäm ett uttryck för funktionen.')],
    '1.81': [(r'En tredjegradsfunktion har nollställena \(x=-1, x=2\) och \(x=4\). Grafen går dessutom genom punkten \((0,-8)\).</p><p>Bestäm ett funktionsuttryck.',
              r'Grafen till tredjegradsfunktionen \(f\) skär x-axeln där \(x=-1\), \(x=2\) och \(x=4\) och y-axeln i \((0,\ -8)\).</p><p>Bestäm \(f(x)\).')],
    '1.86': [(r'Grafen går dessutom genom punkten \((0,12)\).</p><p>Bestäm ett funktionsuttryck.',
              r'Grafen skär y-axeln i \((0,\ 12)\).</p><p>Bestäm funktionen.')],
    '1.82': [(r'<p>Låt \(f(x)=x^{2} + 4 x + 3\).</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=x^2+4x+3\).</p>')],
    '1.92': [(r'<p>Låt \(f(x)=3 x^{2} + 1\).</p>', r'<p>För funktionen \(f\) gäller att \(f(x)=3x^2+1\).</p>')],
    '1.171': [(r'<p>Funktionen \(f(x)=(x-2)^2-1\) används endast för \(0\le x\le5\).</p><p>Bestäm funktionens minsta och största värde på detta intervall.</p>',
               r'<p>För funktionen \(f\) gäller att \(f(x)=(x-2)^2-1\), där \(0\le x\le5\).</p><p>Bestäm funktionens minsta och största värde.</p>')],
    '1.197': [('Bestäm funktionen och förklara hur villkoret om tangering påverkar graden.',
               'Bestäm funktionen. Förklara också varför tangeringen påverkar polynomets grad.')],
    '1.217': [(r'<p>Ett andragradspolynom \(p\) har nollställena \(x=2\) och \(x=5\). Dessutom är \(p(0)=n\).</p><p>Bestäm \(n\) om \(p(-1)=-18\).</p>',
               r'<p>Ett andragradspolynom \(p\) har nollställena \(x=2\) och \(x=5\), och \(p(-1)=-18\).</p><p>Bestäm \(p(0)\).</p>')],
    '1.219': [(r'Ett tredjegradspolynom där koefficienten framför \(x^3\) är 1 har nollställena \(-2\), \(1\) och \(a\). Dessutom är \(p(0)=8\).',
               r'Tredjegradspolynomet \(p\) har nollställena \(-2\), \(1\) och \(a\), och \(p(0)=8\). Koefficienten framför \(x^3\) är 1.')],
    '1.223': [(r'Dessutom gäller \(f(1)=7\) och funktionens minsta värde är \(-1\).',
               r'Funktionens minsta värde är \(-1\) och \(f(1)=7\).')],
    '1.235': [(r'<p>Funktionen \(f(x)=(x-2)^2+1\) är given. En ny funktion definieras av \(g(x)=2f(x)-3\).</p><p>Bestäm \(g(x)\) i förenklad form och ange dess minsta värde.</p>',
               r'<p>För funktionerna \(f\) och \(g\) gäller att \(f(x)=(x-2)^2+1\) och \(g(x)=2f(x)-3\).</p><p>Förenkla \(g(x)\) och ange funktionens minsta värde.</p>')],
    '1.486': [(r'En funktion har formen \(f(x)=2x+b\) och \(f(0)=5\). Vilket värde har parametern \(b\)?',
               r'För funktionen \(f\) gäller att \(f(x)=2x+b\) och \(f(0)=5\). Bestäm \(b\).')],
    '1.553': [(r'Ett andragradspolynom har nollställena \(x=7\) och \(x=-3\) och koefficienten framför \(x^2\) är 1. Vad är konstanttermen?',
               r'Polynomet \(p(x)=x^2+bx+c\) har nollställena \(x=7\) och \(x=-3\). Bestäm konstanttermen \(c\).')],
    '1.554': [(r'Ett andragradspolynom har nollställena \(x=5\) och \(x=-5\) och koefficienten framför \(x^2\) är 1. Vad är konstanttermen?',
               r'Ett andragradspolynom har nollställena \(x=5\) och \(x=-5\). Koefficienten framför \(x^2\) är 1. Hur stor är konstanttermen?')],
}
BYT['1.978'] = [(r'och ett nollställe i \(x=3\). Dessutom är \(f(1)=-4\).', r'och ett nollställe i \(x=3\). Grafen går genom punkten \((1,\ -4)\).')]
# Mängdträningskorten 1.1056–1.1069 har avsiktligt samma byggnad (tre delar i stigande svårighet) och står kvar,
# men ”Dessutom är” i 1.1064–1.1069 byts mot ”och”.
for _i in range(1064, 1070):
    BYT[f'1.{_i}'] = [('. Dessutom är ', ', och ')]
