# Omgång 81: förutsättningar som "Flaket är horisontellt. Bortse från luftmotståndet." stod efter alla delfrågor.
# De flyttas till inledningen, eller till den delfråga de gäller. Några kort saknade en tydlig fråga.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

# Hela stycket efter listan flyttas sist i inledningens text.
FLYTTA = '''2.19 2.47 2.48 2.49 2.86 3.229 3.22 3.24 3.31 3.41 3.45 3.56 3.61 3.76 3.86 3.97 3.98 3.104 3.113 3.128 3.133 3.157 3.162
4.7 4.22 4.26 4.27 4.36 4.72 4.103 4.105 4.113 4.114 4.118 4.123 4.125 4.132 4.135 4.140 4.141 4.150 4.180 4.186 4.196 4.199 4.210
4.218 4.221 4.222 4.228 4.231 4.242 4.244 4.248 4.252 4.254 4.258 4.259 4.266 4.275 4.288 4.297 4.299 2.182'''.split()
# Stycket ställs mellan figuren och delfrågorna.
MELLAN = ['2.100', '2.106']
# (stycket efter listan, tillägg i inledningen, [(gammal text, ny text)])
EGNA = {
    '2.43': ('', [('släpps ned i röret. Var stannar den?', 'släpps ned i röret innan vätskorna har hunnit blandas. Var stannar den?')]),
    '3.58': ('Bortse från luftmotståndet.', [('innan den ligger stilla?', r'innan den ligger stilla? Du får använda summan \(r+r^2+r^3+\ldots=\dfrac{r}{1-r}\), som gäller för \(0\lt r\lt1\).')]),
    '3.63': ('Anta att retardationen är konstant och att reaktionstiden alltid är densamma.', []),
    '3.69': ('', [('under den fjärde sekunden?', 'under den fjärde sekunden, om accelerationen är densamma?')]),
    '3.110': ('Båtarna rör sig längs parallella raka banor i samma riktning.', []),
    '3.161': ('', [('Bortse från tiden det tar för ljudet att komma upp.', 'Bortse från luftmotståndet och från tiden det tar för ljudet att komma upp.')]),
    '3.234': (r'Rullbandets fart \(u\) mäts relativt golvet. Vändningen tar ingen tid.', []),
    '3.237': ('', [('för att ensam förklara tidskillnaden?', 'för att ensam förklara tidskillnaden? Anta att A:s sträcka är exakt 500,0 m och bortse från tidmätningens fel.')]),
    '3.238': ('Anta att luften är stilla. Personen når inte väggen under mätningen.', [(r'och ekotiden är \(t\).', r'och ekotiden är \(t\). Här är \(0\le u\lt c\).')]),
    '4.39': ('', [('Vågen är graderad i kilogram.', 'Vågen är graderad i kilogram och visar normalkraften dividerad med 9,82 N/kg.')]),
    '4.79': ('Vindkraften är horisontell och verkar i fotens breddriktning. Skylten kan inte glida.',
             [('för att skylten ska välta?', 'för att skylten ska börja tippa?'), ('Hur stor extra massa behövs i foten?', 'Hur stor extra massa behövs i foten, om den placeras med tyngdpunkten mitt över foten?')]),
    '4.128': ('', [('i två olika lägen.', 'i två olika lägen, ett i taget.')]),
    '4.148': ('Bortse från atmosfärens motstånd och andra himlakroppars gravitation.', []),
    '4.179': ('', [('efter att lådan har stannat?', 'efter att lådan har stannat? Anta att glidfriktionen är konstant och att friktionen vid vila kan balansera 10 N.')]),
    '4.191': ('', [('ett tillräckligt men inte nödvändigt villkor.', r'ett tillräckligt men inte nödvändigt villkor. Villkoren kan skrivas utan \(g\).')]),
    '4.229': ('', [('Rita hur vågens utslag ändras under de tre faserna.', r'Rita hur vågens utslag ändras under de tre faserna. Det räcker att visa när utslaget är större än, lika med eller mindre än \(mg\).')]),
    '4.239': ('', [('från den dragna änden.', r'från den dragna änden, där \(0\le x\le3{,}0\) m.')]),
    '4.293': ('Anta att repet är lätt och sträckt.', [('om det börjar glida?', 'om det börjar glida? Anta att repkraften är större än glidfriktionen på laget.')]),
    '4.295': ('', [('när personen går ut mot mitten?', 'när personen långsamt går ut mot mitten?')]),
    '4.300': (r'Lastbilen står stilla på horisontellt underlag. Vågarna visar kraften från marken delad med \(g\).',
              [('Hur påverkas de två axeltrycken?', 'Hur påverkas de två axeltrycken? Anta att båda axlarna fortfarande har kontakt med marken.')]),
}
# När villkoret står intill inledningen syns det att flera kort sade samma sak två gånger.
IHOP = {
    '3.22': [('Två cyklister är 900 m från varandra på en rak väg och cyklar mot varandra. Den ena håller 6,0 m/s och den andra 4,5 m/s. Båda startar samtidigt och håller de angivna farterna.',
              'Två cyklister är 900 m från varandra på en rak väg. De startar samtidigt och cyklar mot varandra. Den ena håller hela tiden 6,0 m/s och den andra 4,5 m/s.')],
    '3.76': [('Cyklisterna startar samtidigt från samma plats och cyklar längs samma raka väg.', 'De är på samma plats när mätningen startar och cyklar längs samma raka väg.')],
    '3.128': [('En sprinter springer 200 meter på 19,8 sekunder. Löparen startar från stillastående.', 'En sprinter startar från stillastående och springer 200 meter på 19,8 sekunder.')],
    '3.234': [(r'med farten \(u=0{,}80\) m/s.', r'med farten \(u=0{,}80\) m/s relativt golvet.'), (r' Rullbandets fart \(u\) mäts relativt golvet.', '')],
    '4.36': [('står på golvet i en hiss. Lådan är stilla relativt hissgolvet.', 'står hela tiden stilla på golvet i en hiss.')],
    '4.79': [('Vindens kraft på skylten angriper 1,2 m över marken. Vindkraften är horisontell och verkar i fotens breddriktning.',
              'Vindens kraft på skylten är horisontell, verkar i fotens breddriktning och angriper 1,2 m över marken.')],
    '4.105': [('börja röra sig, men', 'börja röra sig på ett horisontellt golv, men'), ('Soffan dras horisontellt över ett horisontellt golv.', 'Soffan dras horisontellt.')],
    '4.180': [('Friktionstalet är 0,35.', 'Friktionstalet är 0,35 vid gränsen till glidning.'), (' Friktionstalet gäller vid gränsen till glidning.', '')],
    '4.218': [('Någon drar horisontellt i hyllans överkant. Kraften är horisontell och verkar i djupets riktning.', 'Någon drar horisontellt i hyllans överkant, i djupets riktning.')],
    '4.242': [(' Stångens massa är jämnt fördelad och stången är horisontell.', '')],
    '4.248': [('golvet är 0,40.', 'golvet är 0,40 vid gränsen till glidning.'), ('Stegens massa är jämnt fördelad. Ingen person står på den. Friktionstalet 0,40 gäller vid gränsen till glidning.', 'Stegens massa är jämnt fördelad, och ingen står på den.')],
    '4.254': [('så att plankan balanserar. Plankans massa är jämnt fördelad och plankan balanserar horisontellt.', 'så att plankan balanserar horisontellt. Plankans massa är jämnt fördelad.')],
    '4.258': [('En låda dras över ett golv med konstant fart. Snöret lutar 30° uppåt. Lådan glider åt höger på ett horisontellt golv och behåller kontakten med det.',
               'En låda dras åt höger med konstant fart över ett horisontellt golv. Snöret lutar 30° uppåt. Lådan behåller kontakten med golvet.')],
    '4.259': [('En tavla hänger stilla i två', 'En tavla hänger stilla och symmetriskt i två'), (' Upphängningen är symmetrisk.', '')],
    '4.266': [('på en plan väg och bromsar in.', 'på en horisontell väg och bromsar in med motorn frikopplad.'), (' Vägen är horisontell och motorn är frikopplad.', '')],
    '4.288': [('på en gungbräda som är upplagd på mitten.', 'på en horisontell gungbräda som är upplagd på mitten.'), ('Brädans massa är jämnt fördelad och stödet sitter vid tyngdpunkten. Brädan är horisontell.', 'Brädans massa är jämnt fördelad.')],
    '4.299': [('Bryggan är jämntjock. Bryggans massa är jämnt fördelad och den hålls stilla i horisontellt läge.', 'Bryggan är jämntjock och hålls stilla i horisontellt läge.')],
}
EFTER = re.compile(r'(</ol>)\s*((?:<p>(?:(?!</p>)[\s\S])*</p>\s*)+)$')
START = re.compile(r'^((?:\s*<p>(?:(?!</p>)[\s\S])*</p>)+)')

ORD = {
    'fy1': {
        '2.15': [('<p>Anta att arken är lika tjocka och ligger tätt utan att pressas ihop. Jämför', '<p>Jämför')],
        '3.7': [('ett tåg som kör 90 km/h.', 'ett tåg som håller den konstanta farten 90 km/h.'), ('i förhållande till golvet.</p>', 'i förhållande till golvet. Ange riktningen för de beräknade hastigheterna.</p>'),
                ('</ol><p>Anta att tåget håller konstant fart. Ange riktningen för de beräknade hastigheterna.</p>', '</ol>')],
        '4.210': [('Ett plan lutas långsamt allt mer.', 'En låda ligger på ett plan som lutas långsamt allt mer.')],
        '4.815': [('Normalkraften på lådan verkar från', 'Vad är det som ger normalkraften på lådan?')],
        '6.289': [('Fyra elever beräknar slutvolymen på olika sätt.', 'Fyra elever beräknar slutvolymen på olika sätt. Vilken beräkning är rätt?')],
    },
    'ma1': {
        '3.15': [(r'\(4\cdot4^{-n-2}\) .', r'\(4\cdot4^{-n-2}\).')],
        '5.117': [('inte om en våg som visar fel', 'inte om ett mätinstrument som visar fel')],
        '3.159': [('Vilken procentuell förändring motsvarar faktorn:</p><p>a)', 'Vilken procentuell förändring motsvarar varje faktor?</p><p>a)')]
        + [(f'motsvarar faktorn:</p><div class="spel-en-del">{x}</div>', f'motsvarar faktorn {x}?</p>') for x in ['1,12', '0,93', '1,004']],
        **{f'0.{n}': [('<p>a) \\(', '<p>Beräkna.</p><p>a) \\(')] for n in range(1079, 1082)},
        **{f'0.{n}': [('<p>a) \\(', '<p>Vilka tal saknas?</p><p>a) \\(')] for n in range(1094, 1100)},
    },
    'matf1': {
        '1.07': [('I Venn-diagrammet ska följande områden markeras.', 'Markera områdena i Venn-diagrammet.')],
        '1.46': [('Det markerade området ska beskrivas med mängdsymboler.', 'Beskriv det markerade området med mängdsymboler.')],
    },
    'mato1': {
        '1.1445': [(r'Definiera \(f(-2)\) så att funktionen blir kontinuerlig.', r'Vilket värde ska \(f(-2)\) ha för att funktionen ska bli kontinuerlig?')],
    },
    'mato2': {
        '2.264': [(r'<p>Asymptoterna skrivs \(x=a\) och \(y=g(x)\).</p>', r'<p>Bestäm funktionens asymptoter. Skriv dem som \(x=a\) och \(y=g(x)\).</p>')],
    },
}


def flytta(q):
    t = q['t']
    m = EFTER.search(t)
    if not m:
        return
    i = q['id']
    if i in MELLAN:
        pos = t.index('<ol')
        q['t'] = t[:pos] + m[2].strip() + t[pos:m.end(1)]
        return
    stycke, byten = EGNA.get(i, (None, []))
    if stycke is None:
        stycke = re.sub(r'</p>\s*<p>', ' ', m[2].strip())[3:-4].strip()
    ny = t[:m.end(1)]
    if stycke:
        s = START.match(ny)
        assert s, i
        ny = ny[:s.end() - 4].rstrip() + ' ' + stycke + '</p>' + ny[s.end():]
    for a, b in byten:
        assert a in ny, (i, a)
        ny = ny.replace(a, b, 1)
    q['t'] = ny


def rek(o, byten):
    if isinstance(o, str):
        for a, b in byten:
            if not (a in b and b in o):
                o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [rek(x, byten) for x in o]
    if isinstance(o, dict):
        return {k: rek(v, byten) if k in ('t', 'fraga', 'spelIntro', 'spelDelar', 'alternativ', 'kommentar') else v for k, v in o.items()}
    return o


for kurs, byten in ORD.items():
    k = Kortbyte(kurs)
    for i in dict.fromkeys((FLYTTA + MELLAN + list(EGNA) + ['8.84'] if kurs == 'fy1' else []) + list(byten)):
        gammal = k.kopia(i)
        q = rek(k.kopia(i), byten.get(i, []))
        if kurs == 'fy1' and (i in FLYTTA or i in MELLAN or i in EGNA):
            flytta(q)
            for a, b in IHOP.get(i, []):
                if a in q['t'] and (not b or b not in q['t']):
                    q['t'] = q['t'].replace(a, b, 1)
                elif b and b not in q['t']:
                    print('  hittades inte:', i, a[:60])
        if kurs == 'fy1' and i == '2.15' and 'Anta att arken' not in q['t']:
            q['t'] = q['t'].replace('</p>', ' Anta att arken är lika tjocka och ligger tätt utan att pressas ihop.</p>', 1)
        if kurs == 'fy1' and i == '8.84':  # figuren visar kabeln och hör till inledningen
            q['t'] = re.sub(r'(<ol[\s\S]*?</ol>)(<div class="fig smal">[\s\S]*</div>)$', r'\2\1', q['t'])
        if q != gammal:
            k.byt(q)
        elif '--skriv' not in sys.argv and '--tyst' not in sys.argv:
            print('  orörd:', kurs, i)
    print(kurs, end=' ')
    k.spara('--skriv' in sys.argv)
