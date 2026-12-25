r"""Kvalitetslyftet omgång 297: beräkningssteg i fysiken upprepar inte frågan ("Massan är 573 g. Vi söker materialets densitet.").

I steget "Givet och sökt" skrivs "Sökt: …" som i facitmallen. I övriga steg stryks meningen, och kvar står bara
omvandlingar och det som behövs för räkningen. Fem delresultat får dessutom ett rimligt antal siffror.

    python -X utf8 tools/facit-upprepar-inte-fragan-2026-12-25.py [--skriv] [--visa]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

# Stycken där även resten bara upprepar frågans tal.
HELA = {'fy1': {'2.2', '2.110', '2.120', '2.125', '2.128', '2.133', '2.135', '2.138', '2.140', '2.155', '2.159', '2.161', '2.163', '2.175', '2.185'}, 'fy2': set()}
LAMNA = {'fy1': {'2.13'}, 'fy2': set()}
RADER = {
    'fy1': {
        '2.11': [('Solens modelldiameter är 22 cm = 0,22 m och verkliga diameter är', 'Modellens diameter är 22 cm = 0,22 m och solens verkliga diameter är')],
        '2.90': [('vatten och etanol i cm³. Vi söker dem när totalvolymen är 80 cm³ och massan 68 g.', 'vatten och etanol i cm³. Totalvolymen är 80 cm³ och massan 68 g. Sökt: \\(V_v\\) och \\(V_e\\).')],
        '5.789': [('Vi söker energin när fjädern trycks ihop 5,0 cm = 0,050 m.', 'Fjädern trycks ihop 5,0 cm = 0,050 m. Sökt: energin i fjädern.')],
        '2.361': [('Vi söker volymen och sedan kubens kantlängd.', 'Sökt: volymen och kubens kantlängd.')],
        '2.362': [('Vi söker samma energi i kJ och kWh.', 'Sökt: energin i kJ och kWh.')],
        '2.132': [('Densiteten är 1,26 g/cm³. Vi söker massan och använder därför volym i cm³.', 'Densiteten är i g/cm³, så volymen räknas i cm³.')],
        '2.179': [('Vi söker massan av kopparn, så hålets volym ska inte räknas med.', 'Hålets volym ska inte räknas med.')],
        '2.184': [('Vi söker kubens sida. Densiteten är i g/cm³, så massan behöver räknas i gram.', 'Densiteten är i g/cm³, så massan räknas i gram.')],
        '2.196': [('Vi söker etanolens volym före blandningen. 1 cm³ är 1 ml. Avrunda till hela milliliter.', '1 cm³ är 1 ml.')],
        '2.202': [('samma talvärde som i cm³. Vi söker \\(x\\) för att få densiteten 1,00 g/cm³.', 'samma talvärde som i cm³. Densiteten ska bli 1,00 g/cm³.')],
        '2.290': [('Ytterradien \\(R\\) är 10,0 cm. Vi söker innerradien \\(r\\).', 'Ytterradien \\(R\\) är 10,0 cm och innerradien är \\(r\\).')],
        '2.133': [(r'=8{,}953125\ \mathrm{g/cm^3}', r'\approx8{,}953\ \mathrm{g/cm^3}'),
                  (r'\rho=8953{,}125\ \mathrm{kg/m^3}\approx8950\ \mathrm{kg/m^3}', r'\rho=8{,}953\cdot1000\approx8950\ \mathrm{kg/m^3}')],
        '2.198': [(r'=1{,}083375\ ', r'\approx1{,}083\ ')],
        '4.379': [(r'\approx54\,289{,}32\ \mathrm{km}', r'\approx54\,300\ \mathrm{km}')],
        '3.216': [(r'\approx+12\,765{,}96\ \mathrm{m/s^2}', r'\approx1{,}3\cdot10^4\ \mathrm{m/s^2}')],
        '8.461': [(r'E\approx0{,}01852223\cdot360\approx6{,}668\ ', r'E\approx0{,}018522\cdot360\approx6{,}668\ '), (r'K\approx6{,}668003\cdot2{,}0', r'K\approx6{,}668\cdot2{,}0')],
    },
    'matf1': {'2.736': [('som inte har det borttagna hålet', 'som inte innehåller den borttagna rutan')]},
    'fy2': {
        '6.11': [('41,2 m är den förkortade längden i ditt system. Vi söker längden i skeppets vilosystem.', 'Längden 41,2 m är den förkortade längden i ditt system.')],
        '6.24': [('Vi söker sträckan i jordens system, där myonen rör sig med', 'I jordens system rör sig myonen med')],
    },
}
STYCKE = re.compile(r'<p>((?:(?!</p>).)*?Vi söker(?:(?!</p>).)*)</p>', re.S)
MENING = re.compile(r'\s*Vi söker ((?:[^.]|\.(?=\d))*)\.')


def kort(s, hela):
    ut, i = '', 0
    for m in STYCKE.finditer(s):
        steg = s[s.rfind('<li>', 0, m.start()):m.start()] if '<li>' in s[:m.start()] else ''
        givet = 'Givet och sökt' in steg
        inne = m[1]
        sokt = MENING.search(inne)
        kvar = (inne[:sokt.start()] + inne[sokt.end():]).strip()
        if givet:
            ny = '<p>' + (kvar + ' ' if kvar else '') + 'Sökt: ' + sokt[1] + '.</p>'
        elif hela or not kvar:
            ny = ''
        else:
            ny = f'<p>{kvar}</p>'
        ut += s[i:m.start()] + ny
        i = m.end()
    return ut + s[i:]


if __name__ == '__main__':
    skriv, visa = '--skriv' in sys.argv, '--visa' in sys.argv
    for kurs in ('fy1', 'fy2', 'matf1'):
        k = Kortbyte(kurs)
        for id_, org in list(k.Q.items()):
            if org.get('historisk') or id_ in LAMNA.get(kurs, ()) or kurs == 'matf1' and id_ not in RADER[kurs]:
                continue
            alla = [org] + list(org.get('spelDelar') or [])
            if id_ not in RADER[kurs] and not any('Vi söker' in (o.get('s') or '') for o in alla):
                continue
            q = k.kopia(id_)
            andrat = ersatt(q, RADER[kurs].get(id_, []))
            for o in [q] + list(q.get('spelDelar') or []):
                ny = kort(o.get('s') or '', id_ in HELA.get(kurs, ()))
                if ny != (o.get('s') or ''):
                    if visa and o is q:
                        for a in STYCKE.finditer(o['s']):
                            print(id_, '|', a[1][:150])
                        print('    ->', [re.sub('<[^>]*>', '', x)[:150] for x in re.findall(r'<p>(.*?)</p>', ny, re.S) if x not in o['s']])
                    o['s'], andrat = ny, True
            if andrat:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
