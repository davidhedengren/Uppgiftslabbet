"""AI-banken, maskininlärning (4.*): språkgranskning 2026-12-14.

Användaren: ”Granska frågorna, språket och om det är något du tyker låter maskinskrivet eller AI-genererat.
Ändra så det blir vanligt språk.” Se agent/AI_ML_SPRAK_2026-12-14.md.

1. Mallfraser: ”Positiv klass är …”, ”(accuracy)”, ”(täckningen)”, ”Hur stor är …?” blandat med ”Beräkna …”,
   ”AI:n använder k närmaste grannar (kNN).”, ”En AI …” i nästan varje uppgift och ”alltså …”-förklaringar.
2. Maskinellt sammansatta kommentarer i kNN: ”1 av de 1 närmaste är stannar kvar.”, ”Bara 0 av de 3 …”.
3. Inledningar som bara är en lärobokssats (4.16, 4.33, 4.35, 4.47) och en uppgift som hänvisar till en annan (4.89).
4. 4.96–4.111 (påfyllnaden 2026-12-04) är omskrivna: de använde residual, valideringsdata, derivata,
   förlustfunktion, η och gradient, som inte används i AI1 (beslut 2026-11-12), och saknade kommentarer till
   alternativen. Svaren är oförändrade.

Inga svar, nivåer eller ID:n ändras, utom texten i ett rätt alternativ i 4.13 c. Idempotent.
  python tools/ai-ml-sprak-2026-12-14.py [--fristaende] [--skriv]
  --fristaende kör bara 4.96–4.111 utan äldre språkbyten på delkort.
"""
import json
import os
import re
import sys

BANK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uppgifterai.js')


def strangar(o, f):
    """Kör f på alla strängar i o och returnerar det nya objektet."""
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [strangar(x, f) for x in o]
    if isinstance(o, dict):
        return {k: strangar(v, f) for k, v in o.items()}
    return o


def antal(u, s):
    n = 0

    def räkna(x):
        nonlocal n
        n += x.count(s)
        return x
    strangar(u, räkna)
    return n


def byt(u, old, new):
    """Byt overallt i uppgiften (text, delkort, alternativ, facit). Idempotent."""
    if antal(u, old) == 0:
        assert new and antal(u, new) > 0, (u['id'], old)
        return u
    return strangar(u, lambda x: x.replace(old, new))


def byt_re(u, pat, f):
    return strangar(u, lambda x: re.sub(pat, f, x))


# ---------------------------------------------------------------- 1–3: befintliga uppgifter
POSITIV = {
    '4.20': 'Spam', '4.21': 'Cancer', '4.22': 'Katt', '4.23': 'Bedrägeri', '4.24': 'Att det är ägaren',
    '4.25': 'Fotgängare', '4.26': 'Burk', '4.27': 'Fusk', '4.28': 'Att orden sägs', '4.29': 'Ogräs', '4.34': 'Halsfluss',
}
KNN_NY = {
    '4.60': 'Den nya frukten', '4.61': 'Den nya kunden', '4.63': 'Den nya filmen', '4.64': 'Den nya svampen',
    '4.65': 'Den nya låten', '4.66': 'Det nya mejlet',
}
TAL = {0: 'Ingen', 1: 'En', 2: 'Två', 3: 'Tre'}
ORD = {3: 'tre'}

BYT = {
    '4.04': [('Vad är en etikett i träningsdatan för övervakad inlärning?',
              'En modell ska lära sig känna igen djur på bilder. Vad är en etikett i träningsdatan?'),
             ('Det finns ingen belöning, bara data som ska delas in i grupper.',
              'Det finns ingen belöning, bara köp som jämförs med varandra.')],
    '4.08': [('Det är det som sker i träningen.', 'Modellen ändras lite i taget tills den gör få fel på exemplen.')],
    '4.13': [('Träna på inspelningar från personer i alla åldrar, av alla kön och med olika dialekter',
              'Träna på inspelningar av både barn och vuxna, kvinnor och män, med olika dialekter')],
    '4.30': [('En klassificeringsmatris har fyra rutor. Här gäller den ett test för en sjukdom, där positiv betyder sjuk.',
              'Klassificeringsmatrisen gäller ett test för en sjukdom. Sjuk räknas som positivt.')],
    '4.31': [('En lat modell säger alltid ”äkta” om alla 1 000 kortköp, varav 20 egentligen är bedrägerier.',
              'En lat modell säger ”äkta” om alla 1 000 kortköp. Egentligen är 20 av köpen bedrägerier.')],
    '4.35': [('avgör om det brinner (positiv) eller inte.', 'avgör om det brinner. Brand räknas som positivt.'),
             ('avgör om ett mejl är spam (positiv) eller inte.', 'avgör om ett mejl är spam. Spam räknas som positivt.'),
             ('avgör om en svamp är ätlig (positiv) eller inte.', 'avgör om en svamp är ätlig. Att svampen är ätlig räknas som positivt.')],
    '4.40': [('En AI har anpassat linjen', 'Man har anpassat linjen'),
             ('Hur stort är modellens fel den dagen, alltså verkligt värde minus förutsagt värde?',
              'Beräkna modellens fel den dagen (verkligt minus förutsagt värde).'),
             ('Hur stort är modellens medelkvadratfel, alltså medelvärdet av felen i kvadrat för de fyra dagarna?',
              'Medelkvadratfelet är medelvärdet av felen i kvadrat. Beräkna det för de fyra dagarna.')],
    '4.41': [('En AI ska förutsäga priset på en lägenhet utifrån ytan. Den använder modellen',
              'Priset på en lägenhet förutsägs utifrån ytan med modellen')],
    '4.42': [('En AI har studerat elevers studietid och provresultat. Den har anpassat modellen',
              'Ur elevers studietid och provresultat har man fått fram modellen'),
             ('Hur stort är modellens fel för eleven, alltså verkligt värde minus förutsagt värde?',
              'Beräkna modellens fel för eleven (verkligt minus förutsagt värde).')],
    '4.44': [('En AI har lärt sig hur fort batteriet', 'En modell beskriver hur fort batteriet')],
    '4.45': [('Två AI-modeller föreslår', 'Två modeller föreslår'),
             ('Bestäm medelkvadratfelet för linje A, alltså medelvärdet av felen i kvadrat.',
              'Bestäm medelkvadratfelet (medelvärdet av felen i kvadrat) för linje A.')],
    '4.46': [('En AI förutsäger hur mycket el', 'En modell förutsäger hur mycket el'),
             ('Den använder modellen förbrukning', 'Modellen är förbrukning'),
             ('Hur stort är modellens fel den dag då det var 10 °C ute, alltså verklig förbrukning minus förutsagd?',
              'Beräkna modellens fel den dag då det var 10 °C ute (verklig minus förutsagd förbrukning).')],
    '4.47': [('En AI hittar ett tydligt samband: dagar då många glassar säljs drunknar också fler människor.',
              'Data visar ett tydligt samband: de dagar då många glassar säljs drunknar fler människor.')],
    '4.60': [('En AI sorterar frukt utifrån', 'Frukter sorteras utifrån')],
    '4.67': [('En AI jämför frukter med kNN.', 'Frukter jämförs med kNN.')],
    '4.72': [('En AI grupperar mätningarna med k-means', 'Mätningarna grupperas med k-means')],
    '4.75': [('Två olika grupperingar ska jämföras med summan av alla avstånd i kvadrat från varje kund till det närmaste centrumet.',
              'Två grupperingar jämförs med summan av avstånden i kvadrat från varje kund till närmaste centrum.')],
    '4.89': [('En annan vanlig aktiveringsfunktion är ReLU. ReLU skickar ut z',
              'ReLU är en vanlig aktiveringsfunktion. Den skickar ut z')],
    '4.94': [('Man vill välja bias b så att neuronen gör olika saker.', 'Bias b kan väljas fritt.')],
    '4.95': [('Den andra tar h som indata och räknar ut = ReLU(3h − 2).',
              'Den andra tar h som indata och skickar ut ReLU(3h − 2).'),
             ('<p class="facit-rubrik">ut = ReLU(3h − 2)</p>', '<p class="facit-rubrik">Utdata = ReLU(3h − 2)</p>')],
}

# Inledningar som bara är en lärobokssats tas bort (papperstexten och den gemensamma inledningen i Kunskapsgymmet).
INLEDNING_BORT = {
    '4.16': 'En modell kan vara överanpassad eller underanpassad.',
    '4.33': 'Precision och recall är två mått på hur bra en modell är.',
    '4.47': 'En AI kan använda linjär regression för att hitta samband i data.',
}


def knn_kommentar(m):
    bara, n, k, klass = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
    if k == 1:
        return f'Den närmaste grannen hör till klassen ”{klass}”.'
    if n == k:
        return f'Alla {ORD[k]} närmaste grannarna hör till klassen ”{klass}”.'
    return f'{"Bara en" if bara and n == 1 else TAL[n]} av de {ORD[k]} närmaste grannarna hör till klassen ”{klass}”.'


def befintliga(u):
    i = u['id']
    if i in POSITIV:
        u = byt_re(u, r'Positiv klass är [^.<]+\.', lambda m: POSITIV[i] + ' räknas som positivt.')
    if '4.20' <= i <= '4.29' and len(i) == 4:
        for old, new in [(' (accuracy)', ''), (' (täckningen)', ''),
                         ('Hur stor är träffsäkerheten?', 'Beräkna träffsäkerheten.'),
                         ('Hur stor är recall?', 'Beräkna recall.')]:
            u = strangar(u, lambda x, o=old, n=new: x.replace(o, n))
    if i in KNN_NY:
        u = byt(u, 'AI:n använder k närmaste grannar (kNN).', KNN_NY[i] + ' klassas med k närmaste grannar (kNN).')
        u = byt_re(u, r'(Bara )?(\d) av de (\d) närmaste är ([^.<"]+)\.', knn_kommentar)
        u = byt_re(u, r'Den närmaste grannen, (P\d+), är ([^.<"]+)\.',
                   lambda m: f'Den närmaste grannen, {m.group(1)}, hör till klassen ”{m.group(2)}”.')
    for old, new in BYT.get(i, []):
        u = byt(u, old, new)
    if i in INLEDNING_BORT:
        p = '<p>' + INLEDNING_BORT[i] + '</p>'
        u['t'] = u['t'].replace(p, '')
        if u.get('spelIntro') == p:
            u['spelIntro'] = ''
        assert INLEDNING_BORT[i] not in json.dumps(u, ensure_ascii=False), i
    if i == '4.94':
        # ”Ge exempel på …” är en uppmaning på papper; delkorten frågar ”Vilket bias …?” och behåller frågetecknet.
        for slut in ['när båda indata är 1?</p>', 'även när båda indata är 0?</p>']:
            u['t'] = u['t'].replace(slut, slut.replace('?', '.'))
        assert '?' not in re.sub(r'<svg[\s\S]*?</svg>', '', u['t']) and all(d['fraga'].rstrip('</p>').endswith('?') for d in u['spelDelar'][1:]), u['t']
    if i == '4.35':
        # En gemensam fråga med ”Motivera.” en gång på papper (AI_SPRAKGRANSKNING_2026-12-02).
        gammal = '<p>Vilket fel som är värst beror på vad modellen används till.</p>'
        ny = '<p>Vilket fel är allvarligast i varje fall, falskt positivt eller falskt negativt? Motivera.</p>'
        u['t'] = u['t'].replace(gammal, ny)
        for s in [' Vilket fel är allvarligast, falskt positivt eller falskt negativt? Motivera.',
                  ' Vilket fel är oftast allvarligast för användaren, falskt positivt eller falskt negativt? Motivera.']:
            u['t'] = u['t'].replace(s, '')
        if u.get('spelIntro') == gammal:
            u['spelIntro'] = ''
        assert u['t'].startswith(ny) and u['t'].count('Motivera') == 1 and not u['spelIntro'], u['t']
    return u


# ---------------------------------------------------------------- 4: 4.96–4.111
def facit(steg, svar, alternativ=None):
    h = '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
    h += ''.join(f'<li><p class="facit-rubrik">{r}</p><p>{t}</p></li>' for r, t in steg)
    h += f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p>'
    if alternativ:
        h += '<ul>' + ''.join(f'<li><strong>{a["txt"].rstrip(".")}:</strong> {a["kommentar"]}</li>' for a in alternativ) + '</ul>'
    return h + '</div>'


def p(*rader):
    return ''.join(f'<p>{r}</p>' for r in rader)


def tabell(rubriker, rader):
    h = '<table class="data"><thead><tr>' + ''.join(f'<th scope="col">{r}</th>' for r in rubriker) + '</tr></thead><tbody>'
    h += ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return h + '</tbody></table>'


def kommentera(u, kommentarer):
    assert [a['txt'] for a in u['alternativ']] == list(kommentarer), (u['id'], [a['txt'] for a in u['alternativ']])
    for a in u['alternativ']:
        a['kommentar'] = kommentarer[a['txt']]
    return u['alternativ']


def nya(u):
    i = u['id']
    if i == '4.96':
        u['t'] = p('Ett arkiv har tusentals ljudinspelningar, men ingen har märkt vad de innehåller. '
                   'Inspelningar med liknande ljud ska samlas i grupper. Vilken sorts inlärning är det?')
        u['ledtrad'] = p('Finns det ett känt svar till varje inspelning?')
        alt = kommentera(u, {
            'Oövervakad inlärning': 'Inspelningarna saknar etiketter, och algoritmen hittar grupperna själv.',
            'Övervakad inlärning': 'Då skulle varje inspelning ha en etikett med rätt svar.',
            'Förstärkningsinlärning': 'Det finns ingen belöning, bara inspelningar som ska delas in i grupper.'})
        u['s'] = facit([('Inga etiketter, bara grupper',
                         'Ingen har märkt inspelningarna. Algoritmen ska själv hitta vilka som låter lika.')],
                       'Oövervakad inlärning.', alt)
    elif i == '4.97':
        u['t'] = p('En app ska känna igen fågelarter, även hos fåglar som den aldrig har sett. Varje fågel har '
                   'filmats, och ur varje film har man tagit 50 bilder som är nästan likadana. Hur ska bilderna delas '
                   'upp i träningsdata och testdata för att testet ska bli rättvist?')
        u['ledtrad'] = p('Bilderna ur samma film är nästan likadana. Vad händer om några av dem hamnar i träningsdatan '
                         'och några i testdatan?')
        alt = kommentera(u, {
            'Lägg var tionde bild ur varje film i testgruppen.':
                'Då finns nästan likadana bilder av samma fågel i träningsdatan, och testet blir för lätt.',
            'Låt varje bild ingå i båda grupperna.': 'Då testas appen på bilder som den redan har tränat på.',
            'Lägg alla bilder av en viss fågel i samma grupp, antingen träning eller test.':
                'Då testas appen på fåglar som den inte har sett.'})
        u['s'] = facit([('Testet ska visa hur appen klarar nya fåglar',
                         'Appen ska användas på fåglar som den aldrig har sett. Då måste testbilderna visa andra fåglar '
                         'än träningsbilderna.'),
                        ('Bilder ur samma film är nästan likadana',
                         'Om samma fågel finns i både träning och test har appen redan sett nästan samma bild. '
                         'Testresultatet blir då bättre än appen egentligen är.')],
                       'Lägg alla bilder av en viss fågel i samma grupp, antingen träning eller test.', alt)
    elif i == '4.98':
        u['t'] = p('En modell har tränats olika länge. Tabellen visar felet på träningsdata och på testdata efter tre '
                   'träningar, från den kortaste till den längsta. Efter vilken träning fungerar modellen bäst på nya data?') + \
            tabell(['Träning', 'Fel på träningsdata', 'Fel på testdata'],
                   [['1', '20 %', '15 %'], ['2', '9 %', '9 %'], ['3', '2 %', '13 %']])
        u['kgInstruktion'] = 'Svara med träningens nummer.'
        u['ledtrad'] = p('Vilken kolumn visar hur modellen klarar data som den inte har tränat på?')
        u['s'] = facit([('Felet på testdata visar hur modellen klarar nya data',
                         'Felen på testdata är 15 %, 9 % och 13 %. Det minsta är 9 %, efter träning 2.'),
                        ('Längst träning ger överanpassning',
                         'Efter träning 3 är felet på träningsdata nästan borta, men felet på testdata har ökat. '
                         'Modellen har börjat lära sig träningsdatan utantill.')],
                       'Träning 2.')
    elif i == '4.99':
        u['t'] = p('Ett växthus öppnar och stänger sina luckor automatiskt. Efter varje val får systemet poäng efter '
                   'hur nära den önskade temperaturen det blev. Ingen talar om i förväg vilken lucka som borde öppnas. '
                   'Vad i beskrivningen är belöningen?')
        u['ledtrad'] = p('Vad får systemet tillbaka efter att det har valt?')
        alt = kommentera(u, {
            'Poängen efter justeringen': 'Poängen visar hur bra valet var, och systemet lär sig av den.',
            'Valet av lucka': 'Det är systemets handling, inte belöningen.',
            'Temperaturen före justeringen': 'Den mäter systemet innan det väljer.'})
        u['s'] = facit([('Belöningen kommer efter handlingen',
                         'Systemet väljer en lucka och får sedan poäng. Poängen visar hur bra valet var, och det är den '
                         'som systemet lär sig av.')],
                       'Poängen efter justeringen.', alt)
    elif i == '4.100':
        u['t'] = p('Enligt en modell ska en bussresa ta 23 minuter, men resan tar 28 minuter.',
                   'Beräkna modellens fel genom att ta den verkliga restiden minus den förutsagda.')
        u.pop('kgInstruktion', None)
        u['svarEnhet'] = 'min'
        u['ledtrad'] = p('Resan tog längre tid än modellen trodde. Blir felet positivt eller negativt?')
        u['s'] = facit([('Modellens fel: verkligt − förutsagt',
                         '28 − 23 = 5 minuter. Felet är positivt, eftersom resan tog längre tid än modellen förutsade.')],
                       '5 minuter.')
    elif i == '4.101':
        u['t'] = p('Två modeller har testats på samma tre exempel. I tabellen visas felen för varje modell.',
                   'Jämför modellernas medelkvadratfel. Hur stort är det lägre av de två värdena?') + \
            tabell(['Modell', 'Fel 1', 'Fel 2', 'Fel 3'], [['A', '−2', '2', '−2'], ['B', '0', '0', '4']])
        u['ledtrad'] = p('Kvadrera felen och ta medelvärdet för varje modell.')
        u['s'] = facit([('Kvadrera felen',
                         'A: (−2)² = 4, 2² = 4 och (−2)² = 4. B: 0² = 0, 0² = 0 och 4² = 16.'),
                        ('Medelkvadratfel: medelvärdet av felen i kvadrat',
                         'A: (4 + 4 + 4)/3 = 4. B: (0 + 0 + 16)/3 ≈ 5,3. Det stora felet hos B väger tungt när det '
                         'kvadreras.')],
                       '4 (modell A).')
    elif i == '4.102':
        u['t'] = p('En modell tränas med gradientnedstigning och regeln w<sub>ny</sub> = w − α · lutning. Just nu är '
                   'w = 3, lutningen är −4 och α = 0,25. Vilket värde får w efter ett steg?')
        u['ledtrad'] = p('Lutningen är negativ. Vad händer när man drar bort ett negativt tal?')
        u['s'] = facit([('Regeln: w<sub>ny</sub> = w − α · lutning',
                         'w<sub>ny</sub> = 3 − 0,25 · (−4) = 3 + 1 = 4'),
                        ('Varför ökar w?',
                         'Lutningen är negativ. När vi drar bort −1 ökar vikten med 1. Om steget är för stort '
                         'kan vi passera den punkt där felet är minst.')],
                       '4.')
    elif i == '4.103':
        u['t'] = p('En modell har en enda vikt w. Vid det nuvarande värdet på w är felets lutning positiv.',
                   'Hur ska w ändras för att ett litet steg ska ge ett mindre fel?')
        u['ledtrad'] = p('Tänk dig grafen med w på den horisontella axeln. Åt vilket håll lutar kurvan uppåt?')
        alt = kommentera(u, {
            'Öka w.': 'Ett litet steg åt höger på kurvan gör felet större eftersom lutningen är positiv.',
            'Behåll w på samma värde.': 'Med samma vikt blir felet oförändrat. Åt vilket håll går kurvan nedåt?',
            'Minska w.': 'Kurvan stiger åt höger. Ett litet steg åt vänster ger därför ett mindre fel.'})
        u['s'] = facit([('Positiv lutning vid det nuvarande värdet på w',
                         'Kurvan stiger åt höger. För att komma nedåt tar vi ett litet steg åt vänster. '
                         'Då minskar w.')],
                       'Minska w.', alt)
    elif i == '4.104':
        u['t'] = p('En ny punkt ska klassas med kNN. Tabellen visar de fem närmaste grannarna i ordning, med den '
                   'närmaste först. Vilket är det minsta udda k som gör att punkten klassas som blå?') + \
            tabell(['Granne', '1', '2', '3', '4', '5'], [['Klass', 'Röd', 'Blå', 'Blå', 'Röd', 'Röd']])
        u['ledtrad'] = p('Pröva k = 1, k = 3 och så vidare.')
        u['s'] = facit([('k = 1', 'Den närmaste grannen är röd, så punkten blir röd.'),
                        ('k = 3', 'De tre närmaste är röd, blå och blå. Två av tre är blå, så punkten blir blå.')],
                       'k = 3.')
    elif i == '4.105':
        u['t'] = p('En kNN-modell beskriver föremål med längd i meter och massa i kilogram. Någon byter till att mäta '
                   'längden i centimeter men behåller kilogram. Vad händer med längdskillnaderna när avstånden räknas ut?')
        u['ledtrad'] = p('Hur många centimeter är 1 meter?')
        alt = kommentera(u, {
            'De blir 100 gånger så stora.': '1 m blir 100 cm, så samma skillnad ger ett 100 gånger så stort tal.',
            'De blir 100 gånger så små.': 'Det vore att byta från centimeter till meter.',
            'De är oförändrade.': 'Föremålen är lika långa som förut, men talen blir större, och det är talen som räknas.'})
        u['s'] = facit([('1 m = 100 cm',
                         'En längdskillnad på 0,5 m blir 50 cm. Talet blir 100 gånger så stort, medan massan har samma '
                         'tal som förut.'),
                        ('Längden styr nu mer av avståndet',
                         'Längdskillnaderna väger tyngre i avståndet, och vilka grannar som är närmast kan ändras.')],
                       'De blir 100 gånger så stora.', alt)
    elif i == '4.106':
        u['t'] = p('Ett kluster har tre punkter på en tallinje, och centrum ligger i 8. Punkten 14 läggs till i '
                   'klustret. Var hamnar centrum när det flyttas till medelvärdet av de fyra punkterna?')
        u['kgInstruktion'] = 'Svara i decimalform.'
        u['ledtrad'] = p('Centrum 8 är medelvärdet av tre punkter. Vad är då deras summa?')
        u['s'] = facit([('Summan av de tre punkterna', 'Medelvärdet är 8, så summan är 3 · 8 = 24.'),
                        ('Nytt centrum: medelvärdet av alla fyra punkter', '(24 + 14)/4 = 38/4 = 9,5')],
                       '9,5.')
    elif i == '4.107':
        u['t'] = p('Två kluster på en tallinje har centrum i 2 och 10. Punkten 7 tilldelas närmaste centrum. Hur långt '
                   'är det från punkten till det centrumet?')
        u['ledtrad'] = p('Beräkna avståndet till båda centrumen.')
        u['s'] = facit([('Avstånd till båda centrumen',
                         'Till 2: 7 − 2 = 5. Till 10: 10 − 7 = 3. Närmast är centrum 10.')],
                       '3.')
    elif i == '4.108':
        u['t'] = p(r'En neuron räknar ut \(z=2x-y+b\). Med x = 3 och y = 4 ska z bli 7. Vilket bias b behövs?')
        u['ledtrad'] = p('Räkna först ut 2x − y.')
        u['s'] = facit([('Viktad summa', '2 · 3 − 4 = 2'),
                        ('z = viktad summa + b', '2 + b = 7 ger b = 5.')],
                       'b = 5.')
    elif i == '4.109':
        u['t'] = p('Tre neuroner använder ReLU. ReLU skickar ut z om z är positivt och annars 0. Neuronerna har '
                   'z = −3, z = 0 och z = 5. Vad blir summan av det som de tre neuronerna skickar ut?')
        u['ledtrad'] = p('Bestäm först vad varje neuron skickar ut.')
        u['s'] = facit([('ReLU för varje neuron', 'z = −3 ger 0, z = 0 ger 0 och z = 5 ger 5.'),
                        ('Lägg ihop', '0 + 0 + 5 = 5')],
                       '5.')
    elif i == '4.110':
        u['t'] = p(r'En neuron skickar ut 1 när \(3x-8\ge 0\) och annars 0. Vilket är det minsta heltal x som gör att '
                   'neuronen skickar ut 1?')
        u['ledtrad'] = p('Lös 3x − 8 ≥ 0, eller pröva heltal ett i taget.')
        u['s'] = facit([('Pröva heltal',
                         'x = 2: 3 · 2 − 8 = −2, som är mindre än 0. x = 3: 3 · 3 − 8 = 1, som är minst 0.')],
                       'x = 3.')
    elif i == '4.111':
        u['t'] = p(r'Två neuroner får samma indata x. Den första räknar ut \(h=2x+1\). Den andra räknar ut \(z=h-x\). '
                   'Hur mycket ökar z när x ökar med 4?')
        u['ledtrad'] = p('Sätt in h = 2x + 1 i z = h − x.')
        u['s'] = facit([('Skriv z med bara x', 'z = (2x + 1) − x = x + 1'),
                        ('x ökar med 4', 'z = x + 1 ökar lika mycket som x, alltså med 4.')],
                       '4.')
    return u


def main():
    with open(BANK, encoding='utf-8', newline='') as fh:
        src = fh.read()
    i, j = src.index('['), src.rindex(']')
    bank = json.loads(src[i:j + 1])
    fore = {u['id']: json.dumps(u, ensure_ascii=False, sort_keys=True) for u in bank}
    for n, u in enumerate(bank):
        if not u['id'].startswith('4.'):
            continue
        svar = (u.get('rättSvar'), [d.get('rättSvar') for d in u.get('spelDelar') or []])
        if '--fristaende' in sys.argv:
            if not 96 <= int(u['id'].split('.')[1]) <= 111:
                continue
        else:
            u = befintliga(u)
        if 96 <= int(u['id'].split('.')[1]) <= 111:
            u = nya(u)
        if u['id'] != '4.13':
            assert svar == (u.get('rättSvar'), [d.get('rättSvar') for d in u.get('spelDelar') or []]), u['id']
        bank[n] = u
    andrade = [u['id'] for u in bank if json.dumps(u, ensure_ascii=False, sort_keys=True) != fore[u['id']]]
    ml = json.dumps([u for u in bank if u['id'].startswith('4.')], ensure_ascii=False)
    for forbjudet in ['Residual', 'residual', 'valideringsdata', 'derivata', 'förlustfunktion', 'η', 'gradienten g',
                      'Positiv klass är', '(accuracy)', '(täckningen)', 'AI:n använder', 'av de 1 närmaste',
                      'Bara 0 av', 'Svar</strong>']:
        assert forbjudet not in ml, forbjudet
    print(f'{len(andrade)} uppgifter ändrade:', ' '.join(andrade))
    if '--skriv' in sys.argv:
        with open(BANK, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j + 1:])


if __name__ == '__main__':
    main()
