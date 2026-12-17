# Fy1 normalkraft, friktion och lutande_plan, kvalitetslyftet fas 5 (2026-12-17).
# Kör: python -X utf8 tools/sprak/omskr/fy1_normalkraft_friktion_lutande_2026-12-17.py [--visa] [--skriv]
#
# Genomläsning av alla 230 kort i de tre områdena. Stegserierna (normalkraft i hiss, lådor på golv, glidning
# nedför planet) står kvar som mängdträning på nivå 1–2 enligt variationsbeslutet. Ändrat:
# - Massor i parentes, ”(14,0 kg)”, och ”väger 85 kg” om massa skrivs ”med massan”/”har massan”, som i resten av banken.
# - ”Grafen/Tabellen visar” (4.1359, 4.1360, 4.1439) och ”riktat 20° snett nedåt” om en kraft (4.551, 4.552).
# - 4.30 hade underlagen A, B och D men inget C. D heter nu C.
# - 4.542: en person som glider 8,0 m/s längs ett golv och passerar en dörr var orimligt. Nu en fotbollsspelare som
#   glider på knäna över gräset, samma tal (8,0 m/s, 7,0 m) och svar.
# - Samma tal och svar som ett annat kort: 4.1147 (vilofriktionstal 0,35, samma som 4.118 a) får 0,40;
#   4.1201 (12° och 0,080, samma som 4.104 a) får 15° och 0,10.
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import byt_i, ers_overallt

ERS = {
    # normalkraft
    '4.1': [('En mobiltelefon (200 g) ligger stilla ovanpå en laptop (0,820 kg) på ett skrivbord.',
             'En mobiltelefon med massan 200 g ligger stilla ovanpå en laptop med massan 0,820 kg på ett skrivbord.')],
    '4.133': [('Den undre lådan väger 12 kg och den övre 5,0 kg.', 'Den undre lådan har massan 12 kg och den övre 5,0 kg.')],
    '4.484': [('Moa, som väger 65 kg, tar med en kraftmätande våg in i en hiss',
               'Moa har massan 65 kg. Hon tar med en kraftmätande våg in i en hiss')],
    '4.637': [('En hiss (2 125 kg) hänger i en kabel som tål 21 750 N. Vilken är den största accelerationen uppåt?',
               'En hiss med massan 2 125 kg hänger i en kabel som tål 21 750 N. Hur stor acceleration uppåt kan hissen '
               'högst ha?')],
    '4.639': [('En hink (14,0 kg) sänks nedåt i ett rep med spännkraften 163 N.',
               'En hink med massan 14,0 kg sänks i ett rep. Spännkraften i repet är 163 N.')],
    '4.640': [('En hiss (4 850 kg) får ha', 'En hiss med massan 4 850 kg får ha')],
    '4.641': [('Ett betongblock (3,2 ton) har konstant acceleration uppåt',
               'Ett betongblock med massan 3,2 ton lyfts i en lina. Blocket har konstant acceleration uppåt')],
    '4.644': [('Johanna (65 kg) står på en våg i en hiss.', 'Johanna har massan 65 kg och står på en våg i en hiss.')],
    '4.646': [('Två vikter (3,50 kg var) hänger under varandra i snören från taket i en hiss: det övre snöret bär båda '
               'vikterna.',
               'Två vikter med massan 3,50 kg vardera hänger under varandra i snören från taket i en hiss. Det övre '
               'snöret bär båda vikterna.')],
    '4.1359': [('Grafen visar vågens utslag.', 'Figuren visar vågens utslag.')],
    '4.1360': [('Grafen visar vågens utslag.', 'Figuren visar vågens utslag.')],
    # friktion
    '4.105': [('Soffan väger 40 kg.', 'Soffan har massan 40 kg.')],
    '4.109': [('Lådan börjar glida vid 2,0 s; från 2,4 s hålls hastigheten konstant.',
               'Lådan börjar glida vid 2,0 s, och från 2,4 s är hastigheten konstant.')],
    '4.522': [('En säck potatis som väger 2,5 kg läggs i lådan.', 'En säck potatis med massan 2,5 kg läggs i lådan.')],
    '4.528': [('En skidåkare med skidor väger 85 kg och dras horisontellt av en lift över horisontell mark.',
               'En skidåkare dras horisontellt av en lift över horisontell mark. Skidåkaren och skidorna har '
               'tillsammans massan 85 kg.')],
    '4.529': [('Kent och hans skidor väger tillsammans 97 kg.', 'Kent och hans skidor har tillsammans massan 97 kg.')],
    '4.549': [('Jonas drar en pulka med Lisa på, sammanlagt 60,0 kg.',
               'Jonas drar en pulka med Lisa på. Pulkan och Lisa har tillsammans massan 60,0 kg.')],
    '4.551': [('Den skjuts med 300 N, riktat 20° snett nedåt.', 'Den skjuts med kraften 300 N, riktad 20° snett nedåt.'),
              ('Kraften ändras till 300 N riktat 20° snett uppåt.',
               'Kraften riktas i stället 20° snett uppåt och är fortfarande 300 N.')],
    '4.552': [('Den skjuts med 82 N, riktat 23° snett nedåt, och dras samtidigt med 65 N, riktat 37° snett uppåt.',
               'Den skjuts med kraften 82 N, riktad 23° snett nedåt, och dras samtidigt med kraften 65 N, riktad 37° '
               'snett uppåt.')],
    '4.553': [('En person som väger 40 kg håller sig stilla', 'En person med massan 40 kg håller sig stilla')],
    '4.563': [('Pelle skjuter en pulka med Stina på, som tillsammans väger 55,0 kg, horisontellt med konstant kraft 70 N.',
               'Pelle skjuter en pulka med Stina på horisontellt med den konstanta kraften 70 N. Pulkan och Stina har '
               'tillsammans massan 55,0 kg.')],
    '4.1439': [('Tabellen visar glidfriktionen.', 'I tabellen visas glidfriktionen.')],
    '4.30': [('0,60 för D', '0,60 för C'), ('på D än på B', 'på C än på B'), ('underlag D', 'underlag C'),
             ('F_D', 'F_C'), ('f_D', 'f_C')],
    '4.542': [('En person börjar glida längs ett horisontellt golv med farten 8,0 m/s, 5,0 m före en dörr. Personen '
               'stannar 2,0 m efter dörren.',
               'En fotbollsspelare jublar efter ett mål och glider på knäna över det blöta gräset. Hon börjar glida med '
               'farten 8,0 m/s och stannar efter 7,0 m.'),
              (r's=5{,}0+2{,}0=7{,}0\ \mathrm m', r's=7{,}0\ \mathrm m'),
              ('<p>Hur lång är glidsträckan?</p>', '<p>Friktionen är den enda kraften som bromsar. Vilken retardation ger den?</p>'),
              ('glida under en dörr', 'knäglidning på gräs')],
    # lutande_plan
    '4.67': [('Lådan i figuren väger 40 kg', 'Lådan i figuren har massan 40 kg')],
    '4.209': [('Lådan i figuren väger 22 kg', 'Lådan i figuren har massan 22 kg')],
    '4.486': [('En pulka med last väger 8,0 kg och står stilla', 'En lastad pulka med massan 8,0 kg står stilla')],
    '4.578': [('En skidåkare som väger 105 kg', 'En skidåkare med massan 105 kg')],
    '4.590': [('En cyklist och cykel väger tillsammans 80 kg.', 'En cyklist och cykeln har tillsammans massan 80 kg.')],
    '4.591': [('En cyklist och cykel väger tillsammans 85 kg och accelererar uppför en backe som lutar 14°.',
               'En cyklist accelererar uppför en backe som lutar 14°. Cyklisten och cykeln har tillsammans massan 85 kg.')],
    '4.594': [('Stina på 75 kg dras med konstant fart', 'Stina har massan 75 kg och dras med konstant fart')],
    '4.618': [('Arnold och skidorna väger tillsammans 98 kg.', 'Arnold och skidorna har tillsammans massan 98 kg.')],
    '4.624': [('En cyklist och cykel väger tillsammans 95 kg och rullar',
               'En cyklist och cykeln har tillsammans massan 95 kg och rullar')],
    '4.625': [('En skidåkare som väger 67 kg', 'En skidåkare med massan 67 kg')],
}


def byt_tal(k, uid, par, faelt):
    q = k.kopia(uid)
    for a, c in par:
        tr = [0]
        q = ers_overallt(q, a, c, tr)
        assert tr[0], (uid, a)
    q.update(faelt)
    k.byt(q)


def main():
    k = Kortbyte('fy1')
    for uid, par in ERS.items():
        byt_i(k, uid, par)
    if k.Q['4.1147']['rättSvar'] == 3.437:
        byt_tal(k, '4.1147', [('Vilofriktionstalet mellan lådan och flaket är 0,35.',
                               'Vilofriktionstalet mellan lådan och flaket är 0,40.'),
                              (r'a=\mu g=0{,}35\cdot9{,}82\approx3{,}4\ ', r'a=\mu g=0{,}40\cdot9{,}82\approx3{,}9\ '),
                              ('<strong>Svar:</strong> 3,4 m/s²', '<strong>Svar:</strong> 3,9 m/s²')],
                {'rättSvar': 3.928, 'tolerans': 0.03928})
    if k.Q['4.1201']['rättSvar'] == 1.27326004869:
        byt_tal(k, '4.1201', [('nedför en backe som lutar 12°. Friktionstalet mellan pulkan och snön är 0,080.',
                               'nedför en backe som lutar 15°. Friktionstalet mellan pulkan och snön är 0,10.'),
                              (r'(\sin12^\circ-0{,}080\cos12^\circ)\approx1{,}27\ ',
                               r'(\sin15^\circ-0{,}10\cos15^\circ)\approx1{,}59\ '),
                              ('<strong>Svar:</strong> 1,27 m/s²', '<strong>Svar:</strong> 1,59 m/s²')],
                {'rättSvar': 1.59306, 'tolerans': 0.0159306})
    if '--visa' in sys.argv:
        for uid in list(ERS) + ['4.1147', '4.1201']:
            q = k.kopia(uid)
            print(uid, re.sub(r'<svg.*?</svg>', '', q['t'], flags=re.S)[:240], q['rättSvar'])
            if uid in ('4.1147', '4.1201', '4.542', '4.30'):
                print('   ', re.sub(r'<[^>]+>', ' ', q['s'])[-260:], q.get('ledtrad'))
    k.spara('--skriv' in sys.argv)


main()
