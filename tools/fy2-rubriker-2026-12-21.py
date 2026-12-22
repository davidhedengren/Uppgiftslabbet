r"""Fy2: rubriker med formler i facit som bara hade löptext (kvalitetslyftet fas 5, 2026-12-22).

Texten står i tools/fy2-rubriker-<område>-2026-12-21.txt, med samma format som tools/fy1-rubriker-2026-12-21.py.
TEXT byter i frågan och alla delkort, FIGUR i facits gamla figurer och VARDEN i övriga fält.

  python -X utf8 tools/fy2-rubriker-2026-12-21.py [område …] [--skriv] [--visa id …]
"""
import importlib.util
import os
import re
import sys
from math import asin, atan, cos, floor, log10, pi, sin, sqrt, tan
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ma3rubriker', os.path.join(HÄR, 'ma3-rubriker-2026-12-21.py'))
ma3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma3)
ma3.KURS, ma3.NYCKEL = 'fy2', 'fy2'

FN = 'F<tspan baseline-shift="sub" font-size="75%">N</tspan>'
# id: [(gammalt, nytt)] i frågan, även i figuren. Nytt får inte innehålla gammalt.
TEXT = {
    # 8,0·10²⁰ kg gav densiteten 11 g/cm³. Vesta har radien 260 km och massan 2,6·10²⁰ kg.
    '1.13': [('140 km över ytan på en asteroid. Asteroidens radie är 260 km', '140 km över ytan på asteroiden Vesta. Asteroidens radie är 260 km'), (r'8{,}0\cdot10^{20}', r'2{,}6\cdot10^{20}')],
    '1.33': [('>N</text>', f'>{FN}</text>')],
    # Samma vinkel som i 1.84
    '1.83': [('farten 18 m/s i en kurva med radien 45 m', 'farten 15 m/s i en kurva med radien 50 m')],
    '1.103': [('Beräkna spännkraften i snöret där.', 'Beräkna snörkraften där.')],
    '1.104': [('Beräkna spännkraften när', 'Beräkna snörkraften när')],
    '1.107': [('som går av vid spännkraften 5,0 N', 'som går av när snörkraften är 5,0 N'),
              ('Bestäm det största varvtalet om banan är horisontell. Bortse då från tyngdkraften.', 'Bestäm den högsta frekvensen om banan är vågrät. Bortse då från tyngdkraften.'),
              ('Bestäm det största varvtalet om banan är vertikal.', 'Bestäm den högsta frekvensen om banan är lodrät.')],
    '2.80': [('ges av v≈331+0,60·T, där T är', r'ges av \(v=331+0{,}60T\), där \(T\) är')],
    '2.149': [('När personen går 0,80 m åt sidan når hon den första maximilinjen.', 'När personen har gått 0,80 m åt sidan hörs det första maximumet.')],
    '2.625': [('Det första ljudmaximumet hör hon i P', 'Det första ljudmaximumet hörs i P')],
    # Samma fjädrar som i 2.174 a
    '2.184': [('fjäderkonstanterna 150 N/m och 250 N/m', 'fjäderkonstanterna 240 N/m och 360 N/m')],
    '2.505': [('Bestäm spännkraften i snöret i lägsta punkten.', 'Bestäm snörkraften i lägsta punkten.')],
    # 2.507–2.524 hade exakt samma tal som 2.303–2.318
    '2.507': [('massan 50 g', 'massan 80 g'), (r'y=0{,}020\sin(10t)', r'y=0{,}035\sin(12t)'), (r't=0{,}40\) s', r't=0{,}30\) s')],
    '2.508': [('massan 1,15 kg', 'massan 0,250 kg'), (r'y=0{,}650\sin(8{,}40t)', r'y=0{,}120\sin(9{,}50t)'), ('elongationen är 0,360 m', 'elongationen är 0,0700 m')],
    '2.509': [('massan 0,50 kg', 'massan 0,20 kg'), (r'v=0{,}036\cos(4{,}71t)', r'v=0{,}45\cos(6{,}0t)')],
    '2.510': [(r'y=0{,}074\sin(4{,}16t-2{,}42)', r'y=0{,}052\sin(3{,}20t-1{,}90)'), ('Vilken hastighet har vikten då?', 'Vilken hastighet har vikten när mätningen startar?')],
    '2.306': [('Vilken hastighet har vikten då?', 'Vilken hastighet har vikten när mätningen startar?')],
    '2.511': [('10 cm och 60 cm', '12 cm och 48 cm'), ('10 hela svängningar på 33 s', '15 hela svängningar på 24 s')],
    '2.513': [('svänger med frekvensen 1,2 Hz och amplituden 30 cm', 'svänger i sidled med frekvensen 0,20 Hz och amplituden 15 cm')],
    '2.519': [('perioden 0,900 s och amplituden 0,320 m', 'perioden 1,20 s och amplituden 0,240 m'), (r'y=0{,}160\)', r'y=0{,}120\)'), (r'y=0{,}320\)', r'y=0{,}240\)')],
    '2.521': [('massan 240 g svänger med amplituden 4,5 cm och frekvensen 2,5 Hz', 'massan 350 g svänger med amplituden 6,0 cm och frekvensen 1,8 Hz')],
    '2.522': [('massan 2,7 kg', 'massan 1,8 kg'), ('fjäderkonstanten 310 N/m', 'fjäderkonstanten 250 N/m'), ('När det är 0,020 m', 'När det är 0,030 m'), ('farten 0,55 m/s', 'farten 0,64 m/s')],
    '2.523': [('massan 885 g', 'massan 640 g'), ('fjäderkonstanten 184 N/m', 'fjäderkonstanten 125 N/m'), ('farten 2,26 m/s', 'farten 1,45 m/s')],
    # 3.443 och 3.538 hade samma tal som 3.508 respektive samma kvot som 3.511.
    '3.135': [('toppvärdet 325 V', 'toppvärdet 48 V')],
    '3.140': [('induktansen 0,2 H', 'induktansen 0,35 H')],
    '3.303': [('C=50', 'C=80')],
    '3.406': [(r'<p>Koppars resistivitet är \(1{,}7\cdot10^{-8}\) Ωm.</p>', '')],
    '3.535': [('kablarnas sammanlagda resistans', 'kablarnas totala resistans')],
    '3.34': [('25 cm', '32 cm'), ('500 varv', '400 varv')],
    '3.301': [('0,40 m lång, har 800 varv och leder strömmen 1,5 A', '0,30 m lång, har 600 varv och leder strömmen 2,5 A')],
    '3.304': [('800 varv', '500 varv')],
    '3.387': [('Strömmen är 2,8 A.</p>', 'Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT.</p>'),
              ('Med spiken i spolen mäter hon 28 mT. Hur stor', 'Hur stor'), ('Spiken har den relativa permeabiliteten 8,0.<p>', '<p>')],
    **{i: [(' Motivera ditt svar.', '')] for i in ('3.209', '3.210', '3.213', '3.214')},
    '4.61': [('100 MHz', '150 MHz')],
    '4.334': [(r'1{,}00\cdot10^{8}', r'4{,}00\cdot10^{7}')],
    # Ordningen heter n i formelsamlingen och i de andra korten.
    '4.23': [('600 linjer per mm', '500 linjer per mm'), ('>m = 0<', '>n = 0<'), ('>m<', '>n<')],
    '4.320': [(r'ordningen \(m\)', r'ordningen \(n\)'), ('>m = 0<', '>n = 0<'), ('>m<', '>n<')],
    # Brytningsindex för vatten och is står i kgInstruktion, inte i frågan.
    **{i: [('<p>Vatten har brytningsindex 1,33.</p>', '')] for i in ('4.368', '4.389')},
    '4.369': [('i vatten (brytningsindex 1,33)', 'i vatten'), ('på 3,34 ns', 'på 3,33 ns')],
    '4.394': [('is (brytningsindex 1,309)', 'is'), ('på vattnet (1,333)', 'på vattnet')],
    '4.410': [('vatten (brytningsindex 1,33)', 'vatten'), ('matolja (1,47)', 'matolja med brytningsindex 1,47')],
    '4.441': [('i vatten (brytningsindex 1,33)', 'i vatten')],
    '4.344': [('brytningsindex 1,5.', 'brytningsindex 1,7.'), ('= 1,5<', '= 1,7<')],
    '4.347': [('brytningsindex 1,50', 'brytningsindex 1,70')],
    # Rött och blått var omkastade: blått ljus bryts mest i både diamant och glas.
    '4.415': [('rött ljus 2,444 i diamant och 1,531 i glas, och för blått ljus 2,410 i diamant och 1,520 i glas',
               'rött ljus 2,410 i diamant och 1,520 i glas, och för blått ljus 2,444 i diamant och 1,531 i glas')],
    '4.339': [('500 nm', '470 nm')],
    '4.340': [(r'3{,}10\,', r'1{,}80\,')],
    '4.75': [('3,1 eV', '2,6 eV')],
    '4.360': [('Utträdesarbetet är 1,89 eV', 'Utträdesarbetet är 1,895 eV')],
    '4.488': [('helt. Hur många fotoner krävs med</p>', 'helt.</p>'), ('<li>infrarött', '<li>Hur många fotoner krävs med infrarött'),
              ('<li>blått', '<li>Hur många fotoner krävs med blått')],
    '4.325': [('n=4', 'n=5')],
    'GY25-FY2-FOTO-04': [('150', '54')],
    '5.327': [('1,0 %', '0,81 %'), ('1,0 solradier', '1,2 solradier')],
    '5.316': [('50 Mpc', '90 Mpc')],
    '5.335': [('8400', '9100')],
    '5.16': [(' Svara i meter.', ''), (' Svara i kilometer.', '')],
    '5.25': [('Hur långt bort ligger stjärnan? Svara i parsec.', 'Hur långt bort ligger stjärnan i parsec?')],
    '5.20': [('Hur långt bort ligger stjärnan? Svara i parsec.', 'Hur långt bort ligger stjärnan i parsec?'),
             ('Hur långt bort ligger stjärnan? Svara i meter.', 'Hur långt bort ligger stjärnan i meter?')],
    '5.53': [('log<em>', 'lg <em>')],
    # Samma tal som i 5.17: nu ses jorden från månen.
    '5.339': [('Månens diameter är 3 474 km. Månens synvinkel varierar mellan 0,4908° och 0,5683°.',
               'En rymdfarare på månen ser jorden, som har diametern 12 742 km. Jordens synvinkel varierar mellan 1,80° och 2,05°.'),
              ('avståndet till månen', 'avståndet till jorden')],
    # Mars diameter är 6 779 km som i 5.18.
    '5.341': [('6 679', '6 779')],
    '5.344': [('0,393', '0,176'), ('2,54 pc', '5,68 pc')],
    '5.345': [('Procyon är 11,40 ljusår', 'Stjärnan Epsilon Eridani är 10,5 ljusår'), ('3,49 pc', '3,22 pc')],
    '5.351': [('3,529', '3,53')],
    '5.355': [('Med blotta ögat syns stjärnor ned till magnitud +6,0. Hur långt bort kan man vara och fortfarande se solen?',
               'I en handkikare syns stjärnor ned till magnitud +9,0. Hur långt bort kan man vara och fortfarande se solen i kikaren?')],
    '5.430': [('+7,5', '+8,0')],
    '5.43': [('<p>Magnituderna gäller all strålning från stjärnan.</p>', '')],
    '3.443': [('jordmagnetfältet 50 µT', 'jordmagnetfältet 54 µT'), ('vektor B, 50 mikrotesla', 'vektor B, 54 mikrotesla'), ('B = 50 µT', 'B = 54 µT')],
    '3.438': [('En 0,50 m lång stav rör sig med farten 4,0 m/s', 'En 0,35 m lång stav rör sig med farten 6,0 m/s')],
    '3.533': [('utvecklas sammanlagt', 'utvecklas totalt')],
    '3.538': [('vertikala komposanten 48 µT', 'vertikala komposanten 44 µT')],
    '2.524': [('3 600 varv/min', '2 400 varv/min'), ('amplituden 5,00 cm', 'amplituden 4,00 cm')],
}
FIGUR = {
    '1.9': [('>N</text>', f'>{FN}</text>')],
    '1.33': [('>N</text>', f'>{FN}</text>'), ('>N cos θ</text>', f'>{FN} cos θ</text>'), ('>N sin θ</text>', f'>{FN} sin θ</text>')],
}
# id: (gammalt, nytt) i andra fält än texterna
VARDEN = {
    # Månens tyngdacceleration är ett tabellvärde
    '1.69': [('"id": "1.69"', '"kgInstruktion": "Tyngdaccelerationen är 1,62 m/s² på månen och 9,82 m/s² på jorden.",\n    "id": "1.69"')],
    '2.36': [('"id": "2.36"', '"kgInstruktion": "Tyngdaccelerationen på månen är 1,62 m/s².",\n    "id": "2.36"')],
    '2.498': [('"id": "2.498"', '"kgInstruktion": "Tyngdaccelerationen på månen är 1,62 m/s².",\n    "id": "2.498"')],
    '2.510': [('"id": "2.510"', '"kgInstruktion": "Ett negativt värde betyder under jämviktsläget.",\n    "id": "2.510"')],
    '2.184': [('"rättSvar": 400', '"rättSvar": 600')],
    # Den som räknar med 1 pc = 3,26 ljusår får 4,242.
    '5.22': [('0.0015', '0.004')],
    '1.13': [('"rättSvar": 1.910861718095857', '"rättSvar": 3.351873187285558')],
    '1.83': [('"rättSvar": 36.24877850747886', '"rättSvar": 24.61954656753544')],
}


# id: [antal värdesiffror, svar a, svar b …]
HC = 6.626e-34 * 2.998e8 / 1.602e-19 * 1e9  # eV·nm
NYA_SVAR = {
    '2.507': [2, 2 * pi / 12, 11.52, 0.007056, 0.035 * sin(3.6), 0.42 * cos(3.6)],
    '2.508': [3, 9.5 / (2 * pi), 0.16245, 0.16245 - 22.5625 * 0.07**2 / 2, 10.83],
    '2.509': [2, 2 * pi / 6, 0.075, 2.7, 7.2],
    '2.510': [2, 0.052 * sin(-1.9), 0.1664 * cos(-1.9), 1.9 / 3.2, (1.9 + pi / 2) / 3.2],
    '2.511': [2, 1.6, 0.18, 0.18 * 2 * pi / 1.6],
    '2.513': [2, 0.15 * 0.4 * pi, 0.15 * (0.4 * pi)**2],
    '2.519': [3, 0.1, 0.2],
    '2.521': [2, 0.35 * (3.6 * pi)**2, 0.35 * (3.6 * pi)**2 * 0.06**2 / 2],
    '2.522': [2, sqrt(0.03**2 + 1.8 * 0.64**2 / 250), sqrt(0.64**2 + 250 * 0.03**2 / 1.8)],
    '2.523': [3, 2 * pi * sqrt(0.64 / 125), 1.45 / sqrt(125 / 0.64), 1.45 * sqrt(125 / 0.64)],
    '2.524': [3, 0.04 * 80 * pi, 0.04 * (80 * pi)**2],
    '3.438': [2, 0.60 * 0.35 * 3.0],
    # 3.91: rätt svar var avrundat till 2, så 2,05 underkändes.
    '3.91': [2, 0.012 * 9.82 * 0.25 / (0.80 * 0.15)**2],
    '3.135': [3, 48 / sqrt(2)],
    '3.140': [3, 2 * pi * 50 * 0.35],
    '3.303': [3, 1 / (2 * pi * sqrt(0.20 * 80e-6))],
    '3.301': [3, 1e3 * 4e-7 * pi * 600 * 2.5 / 0.30],
    '3.304': [3, 1e3 * 4e-7 * pi * 500 * 0.75 / 0.40],
    '4.61': [3, 2.0],
    '4.334': [3, 2.998e8 / 4.00e7],
    '4.344': [3, asin(sin(30 * pi / 180) / 1.7) * 180 / pi],
    '4.347': [3, asin(1 / 1.70) * 180 / pi],
    '4.339': [3, HC / 470],
    '4.340': [3, HC / 1.80],
    '4.75': [3, HC / 2.6],
    '4.325': [3, -13.6 / 25],
    '5.327': [3, 0.09 * 1.2],
    '5.316': [3, 6300],
    '5.335': [3, 130],
    # Med 1 % tolerans underkändes 17 m.
    '5.16': [3, 0.6 / tan(2 * pi / 180), 0.6 / tan(pi / 5400) / 1000, 0.6 / tan(pi / 324000) / 1000],
    '5.339': [3, 12742e3 / tan(1.80 * pi / 180), 12742e3 / tan(2.05 * pi / 180)],
    '5.341': [3, 6779 / 55.76e6 * 180 / pi],
    '5.344': [3, 1 / 0.176, 3.086e16 / 0.176],
    '5.345': [3, 10.5 / 3.26, 3.26 / 10.5],
    '5.355': [2, 10**7.148 * 1.496e11 / 3.086e16],
    '5.430': [1, 10**2.6],
    '3.443': [3, 54 * cos(70 * pi / 180)],
    '3.538': [2, atan(44 / 16) * 180 / pi],
    '2.45': [2, 0.64 * 7200**2 / 1.5**2 / 1000],
}


def nya_svar(rå, uid):
    # Byt rättSvar och tolerans i kortets JSON. Toleransen är 1,5 % eller en halv enhet i sista siffran.
    n, *v = NYA_SVAR[uid]
    tol = [max(0.015 * abs(x), 0.51 * 10 ** (floor(log10(abs(x))) - n + 1)) for x in v]
    i = rå.index(f'"id": "{uid}"')
    slut = rå.index('"id": "', i + 10) if '"id": "' in rå[i + 10:] else len(rå)
    d = rå[i:slut]
    for nyckel, tal in (('rättSvar', v), ('tolerans', tol)):
        tal = [float(f'{x:.6g}') for x in tal]
        ny = f'"{nyckel}": ' + (str(tal[0]) if len(tal) == 1 else '[\n      ' + ',\n      '.join(map(str, tal)) + '\n    ]')
        m = re.search(rf'"{nyckel}": (\[[^\]]*\]|[-\d.e]+)', d)
        assert m and m[1].count(',') == len(tal) - 1, (uid, nyckel)
        d = d[:m.start()] + ny + d[m.end():]
    return rå[:i] + d + rå[slut:]


def byt_text(uid, t, byten, funna):
    for gammal, ny in byten:
        assert gammal not in ny, uid
        if gammal in t or ny in t:
            funna.add(gammal)
        t = t.replace(gammal, ny)
    return t


def forbered(q):
    byten, funna = TEXT.get(q['id'], []), set()
    if q['id'] == '5.42':  # figuren efter hela inledningen, som är samma i delkorten
        q['t'] = re.sub(r'(<span class="fig">.*?</span>)(<p>.*?)(<ol)', r'\2\1\3', q['t'], flags=re.S)
    for d in [q] + (q.get('spelDelar') or []):
        for f in ('t', 'fraga', 'spelIntro'):
            if isinstance(d.get(f), str):
                d[f] = byt_text(q['id'], d[f], byten, funna)
    assert len(funna) == len(byten), (q['id'], [a for a, _ in byten if a not in funna])
    for gammal, ny in FIGUR.get(q['id'], []):
        assert gammal in q['s'] or ny in q['s'], (q['id'], gammal)
        q['s'] = q['s'].replace(gammal, ny)
    return q


# En del med bara ett svar bygger på stegen före a). Då behövs ingen egen steglista.
gammal_lista = ma3.fy.lista
ma3.fy.lista = lambda d, figurer: gammal_lista(d, figurer) if d['steg'] else ''
gammal_bygg = ma3.fy.bygg
# Delkort som bygger på tidigare delar får deras steg också, så att facit går att följa från början.
KEDJA = {
    '5.20': {'b': 'a'}, '5.25': {'b': 'a'}, '5.27': {'b': 'a'}, '5.30': {'b': 'a'}, '5.35': {'b': 'a', 'c': 'ab'}, '5.37': {'b': 'a'},
    '5.40': {'b': 'a', 'c': 'ab', 'd': 'abc'}, '5.42': {'b': 'a', 'd': 'ab', 'e': 'abd', 'f': 'abde'}, '5.53': {'b': 'a', 'c': 'ab'},
}


def bygg(q, k):
    q = gammal_bygg(forbered(q), k)
    lista = '<ol class="facit-steglista" role="list">'
    for m, tidigare in KEDJA.get(q['id'], {}).items():
        d = next(d for d in q['spelDelar'] if d['etikett'] == m)
        steg = gammal_lista({'steg': [x for t in tidigare for x in k['delar'][t]['steg']]}, [])
        assert d['s'].count(lista) == 1, (q['id'], m)
        d['s'] = d['s'].replace(lista, steg[:-len('</ol>')])
    return q


ma3.fy.bygg = bygg

if __name__ == '__main__':
    ma3.main()
    ma3.fy.VARDEN = VARDEN
    fil, skriv = os.path.join(os.path.dirname(HÄR), 'uppgifter2.js'), '--skriv' in sys.argv
    ma3.fy.varden(fil, skriv)
    rå = före = open(fil, encoding='utf8', newline='').read()
    crlf = '\r\n' in rå
    rå = rå.replace('\r\n', '\n')
    for uid in NYA_SVAR:
        rå = nya_svar(rå, uid)
    rå = rå.replace('\n', '\r\n') if crlf else rå
    print('nya svar:', 'inga ändringar' if rå == före else 'ändrade')
    if skriv and rå != före:
        open(fil, 'w', encoding='utf8', newline='').write(rå)
