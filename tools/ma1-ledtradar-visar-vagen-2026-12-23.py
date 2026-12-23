"""Kvalitetslyft omgång 84: Ma1-ledtrådar som redan hade valt metod och ställt upp uträkningen.

"Vad är 9² + 12²?" gav bort att Pythagoras sats skulle användas. Nu frågar ledtråden efter sambandet.
Rena räkneuppgifter behåller sina räknefrågor. Dessutom rättas fel i flervalens kommentarer (Ma4 4.613, Matf1 2.717). Nyckel = kort eller kort + delkort.
Kör: python -X utf8 tools/ma1-ledtradar-visar-vagen-2026-12-23.py [--skriv]
"""
import copy, re, sys
sys.path.insert(0, __file__.rsplit('tools', 1)[0] + 'tools/sprak')
from strangbyte import Strangbyte

LED = {
    '1.176': 'Vilken bokstav i formeln står för 20 °C?',
    '1.443': 'Vilket av måtten ska kvadreras? Vad ska massan sedan delas med?',
    '1.923': r'Vad står \(b\) och \(h\) för i triangeln? Varför delar man med 2?',
    '2.36b': 'Pröva några hela år. När går populationen över 700 för första gången?',
    '2.93a': r'Vad står \(x\) för i formeln? Vilken del av priset betalar man alltid?',
    '2.218b': 'Hur mycket kostar varje arbetstimme? Vilken avgift tillkommer alltid?',
    '2.340': r'Hur höga är plantorna efter 4 veckor? Vilket tal ska stå i stället för \(x\)?',
    '2.365': r'Pröva med \(x=1\) och \(x=1{,}5\). Hur många gånger större blir \(y\)?',
    '2.411': r'Hur många gånger används faktorn 1,08 när \(x\) ökar med 2?',
    '2.541': r'Vad ger varje modell när \(x=4\)? Vilken del av uttrycket räknar du först?',
    '2.543': r'Vilket tal ska stå i stället för \(x\) i båda modellerna? Vad räknar du först i modell B?',
    '3.88c': 'Vad är hyran efter tre höjningar? Vad ska du jämföra den med?',
    '3.108': 'Vilken förändringsfaktor har höjningen, och vilken har sänkningen? Vad händer med priset totalt?',
    '3.257': 'Hur många gånger på ett år läggs räntan på 2 % till? Vad blir den totala faktorn?',
    '3.488': 'Vilka två förändringsfaktorer hör till höjningen och sänkningen? Hur slår man ihop dem?',
    '3.497': 'Vilken förändringsfaktor hör till 12 %? Hur många gånger används den?',
    '3.512': 'Vad blir den totala faktorn om ökningen är 10 % varje år i tre år?',
    '4.75': 'Är den tredje sidan en katet eller hypotenusan? Vilken sats hör till en rätvinklig triangel?',
    '4.77a': 'Vilken sats gäller mellan kateterna och hypotenusan?',
    '4.104': 'Hur långt åt höger åker skidåkaren? Hur långt nedåt?',
    '4.133': 'Vilka två kateter bildar vektorns koordinater? Vilken sida är förflyttningen?',
    '4.150b': r'Vilken vektor går du längs när riktningen är motsatt och längden tre gånger så stor?',
    '4.150c': 'Vilken vektor motsvarar hela sträckan? Hur får man en vektors längd av koordinaterna?',
    '4.165': 'När garderoben reses är det diagonalen som måste få plats. Vilken triangel ger dess längd?',
    '4.167b': 'Vilken sida i den lilla triangeln är tornet? Vilken trigonometrisk kvot innehåller den och avståndet?',
    '4.206': 'Vilken sida i triangeln är stegen? Var finns den räta vinkeln?',
    '4.236': 'Hur långt har man gått i sidled totalt? Hur långt uppåt?',
    '4.401': 'Vilken sats ger en rektangels diagonal? Vilka mått behövs för varje plåt?',
    '4.408': 'Vilken triangel bildar skolgårdens sidor och den sneda vägen?',
    '4.409': 'Vilka sidor i triangeln är masten och avståndet på marken? Vilken sida är vajern?',
    '4.416': 'Vilka två sidor är kända? Vilket samband gäller mellan sidorna i en rätvinklig triangel?',
    '4.417': 'Är den okända sidan längst eller kortast? Hur hänger den ihop med kateterna?',
    '4.418': 'Vad säger Pythagoras sats om kateterna och hypotenusan? Går roten jämnt ut här?',
    '4.465': 'Vad ligger mitt emellan ändpunkternas \\(x\\)-koordinater? Gör likadant med \\(y\\)-koordinaterna.',
    '4.477': 'Hur många rutor flyttas pjäsen åt höger? Hur många uppåt?',
    '4.482': r'Var hamnar du om du först går \(\vec u\) och sedan \(\vec v\)?',
    '4.483': r'Vilka koordinater hör ihop när två vektorer adderas?',
    '4.529': 'Hur räknar man ut arean av en parallelltrapets? Vilka mått är de parallella sidorna?',
    '4.599': 'Väggarna möts i en rät vinkel. Vilken sida i triangeln är avståndet mellan märkena?',
    '4.704': 'Vilken form har bassängen? Vilka tre mått bestämmer volymen?',
    '4.772': 'Hur långt åt höger och hur långt uppåt ligger karusellen från entrén?',
    '4.778': 'Vilka två vektorer tar dig från A till C, via B?',
    '4.820': 'Var hamnar du om du startar i A och följer vektorn?',
    '5.56b': 'Vad är sannolikheten för först röd och sedan blå när kulan läggs tillbaka? Hur många ordningar ger olika färg?',
    '5.139a': 'Vad är sannolikheten att vinna en gång? Påverkar det första försöket det andra?',
    '5.252b': 'Hur stor del av låtarna är svenska? I hur många ordningar kan en svensk och en annan låt komma?',
    '5.261a': 'Vad är motsatsen till minst en träff? Hur stor är sannolikheten att missa ett försök?',
    '5.266a': 'Hur kombinerar man sannolikheterna när båda ska inträffa och de inte påverkar varandra?',
    '5.427': 'Hur kombinerar man sannolikheterna när hon ska sätta både det första, det andra och det tredje?',
    '7.24a': 'Hur stor yta räcker en liter till? Hur många liter har du?',
    '7.32b': 'Hur stor kraft ger lasten? Är den större än regeln tillåter?',
    '7.63': r'Vilka värden ska stå i stället för \(a\) och \(b\) i formeln?',
    '7.73b': r'Vilket värde har \(\Delta T\)? Hur många Wh är en kWh?',
    '7.75a': 'Hur kort kan varje bit vara? Hur lång kan den vara?',
    '7.177': 'Vilka runda tal ligger nära 82 och 24,5? Är det exakta svaret större eller mindre än överslaget?',
    '7.206': 'Hur många centimeter i verkligheten motsvarar 1 cm på ritningen?',
    '7.212': 'Rita en rektangel och halvera båda sidorna. Hur stor del av arean är kvar?',
    '0.997': 'Hur många milligram går det på varje kilogram? Vilken siffra avgör avrundningen till tiondelar?',
    '3.607': 'Vad är den totala förändringsfaktorn för båda åren? Vilken årlig faktor ger samma resultat om den används två gånger?',
    '3.645': 'Vilken förändringsfaktor hör till varje år? Hur slår man ihop dem?',
    '1.1546': r'Vilket värde har \(C\)? Vad händer med tecknet när du multiplicerar?',
    '1.1828a': r'Vilket värde har \(E\)? Vilken del av kostnaden är fast?',
    '1.1829b': r'Vad står \(t\) för? Vilken del av kostnaden beror inte på tiden?',
    '1.1831b': 'Hur mycket rör går åt till ytan? Vad tillkommer?',
}

# fel och stela formuleringar från stickprovet; i Ma4 är talet i matematik även i löptext
BYT = {
    'fy1': {
        '9.163': [('Gamma har lägre viktfaktor i den givna jämförelsen.', 'Gammastrålning har lägre viktfaktor än alfastrålning, så den ekvivalenta dosen blir mindre.')],
        '9.244': [('Det är inget atomärt område.', 'Någon sådan del finns inte i en atom.'), ('Där finns elektroner.', 'Där finns bara elektroner.')],
    },
    'fy2': {
        # frågan stod i inledningen och delarna var bara villkor
        '5.16': [('<p>Hur långt är det från kameran till markeringen?</p>', ''),
                 ('Synvinkeln är 2,0°.', 'Hur långt är det från kameran till markeringen när synvinkeln är 2,0°?'),
                 ('Synvinkeln är 2,0 bågminuter.', 'Hur långt är det till markeringen när synvinkeln är 2,0 bågminuter?'),
                 ('Synvinkeln är 2,0 bågsekunder.', 'Hur långt är det till markeringen när synvinkeln är 2,0 bågsekunder?')],
    },
    'ma1': {'4.47': [('Tangens har inte samma komplementvinkelrelation som sinus och cosinus.', r'\(\tan65^\circ\) är större än 1, och det kan sinus för en vinkel aldrig vara.')]},
    'matf1': {'2.717': [('Om inte Q så inte P.', 'Både förutsättningen och slutsatsen har negerats, och de har bytt plats.'),
                        (r'Det är omvändningens negation, och den är falsk \((x=-2)\).', r'Båda delarna har negerats men inte bytt plats. Påståendet är falskt, eftersom även \(x=-2\) ger \(x^2=4\).'),
                        (r'Det är omvändningen, och den är falsk \((x=-2)\).', r'Det är omvändningen, och den är falsk. För \(x=-2\) är \(x\ne2\), men \(x^2=4\).')]},
    'mato2': {
        '4.07': [('Använd definitionen av i</p>', r'Använd definitionen av \(i\)</p>')],
        '4.413': [('Vilket argument har talet i?', r'Vilket argument har talet \(i\)?')],
        '4.645': [('Multiplicera slutpunkten med i</p>', r'Multiplicera slutpunkten med \(i\)</p>')],
        '4.682': [('talet framför i.', r'talet framför \(i\).')],
        '4.613': [(r'B har argumentet 60°, alltså \(z^2\).', 'B har argumentet 60°. Argumentet ska multipliceras med 3, och 3 · 40° = 120°.'),
                  ('C har argumentet 80°.', r'C har argumentet 80°, alltså \(z^2\).')],
        '1.703': [(r'Därför fel att dela med \(\sin x\)', r'Därför blir det fel att dela med \(\sin x\)')],
    },
}


def strangar(o, a, b):
    if isinstance(o, str): return o.replace(a, b)
    if isinstance(o, list): return [strangar(x, a, b) for x in o]
    if isinstance(o, dict): return {k: strangar(v, a, b) for k, v in o.items()}
    return o


def main():
    skriv = '--skriv' in sys.argv
    for kurs, kort in BYT.items():
        m = Strangbyte(kurs)
        for i, par in kort.items():
            ny = copy.deepcopy(m.kopia(i)); fore = copy.deepcopy(ny); text = repr(fore)
            for a, b in par:
                ny2 = strangar(ny, a, b)
                if ny2 == ny and repr(b)[1:-1] not in text: print('  hittades inte:', kurs, i, a)
                ny = ny2
            if ny != fore: m.byt(ny)
        m.spara(skriv)
    k = Strangbyte('ma1'); kvar = dict(LED)
    for i in sorted({re.match(r'[\d.]+', x).group(0) for x in LED}):
        ny = copy.deepcopy(k.kopia(i)); fore = copy.deepcopy(ny)
        if i in LED:
            gammal = ny['ledtrad']; ny['ledtrad'] = f'<p>{LED[i]}</p>' if gammal.startswith('<p>') else LED[i]; kvar.pop(i)
        for d in ny.get('spelDelar') or []:
            n = i + d['etikett'].rstrip(')')
            if n in LED: d['ledtrad'] = f'<p>{LED[n]}</p>' if (d.get('ledtrad') or '').startswith('<p>') else LED[n]; kvar.pop(n)
        if ny != fore: k.byt(ny)
    assert not kvar, kvar
    k.spara(skriv)


if __name__ == '__main__': main()
