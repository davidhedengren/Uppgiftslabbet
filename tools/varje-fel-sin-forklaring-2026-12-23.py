"""Omgång 87: felaktiga alternativ i samma kort får var sin förklaring (2026-12-23).

Flera felaktiga alternativ hade ordagrant samma kommentar, så eleven fick inte veta vad som var fel med just sitt val.
Några kopplingsscheman och p-V-diagram beskrivs också så att de går att lösa med skärmläsare.

    python -X utf8 tools/varje-fel-sin-forklaring-2026-12-23.py [--skriv]
"""
import copy
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

# kurs -> kort -> [(alternativets text, ny kommentar)]
KOMM = {
    'fy1': {
        '7.35': [('Aluminium: 900 J/(kg·K)', 'Värdet är ungefär dubbelt så stort som det beräknade, 444 J/(kg·K).'),
                 ('Koppar: 385 J/(kg·K)', 'Skillnaden mot det beräknade värdet 444 J/(kg·K) är 59. För järn är den bara 6.'),
                 ('Bly: 130 J/(kg·K)', 'Värdet är mindre än en tredjedel av det beräknade, 444 J/(kg·K).')],
        '8.382': [('B', 'Amperemetern sitter parallellt med lampan. Den har mycket liten resistans, så nästan all ström går förbi lampan.'),
                  ('C', 'Amperemeterns ena sladd är inte ansluten, så ingen ström går genom mätaren.')],
        '8.383': [('A', 'Voltmetern sitter i serie med motståndet. Den har mycket stor resistans, så strömmen blir nästan noll.'),
                  ('C', 'Voltmeterns ena sladd är inte ansluten. Den måste ha en sladd på varje sida om motståndet.')],
        '8.561': [('6 V', 'Det är källans spänning. Den mäter man mellan A och D, inte mellan B och F.'),
                  ('3 V', 'För att mäta spänningen över ett motstånd måste mätspetsarna sitta på var sin sida om det. B och F sitter på samma sida.'),
                  ('12 V', 'Spänningen kan inte bli större än källans 6 V. Mellan B och F finns dessutom bara ledning.')],
        '9.528': [('uds', r'Laddningen är \(+\tfrac23e-\tfrac13e-\tfrac13e=0\).'), ('uss', r's-kvarken har samma laddning som nedkvarken, så \(+\tfrac23e-\tfrac13e-\tfrac13e=0\).')],
        '8.319': [('Åt höger.', 'Den dras mot båda de positiva laddningarna. Den högra är närmast och drar starkast.'),
                  ('Åt vänster.', 'Den vänstra laddningen är längre bort och drar svagare än den högra.')],
        '4.458': [('Lastbilens kraft på bilen är större än bilens kraft på lastbilen.',
                   'Krafterna är lika stora. Bilen får större acceleration eftersom den har mindre massa.')],
    },
    'fy2': {
        '3.478': [('Den halveras', 'Fler varv ger starkare fält, inte svagare.'),
                  ('Den är oförändrad', 'Varje varv bidrar till fältet. Med fler varv på samma längd blir fältet starkare.')],
        '3.491': [('uppåt', 'Kraften är vinkelrät mot rörelseriktningen.'), ('nedåt', 'Kraften är vinkelrät mot rörelseriktningen.'),
                  ('åt vänster', 'Det är riktningen för en negativ laddning. Jonen är positiv.'),
                  ('in i pappret', 'Kraften är vinkelrät mot magnetfältet.'), ('ut ur pappret', 'Kraften är vinkelrät mot magnetfältet.')],
        '3.498': [('Den blir lika stor', 'Flödesändringen är lika stor, men den sker på halva tiden. Då blir spänningen större.'),
                  ('Den blir hälften så stor', 'Det är tiden som halveras. Halva tiden ger dubbelt så stor spänning.')],
        '3.202': [('Låt fältet minska dubbelt så snabbt.', 'Det ger större inducerad spänning och större ström, men riktningen är densamma.')],
        '4.313': [(r'\(n=3\to2\)', 'Avståndet mellan nivåerna är 1,89 eV, mindre än de 10,2 eV som skiljer nivå 2 från nivå 1.'),
                  (r'\(n=4\to3\)', 'Avståndet mellan nivåerna är bara 0,66 eV. Nivåerna ligger tätare ju högre \\(n\\) är.'),
                  (r'\(n=5\to4\)', 'Avståndet mellan nivåerna är bara 0,31 eV, minst av alternativen.')],
        '5.302': [('Den är exakt konstant', 'Det är massan som är konstant. Volymen växer, så tätheten minskar.'),
                  ('Den ökar', 'Tätheten ökar bara om massan pressas ihop. Här blir volymen större.')],
        '5.370': [('A', 'A är huvudserien, där de flesta stjärnor finns.'),
                  ('B', 'B ligger uppe till höger. Där finns svala men ljusstarka stjärnor, de röda jättarna.'),
                  ('C', 'C ligger högst upp. Där finns de mest ljusstarka stjärnorna, superjättarna.')],
    },
    'ma1': {
        '1.218': [('Ingen lösning.', r'Pröva \(x=0\): båda leden blir 8. Det finns alltså minst en lösning.'),
                  ('Exakt en lösning.', r'Både \(x=0\) och \(x=1\) stämmer, så det finns fler än en lösning.'),
                  ('Exakt två lösningar.', r'Vänsterledet blir \(2x+8\), precis som högerledet. Då stämmer likheten för alla \(x\), inte bara för två.')],
        '4.560': [('Två', r'\(x^2=4\) har två lösningar. Men här är högerledet negativt, och ett tal i kvadrat blir aldrig negativt.'),
                  ('En', r'\(x=-2\) stämmer inte, eftersom \((-2)^2=4\).')],
        '7.28': [(r'\(38{,}4\text{ m}\le P\lt38{,}8\text{ m}\)', 'Undre gränsen är omkretsen med de avrundade måtten. Den verkliga omkretsen kan också vara mindre än 38,4 m.'),
                 (r'\(38{,}0\text{ m}\le P\lt38{,}4\text{ m}\)', 'Övre gränsen är omkretsen med de avrundade måtten. Den verkliga omkretsen kan också vara större än 38,4 m.')],
        '1.1098': [(r'\(\frac{x}{5}\)', r'Bråken har olika nämnare. Skriv först \(\frac{2x}{5}\) som \(\frac{4x}{10}\).'),
                   (r'\(\frac{2x}{50}\)', r'Nämnarna ska inte multipliceras med varandra när bråk subtraheras. Skriv om till tiondelar: \(\frac{4x}{10}-\frac{x}{10}\).')],
        '3.55': [('Ekvationen saknar lösning', r'Multiplicera med 5: \(25\cdot3^x=9\cdot3^x\), alltså \(16\cdot3^x=0\). Men \(3^x\) är alltid positivt.')],
        '7.708': [('30 gånger', r'Volymen blir \(10\cdot10\cdot10\) gånger så stor, inte \(10+10+10\).')],
    },
    'matf1': {
        '2.572': [(r'Om \(n\) är udda så är \(n^2\) jämnt.', r'Påståendet är falskt. Till exempel är 3 udda, och \(3^2=9\) är också udda.'),
                  (r'Om \(n^2\) är udda så är \(n\) jämnt.', r'Påståendet är falskt. Till exempel är \(n^2=9\) udda, men \(n=3\) är inte jämnt.')],
        '2.706': [('Induktion kan inte användas på hästar.', 'Induktion går bra att använda för påståenden om ett antal, även antalet hästar.')],
    },
    'mato1': {
        '3.710': [(r"Lokal maximipunkt, eftersom \(f'\) byter från positivt till negativt.", r"Derivatan är positiv även till höger om \(x=1\), så \(f\) fortsätter att växa."),
                  (r"Lokal minimipunkt, eftersom \(f'\) byter från negativt till positivt.", r"Derivatan är positiv även till vänster om \(x=1\), så \(f\) växer redan före punkten.")],
        '3.809': [('Punkten är ett lokalt maximum.', r'Då skulle \(f\) avta till höger om 1, men derivatan är positiv där.'),
                  ('Punkten är ett lokalt minimum.', r'Då skulle \(f\) avta till vänster om 1, men derivatan är positiv där.')],
    },
}
BYT = {
    'fy1': {
        '8.319': [('0,40 m från vänsterkulan och 0,20 m från högerkulan', '0,40 m från den vänstra laddningen och 0,20 m från den högra'),
                  ('dras åt vänster av den vänstra kulan och åt höger av den högra.', 'dras åt vänster av den vänstra laddningen och åt höger av den högra.'),
                  ('Den högra kulan ligger', 'Den högra laddningen ligger')],
        # facit hänvisade till en våg i ett annat kort
        '4.909': [(r'men \(h=0\) ger Alberts våg som tippar hela vägen.', r'men med \(h=0\) stannar vågen aldrig utan tippar hela vägen.')],
    },
    'fy2': {
        # det ljusaste läget har den minsta magnituden
        '5.486': [('observeras med största apparenta magnituden +16,2.', 'har den apparenta magnituden +16,2 när den är som ljusast.')],
    },
    'mato2': {'3.21': [(r'Bestäm volymen av den kropp som motsvarar området mellan linjerna \(y=2\) och \(y=x\).', 'Bestäm rotationskroppens volym.')]},
    # cosinussatsens produkt 2ab·cos skrivs ut
    'mato1': {
        '3.506': [('Beskriv vilken storhet arean under grafen motsvarar och ange enhet.', 'Vilken storhet motsvarar arean under varje graf? Ange också enheten.')],
        '3.507': [('<p>a) Ange \\(x\\)-värdena där grafen har horisontell tangent.<br>b) Ange var funktionen är växande respektive avtagande.</p>',
                   '<ol type="a"><li>För vilka \\(x\\) har grafen horisontell tangent?</li><li>Var är funktionen växande, och var är den avtagande?</li></ol>')],
        '3.508': [('Läs av deras koordinater', 'Läs av punkternas koordinater')],
        '2.1144': [('<p>Punkten P ligger på grafen där', '<p>I figuren ligger punkten P på grafen där')],
        '4.553': [(r'-24\cos120^\circ', r'-2\cdot3\cdot4\cos120^\circ')],
        '4.557': [(r'-96\cos60^\circ', r'-2\cdot6\cdot8\cos60^\circ')],
        '4.562': [(r'-70\cos120^\circ', r'-2\cdot7\cdot5\cos120^\circ')],
        '4.565': [(r'-176\cos60^\circ', r'-2\cdot8\cdot11\cos60^\circ'), (r'-176\cos120^\circ', r'-2\cdot8\cdot11\cos120^\circ')],
    },
}
# fy1: figurernas beskrivningar i tur och ordning
ETIKETT = {
    '8.382': ['A. Lampan och amperemetern sitter efter varandra i kretsen.', 'B. Amperemeterns sladdar är kopplade till var sin sida om lampan.',
              'C. Amperemetern är kopplad till ena sidan om lampan. Mätarens andra sladd är inte ansluten.'],
    '8.383': ['A. Motståndet och voltmetern sitter efter varandra i kretsen.', 'B. Voltmeterns sladdar är kopplade till var sin sida om motståndet.',
              'C. Voltmetern är kopplad till ena sidan om motståndet. Mätarens andra sladd är inte ansluten.'],
    '6.184': ['p-V-diagram. Vågrät linje vid 3 atm från start vid 300 cm³ till slut vid 100 cm³.'],
    '6.185': ['p-V-diagram. Vågrät linje vid 200 kPa från start vid 300 cm³ till slut vid 100 cm³.'],
    '6.186': ['p-V-diagram. Vågrät linje vid 200 kPa från start vid 3V₀ till slut vid V₀.'],
    '6.187': ['p-V-diagram. Från 1 vid 800 cm³ och 4 atm vågrätt till 2 vid 1600 cm³, sedan lodrätt ned till 3 vid 2 atm.'],
    '3.116': ['Acceleration som funktion av tid. 4 m/s² från 0 till 3 s, 6 m/s² från 3 till 5 s och −9,82 m/s² från 5 till 7 s.'],
}
for _i, _u, _r in [('8.244', '4 Ω och 6 Ω', 's'), ('8.245', '6 Ω och 8 Ω', 'p'), ('8.246', '8 Ω och 10 Ω', 's'), ('8.247', '10 Ω och 12 Ω', 'p'),
                   ('8.248', '12 Ω och 6 Ω', 's'), ('8.249', '8 Ω och 12 Ω', 'p'), ('8.250', '10 Ω och 14 Ω', 'p'), ('8.251', '12 Ω och 16 Ω', 'p')]:
    ETIKETT[_i] = ['Krets med två resistorer, %s, %s med en spänningskälla.' % (_u, 'i serie' if _r == 's' else 'parallellkopplade')]
# frågan började med ”grafen” utan att säga vilken; figuren presenteras först
FIGUR_FORST = {'mato1': ['3.507', '3.508', '3.509', '3.510', '3.511', '3.512', '3.514']}
FIGURTEXT = r'<p>Figuren visar grafen till \(f\).</p>'
GENERELL = {'Kopplingsschema', 'Elektrisk krets', 'p-V-diagram', 'Rörelsediagram'}


def ren(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)).strip().replace('&lt;', r'\lt').replace('&gt;', r'\gt')


def flervalslistor(q):
    return [x['alternativ'] for x in [q, *(q.get('spelDelar') or [])] if x.get('alternativ')]


def byt_strangar(x, a, b):
    if isinstance(x, str):
        return x.replace(a, b)
    if isinstance(x, list):
        return [byt_strangar(v, a, b) for v in x]
    if isinstance(x, dict):
        return {n: byt_strangar(v, a, b) for n, v in x.items()}
    return x


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Strangbyte(kurs)
        for i in sorted({*KOMM.get(kurs, {}), *BYT.get(kurs, {}), *(ETIKETT if kurs == 'fy1' else {}), *FIGUR_FORST.get(kurs, [])}):
            fore = k.kopia(i)
            q = copy.deepcopy(fore)
            for txt, ny in KOMM.get(kurs, {}).get(i, []):
                traff = [a for A in flervalslistor(q) for a in A if ren(a['txt']) == txt]
                if not traff:
                    print('  hittades inte:', kurs, i, txt, [ren(a['txt']) for A in flervalslistor(q) for a in A])
                for a in traff:
                    a['kommentar'] = ny
            for a, b in BYT.get(kurs, {}).get(i, []):
                q = byt_strangar(q, a, b)
            if kurs == 'fy1' and i in ETIKETT:
                nya = iter(ETIKETT[i])
                q['t'] = re.sub(r'aria-label="([^"]*)"', lambda m: 'aria-label="%s"' % next(nya) if m[1] in GENERELL else m[0], q['t'])
            if i in FIGUR_FORST.get(kurs, []) and not q['t'].startswith(FIGURTEXT):
                text, figur = re.fullmatch(r'(.*?)(<span class="fig.*</span>)', q['t'], re.S).groups()
                q['t'] = FIGURTEXT + figur + text
            if q != fore:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
