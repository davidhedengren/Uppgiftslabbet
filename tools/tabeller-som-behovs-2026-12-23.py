# -*- coding: utf-8 -*-
r"""Omgång 118: tabeller används när de behövs, och variabler i tabeller skrivs som formler.

1. I 15 kort i Ma3c stod ett eller två värden i en tabell med rubriker som "Givet" och "Värde". De står nu i frågan.
2. x, y, f(x), t (s) och liknande i tabellernas rutor är formler i alla banker, som i resten av texten.
3. Negativa tal i tabeller har minustecken, inte bindestreck.

Kör:  python -X utf8 tools/tabeller-som-behovs-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
TABELL = re.compile(r'<table[\s\S]*?</table>')
# id: (ny frågetext, tabellen kvar?, [(gammalt, nytt) i facit och ledtråd])
FRAGOR = {
    '4.52': (None, []),
    '5.16': (None, []),
    '1.913': (r'<p>För vilket av \(x\)-värdena \(-3\), \(0\), \(3\) och \(6\) är uttrycket \(\dfrac4{x-3}\) inte definierat?</p>', []),
    '1.922': (None, [('Skillnaden i kostnad per person', 'Skillnaden i styckkostnad'), ('delas på dubbelt så många.', 'delas på dubbelt så många affischer.')]),
    '1.934': ('<p>Några vänner delar lika på en kostnad på 360 kr. Var och en betalar 60 kr. Hur många personer delar på kostnaden?</p>', []),
    '1.938': (None, []),
    '2.1181': ('<p>En tank fylls med vatten. Efter 2 minuter finns det 38 liter i tanken. Mellan 2 och 5 minuter efter starten ökar volymen i genomsnitt med '
               '12 liter per minut.</p><p>Hur mycket vatten finns i tanken efter 5 minuter?</p>', []),
    '2.1195': (r'<p>En växts massa är \(M(t)=Ce^{kt}\) gram efter \(t\) dygn. Vid en viss tidpunkt är massan 80 g, och då ökar den med 12 g per dygn. Bestäm \(k\).</p>',
               [('Vilka värden finns i tabellen?', 'Vilka värden har de vid tidpunkten?'), ('Sätt in tabellens värden', 'Sätt in massan och ökningen')]),
    '2.1199': (r'<p>Antalet fåglar på en ö beskrivs av modellen \(N(t)=500e^{kt}\), där \(t\) är tiden i år. Antalet ökar med 10 % per år. Bestäm \(k\).</p>', []),
    '2.1203': (r'<p>Talen 4, \(x\) och 25 står i stigande ordning. Skillnaden mellan \(\ln x\) och \(\ln4\) är lika stor som skillnaden mellan \(\ln25\) och \(\ln x\). '
               r'Bestäm \(x\).</p>', []),
    '2.1205': (r'<p>För funktionen \(f\) gäller att \(f(x)=a\ln x+b\). Dessutom är \(f(1)=4\) och \(f(e^2)=10\). Bestäm \(f(e^{-1})\).</p>',
               [('Vilken av tabellraderna bestämmer en av konstanterna direkt?', 'Vilket av de två funktionsvärdena ger en av konstanterna direkt?'),
                (r'Raden med \(x=1\) bestämmer \(b\)', r'Villkoret \(f(1)=4\) ger \(b\)'), (r'Eftersom \(\ln1=0\) visar första raden att \(b=4\).', r'Eftersom \(\ln1=0\) blir \(b=4\).'),
                (r'Raden med \(x=e^2\) bestämmer \(a\)', r'Villkoret \(f(e^2)=10\) ger \(a\)'),
                (r'Den andra raden ger \(2a+4=10\), alltså \(a=3\).', r'Eftersom \(\ln e^2=2\) blir \(2a+4=10\), alltså \(a=3\).'),
                ('Beräkna funktionen när logaritmen är −1', r'Beräkna \(f(e^{-1})\)'), (r'Nu är \(\ln(e^{-1})=-1\).', r'Logaritmen av \(e^{-1}\) är \(-1\).'),
                ('</strong> 1.</p>', r'</strong> \(f(e^{-1})=1\)</p>')]),
    '2.1212': (None, []),
    '2.1219': (r'<p>Ett pris höjs med \(p\) procent och sänks sedan med lika många procent, där \(0\lt p\lt 100\). För slutpriset \(S\) och det ursprungliga priset \(U\) gäller att '
               r'\(\ln\left(\dfrac{S}{U}\right)=\ln\left(\dfrac{3}{4}\right)\). Bestäm \(p\).</p>', []),
    '3.1216': (r'<p>Funktionerna \(F\) och \(G\) är primitiva funktioner till \(f(x)=6x-4\). Det gäller att \(F(0)=2\) och \(G(1)=5\). Bestäm \(F(3)-G(3)\).</p>', []),
    '2.1244': (r"<p>För funktionen \(f\) gäller att \(f(x)=ax^2+bx+c\). Dessutom är \(f(0)=3\), \(f(2)=7\) och \(f'(2)=5\). Bestäm \(f'(0)\).</p>", []),
    '2.1246': (r"<p>\(I(x)\) är intäkten och \(K(x)\) kostnaden i kronor när ett företag säljer \(x\) varor. Det gäller att \(I'(100)=120\) och \(K'(100)=85\). "
               'Använd derivatorna för att uppskatta hur mycket vinsten ökar när antalet går från 100 till 103.</p>', []),
}
ORD = {
    '1.191': [('Bestäm det största tabellerade värdet av \\(h\\) och vilket \\(x\\) som ger det.', 'Vilket är det största värdet av \\(h\\) för \\(x\\)-värdena i tabellen, och för vilka \\(x\\) antas det?')],
    '1.943': [('>f(x), avrundat<', r'>\(f(x)\), avrundat<')],
    '4.169': [('Ett skolprojekt fördelar resurser mellan två aktivitetstyper A och B. Låt \\(x\\) och \\(y\\) vara resursenheter av varje aktivitet.',
               'En fabrik tillverkar \\(x\\) ton av färg A och \\(y\\) ton av färg B varje vecka. I tabellen visas vad som går åt till ett ton, vad som finns att tillgå under en vecka och vinsten per ton.'),
              ('Bestäm den kombination som ger störst total nytta.', 'Hur många ton av varje färg ger störst vinst?'),
              ('<th>A</th><th>B</th>', '<th>Färg A</th><th>Färg B</th>'),
              ('<td>Arbete</td>', '<td>Arbetstid</td>'), ('<td>Material</td><td>2 p</td><td>3 p</td><td>24 p</td>', '<td>Råvara</td><td>2 m³</td><td>3 m³</td><td>24 m³</td>'),
              ('<td>Nytta</td><td>5 p</td><td>4 p</td>', '<td>Vinst</td><td>5 tkr</td><td>4 tkr</td>'),
              (r'\text{arbete:}', r'\text{arbetstid:}'), (r'\text{material:}', r'\text{råvara:}'), ('Målfunktionen är nyttan', 'Målfunktionen är vinsten'),
              ('N=5x', 'V=5x'), ('Jämför nyttan i', 'Jämför vinsten i'), ('N(', 'V('),
              ('8,4 enheter av A och 2,4 enheter av B ger störst nytta, 51,6 poäng.', '8,4 ton av färg A och 2,4 ton av färg B ger störst vinst, 51,6 tusen kronor per vecka.')],
}
ORD1 = {
    '2.787': [('>Antal glassar, x<', r'>Antal glassar, \(x\)<'), ('>Pris (kr), y<', r'>Pris (kr), \(y\)<')],
    '2.647': [('>L<', r'>\(L\)<')],
}
KOD = {'6.433'}  # x är en programvariabel
CELL = re.compile(r"(<t[hd]\b[^>]*>)([a-z]|[a-zA-Z]\([a-z]\)|[a-z](?= \()|[VFIUANST](?= \((?!Ω)))((?: \([^()<]*\))?)(</t[hd]>)")
MINUS = re.compile(r'(<t[hd]\b[^>]*>)-(?=\d)')
FALT = ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'txt', 'kommentar')


def tabeller(h):
    return TABELL.sub(lambda m: MINUS.sub(r'\1−', CELL.sub(r'\1\\(\2\\)\3\4', m[0])), h)


def ga(o, f, nyckel=None):
    if isinstance(o, str):
        return f(o) if nyckel in FALT else o
    if isinstance(o, list):
        return [ga(x, f, nyckel) for x in o]
    return {k: ga(v, f, k) for k, v in o.items()} if isinstance(o, dict) else o


def par(q, lista):
    sedda = set()

    def f(h):
        for a, b in lista:
            if b in h:
                sedda.add(a)
            elif a in h:
                sedda.add(a)
                h = h.replace(a, b)
        return h
    ny = ga(q, f)
    assert len(sedda) == len(lista), (q['id'], [a for a, _ in lista if a not in sedda])
    return ny


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        ordning = {'mato1': ORD, 'ma1': ORD1}.get(kurs, {})
        for uid, q0 in k.Q.items():
            fr = FRAGOR.get(uid) if kurs == 'mato1' else None
            if not fr and uid not in ordning and '<table' not in str(q0):
                continue
            q = k.kopia(uid)
            if fr:
                assert not q.get('spelDelar'), uid
                q['t'] = fr[0] or TABELL.sub('', q['t'])
                q = par(q, fr[1])
            if uid in ordning:
                q = par(q, ordning[uid])
            if uid not in KOD:
                q = ga(q, tabeller)
            if q != q0:
                k.byt(q)
        print(kurs, end=': ')
        k.spara(SKRIV)
