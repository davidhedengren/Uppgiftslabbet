# -*- coding: utf-8 -*-
"""Kvalitetslyftet, omgång 230: frågan säger vad t är och i vilken enhet.

Modeller som "t är dagar" eller "höjden är h(t) meter" får veta vad tiden räknas
från och i vilken enhet. Två sensorer som "registrerar samma rörelse" men visar
olika värden blir två bojar. Tåg och cyklister med orimlig acceleration byts mot
fordon som klarar den. Dessutom några otydliga frågor i Ma3c och Ma4.

Kör: python -X utf8 tools/tiden-har-enhet-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
from ersatt import ersatt  # noqa: E402

BYTEN = {
    'mato2': {
        '1.529': [
            (r'''En vinkelsensor ger signalen \(S(t)=\cos(3t-60^\circ)\). Under tidsintervallet \(0^\circ\le t&lt;360^\circ\) registreras en händelse varje gång \(S(t)=0\).''',
             r'''En sensor sitter på en axel. När axeln har vridits vinkeln \(v\) är signalen \(S(v)=\cos(3v-60^\circ)\).'''),
            ('Hur många händelser registreras?',
             r'''Hur många gånger är signalen noll under ett varv, \(0^\circ\le v\lt360^\circ\)?'''),
            ('Hur lång är signalens period?', 'Hur stor är signalens period?'),
            (r'Perioden för \(\cos(kt+c)\)', r'Perioden för \(\cos(kv+c)\)'),
            (r'\[T=\frac{360^\circ}{3}=120^\circ\]', r'\[\frac{360^\circ}{3}=120^\circ\]'),
            (r'Intervallet \(0^\circ\le t\lt 360^\circ\) innehåller', r'Intervallet \(0^\circ\le v\lt 360^\circ\) innehåller'),
            (r'Kontroll: \(3t-60^\circ=90^\circ+180^\circ n\)', r'Kontroll: \(3v-60^\circ=90^\circ+180^\circ n\)'),
            (r'Ger \(t=50^\circ+60^\circ n\)', r'Ger \(v=50^\circ+60^\circ n\)'),
            ('alltså sex tider.', 'alltså sex vinklar.'),
            ('6 händelser', 'Signalen är noll 6 gånger.'),
        ],
        '1.446': [
            (r'''En punkt \(P\) på enhetscirkeln har både \(x\)- och \(y\)-koordinat rationella och är inte någon av axelpunkterna.''',
             r'''En punkt \(P\) på enhetscirkeln har två rationella koordinater och ligger inte på någon av axlarna.'''),
        ],
        '1.632': [('Bestäm det minsta och det största värde på', 'Bestäm det minsta och det största värdet på')],
        '1.507': [
            (r'''En periodisk storhet har medellinjen 10, amplituden 4 och perioden 12. Vid \(t=1\) befinner den sig i ett maximum. Skriv en cosinusmodell utan onödigt komplicerad fas och förklara varför den passar.''',
             r'''En periodisk funktion \(f\) har medellinjen \(y=10\), amplituden 4 och perioden 12. Grafen har en maximipunkt vid \(t=1\). Beskriv \(f(t)\) med en cosinusfunktion som har så liten förskjutning som möjligt. Förklara varför den passar.'''),
        ],
        '1.602': [(r'där \(t\) är dagar.', r'där \(t\) är antalet dagar från årets början.')],
        '1.603': [(r'''\(D(t)=12{,}2+6{,}3\sin(0{,}0172t-1{,}4)\) timmar.''',
                   r'''\(D(t)=12{,}2+6{,}3\sin(0{,}0172t-1{,}4)\) timmar, där \(t\) är antalet dagar från årets början.''')],
        '2.689': [(r'''där \(d\) är i meter och \(t\) är tiden i timmar.''',
                   r'''där \(d\) är i meter, \(t\) är tiden i timmar och vinkeln \(30t\) är i grader.''')],
        '3.500': [(r'där \(t\) är år.', r'där \(t\) är tiden i år.')],
        '1.177': [
            ('Två sensorer registrerar samma periodiska rörelse. Modellerna är',
             'Två bojar guppar på vågorna i en hamn. Deras höjd över botten i meter är'),
            ('Bestäm den första positiva tiden då sensorerna visar samma värde. Förklara också varför samma tidsmellanrum återkommer mellan sådana tillfällen.',
             r'''Tiden \(t\) mäts i sekunder. När är bojarna på samma höjd första gången efter \(t=0\)? Förklara också varför det alltid går lika lång tid mellan sådana tillfällen.'''),
            (r'''\(t=0{,}75\). Tangens har perioden \(\pi\), och det motsvarar 3 tidsenheter. Därför visar sensorerna samma värde var 3:e tidsenhet.''',
             r'''Efter 0,75 s. Tangens har perioden \(\pi\), och det motsvarar 3 s. Därför är bojarna på samma höjd var tredje sekund.'''),
        ],
    },
    'mato1': {
        '3.348': [('mäts i kronor', 'mäts i hundratal kronor'), (r'+200=600\ \text{kr}\]', r'+200=600\]'),
                  ('Tio höjningar med 10 kr, alltså 100 kr dyrare.',
                   'Tio höjningar med 10 kr ger 100 kr högre pris. Då är dagsintäkten 600 hundratal kronor, alltså 60 000 kr.')],
        '3.559': [('dagliga intäkt', 'dagliga vinst'), ('+120x+500', '+120x-500'), ('Derivera intäkten', 'Derivera vinsten'),
                  ('så intäkten ökar', 'så vinsten ökar'), ('säljs ökar intäkten', 'säljs ökar vinsten')],
        '3.956': [(r'där \(t\) är år efter 2020', r'där \(t\) är antalet år efter 2020')],
        '2.789': [(r'där \(t\) är veckor efter första mätningen', r'där \(t\) är antalet veckor efter den första mätningen')],
        '3.955': [(r'En vagn rör sig så att läget är \(s(t)=t^2-6t+3\) meter.',
                   r'En vagn rör sig så att läget är \(s(t)=t^2-6t+3\) meter efter \(t\) sekunder.')],
        '3.984': [(r'Höjden är \(h(t)=25t-5t^2\) meter.', r'Höjden är \(h(t)=25t-5t^2\) meter efter \(t\) sekunder.')],
        '3.850': [
            (r'Ett tåg lämnar en station. Efter \(t\) sekunder har det kört \(s(t)=3t^2+2t\) meter. Bestäm tågets hastighet',
             r'En motorcykel kör ut från en korsning. Efter \(t\) sekunder har den kört \(s(t)=3t^2+2t\) meter. Bestäm motorcykelns hastighet'),
            ('Vad blir tågets hastighet', 'Vad blir motorcykelns hastighet'),
        ],
        '2.96': [
            ('En cyklist har kört', 'En bil har kört'),
            ('Bestäm cyklistens medelhastighet', 'Bestäm bilens medelhastighet'),
            ('Hur långt har cyklisten kört', 'Hur långt har bilen kört'),
        ],
        '1.883': [
            (r'Fyra likadana anteckningsböcker kostar tillsammans \(\dfrac{x+4}{x}\) kr',
             r'Fyra likadana anteckningsböcker väger tillsammans \(\dfrac{x+4}{x}\) kg'),
            ('Vilket uttryck ger priset för en bok?', 'Vilket uttryck ger vikten av en bok?'),
            ('Vad ska det totala priset delas med?', 'Vad ska den totala vikten delas med?'),
            ('En bok kostar en fjärdedel av totalpriset', 'En bok väger en fjärdedel av den totala vikten'),
            ('Här har totalpriset multiplicerats', 'Här har den totala vikten multiplicerats'),
            ('Dela totalpriset med 4', 'Dela den totala vikten med 4'),
        ],
        '1.270': [
            ('Två modeller beskriver samma storhet.', r'Figuren visar graferna till funktionerna \(f\) och \(g\).'),
            (r'Ange också vilken modell som ger störst värde mellan skärningarna.',
             'Ange också vilken funktion som har störst värde mellan skärningspunkterna.'),
            (r'Där ger \(g\) störst värde.', r'Där har \(g\) störst värde.'),
            (r'Mellan skärningspunkterna ger \(g\) störst värde.', r'Mellan skärningspunkterna har \(g\) störst värde.'),
        ],
    },
    'ma1': {
        '2.634': [
            ('En cyklist startar med farten', 'En moped startar med farten'),
            ('Hur lång tid tar det att cykla 20 m?', 'Hur lång tid tar det för mopeden att köra 20 m?'),
        ],
    },
    'matf1': {
        '3.316': [(r'där \(t\) är timmar efter midnatt', r'där \(t\) är antalet timmar efter midnatt')],
        '3.350': [(r'där \(t\) är timmar efter klockan 06.', r'där \(t\) är antalet timmar efter klockan 06.')],
        '4.86': [(r'för temperaturen \(T(t)\).', r'för temperaturen \(T(t)\) °C efter \(t\) minuter.')],
        '4.41': [(r'\(F(t)=6\cos(2t)\) N verkar på massan.', r'\(F(t)=6\cos(2t)\) N verkar på vikten, där \(t\) är tiden i sekunder.'),
                 ('Massan släpps från jämviktsläget', 'Vikten släpps från jämviktsläget')],
    },
    'fy2': {
        '3.137': [(r'\(u(t)=80\sin(120\pi t)\) V.', r'\(u(t)=80\sin(120\pi t)\) V, där \(t\) är tiden i sekunder.')],
        '3.138': [(r'\(u(t)=80\sin(200\pi t)\) V.', r'\(u(t)=80\sin(200\pi t)\) V, där \(t\) är tiden i sekunder.')],
    },
}

# Funktionen stod mitt i en mening som slutade "är given".
FORMEL = {
    '1.151': (r'\[ f(x)=3\cos\left(\frac{x}{2}-\frac{\pi}{3}\right)+2 \]', r'<p>där \(x\) är i radianer.</p>'),
    '2.36': (r'\[ f(x)=\ln(x-2)+1 \]', ''),
}
VAS = (r'<p>En vas modelleras som rotationskroppen som fås när området mellan</p>',
       r'<p>\(y_{\text{yttre}}=1+\sqrt{x}\) och \(y_{\text{inre}}=\frac12+\frac{x}{4}\) för \(0\le x\le4\)</p><p>roteras kring \(x\)-axeln. Bestäm vasmaterialets volym exakt.</p>')
VAS_NY = r'''<p>Området mellan kurvorna \(y_{\text{yttre}}=1+\sqrt{x}\) och \(y_{\text{inre}}=\frac12+\frac{x}{4}\) för \(0\le x\le4\) roteras kring \(x\)-axeln. Rotationskroppen är en modell av en vas.</p>'''

if __name__ == '__main__':
    for kurs, kort in BYTEN.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ersatt(q, par)
            if (kurs, id_) == ('mato1', '1.883'):
                q['t'] = q['t'].replace('med totalt pris (x + 4)/x kronor.', 'som tillsammans väger (x + 4)/x kg.').replace('Totalt (x + 4)/x kr<', 'Totalt (x + 4)/x kg<')
            k.byt(q)
        if kurs == 'mato2':
            for id_, (formel, efter) in FORMEL.items():
                q = k.kopia(id_)
                for f in ('t', 'spelIntro'):
                    q[f] = q[f].replace(r'Variabeln \(x\) mäts i radianer.', r'där \(x\) är i radianer.')
                k.byt(q)
                if 'är given' in q['spelIntro']:
                    ny = r'<p>För funktionen \(f\) gäller att</p><p>' + formel + '</p>' + efter
                    i = q['t'].index('<p>a)')
                    q['spelIntro'] = ny
                    q['t'] = ny + q['t'][i:]
                    k.byt(q)
            q = k.kopia('3.46')
            if VAS[0] in q['t']:
                fig = q['t'][len(VAS[0]):q['t'].index(VAS[1])]
                q['t'] = VAS_NY + fig + '<p>Bestäm vasmaterialets volym exakt.</p>'
                k.byt(q)
        k.spara('--skriv' in sys.argv)
