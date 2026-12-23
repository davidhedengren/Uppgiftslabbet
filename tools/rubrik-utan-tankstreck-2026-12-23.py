# Omgång 78: en facitrubrik med tankstreck delas. Åtgärden eller regeln blir rubrik, och iakttagelsen blir ett stycke i steget.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

HUV = r'Integralkalkylens huvudsats: \(\int_a^b f(x)\,dx=F(b)-F(a)\)'
MINUS = 'Minustecknet framför parentesen byter tecken på alla termer i den.'
SPAR = {
    'Ingen faktor finns i alla fyra termer – gruppera två och två': ('Gruppera termerna två och två', 'Ingen faktor finns i alla fyra termerna.'),
    'Ta bort parenteserna – minus framför den sista byter alla dess tecken': ('Ta bort parenteserna', 'Minustecknet framför den sista parentesen byter tecken på alla termer i den.'),
    r'Direkt insättning ger \(\tfrac00\) – förenkla först': (r'Direkt insättning ger \(\tfrac00\)', 'Uttrycket måste förenklas först.'),
    r'Stryk \((x-2)\) – det går eftersom \(x\ne2\)': (r'Stryk den gemensamma faktorn \((x-2)\)', r'Det går eftersom \(x\ne2\).'),
    r'Sätt in \(x=3\) i den förenklade formen – 3 tillhör definitionsmängden': (r'Sätt in \(x=3\) i den förenklade formen', 'Talet 3 tillhör definitionsmängden.'),
    'Plus framför parentesen – tecknen ändras inte': ('Ta bort parenteserna', 'Efter ett plustecken ändras inga tecken.'),
    'Bråken har samma nämnare – lägg ihop täljarna': ('Lägg ihop täljarna', 'Bråken har samma nämnare.'),
    'Samma nämnare – lägg ihop täljarna': ('Lägg ihop täljarna', 'Bråken har samma nämnare.'),
    'Samma nämnare – dra ifrån täljarna': ('Subtrahera täljarna', 'Bråken har samma nämnare.'),
    'Halva tanken per timme – en hel tank tar 2 timmar': ('Tiden för en hel tank', 'På en timme fylls halva tanken.'),
    'En sjättedel per timme – hela behållaren tar 6 timmar': ('Tiden för hela behållaren', 'På en timme fylls en sjättedel.'),
    'Nämnaren går mot 0 – då måste täljaren också göra det': ('Täljaren måste gå mot 0 när nämnaren gör det', None),
    r'Derivatan av \(Ce^{kt}\) är \(kCe^{kt}\) – tillväxthastigheten ska vara 900': (r'Derivatan av \(Ce^{kt}\) är \(kCe^{kt}\)', 'Tillväxthastigheten ska vara 900.'),
    r'I P är \(e^{2x}=4\) – \(x\) behövs inte': (r'Lutningen i P, där \(e^{2x}=4\)', r'Värdet på \(x\) behövs inte.'),
    HUV + ' – parentes runt F(−1)': (HUV, r'Sätt parentes runt \(F(-1)\), eftersom hela värdet ska subtraheras.'),
    HUV + ' – parentes runt F(−2)': (HUV, r'Sätt parentes runt \(F(-2)\), eftersom hela värdet ska subtraheras.'),
    HUV + ' – parentes runt F(1)': (HUV, r'Sätt parentes runt \(F(1)\), eftersom hela värdet ska subtraheras.'),
    r'En primitiv funktion – inget \(+C\) behövs': ('Lägg ihop de två termerna', r'Uppgiften frågar efter en av de primitiva funktionerna, så \(C\) kan vara 0.'),
    'Lika många – skillnaden är 0': ('Jämför antalen', 'De är lika många, så skillnaden är 0.'),
    r'\(x=14\) ger volymen 0 – maximum vid \(\tfrac{14}{3}\)': (r'Volymen när \(x=\tfrac{14}{3}\)', r'\(x=14\) ger volymen 0, så maximum finns vid \(x=\tfrac{14}{3}\).'),
    r'Tre sträckor \(x\) – sidan längs väggen blir \(96-3x\)': (r'Arean uttryckt i \(x\)', r'Låt \(x\) vara hagarnas djup i meter. Det går åt tre sådana sträckor, så \(96-3x\) meter blir kvar till sidan längs väggen.'),
    'Ingen primitiv funktion inom kursen – räkna numeriskt': ('Beräkna integralen numeriskt', 'Funktionen har ingen primitiv funktion som ingår i kursen.'),
    r'Maximera \(A^2\) – samma \(x\) ger max eftersom \(A\gt0\)': (r'Maximera \(A^2\) i stället för \(A\)', r'Samma \(x\) ger störst värde på båda, eftersom \(A\gt0\).'),
    r'\(I_2\) – en rät linje, går även för hand': (r'Beräkna \(I_2\) med primitiv funktion', 'Integranden är en rät linje, så det går bra för hand.'),
    'Sträcka = integralen av hastigheten – hastigheten är positiv': ('Sträcka = integralen av hastigheten', 'Hastigheten är positiv hela tiden.'),
    r'Sträcka = integralen av hastigheten – \(v\) är positiv': ('Sträcka = integralen av hastigheten', 'Hastigheten är positiv hela tiden.'),
    'Höjden blir lika stor – en kub': ('Beräkna höjden', 'Höjden blir lika lång som bottenkanten, så lådan är en kub.'),
    'Teckentabell – minustecknet vänder alla tecken': ('Teckentabell', 'Minustecknet framför parenteserna vänder alla tecken.'),
    'Teckentabell – tänk på minustecknet': ('Teckentabell', 'Minustecknet framför parenteserna vänder alla tecken.'),
    'Teckentabell – minustecknet framför vänder alla tecken': ('Teckentabell', 'Minustecknet framför parenteserna vänder alla tecken.'),
    r'\(2^x+7\) har inga hål – sätt in direkt': (r'Sätt in \(x=0\) direkt', r'\(2^x+7\) är definierad för alla \(x\).'),
    r'Roten är definierad vid \(x=4\) – sätt in direkt': (r'Sätt in \(x=4\) direkt', r'Roten är definierad när \(x=4\).'),
    r'Insättning ger \(\tfrac00\) – förläng med konjugatet \(\sqrt x+3\)': (r'Förläng med konjugatet \(\sqrt x+3\)', r'Direkt insättning ger \(\tfrac00\), så uttrycket måste skrivas om.'),
    r'\(x+3=6\) ger \(x=3\) – men det är förbjudet': (r'\(x+3=6\) ger \(x=3\), som är förbjudet', None),
    'Inget teckenbyte – ingen extrempunkt': ('Utan teckenbyte finns ingen extrempunkt', None),
    r'Subtrahera – \(x^2\) och \(\tfrac1{x^2}\) tar ut varandra': ('Subtrahera uttrycken', r'\(x^2\) och \(\tfrac1{x^2}\) tar ut varandra.'),
    r'Dra bort \(2x^5\) – femtegradstermerna tar ut varandra': (r'Dra bort \(2x^5\)', 'Femtegradstermerna tar ut varandra.'),
    r'Sätt in \(t=2\) – konstanten 20 står kvar': (r'Sätt in \(t=2\)', 'Konstanten 20 står kvar.'),
    'Derivera – konstanten 20 försvinner': (r'Derivera \(T(t)\)', 'Konstanten 20 har derivatan 0.'),
    r'Derivatan är ett gränsvärde – sätt inte in \(h=0\) direkt': ('Derivatan är ett gränsvärde', r'Om man sätter in \(h=0\) direkt blir det \(\tfrac00\).'),
    r'Areorna – \(x\) förkortas bort': ('Rektanglarnas areor', r'\(x\) förkortas bort.'),
    r'Sätt hastigheterna lika och faktorisera – dela inte med \(t\)': ('Sätt hastigheterna lika och faktorisera', r'Den som delar med \(t\) förlorar lösningen \(t=0\).'),
    'Addera – cosinustermerna tar ut varandra': ('Addera ekvationerna', 'Cosinustermerna tar ut varandra.'),
    'Skillnaden – minus gäller båda termerna i B:s pris': ('Skillnaden mellan priserna', 'Minustecknet gäller båda termerna i B:s pris.'),
    'Skillnaden – startavgiften delas på dubbelt så många': ('Skillnaden i kostnad per person', 'Startavgiften delas på dubbelt så många.'),
    'Ta bort parenteserna – minustecknet framför en parentes byter tecken på alla termer i den': ('Ta bort parenteserna', MINUS),
    'Dra roten ur – glöm inte den negativa lösningen': ('Dra roten ur båda leden', 'Det finns både en positiv och en negativ lösning.'),
    r'Ersätt \(\cos2x\) – ettorna tar ut varandra': (r'Ersätt \(\cos2x\)', 'Ettorna tar ut varandra.'),
    r'Samla allt i ena ledet – en andragradsekvation i \(\cos x\)': ('Samla allt i ena ledet', r'Det blir en andragradsekvation i \(\cos x\).'),
    'Högerledet är 1, inte 0 – multiplicera ut och samla allt i ena ledet': ('Multiplicera ut och samla allt i ena ledet', 'Nollproduktmetoden kräver att högerledet är 0.'),
}
REGLER = [
    (re.compile(r'^(Nollställena .*) – symmetrilinjen mitt emellan$'), lambda m: ('Symmetrilinjen ligger mitt emellan nollställena', 'Nollställena är ' + m[1].removeprefix('Nollställena ') + '.')),
    (re.compile(r'^(Konstant integrand: rektangel med höjd · bredd) – under \\\(x\\\)-axeln$'), lambda m: (m[1], r'Rektangeln ligger under \(x\)-axeln, så integralen är negativ.')),
    # 3.1054 har redan förklaringen efter räkningen.
    (re.compile(r'^(Konstant integrand: rektangel med höjd · bredd) – men under \\\(x\\\)-axeln$'), lambda m: (m[1], None)),
    (re.compile(r'^Faktorisera (täljaren|nämnaren) – (konjugat|kvadrerings)regeln (.*)$'), lambda m: (f'Faktorisera {m[1]} med {m[2]}regeln: {m[3]}', None)),
    (re.compile(r'^Faktorisera täljaren – nollställena (.*) ger faktorerna$'), lambda m: ('Faktorisera täljaren med hjälp av nollställena', f'Täljaren är noll när {m[1].replace(" och ", " och när ")}.')),
    (re.compile(r'^Faktorisera täljaren – bryt ut (.*)$'), lambda m: (f'Bryt ut {m[1]} ur täljaren', None)),
]
RUBRIK = re.compile(r'<p class="facit-rubrik">((?:(?!</p>).)*? – (?:(?!</p>).)*?)</p>')
okanda = set()


def ny(m):
    r = m[1]
    par = SPAR.get(r)
    for rx, f in REGLER:
        t = rx.match(r)
        if t and not par:
            par = f(t)
    if not par:
        okanda.add(r)
        return m[0]
    return f'<p class="facit-rubrik">{par[0]}</p>' + (f'<p>{par[1]}</p>' if par[1] else '')


# 1.424 hade kvar ett steg om en summa som uppgiften inte frågar efter.
SUMMA = re.compile(r'<li>(?:(?!<li>).)*?Ett enda värde – summan är talet självt.*?</li>', re.S)

LEDTRADAR = [(r'Vilka \(x\)-värden gör nämnaren noll? Addera dem.', r'För vilket \(x\) blir nämnaren noll?'),
             ('Arean är bas gånger höjd. Vilka är rektangelns två sidor? Lägg ihop dem och multiplicera med 2.',
              'Arean är bas gånger höjd. Vilka är då rektangelns två sidor? Hur får du omkretsen ur dem?')]


def rek(x):
    if isinstance(x, str):
        x = SUMMA.sub('', x)
        for a, c in LEDTRADAR:
            x = x.replace(a, c)
        return RUBRIK.sub(ny, x) if 'facit-rubrik' in x else x
    if isinstance(x, list):
        return [rek(v) for v in x]
    if isinstance(x, dict):
        return {k: rek(v) for k, v in x.items()}
    return x


for kurs in ('mato1', 'mato2'):
    k = Kortbyte(kurs)
    for uid in list(k.Q):
        q = k.kopia(uid)
        n = rek(q)
        if n != q:
            k.byt(n)
    k.spara('--skriv' in sys.argv)
print('okända:', okanda)
