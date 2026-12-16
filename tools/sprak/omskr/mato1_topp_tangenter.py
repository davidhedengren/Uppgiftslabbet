# Ma3c tangenter, fas 5 i kvalitetslyftet (2026-12-16). Hela området lästes (186 kort).
# Mallserien "Vi drar en tangent till kurvan y=… i den punkt där x=…. Tangentens ekvation kan skrivas y=kx+m.
# Bestäm m." (18 kort) växlar nu mellan fyra formuleringar (var fjärde behåller originalet); serien "Bestäm
# tangentens riktningskoefficient vid x=…" (8 kort) mellan tre. Övrigt: x och y utan formelsättning
# ("x-axeln", "x-värde", "y-koordinat" i ett trettiotal kort), "ges av"/"ges funktionen", "Grafen/Figuren visar
# f(x)=…", "Låt", "betraktas", "i termer av", "tangent till y=…" utan "kurvan", 2.39/2.43 med identisk text,
# decimalkomma i LaTeX (2.553), "har en tangent lutningen" (2.61).
# Noterat, inte ändrat (samma uppgift två gånger, fråga läraren): 2.11/2.400, 2.15/2.402, 2.23/2.403,
# 2.218/2.260, 2.568/3.210, 2.629/2.764, 2.742/3.1094, 3.211 och 2.567 i derivata_polynom.
VI_DRAR = [('2.583', 'y=x^2+7', '-2'), ('2.616', 'y=x^2+4', '1'), ('2.651', 'y=1/x', '1'), ('2.706', 'y=3x^2-1', '5'),
           ('2.743', 'y=5x^2', '-1'), ('3.851', 'y=3x^2', '2'), ('3.855', 'y=4x^2-3', '-2'), ('3.856', 'y=2x^2-3', '3'),
           ('3.859', 'y=3x^2-3', '-1'), ('3.860', 'y=5x^2-3', '5'), ('3.869', 'y=4x^2-3', '-1'), ('3.870', 'y=x^2', '5'),
           ('3.1034', 'y=x^2+3', '4'), ('3.1035', 'y=4x^2+4', '0'), ('3.1066', 'y=3x^2+6', '0'), ('3.1067', 'y=8x^2+7', '0'),
           ('2.765', 'y=x^2', '-1'), ('2.773', 'y=x^2-3', '1')]
VI_FORMER = [
    None,
    r'<p>Tangenten till kurvan \(%s\) i punkten där \(x=%s\) har ekvationen \(y=kx+m\). Bestäm \(m\).</p>',
    r'<p>En tangent dras till kurvan \(%s\) i punkten där \(x=%s\). I vilken punkt skär tangenten \(y\)-axeln? Ange \(y\)-koordinaten.</p>',
    r'<p>Skriv ekvationen för tangenten till kurvan \(%s\) i punkten där \(x=%s\) på formen \(y=kx+m\). Ange \(m\).</p>',
]
RIKTN = [('2.580', '4x^2+7', '3'), ('2.703', '4x^2', '1'), ('3.857', '3x^2+5', '0'), ('3.858', '7x^2-2', '2'),
         ('3.1032', 'x^2+2', '2'), ('3.1033', '3x^2+1', '-1'), ('2.756', '8x^2+5', '5'), ('3.1078', '3x^2-1', '-1')]
RK_FORMER = [
    r'<p>För funktionen \(f\) gäller att \(f(x)=%s\). Bestäm riktningskoefficienten för tangenten i punkten där \(x=%s\).</p>',
    r'<p>För funktionen \(f\) gäller att \(f(x)=%s\). Vilken riktningskoefficient har tangenten i punkten där \(x=%s\)?</p>',
    r'<p>Bestäm lutningen för tangenten till kurvan \(y=%s\) i punkten där \(x=%s\).</p>',
]
R = {}
for n, (i, kurva, a) in enumerate(VI_DRAR):
    form = VI_FORMER[n % 4]
    if form:
        gam = r'<p>Vi drar en tangent till kurvan \(%s\) i den punkt där \(x=%s\). Tangentens ekvation kan skrivas \(y=kx+m\). Bestäm \(m\).</p>' % (kurva, a)
        R[i] = {'ers': [(gam, form % (kurva, a))]}
for n, (i, f, a) in enumerate(RIKTN):
    gam = r'<p>För funktionen \(f\) gäller att \(f(x)=%s\). Bestäm tangentens riktningskoefficient vid \(x=%s\).</p>' % (f, a)
    R[i] = {'ers': [(gam, RK_FORMER[n % 3] % (f, a))]}


def e(*par):
    return {'ers': list(par)}


R.update({
    '2.33': e((r'<p>För \(a\ne0\) ges funktionen</p><p>\[f_a(x)=x^3-3ax^2+3a^2x.\]</p>',
               r'<p>För funktionen \(f_a\) gäller att</p><p>\[f_a(x)=x^3-3ax^2+3a^2x,\qquad a\ne0.\]</p>')),
    '2.43': e((r'<p>Figuren visar en tangent \(t\) till grafen i punkten \(P\).</p>', r'<p>I figuren har tangenten \(t\) till grafen ritats i punkten \(P\).</p>')),
    '2.61': e((r'<p>För funktionen</p><p>\[f(x)=x^3-3x^2+2\]</p><p>har en tangent lutningen \(-3\). Bestäm tangentpunktens \(x\)-koordinat.</p>',
               r'<p>Grafen till funktionen</p><p>\[f(x)=x^3-3x^2+2\]</p><p>har en tangent med lutningen \(-3\). Bestäm tangeringspunktens \(x\)-koordinat.</p>')),
    '2.121': e((r'<p>Funktionerna \(f\) och \(g\) ges av</p>', r'<p>För funktionerna \(f\) och \(g\) gäller att</p>')),
    '2.143': e((r'För \(f(x)=x^2+ax\) har tangenten i punkten där \(x=2\) lutningen 7.', r'För funktionen \(f(x)=x^2+ax\) gäller att tangenten i punkten där \(x=2\) har lutningen 7.')),
    '2.146': e((r'För \(A>0\) ges kurvan av \(f(x)=A/x\). Tangenten i punkten där \(x=a>0\) skär de positiva koordinataxlarna.',
                r'För funktionen \(f\) gäller att \(f(x)=A/x\), där \(A>0\). Tangenten i punkten där \(x=a\), \(a>0\), skär de positiva koordinataxlarna.')),
    '2.153': e((r'väljs två punkter med x-koordinaterna \(a\) och \(-a\)', r'väljs två punkter med \(x\)-koordinaterna \(a\) och \(-a\)'),
               (r'Visa att tangenterna i punkterna har lika stora men motsatt riktade lutningar.', r'Visa att tangenternas lutningar i punkterna har samma belopp men olika tecken.')),
    '2.156': e((r'För en funktion gäller \(f(3)=10\)', r'För en funktion \(f\) gäller att \(f(3)=10\)')),
    '2.163': e((r'En tangent till \(y=x^3\) i punkten där \(x=a&gt;0\) skär x-axeln i \(x=2\).', r'En tangent till kurvan \(y=x^3\) i punkten där \(x=a\), \(a&gt;0\), skär \(x\)-axeln där \(x=2\).')),
    '2.173': e((r'Bestäm \(a\) så att tangenten till \(f(x)=x^2+ax\) vid \(x=1\) går genom origo.', r'Bestäm \(a\) så att tangenten till kurvan \(y=x^2+ax\) i punkten där \(x=1\) går genom origo.')),
    '2.178': e((r'tangenten till \(y=x^3\) i \(x=a&gt;0\), linjen \(x=a\) och x-axeln begränsar en triangel med area \(a^4/3\).',
                r'tangenten till kurvan \(y=x^3\) i punkten där \(x=a\), \(a&gt;0\), linjen \(x=a\) och \(x\)-axeln begränsar en triangel med arean \(a^4/3\).')),
    '2.208': e((r'<p>Grafen visar \(f(x)=x^2-1\).</p>', r'<p>Figuren visar grafen till \(f(x)=x^2-1\).</p>')),
    '2.209': e((r'<p>Figuren visar \(f(x)=3^x\).</p>', r'<p>Figuren visar grafen till \(f(x)=3^x\).</p>')),
    '2.211': e((r'Låt \(f(x)=x^n\), där \(n\ge2\) är ett heltal. Tangenten till grafen i punkten där \(x=a>0\) skär x-axeln i punkten \(Q\).',
                r'För funktionen \(f\) gäller att \(f(x)=x^n\), där \(n\ge2\) är ett heltal. Tangenten till grafen i punkten där \(x=a\), \(a>0\), skär \(x\)-axeln i punkten \(Q\).'),
               (r'Visa att x-koordinaten för \(Q\) är', r'Visa att \(x\)-koordinaten för \(Q\) är')),
    '2.233': e((r'<p>Figuren visar \(f(x)=1/x\) för \(x\gt 0\).</p>', r'<p>Figuren visar grafen till \(f(x)=1/x\) för \(x\gt 0\).</p>')),
    '2.238': e((r'i punkterna med x-koordinaterna', r'i punkterna med \(x\)-koordinaterna')),
    '2.241': e((r'Bestäm \(a\) så att tangentens x- och y-skärningar ligger lika långt från origo.', r'Bestäm \(a\) så att tangentens skärningspunkter med koordinataxlarna ligger lika långt från origo.')),
    '2.259': e((r'Bestäm tangeringspunkternas x-koordinater.', r'Bestäm tangeringspunkternas \(x\)-koordinater.')),
    '2.260': e((r'tangerar i punkter med x-koordinaterna', r'tangerar i punkter med \(x\)-koordinaterna')),
    '2.264': e((r'För \(f(x)=x^3-6x^2+4\), bestäm ekvationerna för de tangenter som är parallella med linjen \(y=-9x+2\).',
                r'Bestäm ekvationerna för de tangenter till kurvan \(y=x^3-6x^2+4\) som är parallella med linjen \(y=-9x+2\).')),
    '2.406': e((r'För \(f(x)=x^2+2x\), bestäm det \(x\)-värde där tangenten har lutningen 6.', r'Bestäm det \(x\)-värde där tangenten till kurvan \(y=x^2+2x\) har lutningen 6.')),
    '2.416': e((r'Bestäm de x-värden där tangenten', r'Bestäm de \(x\)-värden där tangenten'), (r'Ange båda x-värdena.', r'Ange båda \(x\)-värdena.')),
    '2.532': e((r'är a och b konstanter.', r'är \(a\) och \(b\) konstanter.')),
    '2.553': e((r"\(f'(3)=2,4\)", r"\(f'(3)=2{,}4\)")),
    '2.568': e((r'<p>För funktionen</p><p>\[g(x)=x^2+8x\]</p><p>dras tangenten i den punkt där', r'<p>För funktionen \(g\) gäller att</p><p>\[g(x)=x^2+8x.\]</p><p>Tangenten till grafen dras i den punkt där')),
    '2.608': e((r'Funktionerna \(f\) och \(g\) ges av \(f(x)=x^2\) och \(g(x)=2x^2-6x\).', r'För funktionerna \(f\) och \(g\) gäller att \(f(x)=x^2\) och \(g(x)=2x^2-6x\).')),
    '2.609': e((r'Funktionerna \(f\) och \(g\) ges av \(f(x)=x^2+1\) och \(g(x)=-x^2+8x\).', r'Graferna till \(f(x)=x^2+1\) och \(g(x)=-x^2+8x\) ritas i samma koordinatsystem.')),
    '2.629': e((r'Vid vilket \(x\)-värde skär tangenten x-axeln?', r'Vid vilket \(x\)-värde skär tangenten \(x\)-axeln?')),
    '2.742': e((r'Vid vilket x-värde skär tangenten x-axeln?', r'Var skär tangenten \(x\)-axeln? Ange \(x\)-koordinaten.')),
    '2.630': e((r'Bestäm y-koordinaten för tangentens skärningspunkt med y-axeln.', r'Bestäm \(y\)-koordinaten för tangentens skärningspunkt med \(y\)-axeln.')),
    '2.649': e((r'För \(f(x)=x^2\) dras tangenterna vid \(x=1\) och \(x=3\). Bestäm x-koordinaten för tangenternas skärningspunkt.',
                r'Tangenter dras till kurvan \(y=x^2\) i punkterna där \(x=1\) och \(x=3\). Bestäm \(x\)-koordinaten för tangenternas skärningspunkt.')),
    '2.650': e((r'För \(f(x)=x^2+4\) dras tangenterna vid \(x=-2\) och \(x=2\). Bestäm y-koordinaten för tangenternas skärningspunkt.',
                r'Till kurvan \(y=x^2+4\) dras tangenterna i punkterna där \(x=-2\) och \(x=2\). Var skär tangenterna varandra? Ange \(y\)-koordinaten.')),
    '2.663': e((r'Hur många olika x-värden ger en tangent med lutningen 9?', r'För hur många olika \(x\)-värden har tangenten lutningen 9?')),
    '2.699': e((r'Vid vilket x-värde är tangenten', r'Vid vilket \(x\)-värde är tangenten')),
    '2.724': e((r'Bestäm punktens y-koordinat.', r'Bestäm punktens \(y\)-koordinat.')),
    '2.764': e((r'skär x-axeln. Bestäm skärningspunktens x-koordinat.', r'skär \(x\)-axeln. Bestäm skärningspunktens \(x\)-koordinat.')),
    '3.1094': e((r'skär x-axeln. Bestäm skärningspunktens x-koordinat.', r'skär \(x\)-axeln. Bestäm skärningspunktens \(x\)-koordinat.')),
    '2.766': e((r'i en punkt med positiv x-koordinat. Bestäm x-koordinaten.', r'i en punkt med positiv \(x\)-koordinat. Bestäm \(x\)-koordinaten.')),
    '3.1081': e((r'i en punkt med positiv x-koordinat. Bestäm x-koordinaten.', r'i en punkt med positiv \(x\)-koordinat. Bestäm den.')),
    '2.767': e((r'Tangenten till en graf i punkten med \(x=2\) har ekvationen \(y=3x+1\). Bestäm funktionens värde i tangeringspunkten.',
                r'Grafen till en funktion \(f\) har en tangent i punkten där \(x=2\). Tangentens ekvation är \(y=3x+1\). Bestäm \(f(2)\).')),
    '2.768': e((r'Tangenten till en graf i punkten med \(x=2\) har ekvationen \(y=2x+2\). Bestäm funktionens värde i tangeringspunkten.',
                r'Linjen \(y=2x+2\) tangerar grafen till en funktion \(f\) i punkten där \(x=2\). Bestäm \(f(2)\).')),
    '2.774': e((r'Bestäm det x-värde där', r'Bestäm det \(x\)-värde där')),
    '3.1020': e((r'Bestäm det x-värde där tangenten till \(f(x)=x^2-6x\) har lutningen 4.', r'Var har tangenten till kurvan \(y=x^2-6x\) lutningen 4? Ange \(x\)-värdet.')),
    '3.1082': e((r'Var skär tangenten y-axeln?', r'Var skär tangenten \(y\)-axeln?')),
    '3.1090': e((r'Tangenten till \(f(x)=x^2+3x\) dras i punkten där \(x=-2\). Var skär tangenten y-axeln?', r'Bestäm var tangenten till kurvan \(y=x^2+3x\) i punkten där \(x=-2\) skär \(y\)-axeln.')),
    '3.45': e((r'Visa att tangenten i \(P\) skär x-axeln i en punkt vars x-koordinat alltid är hälften av \(a\).', r'Visa att tangenten i \(P\) skär \(x\)-axeln i en punkt vars \(x\)-koordinat alltid är hälften av \(a\).')),
    '3.209': e((r'Bestäm den tangent till grafen \(y=x^2-2x\)', r'Bestäm den tangent till kurvan \(y=x^2-2x\)')),
    '3.210': e((r'Bestäm koordinaterna för tangentens skärningspunkt med x-axeln.', r'Bestäm koordinaterna för tangentens skärningspunkt med \(x\)-axeln.')),
    '3.211': e((r'För funktionen \(f(x)=5x^2+3x\), bestäm det x-värde där grafen har lutningen 18.', r'Bestäm det \(x\)-värde där grafen till \(f(x)=5x^2+3x\) har lutningen 18.')),
    '3.216': e((r'Funktionen \(f\) uppfyller \(f(2)=5\) och \(f^{\prime}(2)=-3\).', r'För funktionen \(f\) gäller att \(f(2)=5\) och \(f^{\prime}(2)=-3\).')),
    '3.218': e((r'Visa att tangenten skär y-axeln i \((0,-a^2)\).', r'Visa att tangenten skär \(y\)-axeln i \((0,-a^2)\).')),
    '3.726': e((r'Bestäm punkternas x-värden och tangenternas ekvationer.', r'Bestäm punkternas \(x\)-värden och tangenternas ekvationer.')),
    '3.770': e((r'En funktion \(f\) har en tangent vid \(x=5\) med ekvationen \(y=3x-10\).', r'Grafen till en funktion \(f\) har en tangent i punkten där \(x=5\). Tangentens ekvation är \(y=3x-10\).')),
    '3.774': e((r'För \(a&gt;0\) betraktas kurvan \(y=a/x\). Visa att varje tangent till kurvan i första kvadranten tillsammans med de positiva koordinataxlarna bildar en triangel med samma area, och bestäm arean i termer av \(a\).',
                r'Kurvan \(y=a/x\), där \(a&gt;0\), har tangenter i första kvadranten. Visa att varje sådan tangent tillsammans med de positiva koordinataxlarna bildar en triangel med samma area, och uttryck arean i \(a\).')),
    '3.776': e((r'Tangenten, x-axeln och linjen', r'Tangenten, \(x\)-axeln och linjen')),
    '5.19': e((r'En tangent till \(y=x^2\) dras', r'En tangent till kurvan \(y=x^2\) dras'), (r'Tangenten, x-axeln och linjen', r'Tangenten, \(x\)-axeln och linjen')),
    '2.1113': e((r'Derivatan är \(f^{\prime}(x)=3x+1\). Bestäm tangentens lutning vid \(x=2\).', r'En funktion \(f\) har derivatan \(f^{\prime}(x)=3x+1\). Bestäm lutningen för tangenten i punkten där \(x=2\).')),
    '2.1285': e((r'har två gemensamma tangenter, alltså räta linjer som tangerar båda kurvorna.', r'har två gemensamma tangenter, det vill säga räta linjer som tangerar båda kurvorna.')),
    '2.1286': e((r'hur temperaturen T ändras med tiden t.', r'hur temperaturen \(T\) ändras med tiden \(t\).')),
    '2.1287': e((r'som börjar i punkten (2, 5).', r'som börjar i punkten \((2,\,5)\).'), (r'Vilket värde ska k ha', r'Vilket värde ska \(k\) ha')),
    '2.1288': e((r'En funktion f har tangenten \(y=4x-1\) vid \(x=2\). I samma koordinatsystem ritas \(g(x)=3-f(x)\). Vilken lutning har tangenten till grafen för g vid \(x=2\)?',
                 r'Grafen till en funktion \(f\) har tangenten \(y=4x-1\) i punkten där \(x=2\). I samma koordinatsystem ritas grafen till \(g(x)=3-f(x)\). Vilken lutning har tangenten till grafen för \(g\) i punkten där \(x=2\)?')),
    '2.1289': e((r'<p>Tabellen visar en cyklists sträcka', r'<p>I tabellen visas en cyklists sträcka')),
    '2.1290': e((r'där x är det horisontella avståndet', r'där \(x\) är det horisontella avståndet'), (r'Vid vilket x-värde har bågen en tangent med lutningen −1,5?', r'Vid vilket \(x\)-värde har bågen en tangent med lutningen \(-1{,}5\)?')),
})
