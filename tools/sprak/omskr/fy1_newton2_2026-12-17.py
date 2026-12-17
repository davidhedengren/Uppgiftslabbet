# Fy1 newton2, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_newton2_2026-12-17.py [--skriv]
#
# Genomläsning av alla 212 kort. Räkningarna och sammanhangen håller, men språket i två grupper låter inte som en lärobok:
# 1. Ett 40-tal kort (4.648–4.734, mest importerade uppgifter) anger massan i parentes: ”En bil (1,2 ton) kör in i …”,
#    ”Kula A (3,00 kg) och kula B …”. De får ”med massan …” som resten av banken. Där en mekanisk omskrivning ger
#    konstig ordföljd (”drar ett lok med massan 40 ton 20 vagnar”) skrivs meningen om för hand.
# 2. ”väger 80 kg” om massa blir ”har massan 80 kg” (4.106, 4.110, 4.140, 4.206, 4.239, 4.557, 4.560, 4.561, 4.565,
#    4.682, 4.688, 4.710, 4.910, 4.994, 4.998, 4.1004). Vågens utslag i 4.910 (”visar 82 kg”) står kvar.
# Dessutom: 4.5 skrev formeln som rå text ”F_res = ma”, 4.234 talade om ”3-kilosklossen”, 4.668 hade en mening i
# parentes efter frågan och 4.692 började med ett tal.
# Facit och svar ändras inte. Bytet görs bara i uppgiftstexterna (t, spelIntro och delkortens t och fraga).
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import byt_i

ERS = {
    '4.1417': [('Grafen visar vagnens acceleration', 'Figuren visar vagnens acceleration')],
    '4.1423': [('Grafen visar vagnens fart', 'Figuren visar vagnens fart')],
    '4.5': [('<p>Newtons andra lag är F_res = ma.</p>', r'<p>Använd Newtons andra lag, \(F_{\text{res}}=ma\).</p>')],
    '4.106': [('Den vänstra vikten väger 1,2 kg och den högra 0,80 kg.',
               'Den vänstra vikten har massan 1,2 kg och den högra 0,80 kg.'),
              ('Jämför spännkraften med vikternas tyngder.', 'Jämför spännkraften med tyngdkrafterna på vikterna.')],
    '4.110': [('två vagnar som väger 20 ton vardera', 'två vagnar som har massan 20 ton vardera')],
    '4.140': [('Provdockan väger 75 kg.', 'Provdockan har massan 75 kg.'),
              ('Tabellen visar hur lång tid det tar', 'I tabellen visas hur lång tid det tar')],
    '4.206': [('En person som väger 65 kg hänger stilla', 'En person med massan 65 kg hänger stilla')],
    '4.239': [('En kedja som är 3,0 m lång och väger 12 kg', 'En kedja som är 3,0 m lång och har massan 12 kg')],
    '4.557': [('Bob väger 70 kg och drar', 'Bob har massan 70 kg och drar')],
    '4.560': [('Den främre lådan väger 4,2 kg och dras framåt med 57 N. Den bakre väger 5,1 kg.',
               'Den främre lådan har massan 4,2 kg och dras framåt med 57 N. Den bakre har massan 5,1 kg.')],
    '4.561': [('Den främre väger 80 kg och den bakre 100 kg.', 'Den främre har massan 80 kg och den bakre 100 kg.')],
    '4.565': [('Från vänster väger de 4,0 kg, 1,0 kg och 8,0 kg.', 'Från vänster har de massorna 4,0 kg, 1,0 kg och 8,0 kg.')],
    '4.682': [('En löpare som väger 76 kg', 'En löpare med massan 76 kg')],
    '4.688': [('En person som väger 80 kg springer', 'En person med massan 80 kg springer')],
    '4.710': [('En skidåkare som väger 68 kg', 'En skidåkare med massan 68 kg')],
    '4.910': [('Elsa, som väger 70 kg,', 'Elsa, som har massan 70 kg,')],
    '4.994': [('två vagnar som väger 0,20 kg var', 'två vagnar med massan 0,20 kg var')],
    '4.998': [('Hinken väger 18 kg och motvikten 22 kg.', 'Hinken har massan 18 kg och motvikten 22 kg.')],
    '4.1004': [('Den bakersta klossen väger 1,0 kg, den främsta 2,0 kg', 'Den bakersta klossen har massan 1,0 kg, den främsta 2,0 kg')],
    '4.234': [('trycker 3-kilosklossen mot 5-kilosklossen', 'trycker den lättare klossen mot den tyngre'),
              ('Bestäm kontaktkraftens storlek på 5-kilosklossen.', 'Bestäm kontaktkraftens storlek på den tyngre klossen.'),
              ('Bestäm storleken av 5-kilosklossens motkraft på 3-kilosklossen.',
               'Bestäm storleken av den kraft som den tyngre klossen verkar med på den lättare.')],
    '4.575': [('En låda A på 30 kg glider på ett horisontellt bord. Ett snöre går över bordskantens trissa till en hängande '
               'vikt B på 10 kg. Under B hänger vikten C på 40 kg i ett andra snöre.',
               'En låda A med massan 30 kg glider på ett horisontellt bord. Ett snöre går över bordskantens trissa till en '
               'hängande vikt B med massan 10 kg. Under B hänger vikten C med massan 40 kg i ett andra snöre.')],
    '4.648': [('Två kulor A på 5,0 kg och B på 9,0 kg hänger', 'Två kulor, A med massan 5,0 kg och B med massan 9,0 kg, hänger')],
    '4.651': [('Kloss A (2,0 kg) på ett plan med lutningen 30° (glidfriktionstal 0,87) är via en trissa överst förbunden '
               'med en hängande kula B (5,0 kg).',
               'Kloss A med massan 2,0 kg ligger på ett plan med lutningen 30°. Glidfriktionstalet mot planet är 0,87. '
               'Via en trissa överst är klossen förbunden med en hängande kula B med massan 5,0 kg.')],
    '4.655': [('Bromsande krafter: 600 N på bogserbilen och 270 N på bilen.', 'Bogserbilen bromsas av 600 N och bilen av 270 N.')],
    '4.658': [('På ett horisontellt spår drar ett lok (500 kg) två vagnar: först en med massan 300 kg, sedan en med massan 200 kg.',
               'Ett lok med massan 500 kg drar två vagnar på ett horisontellt spår, först en med massan 300 kg och sedan '
               'en med massan 200 kg.')],
    '4.663': [(r'Vikterna A (massa \(m\)) och B (4,0 kg) hänger över en trissa och släpps.',
               r'Vikten A har massan \(m\) och vikten B massan 4,0 kg. De hänger i var sin ände av ett snöre över en '
               r'trissa och släpps.')],
    '4.665': [('På ett horisontellt spår drar ett lok (40 ton) 20 vagnar (10 ton var).',
               'Ett lok drar 20 vagnar på ett horisontellt spår. Loket har massan 40 ton och varje vagn 10 ton.')],
    '4.668': [('Kloss A (4,5 kg) glider nedför ett plan med lutningen 37° (glidfriktionstal 0,50) och drar via en trissa '
               'överst upp en hängande kula B (0,40 kg). Hur stor kraft verkar på trissan från snöret? (Vinkeln mellan '
               'snörets två delar är 53°.)',
               'Kloss A med massan 4,5 kg glider nedför ett plan med lutningen 37°, och glidfriktionstalet är 0,50. Via '
               'en trissa överst drar klossen upp en hängande kula B med massan 0,40 kg. Vinkeln mellan snörets två '
               'delar är 53°. Hur stor kraft verkar på trissan från snöret?')],
    '4.669': [(r'Kula A (massa \(m\)) hänger', r'Kula A med massan \(m\) hänger')],
    '4.678': [('Pelle (86 kg) står stilla och börjar plötsligt gå framåt.',
               'Pelle har massan 86 kg. Han står stilla och börjar plötsligt gå framåt.')],
    '4.679': [('En cyklist (110 kg inklusive cykel) kör med farten 15 m/s på en horisontell väg och trampar extra under 8,0 s.',
               'En cyklist kör med farten 15 m/s på en horisontell väg och trampar extra under 8,0 s. Cyklisten och '
               'cykeln har tillsammans massan 110 kg.')],
    '4.691': [('Hur stor är den resulterande kraften på piloten (78 kg)?',
               'Hur stor är den resulterande kraften på piloten, som har massan 78 kg?')],
    '4.692': [('<p>20 g blod ökar farten från 0,25 m/s till 0,35 m/s på 0,10 s.',
               '<p>Vid ett hjärtslag ökar farten hos 20 g blod från 0,25 m/s till 0,35 m/s på 0,10 s.')],
    '4.698': [('En baseboll (0,140 kg) med farten 35,0 m/s fångas', 'En baseboll med massan 0,140 kg och farten 35,0 m/s fångas')],
    '4.715': [('En heliumballong har tyngden 2,00 N.', 'Tyngdkraften på en heliumballong är 2,00 N.')],
    '4.716': [('En bil på horisontell väg (1,75 ton) har accelerationen 3,00 m/s² vid en omkörning.',
               'En bil med massan 1,75 ton har accelerationen 3,00 m/s² vid en omkörning på horisontell väg.')],
    '4.727': [('Hur stor resulterande kraft verkar på piloten (95 kg)?',
               'Hur stor resulterande kraft verkar på piloten, som har massan 95 kg?')],
    '4.733': [('Vagnen (355 g) startar från stillastående och rullar', 'Vagnen har massan 355 g. Den startar från stillastående och rullar')],
}

# Mekanisk omskrivning ”X (3,0 kg)” → ”X med massan 3,0 kg” i dessa kort (efter handbytena ovan).
PARENTES = ('4.649 4.650 4.656 4.657 4.659 4.660 4.661 4.662 4.664 4.667 4.670 4.680 4.681 4.682 4.683 4.684 4.687 '
            '4.693 4.694 4.697 4.699 4.700 4.701 4.708 4.709 4.711 4.712 4.713 4.714 4.717 4.718 4.722 4.723 4.726 '
            '4.732 4.734 4.655 4.691 4.669').split()
RX = re.compile(r'(?<=[A-Za-zÅÄÖåäö]) \((\d[\d  ,]*) (kg|g|ton)\)')


def parentes(q):
    n = [0]

    def sub(s):
        s2, k = RX.subn(r' med massan \1 \2', s)
        n[0] += k
        return s2
    for nyckel in ('t', 'spelIntro'):
        if isinstance(q.get(nyckel), str):
            q[nyckel] = sub(q[nyckel])
    for d in q.get('spelDelar') or []:
        for nyckel in ('t', 'fraga'):
            if isinstance(d.get(nyckel), str):
                d[nyckel] = sub(d[nyckel])
    return n[0]


def main():
    k = Kortbyte('fy1')
    for uid, par in ERS.items():
        byt_i(k, uid, par)
    for uid in PARENTES:
        q = k.kopia(uid)
        n = parentes(q)
        assert n or not RX.search(k.Q[uid]['t']), uid
        k.byt(q)
    kvar = [q['id'] for q in k.bank if q.get('omr') == 'newton2' and RX.search(k.kopia(q['id'])['t'])]
    assert not kvar, kvar
    if '--visa' in sys.argv:
        for uid in PARENTES + list(ERS):
            print(uid, re.sub(r'<svg.*?</svg>', '', k.kopia(uid)['t'], flags=re.S)[:300])
    k.spara('--skriv' in sys.argv)


main()
