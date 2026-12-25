r"""Kvalitetslyftet omgång 246: varje felaktigt alternativ får en kommentar om just det felet.

I prefixkorten (Ma1 0.412, 0.673–0.682) och tiopotenskorten (Ma1 0.653–0.662) stod samma långa kommentar vid två eller
tre olika fel. Nu säger kommentaren om det är riktningen, antalet steg eller båda som är fel. Även några andra kort i
Ma1 och Fy1 hade samma kommentar vid olika fel.

    python -X utf8 tools/kommentar-till-varje-fel-2026-12-24.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# id: (riktig enhet, felskriven enhet, exponenterna för deras prefix)
PREFIX = {
    '0.412': ('mW', 'MW', -3, 6), '0.673': ('µl', 'ml', -6, -3), '0.674': ('kg', 'mg', 3, -3),
    '0.675': ('nm', 'mm', -9, -3), '0.676': ('MB', 'kB', 6, 3), '0.677': ('ms', 's', -3, 0),
    '0.678': ('µg', 'g', -6, 0), '0.679': ('mA', 'µA', -3, -6), '0.680': ('GW', 'kW', 9, 3),
    '0.681': ('mm', 'µm', -3, -6), '0.682': ('ng', 'mg', -9, -3),
}
TIOPOTENS = ('0.653', '0.655', '0.656', '0.657', '0.658', '0.659', '0.661', '0.662')
STEG = {1: 'ett', 2: 'två', 3: 'tre', 4: 'fyra', 6: 'sex', 9: 'nio'}

# kurs -> kort -> [(början på alternativet, ny kommentar)]
HAND = {
    'fy1': {
        '4.820': [('Mycket mindre', 'Månens mindre massa gör att den får större acceleration, men kraften är lika stor på båda.')],
        '7.136': [('Frysningen avger mindre', r'Ingen energi försvinner. När samma massa fryser avges hela \(l_sm\).'),
                  ('Frysningen avger mer', r'Vattnet kan inte avge mer energi än isen tog upp. Energin är \(l_sm\) båda gångerna.')],
        '9.208': [('¹²₆C och ¹²₇N', 'Atomnumren är 6 och 7, så det är kol och kväve.'),
                  ('¹⁶₈O', 'Atomnumren är 8 och 7, så det är syre och kväve.'),
                  ('²³₁₁Na', 'Atomnumren är 11 och 12, så det är natrium och magnesium.')],
    },
    'ma1': {
        '0.96': [('Det ligger under båda', r'Pröva \(\frac{1}{2}\) och \(\frac{1}{3}\): \(\frac{1+1}{2+3}=\frac{2}{5}\), som är större än \(\frac{1}{3}\).'),
                 ('Det ligger över båda', r'Pröva \(\frac{1}{2}\) och \(\frac{1}{3}\): \(\frac{1+1}{2+3}=\frac{2}{5}\), som är mindre än \(\frac{1}{2}\).')],
        '0.554': [('En meter är 10 dm, så kuben rymmer 10 + 10', 'Det blir bara 30 liter. Längd, bredd och höjd ska multipliceras.'),
                  ('En meter är 100 cm, så kuben rymmer 100 + 100', 'Volymen beräknas med multiplikation, och 1 cm³ är inte 1 liter.')],
        '0.964': [('Lag B', r'B vann fler matcher men spelade också fler: \(\frac{20}{30}\approx67\,\%\) mot 68 % för A.'),
                  ('Andelarna', 'Andelarna är nära varandra, men 68 % är mer än 66,7 %.')],
        '0.1020': [('i klassrådet', r'Klassrådet har fler flickor men också fler ledamöter: \(\frac{10}{18}\approx56\,\%\) mot 58 % i elevrådet.'),
                   ('Andelarna', 'Båda andelarna är lite över hälften, men 58 % är mer än 56 %.')],
        '2.718': [(r'\(y=-3x+2\)', r'Den linjen lutar nedåt och skär \(y\)-axeln vid 2. Grafen lutar uppåt och skär vid −3.')],
        '3.258': [('Samma', 'Räntan ger 4 kr mer på konto A, men avgiften är 50 kr. Saldona blir 1 986 kr och 2 032 kr.')],
        '4.787': [(r'\((-4,', r'Bara \(x\)-komponenten har bytt tecken. Vektorn pekar åt vänster i stället för åt höger.'),
                  (r'\((4,\ -6', r'Bara \(y\)-komponenten har bytt tecken. Vektorn pekar nedåt i stället för uppåt.')],
        '5.15': [('Ja, sannolikheten', 'Myntet har inget minne. Sannolikheten är densamma i varje kast.'),
                 ('Ja, men bara', 'En krona i första kastet gör varken krona eller klave troligare i nästa kast.')],
        '5.227': [('System A', r'A har färre fel men också färre användningar: \(\frac{6}{1\,200}=0{,}5\,\%\) mot 0,4 % för B.')],
        '5.238': [('Lotteri A', r'\(\frac{3}{8}=37{,}5\,\%\) är mindre än \(\frac{4}{10}=40\,\%\).'),
                  ('Samma', 'Chanserna är nära varandra, men 40 % är mer än 37,5 %.')],
        '5.270': [('System A', 'A används oftare men har lägre felrisk: 0,008 · 1 500 = 12 fel, lika många som för B.'),
                  ('System B', 'B har högre felrisk men används mer sällan: 0,015 · 800 = 12 fel, lika många som för A.')],
        '5.494': [('Perfekt negativ', 'Konditionen ökar med träningen, så korrelationen är positiv. ”Tenderar” visar också att den inte är perfekt.')],
        '5.495': [('Perfekt positiv', 'Vid positiv korrelation ökar båda variablerna tillsammans. Här minskar tiden när hastigheten ökar.')],
        '6.70': [('Ingen', r'Vänsterledet är störst vid \(x=0\) (100 &gt; 50) men minst vid \(x=5\) (161 &lt; 175). Däremellan skär graferna varandra.'),
                 ('En', r'Det finns en skärning till. Vid \(x=5\) är vänsterledet minst (161 &lt; 175), men vid \(x=20\) är det störst igen (673 &gt; 550).'),
                 ('Tre', r'Graferna skär varandra en gång mellan 0 och 5 och en gång mellan 5 och 20. Sedan växer vänsterledet snabbast.')],
        '6.407': [('Värdet ökar med 90', 'En ökning med 90 % har faktorn 1,9.'), ('Värdet ökar med 10', 'En ökning med 10 % har faktorn 1,1.')],
        '7.185': [('Bordet', r'2 cm är ett mindre fel, men bordet är också mindre: \(\frac{2}{80}=2{,}5\,\%\), lika mycket som för rummet.')],
        '7.500': [('Till närmaste', 'Avrundningsregeln ger 8 här, men för 8,6 skulle den ge 9. Då överskrids maxlasten.')],
    },
}


def prefixkort(q, enhet, fel, a, b):
    """Kommenterar riktningen, antalet steg eller båda."""
    steg, stort = abs(b - a), b > a
    storre = f'1 {fel} är {"större" if stort else "mindre"} än 1 {enhet}'
    fran = rf'Från \(10^{{{a}}}\) till \(10^{{{b}}}\) är det {STEG[steg]} steg'
    for x in q['alternativ']:
        if x['ratt']:
            continue
        m = re.match(r'\\\(10\^\{?(\d)\}?\\\) gånger för (stor|liten)', x['txt'])
        ratt_hall = (m[2] == 'stor') == stort
        if ratt_hall:
            x['kommentar'] = f'Riktningen stämmer, men inte antalet steg. {fran}, inte {STEG[int(m[1])]}.'
        elif int(m[1]) == steg:
            x['kommentar'] = f'Antalet steg stämmer, men inte riktningen. {storre}, så värdet blir för {"stort" if stort else "litet"}.'
        else:
            x['kommentar'] = f'Både riktningen och antalet steg är fel. {storre}. {fran}.'


def tiopotenskort(q):
    """Kommenterar hur fel talet blir och varför."""
    fran, p, till = re.search(r'\\\(([\d{},\\]+)\\cdot10\^\{?(-?\d+)\}?=([\d{},]+)\\cdot', q['t']).groups()
    tal = lambda x: float(x.replace('{,}', '.').replace('\\,', ''))
    p, ratt = int(p), None
    exp = lambda x: int(re.search(r'10\^\{?(-?\d+)\}?', x['txt'])[1])
    ratt = next(exp(x) for x in q['alternativ'] if x['ratt'])
    steg = ratt - p
    assert abs(tal(fran) * 10 ** p / (tal(till) * 10 ** ratt) - 1) < 1e-9, q['id']
    ganger = lambda n: f'{10 ** n:,}'.replace(',', ' ')
    faktor = f'Talfaktorn blev {ganger(abs(steg))} gånger {"mindre" if steg > 0 else "större"}'
    for x in q['alternativ']:
        if x['ratt']:
            continue
        e = exp(x)
        blir = f'Talet blir {ganger(abs(e - ratt))} gånger för {"stort" if e > ratt else "litet"}.'
        if (e > p) == (steg > 0):
            x['kommentar'] = f'{blir} {faktor}, så exponenten ska {"öka" if steg > 0 else "minska"} med {abs(steg)}, inte med {abs(e - p)}.'
        else:
            x['kommentar'] = f'{blir} {faktor}, så exponenten ska {"öka" if steg > 0 else "minska"}, inte {"minska" if steg > 0 else "öka"}.'


if __name__ == '__main__':
    for kurs, kort in HAND.items():
        k = Kortbyte(kurs)
        if kurs == 'ma1':
            for id_, data in PREFIX.items():
                q = k.kopia(id_)
                prefixkort(q, *data)
                k.byt(q)
            for id_ in TIOPOTENS:
                q = k.kopia(id_)
                tiopotenskort(q)
                k.byt(q)
        for id_, par in kort.items():
            q = k.kopia(id_)
            for borjan, ny in par:
                x = [x for x in q['alternativ'] if x['txt'].replace('\\,', '\\ ').startswith(borjan.replace('\\,', '\\ ')) and not x['ratt']]
                assert len(x) == 1, (id_, borjan, len(x))
                x[0]['kommentar'] = ny
            k.byt(q)
        k.spara('--skriv' in sys.argv)
