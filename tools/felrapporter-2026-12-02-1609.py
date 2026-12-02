"""Felrapporter Uppgiftslabbet 2026-12-02 16:09: Ma3 1.28 och AI 0.01 (”Konstigt eller otydligt formulerad”).

Läraren: byt ”ange vilka x-värden som måste uteslutas” mot ”Ange för vilka x uttrycket inte är definierat.” och ändra
liknande formuleringar på samma sätt. Byten görs som delsträngar i uppgiftens egen text i bankfilen, så att formatet
bevaras. Svar, nivåer och matematik är oförändrade. Idempotent.
  python tools/felrapporter-2026-12-02-1609.py [--skriv]
"""
import json
import os
import re
import sys

UL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FOR = r'Ange för vilka \(x\) uttrycket inte är definierat.'
E1, E2 = 'uttrycket är inte definierat för x =', 'Uttrycket är inte definierat för x ='
SLUT = '</p><p>' + FOR + '</p>'


def efter(rubrik_gammal, rubrik_ny, formel):
    """Flytta frågan om definitionen till en egen mening efter uttrycket."""
    return (f'<p>{rubrik_gammal}:</p><p>{formel}</p>', f'<p>{rubrik_ny}:</p><p>{formel}{SLUT}')


ETIKETT = [('"förbjudna x-värden"', f'"{E1}"'), ('"förbjudet x-värde"', f'"{E1}"'),
           ('"Förbjudna x-värden"', f'"{E2}"'), ('"Förbjudet x-värde"', f'"{E2}"')]
LANGT, KORT = 'Förenkla uttrycket så långt som möjligt', 'Förenkla uttrycket'
MATO1 = {
    '1.03': [(r'a) Bestäm de värden på \(x\) som inte tillhör definitionsmängden.', r'a) Ange för vilka \(x\) uttrycket inte är definierat.'),
             ('b) Förklara varför dessa värden måste uteslutas även om uttrycket senare kan förkortas.',
              'b) Förklara varför uttrycket inte är definierat för dessa värden, även om det kan förkortas.'),
             (r'Därför är \(x=-3\) förbjudet, även', r'Därför är uttrycket inte definierat för \(x=-3\), även')],
    '1.08': [efter(r'Förkorta så långt som möjligt och ange samtidigt vilka värden på \(x\) som inte är tillåtna i det ursprungliga uttrycket',
                   'Förkorta uttrycket så långt som möjligt', r'\[\frac{x^2-9}{x^2+5x+6}.\]'),
             ('Förbjudna värden: där originalets nämnare är noll', 'Uttrycket är inte definierat där originalets nämnare är noll')],
    '1.18': [efter(r'Förenkla uttrycket så långt som möjligt och ange alla värden på \(x\) som måste uteslutas', LANGT,
                   r'\[\frac{x^2-4}{x^2-x-2}\div\frac{x+2}{x-1}.\]'),
             ('Förbjudna värden: alla nämnare i originalet', 'Uttrycket är inte definierat där någon nämnare i originalet är noll')],
    '1.23': [(r'gör originalets nämnare noll och måste uteslutas.', r'gör originalets nämnare noll, så uttrycket är inte definierat där.')],
    '1.28': [(r'Man får inte dela med 0, så \(x=0\) måste uteslutas.', r'Man får inte dela med 0, så uttrycket är inte definierat för \(x=0\).')],
    '1.33': [('Uteslut nollstället till originalets nämnare', 'Uttrycket är inte definierat där originalets nämnare är noll')],
    '1.38': [],
    '1.43': [('Förbjudna värden från originalets nämnare', 'Uttrycket är inte definierat där originalets nämnare är noll')],
    '1.48': [(r'Förbjudna värden: nämnaren \(x+1\) och divisorn får inte vara noll', r'Nämnaren \(x+1\) och divisorn får inte vara noll')],
    '1.53': [],
    '1.102': [(r'Förbjudet värde: originalets nämnare \(x-4=0\)', r'Uttrycket är inte definierat när \(x-4=0\)'), ('; förbjudet värde ', '; inte definierat för ')],
    '1.105': [(r'Förbjudet värde: \(x+2=0\)', r'Uttrycket är inte definierat när \(x+2=0\)'), ('; förbjudet värde ', '; inte definierat för ')],
    '1.108': [(r'\(x=0\) är inte tillåtet.', r'Uttrycket är inte definierat för \(x=0\).'), ('; förbjudet värde ', '; inte definierat för ')],
    '1.111': [(r'Förbjudna värden: originalets nämnare \(x(x+1)=0\)', r'Uttrycket är inte definierat när \(x(x+1)=0\)'),
              ('; förbjudna värden ', '; inte definierat för ')],
    '1.114': [('Förbjudet värde ur originalets nämnare', 'Uttrycket är inte definierat där originalets nämnare är noll'),
              ('; förbjudet värde ', '; inte definierat för ')],
    '1.117': [('; förbjudna värden ', '; inte definierat för ')],
    '1.135': [('<p>Förenkla ', '<p>Förenkla '), (' och ange alla x-värden som inte ingår i definitionsmängden.</p>', SLUT),
              ('; förbjudna värden ', '; inte definierat för ')],
    '1.205': [('Ange också samtliga förbjudna värden i originaluttrycket.', FOR),
              ('Förbjudna värden: nämnarna och divisorns täljare', 'Nämnarna och divisorns täljare får inte vara noll'),
              ('; förbjudna värden ', '; inte definierat för ')],
    '1.209': [efter('Förkorta och ange förbjudna värden', 'Förkorta uttrycket', r'\[\frac{x^2-16}{x^2-3x-4}.\]'),
              ('Förbjudna värden ur originalets nämnare', 'Uttrycket är inte definierat där originalets nämnare är noll')],
    '1.211': [('Ange alla x-värden som inte ingår i definitionsmängden.', FOR)],
    '1.254': [(r'Ange även vilket \(x\)-värde som inte tillhör uttryckets definitionsmängd.', r'Ange även för vilket \(x\) uttrycket inte är definierat.'),
              (r'Det förbjudna värdet är \(x=1\).', r'Uttrycket är inte definierat för \(x=1\).')],
    '1.255': [(r'Ange även vilket \(x\)-värde som inte tillhör uttryckets definitionsmängd.', r'Ange även för vilket \(x\) uttrycket inte är definierat.'),
              (r'Det förbjudna värdet är \(x=-3\).', r'Uttrycket är inte definierat för \(x=-3\).')],
    '1.287': [efter('Förkorta och ange det förbjudna värdet', 'Förkorta uttrycket', r'\[\frac{x^2-16}{x-4}.\]'),
              ('Börja med nämnaren: vilket x är förbjudet?', 'Börja med nämnaren: när är den noll?')],
    '1.405': [(r'Vilka x-värden måste uteslutas ur definitionsmängden för \(R(x)=\frac{x+1}{x^2-9}\)?', r'För vilka \(x\) är \(R(x)=\frac{x+1}{x^2-9}\) inte definierat?'),
              ('så två värden måste uteslutas.', 'så uttrycket är inte definierat för två värden.')],
    '1.406': [('Vilka värden måste ändå uteslutas från det ursprungliga uttryckets definitionsmängd?', r'För vilka \(x\) är det ursprungliga uttrycket inte definierat?')],
    '1.420': [efter(r'Förenkla uttrycket och ange samtidigt vilka \(x\)-värden som inte är tillåtna', KORT, r'\[\frac{x^2-4}{x^2-x-2}.\]'),
              ('Bestäm förbjudna värden innan du förkortar.', 'Bestäm var uttrycket inte är definierat innan du förkortar.')],
    '1.425': [('Uteslutna värden och deras summa', 'Värdena där uttrycket inte är definierat, och deras summa')],
    '1.426': [('Uteslutna värden och summan', 'Värdena där uttrycket inte är definierat, och deras summa')],
    '1.427': [('Uteslutna värden och summan', 'Värdena där uttrycket inte är definierat, och deras summa')],
    '1.439': [], '1.442': [],
    '1.440': [('Förbjudna värden: originalets nämnare är noll', 'Uttrycket är inte definierat där originalets nämnare är noll'), ('; förbjudna värden ', '; inte definierat för ')],
    '1.465': [(r'Förbjudet värde: originalets nämnare \(2x-6=0\)', r'Uttrycket är inte definierat när \(2x-6=0\)'), ('; förbjudet värde ', '; inte definierat för ')],
    '1.466': [(r'<p>För det rationella uttrycket</p>', r'<p>För vilket \(x\) är det rationella uttrycket</p>'),
              ('<p>finns ett x-värde som inte är tillåtet. Bestäm detta värde.</p>', '<p>inte definierat?</p>')],
    '1.467': [('Förbjudna värden ur originalets nämnare', 'Uttrycket är inte definierat där originalets nämnare är noll'), ('; förbjudna värden ', '; inte definierat för ')],
    '1.468': [('Vilka x-värden är ändå förbjudna eftersom de gjorde <em>originalets</em> nämnare noll?', r'För vilka \(x\) är det ursprungliga uttrycket inte definierat?')],
    '1.501': [(r'Hur många reella x-värden måste uteslutas ur definitionsmängden för \(R(x)=\frac{x+2}{x^2+1}\)?',
               r'För hur många reella \(x\) är \(R(x)=\frac{x+2}{x^2+1}\) inte definierat?'),
              ('Inget reellt x behöver uteslutas.', 'Uttrycket är definierat för alla reella x.')],
    '1.502': [(r' och ange samtidigt vilket x-värde som inte är tillåtet i det ursprungliga uttrycket.</p>', r'. Ange också för vilket \(x\) uttrycket inte är definierat.</p>'),
              ('b) Förbjudet x-värde', r'b) \(x\)-värde där uttrycket inte är definierat'),
              ('Ett värde som gjorde den ursprungliga nämnaren noll förblir förbjudet.', 'Uttrycket är fortfarande inte definierat där den ursprungliga nämnaren är noll.')],
    '1.965': [('Förbjudet värde i originaluttrycket', 'Var uttrycket inte är definierat'), (r', och \(x=-5\) är inte tillåtet.', r'; inte definierat för \(x=-5\).')],
    '1.966': [('Förbjudna värden i originaluttrycket', 'Var uttrycket inte är definierat'), ('Värdet 2 är förbjudet fast faktorn försvann.', 'Det gäller även 2, fast faktorn försvann.'),
              (r', och \(x=\pm2\) är inte tillåtna.', r'; inte definierat för \(x=\pm2\).')],
    '1.969': [('Förbjudna värden i originaluttrycket', 'Var uttrycket inte är definierat'), (r', och \(x=\pm3\) är inte tillåtna.', r'; inte definierat för \(x=\pm3\).')],
    '1.1048': [(r'Vilka \(x\)-värden måste uteslutas ur definitionsmängden?', r'För vilka \(x\) är uttrycket inte definierat?')],
    '1.1051': [(r'Vilka \(x\)-värden måste uteslutas ur definitionsmängden?', r'För vilka \(x\) är uttrycket inte definierat?')],
}
for _i in ('1.73', '1.78'):
    MATO1[_i] = [(r'Förklara varför \(v=0\) inte är tillåtet i modellen.', r'Förklara varför \(T(v)\) inte är definierat för \(v=0\).')]
for _i in ('1.424', '1.425', '1.426', '1.427', '1.428'):
    MATO1.setdefault(_i, []).append(('som måste uteslutas ur definitionsmängden.', 'för vilka uttrycket inte är definierat.'))
for _i in ('1.43', '1.48', '1.53'):
    MATO1[_i].append(('Ange också vilka värden som inte är tillåtna i det ursprungliga uttrycket.', FOR))
# ”Förenkla uttrycket och ange …:” följt av ett uttryck i eget stycke. Frågan hamnar efter uttrycket.
MALL = re.compile(r'<p>Förenkla uttrycket( så långt som möjligt)? och ange (?:vilka x-värden som måste uteslutas|de värden på \\\\\(x\\\\\) som inte är '
                  r'tillåtna i originaluttrycket|vilket värde på \\\\\(x\\\\\) som inte är tillåtet i originaluttrycket|vilka (?:värden på \\\\\(x\\\\\)|x-värden) '
                  r'som inte är tillåtna i originaluttrycket):</p><p>(\\\\\[.*?\\\\\])</p>')
MALL_ID = '1.23 1.28 1.33 1.38 1.102 1.105 1.108 1.111 1.114 1.117 1.439 1.440 1.442 1.465 1.467 1.965 1.966 1.969'.split()
BANKER = {
    'uppgiftermato1.js': MATO1,
    'uppgiftermato2.js': {
        '1.251': [(r'Ange vilka \(x\) som måste uteslutas och förklara varför.', r'Ange för vilka \(x\) uttrycket inte är definierat och förklara varför.')],
        '2.732': [('så långt som möjligt och ange vilka x-värden som måste uteslutas.', r'så långt som möjligt. Ange för vilka \(x\) uttrycket inte är definierat.')]},
    'uppgifterma1.js': {
        '1.28': [(r'c) Ange också vilka \(x\)-värden som måste undantas.', r'c) Ange för vilka \(x\) kvoten \(A/B\) inte är definierad.')]},
    'uppgifterai.js': {
        '0.01': [('Vilken beskrivning är en algoritm?', 'Vilken av beskrivningarna är en algoritm?')]},
}


def j(x):
    return json.dumps(x, ensure_ascii=False)[1:-1]


def main():
    for fil, byten in BANKER.items():
        p = os.path.join(UL, fil)
        with open(p, encoding='utf-8', newline='') as fh:
            src = fh.read()
        dec, i, spann = json.JSONDecoder(), src.index('[') + 1, {}
        while True:
            while src[i] in ' \t\r\n,':
                i += 1
            if src[i] == ']':
                break
            o, slut = dec.raw_decode(src, i)
            spann[o['id']] = (i, slut)
            i = slut
        n = 0
        for id_ in sorted(byten, key=lambda x: -spann[x][0]):
            a, b = spann[id_]
            t0 = t = src[a:b]
            for gammal, ny in byten[id_]:
                g, y = j(gammal), j(ny)
                if y in t and (g not in t or g in y):
                    continue
                assert g in t, (fil, id_, gammal[:80])
                t = t.replace(g, y)
            if fil == 'uppgiftermato1.js' and id_ in MALL_ID:
                t = MALL.sub(lambda m: f'<p>Förenkla uttrycket{m[1] or ""}:</p><p>{m[2]}{j(SLUT)}', t)
                assert j(FOR) in t, (id_, 'mallen')
            for g, y in ETIKETT:
                if fil in ('uppgiftermato1.js', 'uppgiftermato2.js'):
                    t = t.replace(g, y)
            if t != t0:
                f, e = json.loads(t0), json.loads(t)
                assert f.get('rättSvar') == e.get('rättSvar') and f.keys() == e.keys(), id_
                src = src[:a] + t + src[b:]
                n += 1
        print(fil, n, 'uppgifter ändrade')
        if '--skriv' in sys.argv and n:
            with open(p, 'w', encoding='utf-8', newline='') as fh:
                fh.write(src)


if __name__ == '__main__':
    main()
