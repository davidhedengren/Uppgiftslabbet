r"""Kvalitetslyftet omgång 303: ledtrådar i Ma1 som skrev ut hela första räknesteget ("Ta bort 8 först.", "Multiplicera
täljarna 1 och 1 ...") frågar nu efter steget. I fysiken räknar facit med samma siffror som deluppgiften ger.

    python -X utf8 tools/ledtradar-som-fragar-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

FORKORTA = 'Vad blir den nya täljaren och den nya nämnaren? Vilket är det största talet som delar båda?'
RADER = {
    'ma1': {
        '0.1283': [('Multiplicera täljarna 9 och 5 och nämnarna 5 och 3. Går svaret att förkorta?', FORKORTA)],
        '1.1059': [(r'Ta bort \(2x\) från båda leden. Hur många \(x\) blir kvar i vänsterledet?', r'I vilket led finns det flest \(x\)? Hur många \(x\) skiljer det mellan leden?')],
        '1.1063': [(r'Ta bort \(x\) från båda leden först. Vad står kvar i högerledet?', r'Hur samlar du \(x\)-termerna i vänsterledet? Vad står då kvar i högerledet?')],
        '1.1623': [(r'Ta bort 8 först. Vilket tecken har talet framför \(x\)?', r'Vad måste \(-2x\) vara för att vänsterledet ska bli 20? Vilket tecken får \(x\)?')],
        '1.1624': [('Ta bort 3 från båda leden. Blir högerledet positivt eller negativt?', r'Hur får du \(5x\) ensamt? Blir högerledet då positivt eller negativt?')],
        '1.1626': [(r'Ta bort 3 från båda leden. Vad är \(x\) om en fjärdedel av \(x\) är 4?', r'Vad måste \(\dfrac{x}{4}\) vara för att summan ska bli 7? Hur stort är då hela \(x\)?'),
                   (r'Ta bort \(-1\) först. Vad blir \(2x\) när nämnaren 5 tas bort?', r'Vad måste \(\dfrac{2x}{5}\) vara för att vänsterledet ska bli 7? Hur blir du sedan av med nämnaren?')],
        '1.1627': [(r'Ta bort 10 från båda leden. Vad händer när du delar med \(-3\)?', r'Hur får du \(-3x\) ensamt? Vilket tecken får kvoten av två negativa tal?')],
        '1.1628': [(r'Dela med 7. Vilket tecken får kvoten när \(-35\) delas med 7?', r'Vilken räkneoperation tar bort sjuan framför \(x\)? Vilket tecken får svaret?'),
                   (r'Lägg till 4 i båda leden. Om en sjättedel av \(x\) är 3, vad är \(x\)?', r'Vad måste \(\dfrac{x}{6}\) vara för att vänsterledet ska bli \(-1\)? Hur stort är då hela \(x\)?'),
                   (r'Ta bort 11 först. Hur blir du sedan av med \(-\dfrac34\)?', r'Hur mycket ska dras från 11 för att det ska bli 2? Hur får du sedan fram \(x\) ur \(\dfrac{3x}{4}\)?')],
        '1.1631': [(r'Ta bort \(3x\) från båda leden. Vad gör du sedan med \(-4\)?', r'I vilket led ska \(x\)-termerna samlas? Vad gör du sedan med \(-4\)?')],
        '1.1632': [(r'Ta bort \(x\) från båda leden först. Hur många \(x\) blir kvar?', r'Finns det fler \(x\) i det ena ledet? Hur kan du få \(x\) i bara ett led?')],
        '1.1634': [(r'Ta bort \(4x\) från båda leden. Vad gör du sedan med \(-7\)?', r'Hur får du \(x\)-termerna i samma led? Vad gör du sedan med \(-7\)?')],
        '1.1727': [(r'Ta bort 6 från båda leden. Vad är \(x\) om \(-x=3\)?', r'Vad måste \(-x\) vara för att vänsterledet ska bli 9? Vilket tecken har då \(x\)?')],
        '1.1763': [(r'Ta bort 2 först. Om en femtedel av \(x\) är 4, hur stort är då \(x\)?', r'Vad måste \(\dfrac{x}{5}\) vara för att summan ska bli 6? Hur stort är då hela \(x\)?')],
    },
    'fy1': {
        '4.596': [('2,269 m/s²', '2,27 m/s²')],
        '5.118': [(r'\cdot1{,}5+0', r'\cdot1{,}50+0'), (r'\cdot1{,}5}{', r'\cdot1{,}50}{'), (r'\cdot1{,}5^2', r'\cdot1{,}50^2')],
        '8.28': [('0,701 Ω', '0,70 Ω')],
        '8.58': [(r'q^2=2{,}00\cdot', r'q^2=2{,}0\cdot')],
        '8.104': [(r'3{,}20\cdot', r'3{,}2\cdot')],
        '8.406': [(r'{5{,}0+0{,}080}', r'{5{,}00+0{,}080}'), (r'U=5{,}0\cdot', r'U=5{,}00\cdot'), (r'\frac{U}{5{,}0}', r'\frac{U}{5{,}00}'), (r'\frac U5+35', r'\frac{U}{5{,}00}+35')],
        '6.512': [('4,280 m/s²', '4,28 m/s²')],
    },
}
# En egen ledtråd för varje deluppgift.
BRAK = {
    '0.1278': ('Hur får du den nya täljaren ur de två täljarna? Gör du likadant med nämnarna?',
               'Vad blir täljaren när båda täljarna är 1? Hur får du nämnaren?',
               'Vilka två tal ger den nya täljaren? Vilka två tal ger den nya nämnaren?'),
    '0.1279': ('Vad blir täljarna gånger varandra? Har svarets täljare och nämnare någon gemensam delare?',
               'Vad blir den nya täljaren och den nya nämnaren? Hur många gånger får täljaren plats i nämnaren?',
               'Vad blir täljaren och nämnaren i svaret? Är båda jämna?'),
    '0.1280': ('Vad blir den nya täljaren och den nya nämnaren? Hur stor del av nämnaren är täljaren?',
               'Vad blir täljarna gånger varandra? Vad blir nämnarna gånger varandra? Vilket är det största talet som delar båda?',
               'Vilket bråk får du när du har multiplicerat? Vilket är det största talet som delar både täljaren och nämnaren?'),
    '0.1281': ('Vad blir täljaren och nämnaren i svaret? Vilket tal kan du sedan förkorta med?',
               'Hur räknar du ut täljaren och nämnaren i svaret? Finns det ett tal som går jämnt upp i båda?',
               'Vilken produkt ger täljaren och vilken ger nämnaren? Hur kan bråket sedan förkortas?'),
}


def brak(q, texter):
    hela = ''.join(f'<p><strong>{d["etikett"]}</strong> {t}</p>' for d, t in zip(q['spelDelar'], texter))
    if q['ledtrad'] == hela:
        return False
    q['ledtrad'] = hela
    for d, t in zip(q['spelDelar'], texter, strict=True):
        d['ledtrad'] = f'<p>{t}</p>'
    return True


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ny = ersatt(q, par)
            if id_ == '8.28' and q['spelDelar'][2]['rättSvar'] != 2.1:
                q['spelDelar'][2]['rättSvar'] = 2.1
                ny = True
            if ny:
                k.byt(q)
        if kurs == 'ma1':
            for id_, text in BRAK.items():
                q = k.kopia(id_)
                if brak(q, text):
                    k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
