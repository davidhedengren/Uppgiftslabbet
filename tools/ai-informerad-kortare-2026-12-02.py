"""AI: kortare text i prioritetsköer, heuristik, girig/A* och viktade vägar (användarbeslut 2026-12-02).

Läraren: ”Är inte labyrinterna fortfarande olika instruktionen? Det är mycket text, och malltext som 'att fundera på'
osv.” Kortningen 2026-12-01 gällde bara BFS, DFS, köer och stackar (agent/AI_KAP1_KORTARE_2026-12-01.md). Samma regler
gäller nu även här:
1. Inget ”Att fundera på” i uppgiften (nivåskriptet lägger inte längre in det). Jämförelsen står i facit.
2. En kort mening om sammanhang och sökmetod. Definitionen av g(n) och kostnadslistan är borta (terrängkostnaden står
   i rutorna och i teckenförklaringen). 2.123–2.152 har korta sammanhang i stället för byggkedjans BRIEFS.
3. ”Bestäm g(P).” i stället för de nio frågevarianterna i ai_bankredigering.QUESTIONS.
4. Regeln vid lika värden står i delkortens kgInstruktion och först i huvudfacit. Den står kvar i frågan där den är
   poängen (2.17, 2.28 och prioritetsköerna).
5. Öppna frågor på papper. Flervalen finns kvar i Kunskapsgymmet. Påståendelistorna 2.11 a, 2.16 c och 2.20 c står kvar.
6. Facit som svarar med en bokstav skrivs ut.

Idempotent. Körs efter bygg-ai-gangar-astar-2026-12-02.py och före bygg-ai-nivaer-2026-11-11.py.
  python tools/ai-informerad-kortare-2026-12-02.py [--skriv]
"""
import json
import os
import re
import sys

BANK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uppgifterai.js')
OMR = ('prioritetsko', 'astar_varden', 'astar_sokning', 'viktade_vagar')
PASTAENDEN = {'2.11a', '2.16c', '2.20c'}
NOT = '(h(n) är Manhattanavståndet till målet)'

SLUT = r'(?=<|$| )'
TERRANG = 'Talet i en ruta är kostnaden för att gå in i den. Andra rutor kostar 1.'
LIKA = [  # (mening i uppgiften, Kunskapsgymmets instruktion, facit)
    ('Vid lika f(n) väljs lägst h(n), och vid lika h(n) den ruta som kommer först i bokstavsordning.',
     'Vid lika f(n) väljs lägst h(n), och därefter den ruta som kommer först i bokstavsordning.'),
    ('Vid lika f(n) väljs lägst h(n).', 'Vid lika f(n) väljs lägst h(n).'),
    ('Vid lika h(n) väljs den ruta som kommer först i bokstavsordning.',
     'Vid lika h(n) väljs den ruta som kommer först i bokstavsordning.'),
    ('Vid lika värde väljs den ruta som kommer först i bokstavsordning.',
     'Vid lika värde väljs den ruta som kommer först i bokstavsordning.'),
]
BEHALL_LIKA = {'2.17', '2.28'}

# 2.123–2.152: ett kort sammanhang per uppgift, i ordning
KORTA = [
    'En lagerrobot ska hämta en låda.', 'En robotdammsugare ska städa hallen.', 'En mus letar efter en ostbit.',
    'En spelfigur letar efter en skattkista.', 'En gräsklipparrobot kör till ett hörn av gräsmattan.',
    'En sjukhusrobot kör mediciner till en avdelning.', 'En drönare flyger till lagrets utgång.',
    'En räddningsrobot letar efter en instängd person.', 'En hund springer genom en hinderbana.',
    'En truck flyttar en pall till lastkajen.', 'En servitörsrobot kör till ett bord.',
    'En tävlingsrobot kör mot mållinjen.', 'En bagagevagn kör till ett flygplan.',
    'En brandrobot kör genom en rökfylld byggnad.', 'En robot ska vattna en planta i ett växthus.',
    'En robotbil letar efter en parkeringsplats.', 'En lagerrobot har fått en ny order.',
    'En robotdammsugare kör från sin laddstation.', 'En mus springer mot en ostbit.',
    'En spelfigur ska ta sig ut ur en grotta.', 'En gräsklipparrobot kör från garaget.',
    'En sjukhusrobot hämtar ett blodprov.', 'En drönare flyger mellan hyllor i ett lager.',
    'En räddningsrobot kör genom ett rasat hus.', 'En hund letar efter en godbit.',
    'En truck kör genom en lagerhall.', 'En servitörsrobot hämtar disk.', 'En robot tävlar i en bana med hinder.',
    'En bagagevagn kör från incheckningen.', 'En brandrobot letar efter en brand.',
]
SAMMANHANG = [
    ('En lagerrobot står i startrutan och ska hämta en låda som står i målrutan.', 'En lagerrobot ska hämta en låda.'),
    ('En robotdammsugare står i sin laddstation i startrutan och ska städa i hallen, som är målrutan.',
     'En robotdammsugare ska städa hallen.'),
    ('En mus börjar i startrutan och letar sig fram till en ostbit i målrutan.', 'En mus letar efter en ostbit.'),
    ('En spelfigur i ett datorspel ska ta sig från startrutan till skattkistan i målrutan.',
     'En spelfigur letar efter en skattkista.'),
    ('En gräsklipparrobot ska köra från garaget i startrutan till ett hörn av gräsmattan i målrutan.',
     'En gräsklipparrobot kör till ett hörn av gräsmattan.'),
    ('En leveransrobot på ett sjukhus kör mediciner från apoteket i startrutan till en avdelning i målrutan.',
     'En sjukhusrobot kör mediciner till en avdelning.'),
    ('En drönare flyger mellan hyllorna i ett lager, från startrutan till utgången i målrutan.',
     'En drönare flyger till lagrets utgång.'),
    ('En räddningsrobot tar sig in i ett rasat hus, från ingången i startrutan till en instängd person i målrutan.',
     'En räddningsrobot letar efter en instängd person.'),
    ('En hund springer genom en hinderbana från startrutan till en godbit i målrutan.',
     'En hund springer genom en hinderbana.'),
    ('En självkörande truck ska flytta en pall från startrutan till lastkajen i målrutan.',
     'En truck flyttar en pall till lastkajen.'),
    ('En servitörsrobot på en restaurang kör från köket i startrutan till ett bord i målrutan.',
     'En servitörsrobot kör till ett bord.'),
    ('En robot i en skoltävling ska köra genom banan från startrutan till mållinjen i målrutan.',
     'En tävlingsrobot kör mot mållinjen.'),
    ('En bagagevagn på en flygplats kör från incheckningen i startrutan till ett plan i målrutan.',
     'En bagagevagn kör till ett flygplan.'),
    ('En brandrobot tar sig genom en rökfylld byggnad från startrutan till målrutan.',
     'En brandrobot kör genom en rökfylld byggnad.'),
    ('En robot i ett växthus börjar i startrutan och ska vattna en planta i målrutan.',
     'En robot ska vattna en planta i ett växthus.'),
    ('En robotbil i ett parkeringshus letar sig från infarten i startrutan till en ledig plats i målrutan.',
     'En robotbil letar efter en parkeringsplats.'),
]
INTRO = SAMMANHANG + [
    (' g(n) är kostnaden för den billigaste vägen från start till rutan n. Varje steg kostar 1.', ''),
    (' g(n) är kostnaden för den billigaste vägen från start till n. Varje steg kostar 1.', ''),
    (', där g(n) är kostnaden för den billigaste vägen från start till rutan n.', '.'),
    (', där g(n) är den lägsta vägkostnaden från start.', '.'),
    ('Vägen planeras med A*.', 'Vägen söks med A*.'),
    ('Labyrinten ska sökas igenom med A*.', 'Labyrinten söks igenom med A*.'),
    ('Anta att rutorna ', 'Rutorna '),
    ('Just nu ligger rutorna', 'Nu ligger rutorna'),
    (' med BFS (ordning ↑ → ↓ ←)', ' med BFS'), (' BFS (ordning ↑ → ↓ ←)', ' BFS'),
]
# Handskrivna byten: (gammal, ny, 'alla' = t, spelIntro och fraga, 't' = bara papperstexten)
E = {
    '2.26': [('Elin har räknat ut g(n), h(n) och f(n) för de markerade rutorna. Ett av värdena är fel.',
              'Ett av Elins värden är fel.', 'alla')],
    '2.47': [('Start har just tagits ut, och dess grannar har lagts in i öppna listan.', 'Start har just tagits ut.', 'alla')],
    '2.50': [('Den kortaste vägen från start till P går runt väggen och har g(n) = 7.', 'P har g(n) = 7.', 'alla')],
    '2.54': [('Rutnätet visar ett lager. En robot startar i den gröna rutan och ska hämta en låda i den röda rutan.',
              'En lagerrobot ska hämta en låda.', 'alla')],
    '2.61': [('Bestäm g(P), alltså längden på den kortaste vägen från start till P.', 'Bestäm g(P).', 'alla'),
             ('Bestäm f(P) = g(P) + h(P).', 'Bestäm f(P).', 'alla')],
    '2.70': [('Vilken av sökningarna är informerad?', 'Vilken av sökningarna BFS, DFS och A* är informerad?', 't')],
    '2.71': [('Kan Manhattanavståndet då överskatta kostnaden kvar?</p>',
              'Kan Manhattanavståndet då överskatta kostnaden kvar? Motivera.</p>', 't')],
    '2.73': [('Hittar BFS då den billigaste vägen?</p>', 'Hittar BFS då den billigaste vägen? Motivera.</p>', 't')],
    '2.81': [('Vilket är ett exempel på en heuristik när man letar efter vägen till en plats?',
              'Ge ett exempel på en heuristik när man letar efter vägen till en plats.', 't')],
    '2.07': [('<p>Labyrinten söks igenom med A*.', '<p>En mus letar efter osten. Labyrinten söks igenom med A*.', 'alla')],
    '2.08': [('<p>Labyrinten söks igenom med A*.', '<p>En robot letar efter utgången. Labyrinten söks igenom med A*.', 'alla')],
    '2.108': [('Vilket påstående om girig bäst först stämmer i alla labyrinter, inte bara den här?',
               'Hittar girig bäst först alltid en dyrare väg än A*? Motivera.', 't')],
    '2.118': [('En plockrobot i ett lager ska hämta en vara vid hyllan G. De mörka rutorna är hyllor. Varje gång roboten '
               'tar ut en ruta måste den räkna, så färre uttag sparar tid och batteri. Roboten jämför BFS med A*.',
               'En plockrobot ska hämta en vara i ett lager. Vägen söks med BFS och med A*.', 'alla')],
    '2.119': [('En leveransdrönare flyger i ett rutnät över en stad. De mörka rutorna är flygförbudszoner, till exempel '
               'runt ett sjukhus. Drönaren planerar vägen med A*, där g(n) är antalet rutor från start längs tillåtna '
               'rutor.', 'En drönare flyger över en stad. De mörka rutorna är flygförbudszoner. Vägen söks med A*.', 'alla')],
}
KO = ('Noder läggs in i och tas ut ur en prioritetskö enligt {x}. Talet inom parentes är nodens värde, och noden med lägst '
      'värde tas ut först.')
for _i in ('2.04', '2.12', '2.23'):
    E[_i] = [(KO.format(x='följande'), 'I prioritetskön tas noden med lägst värde (talet inom parentes) ut först.', 'alla')]
E['2.31'] = [(KO.format(x='tabellen'), 'I prioritetskön tas noden med lägst värde (talet inom parentes) ut först.', 'alla')]
E['2.35'] = [('Noder läggs in i och tas ut ur en prioritetskö. Talet inom parentes är nodens värde, och noden med lägst värde '
              'tas ut först.', 'I prioritetskön tas noden med lägst värde (talet inom parentes) ut först.', 'alla')]
KANT = 'Talet vid varje kant är kostnaden att gå längs den, åt valfritt håll.'
for _i in ('2.20', '2.21', '2.45', '2.46', '2.52', '2.62'):
    E[_i] = E.get(_i, []) + [(KANT, 'Talen vid kanterna är kostnader.', 'alla')]
for _i in ('2.30', '2.77'):
    E[_i] = E.get(_i, []) + [('Talet vid varje kant är kostnaden att gå längs den.', 'Talen vid kanterna är kostnader.', 'alla')]
for _i in ('2.21', '2.30', '2.46'):
    E[_i] = E[_i] + [(' Värdet h(n) vid varje nod är en uppskattning av kostnaden kvar till målet M.',
                      ' Målet är M, och h(n) står vid noderna.', 'alla')]
E.update({
    '2.14': [('Fyra noder ligger i prioritetskön. Tabellen visar kostnaden hittills g(n) och uppskattningen h(n) av kostnaden '
              'kvar till målet.', 'Fyra noder ligger i prioritetskön.', 'alla')],
    '2.85': [('Under en sökning ligger fyra noder i öppna listan. Tabellen visar kostnaden hittills g(n) och uppskattningen '
              'h(n) av kostnaden kvar till målet.', 'Fyra noder ligger i öppna listan.', 'alla')],
    '2.78': [('Kartan visar vägar mellan orter, med vägens längd i mil. Talet h(n) vid varje ort är fågelvägen därifrån till '
              'målet M. En sökning använder fågelvägen som heuristik.',
              'Kartan visar vägarnas längd i mil. h(n) är fågelvägen från orten till målet M.', 'alla')],
    '2.80': [('En robot rör sig i ett lager som är indelat i rutor. Raderna heter A–H och kolumnerna 1–10. Roboten står i '
              'ruta B2 och ska till ruta F9. Den kan bara gå upp, ned, åt vänster eller åt höger.',
              'En robot i ett rutnät står i B2 och ska till F9. Den kan gå upp, ned, åt vänster eller åt höger.', 'alla')],
    '2.82': [('Lisa skriver upp sina läxor i en lista där talet är antalet dagar kvar till inlämning. Hon gör alltid den läxa '
              'som har minst antal dagar kvar först, som en prioritetskö.',
              'Lisa gör alltid den läxa som har minst antal dagar kvar till inlämning.', 'alla')],
    '2.83': [('En spelserver släpper in spelare från en kö där den med högst ranking släpps in först. Talet inom parentes är '
              'spelarens ranking.', 'En spelserver släpper först in spelaren med högst ranking (talet inom parentes).', 'alla')],
    '2.84': [('Tabellen visar vilka noder som ligger i en prioritetskö just nu. Noden med lägst värde tas ut först, och vid '
              'lika värde tas den nod ut som kommer först i bokstavsordning.',
              'Tabellen visar en prioritetskö. Lägst värde tas ut först, och vid lika värde avgör bokstavsordningen.', 'alla')],
    '2.86': [('Talet vid varje kant är kostnaden, och h(n) vid varje nod uppskattar kostnaden kvar till M. Öppna listan är en '
              'prioritetskö där lägst f(n) = g(n) + h(n) tas ut först.',
              'Talen vid kanterna är kostnader. Målet är M, och h(n) står vid noderna.', 'alla')],
    '2.87': [('Grafen söks igenom en gång med girig bäst först och en gång med A*. Båda använder en prioritetskö: girig bäst '
              'först sorterar efter h(n) och A* efter f(n) = g(n) + h(n).',
              'Grafen söks igenom med girig bäst först och med A*.', 'alla')],
    '2.88': [('Beställningarna står i en prioritetskö där talet inom parentes är antalet dagar kvar och lägst värde tas ut '
              'först. Stegen: lägg', 'Talet inom parentes är antalet dagar kvar. Stegen: lägg', 'alla')],
    '2.89': [('Patienterna står i en prioritetskö där talet inom parentes visar hur bråttom det är. Lägst tal tas ut först.',
              'Lägst tal (inom parentes) har mest bråttom.', 'alla')],
    '2.90': [('Batterierna står i en prioritetskö där talet inom parentes är laddningen i tiondelar och lägst värde tas ut '
              'först.', 'Talet inom parentes är laddningen.', 'alla')],
    '2.91': [('Patienterna på en vårdcentral sorteras efter prioritet, där 1 är mest bråttom. Patienterna står i en '
              'prioritetskö där talet inom parentes är prioriteten och lägst värde tas ut först.',
              'Patienterna på en vårdcentral sorteras efter prioritet (talet inom parentes), där 1 är mest bråttom.', 'alla')],
    '2.104': [(' Öppna listan är en prioritetskö där lägst f(n) = g(n) + h(n) tas ut först. Om en nod som redan ligger i kön '
               'nås via en billigare väg, får den nya, lägre värden.', '', 'alla')],
    '2.117': [('En navigeringsapp ska visa den snabbaste vägen från skolan S till stationen M. Talet vid varje gata är '
               'restiden i minuter just nu, och den raka gatan A–M är långsam på grund av köer. Talet h(n) vid varje korsning '
               'är fågelvägen till stationen omräknad till minuter. Appen använder A*.',
               'En navigeringsapp söker vägen från skolan S till stationen M med A*. Talen vid gatorna är restider i minuter, '
               'och h(n) är fågelvägen till M omräknad till minuter.', 'alla')],
    '2.120': [('En reseplanerare ska hitta en resa hemifrån S till arenan M. Talet vid varje sträcka är restiden i minuter, '
               'inklusive väntan vid byten. Vid hållplatsen A är väntan lång, så sträckan A–M tar 15 minuter. h(n) är '
               'fågelvägen till arenan omräknad till minuter. Planeraren prövar både girig bäst först och A*.',
               'En reseplanerare söker en resa från S till arenan M med girig bäst först och med A*. Talen vid sträckorna är '
               'restider i minuter, och h(n) är fågelvägen till M omräknad till minuter.', 'alla')],
    '2.121': [('I åttapusslet flyttar man brickorna en i taget till den tomma rutan, tills de står i ordning 1–8. En AI löser '
               'pusslet med A*. Varje drag kostar 1, och h(n) är antalet brickor som står på fel plats (den tomma rutan räknas '
               'inte).', 'Åttapusslet löses med A*. Varje drag kostar 1, och h(n) är antalet brickor som står på fel plats.',
               'alla'),
              ('Bilden visar startläget och de fyra lägen som nås med ett drag: läge 1 när den tomma rutan flyttas uppåt, läge '
               '2 åt höger, läge 3 nedåt och läge 4 åt vänster.',
               'Bilden visar startläget och de fyra lägen som nås med ett drag.', 'alla')],
    '2.122': [('På en akutmottagning finns en läkare. Varje patient får en prioritet när den kommer in, där 1 är mest akut. '
               'När läkaren blir ledig tas den väntande patient som har lägst prioritetssiffra. Vid samma prioritet tas den '
               'som kom först. Varje besök tar 10 minuter, och läkaren börjar klockan 08.00.',
               'En akutläkare börjar klockan 08.00, och varje besök tar 10 minuter. Den väntande patient som har lägst '
               'prioritetssiffra tas först, och vid samma prioritet den som kom först.', 'alla')],
})
for _i in ('2.100', '2.101', '2.102', '2.103'):
    E[_i] = [('Kostar någon av dem lika lite som den billigaste vägen?</p>',
              'Kostar någon av dem lika lite som den billigaste vägen? Motivera.</p>', 't')]
# Meningar om terrängkostnad: från ”Det kostar/Att gå in i/I labyrinten kostar” till sista kostnadsmeningen
KOST = re.compile(r'(?:Det kostar \d|I labyrinten kostar det \d|Att gå in i en )[^<]*?'
                  r'(?:Startrutan kostar inget\.|[Ss]tart kostar 0\.|målet kostar 1\.|eller målet 1\.)'
                  r'(?: (?:Startrutan kostar inget|Start kostar 0)\.)?')
L = '([A-Z])'
FRAGOR = [(re.compile(x.replace('{L}', L, 1).replace('{L}', r'\1')), k) for k, x in [
    ('g', r'Vilken är den lägsta kostnaden från start till {L}\? Ange g\({L}\)\.'),
    ('g', r'Följ den billigaste vägen fram till {L}\. Vad blir g\({L}\) där\?'),
    ('g', r'Vad kostar det som minst att nå {L} från start\? Svara med g\({L}\)\.'),
    ('h', r'Utgå från {L} och räkna avståndet till målet med heuristiken\. Vad blir h\({L}\)\?'),
    ('h', r'Vilket h-värde får A\* för {L}\? Ange h\({L}\)\.'),
    ('h', r'Vilket avstånd uppskattar heuristiken från {L} till mål\? Ange h\({L}\)\.'),
    ('f', r'Vilket prioritetsvärde får {L} i A\*\? Svara med f\({L}\)\.'),
    ('f', r'Lägg ihop vägkostnaden till {L} och heuristiken där\. Vad blir f\({L}\)\?'),
    ('f', r'När {L} jämförs med andra rutor använder A\* ett f-värde\. Beräkna f\({L}\)\.'),
    ('g', r'Bestäm g\(n\) för rutan {L}\.'), ('h', r'Bestäm h\(n\) för rutan {L}\.'), ('f', r'Bestäm f\(n\) för rutan {L}\.'),
]]


def fragor(h):
    for rx, k in FRAGOR:
        h = rx.sub(lambda m: f'Bestäm {k}({m[1]}).', h)
    return h


def utanfor_figur(h, f):
    """Kör f på texten utanför svg-figurerna."""
    return ''.join(x if x.startswith('<svg') else f(x) for x in re.split(r'(<svg.*?</svg>)', h, flags=re.S))


def intro_text(u, h):
    h = re.sub(r'<p class="labyrintfokus">.*?</p>', '', h)
    for a, b in INTRO:
        h = h.replace(a, b)
    nr = int(u['id'].split('.')[1])
    if 123 <= nr <= 152 and u['id'].startswith('2.') and 'Vägen söks med A*.' not in h:
        h = re.sub(r'<p>[^<]*A\*[^<]*</p>', f'<p>{KORTA[nr - 123]} Vägen söks med A*.</p>', h, count=1)
    return KOST.sub(TERRANG, h)


def alt_ratt(d):
    return [x['txt'].rstrip('.') for x in d['alternativ'] if x['ratt']]


def bearbeta(u):
    id_, labyrint = u['id'], 'Labyrint med' in u['spelIntro']
    intro0, t = u['spelIntro'], u['t']
    assert intro0 in t, id_
    intro = utanfor_figur(intro0, lambda x: intro_text(u, x))
    regel = None
    if labyrint and id_ not in BEHALL_LIKA:
        for mening, kg in LIKA:
            if mening in intro:
                regel = kg
                intro = re.sub(r' ?' + re.escape(mening), '', intro)
                break
    intro = re.sub(r'<p>\s*</p>', '', intro).replace('<p> ', '<p>')
    t = t.replace(intro0, intro)
    t = utanfor_figur(t, fragor)
    for d in u['spelDelar']:
        d['fraga'] = fragor(d['fraga'])
    for a, b, omf in E.get(id_, []):
        if a not in t:
            assert b in t, (id_, a[:60])
            continue
        t = t.replace(a, b)
        if omf == 'alla':
            intro = intro.replace(a, b)
            for d in u['spelDelar']:
                d['fraga'] = d['fraga'].replace(a, b)
    s = u['s']
    if regel:
        for d in u['spelDelar']:
            kg = d.get('kgInstruktion') or ''
            if regel not in kg:
                d['kgInstruktion'] = (regel + ' ' + kg).strip()
        not_ = (f'<p class="facit-forutsattning"><strong>Lika värden:</strong> {regel} Regeln bestäms av hur algoritmen '
                'är programmerad.</p>')
        if 'facit-forutsattning' not in s:
            s = re.sub(r'(<div class="facit-v2 facit-stegvis">)', lambda m: m[1] + not_, s, count=1)
    # Flervalen: bara i Kunskapsgymmet
    delar = re.split(r'(<p>[a-e]\) )', t)
    ut = delar[0]
    for k in range(1, len(delar), 2):
        et, kropp = delar[k][3], delar[k + 1]
        d = next(x for x in u['spelDelar'] if x['etikett'] == et)
        if 'ul-alt' in kropp:
            if id_ + et in PASTAENDEN:
                kropp = kropp.replace('Vilka påståenden stämmer? Välj alla som stämmer.', 'Vilka av påståendena stämmer?')
            else:
                kropp = re.sub(r'<p class="ul-alt">.*?</p>', '', kropp)
                m = re.search(r'(<span class="facit-mark">' + et + r'\)</span>)(.*?)(?=<span class="facit-mark">|$)', s, re.S)
                a, b = m.span(2) if m else (0, len(s))
                f = re.sub(r'<ul><li><strong>[A-E]:</strong>.*?</ul>', '', s[a:b], flags=re.S)
                f = re.sub(r'(Svar:</strong> )[A-E]\.(</p>)', lambda x: x[1] + alt_ratt(d)[0] + '.' + x[2], f)
                s = s[:a] + f + s[b:]
        ut += delar[k] + kropp
    for d in u['spelDelar']:
        if d.get('alternativ'):
            r = alt_ratt(d)
            d['s'] = re.sub(r'(Svar:</strong> )[A-E]\.(</p>)', lambda x: x[1] + r[0] + '.' + x[2], d['s'])
            d['s'] = re.sub(r'(Svar:</strong> )[A-E] och [A-E]\.(</p>)',
                            lambda x: x[1] + ' och '.join(f'”{y}”' for y in r) + '.' + x[2], d['s'])
    assert intro in ut, id_
    u['t'], u['spelIntro'], u['s'] = ut, intro, s


def main():
    with open(BANK, encoding='utf-8', newline='') as fh:
        src = fh.read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    n = 0
    for u in bank:
        fore = json.dumps(u, ensure_ascii=False)
        if u['omr'] in OMR:
            bearbeta(u)
        n += fore != json.dumps(u, ensure_ascii=False)
    print(n, 'uppgifter ändrade')
    if '--skriv' in sys.argv and n:
        nl = '\r\n' if '\r\n' in src else '\n'
        with open(BANK, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src[:i] + json.dumps(bank, ensure_ascii=False, indent=2).replace('\n', nl) + src[j:])


if __name__ == '__main__':
    main()
