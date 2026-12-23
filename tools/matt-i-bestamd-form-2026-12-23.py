# -*- coding: utf-8 -*-
r"""Omgång 119: mått skrivs i bestämd form före värdet: "arean 4", "radien 5", "amplituden 3".

Banken skriver "en rektangel har bredden 4 cm och längden 6 cm". Några kort sa "har area 4" eller "med bas 2 och höjd 3".
Dessutom ersätts "det efterfrågade", "lösas ut med avseende på" och några andra stela formuleringar (EXTRA).

Ledtråden i Matf1 4.319 ändras även i tools/ledtradar-matf1-fragor-formel-2026-12-22.txt.

Kör:  python -X utf8 tools/matt-i-bestamd-form-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
FORM = {'radie': 'radien', 'toppradie': 'toppradien', 'bas': 'basen', 'höjd': 'höjden', 'area': 'arean', 'volym': 'volymen', 'bredd': 'bredden', 'längd': 'längden',
        'amplitud': 'amplituden', 'period': 'perioden', 'medellinje': 'medellinjen', 'absolutbelopp': 'absolutbeloppet', 'argument': 'argumentet',
        'medelpunkt': 'medelpunkten', 'summa': 'summan', 'medelvärde': 'medelvärdet', 'fart': 'farten', 'effekt': 'effekten'}
MATT = re.compile(r'(?<!\w)((?:med|har|och) )(%s)(?= (?:\\\(|\d))' % '|'.join(FORM))
# Talbaser ("med bas 60"), och kort där måttet följer efter "elektronens" eller "samma" eller står i en uppräkning ("Bas x och höjd 36 − x").
UNDANTAG = {'ma1': {'0.1027', '6.409', '6.410'}, 'fy1': {'2.46', '8.935'}, 'fy2': {'3.615', '3.633'}, 'mato1': {'3.437'}, 'mato2': {'1.482', '1.484', '4.577'}}
EXTRA = {
    'fy1': {
        '2.28': [('passar med den efterfrågade densitetsenheten', 'passar ihop med densitetsenheten g/cm³')],
        '2.58': [('i den efterfrågade enheten', 'i den nya enheten')],
        '3.21': [('Här efterfrågas hela ljudsträckan, både ned och upp.', 'Ljudets sträcka är hela vägen, både ned och upp.')],
        '3.222': [('är fortfarande i luften vid den efterfrågade tidpunkten.', 'är i luften hela tiden.')],
        '3.261': [('Gångsträckan är större, men den efterfrågas inte.', 'Gångsträckan är 40 m, men frågan gäller förflyttningen.')],
        '5.209': [('Vilken krafts arbete efterfrågas?', 'Vilken kraft ska du beräkna arbetet för?')],
        '5.234': [('Vilken krafts arbete efterfrågas, och åt vilket håll verkar den?', 'Vilken kraft ska du beräkna arbetet för, och åt vilket håll verkar den?')],
        '7.226': [('Här är det strömningen som efterfrågas.', 'Frågan gäller strömningen.')],
        '8.214': [('eftersom det är värmen inne i batteriet som efterfrågas', 'eftersom frågan gäller värmen inne i batteriet')],
        '8.231': [('Vilken resistans hör sedan till den efterfrågade effekten?', 'Vilken av dem hör till värmetrådens effekt?')],
        '8.404': [('eftersom det är batteriets värmeeffekt som efterfrågas', 'eftersom frågan gäller batteriets värmeeffekt')],
    },
    'ma1': {
        '1.167': [('Formeln \\(y=ax+b\\), där \\(a\\ne0\\), ska lösas ut med avseende på \\(x\\). Albin påstår att lösningen är',
                   'Albin ska lösa ut \\(x\\) ur formeln \\(y=ax+b\\), där \\(a\\ne0\\). Albin får')],
        '1.1647': [('<p class="facit-rubrik">Samla \\(x^{2}\\)-termerna: \\(2x^{2}+x^{2}=3x^{2}\\) och \\(x\\)-termerna</p><div class="facit-matte">',
                    '<p class="facit-rubrik">Samla \\(x^{2}\\)-termerna för sig och \\(x\\)-termerna för sig</p><div class="facit-matte">\\[2x^{2}+x^{2}=3x^{2}\\]</div><div class="facit-matte">')],
        '5.510': [('säger inget om ifall kaffet är orsaken', 'visar inte om kaffet är orsaken')],
    },
    'fy2': {'6.49': [('Den efterfrågade klassiska modellen: ', 'Klassisk rörelseenergi: ')]},
    'matf1': {
        '3.125': [('Eftersom en primitiv funktion efterfrågas kan vi välja', 'Det räcker med en primitiv funktion, så vi kan välja')],
        '3.135': [('Frågan efterfrågar en primitiv funktion. Vi väljer', 'Det räcker med en, så vi väljer')],
        '3.312': [('Skriv linjen på den efterfrågade formen', 'Skriv den linjära approximationen')],
        '4.319': [('Vilken av lösningarna efterfrågas?', 'Vilken av lösningarna är positiv?')],
        '4.72': [('vilket ger den efterfrågade familjen', 'vilket är den givna lösningsfamiljen')],
        '4.516': [('Beräkna det efterfrågade värdet', 'Sätt in \\(t=4\\)')]},
    'mato1': {
        '1.149': [('de två efterfrågade polynomvärdena', 'de två polynomvärdena')],
        '2.740': [('lika med den efterfrågade lutningen', 'lika med den lutningen')],
        '2.782': [('Frågan efterfrågar hur stor minskningen är', 'Frågan gäller hur stor minskningen är')],
        '3.1243': [('men den efterfrågade ökningen är 2', 'men ökningen är bara 2')],
        '4.43': [('Ingen hypotenusa är känd eller efterfrågad.', 'Hypotenusan är varken känd eller sökt.')],
        '3.173': [('har kvadratisk botten och volymen 108 dm³. Bestäm bottenkant och höjd så att materialåtgången blir minimal.',
                   'har kvadratisk botten och volymen 108 dm³. Vilka mått ska lådan ha för att materialåtgången ska bli så liten som möjligt?')],
        '3.172': [('hur total sträcka ska fås', 'hur man beräknar den totala sträckan')],
        '3.1601': [('en triangel under axeln med bas och höjden 2', 'en triangel under axeln med basen 2 och höjden 2'),
                   ('har både bas och höjden \\(a-2\\)', 'har basen \\(a-2\\) och höjden \\(a-2\\)')],
    },
    'mato2': {'1.153': [('amplituden 2, medellinje', 'amplituden 2, medellinjen')], '1.520': [('amplituden 5, medellinje 2, period ', 'amplituden 5, medellinjen 2, perioden ')],
              '1.545': [('perioden 4, medellinje', 'perioden 4, medellinjen')],
              '2.236': [('Förklara varför dessa asymptoter fås.', 'Förklara varför grafen har just de asymptoterna.')]},
}
FALT = ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'txt', 'kommentar', 'rättSvar')


def matt(h):
    bitar = re.split(r'(<svg[\s\S]*?</svg>|<[a-zA-Z/][^>]*>)', h)
    for i in range(0, len(bitar), 2):
        bitar[i] = MATT.sub(lambda m: m[1] + FORM[m[2]], bitar[i])
    return ''.join(bitar)


def ga(o, f, nyckel=None):
    if isinstance(o, str):
        return f(o) if nyckel in FALT else o
    if isinstance(o, list):
        return [ga(x, f, nyckel) for x in o]
    return {k: ga(v, f, k) for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in k.Q:
            q = k.kopia(uid)
            if uid not in UNDANTAG.get(kurs, ()):
                q = ga(q, matt)
            lista, sedda = EXTRA.get(kurs, {}).get(uid, []), set()

            def byt(h):
                for a, b in lista:
                    if a in h or b in h:
                        sedda.add(a)
                        h = h if b in h else h.replace(a, b)
                return h
            if lista:
                q = ga(q, byt)
                assert len(sedda) == len(lista), (uid, [a for a, _ in lista if a not in sedda])
            if q != k.Q[uid]:
                k.byt(q)
        print(kurs, end=': ')
        print(*k.spara(SKRIV))
    fil = Path(__file__).parent / 'ledtradar-matf1-fragor-formel-2026-12-22.txt'
    text = fil.read_bytes().decode('utf-8')
    ny = text.replace(*EXTRA['matf1']['4.319'][0])
    if ny != text and SKRIV:
        fil.write_bytes(ny.encode('utf-8'))
