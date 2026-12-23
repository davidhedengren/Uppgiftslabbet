# Omgång 63: storheter med index i löptext (Fₓ, vᵧ, R<sub>sol</sub>) som matematik, inga parenteser
# runt positiva tal i vektorsummor, enhetlig svarsrad och de sista styckena som upprepar rubriken.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro')
SKYDD = re.compile(r'(<svg.*?</svg>|<img[^>]*>|\\\(.*?\\\)|\\\[.*?\\\]|<code.*?</code>)', re.S)
MATTE = re.compile(r'(\\\(.*?\\\)|\\\[.*?\\\])', re.S)
INDEX = {'ₓ': 'x', 'ᵧ': 'y', 'ᵥ': 'v', 'ₜ': 't', 'ₖ': 'k', 'ₚ': 'p', 'ₕ': 'h'}
KOMP = re.compile(r'(?<![A-Za-z])(Δ?)([FvRshEy])([ₓᵧᵥₜₖₚₕ])(?:\s([≈=])\s([−-]?\d+(?:,\d+)?))?(?![₀-₉])')
SOL = re.compile(r'([LR])<sub>sol</sub>')

T = ''
HAND = {
'fy1': {
 '2.90': [('Vᵥ och Vₑ vara', '\\(V_v\\) och \\(V_e\\) vara')],
 '2.276': [('ρₛ − ρₐ', '\\(\\rho_s-\\rho_a\\)')],
 '4.259': [('S₁ + S₂ större än mg', '\\(F_{s1}+F_{s2}\\) större än \\(mg\\)'), ('S_1+S_2', 'F_{s1}+F_{s2}')],
 '6.127': [('p₂/p₁', '\\(\\dfrac{p_2}{p_1}\\)'), ('ρ₂/ρ₁', '\\(\\dfrac{\\rho_2}{\\rho_1}\\)')],
 '8.50': [('minustecknet i I₂', 'minustecknet i \\(I_2\\)'), ('Strömmen går in i det svagare batteriets pluspol. Det starkare batteriet laddar det svagare.', 'Strömmen går in i dess pluspol.')],
 '5.219': [('ΔEₖ = 0, så', '\\(\\Delta E_k=0\\), så')],
 '6.153': [('Totalt tryck räknas från vakuum, där trycket är noll.', 'I vakuum är trycket noll.')],
 '4.911': [('Klossen glider alltså ned.', 'Den glider alltså ned.')],
 '8.981': [('A och B stöter bort varandra, så B är negativ som A.', 'Därför är B negativ, precis som A.')],
},
'fy2': {
 '5.37': [('L<sub>B</sub>/L<sub>A</sub>', '\\(\\dfrac{L_B}{L_A}\\)')],
},
'ma1': {
 '0.530': [('6 m² räcker inte, så det behövs fyra burkar.', 'Det ska räcka till 7,2 m², så det behövs fyra burkar.')],
 '0.700': [('Tre steg till −3 från noll och åtta steg till', 'Från 0 är det först 3 steg och sedan 8 steg till')],
 '0.742': [('1\u00a0187 kr blir 1\u00a0200 kr, som delas på sex', 'Avrunda 1\u00a0187 kr till 1\u00a0200 kr och dela med 6')],
 '0.857': [('Dela lika på tre', 'Dela kostnaden på 3 personer')],
 '0.995': [('<p>Tiondelssiffran är 1.</p>', T)],
 '1.1563': [('Dotterns ålder nu: \\(x\\) år. Pappans: \\(3x\\) år. Om 21 år:', 'Pappan är nu \\(3x\\) år. Om 21 år är de')],
 '2.349': [('B är rimligare på lång sikt. Ingen', 'Därför är B rimligare. Ingen')],
 '2.643': [('Kulan landar när höjden är 0; sök grafens positiva nollställe', 'Kulan landar vid grafens positiva nollställe')
           , ('Kulan landar när \\(h(t)=0\\). Grafens positiva nollställe är', 'Där är höjden \\(h(t)=0\\).')],
 '2.644': [('Graferna skär varandra vid \\(t', 'Det sker vid \\(t')],
 '2.659': [(' Den andra sidan är \\(9-x\\).', T)],
 '2.668': [('Det dubbla värdet av \\(x\\) är \\(2x\\). Formeln', 'Dra det från 8. Formeln')],
 '2.734': [('a) Dela \\(x\\) med två och dra bort ett', 'a) Skriv regeln som en formel')],
 '3.114': [('Efter förändringen är lönerna lika.', 'De nya lönerna är lika stora.')],
 '5.677': [('Klasserna har mätt på olika sätt. När', 'När')],
 '5.683': [(' Åldern är en bakomliggande variabel.', T)],
 '6.74': [('Grafen skär \\(x\\)-axeln där \\(x=3\\).', 'Det är vid \\(x=3\\).')],
 '7.437': [('Tio liter vatten väger därför ungefär tio kilogram.', T)],
 '0.879': [('-(9)=', '-9=')],
 '1.443': [('(1{,}75)^2', '1{,}75^2')],
},
'matf1': {
 '1.805': [('Faktorn \\(n+1\\) minskas med tre', 'Faktorn \\(n+1\\) minskas med 3')],
 '3.63': [('lutning vid noll', 'lutning för \\(x=0\\)')], '3.64': [('lutningen vid noll', 'lutningen för \\(x=0\\)')],
 '3.312': [('lutningen vid noll', 'lutningen för \\(x=0\\)')], '3.329': [('lutningen vid noll', 'lutningen för \\(x=0\\)')],
 '3.353': [('Integralen som återstår är \\(e^x\\). Samla termerna:', 'Integralen som återstår är \\(e^x\\). Det ger')],
 '3.357': [('minus värdet vid noll', 'minus värdet vid 0')],
 '4.44': [('bara yₕ', 'bara \\(y_h\\)')],
 '4.522': [('funktionsvärdet vid noll', 'villkoret \\(y(0)=1\\)'), ('lutningen vid noll', 'villkoret \\(y^{\\prime}(0)=3\\)')],
},
'mato1': {
 '1.27': [('Där är \\(y\\)-värdet 0. Grafen skär \\(x\\)-axeln i punkterna A och C.', 'Det är i punkterna A och C.')],
 '1.32': [('Grafen skär \\(x\\)-axeln i punkterna A och C.', 'Det är i punkterna A och C.')],
 '1.1625': [('Sätt \\(u=|x-2|\\). Om', 'Om')],
 '2.539': [('\\(a\\) är en konstant. Derivera termerna var för sig.', 'Derivera termerna var för sig.'), ('<p>Skriv bråket som en negativ potens.</p>', T)],
 '2.1185': [('Derivatans graf skär \\(x\\)-axeln i \\(x=2\\).', 'Det är vid \\(x=2\\).')],
 '2.1230': [('Derivering minskar exponenten med ett', 'Derivering minskar exponenten med 1'), (' Exponenten ska minska med 1 vid derivering.', T)],
 '2.165': [('Graden minskar med ett:', 'Graden minskar med 1:')],
 '2.1585': [(' Den ligger under \\(x\\)-axeln mellan dem.', T)],
 '3.16': [('<p>Öka exponenten med 1 och dividera med den nya exponenten:</p>', T)],
 '3.58': [('Båda funktionerna har samma derivata \\(f\\). Derivatan av skillnaden blir därför', 'Båda funktionerna har samma derivata \\(f\\).')],
 '3.178': [('Båda funktionerna har samma derivata \\(f\\). Derivatan av skillnaden blir därför', 'Båda funktionerna har samma derivata \\(f\\).')],
 '3.283': [('Välj konstanten till noll och', 'Välj konstanten \\(C=0\\) och'), (' Vi kan därför välja konstanten till 0.', T)],
 '3.355': [('<p>Derivera funktionerna var för sig.</p>', T), ('Samma derivata ger samma ursprungliga funktion', 'Båda är primitiva funktioner till samma funktion'),
           ('De har samma derivata och är därför primitiva funktioner till \\(f(x)=3x^2-3\\).', 'De har samma derivata, \\(f(x)=3x^2-3\\).'),
           ('Termerna \\(x^3-3x\\) är lika. Skillnaden är därför bara skillnaden mellan konstanterna.', 'Termerna \\(x^3-3x\\) är lika och tar ut varandra.')],
 '3.1178': [('Toppen ligger vid \\(x=1\\), så', 'Där är tangenten horisontell, så')],
 '3.1223': [(' Sekantens lutning beräknas från \\(F\\):s värden.', T)],
 '3.1232': [(' \\(F\\) har stationära punkter där \\(f(x)=0\\).', ' Lös \\(f(x)=0\\).')],
 '3.1234': [('Ett minimum hos \\(f\\) blir ett maximum hos \\(h\\).', T)],
 '3.1245': [('en extra ton', 'ett extra ton')],
 '3.1307': [('Linjen skär \\(x\\)-axeln där \\(x=3\\).', 'Det är vid \\(x=3\\).')],
 '4.553': [('Triangelns inre vinkel B är därför', 'Vinkeln B är därför')],
 '4.563': [('Multiplicera sidlängden med fem', 'Beräkna omkretsen: \\(O=5a\\)'), ('Dela ett helt varv i fem medelpunktsvinklar', 'Dela ett helt varv i 5 medelpunktsvinklar')],
 '4.564': [('Vinkeln mellan visarna är alltså 50°. Cosinussatsen ger', 'Vinkeln är 120° − 70° = 50°.')],
 '4.566': [('Vinkeln A är trubbig. Cosinussatsen ger', 'Använd cosinussatsen.')],
 '4.660': [('Vinkeln mellan visarna</p>', 'Visarnas lägen klockan 4.30</p>')],
},
'mato2': {
 '2.736': [('Jämför med \\(4x+3\\): \\(a^2=4\\)', 'Det ger \\(a^2=4\\)')],
},
}


def komp(m):
    delta, st, ix, tecken, tal = m.groups()
    ut = ('\\Delta ' if delta else '') + st + '_' + INDEX[ix]
    if tal:
        ut += ('\\approx' if tecken == '≈' else '=') + tal.replace('−', '-').replace(',', '{,}')
    return '\\(' + ut + '\\)'


def parentes(m):
    """Tar bort parenteser runt positiva tal i en formel, men aldrig i funktionsvärden."""
    f = m.group(0)
    f = re.sub(r'(?<=[+{\]=])\((\d+(?:\{,\}\d+)?)\)(?=\^\d)', r'\1', f)
    return re.sub(r'(?<=\d)\+\((\d+(?:\{,\}\d+)?)\)', r'+\1', f)


def text(kurs, uid, s, svar=False):
    for a, b in HAND.get(kurs, {}).get(uid, []):
        if a in s and not (b and a in b and b in s):
            s = s.replace(a, b)
    s = re.sub(r'<p>\s+', '<p>', re.sub(r'<p>\s*</p>', '', s))
    if kurs in ('fy1', 'fy2') and uid != '9.49':
        delar = SKYDD.split(s)
        s = ''.join(d if i % 2 else SOL.sub(r'\\(\1_\\odot\\)', KOMP.sub(komp, d)) for i, d in enumerate(delar))
    if kurs == 'fy1':
        s = MATTE.sub(parentes, s)
    return re.sub(r'<strong>Svar: ((?:(?!</?strong>).)*)</strong></p>', r'<strong>Svar:</strong> \1</p>', s, flags=re.S)


def ga(kurs, uid, o):
    byten = {}
    for f in FALT:
        if isinstance(o.get(f), str):
            ny = text(kurs, uid, o[f])
            if ny != o[f]:
                byten[o[f]] = ny
                o[f] = ny
    for d in o.get('spelDelar') or []:
        ga(kurs, uid, d)
    for a in o.get('alternativ') or []:
        if isinstance(a, dict):
            fore = a.get('txt')
            ga(kurs, uid, a)
            if fore is not None and o.get('rättSvar') == fore:
                o['rättSvar'] = a['txt']


def main(skriv, visa):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        n = 0
        for gammal in list(k.bank):
            uid = gammal['id']
            q = k.kopia(uid)
            if visa:
                allt = str([q.get(f) for f in FALT]) + str(q.get('spelDelar'))
                for a, b in HAND.get(kurs, {}).get(uid, []):
                    if repr(a)[1:-1] not in allt:
                        print('SAKNAS', kurs, uid, a)
            ga(kurs, uid, q)
            if q != gammal:
                n += 1
                if '--ex' in sys.argv and n % 9 == 1:
                    for x, y in zip(re.split(r'(?=<p|\\\[)', gammal['s']), re.split(r'(?=<p|\\\[)', q['s'])):
                        if x != y: print(kurs, uid, '|', x[:150], '->', y[:150]); break
                k.byt(q)
        print(kurs, n)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--visa' in sys.argv)
