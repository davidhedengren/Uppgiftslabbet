# Fy1 newton2: genomläsning 2026-12-07 av de 44 kort som tillkommit efter 2026-11-18.
# Klossserien 4.979–4.1004 var skriven som en mall: ”ligger på ett horisontellt golv … dras åt höger med en horisontell
# kraft på 10 N”, och nästan varje kort slutade med ”Bortse från snörets och trissans massa och från friktion i trissan”.
# Förbehållen om snöre och trissa stryks (Fy1-eleverna räknar ändå inte med dem, svaret ändras inte), friktionen nämns
# bara där den spelar roll, och snörenas namn hänvisar till figuren, som redan har S₁ och S₂. ”Systemet” blir hinken och
# motvikten. Delkort med eget mellanresultat får den nya inledningen framför sin oförändrade fortsättning.
# Korten 4.1080–4.1094 och 4.1326–4.1328 lät redan som lärarens egna och ändras inte.
import json
import re


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


FIG = '[F1]'
S12 = 'Snörena kallas \\(S_1\\) och \\(S_2\\) som i figuren.'

INTRO = {
    '4.980': p('Två klossar med massorna 1,0 kg och 2,0 kg är sammanbundna med ett snöre. Klossen på 2,0 kg dras åt höger '
               'längs ett golv med kraften 10 N. Bortse från friktion.') + FIG,
    '4.981': p('Tre klossar med massorna 1,0 kg, 2,0 kg och 3,0 kg ligger i en rad på ett golv och är sammanbundna med snören. '
               'Klossen på 3,0 kg dras åt höger med kraften 10 N. Bortse från friktion. ' + S12) + FIG,
    '4.983': p('Två klossar med massorna 1,0 kg och 2,0 kg är sammanbundna med ett snöre. Klossen på 2,0 kg dras åt höger '
               'längs ett golv med kraften 10 N. Friktionskraften är 1,0 N på den lätta klossen och 2,0 N på den tunga.') + FIG,
    '4.984': p('Två klossar med massorna 1,0 kg och 2,0 kg hänger i var sin ände av ett snöre som går över en trissa. '
               'Klossarna släpps från stillastående.') + FIG,
    '4.985': p('Ett snöre går över en trissa. I den vänstra änden hänger en kloss med massan 1,0 kg. I den högra änden hänger '
               'en kloss med massan 2,0 kg, och under den hänger ytterligare en kloss med massan 4,0 kg. Klossarna släpps från '
               'stillastående. ' + S12) + FIG,
    '4.986': p('En kloss med massan 2,0 kg ligger på ett bord. Ett snöre går från klossen över en trissa vid bordskanten till '
               'en hängande kloss med massan 1,0 kg. Bortse från friktion.') + FIG,
    '4.987': p('En kloss med massan 2,0 kg ligger på ett bord. Ett snöre går från klossen över en trissa vid bordskanten till '
               'en hängande kloss med massan 1,0 kg, och under den hänger ytterligare en kloss med massan 3,0 kg. '
               'Bortse från friktion. ' + S12) + FIG,
    '4.988': p('Två klossar med massorna 3,0 kg och 2,0 kg ligger på ett bord och är sammanbundna med ett snöre. Från klossen '
               'på 2,0 kg går ett snöre över en trissa vid bordskanten till en hängande kloss med massan 1,0 kg. '
               'Bortse från friktion. ' + S12) + FIG,
    '4.989': p('En kloss med massan 1,0 kg ligger på ett bord. Ett snöre går från klossen över en trissa vid bordskanten till '
               'en hängande kloss med massan 2,0 kg. Friktionskraften på klossen på bordet är 1,0 N.') + FIG,
    '4.990': p('En kloss med massan 1,0 kg ligger på ett bord. Ett snöre går från klossen över en trissa vid bordskanten till '
               'en hängande kloss med massan 3,0 kg, och under den hänger ytterligare en kloss med massan 2,0 kg. '
               'Friktionskraften på klossen på bordet är 1,0 N. ' + S12) + FIG,
    '4.991': p('Ett snöre går över ett bord, med en trissa vid varje bordskant. I den vänstra änden hänger en kloss med massan '
               '3,0 kg och i den högra en kloss med massan 1,0 kg. Klossarna släpps från stillastående. Bortse från friktion.') + FIG,
    '4.992': p('En kloss med massan 2,0 kg ligger på ett bord. Från klossen går ett snöre över en trissa vid vänstra '
               'bordskanten till en hängande kloss med massan 1,0 kg och ett annat snöre över en trissa vid högra kanten till '
               'en hängande kloss med massan 3,0 kg. Bortse från friktion. ' + S12) + FIG,
    '4.993': p('En kloss med massan 4,0 kg ligger på ett bord. Från klossen går ett snöre över en trissa vid vänstra '
               'bordskanten till en hängande kloss med massan 2,0 kg och ett annat snöre över en trissa vid högra kanten till '
               'en hängande kloss med massan 3,0 kg. Friktionskraften på klossen på bordet är 4,0 N. ' + S12) + FIG,
    '4.998': p('På en byggarbetsplats hänger en hink med murbruk och en motvikt i var sin ände av ett rep som går över en '
               'trissa. Hinken väger 18 kg och motvikten 22 kg. Hinken och motvikten släpps från stillastående.') + FIG,
    '4.999': p('En låda med massan 4,0 kg ligger på ett bord. Ett snöre går från lådan över en trissa vid bordskanten till en '
               'hängande vikt med massan 2,0 kg. Friktionstalet mellan lådan och bordet är 0,30.') + FIG,
    '4.1001': p('Två klossar med massorna \\(m\\) och \\(3m\\) hänger i var sin ände av ett snöre över en trissa och släpps '
                'från stillastående.') + FIG,
    '4.1003': p('En kloss med massan 2,0 kg ligger på ett bord. Ett snöre går från klossen över en trissa vid bordskanten till '
                'en hängande vikt med massan 1,5 kg. Friktionskraften på klossen är 3,0 N. Vikten hänger 0,60 m över golvet '
                'och släpps från stillastående.') + FIG,
}

T = {
    '4.979': p('En kloss med massan 1,0 kg dras åt höger längs ett golv med kraften 10 N. Bortse från friktion.') + FIG
             + p('Hur stor acceleration får klossen?'),
    '4.982': p('En kloss med massan 1,0 kg dras åt höger längs ett golv med kraften 10 N. Friktionskraften på klossen är 1,0 N.')
             + FIG + p('Hur stor acceleration får klossen?'),
    '4.997': p('I en laboration rullar en vagn med massan 0,80 kg på en bänk. Ett snöre går från vagnen över en trissa vid '
               'bänkens kant till en vikt med massan 0,20 kg. Bortse från friktion.') + FIG + p('Hur stor acceleration får vagnen?'),
    '4.1000': p('En vagn med massan 1,5 kg rullar på en bana. Ett snöre går från vagnen över en trissa vid banans slut till en '
                'hängande vikt. Vagnen accelererar med 2,4 m/s². Bortse från friktion.') + FIG
              + p('Hur stor massa har den hängande vikten?'),
    '4.1002': p('En låda med massan 3,0 kg ligger på ett bord. Från lådan går ett snöre över en trissa vid vänstra bordskanten '
                'till en hängande vikt med massan 2,0 kg och ett annat snöre över en trissa vid högra kanten till en hängande '
                'vikt med massan \\(M\\). Friktionskraften på lådan är 5,0 N.') + FIG
              + p('Hur stor ska massan \\(M\\) vara för att lådan ska accelerera åt höger med 1,5 m/s²?'),
    '4.1004': p('Tre klossar ligger i en rad på ett golv och är sammanbundna med snören. Den främsta klossen dras åt höger med '
                'kraften \\(F\\). Den bakersta klossen väger 1,0 kg, den främsta 2,0 kg och den mellersta har okänd massa. '
                'Snörkraften \\(S_1\\) är 4,0 N och snörkraften \\(S_2\\) är 10 N. Bortse från friktion.') + FIG
              + p('Hur stor är kraften \\(F\\)?'),
}


def _bank():
    s = open('uppgifter.js', encoding='utf-8').read()
    return {u['id']: u for u in json.loads(s[s.index('['):s.rindex(']') + 1])}


def _fig_ut(h):
    return re.sub(r'<span class="fig[^"]*">.*?</span>', FIG, h, flags=re.S)


R = {k: {'t': v} for k, v in T.items()}
_B = _bank()
for _id, _intro in INTRO.items():
    _u = _B[_id]
    _gammal = _u['spelIntro']
    post = {'intro': _intro, 'd': {}}
    for _i, _d in enumerate(_u['spelDelar']):
        _et = _d.get('etikett') or chr(97 + _i)
        _t = _d.get('t')
        if _t and _t.startswith(_gammal) and _t != _gammal + '<p>' + _d['fraga'] + '</p>':
            post['d'][_et] = {'t': _intro + _t[len(_gammal):]}
    if not post['d']:
        del post['d']
    R[_id] = post
assert all(_fig_ut(_B[i]['spelIntro']).count(FIG) == 1 for i in INTRO)
