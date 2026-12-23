"""Kvalitetslyftet omgång 54: svarsformen står i kgInstruktion och inte mitt i frågan, plus några små rättelser.

    python -X utf8 tools/svarsform-2026-12-23.py [--skriv]

"Bestäm integralen … med tre decimaler" blir "Bestäm integralen …" och instruktionen "Avrunda till tre decimaler." visas för sig.
Uppgifter där avrundningen är det som övas är orörda.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TRE, FYRA = 'Avrunda till tre decimaler.', 'Avrunda till fyra decimaler.'
EFTER = [(r'\,dx\]</p><p>med tre decimaler.</p>', r'\,dx.\]</p>')]
BI = [(r'Beräkna \(I\) med tre decimaler.', r'Beräkna \(I\).'), (r'Beräkna sedan \(I\) med tre decimaler.', r'Beräkna sedan \(I\).')]
KF = [(r'Bestäm \(k\) med fyra decimaler.', r'Bestäm \(k\).')]
# (kurs, id, byten i alla frågetexter, instruktion på kortet, {del: instruktion})
BYTEN = [
    ('mato1', '3.59', [('</p><p>med tre decimaler. Förklara', '</p><p>Förklara')], TRE, {}),
    ('mato1', '3.426', [(r'\,dx\] med tre decimaler.', r'\,dx.\]')], TRE, {}),
    ('mato1', '3.462', [(r'Ange \(I_1\) med tre decimaler.', r'Bestäm \(I_1\).'), (r'Ange \(I_2\) med tre decimaler.', r'Bestäm \(I_2\).')], TRE, {}),
    *[('mato1', u, EFTER, TRE, {}) for u in ('3.461', '3.463', '3.469', '3.580', '3.581', '3.582')],
    ('mato1', '3.466', BI, TRE, {'b': TRE}), ('mato1', '3.470', BI, TRE, {'b': TRE}),
    ('mato1', '3.467', [(r'</p><p>Ange \(a\) med tre decimaler.</p>', '</p>')], TRE, {}),
    ('mato1', '3.503', [('Beräkna integralen med tre decimaler:', 'Beräkna integralen')], TRE, {}),
    ('mato1', '2.713', [(r'Bestäm det \(x\)-värdet med två decimaler.', r'Bestäm det \(x\)-värdet.')], 'Avrunda till två decimaler.', {}),
    ('mato1', '1.254', [('<p>Ange ekvationens lösning exakt eller med två decimaler.</p>', '')], 'Svara exakt eller med två decimaler.', {}),
    ('mato1', '1.255', [('<p>Ange ekvationens lösning exakt eller med två decimaler.</p>', '')], 'Svara exakt eller med två decimaler.', {}),
    ('mato1', '2.782', [(' Ange minskningens storlek med en decimal i °C/min.', '')], None, {'b': 'Ange minskningens storlek i °C/min. Avrunda till en decimal.'}),
    ('mato1', '2.784', [(r'Bestäm \(a\) med fyra decimaler.', r'Bestäm \(a\).')], None, {'a': FYRA}),
    ('mato1', '2.785', [('Beräkna båda tidpunkterna med två decimaler i timmar och motivera.', 'Beräkna båda tidpunkterna och motivera.'),
                        ('Ange tiderna i denna ordning med två decimaler i timmar. ', '')], 'Svara i timmar. Avrunda till två decimaler.',
     {'c': 'Svara i timmar, i samma ordning som i frågan. Avrunda till två decimaler.'}),
    ('mato1', '2.786', [(r'Bestäm konstanten \(k\) med fyra decimaler.', r'Bestäm konstanten \(k\).')], None, {'a': FYRA}),
    ('mato1', '2.787', KF + [(' Ange minskningens storlek med två decimaler i °C/min.', '')], None, {'a': FYRA, 'b': 'Ange minskningens storlek i °C/min. Avrunda till två decimaler.'}),
    ('mato1', '2.788', KF + [('Bestäm halveringstiden med två decimaler i timmar.', 'Bestäm halveringstiden.')], None, {'a': FYRA, 'b': 'Svara i timmar. Avrunda till två decimaler.'}),
    ('mato1', '2.789', KF, None, {'a': FYRA}),
    ('mato1', '2.797', [(r' Ange \(L\) och \(A\) exakt samt \(k\) med fyra decimaler.', ''), (r' Ange i ordning \(L\), \(A\) och \(k\), med \(L\) och \(A\) exakt samt \(k\) med fyra decimaler.', '')],
     None, {'a': r'Ange \(L\), \(A\) och \(k\) i den ordningen. Avrunda \(k\) till fyra decimaler.'}),
    ('mato1', '2.798', [('Ange intervallets gränser med två decimaler och motivera vilka ändpunkter som ingår.', 'Motivera vilka ändpunkter som ingår.'),
                        (' Ange först den nedre och sedan den övre gränsen, med två decimaler i minuter.', '')], 'Svara i minuter, med den nedre gränsen först. Avrunda till två decimaler.',
     {'a': 'Svara i minuter, med den nedre gränsen först. Avrunda till två decimaler.'}),
    ('mato1', '2.799', [(r' Ange \(L\) och \(A\) med två decimaler samt \(k\) med fyra decimaler.', ''), (r' Ange i ordning \(L\), \(A\), \(k\), med två decimaler för massorna och fyra för \(k\).', '')],
     None, {'a': r'Ange \(L\), \(A\) och \(k\) i den ordningen. Avrunda massorna till två decimaler och \(k\) till fyra.'}),
    *[('mato1', u, [(r'Ange positiva \(x\)-värden med två decimaler.', r'Ange positiva \(x\)-värden.')], 'Avrunda till två decimaler.', {}) for u in ('1.249', '1.250')],
    ('mato1', '1.258', [(' Ange koordinaterna med två decimaler.', '')], 'Avrunda till två decimaler.', {}),
    ('mato2', '2.282', [('lösningen med tre decimaler.', 'lösningen.'), ('Ange den negativa lösningen.', 'Vilken är den negativa lösningen?'), ('Ange den positiva lösningen.', 'Vilken är den positiva lösningen?')], None, {'negativ': TRE, 'positiv': TRE}),
    ('matf1', '3.209', [(' Ange lösningen med tre decimaler.', '')], TRE, {}),
    ('matf1', '3.338', [('Bestäm den större lösningen med tre decimaler.', 'Bestäm den större lösningen.')], TRE, {}),
    ('matf1', '4.521', [(' Ange saltmängden i kg och tiden i minuter med en decimal.', '')], 'Ange saltmängden i kg och tiden i minuter. Avrunda till en decimal.', {}),
    ('mato2', '2.489', [(r', avrundad till heltal.', '.')], 'Avrunda till heltal.', {}),
    ('mato2', '3.478', [(', avrundat till heltal joule.', '.')], 'Svara i hela joule.', {}),
    ('fy1', '9.56', [(' Svara i GBq.', '')], None, {}),
    ('fy2', '5.16', [(' Svara i meter.', ''), (' Svara i kilometer.', '')], None, {}),
    ('fy1', '3.90', [('Varje deluppgift beskriver en rak rörelse där accelerationen är konstant.', 'Alla rörelser är raka och har konstant acceleration.')], None, {}),
    ('fy1', '5.557', [('Elpriset är 1,10 kr/kWh i alla deluppgifter.', 'Räkna med elpriset 1,10 kr/kWh.')], None, {}),
    ('fy1', '5.598', [('Bensinen ger 32 MJ per liter i alla deluppgifter.', 'Räkna med att bensin ger 32 MJ per liter.')], None, {}),
    ('fy1', '3.188', [('Bestäm gränsfarten för att stanna inom 45 m.', 'Hur fort får bilen köra som mest för att kunna stanna inom 45 m?')], None, {}),
]
KOMMENTAR = {
    '3.587': {'Ingen av komponenterna': 'Reaktansen hos P fördubblas när frekvensen fördubblas. Det är så en spole beter sig.',
              'Komponent Q': 'Reaktansen hos Q halveras när frekvensen fördubblas. Då är Q en kondensator.',
              'Båda komponenterna': 'Reaktanserna ändras åt olika håll. Bara den som ökar med frekvensen kan höra till en spole.'},
    '3.600': {'0,60 MHz': 'Den lägsta resonansfrekvensen fås med den största kapacitansen, och den är 0,80 MHz.',
              '1,80 MHz': 'När kapacitansen blir en fjärdedel så stor blir frekvensen bara dubbelt så hög, 1,60 MHz som mest.',
              '2,40 MHz': 'Det hade krävt en kapacitans på en niondel av 160 pF. Den minsta är en fjärdedel, 40 pF.'},
    '5.489': {'Expansionen stannar i A under det andra intervallet.': 'Avståndet i A ökar från 48 Mpc till 54 Mpc, så galaxerna fortsätter att avlägsna sig från varandra.',
              'Båda modellerna har samma medelhastighet i varje enskilt intervall.': 'I det första intervallet ökar avståndet med 8 Mpc i A men med 6 Mpc i B. Bara ökningen under hela tiden är lika stor.',
              'Medelhastigheten ökar i A och minskar i B.': 'Jämför ökningarna. I A är de 8 Mpc och sedan 6 Mpc, i B 6 Mpc och sedan 8 Mpc.'},
}


def main(skriv):
    K = {}
    for kurs, uid, byten, ki, delki in BYTEN:
        k = K.setdefault(kurs, Kortbyte(kurs))
        q = k.kopia(uid)
        delar = q.get('spelDelar') or []
        falt = [(q, 't'), (q, 'spelIntro')] + [(d, n) for d in delar for n in ('t', 'fraga')]
        for a, b in byten:
            for o, n in falt:
                if isinstance(o.get(n), str):
                    o[n] = o[n].replace(a, b)
        if ki:
            q['kgInstruktion'] = ki
        for d in delar:
            i = delki.get(str(d['etikett']).strip(')'))
            if i:
                d['kgInstruktion'] = i
        k.byt(q)

    # samma integral som i 3.470 b
    c = K['mato1']
    q = c.kopia('3.581')
    q['t'] = q['t'].replace(r'\int_{0}^{3}', r'\int_{1}^{4}')
    q['s'] = q['s'].replace('sqrt(x^2+1), 0, 3)', 'sqrt(x^2+1), 1, 4)').replace(r'\int_0^3', r'\int_1^4').replace(r'5{,}6526\approx5{,}653', r'8{,}1458\approx8{,}146').replace('5,653', '8,146')
    q['rättSvar'] = 8.146
    c.byt(q)

    f = K['fy2']
    for uid, kom in KOMMENTAR.items():
        q = f.kopia(uid)
        for a in q['alternativ']:
            if a['txt'] in kom:
                a['kommentar'] = kom[a['txt']]
        assert all(a['ratt'] or a.get('kommentar') for a in q['alternativ']), uid
        f.byt(q)

    m = K['mato2']
    q = m.kopia('2.739')
    q['s'] = (q['s'].replace('150 varv/min är 2,5 varv/s, alltså 5π rad/s.', r'150 varv/min är 2,5 varv/s. Ett varv är \(2\pi\) radianer.</p><div class="facit-matte">\[2{,}5\cdot2\pi=5\pi\ \mathrm{rad/s}\]</div>')
              .replace(r'\mathrm{rad/s}\]</div></p>', r'\mathrm{rad/s}\]</div>')
              .replace('Antalet intervall per sekund måste vara minst 5π/(π/12) = 60. Vid 60 bilder/s vrids hjulet precis π/12 mellan bilderna.</p>',
                       r'Varje intervall får vara högst \(\frac{\pi}{12}\) radianer.</p><div class="facit-matte">\[\frac{5\pi}{\pi/12}=5\cdot12=60\]</div><p>Vid 60 bilder per sekund vrids hjulet precis \(\frac{\pi}{12}\) radianer mellan bilderna.</p>'))
    m.byt(q)

    a = K['fy1']
    q = a.kopia('9.380')
    q['s'] = q['s'].replace('Använd den oavrundade dosen från a).', 'Använd den oavrundade dosen.')
    a.byt(q)
    for k in K.values():
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
