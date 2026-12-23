# -*- coding: utf-8 -*-
r"""Omgång 123: andra sammanhang i stället för ännu en hage mot en vägg, och några rättelser.

1. Ma3c hade ett fyrtiotal uppgifter om hagar och stängsel. Fyra av dem frågade efter största arean med 40 m
   stängsel mot en vägg (200 m²). Tio kort har fått andra sammanhang: badplats, konsert, museum, uteservering,
   isbana, parkering, fönster, mässa, loppis och ombyggnad. Metoden och nivån är desamma. Fyra av korten har
   också fått nya tal (3.1065, 3.1265, 3.1458 och 2.1915).
2. Ma3c 3.1065 hade enheten m vid en area, så "200 m²" underkändes. Nu är enheten m².
3. "Hagans" heter "hagens".
4. Samma symbol i rubrik och uträkning (Fy1 4.434, 4.436), samma ord för föremålet (Fy2 3.421) och variabler
   satta som matematik i rubriker.
5. Frågor som inte var hela meningar (Matf1 1.758, 1.760, Ma4 2.187, 2.199).
6. Matf1 1.98 och 2.28: svaret är en mängd, så "{-2,2}" och "{1,5,7,35}" godkänns också.

Kör:  python -X utf8 tools/nya-sammanhang-hagar-2026-12-23.py [--skriv]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
TEXT = {
    'fy1': {
        '4.434': [(r'\[N=70(', r'\[F=70(')],
        '4.436': [(r'\[N=80(', r'\[F=80(')],
        '4.254': [(r'>g förkortas i \(', r'>\(g\) förkortas i \(')],
        '4.640': [('störst vid a uppåt', r'störst när \(a\) är riktad uppåt'), ('minst vid a nedåt', r'minst när \(a\) är riktad nedåt')],
        '4.812': [('med månens g<', r'med månens \(g\)<')],
        '5.852': [('Impulsen är 18 N·s.', 'Impulsen är 18 Ns.')],
        '9.46': [(r'</strong> \(4{,}28\cdot10^{9}\) kg.', r'</strong> \(4{,}28\cdot10^{9}\) kg/s.')],
    },
    'fy2': {
        '3.421': [('Ledaren är vinkelrät mot fältet, men hastigheten bildar vinkeln 30° med fältets riktning.</p><p>Staven är också vinkelrät mot rörelseriktningen. Hur stor',
                   'Ledaren är vinkelrät mot både fältet och rörelseriktningen, men hastigheten bildar vinkeln 30° med fältets riktning.</p><p>Hur stor'),
                  ('aria-label="Staven är vinkelrät', 'aria-label="Ledaren är vinkelrät'), ('Staven ses från', 'Ledaren ses från')],
        **{i: [('(r i pc', r'(\(r\) i pc')] for i in ('5.346', '5.347', '5.348', '5.353', '5.354', '5.431', '5.432', '5.441')},
    },
    'matf1': {
        '4.09': [('utan x-termen', r'utan \(x\)-termen')],
        '1.758': [(r'Konstanten \(p\neq0\). Bestäm', r'För konstanten \(p\) gäller att \(p\neq0\). Bestäm')],
        '1.760': [(r'<p>Konstanten \(b\neq0\).</p>', r'<p>För konstanten \(b\) gäller att \(b\neq0\).</p>')],
    },
    'mato2': {
        '1.201': [('>sin x = ½ i första', r'>\(\sin x=\frac12\) i första')],
        '1.290': [('>cos x = ½ i första', r'>\(\cos x=\frac12\) i första')],
        '2.187': [(r'<p>När radien är 6,0 km:</p><p>a) Bestäm \(\dfrac{dA}{dr}\),<br>', r'<p>Undersök ögonblicket då radien är 6,0 km.</p><p>a) Bestäm \(\dfrac{dA}{dr}\).<br>')],
        '2.199': [(r'<p>Funktionen \(f(x)=2x+\frac{18}{x}\), \(x&gt;0\).</p><p>Bestäm funktionens minsta värde.</p>',
                   r'<p>Bestäm det minsta värdet av \(f(x)=2x+\dfrac{18}{x}\) för \(x&gt;0\).</p>')],
        '2.197': [(r'\[\frac{\frac1x\cdot(x+1)-\ln x\cdot1}{(x+1)^2}=\frac{\frac{x+1}{x}-\ln x}{(x+1)^2}\]</div></li>',
                   r'\[\frac{\frac1x\cdot(x+1)-\ln x\cdot1}{(x+1)^2}=\frac{\frac{x+1}{x}-\ln x}{(x+1)^2}\]</div></li><li><p class="facit-rubrik">Förläng med \(x\) så att bråket i täljaren försvinner</p><div class="facit-matte">\[\frac{x\left(\frac{x+1}{x}-\ln x\right)}{x(x+1)^2}=\frac{x+1-x\ln x}{x(x+1)^2}\]</div></li>'),
                  (r'</strong> \(\frac{\frac{x+1}{x}-\ln x}{(x+1)^2}\).', r'</strong> \(\frac{x+1-x\ln x}{x(x+1)^2}\).')],
    },
    'mato1': {
        '1.877': [('>Kalla talet i rutan a och', r'>Kalla talet i rutan \(a\) och')],
        '2.41': [('Ändringen i f delat', r'Ändringen i \(f\) delat')],
        '2.1179': [('Ändringen i f och', r'Ändringen i \(f\) och'), ('Dela ändringen i f med', r'Dela ändringen i \(f\) med')],
        '2.108': [('En horisontell tangent har ekvationen y = funktionsvärdet', r'Horisontell tangent: \(y=f(1)\)')],
        '2.1213': [('till talet P<', r'till talet \(P\)<')],
        '2.1122': [('>Halveringstiden T: hälften kvar', r'>Efter halveringstiden \(T\) är hälften kvar')],
        '1.1262': [('</strong> Vinsten är 105 000 kr.', '</strong> Vinsten är 105 tusen kronor, det vill säga 105 000 kr.')],
        '3.145': [('hagans', 'hagens')],
        '3.303': [('hagans', 'hagens')],
        '3.567': [('aria-label="Rektangulär hage mot en vägg"', 'aria-label="Rektangulär hundrastgård mot en mur. Sidorna ut från muren är x och sidan längs muren är 90 minus 2x."')],
        '3.343': [('Ett rektangulärt område delas i tre lika stora fack med två inre stängsel. Totalt finns 54 m stängsel.',
                   'Ett rektangulärt fönster delas i tre lika stora rutor med två spröjsar. Till ramen och spröjsarna behövs totalt 54 dm list.'),
                  (r'Låt \(x\) vara fackens höjd och \(y\) hela rektangelns bredd.', r'Låt \(x\) vara fönstrets höjd och \(y\) fönstrets bredd i decimeter.'),
                  ('Vilket villkor beskriver stängsellängden?', 'Vilket villkor beskriver listens längd?'),
                  ('aria-label="Rektangulärt område med inre skiljestängsel"', 'aria-label="Rektangulärt fönster med höjden x och bredden y. Två spröjsar delar fönstret i tre lika stora rutor."'),
                  ('>totalt 54 m stängsel<', '>totalt 54 dm list<'),
                  ('Hur många stängselsträckor har', 'Hur många av listens delar har'),
                  ('>Sträckor med längden \\(x\\)<', '>Delar med längden \\(x\\)<'), ('>Sträckor med längden \\(y\\)<', '>Delar med längden \\(y\\)<'),
                  ('Två yttre vertikala sidor och två inre skiljestängsel ger fyra sträckor.', 'Ramens två vertikala sidor och de två spröjsarna är fyra delar.'),
                  ('Överkant och underkant ger två sträckor.', 'Ramens överkant och underkant är två delar.'),
                  (r'Två inre stängsel plus två yttre sidor ger fyra \(x\), inte tre.', r'Två spröjsar och ramens två sidor ger fyra \(x\), inte tre.'),
                  (r'Fyra sträckor har längden \(x\) och två har längden \(y\).', r'Fyra delar har längden \(x\) och två har längden \(y\).')],
        '3.345': [('En rektangulär hage byggs mot en rak vägg. Totalt 30 m stängsel används till de tre övriga sidorna.',
                   'Ett café får en rektangulär uteservering mot husväggen. De tre övriga sidorna avgränsas med totalt 30 m staket.'),
                  ('Bestäm den största möjliga arean.', 'Bestäm den största möjliga arean för uteserveringen.'),
                  ('aria-label="Rektangel med markerade sidlängder"', 'aria-label="Rektangulär uteservering mot en vägg. Sidorna ut från väggen är x och sidan längs väggen är 30 minus 2x."'),
                  ('Hur mycket stängsel blir', 'Hur mycket staket blir')],
        '3.885': [('En rektangulär hage ska byggas mot en vägg. Väggen ersätter en långsida, och 80 m stängsel räcker till de tre andra sidorna.',
                   'På en skolgård ska en rektangulär isbana ligga mot en husvägg. Väggen är den ena långsidan, och det finns 80 m sarg till de tre andra sidorna.'),
                  ('Hur mycket stängsel blir', 'Hur mycket sarg blir')],
        '3.385': [('En rektangulär hage ska byggas mot en rak vägg. Totalt finns 60 m stängsel och väggen behöver inget stängsel.',
                   'En rektangulär parkering ska ligga längs en rak husvägg. De tre andra sidorna ska ha räcke, och det finns totalt 60 m räcke.'),
                  ('hagans', 'parkeringens'), ('Två av de tre stängslade sidorna har', 'Två av de tre sidorna med räcke har'),
                  ('tar \\(2x\\) av stängslet', 'tar \\(2x\\) av räcket'), ('Det gäller om alla fyra sidor stängslas.', 'Det gäller om alla fyra sidor har räcke.')],
        '3.1065': [('En rektangulär hage ska byggas mot en vägg. Väggen ersätter en långsida, och 40 m stängsel räcker till de tre andra sidorna. Hur stor kan hagens area som mest bli?',
                    'En rektangulär badplats ska märkas ut i vattnet längs en rak strand. Stranden är den ena långsidan, och en 72 m lång flytlina ska räcka till de tre andra sidorna. Hur stor kan badplatsens area som mest bli?'),
                   ('Hur lång är sidan längs väggen', 'Hur lång är sidan längs stranden'), (r'Sidan längs väggen är \(40-2x\)', r'Sidan längs stranden är \(72-2x\)'),
                   (r'\[A(x)=x(40-2x)=40x-2x^2\]', r'\[A(x)=x(72-2x)=72x-2x^2\]'), (r"\[A'(x)=40-4x=0\quad\Rightarrow\quad x=10\]", r"\[A'(x)=72-4x=0\quad\Rightarrow\quad x=18\]"),
                   (r'med \(x=10\)', r'med \(x=18\)'), (r'\[A(10)=10\cdot20=200\ \text{m}^2\]', r'\[A(18)=18\cdot36=648\ \text{m}^2\]'), ('</strong> 200 m²', '</strong> 648 m²')],
        '3.1265': [('Med 40 m stängsel ska man bygga en rektangulär hage mot en lång vägg. Väggen används som en av sidorna, så stängslet behövs bara på tre sidor.',
                    'Ett museum vill spärra av en rektangulär yta framför en lång vägg med tavlor. Repet är 36 m och behövs bara på tre sidor, eftersom väggen är den fjärde sidan.'),
                   ('Hur stor kan hagens area bli som mest?', 'Hur stor kan den avspärrade ytans area bli som mest?'),
                   ('En rektangulär hage mot en vägg. Stängslet består av två sidor med längden x och en sida med längden 40 minus 2x mittemot väggen.',
                    'En rektangulär yta mot en vägg. Repet består av två sidor med längden x och en sida med längden 36 minus 2x mitt emot väggen.'),
                   ('>40 − 2x<', '>36 − 2x<'), (r'Sidan mitt emot väggen blir \(40-2x\) m.', r'Sidan mitt emot väggen blir \(36-2x\) m.'),
                   (r'A(x)=x(40-2x)=40x-2x^2,\\0\lt x\lt20', r'A(x)=x(36-2x)=36x-2x^2,\\0\lt x\lt18'),
                   (r"A'(x)=40-4x=0\quad\Rightarrow\quad x=10", r"A'(x)=36-4x=0\quad\Rightarrow\quad x=9"), (r'när \(x=10\) m', r'när \(x=9\) m'),
                   (r'\[A(10)=10\cdot20=200\]', r'\[A(9)=9\cdot18=162\]'), ('Som mest 200 m².', 'Som mest 162 m².')],
        '3.1458': [('Lisa ska hägna in en rektangulär hage längs en lång vägg. Väggen bildar en sida, och till de tre andra sidorna har hon 40 m stängsel.',
                    'Inför en konsert ska ett rektangulärt område för publiken spärras av framför scenen. Scenkanten är den ena sidan, och till de tre andra sidorna finns 56 m kravallstaket.'),
                   ('Hur stor kan hagens area bli som störst?', 'Hur stor kan publikområdets area bli som mest?'),
                   ('En rektangulär hage längs en vägg. De två sidorna vinkelräta mot väggen är x meter och sidan mitt emot väggen är 40 minus 2x meter',
                    'Ett rektangulärt publikområde framför en scen. De två sidorna vinkelräta mot scenkanten är x meter och sidan mitt emot scenen är 56 minus 2x meter'),
                   ('>vägg<', '>scen<'), ('>hage<', '>publik<'), ('>40 − 2x<', '>56 − 2x<'), (r'\[A(x)=x(40-2x)=40x-2x^2\]', r'\[A(x)=x(56-2x)=56x-2x^2\]'),
                   (r'&=40-4x\\&40-4x&=0\\&x&=10', r'&=56-4x\\&56-4x&=0\\&x&=14'),
                   (r'för \(x\lt10\) och', r'för \(x\lt14\) och'), (r'för \(x\gt10\).', r'för \(x\gt14\).'), (r'\[A(10)=10\cdot(40-20)=200\]', r'\[A(14)=14\cdot(56-28)=392\]'), ('</strong> 200 m²', '</strong> 392 m²')],
        '3.1514': [('En rektangulär hage ska byggas mot en husvägg. Mot väggen behövs inget staket, och det finns 48 m staket till de tre andra sidorna.',
                    'En loppis får en rektangulär yta mot en husvägg. De tre andra sidorna ska märkas ut med totalt 48 m band.')],
        '3.1521': [('En rektangulär hage delas i två delar med ett staket parallellt med kortsidorna. Det finns 120 m staket.',
                    'En rektangulär monteryta på en mässa har skärmväggar runt om och delas i två delar med en skärmvägg parallell med kortsidorna. Det finns 120 m skärmvägg.'),
                   ('Hur stor kan hela hagens area högst bli?', 'Hur stor kan hela ytans area högst bli?'), ('Hagens area kan högst bli', 'Arean kan högst bli')],
        '2.1915': [('En rektangulär hage med arean 200 m² ska byggas längs en lång vägg. Staket behövs bara på tre sidor. Hur långt staket behövs minst?',
                    'Vid en ombyggnad ska en rektangulär yta med arean 392 m² spärras av längs en lång fasad. Staket behövs bara på tre sidor. Hur långt staket behövs minst?'),
                   ('Kalla sidorna mot väggen', 'Kalla sidorna vinkelräta mot fasaden'), ('Kalla sidorna vinkelräta mot väggen', 'Kalla sidorna vinkelräta mot fasaden'),
                   (r'Sidan längs väggen är \(\dfrac{200}{x}\) m', r'Sidan längs fasaden är \(\dfrac{392}{x}\) m'), ('parallell med väggen', 'parallell med fasaden'),
                   (r'\[L(x)=2x+\frac{200}{x}\]', r'\[L(x)=2x+\frac{392}{x}\]'), (r'=2-\frac{200}{x^2}=0\\&x^2=100,\quad x=10', r'=2-\frac{392}{x^2}=0\\&x^2=196,\quad x=14'),
                   (r'\[L(10)=20+20=40\]', r'\[L(14)=28+28=56\]'), ('minst 40 m staket', 'minst 56 m staket')],
    },
}
FALT = {
    'matf1': {'1.98': {'rättSvar': '{-2,2}'}, '2.28': {'rättSvar': '{1,5,7,35}'}},
    'mato1': {'3.1065': {'rättSvar': 648, 'svarEnhet': 'm²'}, '3.1265': {'rättSvar': 162}, '3.1458': {'rättSvar': 392}, '2.1915': {'rättSvar': 56}},
}
LEDTRADAR = {  # samma ledtrådar i tools/ledtradar-mato1-fragor-formel-2026-12-22.txt
    '3.343': TEXT['mato1']['3.343'], '3.345': TEXT['mato1']['3.345'], '3.885': TEXT['mato1']['3.885'], '3.1065': TEXT['mato1']['3.1065'],
}


def ga(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [ga(v, f) for v in x]
    if isinstance(x, dict):
        return {n: ga(v, f) for n, v in x.items()}
    return x


if __name__ == '__main__':
    for kurs, kort in TEXT.items():
        k = Kortbyte(kurs)
        for uid in dict.fromkeys([*kort, *FALT.get(kurs, {})]):
            lista, sedda = kort.get(uid, []), set()

            def byt(s):
                for gammal, ny in lista:
                    if ny in s:
                        sedda.add(gammal)
                    elif gammal in s:
                        sedda.add(gammal)
                        s = s.replace(gammal, ny)
                return s
            q = ga(k.kopia(uid), byt)
            assert len(sedda) == len({a for a, _ in lista}), (kurs, uid, [a for a, _ in lista if a not in sedda])
            q.update(FALT.get(kurs, {}).get(uid, {}))
            if (kurs, uid) == ('mato2', '2.197'):  # d) förenklat på samma sätt som i facit
                q['rättSvar'][3] = '(x+1-x*ln(x))/(x*(x+1)^2)'
                if 'rättSvar' in q['spelDelar'][3]:
                    q['spelDelar'][3]['rättSvar'] = q['rättSvar'][3]
            if q != k.Q[uid]:
                k.byt(q)
        print(kurs, end=': ')
        print(*k.spara(SKRIV))
    fil = Path(__file__).parent / 'ledtradar-mato1-fragor-formel-2026-12-22.txt'
    text = fil.read_bytes().decode('utf-8')
    delar = text.split('## ')
    for i, d in enumerate(delar):
        for gammal, ny in LEDTRADAR.get(d.split('\n')[0].strip(), []):
            delar[i] = delar[i].replace(gammal, ny)
    ny = '## '.join(delar)
    print('ledtrådsfilen', 'ändras' if ny != text else 'oförändrad')
    if ny != text and SKRIV:
        fil.write_bytes(ny.encode('utf-8'))
