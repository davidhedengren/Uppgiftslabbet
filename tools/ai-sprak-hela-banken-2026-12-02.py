"""AI: åtgärder efter den språkliga granskningen av hela banken (användarbeslut 2026-12-02, ”Ja, åtgärda allt”).

1. Fel: frågor på papper som hänvisade till alternativ som bara finns i Kunskapsgymmet, språkfel, och delfrågor på
   papper som avslöjade svaret på en tidigare del (delkorten behåller talen, eftersom de ska vara självbärande).
2. Malltext: maskininlärningens inledningar och metodförklaringar, A–D på papper i hela 4.*, upprepat ”Motivera.”.
3. Enhetligt språk: ”Vilket värde får roten?”, ”hittar” i stället för ”returnerar”, ”falskt positivt”, ”8-pusslet”,
   mellanslag kring likhetstecken. Spelträden som då fick samma text har fått egna korta sammanhang.
”Pröva på kartan” i facit togs bort samma dag, i ai_labyrintdidaktik.tillampning. Idempotent.
  python tools/ai-sprak-hela-banken-2026-12-02.py [--skriv]     därefter bygg-ai-nivaer-2026-11-11.py
"""
import json
import os
import re
import sys

BANK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uppgifterai.js')

# (gammal, ny, omfång): 'alla' = hela uppgiften, 't' = bara papperstexten, 's' = bara huvudfacit
E = {
    # Svarslistan saknades på papper
    '0.01': [('b) Vilken beskrivning är en algoritm?', 'b) Ge ett exempel på en algoritm.', 't'),
             ('Svar:</strong> Börja vid 1. ', 'Svar:</strong> Till exempel: Börja vid 1. ', 's')],
    '0.07': [('b) Vilket av följande är en agent?', 'b) Ge ett exempel på en agent.', 't'),
             ('Svar:</strong> En robotdammsugare.', 'Svar:</strong> Till exempel en robotdammsugare.', 's')],
    '0.08': [('a) Vilket av följande är en sensor?', 'a) Ge exempel på en sensor hos robotdammsugaren.', 't'),
             ('b) Vilket av följande är en aktuator?', 'b) Ge exempel på en aktuator hos robotdammsugaren.', 't'),
             ('Svar:</strong> Stötsensorn i fronten.', 'Svar:</strong> Till exempel stötsensorn i fronten.', 's'),
             ('Svar:</strong> Hjulens motorer.', 'Svar:</strong> Till exempel hjulens motorer.', 's')],
    '0.46': [('b) Vilket av tillstånden är ett måltillstånd?', 'b) Ge ett exempel på ett måltillstånd.', 't'),
             ('Svar:</strong> (4, 3).', 'Svar:</strong> Till exempel (4, 3).', 's')],
    '0.48': [('a) Vilket av tillstånden är ett måltillstånd?', 'a) Ge ett exempel på ett måltillstånd.', 't'),
             ('Svar:</strong> (5, 0).', 'Svar:</strong> Till exempel (5, 0).', 's')],
    '0.54': [('c) Vilket är ett bra måltest?', 'c) Formulera ett måltest.', 't')],
    # Språkfel och klumpiga meningar
    '0.43': [('<p>Varför räknas schack ändå som deterministiskt? Motivera.</p>', '<p>Varför? Motivera.</p>', 't')],
    '1.36': [('med DFS (vänster gren först) med en stack', 'med DFS och en stack (vänster gren först)', 'alla')],
    '1.47': [('med DFS (vänster gren först) med en stack', 'med DFS och en stack (vänster gren först)', 'alla')],
    '1.72': [('med DFS (vänster gren först) med en stack', 'med DFS och en stack (vänster gren först)', 'alla')],
    '1.69': [('Sökningen stoppar när ett mål hittas (vänster gren först).',
              'Vänster gren undersöks först, och sökningen stoppar när ett mål hittas.', 'alla')],
    '2.09': [('Girig sökning jämför', 'Girig bäst först jämför', 'alla'), ('är girig sökning', 'är girig bäst först', 'alla')],
    '2.121': [('Åttapusslet', '8-pusslet', 'alla')],
    '2.122': [('Hur många minuter får patient B vänta från att hon kommer in tills hon träffar läkaren?',
               'Hur många minuter får patient B vänta?', 'alla')],
    '3.07': [('Antag att', 'Anta att', 'alla')],
    '3.16': [('slå roten bästa alternativ', 'slå rotens bästa alternativ', 'alla')],
    '4.08': [('En energiförening tränar', 'Ett elbolag tränar', 'alla')],
    # Delfrågor på papper som avslöjade en tidigare del
    '2.16': [('P har h(n) = 2, men det är 8 steg från P till målet. Vilka av', 'Jämför svaren på a och b. Vilka av', 't')],
    '2.19': [('BFS tar ut 16 rutor och A* tar ut 8 rutor. Varför', 'Varför', 't')],
    '2.119': [('är det bara 4 rutor, men g(n) = 8. Vad', 'är det bara 4 rutor. Vad', 't')],
    '3.73': [('b) A har värdet 4. ', 'b) ', 't'), ('B beskärs efter L3 och ger inget bättre än A. Sökningen', 'Sökningen', 't')],
    '3.74': [('b) A har värdet 3. ', 'b) ', 't'), ('c) B får värdet 5. ', 'c) ', 't')],
    '3.75': [('b) A har värdet 6. ', 'b) ', 't'), ('B beskärs efter L3 och ger inget bättre än A. Sökningen', 'Sökningen', 't')],
    '3.76': [('b) A har värdet 5. ', 'b) ', 't')],
    '3.77': [('b) A har värdet 6. ', 'b) ', 't')],
    '3.80': [('b) Datorn vet att A ger 3. ', 'b) ', 't'),
             ('I ordningen A, B, C bedöms 4 slutlägen, i ordningen B, C, A 6. Varför', 'Varför', 't')],
    '4.12': [('i stället för att ta de sista 750?', 'i stället för att ta de sista?', 't')],
    '4.23': [('Träffsäkerheten är 0,986. Varför', 'Träffsäkerheten är hög. Varför', 't')],
    '4.27': [('Precisionen är 0,5. Vad betyder det för eleverna?', 'Vad betyder modellens precision för eleverna?', 't')],
    '4.64': [('Med k = 3 blir svaret ätlig, men den allra närmaste svampen är giftig.',
              'Den allra närmaste svampen är giftig.', 't')],
    '4.72': [('Nu är C1 = 1 och C2 = 7. Vilken mätning', 'C1 ligger kvar i 1. Vilken mätning', 't')],
    # Maskininlärning: frågor som behövde sina alternativ, som öppna frågor på papper
    '4.05': [('c) Vilket av exemplen är inte maskininlärning?',
              'c) Är en miniräknare som räknar ut 12 · 34 ett exempel på maskininlärning? Motivera.', 't'),
             ('Svar:</strong> En miniräknare som räknar ut 12 · 34.',
              'Svar:</strong> Nej, den följer fasta regler och lär sig inget av exempel.', 's')],
    '4.13': [('Vad är bästa sättet att få röstassistenten att fungera för fler?',
              'Hur kan man få röstassistenten att fungera för fler?', 't')],
    '4.33': [('Vad räknar precisionen på?', 'Vilka fall delar man med när man beräknar precisionen?', 't'),
             ('Vad måste då gälla för antalen i matrisen?',
              'Vad måste då gälla för antalet falskt positiva och antalet falskt negativa?', 't')],
    '4.35': [('(positiv) eller inte. Vilket fel är allvarligast?',
              '(positiv) eller inte. Vilket fel är allvarligast, falskt positivt eller falskt negativt? Motivera.', 't'),
             ('Vilket fel är oftast allvarligast för användaren?',
              'Vilket fel är oftast allvarligast för användaren, falskt positivt eller falskt negativt? Motivera.', 't')],
    '4.47': [('c) Vilken data passar sämst för en linjär modell?',
              'c) Passar en linjär modell för temperaturen under ett dygn? Motivera.', 't'),
             ('Svar:</strong> Temperaturen under ett dygn, som stiger till eftermiddagen och sjunker på kvällen.',
              'Svar:</strong> Nej, temperaturen stiger till eftermiddagen och sjunker på kvällen.', 's')],
    '4.51': [('Var ligger w efter steget?', 'Ligger w närmare eller längre från minimum efter steget? Motivera.', 't')],
    '4.55': [('I vilken ordning sker ett steg när en modell tränas med gradientnedstigning?',
              'Vilka fyra moment ingår i ett steg? Skriv dem i ordning.', 't')],
    '4.68': [('Vad är typiskt för k-means?', 'Behöver k-means etiketter? Vem bestämmer antalet kluster?', 't')],
    '4.90': [('Vilken regel följer den?', 'Vilken regel följer den, OCH eller ELLER?', 't')],
    '4.94': [('b) Vilket bias gör att', 'b) Ge exempel på ett bias som gör att', 't'),
             ('c) Vilket bias gör att', 'c) Ge exempel på ett bias som gör att', 't'),
             ('Svar:</strong> b = −3.', 'Svar:</strong> Till exempel b = −3.', 's'),
             ('Svar:</strong> b = 1.', 'Svar:</strong> Till exempel b = 1.', 's')],
}
for _i in ('0.55', '0.56'):
    E[_i] = [(' Para ihop begreppen med exemplen.', '', 'alla')]
for _i in range(27, 33):
    E[f'0.{_i}'] = [('<p>Här beskrivs sex miljöer.</p>', '', 'alla')]
METOD = 'Vilken sökmetod passar bäst: BFS, DFS, A* eller minimax? Motivera.'
GRAD = ('Modellen tränas med gradientnedstigning. Vikten w uppdateras med regeln w<sub>ny</sub> = w − α · lutning. α (alfa) '
        'kallas inlärningstakten och bestämmer hur långa stegen blir. Lutningen visar hur felet ändras: är den positiv blir '
        'felet större om w ökar.')
for _i in ('4.48', '4.53', '4.55'):
    E.setdefault(_i, []).insert(0, (GRAD, 'En modell tränas med gradientnedstigning och regeln w<sub>ny</sub> = w − α · lutning, '
                                    'där α är inlärningstakten.', 'alla'))
# Mallmeningar i maskininlärningen, i t, spelIntro och fraga
ML = [(re.compile(r'<p>(?:Utgå från materialet som modellen|Jämför uppgifterna nedan|Undersök hur träningen går till)[^<]*</p>'), ''),
      (re.compile(r' Raderna är den verkliga (?:klassen|frukten) och kolumnerna det (?:modellen förutsade|AI:n gissade)\.'), ''),
      (re.compile(r' Avståndet i kvadrat mellan två punkter är \(Δx\)² \+ \(Δy\)², och den nya punkten får den klass som flest av '
                  r'de k närmaste grannarna har\.'), ''),
      (re.compile(r' Algoritmen k-means gör så här: varje punkt tillhör det närmaste centrumet, och sedan flyttas varje centrum '
                  r'till medelvärdet av sina punkter\.'), ''),
      (re.compile(r'(träffsäkerheten \(accuracy\)|recall \(täckningen\)|precisionen|recall för päron), alltså andelen[^.?<]*'), r'\1')]
ROT = re.compile(r'Bestäm rotens minimaxvärde\.|Vilket värde får rotnoden R\?|Bestäm värdet i roten R\.|'
                 r'Vilket minimaxvärde får roten när båda väljer så bra de kan\?')
RETUR = [(r'\bsom returneras\b', 'som hittas'), (r'\bden returnerade vägen\b', 'vägen till målet'), (r'\breturnerar\b', 'hittar')]
# Spelträd som annars får samma text som ett annat: (gammal första mening, nya)
SAMMANHANG = {
    '3.105': ('En schackdator räknar några drag framåt.', 'En schackdator analyserar ett slutspel.'),
    '3.118': ('En schackdator räknar några drag framåt.', 'En schackdator analyserar ett slutspel.'),
    '3.132': ('En schackdator räknar några drag framåt.', 'En schackdator letar efter ett bra svarsdrag.'),
    '3.106': ('I ett strategispel planerar en spelagent sina drag.', 'I ett rymdspel planerar en spelagent sina drag.'),
    '3.119': ('I ett strategispel planerar en spelagent sina drag.', 'I ett riddarspel planerar en spelagent sina drag.'),
    '3.116': ('Två spelare tar stickor i tur och ordning.', 'Två spelare tar stenar från en hög.', 'stickorna är slut', 'stenarna är slut'),
    '3.127': ('Två spelare tar stickor i tur och ordning.', 'Två spelare tar stenar från en hög.', 'stickorna är slut', 'stenarna är slut'),
    '3.120': ('Två spelare tar stickor i tur och ordning.', 'Två spelare tar kulor ur en skål.', 'stickorna är slut', 'kulorna är slut'),
    '3.108': ('Två elever spelar ett räknespel.', 'Två kompisar spelar ett räknespel.'),
    '3.121': ('Två elever spelar ett räknespel.', 'Två kompisar spelar ett räknespel.'),
    '3.134': ('Två elever spelar ett räknespel.', 'Två syskon spelar ett räknespel.'),
    '3.109': ('I ett brädspel utan tärning räknar datorn igenom alla drag.', 'I damspel räknar datorn igenom några drag.'),
    '3.136': ('I ett brädspel utan tärning räknar datorn igenom alla drag.', 'I damspel räknar datorn igenom några drag.'),
    '3.122': ('I ett brädspel utan tärning räknar datorn igenom alla drag.', 'I othello räknar datorn igenom några drag.'),
    '3.111': ('I ett kortspel för två väljer spelarna kort i tur och ordning.', 'Två kusiner spelar ett kortspel.'),
    '3.130': ('I ett kortspel för två väljer spelarna kort i tur och ordning.', 'Två kusiner spelar ett kortspel.'),
    '3.123': ('I ett kortspel för två väljer spelarna kort i tur och ordning.', 'Två robotar spelar ett kortspel.'),
    '3.135': ('I ett kortspel för två väljer spelarna kort i tur och ordning.', 'Två grannar spelar ett kortspel.'),
    '3.99': ('Två robotar spelar ett spel där de turas om att flytta.', 'Två robotar flyttar pjäser på ett bräde.'),
    '3.131': ('Två robotar spelar ett spel där de turas om att flytta.', 'Två robotar tävlar i att flytta klossar.'),
    '3.100': ('Två spelare turas om i ett enkelt brädspel.', 'Två syskon spelar ett brädspel.'),
    '3.139': ('Två spelare turas om i ett enkelt brädspel.', 'Två syskon spelar ett brädspel.'),
    '3.125': ('Två spelare turas om i ett enkelt brädspel.', 'Två vänner testar ett nytt brädspel.'),
    '3.137': ('Två spelare turas om i ett enkelt brädspel.', 'Två klasskamrater har hittat på ett brädspel.'),
    '3.113': ('En dator spelar fyra i rad mot en människa.', 'En dator spelar fyra i rad mot en elev.'),
    '3.133': ('En dator spelar fyra i rad mot en människa.', 'En dator spelar fyra i rad mot en elev.'),
    '3.126': ('En dator spelar fyra i rad mot en människa.', 'En dator spelar fyra i rad mot en lärare.'),
    '3.138': ('En dator spelar fyra i rad mot en människa.', 'En dator spelar fyra i rad mot en världsmästare.'),
    '3.102': ('En AI i ett datorspel väljer', 'En AI i ett äventyrsspel väljer'),
    '3.129': ('En AI i ett datorspel väljer', 'En AI i ett fotbollsspel väljer'),
    '3.103': ('En spelagent i luffarschack bedömer', 'En spelagent i damspel bedömer'),
    '3.128': ('En spelagent i luffarschack bedömer', 'En spelagent i othello bedömer'),
    '3.140': ('En spelagent i luffarschack bedömer', 'En spelagent i kinaschack bedömer'),
    '3.114': ('i ett pusselspel för två', 'i ett ordspel för två'), '3.124': ('i ett pusselspel för två', 'i ett ordspel för två'),
    '3.117': ('i ett pusselspel för två', 'i ett byggspel för två'),
    '3.228': ('En sparare väljer mellan olika fonder', 'En pensionssparare väljer mellan olika fonder'),
    '3.231': ('En sparare väljer mellan olika fonder', 'En nybliven sparare väljer mellan olika fonder'),
    '3.230': ('En butik och en konkurrent sätter', 'En skobutik och en konkurrent sätter'),
}
TATT = {'2.01', '2.02', '2.05', '2.06', '2.07', '2.08', '2.09', '2.10', '2.11', '3.03'}


def strangar(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [strangar(x, f) for x in o]
    if isinstance(o, dict):
        return {k: (v if k in ('id', 'omr', 'familj', 'omrTidigare', 'familjTidigare') else strangar(v, f)) for k, v in o.items()}
    return o


def text(f):
    """Kör f bara på text, inte i taggar eller figurer."""
    return lambda h: ''.join(x if x.startswith('<') else f(x) for x in re.split(r'(<svg.*?</svg>|<[^>]*>)', h, flags=re.S) if x)


def luft(x):
    x = re.sub(r'(?<=[\w)])(=)(?=[\w(−])', ' = ', x)
    return re.sub(r'(?<=[\d)])([+·])(?=[\dgh])', r' \1 ', x)


def byt(u, par):
    for a, b, omf in par:
        if omf == 'alla':
            u = strangar(u, lambda h: h.replace(a, b))
        else:
            assert a in u[omf] or b in u[omf], (u['id'], a[:70])
            if not (a in b and b in u[omf]):
                u[omf] = u[omf].replace(a, b)
    return u


def oppna(u):
    """Flervalen bort ur papperstexten och bokstavskommentarerna bort ur huvudfacit."""
    if 'ul-alt' not in u['t']:
        return
    u['t'] = re.sub(r'<p class="ul-alt">.*?</p>', '', u['t'])
    u['s'] = re.sub(r'<ul><li><strong>[A-E]:</strong>.*?</ul>', '', u['s'], flags=re.S)
    assert not re.search(r'Svar:</strong> [A-E]\.</p>', u['s']), u['id']


def bearbeta(u):
    id_ = u['id']
    u = byt(u, E.get(id_, []))
    if id_ in SAMMANHANG:
        x = SAMMANHANG[id_]
        for a, b in zip(x[::2], x[1::2]):
            assert a in u['t'] or b in u['t'], id_
            u = strangar(u, lambda h: h.replace(a, b))
    for k in ('t', 'spelIntro'):
        if id_.startswith('4.'):
            for rx, b in ML:
                u[k] = rx.sub(b, u[k])
    for d in u['spelDelar']:
        if id_.startswith('4.'):
            for rx, b in ML:
                d['fraga'] = rx.sub(b, d['fraga'])
        if id_.startswith('3.') and id_ not in ('3.04', '3.05'):
            d['fraga'] = ROT.sub('Vilket värde får roten?', d['fraga'])
    if id_.startswith('3.') and id_ not in ('3.04', '3.05'):
        u['t'] = ROT.sub('Vilket värde får roten?', u['t'])
    if id_.startswith('4.'):
        oppna(u)
        u = strangar(u, lambda h: re.sub(r'\b([Ff]alskt|[Ss]ant) (positiv|negativ)\b', r'\1 \2t', h))
    if id_.startswith(('1.', '2.')):
        for a, b in RETUR:
            u = strangar(u, lambda h: re.sub(a, b, h))
    if id_ in ('3.04', '3.05'):  # bindestreck som minustecken i facit
        for o in [u] + u['spelDelar']:
            o['s'] = text(lambda x: re.sub(r'(?<=[ (])-(?=\d)', '−', x))(o['s'])
    if id_ in TATT:
        u = strangar(u, text(luft))
    # ”Motivera.” en gång per uppgift, och sökmetoderna en gång
    if id_.startswith('0.'):
        if u['t'].count(' ' + METOD) >= 3:
            u['t'] = (u['spelIntro'] + '<p>Vilken sökmetod passar bäst i varje fall: BFS, DFS, A* eller minimax? Motivera.</p>'
                      + u['t'][len(u['spelIntro']):].replace(' ' + METOD, ''))
        delar = re.findall(r'<p>[a-f]\) .*?</p>', u['t'])
        if len(delar) >= 3 and all(x.endswith(' Motivera.</p>') for x in delar):
            u['t'] = u['t'].replace(' Motivera.</p>', '</p>') + '<p>Motivera dina svar.</p>'
    assert u['spelIntro'] in u['t'], id_
    return u


def main():
    with open(BANK, encoding='utf-8', newline='') as fh:
        src = fh.read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    ny = [bearbeta(json.loads(json.dumps(u))) for u in bank]
    n = sum(a != b for a, b in zip(bank, ny))
    print(n, 'uppgifter ändrade')
    if '--skriv' in sys.argv and n:
        nl = '\r\n' if '\r\n' in src else '\n'
        with open(BANK, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src[:i] + json.dumps(ny, ensure_ascii=False, indent=2).replace('\n', nl) + src[j:])


if __name__ == '__main__':
    main()
