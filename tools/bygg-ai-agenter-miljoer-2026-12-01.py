"""AI-banken 2026-12-01: området Agenter och miljöer (0.01–0.44), först i kapitel 2.

Användaren (2026-12-01): ”Lägg också till området agenter och miljöer, som handlar lite om definition av algoritm med
lite flervalsuppgifter, men en hel del om miljöbeskrivningar, där man ska klassificera miljöer om de är t.ex.
stokastiska/deterministiska osv. Var kreativ med uppgifter, men här är det lite mängdträning med förståelse som är
viktigt. Kanske någon ’para ihop rätt situation med rätt miljö’ och lite flerval. Detta ska ligga innan Oinformerade
sökningar.” Samma dag: kapitel 2 är agenter, miljöer och alla sökalgoritmer, kapitel 3 maskininlärning
(bygg-ai-omgruppering-2026-11-11.py).

Två delmoment:
- Algoritmer och agenter (0.01–0.10): vad en algoritm är, indata och utdata, algoritm och program, agent, sensor och
  aktuator och rationell agent. PEAS och prestationsmått hör inte till kapitlet (användaren 2026-12-01).
- Miljöns egenskaper (0.11–0.44): sex egenskapspar (fullt/delvis observerbar, deterministisk/stokastisk,
  episodisk/sekventiell, statisk/dynamisk, diskret/kontinuerlig, en/flera agenter). 16 scenarier med tre egenskaper
  var, sex listor (”Vilka av miljöerna A–F är …?”), fem uppgifter att para ihop, fyra jämförelser av två nästan lika
  miljöer och tre resonemangsuppgifter.

Scenarierna frågar bara efter egenskaper som har ett entydigt svar enligt de vanliga definitionerna (Russell och
Norvig). Gränsfall (schack med klocka, motståndare som är svåra att förutse) behandlas i jämförelser och resonemang.

Format för Kunskapsgymmet: flerval (”alternativ”, även flera rätta), bokstavslistor (namnmangd) och ihopparning som
ett delkort med fyra svarsfält (flera_delar, namnordning med en bokstav per fält). Uppgiftslabbet har öppna frågor
(flervalen finns bara i delkorten, enligt beslutet 2026-12-01). Nivå: E (träningsnivå 1–2) för att känna igen och
klassificera tydliga fall, C (3) för att jämföra och förklara, A (4) för att generalisera. Nivåskriptet behåller
nivåerna för id 0.xx.

Kör sedan bygg-ai-omgruppering-2026-11-11.py och bygg-ai-nivaer-2026-11-11.py. Idempotent; torrkörning utan --skriv.
Test: tools/ai-agenter-miljoer-2026-12-01.test.js.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, '..', 'uppgifterai.js')
OMR = 'agenter_miljoer'
F_ALG = 'Algoritmer och agenter'
F_MILJO = 'Miljöns egenskaper'
POANG = {'E': '1/0/0', 'C': '0/1/0', 'A': '0/0/1'}
RANK = {'E': 0, 'C': 1, 'A': 2}

# ---------------------------------------------------------------- egenskaperna

PAR = {
    'OBS': ('Fullt observerbar', 'Delvis observerbar'),
    'DET': ('Deterministisk', 'Stokastisk'),
    'EPI': ('Episodisk', 'Sekventiell'),
    'STA': ('Statisk', 'Dynamisk'),
    'DIS': ('Diskret', 'Kontinuerlig'),
    'AGE': ('En agent', 'Flera agenter'),
}
FRAGA = {
    'OBS': 'Är miljön fullt eller delvis observerbar?',
    'DET': 'Är miljön deterministisk eller stokastisk?',
    'EPI': 'Är miljön episodisk eller sekventiell?',
    'STA': 'Är miljön statisk eller dynamisk?',
    'DIS': 'Är miljön diskret eller kontinuerlig?',
    'AGE': 'Finns det en agent eller flera agenter i miljön?',
}
LEDTRAD = {
    'OBS': 'Kan agenten uppfatta allt som behövs för att välja nästa handling?',
    'DET': 'Ger samma handling i samma läge alltid samma resultat?',
    'EPI': 'Påverkar ett beslut nu de beslut som kommer senare?',
    'STA': 'Kan miljön ändras medan agenten tänker?',
    'DIS': 'Finns det ett begränsat antal lägen och handlingar, eller kan värdena ändras steglöst?',
    'AGE': 'Finns det andra som väljer egna handlingar för att nå sina mål?',
}
RUBRIK = {
    'OBS': 'Syns allt som behövs för beslutet?',
    'DET': 'Bestäms nästa läge helt av handlingen?',
    'EPI': 'Påverkar beslutet senare beslut?',
    'STA': 'Står miljön still medan agenten tänker?',
    'DIS': 'Begränsat antal lägen eller steglösa värden?',
    'AGE': 'Väljer någon annan också handlingar?',
}
DEF = {
    'Fullt observerbar': 'agenten kan uppfatta allt som behövs för att välja handling',
    'Delvis observerbar': 'något som behövs för beslutet är dolt eller osäkert för agenten',
    'Deterministisk': 'nästa läge bestäms helt av nuvarande läge och agentens handling',
    'Stokastisk': 'slump eller oförutsägbara händelser påverkar vad som händer härnäst',
    'Episodisk': 'varje beslut står för sig och påverkar inte senare beslut',
    'Sekventiell': 'ett beslut nu påverkar vilka lägen och beslut som kommer senare',
    'Statisk': 'miljön står still medan agenten tänker',
    'Dynamisk': 'miljön kan ändras medan agenten tänker',
    'Diskret': 'det finns ett begränsat antal tydligt åtskilda lägen och handlingar',
    'Kontinuerlig': 'värden som läge, fart eller tid kan ändras steglöst',
    'En agent': 'bara en aktör väljer handlingar i miljön',
    'Flera agenter': 'flera aktörer väljer egna handlingar och påverkar varandra',
}
PLURAL = {'Stokastisk': 'stokastiska', 'Deterministisk': 'deterministiska', 'Dynamisk': 'dynamiska',
          'Statisk': 'statiska', 'Delvis observerbar': 'delvis observerbara', 'Fullt observerbar': 'fullt observerbara',
          'Episodisk': 'episodiska', 'Sekventiell': 'sekventiella', 'Kontinuerlig': 'kontinuerliga',
          'Diskret': 'diskreta', 'Flera agenter': 'flera agenter', 'En agent': 'en agent'}

# Scenarier: text och de egenskaper som har ett entydigt svar (värdeindex 0/1 i PAR, förklaring).
S = {
    'sudoku': ('Ett program löser sudoku. Det ser hela rutnätet och skriver in en siffra i taget.', {
        'OBS': (0, 'Hela rutnätet syns, så inget som påverkar nästa siffra är dolt.'),
        'DET': (0, 'Siffran hamnar där programmet skriver den. Inget slumpmässigt händer.'),
        'EPI': (1, 'Varje siffra begränsar vilka siffror som går att skriva senare.'),
        'STA': (0, 'Rutnätet ändras inte medan programmet tänker.'),
        'DIS': (0, 'Det finns 81 rutor och nio siffror, alltså ett begränsat antal lägen och drag.'),
        'AGE': (0, 'Bara programmet skriver siffror.')}),
    'poker': ('En pokerbot spelar Texas hold’em mot fem människor på nätet.', {
        'OBS': (1, 'Motståndarnas kort är dolda.'),
        'DET': (1, 'Korten blandas, så nästa kort på bordet är slumpmässigt.'),
        'EPI': (1, 'Hur boten satsar nu påverkar potten och motståndarnas senare val.'),
        'DIS': (0, 'Korten och insatserna är ett begränsat antal tydliga alternativ.'),
        'AGE': (1, 'Fem andra spelare väljer egna drag för att vinna.')}),
    'bil': ('En självkörande bil kör genom en stad i rusningstrafik.', {
        'OBS': (1, 'Bilen ser inte runt hörn och vet inte vad andra förare tänker göra.'),
        'DET': (1, 'En cyklist eller fotgängare kan göra något oväntat.'),
        'EPI': (1, 'Valet av fil och fart nu påverkar var bilen hamnar senare.'),
        'STA': (1, 'Trafiken rör sig medan bilen räknar.'),
        'DIS': (1, 'Fart, läge och rattvinkel kan anta alla värden inom ett intervall.'),
        'AGE': (1, 'Andra förare, cyklister och fotgängare väljer också sina handlingar.')}),
    'kakor': ('En kamera vid ett löpande band avgör om varje kaka är hel eller trasig. Trasiga kakor blåses bort.', {
        'OBS': (0, 'Kameran ser hela kakan, och det är allt som behövs för beslutet.'),
        'EPI': (0, 'Varje kaka bedöms för sig. Beslutet om en kaka påverkar inte nästa.'),
        'AGE': (0, 'Bara kamerasystemet fattar beslut.')}),
    'schack': ('Ett schackprogram spelar mot en människa utan schackklocka.', {
        'OBS': (0, 'Hela brädet syns för båda spelarna.'),
        'DET': (0, 'Ett drag ger alltid samma nya ställning. Motståndarens drag är svåra att förutse, men det beror på '
                   'att det finns flera agenter, inte på slump.'),
        'EPI': (1, 'Varje drag påverkar hur partiet kan fortsätta.'),
        'STA': (0, 'Utan klocka står ställningen still medan programmet tänker.'),
        'DIS': (0, 'Det finns 64 rutor och ett begränsat antal tillåtna drag.'),
        'AGE': (1, 'Människan väljer också drag och försöker vinna.')}),
    'fia': ('En dator spelar Fia med knuff mot tre personer. Den slår en tärning före varje drag.', {
        'OBS': (0, 'Alla pjäser syns på brädet.'),
        'DET': (1, 'Tärningen avgör hur långt en pjäs får gå.'),
        'EPI': (1, 'Var pjäserna står nu påverkar vilka drag som går senare.'),
        'STA': (0, 'Brädet ändras inte medan datorn funderar på sitt drag.'),
        'DIS': (0, 'Brädet har ett begränsat antal rutor, och tärningen har sex sidor.'),
        'AGE': (1, 'Tre personer gör också drag och kan knuffa ut datorns pjäser.')}),
    'dammsugare': ('En robotdammsugare städar en lägenhet där en katt och två barn bor.', {
        'OBS': (1, 'Roboten ser bara det som finns nära den och vet inte var det är smutsigt i andra rum.'),
        'DET': (1, 'Hjulen kan slira, och katten eller barnen kan flytta saker.'),
        'EPI': (1, 'Var roboten redan har städat avgör vart den behöver åka sedan.'),
        'STA': (1, 'Katten och barnen rör sig medan roboten planerar.'),
        'DIS': (1, 'Robotens läge och riktning kan ändras steglöst.')}),
    'korsord': ('Ett program löser ett korsord. Det ser alla rutor och ledtrådar och fyller i ett ord i taget.', {
        'OBS': (0, 'Alla rutor och ledtrådar syns.'),
        'DET': (0, 'Ordet hamnar där programmet skriver det.'),
        'EPI': (1, 'Ett ord som skrivs in ger bokstäver till de ord som korsar det.'),
        'STA': (0, 'Korsordet ändras inte medan programmet tänker.'),
        'DIS': (0, 'Det finns ett begränsat antal rutor och bokstäver.'),
        'AGE': (0, 'Bara programmet fyller i ord.')}),
    'lager': ('I ett lager hämtar tjugo robotar varor från hyllor och kör dem till en packstation. Varje robot har en '
              'kamera.', {
        'OBS': (1, 'En robot ser bara det som är framför kameran, inte hela lagret.'),
        'DET': (1, 'En låda kan glida, och en annan robot kan dyka upp i vägen.'),
        'EPI': (1, 'Vilken vara roboten hämtar nu påverkar vart den ska köra sedan.'),
        'STA': (1, 'De andra robotarna kör medan en robot planerar.'),
        'DIS': (1, 'Robotarnas läge och fart kan ändras steglöst.'),
        'AGE': (1, 'Tjugo robotar väljer var sina handlingar och samarbetar om packningen.')}),
    'dronare': ('En drönare levererar ett paket fem kilometer bort en blåsig dag.', {
        'OBS': (1, 'Drönaren känner inte vinden längre fram på vägen.'),
        'DET': (1, 'Vindbyar kan föra drönaren ur kurs.'),
        'EPI': (1, 'Varje kursändring påverkar var drönaren är senare.'),
        'STA': (1, 'Vinden ändras medan drönaren räknar.'),
        'DIS': (1, 'Höjd, fart och läge kan anta alla värden.')}),
    'robotfotboll': ('Två lag med fem robotar var spelar fotboll mot varandra.', {
        'OBS': (1, 'En robots kamera ser bara en del av planen.'),
        'DET': (1, 'Bollen kan studsa oväntat, och robotarna kan halka.'),
        'EPI': (1, 'Var robotarna placerar sig nu påverkar spelet senare.'),
        'STA': (1, 'Bollen och de andra robotarna rör sig hela tiden.'),
        'DIS': (1, 'Läge, fart och riktning kan ändras steglöst.'),
        'AGE': (1, 'Lagkamraterna samarbetar och motståndarna försöker vinna.')}),
    'luffarschack': ('Ett program spelar luffarschack (tre i rad) mot en människa.', {
        'OBS': (0, 'Hela spelplanen syns.'),
        'DET': (0, 'Ett kryss hamnar där programmet sätter det.'),
        'EPI': (1, 'Varje drag påverkar vilka rader som går att få senare.'),
        'STA': (0, 'Spelplanen står still medan programmet tänker.'),
        'DIS': (0, 'Det finns nio rutor.'),
        'AGE': (1, 'Människan gör också drag och försöker vinna.')}),
    'rontgen': ('Ett program går igenom röntgenbilder en i taget och avgör om bilden visar ett benbrott.', {
        'EPI': (0, 'Varje bild bedöms för sig. Beslutet om en bild påverkar inte nästa.'),
        'STA': (0, 'Bilden ändras inte medan programmet arbetar.'),
        'AGE': (0, 'Bara programmet fattar beslut.')}),
    'schema': ('Ett program lägger ett schema för en skola. Alla lärare, klasser, salar och önskemål är kända från '
               'början.', {
        'OBS': (0, 'All information finns från början.'),
        'DET': (0, 'En lektion hamnar där programmet lägger den.'),
        'EPI': (1, 'Varje lektion som placeras begränsar var de andra kan ligga.'),
        'STA': (0, 'Ingenting ändras medan programmet arbetar.'),
        'DIS': (0, 'Det finns ett begränsat antal salar och lektionstider.'),
        'AGE': (0, 'Bara programmet placerar lektioner.')}),
    'termostat': ('En AI styr värmen i ett hus. Den mäter temperaturen inne och ute och kan höja eller sänka elementen '
                  'steglöst.', {
        'OBS': (1, 'AI:n vet inte när någon öppnar ett fönster eller hur vädret blir.'),
        'DET': (1, 'Vädret och människorna i huset påverkar temperaturen på sätt som AI:n inte styr.'),
        'EPI': (1, 'Värmen som släpps på nu påverkar temperaturen senare.'),
        'STA': (1, 'Temperaturen ändras medan AI:n tänker.'),
        'DIS': (1, 'Temperaturen och elementens effekt kan ha alla värden.'),
        'AGE': (0, 'Bara AI:n styr elementen.')}),
    'memory': ('Ett program spelar memory ensamt. Korten ligger med baksidan upp, och det vänder två kort i taget.', {
        'OBS': (1, 'Korten som ligger med baksidan upp är dolda.'),
        'DET': (0, 'Korten ligger kvar på sina platser, och ett vänt kort visar alltid samma bild.'),
        'EPI': (1, 'Det programmet ser nu hjälper det att hitta par senare.'),
        'STA': (0, 'Korten ligger still medan programmet tänker.'),
        'DIS': (0, 'Det finns ett begränsat antal kort.'),
        'AGE': (0, 'Programmet spelar ensamt.')}),
    'tetris': ('Ett program spelar Tetris. Nästa bit väljs slumpmässigt, och bitarna faller medan programmet '
               'bestämmer sig.', {
        'OBS': (0, 'Hela spelplanen och biten som faller syns.'),
        'DET': (1, 'Nästa bit är slumpmässig.'),
        'EPI': (1, 'Var en bit läggs påverkar var nästa bitar får plats.'),
        'STA': (1, 'Biten faller medan programmet tänker.'),
        'DIS': (0, 'Bitarna kan bara stå i ett begränsat antal rutor och vridningar.'),
        'AGE': (0, 'Bara programmet styr bitarna.')}),
    'pant': ('En pantmaskin känner igen varje burk eller flaska som stoppas in och avgör om den ska ge pant.', {
        'EPI': (0, 'Varje burk bedöms för sig.'),
        'AGE': (0, 'Bara maskinen fattar beslut.')}),
    'rubik': ('En robot löser en Rubiks kub. Kameror ser alla sex sidor.', {
        'OBS': (0, 'Kamerorna ser alla sidor av kuben.'),
        'DET': (0, 'En vridning ger alltid samma resultat.'),
        'EPI': (1, 'Varje vridning påverkar hur kuben ser ut och vad som behövs sedan.'),
        'STA': (0, 'Kuben ändras bara när roboten vrider den.'),
        'DIS': (0, 'Det finns ett begränsat antal vridningar och lägen.'),
        'AGE': (0, 'Bara roboten vrider kuben.')}),
    'grasklippare': ('En gräsklipparrobot klipper en trädgård där en hund ibland springer omkring.', {
        'OBS': (1, 'Roboten ser bara gräset närmast sig.'),
        'DET': (1, 'Hjulen kan slira i blött gräs, och hunden kan springa i vägen.'),
        'EPI': (1, 'Var roboten redan har klippt avgör vart den ska sedan.'),
        'STA': (1, 'Hunden rör sig medan roboten planerar.'),
        'DIS': (1, 'Robotens läge och riktning kan ändras steglöst.')}),
    'bors': ('En börsrobot köper och säljer aktier under en handelsdag.', {
        'OBS': (1, 'Roboten vet inte vad andra handlare tänker göra.'),
        'DET': (1, 'Kurserna påverkas av nyheter och andra handlare.'),
        'EPI': (1, 'Aktierna den köper nu avgör vad den kan sälja senare.'),
        'STA': (1, 'Kurserna ändras medan roboten räknar.'),
        'AGE': (1, 'Tusentals andra handlare köper och säljer.')}),
}


# ---------------------------------------------------------------- byggstenar

def p(x):
    return f'<p>{x}</p>'


def step(rubrik, text):
    return f'<li><p class="facit-rubrik">{rubrik}</p><p>{text}</p></li>'


def facit(steg, svar, alts=None):
    s = '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(steg) + '</ol>'
    s += f'<p class="facit-svar"><strong>Svar:</strong> {svar}</p>'
    if alts:
        s += '<ul>' + ''.join(f'<li><strong>{a["txt"].rstrip(".")}:</strong> {a["kommentar"]}</li>' for a in alts) + '</ul>'
    return s + '</div>'


def alt(txt, ratt, kommentar):
    assert len(kommentar) > 15 and len(txt) > 1, txt
    return {'txt': txt, 'ratt': ratt, 'kommentar': kommentar}


def bas(niva, tn):
    return {'traningsniva': tn, 'arbetsinsats': 1, 'niva': niva, 'poang': POANG[niva], 'miniräknare': True,
            'geogebra': False, 'självrättning': True, 'spel': True}


def val(fraga, alts, steg, led, niva='E', tn=1, papper=None, kg=None, svar=None):
    """Flerval i Kunskapsgymmet, öppen fråga på papper. Flera rätta alternativ ger en lista som rättSvar."""
    ratta = [a['txt'] for a in alts if a['ratt']]
    assert ratta and len({a['txt'] for a in alts}) == len(alts), fraga
    ratt = ratta if len(ratta) > 1 else ratta[0]
    ett = ratta[0] if ratta[0].endswith('?') else ratta[0].rstrip('.') + '.'  # en fråga som svar slutar på ?
    svar = svar or (' och '.join(f'”{x.rstrip(".")}”' for x in ratta) + '.' if len(ratta) > 1 else ett)
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': alts, 'visaAlternativ': True, **bas(niva, tn),
         'svarstyp': 'alternativ', 'rättSvar': ratt, 'tolerans': None, 'svarFormat': None, 'svarEnhet': None}
    if kg:
        d['kgInstruktion'] = kg
    return dict(d=d, steg=steg, svar=svar, papper=papper or fraga)


def bokstaver(fraga, ratt, steg, led, niva='E', tn=2, papper=None):
    """Bokstavslista i valfri ordning (namnmangd)."""
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'kort_text', 'rättSvar': ', '.join(ratt), 'tolerans': None, 'svarFormat': 'namnmangd',
         'svarEnhet': None, 'kgInstruktion': 'Skriv bokstäverna, åtskilda med kommatecken.'}
    svar = (', '.join(ratt[:-1]) + ' och ' + ratt[-1]) if len(ratt) > 1 else ratt[0]
    return dict(d=d, steg=steg, svar=svar + '.', papper=papper or fraga)


def para(fraga, etiketter, ratt, steg, led, niva='E', tn=1, papper=None):
    """Para ihop: ett svarsfält per situation, en bokstav i varje."""
    assert len(set(ratt)) == len(ratt) == len(etiketter), fraga
    n = len(ratt)
    d = {'fraga': p(fraga), 'ledtrad': p(led), 'alternativ': [], 'visaAlternativ': False, **bas(niva, tn),
         'svarstyp': 'flera_delar', 'rättSvar': list(ratt), 'tolerans': [None] * n, 'svarFormat': ['namnordning'] * n,
         'svarEnhet': [None] * n, 'svarEtiketter': list(etiketter), 'svarsstruktur': 'ordnad',
         'kgInstruktion': 'Skriv en bokstav i varje ruta.'}
    svar = ', '.join(f'{e} – {r}' for e, r in zip(etiketter, ratt)) + '.'
    return dict(d=d, steg=steg, svar=svar, papper=papper or fraga)


def uppgift(id_, familj, intro, delar, ledtrad, formaga, omr=OMR):
    t, s = intro, '<div class="facit-v2 facit-stegvis">'
    spelDelar = []
    for i, x in enumerate(delar):
        et = chr(97 + i)
        d = dict(x['d'])
        d['etikett'] = et
        d['s'] = facit(x['steg'], x['svar'], d['alternativ'])
        spelDelar.append(d)
        t += f'<p>{et}) {x["papper"]}</p>' if len(delar) > 1 else p(x['papper'])
        s += (f'<div class="facit-del"><span class="facit-mark">{et})</span><div class="facit-arbete">'
              + facit(x['steg'], x['svar']) + '</div></div>')
    s += '</div>'
    nivaer = [d['niva'] for d in spelDelar]
    return {
        'id': id_, 'kap': 2, 'omr': omr, 'niva': max(nivaer, key=RANK.get),
        'poang': '/'.join(str(sum(int(d['poang'].split('/')[k]) for d in spelDelar)) for k in range(3)),
        'familj': familj, 'formaga': formaga, 'traningsniva': max(d['traningsniva'] for d in spelDelar),
        'arbetsinsats': 2 if len(spelDelar) > 1 else 1, 'miniräknare': True, 'geogebra': False, 'spel': True,
        'självrättning': True, 'svarstyp': 'flera_delar', 'rättSvar': [d['rättSvar'] for d in spelDelar],
        'tolerans': [d['tolerans'] for d in spelDelar], 't': t, 's': s, 'ledtrad': p(ledtrad), 'spelIntro': intro,
        'spelDelning': 'deluppgifter', 'spelDelar': spelDelar, 'svarFormat': [d['svarFormat'] for d in spelDelar],
        'svarEnhet': [d['svarEnhet'] for d in spelDelar], 'svarsstruktur': 'ordnad',
        'svarEtiketter': [d['etikett'] for d in spelDelar],
        **({'visaSomDelkort': True} if len(spelDelar) == 1 else {}),
    }


def bokstavslista(par_):
    return ''.join(f'<p><strong>{k}.</strong> {v}</p>' for k, v in par_)


# ---------------------------------------------------------------- delmoment 1: algoritmer och agenter

def algoritmer_och_agenter():
    U = []
    ALG = 'en ändlig följd av entydiga steg som löser ett problem eller ger ett resultat'
    U.append(uppgift('0.01', F_ALG, '', [
        val('Vad är en algoritm?', [
            alt('En ändlig följd av entydiga steg som löser ett problem', True,
                'En algoritm är en exakt beskrivning steg för steg, och den tar slut.'),
            alt('Ett datorprogram skrivet i Python', False,
                'Ett program kan innehålla en algoritm, men algoritmen kan också skrivas på papper eller i ett annat språk.'),
            alt('En dator som kan lära sig själv', False, 'Det beskriver maskininlärning, inte vad en algoritm är.'),
            alt('En gissning som oftast blir rätt', False, 'En algoritm följer bestämda steg. Den gissar inte.')],
            [step('Definitionen', f'En algoritm är {ALG}.')],
            'Tänk på ett recept eller en instruktion som alltid kan följas på samma sätt.'),
        val('Vilken beskrivning är en algoritm?', [
            alt('Börja vid 1. Lägg till 1 tills talet är 10. Skriv talet varje gång.', True,
                'Varje steg är tydligt, och beskrivningen tar slut när talet är 10.'),
            alt('Hitta ett bra sätt att räkna till 10.', False, 'Det säger inte hur man ska göra, steg för steg.'),
            alt('Räkna till 10 på det sätt du tycker är roligast.', False,
                'Stegen är inte bestämda, så olika personer gör olika saker.'),
            alt('Försök att räkna så långt som möjligt.', False, 'Det finns inget slut och inga bestämda steg.')],
            [step('Entydiga steg som tar slut', 'Beskrivningen säger exakt vad som ska göras och när det är klart.')],
            'Kan två personer följa beskrivningen och göra exakt samma sak?', tn=1),
    ], 'En algoritm är en exakt beskrivning som går att följa steg för steg och som tar slut.', ['begrepp']))

    JA, OTYDLIG, OANDLIG = 'Ja, det är en algoritm', 'Nej, stegen är inte entydiga', 'Nej, den tar aldrig slut'

    def algfraga(text, ratt, forkl):
        kom = {JA: 'Varje steg är tydligt, och beskrivningen tar slut.',
               OTYDLIG: 'Olika personer skulle göra olika saker, eftersom stegen inte är exakta.',
               OANDLIG: 'Beskrivningen fortsätter för alltid och ger aldrig något färdigt resultat.'}
        alts = [alt(x, x == ratt, forkl if x == ratt else kom[x]) for x in (JA, OTYDLIG, OANDLIG)]
        return val(f'{text} Är det en algoritm?', alts, [step('Krav på en algoritm', forkl)],
                   'En algoritm har entydiga steg och tar slut.', papper=f'{text} Är det en algoritm? Motivera.')
    U.append(uppgift('0.02', F_ALG, '', [
        algfraga('”Koka upp vatten. Lägg i pastan. Koka i 10 minuter. Häll av vattnet.”', JA,
                 'Stegen är tydliga och kommer i en bestämd ordning, och efter sista steget är pastan klar.'),
        algfraga('”Laga något gott till middag.”', OTYDLIG,
                 'Beskrivningen säger inte vad som ska göras. Två personer skulle laga helt olika saker.'),
        algfraga('”Skriv talet 1. Lägg till 1 och skriv det nya talet. Gör om från andra steget.”', OANDLIG,
                 'Varje steg är tydligt, men det finns inget villkor för att sluta. Beskrivningen tar aldrig slut.'),
    ], 'Kontrollera två saker: är varje steg exakt, och tar beskrivningen slut?', ['begrepp']))

    U.append(uppgift('0.03', F_ALG, p('En elev skriver instruktioner till en robot som ska sortera böcker i en hylla.'), [
        algfraga('”Ta den första boken. Jämför titeln med nästa bok och byt plats om den kommer senare i alfabetet. '
                 'Gör samma sak med nästa par. Börja om tills inga byten behövs.”', JA,
                 'Varje steg är exakt, och sorteringen slutar när en hel genomgång inte behöver några byten.'),
        algfraga('”Ställ böckerna så att det ser snyggt ut.”', OTYDLIG,
                 '”Snyggt” är inte exakt. Roboten kan inte avgöra vad den ska göra.'),
        algfraga('”Flytta den första boken sist. Gör om.”', OANDLIG,
                 'Det finns inget villkor för att sluta, så roboten flyttar böcker för alltid.'),
    ], 'Kan roboten följa instruktionen utan att gissa, och vet den när den är klar?', ['begrepp']))

    U.append(uppgift('0.04', F_ALG, '', [
        val('Vilka av följande är algoritmer? Välj alla som stämmer.', [
            alt('Instruktionen för att ställa upp och räkna ut en multiplikation', True,
                'Den har exakta steg och tar slut när produkten är uträknad.'),
            alt('BFS, som söker en väg i en labyrint', True,
                'BFS följer bestämda steg och stannar när målet hittas eller alla rutor är undersökta.'),
            alt('Ett recept med mått, ordning och tider', True,
                'Ett recept med exakta steg är en algoritm för att laga en maträtt.'),
            alt('En önskan om att få bra betyg', False, 'En önskan säger inget om vad som ska göras steg för steg.')],
            [step('Exakta steg som tar slut', 'Multiplikationen, BFS och receptet har tydliga steg och ett slut. '
                  'Önskan saknar steg.')],
            'Leta efter tydliga steg och ett slut.', tn=2,
            papper='Vilka av följande är algoritmer: uppställd multiplikation, BFS i en labyrint, ett recept med mått '
                   'och tider, en önskan om att få bra betyg?'),
    ], 'En algoritm har exakta steg och tar slut.', ['begrepp']))

    U.append(uppgift('0.05', F_ALG, p('BFS söker en väg i en labyrint från en startruta till en målruta.'), [
        val('Vad är indata till BFS?', [
            alt('Labyrinten, startrutan och målrutan', True, 'Det är det som BFS behöver veta innan sökningen börjar.'),
            alt('Vägen till målet', False, 'Vägen är det BFS räknar fram, alltså utdata.'),
            alt('Antalet steg på vägen', False, 'Antalet steg får man fram efter sökningen.'),
            alt('Datorn som programmet körs på', False, 'Datorn utför algoritmen men är inte indata.')],
            [step('Indata', 'Indata är det algoritmen får när den startar: labyrinten, start och mål.')],
            'Vad måste BFS veta innan sökningen kan börja?'),
        val('Vad är utdata från BFS?', [
            alt('En väg från start till mål', True, 'Det är resultatet som BFS ger tillbaka.'),
            alt('Labyrinten', False, 'Labyrinten är indata. BFS ändrar den inte.'),
            alt('Kön', False, 'Kön är ett hjälpmedel under sökningen, inte resultatet.'),
            alt('Grannordningen', False, 'Grannordningen bestäms innan sökningen och är inte resultatet.')],
            [step('Utdata', 'Utdata är resultatet: en väg från start till mål, om det finns någon.')],
            'Vad får man tillbaka när sökningen är klar?'),
    ], 'Indata är det algoritmen får, utdata är det den ger tillbaka.', ['begrepp']))

    U.append(uppgift('0.06', F_ALG, p('Samma sökalgoritm kan skrivas som ett program i Python och som ett program '
                                       'i JavaScript.'), [
        val('Vad skiljer en algoritm från ett program?', [
            alt('Algoritmen är metoden steg för steg, och programmet är metoden skriven i ett programspråk', True,
                'Därför kan samma algoritm finnas i många olika program.'),
            alt('Ett program löser alltid problemet snabbare än algoritmen', False,
                'Programmet utför algoritmens steg. Det är inte en snabbare metod.'),
            alt('En algoritm kan bara köras på en dator', False,
                'En algoritm kan följas för hand, till exempel på papper.'),
            alt('Det finns ingen skillnad', False, 'Algoritmen är idén, programmet är en version av den i ett visst språk.')],
            [step('Metod och genomförande', 'Algoritmen beskriver vad som ska göras. Programmet skriver samma steg i '
                  'ett visst språk så att en dator kan köra dem.')],
            'Kan samma recept skrivas på svenska och på engelska?', niva='C', tn=3,
            papper='Vad skiljer en algoritm från ett program? Motivera med exemplet.'),
        val('Kan man följa en algoritm utan dator?', [
            alt('Ja, stegen kan följas för hand', True, 'Du kan till exempel spåra BFS på papper.'),
            alt('Nej, en algoritm måste köras på en dator', False,
                'Algoritmer fanns långt före datorerna, till exempel för division.')],
            [step('Algoritmer på papper', 'En algoritm är en beskrivning av steg. Den går att följa med penna och '
                  'papper, även om det tar längre tid.')],
            'Har du själv följt en algoritm utan dator?', papper='Kan man följa en algoritm utan dator, och i så fall hur?'),
    ], 'Skilj på idén (algoritmen) och dess genomförande (programmet).', ['begrepp']))

    AGENT = 'något som uppfattar sin miljö med sensorer och påverkar den med aktuatorer'
    U.append(uppgift('0.07', F_ALG, '', [
        val('Vad är en agent inom AI?', [
            alt('Något som uppfattar sin miljö med sensorer och påverkar den med aktuatorer', True,
                'En agent tar in information och gör något som ändrar miljön.'),
            alt('En person som programmerar AI', False, 'Det är en utvecklare, inte en agent.'),
            alt('En databas med information', False, 'En databas uppfattar ingenting och handlar inte.'),
            alt('Ett program som bara visar text', False,
                'En agent måste ta in information om miljön och välja handlingar.')],
            [step('Definitionen', f'En agent är {AGENT}.')],
            'Vad gör en robotdammsugare: tar den in information, och påverkar den omgivningen?'),
        val('Vilket av följande är en agent?', [
            alt('En robotdammsugare', True, 'Den känner av hinder och smuts och kör och suger upp.'),
            alt('En sten', False, 'En sten uppfattar ingenting och väljer inga handlingar.'),
            alt('En papperskarta', False, 'En karta innehåller information men handlar inte.'),
            alt('En tavla på en vägg', False, 'En tavla uppfattar inte sin miljö och påverkar den inte.')],
            [step('Uppfatta och handla', 'Robotdammsugaren har sensorer (stötsensorer, kamera) och aktuatorer '
                  '(hjul, borstar).')],
            'Leta efter något som både uppfattar och handlar.'),
    ], 'En agent uppfattar sin miljö och handlar i den.', ['begrepp']))

    U.append(uppgift('0.08', F_ALG, p('En robotdammsugare städar en lägenhet.'), [
        val('Vilket av följande är en sensor?', [
            alt('Stötsensorn i fronten', True, 'Den känner av när roboten kör in i något.'),
            alt('Hjulens motorer', False, 'Motorerna får roboten att röra sig. De är aktuatorer.'),
            alt('Borstarna', False, 'Borstarna påverkar golvet. De är aktuatorer.'),
            alt('Laddstationen', False, 'Laddstationen är en del av miljön.')],
            [step('Sensor', 'En sensor tar in information om miljön.')], 'Vad tar in information?'),
        val('Vilket av följande är en aktuator?', [
            alt('Hjulens motorer', True, 'De gör att roboten kan flytta sig.'),
            alt('Kameran', False, 'Kameran tar in information. Den är en sensor.'),
            alt('Stötsensorn', False, 'Den känner av hinder. Den är en sensor.'),
            alt('Smutsen på golvet', False, 'Smutsen är en del av miljön.')],
            [step('Aktuator', 'En aktuator är det agenten använder för att påverka miljön.')], 'Vad gör något i miljön?'),
    ], 'Sensorer tar in information om miljön, och aktuatorer påverkar den.', ['begrepp']))

    def sensor(text, ratt, forkl):
        alts = [alt('Sensor', ratt == 'Sensor', forkl if ratt == 'Sensor' else 'En sensor tar in information. ' + forkl),
                alt('Aktuator', ratt == 'Aktuator', forkl if ratt == 'Aktuator' else
                    'En aktuator påverkar miljön. ' + forkl)]
        return val(f'{text} Är det en sensor eller en aktuator?', alts, [step(ratt, forkl)],
                   'Tar delen in information, eller gör den något i miljön?')
    U.append(uppgift('0.09', F_ALG, '', [
        sensor('Mikrofonen i en röstassistent.', 'Sensor', 'Mikrofonen tar in ljud från rummet.'),
        sensor('Högtalaren i en röstassistent.', 'Aktuator', 'Högtalaren påverkar omgivningen genom att spela upp ljud.'),
        sensor('Termometern i en smart termostat.', 'Sensor', 'Termometern mäter temperaturen.'),
        sensor('Gripklon på en lagerrobot.', 'Aktuator', 'Gripklon lyfter och flyttar varor.'),
    ], 'En sensor tar in information, en aktuator gör något.', ['begrepp']))

    U.append(uppgift('0.10', F_ALG, '', [
        val('Vad gör en rationell agent?', [
            alt('Den väljer den handling som väntas ge bäst resultat utifrån det den har uppfattat', True,
                'Rationell betyder att agenten gör det bästa den kan med den information den har.'),
            alt('Den vet alltid allt om sin miljö', False, 'Ingen agent vet allt. Rationalitet kräver inte det.'),
            alt('Den gör alltid samma sak', False, 'En rationell agent anpassar sina val efter det den uppfattar.'),
            alt('Den väljer slumpmässigt för att vara rättvis', False,
                'Slumpmässiga val är sällan de som ger bäst resultat.')],
            [step('Rationell agent', 'En rationell agent väljer den handling som väntas ge bäst resultat, '
                  'utifrån det den har uppfattat.')],
            'Kan agenten göra bättre än det bästa den vet?', niva='C', tn=3),
        val('En robotdammsugare missar smuts under en soffa som den inte kan se. Kan den ändå vara rationell?', [
            alt('Ja, om den gör det bästa den kan utifrån det den har uppfattat', True,
                'Rationell är inte samma sak som allvetande.'),
            alt('Nej, en rationell agent missar aldrig något', False,
                'En rationell agent kan missa sådant den inte kan uppfatta.'),
            alt('Nej, agenter kan aldrig vara rationella', False, 'Många enkla agenter är rationella i sina miljöer.')],
            [step('Rationell men inte allvetande', 'Smutsen syns inte för roboten. Om den gör det bästa den kan med '
                  'det den vet är den ändå rationell.')],
            'Måste en rationell agent veta allt?', niva='C', tn=3,
            papper='En robotdammsugare missar smuts under en soffa som den inte kan se. Kan den ändå vara rationell? '
                   'Motivera.'),
    ], 'Rationell betyder att agenten gör det bästa den kan med det den vet.', ['begrepp', 'resonemang']))

    return U


# ---------------------------------------------------------------- delmoment 2: miljöns egenskaper

def egenskapsfraga(scen, prop):
    text, egen = S[scen]
    i, forkl = egen[prop]
    ratt, fel = PAR[prop][i], PAR[prop][1 - i]
    alts = [alt(x, x == ratt, forkl if x == ratt else f'{x} betyder att {DEF[x]}. {forkl}') for x in PAR[prop]]
    return val(FRAGA[prop], alts, [step(RUBRIK[prop], forkl)], LEDTRAD[prop],
               papper=FRAGA[prop] + ' Motivera.')


SCENARIO_UPPG = [
    ('sudoku', ['OBS', 'DET', 'STA']), ('bil', ['DET', 'STA', 'DIS']), ('kakor', ['EPI', 'OBS', 'AGE']),
    ('poker', ['OBS', 'DET', 'AGE']), ('dammsugare', ['OBS', 'STA', 'DIS']), ('korsord', ['EPI', 'DET', 'DIS']),
    ('tetris', ['OBS', 'DET', 'STA']), ('memory', ['OBS', 'DET', 'EPI']), ('fia', ['OBS', 'DET', 'AGE']),
    ('rontgen', ['EPI', 'STA', 'AGE']), ('dronare', ['DET', 'STA', 'DIS']), ('lager', ['OBS', 'EPI', 'AGE']),
    ('schema', ['OBS', 'EPI', 'DIS']), ('termostat', ['OBS', 'STA', 'DIS']), ('robotfotboll', ['OBS', 'DIS', 'AGE']),
    ('rubik', ['OBS', 'DET', 'EPI']),
]

# Listor: (scenarier A–F, (egenskap, värde) för a, (egenskap, värde) för b)
LISTOR = [
    (['sudoku', 'fia', 'dronare', 'memory', 'tetris', 'schema'], ('DET', 1), ('STA', 1)),
    (['poker', 'korsord', 'luffarschack', 'memory', 'bors', 'tetris'], ('OBS', 1), ('AGE', 1)),
    (['pant', 'schack', 'rontgen', 'lager', 'sudoku', 'kakor'], ('EPI', 0), ('AGE', 1)),
    (['bil', 'rubik', 'termostat', 'luffarschack', 'robotfotboll', 'memory'], ('DIS', 1), ('OBS', 0)),
    (['schack', 'bors', 'korsord', 'grasklippare', 'fia', 'rubik'], ('STA', 0), ('DET', 0)),
    (['kakor', 'dammsugare', 'sudoku', 'poker', 'schema', 'tetris'], ('OBS', 0), ('EPI', 1)),
]


def listuppgift(id_, scen, a, b):
    bok = 'ABCDEF'
    intro = p('Här beskrivs sex miljöer.') + bokstavslista([(bok[i], S[s][0]) for i, s in enumerate(scen)])
    delar = []
    for prop, varde in (a, b):
        namn = PAR[prop][varde]
        ratt = [bok[i] for i, s in enumerate(scen) if S[s][1][prop][0] == varde]
        assert 1 <= len(ratt) <= 5, (id_, prop)
        steg = [step(f'{bok[i]}: {PAR[prop][S[s][1][prop][0]].lower()}', S[s][1][prop][1]) for i, s in enumerate(scen)]
        fraga = (f'Vilka av miljöerna har flera agenter?' if namn == 'Flera agenter' else
                 f'Vilka av miljöerna är {PLURAL[namn]}?')
        delar.append(bokstaver(fraga, ratt, steg, f'{namn} betyder att {DEF[namn]}.'))
    return uppgift(id_, F_MILJO, intro, delar, 'Gå igenom miljöerna en i taget och fråga dig vad egenskapen betyder.',
                   ['begrepp'])


def begreppspar(id_, begrepp, ordning):
    """Para ihop begrepp 1–4 med förklaringarna A–D (ordning anger förklaringarnas ordning)."""
    bok = 'ABCD'
    forkl = [begrepp[k] for k in ordning]
    intro = (p('Begrepp:') + bokstavslista([(str(i + 1), b) for i, b in enumerate(begrepp)]) + p('Förklaringar:')
             + bokstavslista([(bok[i], DEF[b][0].upper() + DEF[b][1:] + '.') for i, b in enumerate(forkl)]))
    ratt = [bok[forkl.index(b)] for b in begrepp]
    steg = [step(f'{i + 1}. {b}', f'{b} betyder att {DEF[b]}.') for i, b in enumerate(begrepp)]
    return uppgift(id_, F_MILJO, intro, [
        para('Vilken förklaring, A–D, hör till varje begrepp 1–4?', [str(i + 1) for i in range(4)], ratt, steg,
             'Börja med det begrepp du är säkrast på.', tn=1, papper='Para ihop begreppen 1–4 med förklaringarna A–D.'),
    ], 'Varje förklaring passar till exakt ett begrepp.', ['begrepp'])


def situationspar(id_, rader, beskr, ratt, forkl, tn=2):
    bok = 'ABCD'
    intro = (p('Situationer:') + bokstavslista([(str(i + 1), S[r][0]) for i, r in enumerate(rader)])
             + p('Beskrivningar av miljön:') + bokstavslista([(bok[i], b) for i, b in enumerate(beskr)]))
    steg = [step(f'Situation {i + 1}: {k}', f) for i, (k, f) in enumerate(zip(ratt, forkl))]
    return uppgift(id_, F_MILJO, intro, [
        para('Vilken beskrivning, A–D, passar bäst till varje situation 1–4?', [str(i + 1) for i in range(4)], ratt,
             steg, 'Leta först efter den egenskap som gör en situation speciell.', tn=tn,
             papper='Para ihop situationerna 1–4 med den beskrivning A–D som passar bäst.'),
    ], 'Varje beskrivning passar till exakt en situation.', ['begrepp'])


EGENSKAPER = ['Fullt eller delvis observerbar', 'Deterministisk eller stokastisk', 'Episodisk eller sekventiell',
              'Statisk eller dynamisk', 'Diskret eller kontinuerlig', 'En eller flera agenter']


def skillnad(id_, a, b, ratt, forkl, andra):
    intro = p(f'Miljö 1: {a}') + p(f'Miljö 2: {b}')
    alts = [alt(x, x == ratt, forkl if x == ratt else kom) for x, kom in [(ratt, forkl)] + andra]
    return uppgift(id_, F_MILJO, intro, [
        val('Vilken egenskap skiljer miljöerna åt?', alts, [step(ratt, forkl)],
            'Leta efter den enda skillnaden mellan miljöerna och fråga dig vilket egenskapspar den hör till.',
            niva='C', tn=3, papper='Vilken egenskap skiljer miljöerna åt? Motivera.'),
    ], 'Två miljöer kan vara lika i allt utom en egenskap.', ['begrepp', 'resonemang'])


def miljoer():
    U = []
    n = 11
    for scen, props in SCENARIO_UPPG:
        U.append(uppgift(f'0.{n}', F_MILJO, p(S[scen][0]), [egenskapsfraga(scen, x) for x in props],
                         'Fråga dig vad egenskapen betyder och jämför med situationen.', ['begrepp']))
        n += 1
    for scen, a, b in LISTOR:
        U.append(listuppgift(f'0.{n}', scen, a, b))
        n += 1
    U.append(begreppspar(f'0.{n}', ['Stokastisk', 'Episodisk', 'Dynamisk', 'Delvis observerbar'], [2, 3, 0, 1])); n += 1
    U.append(begreppspar(f'0.{n}', ['Deterministisk', 'Sekventiell', 'Kontinuerlig', 'Flera agenter'], [3, 0, 2, 1])); n += 1
    U.append(situationspar(f'0.{n}', ['pant', 'fia', 'memory', 'dronare'],
                           ['Delvis observerbar men deterministisk', 'Kontinuerlig och dynamisk',
                            'Episodisk', 'Fullt observerbar men stokastisk'],
                           ['C', 'D', 'A', 'B'],
                           ['Varje burk bedöms för sig, så miljön är episodisk.',
                            'Alla pjäser syns, men tärningen gör spelet slumpmässigt.',
                            'Korten är dolda, men de ligger kvar och visar alltid samma bild.',
                            'Vinden ändras hela tiden, och läge och höjd kan ändras steglöst.'])); n += 1
    U.append(situationspar(f'0.{n}', ['sudoku', 'poker', 'tetris', 'rontgen'],
                           ['Fullt observerbar, stokastisk och dynamisk', 'Episodisk och statisk med en agent',
                            'Fullt observerbar, deterministisk och statisk',
                            'Delvis observerbar och stokastisk med flera agenter'],
                           ['C', 'D', 'A', 'B'],
                           ['Allt syns, inget är slumpmässigt och rutnätet står still.',
                            'Korten är dolda och blandas, och fem andra spelare deltar.',
                            'Allt syns, men nästa bit är slumpmässig och biten faller medan programmet tänker.',
                            'Varje bild bedöms för sig, bilden står still och bara programmet fattar beslut.'])); n += 1
    U.append(situationspar(f'0.{n}', ['robotfotboll', 'rubik', 'termostat', 'luffarschack'],
                           ['En agent, fullt observerbar och diskret', 'Två agenter som tävlar, fullt observerbar '
                            'och diskret', 'Flera agenter som både samarbetar och tävlar',
                            'En agent, kontinuerlig och dynamisk'],
                           ['C', 'A', 'D', 'B'],
                           ['Lagkamraterna samarbetar och motståndarna tävlar.',
                            'Roboten är ensam, ser hela kuben och har ett begränsat antal vridningar.',
                            'AI:n är ensam, och temperaturen ändras steglöst och hela tiden.',
                            'Programmet och människan tävlar på nio rutor som båda ser.'], tn=2)); n += 1
    andra = {x: f'Den egenskapen är densamma i båda miljöerna.' for x in EGENSKAPER}
    U.append(skillnad(f'0.{n}', 'Ett schackprogram spelar mot en människa utan klocka.',
                      'Ett schackprogram spelar blixtschack. Klockan går medan programmet tänker, och den som får slut på '
                      'tid förlorar.', 'Statisk eller dynamisk',
                      'Med klockan händer något medan programmet tänker: tiden går. Brädet står still, men tiden '
                      'påverkar resultatet, så miljön är inte längre helt statisk.',
                      [(x, andra[x]) for x in ['Deterministisk eller stokastisk', 'Fullt eller delvis observerbar',
                                               'En eller flera agenter']])); n += 1
    U.append(skillnad(f'0.{n}', 'Ett program spelar memory med alla kort uppvända.',
                      'Ett program spelar memory med korten med baksidan upp.', 'Fullt eller delvis observerbar',
                      'I den andra miljön är korten dolda, så programmet ser inte allt som behövs.',
                      [(x, andra[x]) for x in ['Deterministisk eller stokastisk', 'Statisk eller dynamisk',
                                               'Diskret eller kontinuerlig']])); n += 1
    U.append(skillnad(f'0.{n}', 'En dator spelar Fia och slår en tärning före varje drag.',
                      'En dator spelar en variant av Fia där varje spelare själv väljer hur många steg, 1–6, pjäsen ska '
                      'gå.', 'Deterministisk eller stokastisk',
                      'Utan tärning finns ingen slump. Nästa läge bestäms helt av det drag som väljs.',
                      [(x, andra[x]) for x in ['Fullt eller delvis observerbar', 'En eller flera agenter',
                                               'Diskret eller kontinuerlig']])); n += 1
    U.append(skillnad(f'0.{n}', 'Ett program rättar ett prov fråga för fråga.',
                      'Ett program väljer nästa fråga i ett prov utifrån hur eleven svarade på de tidigare frågorna.',
                      'Episodisk eller sekventiell',
                      'I den andra miljön påverkar varje svar vilka frågor som kommer sedan, så besluten hänger ihop.',
                      [(x, andra[x]) for x in ['Statisk eller dynamisk', 'En eller flera agenter',
                                               'Fullt eller delvis observerbar']])); n += 1
    U.append(uppgift(f'0.{n}', F_MILJO, p('En agent vill räkna ut hela sin plan i förväg och sedan följa den utan att '
                                         'titta på miljön igen.'), [
        val('Vilka egenskaper behöver miljön ha för att det ska fungera? Välj alla som stämmer.', [
            alt('Fullt observerbar', True, 'Agenten måste veta exakt var den startar.'),
            alt('Deterministisk', True, 'Varje handling måste ge det resultat som planen räknar med.'),
            alt('Statisk', True, 'Miljön får inte ändras medan agenten planerar.'),
            alt('Kontinuerlig', False, 'Steglösa värden gör planeringen svårare, men det är inte det som avgör.'),
            alt('Flera agenter', False, 'Andra agenter gör det svårare att förutse vad som händer.')],
            [step('Inga överraskningar', 'Agenten måste känna hela läget från början (fullt observerbar), varje '
                  'handling måste ge ett känt resultat (deterministisk), och miljön får inte ändras under tiden '
                  '(statisk).')],
            'Vad kan få planen att gå fel om agenten inte tittar igen?', niva='A', tn=4,
            papper='Vilka egenskaper behöver miljön ha för att det ska fungera? Motivera.',
            svar='Fullt observerbar, deterministisk och statisk.'),
    ], 'Tänk på allt som kan överraska agenten.', ['begrepp', 'resonemang'])); n += 1
    U.append(uppgift(f'0.{n}', F_MILJO, p('Ingen kan veta vilket drag en motståndare i schack kommer att göra. Ändå '
                                         'räknas schack som en deterministisk miljö.'), [
        val('Varför?', [
            alt('Ett drag ger alltid samma nya ställning, och osäkerheten kommer från en annan agent, inte från slump',
                True, 'Spelreglerna innehåller ingen slump. Motståndaren är en agent som väljer drag.'),
            alt('Motståndaren gör alltid samma drag', False, 'Det gör den inte. Därför är schack svårt.'),
            alt('Schackprogram vet alltid vilket drag motståndaren gör', False, 'Programmet kan bara gissa och räkna.'),
            alt('Alla brädspel är deterministiska', False, 'Fia och Monopol har tärningar och är stokastiska.')],
            [step('Regler utan slump', 'När ett drag görs blir den nya ställningen alltid densamma. Det som är svårt '
                  'att förutse är motståndarens val, och det hanteras som en miljö med flera agenter.')],
            'Finns det något slumpmässigt i schackets regler?', niva='C', tn=3,
            papper='Varför räknas schack ändå som deterministiskt? Motivera.'),
    ], 'Skilj på slump i reglerna och osäkerhet om vad andra agenter väljer.', ['begrepp', 'resonemang'])); n += 1
    U.append(uppgift(f'0.{n}', F_MILJO, p('Många spel är fullt observerbara, deterministiska, statiska och diskreta. '
                                         'Den verkliga världen, till exempel trafiken, är det sällan.'), [
        val('Vad är den viktigaste förklaringen?', [
            alt('Spelets regler bestämmer allt som kan hända, men i världen finns sådant som sensorerna inte når, '
                'slump, tid som går och steglösa värden', True,
                'Det är därför verkliga agenter som självkörande bilar är så mycket svårare att bygga.'),
            alt('Datorer är bättre på spel än på trafik', False, 'Det är en följd av skillnaden, inte förklaringen.'),
            alt('Spel har färre regler än trafiken', False, 'Antalet regler är inte det som gör skillnaden.'),
            alt('I spel finns bara en agent', False, 'Schack och poker har flera agenter men är ändå spel.')],
            [step('Regler mot verklighet', 'I ett spel är allt som kan hända bestämt av reglerna. I verkligheten '
                  'finns dolda saker, oväntade händelser, tid som går och mätvärden som kan vara vad som helst.')],
            'Vad är det som reglerna i ett spel tar bort?', niva='A', tn=4,
            papper='Varför är verkliga miljöer svårare för en agent än spel? Motivera.'),
    ], 'Jämför vad reglerna i ett spel bestämmer med vad som kan hända i verkligheten.', ['begrepp', 'resonemang']))
    return U


def alla():
    U = algoritmer_och_agenter() + miljoer()
    ids = [u['id'] for u in U]
    assert ids == [f'0.{i:02d}' for i in range(1, len(U) + 1)], ids
    return U


def main():
    skriv = '--skriv' in sys.argv
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    nya = alla()
    bank = [u for u in bank if not u['id'].startswith('0.')] + nya
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    delkort = sum(len(u['spelDelar']) for u in nya)
    print(f'{len(nya)} uppgifter, {delkort} delkort i Agenter och miljöer. Ändrad: {ut != src}')
    if skriv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
