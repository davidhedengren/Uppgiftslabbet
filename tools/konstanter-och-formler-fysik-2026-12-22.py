"""Kvalitetslyftet omgång 35: fysikkort där eleven saknade ett tabellvärde, och formler som stod som vanlig text.

1. Månens tyngdacceleration, solens och jordens data, parsec och astronomisk enhet användes i facit utan att stå
   i frågan eller i instruktionen. De läggs i kgInstruktion, som i de andra korten.
2. Hela formler i löpande text sätts som matematik. Enheter och namn på komponenter (L₁, voltmeter V₁) är kvar som
   text, så stycken där tolken tog en sådan lämnas orörda.
3. Diagrammet i facit till Fy1 3.31 saknade märket A.
4. Ledtrådar som hänvisade till en tabell eller formel som inte finns på kortet frågar i stället efter sambandet.

    python -X utf8 tools/konstanter-och-formler-fysik-2026-12-22.py [--skriv] [--visa]
"""
import importlib.util
import os
import re
import sys
from collections import Counter

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

spec = importlib.util.spec_from_file_location('variabler', os.path.join(HAR, 'variabler-i-text-2026-12-22.py'))
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)

VARDEN = [
    ('fy1', re.compile(r'(?:sqrt\{2h/|&g=)1\{,\}62'), re.compile(r'1,62'), 'Tyngdaccelerationen är 1,62 m/s² på månen.'),
    ('fy2', re.compile(r'6\{,\}96\\cdot ?10\^8'), re.compile(r'6,96'), 'Solens radie är 6,96·10⁸ m.'),
    ('fy2', re.compile(r'3\{,\}83\\cdot ?10\^\{26\}'), re.compile(r'3,83'), 'Solens luminositet är 3,83·10²⁶ W.'),
    ('fy2', re.compile(r'(?<!\d)5772(?!\d)'), re.compile(r'5[ \u00a0]?772'), 'Solens yttemperatur är 5 772 K.'),
    ('fy2', re.compile(r'1\{,\}989\\cdot ?10\^\{30\}'), re.compile(r'1,989'), 'Solens massa är 1,989·10³⁰ kg.'),
    ('fy2', re.compile(r'(?<!\\text\{pc\}=)3\{,\}086\\cdot ?10\^\{16\}'), re.compile(r'3,086'), '1 pc är 3,086·10¹⁶ m.'),
    ('fy2', re.compile(r'3\{,\}086\\cdot ?10\^\{19\}'), re.compile(r'3,086'), '1 pc är 3,086·10¹⁶ m.'),
    ('fy2', re.compile(r'1\{,\}496\\cdot ?10\^\{11\}'), re.compile(r'1,496'), '1 AU är 1,496·10¹¹ m.'),
    ('fy1', re.compile(r'1\{,\}496\\cdot ?10\^\{11\}'), re.compile(r'1,49|1,50'), 'Avståndet mellan jorden och solen är 1,496·10¹¹ m.'),
    ('fy2', re.compile(r'9\{,\}46\d?\\cdot ?10\^\{15\}'), re.compile(r'9,46'), '1 ljusår är 9,461·10¹⁵ m.'),
    # 3.132 a frågar efter ljusåret
    ('fy1', re.compile(r'9\{,\}46\d?\\cdot ?10\^\{15\}'), re.compile(r'9,46|meter är ett ljusår'), '1 ljusår är 9,461·10¹⁵ m.'),
    ('fy2', re.compile(r'1\{,\}90\\cdot ?10\^\{27\}'), re.compile(r'1,90'), 'Jupiters massa är 1,90·10²⁷ kg.'),
    ('fy2', re.compile(r'6\{,\}371?\\cdot ?10\^6'), re.compile(r'6,37|6[ \u00a0]?37'), 'Jordens radie är 6,371·10⁶ m.'),
    ('fy1', re.compile(r'6\{,\}371?\\cdot ?10\^\{?6'), re.compile(r'6,37|6[ \u00a0]?37'), 'Jordens radie är 6,37·10⁶ m.'),
    ('fy1', re.compile(r'5\{,\}97\d?\\cdot ?10\^\{24\}'), re.compile(r'5,97'), 'Jordens massa är 5,97·10²⁴ kg.'),
]
FORMEL = re.compile(r'\\\((.*?)\\\)')
ENHET = re.compile(r'^(?:[msguMNVe]|[LHKAMN]_\d|-[Qe]|s\^\{-1\}|.*(?:[NJ]\\cdot ?[msN]|m\^2/|m/s\^2|[ACV]s).*)$')
# stycken där tolken tog ett tal, en enhet eller halva uttrycket
HOPPA = {('fy1', i) for i in ('2.47', '3.348', '3.605', '9.279', '9.589')} | \
        {('fy2', i) for i in ('3.572', '3.584', '3.596', '3.601', '4.545', '4.547')}


def ren(h):
    h = re.sub(r'<svg[\s\S]*?</svg>', lambda m: ' '.join(re.findall(r'>([^<]+)<', m[0])), h or '')
    return re.sub(r'<[^>]+>', ' ', h).replace('{,}', ',')


def varden(kurs, q):
    def saknas(s, fraga):
        return [t for k, i_facit, given, t in VARDEN if k == kurs and i_facit.search(s or '') and not given.search(ren(fraga))]

    def lagg(o, texter):
        gammal = (o.get('kgInstruktion') or '').strip()
        texter = [t for t in texter if t not in gammal]
        if texter:
            # värdena först, svarsanvisningen sist
            o['kgInstruktion'] = ' '.join(texter + ([gammal] if gammal else []))
            assert len(o['kgInstruktion']) < 320, q['id']
    alla = []
    for d in q.get('spelDelar') or []:
        ny = saknas(d.get('s'), (d.get('t') or '') + (d.get('fraga') or '') + (q.get('spelIntro') or '') + (d.get('kgInstruktion') or ''))
        # solens egen temperatur i fråga om just den
        if q['id'] in ('5.38', '5.364'):
            ny = [t for t in ny if 'yttemperatur' not in t or d['etikett'] != 'a']
        lagg(d, ny)
        alla += [t for t in ny if t not in alla and not (q['id'] == '5.38' and 'yttemperatur' in t)]
    if not q.get('spelDelar'):
        alla = saknas(q.get('s'), q['t'] + (q.get('kgInstruktion') or ''))
    lagg(q, alla)


def stycke(x, uid, bok):
    y = V.stycke(x, uid, bok)
    nya = Counter(FORMEL.findall(y)) - Counter(FORMEL.findall(x))
    if not any(re.search(r'[=^]|frac', f) for f in nya) or any(ENHET.match(f) for f in nya):
        return x
    return y


def formler(kurs, q):
    if q.get('historisk') or (kurs, q['id']) in HOPPA:
        return
    delar = [q] + (q.get('spelDelar') or [])
    hela = ' '.join(str(o.get(f) or '') for o in delar for f in V.FALT)
    if re.search('[Pp]refix', hela):
        return
    bok = V.alt.fit.bokstaver(hela)
    for o in delar:
        for falt in V.FALT:
            if o.get(falt):
                ny = ''.join(stycke(d, f'{kurs}:{q["id"]} {falt}', bok) for d in re.split(r'(<p[ >][\s\S]*?</p>)', o[falt]) if d)
                if ny != o[falt] and '--visa' in sys.argv:
                    for m in sorted((Counter(FORMEL.findall(ny)) - Counter(FORMEL.findall(o[falt])))):
                        print(kurs, q['id'], falt, m)
                o[falt] = ny


A_B = '<text x="505.0" y="35.0" font-size="21.2" fill="#ba392b">B</text>'
A_A = '<text x="505.0" y="140.0" font-size="21.2" fill="#245e9b">A</text>'


def figur(q):
    for o in [q] + (q.get('spelDelar') or []):
        for falt in ('t', 's'):
            if A_B in (o.get(falt) or '') and A_A not in o[falt]:
                o[falt] = o[falt].replace(A_B, A_A + A_B)


# (kurs, id): [(gammalt, nytt), …], byts i alla textfält på kortet och i deluppgifterna
HAND = {
    ('fy1', '2.226'): [('T = Cℓᵃgᵇ. T mäts i s, ℓ i m och g i m/s². C saknar enhet. Bestäm a och b genom',
                        r'\(T=C\ell^ag^b\). \(T\) mäts i s, \(\ell\) i m och \(g\) i m/s². \(C\) saknar enhet. Bestäm \(a\) och \(b\) genom'),
                       ('<p>C saknar enhet.', r'<p>\(C\) saknar enhet.')],
    ('fy1', '2.227'): [('En längd x modelleras med x = Caᵖtᵠ. a är en acceleration i m/s² och t en tid i s. C saknar enhet. Bestäm p och q. Bestäm också faktorn som x multipliceras med om a fördubblas och t tredubblas.',
                        r'En längd \(x\) modelleras med \(x=Ca^pt^q\), där \(a\) är en acceleration i m/s² och \(t\) en tid i s. Konstanten \(C\) saknar enhet. Bestäm \(p\) och \(q\). Bestäm också faktorn som \(x\) multipliceras med om \(a\) fördubblas och \(t\) tredubblas.'),
                       ('<p>C är enhetslös.', r'<p>\(C\) är enhetslös.'), ('<p>Samma C används.', r'<p>Samma \(C\) används.'),
                       ('en faktor 3².', r'en faktor \(3^2\).')],
    ('fy1', '2.96'): [('sambandet är m = kV och Noah att det är m = cV², där k och c är konstanter',
                       r'sambandet är \(m=kV\) och Noah att det är \(m=cV^2\), där \(k\) och \(c\) är konstanter'),
                      ('Modellen (m=kV) stämmer', r'Wilma har rätt. Modellen \(m=kV\) stämmer')],
    ('fy1', '5.248'): [('Det kräver μ < tan θ.', r'Det kräver \(\mu\lt\tan\theta\).'),
                       ('</strong> μ &lt; tan θ. Utan', r'</strong> \(\mu\lt\tan\theta\). Utan'),
                       ('med farten u. Planet lutar vinkeln θ och friktionstalet är μ.', r'med farten \(u\). Planet lutar vinkeln \(\theta\) och friktionstalet är \(\mu\).'),
                       ('Anta att μ &lt; tan θ.', r'Anta att \(\mu\lt\tan\theta\).'),
                       ('mellan farten v när', r'mellan farten \(v\) när'), ('och startfarten u.', r'och startfarten \(u\).')],
    ('fy1', '2.38'): [('Vad väger en kubikmeter järn enligt tabellen?', 'Vad väger en kubikmeter järn?')],
    ('fy1', '6.114'): [('Vilken densitet har etanol enligt tabellen? Vad händer', 'Vilken densitet har etanol? Vad händer')],
    ('fy1', '7.48'): [('Räkna ut vätskans ångbildningsvärme. Vilket tabellvärde ligger närmast?',
                       'Hur mycket energi går åt till varje kilogram? Vilket av ångbildningsvärmena ligger närmast?')],
    ('fy1', '3.219'): [('Vad står accelerationen i tabellen?', 'Vad kallas accelerationen då?')],
    ('fy1', '4.470'): [(r'Vilket värde på \(g\) har Mars i tabellen?', 'Hur många newton drar Mars i varje kilogram? Hur många kilogram är bilen?')],
    ('fy1', '7.266'): [('Vilket värde har bly i tabellen över smältvärme?', 'Hur mycket energi behövs för att smälta ett kilogram bly? Hur många kilogram ska smälta?')],
    ('fy1', '4.1230'): [('Vilka värden för Mars står i formelsamlingen? Är radien i meter?', 'Vilken lag kopplar ihop tyngdkraft, massa och avstånd? Är radien i meter?')],
    ('fy1', '4.9'): [('Vilken enhet måste radien ha i den givna formeln?', 'Hur beror tyngdaccelerationen på planetens massa och radie? Vilken enhet måste radien ha?')],
    ('fy1', '4.305'): [('Vilket k-värde ska sättas in i den givna formeln?', 'Två fjädrar efter varandra töjs båda av samma kraft. Blir de tillsammans lättare eller svårare att töja än en ensam?')],
    ('fy2', '1.33'): [('Vilken fart har bilen i m/s? Använd sambandet i uppgiften.', 'Vilken fart har bilen i m/s? Hur hänger vinkeln ihop med farten och radien?')],
}


def hand(kurs, q):
    par = HAND.get((kurs, q['id']), [])
    for o in [q] + (q.get('spelDelar') or []):
        for falt in ('t', 's', 'ledtrad', 'fraga', 'spelIntro'):
            for a, b in par:
                if isinstance(o.get(falt), str):
                    o[falt] = o[falt].replace(a, b)


def main():
    for kurs in ('fy1', 'fy2'):
        k = Kortbyte(kurs)
        for uid in k.Q:
            q = k.kopia(uid)
            if q.get('historisk'):
                continue
            varden(kurs, q)
            hand(kurs, q)
            formler(kurs, q)
            if (kurs, uid) == ('fy1', '3.31'):
                figur(q)
            if q != k.Q[uid]:
                if '--visa' in sys.argv:
                    for a, b in zip([k.Q[uid]] + (k.Q[uid].get('spelDelar') or []), [q] + (q.get('spelDelar') or [])):
                        if a.get('kgInstruktion') != b.get('kgInstruktion'):
                            print(kurs, uid, b.get('etikett', '–'), 'I:', b['kgInstruktion'])
                k.byt(q)
        print(kurs, end=': ')
        k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
