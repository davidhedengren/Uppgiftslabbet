r"""Ma2: brister som gamla testfel pekade på (2026-12-17).

Ma2-banken blandar kompakta och indenterade objekt, så Kortbyte kan inte skriva den. Varje ändring görs i stället som
ett exakt strängbyte inom kortets eget JSON-objekt. Varje byte måste träffa exakt så många gånger som anges, och
efteråt ska hela banken gå att läsa som JSON med lika många kort.

- 3.2043: kgInstruktion ”Svara i areaenheter.” sa inget om precision. Då kunde Kunskapsgymmet godta 14 för 13,5.
  Nu ”Svara exakt i areaenheter.”.
- 2.1696: samma svar (10 000) som 2.603 i logaritmbegreppet. Ökningen är nu 30 dB och svaret 1 000.
- 3.2075: facit saknade steglista. Det är omskrivet enligt FACITMALL.
- 4.528: ”Ange vilka värden du ska skriva in i GeoGebras sannolikhetskalkylator …” var en uppmaning att använda
  GeoGebra (beslutet 2026-11-06). Nu är det en fråga: ”Vilka värden ska du skriva in …?”, som testet godtar.
- 4.2209 (gjort direkt i filen efter skriptet): ”Du ska räkna ut … i GeoGebras sannolikhetskalkylator. Vilken knapp
  väljer du?” blev ”Elin för in fördelningen i GeoGebras sannolikhetskalkylator … Vilken knapp ska hon välja?”.
- 4.343–4.347: rubriken ”Läs av Medel och s” stod i alla fem korten. Nu säger rubriken vilka värden som läses av.
- 4.102 och 4.114: rubriken ”Jämför gruppernas läge och spridning” var gemensam. Nu säger den vad jämförelsen visar.

  python -X utf8 tools/ma2-gamla-testfel-2026-12-17.py [--skriv]
"""
import json
import os
import sys

FIL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uppgifterma2.js')


def j(text):
    """Texten som den står inne i en JSON-sträng."""
    return json.dumps(text, ensure_ascii=False)[1:-1]


def spann(src, uid):
    nyckel_kompakt = '"id":"' + uid + '"'
    nyckel_luft = '"id": "' + uid + '"'
    traff = [src.find(n) for n in (nyckel_kompakt, nyckel_luft) if src.count(n) == 1]
    assert len(traff) == 1, uid
    i = traff[0]
    start = src.rindex('{', 0, i)
    djup, k, istr = 0, start, False
    while True:
        ch = src[k]
        if istr:
            if ch == '\\':
                k += 2
                continue
            if ch == '"':
                istr = False
        elif ch == '"':
            istr = True
        elif ch == '{':
            djup += 1
        elif ch == '}':
            djup -= 1
            if djup == 0:
                return start, k + 1
        k += 1


S2075 = ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
         '<li><p class="facit-rubrik">Ställ upp en ekvation med den större vinkeln \\(v\\)</p>'
         '<p>Den mindre vinkeln är \\(v-24^\\circ\\), och tillsammans är de \\(90^\\circ\\).</p>'
         '<div class="facit-matte">\\[v+(v-24^\\circ)=90^\\circ\\]</div></li>'
         '<li><p class="facit-rubrik">Lös ekvationen \\(2v-24^\\circ=90^\\circ\\)</p>'
         '<div class="facit-matte">\\[2v=114^\\circ\\quad\\Rightarrow\\quad v=57^\\circ\\]</div></li>'
         '<li><p class="facit-rubrik">Kontroll: summan \\(90^\\circ\\) och skillnaden \\(24^\\circ\\)</p>'
         '<p>Den mindre vinkeln är \\(33^\\circ\\). \\(57^\\circ+33^\\circ=90^\\circ\\) och \\(57^\\circ-33^\\circ=24^\\circ\\).</p></li>'
         '</ol><p class="facit-svar"><strong>Svar:</strong> Den större vinkeln är \\(57^\\circ\\).</p></div>')

# kort -> lista av (gammal text, ny text, antal träffar i kortet). Texterna anges som de står i kortet (avkodade).
BYTEN = {
    '3.2043': [('Svara i areaenheter.', 'Svara exakt i areaenheter.', 1)],
    '2.1696': [('Ljudnivån ökar med 40 dB.', 'Ljudnivån ökar med 30 dB.', 1),
               ('\\[10\\cdot\\lg\\frac{I_2}{I_1}=40\\]', '\\[10\\cdot\\lg\\frac{I_2}{I_1}=30\\]', 1),
               ('\\[\\lg\\frac{I_2}{I_1}=4\\]', '\\[\\lg\\frac{I_2}{I_1}=3\\]', 1),
               ('\\[\\frac{I_2}{I_1}=10^4=10\\,000\\]', '\\[\\frac{I_2}{I_1}=10^3=1\\,000\\]', 1),
               ('har blivit 10 000 gånger större', 'har blivit 1 000 gånger större', 1),
               ('Hur många sådana steg är 40 dB?', 'Hur många sådana steg är 30 dB?', 1)],
    '4.528': [('Ange vilka värden du ska skriva in i GeoGebras sannolikhetskalkylator för att beskriva fördelningen.',
               'Vilka värden ska du skriva in i GeoGebras sannolikhetskalkylator för att beskriva fördelningen?', 1)],
    '4.343': [('Läs av Medel och s', 'Läs av medelvärdet och s för skruvlängderna', 2)],
    '4.344': [('Läs av Medel och s', 'Läs av medelvärdet och s för paketens vikter', 2)],
    '4.345': [('Läs av Medel och s', 'Läs av medelvärdet och s för betygen', 2)],
    '4.347': [('Läs av Medel och s', 'Läs av medelvärdet och s för beloppen', 2)],
    '4.102': [('Jämför gruppernas läge och spridning', 'Samma medelvärde och samma spridning i båda klasserna', 1)],
    '4.114': [('Jämför gruppernas läge och spridning', 'Olika medelvärden gör det sammanslagna materialet mer utspritt', 1)],
}


def main(skriv):
    src = open(FIL, encoding='utf8', newline='').read()
    fore = json.loads(src[src.index('['):src.rindex(']') + 1])
    for uid, par in BYTEN.items():
        a, b = spann(src, uid)
        obj = src[a:b]
        for gam, ny, n in par:
            assert obj.count(j(gam)) == n, (uid, gam, obj.count(j(gam)))
            obj = obj.replace(j(gam), j(ny))
        src = src[:a] + obj + src[b:]
    # 2.1696: svaret
    a, b = spann(src, '2.1696')
    obj = src[a:b]
    for gam, ny in (('"rättSvar":10000', '"rättSvar":1000'), ('"rättSvar": 10000', '"rättSvar": 1000')):
        if gam in obj:
            assert obj.count(gam) == 1
            obj = obj.replace(gam, ny)
    assert '1000' in obj
    src = src[:a] + obj + src[b:]
    # 4.346: rubriken står två gånger i helfacit (A, B) och en gång i delkort a (A) och b (B), i den ordningen.
    a, b = spann(src, '4.346')
    obj = src[a:b]
    gam = j('Läs av Medel och s')
    assert obj.count(gam) == 4
    for ny in ('för maskin A', 'för maskin B', 'för maskin A', 'för maskin B'):
        obj = obj.replace(gam, j('Läs av medelvärdet och s ' + ny), 1)
    src = src[:a] + obj + src[b:]
    # 3.2075: nytt facit
    a, b = spann(src, '3.2075')
    obj = src[a:b]
    gammalt = json.loads(obj)['s']
    assert obj.count(j(gammalt)) == 1
    obj = obj.replace(j(gammalt), j(S2075))
    src = src[:a] + obj + src[b:]

    efter = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert len(efter) == len(fore)
    andrade = [x['id'] for x, y in zip(fore, efter) if x != y]
    assert efter[[x['id'] for x in efter].index('2.1696')]['rättSvar'] == 1000
    print(len(andrade), 'kort ändrade:', ' '.join(andrade))
    if skriv:
        open(FIL, 'w', encoding='utf8', newline='').write(src)


main('--skriv' in sys.argv)
