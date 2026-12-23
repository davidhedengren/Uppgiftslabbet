# Omgång 61: i textuppgifter säger facit vad den obekanta står för innan den används i en ekvation.
# Meningen står i det steg där bokstaven kommer första gången.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

L = lambda v, vad: f'Låt \\({v}\\) vara {vad}.'
BAS = L('x', 'priset basåret i kronor')
FAKTOR = 'Låt \\(x\\) vara förändringsfaktorn per %s.'
# (kurs, kort): [(variabel som söks, mening)]
DEF = {
    'ma1': {
        '0.566': [('x', 'Låt \\(x\\) och \\(y\\) vara bottenmåtten i centimeter.')],
        '0.911': [('x', L('x', 'det sökta talet'))], '0.1003': [('x', L('x', 'det sökta talet'))],
        '0.1005': [('n', L('n', 'heltalet'))],
        '1.1372': [('x', L('x', 'körsträckan i kilometer'))],
        '1.1557': [('x', L('x', 'antalet GB per månad'))], '1.1560': [('x', L('x', 'antalet besök per år'))],
        '1.1890': [('x', L('x', 'priset från början i kronor'))],
        '3.26': [('x', BAS)], '3.110': [('x', BAS)], '3.232': [('x', BAS)], '3.638': [('x', BAS)],
        '3.229': [('x', L('x', 'antalet laxar år 2015'))],
        '3.39': [('K', L('K', 'startkapitalet i kronor'))], '3.41': [('K', L('K', 'lånet i kronor'))],
        '3.417': [('s', L('s', 'kvadratens sida i centimeter'))], '3.418': [('s', L('s', 'kubens sida i centimeter'))],
        '3.416': [('k', 'Låt \\(s\\) vara sidan i kub A. Då är sidan i kub B \\(k\\cdot s\\).')],
        '3.622': [('x', FAKTOR % 'år')], '3.626': [('x', FAKTOR % 'timme')],
        '3.679': [('x', L('x', 'det insatta beloppet i kronor'))],
        '4.12': [('d', L('d', 'den raka vägens längd i meter'))],
        '4.31': [('h', 'Låt \\(h\\) vara mastens höjd och \\(w\\) kanalens bredd i meter.')],
        '4.40': [('h', 'Låt \\(x\\) vara avståndet i meter från den närmaste punkten till tornet.')],
        '4.62': [('L', 'Här är \\(L\\) linans längd och \\(v\\) dess vinkel mot vattenytan.')],
        '4.63': [('x', L('x', 'det sökta avståndet i meter'))],
        '4.65': [('d', L('d', 'skåpets diagonal i centimeter'))],
        '4.68': [('h', 'Låt \\(h\\) vara bergets höjd och \\(x\\) avståndet i meter från den närmaste punkten till bergets fot.')],
        '4.70': [('h', L('h_1', 'höjden från instrumentet till toppen i meter'))],
        '4.79': [('h', L('h', 'drakens höjd över marken i meter'))],
        '4.80': [('d', L('d', 'öppningens diagonal i centimeter'))],
        '4.120': [('d', L('d', 'diagonalens längd i meter'))],
        '4.165': [('d', L('d', 'diagonalens längd i centimeter'))],
        '4.167': [('h', 'Låt \\(h\\) vara tornets höjd och \\(x\\) avståndet i meter från den närmaste punkten till tornet.')],
        '4.168': [('L', L('L', 'borrhålets längd i meter')), ('x', L('x', 'förskjutningen i sidled i meter'))],
        '4.206': [('L', L('L', 'stegens längd i meter'))],
        '4.209': [('x', L('x', 'den sökta katetens längd i centimeter'))],
        '4.233': [('h', L('h', 'tornets höjd i meter'))],
        '4.408': [('d', L('d', 'sträckan snett över gården i meter'))],
        '4.409': [('L', L('L', 'vajerns längd i meter'))],
        '4.445': [('h', L('h', 'granens höjd i meter'))],
        '4.448': [('h', L('h', 'höjdskillnaden i meter'))],
        '4.450': [('x', L('x', 'det sökta avståndet i meter'))],
        '4.573': [('h', 'Låt \\(d\\) vara avståndet i meter från \\(B\\) till fyren.')],
        '4.579': [('x', L('x', 'fotens avstånd från väggen i meter'))],
        '4.600': [('d', L('d', 'diagonalens längd i centimeter'))],
        '4.756': [('x', L('x', 'rampens längd i meter'))],
        '5.243': [('x', L('x', 'antalet sura godisbitar'))],
        '5.671': [('n', L('n', 'antalet elever i urvalet'))],
        '5.672': [('x', L('x', 'resultatet i nästa mätning i procent'))],
        '6.52': [('x', L('x', 'antalet GB per månad'))],
        '7.215': [('K', L('K', 'maxkapaciteten i kilogram'))], '7.220': [('K', L('K', 'maxkapaciteten i kilogram'))],
        '7.777': [('x', L('x', 'maxkapaciteten i kilogram'))],
        '7.525': [('L', L('L', 'lastens massa i kilogram'))],
        '7.227': [('x', L('x', 'behovet utan spill i meter'))], '7.228': [('x', L('x', 'behovet utan spill i meter'))],
        '7.461': [('x', L('x', 'köttets vikt med ben i kilogram'))],
        '7.464': [('x', L('x', 'den köpta ytan i kvadratmeter'))], '7.763': [('x', L('x', 'den köpta ytan i kvadratmeter'))],
        '7.527': [('x', L('x', 'vikten oskalad potatis i kilogram'))],
        '7.540': [('x', L('x', 'vikten oskalade räkor i kilogram'))],
        '7.743': [('x', L('x', 'resans längd i kilometer'))],
        '7.757': [('x', L('x', 'den hela fiskens vikt i kilogram'))],
        '8.14': [('t', L('t', 'antalet hela timmar'))],
    },
    'matf1': {
        '1.492': [('x', L('x', 'antalet elever som gjort båda'))],
        '3.293': [('x', L('x', 'kubens sida i meter'))],
        '3.306': [('s', 'Låt \\(x\\) och \\(y\\) vara kateterna och \\(s\\) hypotenusan i centimeter.')],
        '3.309': [('x', 'Låt \\(x\\) vara fotens avstånd från väggen och \\(y\\) den övre ändens höjd i meter.')],
    },
    'mato1': {
        '1.938': [('x', L('x', 'antalet personer i gruppen från början'))],
        '2.258': [('t', L('t', 'antalet timmar efter klockan 08.00'))],
        '3.80': [('x', L('x', 'sidan längs floden i meter'))],
        '3.145': [('x', 'Låt \\(x\\) vara kortsidan och \\(y\\) sidan längs floden i meter.')],
        '3.189': [('x', 'Låt \\(x\\) och \\(y\\) vara rektangelns sidor.')],
        '3.347': [('y', 'Låt \\(y\\) vara sidan längs stranden och \\(x\\) de andra två sidorna i meter.')],
        '3.525': [('x', 'Låt \\(x\\) vara den ena sidan i centimeter. Den andra är då \\(\\frac{6000}{x}\\).')],
        '3.575': [('x', 'Låt \\(x\\) vara bottenkanten och \\(h\\) höjden i centimeter.')],
        '3.909': [('y', 'Låt \\(x\\) vara de tre parallella sidorna och \\(y\\) långsidan i meter.')],
        '3.104': [('h', L('h', 'burkens höjd i centimeter'))],
        '3.1046': [('t', L('t', 'tiden i minuter'))],
        '3.1521': [('y', L('y', 'långsidan i meter'))],
        '4.18': [('h', L('h', 'höjden i meter'))], '4.43': [('h', L('h', 'tornets höjd i meter'))],
        '4.23': [('d', L('d', 'avståndet från starten i kilometer'))], '4.249': [('d', L('d', 'avståndet från starten i kilometer'))],
        '4.116': [('d', L('d', 'avståndet mellan bilarna i kilometer'))], '4.314': [('d', L('d', 'avståndet mellan bilarna i kilometer'))],
        '4.275': [('d', L('d', 'avståndet mellan båtarna i kilometer'))], '4.554': [('d', L('d', 'avståndet mellan båtarna i kilometer'))],
        '4.598': [('x', L('x', 'det sökta avståndet i kilometer'))],
        '4.736': [('x', L('x', 'längden av sidan längs bommen i meter'))],
        '4.745': [('x', L('x', 'avståndet från \\(A\\) till branden i kilometer'))],
        '4.750': [('x', L('x', 'den längre bjälkens längd i meter'))],
        '4.961': [('x', L('x', 'avståndet till flaggstången i meter'))],
        '4.968': [('x', L('x', 'det sökta avståndet i meter'))],
    },
    'mato2': {
        '2.237': [('r', 'Låt \\(h\\) vara högens höjd och \\(r\\) dess radie i meter.')],
        '2.561': [('r', 'Låt \\(r\\) vara radien i centimeter och \\(v\\) medelpunktsvinkeln i radianer.')],
        '3.526': [('h', 'Låt \\(h\\) vara raketens höjd och \\(\\theta\\) elevationsvinkeln.')],
        '3.527': [('x', 'Låt \\(x\\) vara avståndet längs stranden och \\(\\theta\\) strålens vinkel.')],
    },
}
STEG = re.compile(r'(<li><p class="facit-rubrik">)(.*?)(</p>)(.*?)(?=<li><p class="facit-rubrik">|</ol>)', re.S)
FORMEL = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)


def har(s, v):
    for m in FORMEL.finditer(s):
        f = re.sub(r'\\(?:text|mathrm)\{[^{}]*\}|\\[a-zA-Z]+', ' ', m[1] or m[2])
        if re.search(r'(?<![A-Za-z])' + v + r'(?![A-Za-z])', f):
            return True
    return False


def lagg(s, v, mening):
    if mening in s:
        return s
    for m in STEG.finditer(s):
        if har(m[2] + m[4], v):
            rest = m[4]
            p = re.match(r'<p>(.*?)</p>', rest, re.S)
            if p and not har(p[1], v) and '\\[' not in p[1]:
                ny = '<p>' + p[1] + ' ' + mening + '</p>' + rest[p.end():]
            else:
                ny = '<p>' + mening + '</p>' + rest
            return s[:m.start()] + m[1] + m[2] + m[3] + ny + s[m.end():]
    return s


def main(skriv, visa):
    for kurs, kort in DEF.items():
        k = Kortbyte(kurs)
        for uid, lista in kort.items():
            q = k.kopia(uid)
            fore = q['s']
            for v, mening in lista:
                q['s'] = lagg(q['s'], v, mening)
                if mening not in q['s']:
                    print('SAKNAS', kurs, uid, v)
                for d in q.get('spelDelar') or []:
                    if isinstance(d.get('s'), str):
                        d['s'] = lagg(d['s'], v, mening)
            if q['s'] != fore:
                k.byt(q)
                if visa:
                    t = re.sub(r'<svg.*?</svg>', '[F]', q['s'], flags=re.S).replace('<p class="facit-rubrik">', ' • ')
                    t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t))
                    i = t.index(re.sub(r'<[^>]+>', ' ', lista[0][1]))
                    print(kurs, uid, t[max(0, i - 90):i + 170])
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--visa' in sys.argv)
