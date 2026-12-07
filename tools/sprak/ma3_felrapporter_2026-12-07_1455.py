"""Felrapporter Ma3 (Uppgiftslabbet 2026-12-07 14:55) och liknande AI-mässiga drag i Ma3c (uppgiftermato1.js).

  * 1.36, 1.41, 1.46, 1.51: ”Förenkla eller faktorisera.” före deluppgifterna tas bort, a) får ”Förenkla …”
    (felrapport 1.51). Ledtrådarna handlade om exponenter och funktionsvärden; nya specifika ledtrådar.
  * 1.49: ny figur (etiketterna överlappade), ledtråd om sekantens lutning och facit enligt FACITMALL.
  * 1.31, 1.91, 1.96 (intervallhalvering, ingår inte i kursen) tas bort med lärarens godkännande.
    Originalen sparas i agent/BORTTAGNA_INTERVALLHALVERING_2026-12-07.json.
  * Ledtrådar som är en allmän områdestext och inte passar uppgiften byts mot specifika.
  * ”vågrät/lodrät” byts mot ”horisontell/vertikal” i texter och ledtrådar.

  python tools/sprak/ma3_felrapporter_2026-12-07_1455.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
FIL = ROT / 'uppgiftermato1.js'
sys.path.insert(0, str(ROT / 'tools'))
sys.path.insert(0, str(ROT / 'tools' / 'sprak'))
import a_uppgifter_hjalp as H  # noqa: E402

BORT = ['1.31', '1.91', '1.96']
P = lambda s: f'<p>{s}</p>'

# ---------------------------------------------------------------- ”Förenkla eller faktorisera”
FORENKLA = {
    '1.36': {None: P(r'a) Multiplicera varje term i den första parentesen med varje term i den andra. '
                     r'b) Sök två tal vars produkt är \(-4\) och vars summa är \(3\). c) Jämför polynomet med ditt svar i a).'),
             'a': P('Multiplicera varje term i den första parentesen med varje term i den andra och samla sedan x-termerna.'),
             'b': P(r'Sök två tal vars produkt är konstanttermen \(-4\) och vars summa är koefficienten \(3\) framför \(x\).'),
             'c': P(r'Bestäm polynomets nollställen. Dividera först med 2 så att du kan använda pq-formeln. Varje nollställe '
                    r'\(a\) ger en faktor \((x-a)\), och den ledande koefficienten 2 måste också vara med.')},
    '1.41': {},
    '1.46': {None: P(r'a) Multiplicera varje term i den första parentesen med varje term i den andra. '
                     r'b) Sök två tal vars produkt är \(-6\) och vars summa är \(1\). c) Jämför polynomet med ditt svar i a).'),
             'a': P('Multiplicera varje term i den första parentesen med varje term i den andra och samla sedan x-termerna.'),
             'b': P(r'Sök två tal vars produkt är konstanttermen \(-6\) och vars summa är koefficienten \(1\) framför \(x\).'),
             'c': P(r'Bestäm polynomets nollställen. Dividera först med 4 så att du kan använda pq-formeln. Varje nollställe '
                    r'\(a\) ger en faktor \((x-a)\), och den ledande koefficienten 4 måste också vara med.')},
    '1.51': {None: P(r'a) Multiplicera varje term i den första parentesen med varje term i den andra. '
                     r'b) Sök två tal vars produkt är \(3\) och vars summa är \(4\). c) Bryt först ut 2 ur alla termer.'),
             'a': P('Multiplicera varje term i den första parentesen med varje term i den andra och samla sedan x-termerna.'),
             'b': P(r'Sök två tal vars produkt är konstanttermen \(3\) och vars summa är koefficienten \(4\) framför \(x\).'),
             'c': P('Bryt först ut 2 ur alla termer. Faktorisera sedan andragradsuttrycket som blir kvar i parentesen.')},
}

# ---------------------------------------------------------------- ledtrådar som inte passade uppgiften
LED = {
    ('1.15', 'a'): P(r'Absolutbeloppet är avståndet från talet till 0 på tallinjen. Hur långt från 0 ligger \(-7\)?'),
    ('1.15', 'b'): P('Räkna först ut det som står innanför beloppstecknen. Ta sedan avståndet till 0.'),
    ('1.15', 'c'): P('Ta varje belopp för sig och lägg sedan ihop dem.'),
    ('1.15', 'd'): P('Absolutbeloppet är avståndet till 0. Hur långt från 0 ligger talet 0?'),
    ('1.70', None): P(r'Uttrycket \(2x-6\) byter tecken där \(2x-6=0\). På ena sidan är \(|2x-6|=2x-6\), '
                      r'på andra sidan är \(|2x-6|=-(2x-6)\).'),
    ('1.184', None): P(r'Varje belopp byter tecken där det som står innanför är 0, alltså vid \(x=2\) och \(x=-1\). '
                       r'Dela tallinjen i tre intervall och skriv \(f(x)\) utan belopp i varje intervall.'),
    ('1.192', None): P(r'\(|x-4|\) är avståndet från \(x\) till 4 och \(|x+2|\) är avståndet från \(x\) till \(-2\). '
                       'Var på tallinjen blir summan av avstånden minst?'),
    ('1.93', None): P(r'a) Faktorisera täljaren med konjugatregeln och förkorta. b) Vilket \(x\) gör nämnaren \(x-2\) lika med noll? '
                      r'c) Sätt in \(x=3\).'),
    ('1.93', 'a'): P(r'Faktorisera täljaren \(x^2-4\) med konjugatregeln och förkorta sedan med \(x-2\).'),
    ('1.93', 'b'): P(r'Uttrycket är inte definierat där nämnaren \(x-2\) är noll. Det gäller även efter förkortningen.'),
    ('1.93', 'c'): P(r'Sätt in \(x=3\) i \(R(x)\). Nämnaren blir inte noll, så värdet går att räkna ut direkt.'),
    ('1.98', None): P(r'a) Faktorisera täljaren med konjugatregeln och förkorta. b) Vilket \(x\) gör nämnaren \(x-3\) lika med noll? '
                      r'c) Sätt in \(x=5\).'),
    ('1.98', 'a'): P(r'Faktorisera täljaren \(x^2-9\) med konjugatregeln och förkorta sedan med \(x-3\).'),
    ('1.98', 'b'): P(r'Uttrycket är inte definierat där nämnaren \(x-3\) är noll. Det gäller även efter förkortningen.'),
    ('1.98', 'c'): P(r'Sätt in \(x=5\) i \(R(x)\). Nämnaren blir inte noll, så värdet går att räkna ut direkt.'),
    ('1.135', None): P('Dela med ett bråk genom att multiplicera med det inverterade bråket. Faktorisera sedan täljare och nämnare '
                       'och förkorta. Uttrycket är inte definierat där någon nämnare är noll eller där bråket du delar med är noll.'),
    ('1.205', None): P('Skriv divisionen som multiplikation med det inverterade bråket och faktorisera alla fyra andragradsuttryck. '
                       'Uttrycket är inte definierat där någon nämnare är noll eller där bråket du delar med är noll.'),
    ('1.209', None): P('Faktorisera täljaren med konjugatregeln och nämnaren med hjälp av dess nollställen. Uttrycket är inte '
                       'definierat där den ursprungliga nämnaren är noll.'),
    ('1.211', None): P(r'Förläng bråken till den gemensamma nämnaren \((x-1)(x+2)\) och lägg ihop täljarna. Uttrycket är inte '
                       'definierat där någon av nämnarna är noll.'),
    ('1.83', None): P(r'Sätt in \(x=5\) i ekvationen och lös ekvationen för \(a\) som du får.'),
    ('1.153', None): P(r'Multiplicera båda leden med \(x-1\) så att du får en andragradsekvation, och kom ihåg att \(x=1\) inte är '
                       r'tillåtet. När har andragradsekvationen exakt en lösning, och när är en av lösningarna \(x=1\)?'),
    ('1.212', None): P(r'Skriv vänsterledet med den gemensamma nämnaren \((x-1)(x+1)\). Vad blir den nämnaren om du multiplicerar ut den?'),
    ('1.214', None): P(r'Sätt in de två punkterna i \(f(x)\), så får du två ekvationer med \(c\) och \(k\). Funktionen är inte '
                       r'definierad där \(x-2=0\). Vad händer med \(\frac{k}{x-2}\) när \(x\) blir mycket stort?'),
    ('1.256', None): P(r'Faktorisera \(x^2-4\) och förkorta. Vad händer i \(f(x)\) när \(x=2\)?'),
    ('1.414', None): P(r'Multiplicera båda leden med \(x-2\). Notera först att \(x=2\) inte är tillåtet.'),
    ('1.415', None): P('Hur stor del av tanken fyller varje pump på en timme? Lägg ihop delarna.'),
    ('1.277', None): P(r'Ändringskvoten från \(x=0\) till \(x=h\) är \(\frac{f(h)-f(0)}{h}=\frac{|h|}{h}\). '
                       r'Vad är \(|h|\) när \(h\gt0\) och när \(h\lt0\)?'),
    ('2.56', 'a'): P(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\). Faktorn 2 står kvar.'),
    ('2.56', 'b'): P(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\), här med \(k=-0{,}5\).'),
    ('2.56', 'c'): P(r'Derivatan av \(a^x\) är \(a^x\ln a\).'),
    ('2.56', 'd'): P(r'Derivatan av \(a^x\) är \(a^x\ln a\). Faktorn 3 står kvar.'),
    ('2.80', 'a'): P(r'Skriv exponenten som \(\tfrac{1}{10}x\). Derivatan av \(e^{kx}\) är \(ke^{kx}\).'),
    ('2.80', 'b'): P(r'Derivera först och sätt sedan in \(x=0\). Vad är \(e^0\)?'),
    ('2.204', 'a'): P(r'Skriv 7 som en potens av \(e\): \(7=e^{\ln7}\). Använd sedan potenslagen \((a^b)^x=a^{bx}\).'),
    ('2.204', 'b'): P(r'Derivatan av \(a^x\) är \(a^x\ln a\).'),
    ('2.220', 'a'): P(r'Derivatan av \(a^x\) är \(a^x\ln a\).'),
    ('2.220', 'b'): P(r'Derivera först och sätt sedan in \(x=0\). Vad är \(5^0\)?'),
    ('2.257', None): P(r'Derivera \(Ce^{kx}\). För vilket \(k\) blir derivatan lika med funktionen själv?'),
    ('2.03', None): P(r'a) Läs av y-värdet i punkten \(P\). b) Derivatan i en punkt är tangentens lutning. '
                      r'Hur mycket stiger tangenten när \(x\) ökar med 1?'),
    ('2.03', 'a'): P(r'Gå från \(x=2\) på x-axeln upp till grafen och läs av y-värdet.'),
    ('2.03', 'b'): P(r'\(f^{\prime}(2)\) är lutningen för tangenten i \(P\). Hur mycket stiger tangenten när \(x\) ökar med 1?'),
    ('2.39', None): P(r'Välj två punkter där tangenten går genom rutnätets hörn och beräkna \(k=\frac{\Delta y}{\Delta x}\). '
                      r'Läs sedan av var tangenten skär y-axeln.'),
    ('2.43', None): P(r'Hur mycket ändras y när du går ett steg åt höger längs tangenten? Läs sedan av var tangenten skär '
                      r'y-axeln, så får du \(m\) i \(y=kx+m\).'),
    ('2.57', None): P('Där grafen växer är derivatan positiv, där den avtar är den negativ och där tangenten är horisontell är den noll.'),
    ('2.201', None): P(r'Läs av koordinaterna för \(P\) och \(Q\) och beräkna \(k=\frac{\Delta y}{\Delta x}\). Tänk på vad lutningen '
                       'säger om hur funktionen ändras mellan punkterna.'),
    ('2.208', None): P(r'Parallella linjer har samma lutning. Lös \(f^{\prime}(x)=6\) och beräkna sedan punktens y-koordinat.'),
    ('2.21', None): P(r'Tangenten är horisontell där derivatan är noll. Lös \(f^{\prime}(x)=0\) och sätt sedan in x-värdena i \(f(x)\).'),
    ('4.01', 'a'): P(r'Använd en rätvinklig triangel med vinklarna \(30^\circ\) och \(60^\circ\), där hypotenusan är 2 och den '
                     'kortaste kateten 1.'),
    ('4.01', 'b'): P(r'Använd en rätvinklig triangel med vinklarna \(30^\circ\) och \(60^\circ\), där hypotenusan är 2 och den '
                     r'kortaste kateten 1. Vilken katet ligger intill vinkeln \(60^\circ\)?'),
    ('4.01', 'c'): P(r'Använd en rätvinklig triangel med två vinklar på \(45^\circ\) och kateterna 1. Hur lång är hypotenusan?'),
    ('4.209', 'a'): P('Sinus är punktens y-koordinat. Läs av den i figuren.'),
    ('4.209', 'b'): P(r'\(220^\circ=180^\circ+40^\circ\). Punkten ligger mitt emot punkten för \(40^\circ\), så båda koordinaterna '
                      'byter tecken.'),
    ('4.210', 'a'): P('Cosinus är punktens x-koordinat. Läs av den i figuren.'),
    ('4.210', 'b'): P(r'\(230^\circ=180^\circ+50^\circ\). Punkten ligger mitt emot punkten för \(50^\circ\), så båda koordinaterna '
                      'byter tecken.'),
    ('4.211', 'a'): P('Sinus är punktens y-koordinat. Läs av den i figuren.'),
    ('4.211', 'b'): P(r'\(215^\circ=180^\circ+35^\circ\). Punkten ligger mitt emot punkten för \(35^\circ\), så båda koordinaterna '
                      'byter tecken.'),
    ('4.212', 'a'): P(r'Cosinus är x-koordinaten. Spegla punkten för \(65^\circ\) i y-axeln, så får x-koordinaten motsatt tecken.'),
    ('4.212', 'b'): P(r'Spegla punkten för \(65^\circ\) genom origo. Då byter båda koordinaterna tecken.'),
    ('4.213', 'a'): P(r'Använd \(\tan v=\frac{\sin v}{\cos v}\) med värdena i figuren.'),
    ('4.213', 'b'): P(r'\(205^\circ=180^\circ+25^\circ\), så både sinus och cosinus byter tecken. Vad händer då med kvoten?'),
    ('4.214', 'a'): P(r'Sinus är y-koordinaten. Vilken vinkel mellan \(0^\circ\) och \(90^\circ\) visar figuren?'),
    ('4.214', 'b'): P(r'Spegla punkten för \(70^\circ\) i y-axeln. Då behåller den sin y-koordinat.'),
    ('4.215', 'a'): P('Sinus är punktens y-koordinat. Läs av den i figuren.'),
    ('4.215', 'b'): P('Cosinus är punktens x-koordinat. Tänk på tecknet i andra kvadranten.'),
}

ORD = [('vågräta', 'horisontella'), ('vågrätt', 'horisontellt'), ('vågrät', 'horisontell'),
       ('Vågräta', 'Horisontella'), ('Vågrätt', 'Horisontellt'), ('Vågrät', 'Horisontell'),
       ('lodräta', 'vertikala'), ('lodrätt', 'vertikalt'), ('lodrät', 'vertikal'),
       ('Lodräta', 'Vertikala'), ('Lodrätt', 'Vertikalt'), ('Lodrät', 'Vertikal')]


def byt_ord(t):
    if not t:
        return t
    # bara utanför SVG
    delar = re.split(r'(<svg[\s\S]*?</svg>)', t)
    for i in range(0, len(delar), 2):
        for a, b in ORD:
            delar[i] = delar[i].replace(a, b)
    return ''.join(delar)


def ny_149(q):
    f = lambda x: 0.5 * x * x + 1
    Pl = H.Plot(-1, 3.5, -0.5, 6, W=380, H=290)
    Pl.axlar(xt=range(-1, 4), yt=range(0, 7))
    Pl.kurva(f, -1, 3.2)
    Pl.kurva(lambda x: x + 1, -1, 3.5, color=H.ORA if hasattr(H, 'ORA') else '#E07B00', w=2.2)
    Pl.punkt(0, 1, 'A', dx=10, dy=20)
    Pl.punkt(2, 3, 'B', dx=12, dy=14)
    Pl.text(2.75, 5.6, 'y = f(x)', color=H.BLA, size=14)
    svg = Pl.svg('Grafen till f och en sekant genom A(0, 1) och B(2, 3)')
    q['t'] = (P(r'Figuren visar grafen till \(f\) och en sekant genom punkterna \(A\) och \(B\).') + svg
              + P(r'Bestäm sekantens lutning. Vad säger lutningen om hur \(f\) förändras mellan \(x=0\) och \(x=2\)?'))
    q['ledtrad'] = P(r'Läs av koordinaterna för \(A\) och \(B\) i figuren. Sekantens lutning är \(k=\frac{\Delta y}{\Delta x}\).')
    q['s'] = H.facit([
        H.li('Läs av punkterna i figuren', P(r'\(A=(0,1)\) och \(B=(2,3)\)')),
        H.li(r'Sekantens lutning: \(k=\frac{\Delta y}{\Delta x}\)', H.mt(r'k=\frac{3-1}{2-0}=\frac{2}{2}=1')),
        H.li('Lutningen är den genomsnittliga förändringshastigheten',
             P(r'Mellan \(x=0\) och \(x=2\) ökar \(f\) i genomsnitt med 1 för varje steg som \(x\) ökar med 1.')),
    ], r'\(k=1\). Funktionen ökar i genomsnitt med 1 per x-enhet mellan \(x=0\) och \(x=2\).')


def main():
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    ids = {q['id'] for q in bank}
    assert all(b in ids for b in BORT), 'redan borttagna?'
    andrade, borttagna, gjorda = {}, [], set()
    for q in bank:
        if q['id'] in BORT:
            borttagna.append(q)
            continue
        fore = json.dumps(q, ensure_ascii=False)
        if q['id'] in FORENKLA:
            q['t'] = q['t'].replace('<p>Förenkla eller faktorisera.</p><p>a) \\(', '<p>a) Förenkla \\(')
            q['t'] = q['t'].replace('<p>Förenkla eller faktorisera.</p>', '')
            for d in q.get('spelDelar') or []:
                d['t'] = d['t'].replace('<p>Förenkla eller faktorisera.</p><div class="spel-en-del">\\(',
                                        '<div class="spel-en-del">Förenkla \\(')
                d['t'] = d['t'].replace('<p>Förenkla eller faktorisera.</p>', '')
            for k, v in FORENKLA[q['id']].items():
                if k is None:
                    q['ledtrad'] = v
                else:
                    [d for d in q['spelDelar'] if d.get('etikett') == k][0]['ledtrad'] = v
        if q['id'] == '1.49':
            ny_149(q)
        for (uid, et), v in LED.items():
            if uid != q['id']:
                continue
            if et is None:
                q['ledtrad'] = v
            else:
                [d for d in q['spelDelar'] if d.get('etikett') == et][0]['ledtrad'] = v
            gjorda.add((uid, et))
        for k in ('t', 'ledtrad', 'spelIntro', 's'):
            if q.get(k):
                q[k] = byt_ord(q[k])
        for d in q.get('spelDelar') or []:
            for k in ('t', 'ledtrad', 'fraga', 's'):
                if d.get(k):
                    d[k] = byt_ord(d[k])
        if json.dumps(q, ensure_ascii=False) != fore:
            andrade[q['id']] = q
    assert gjorda == set(LED), set(LED) - gjorda
    txt = json.dumps(bank, ensure_ascii=False)
    assert 'Förenkla eller faktorisera' not in txt
    print(len(andrade), 'ändrade,', len(borttagna), 'borttagna')
    print(sorted(andrade, key=lambda s: [int(x) for x in s.split('.')]))
    if '--skriv' in sys.argv:
        import bankobjekt as B
        import bank_ersatt_exakt as E
        arkiv = ROT / 'agent' / 'BORTTAGNA_INTERVALLHALVERING_2026-12-07.json'
        arkiv.write_text(json.dumps(borttagna, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        B.skriv(FIL, E.ersatt(src, andrade, ta_bort=BORT))
        print('skrivet')


if __name__ == '__main__':
    main()
