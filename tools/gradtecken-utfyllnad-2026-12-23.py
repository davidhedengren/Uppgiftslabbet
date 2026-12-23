# Omgång 57: gradtecken på nollan i intervall, svar som stod två gånger, fakultetstecken utanför formeln,
# vinkelsummor i klartext och meningar i Ma3c-facit som bara sa samma sak som rubriken.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro')
NOLL = re.compile(r'(?<![\d,}^.])0(\s*(?:\\leq?|\\lt|&lt;|<)\s*[a-zA-Z]\s*(?:\\leq?|\\lt|&lt;|<)\s*\d+\s*\^\\circ)')
DUBBELT = re.compile(r'(<strong>Svar:</strong> )\\\((?:([a-zA-Z])=)?\\[td]frac(\d)(\d)\\\) \(\\\((?:[a-zA-Z]=)?\\d?frac\{\3\}\{\4\}\\\)\)')
UTFYLLNAD = {
    '1.274': ['Kvadratkomplettera.'], '3.617': ['Derivera Liams förslag:'], '4.07': ['Negativt cosinusvärde ger en trubbig vinkel.'],
    '2.744': ['Derivera den negativa potensen.'], '3.1063': ['En allmän primitiv funktion är'], '2.1202': ['Areafaktorn är kvadraten på längdfaktorn.'],
    '2.1204': ['Lös andragradsekvationen.'], '2.1206': ['Skriv kvotens logaritm som en skillnad.'],
    '2.1209': ['Mittpunktens koordinater är medelvärdena av ändpunkternas koordinater.'], '2.1213': ['Tre fjärdedelar av logaritmskillnaden ger'],
    '2.1214': ['Logaritmlagarna ger både en produkt och en kvot.'], '2.1219': ['Använd konjugatregeln.'], '2.1226': ['Derivera.'],
    '2.1229': ['Derivera två gånger.'], '2.1230': ['Jämför beloppen.'], '2.1232': ['Sekantens lutning är förändringskvoten.'],
    '2.1233': ['Minskningen jämförs med efterfrågan före höjningen.'], '2.1234': ['Parallella tangenter måste ha lika derivator.'],
    '2.1235': ['Derivera de två negativa potenserna.'], '2.1237': ['Skriv om funktionen som två potenser.'], '2.1240': ['Tangentens ekvation kan därför skrivas'],
    '3.1221': ['Multiplicera parenteserna.'], '3.1228': ['Utveckla kuben i det första uttrycket.'],
    '2.1243': ['Medelhastigheten bestäms av lägesändringen mellan intervallets ändpunkter.'], '2.1247': ['Tangentens uppskattning av totalkostnaden blir'],
    '2.1251': ['Den exakta ökningen är'], '2.1252': ['Tangentens lutning anger volymökningen per centimeter höjd.'],
    '4.536': ['Sinussatsen ger'], '4.539': ['Omkretsvillkoret ger'], '4.540': ['Sinussatsen ger avståndet AC.', 'Höjden är den vertikala delen av AC.'],
    '4.543': ['Behåll de oavrundade vinklarna tills sidan är beräknad.'], '4.551': ['Beräkna med oavrundad vinkel för att undvika avrundningsfel.'],
    '4.553': ['Cosinussatsen ger det raka avståndet.'], '4.555': ['Bestäm vinkeln C mellan vajrarna.', 'Triangelns area kan skrivas på två sätt.'],
    '4.557': ['Diagonalen AC kan beräknas i triangeln ABC.', 'Ta invers cosinus för att få D.'], '3.1240': ['Linjens lutning är'],
}
# (kurs, id, gammalt, nytt)
TEXT = [
    ('ma1', '2.702', '<p>De andra talparen stämmer.</p>', ''),
    ('ma1', '2.711', '<p>De andra talparen stämmer.</p>', ''),
    ('ma1', '5.658', '<p>a) Båda måste fungera:</p>', ''),
    ('mato1', '4.555', 'Bestäm vinkeln mellan kablarna', r'Bestäm vinkeln \(C\) mellan vajrarna'),
    ('mato1', '4.539', r'<div class="facit-matte">\[K=\frac{x^2\sin40^\circ}{2}\]</div>', ''),
    ('mato1', '4.557', '71,68 °.', '71,68°.'),
    ('matf1', '1.804', '<p>Skriv ut de två största faktorerna i täljaren.</p>', ''),
    ('matf1', '1.804', r'<p>Faktorn \(n\)! kan förkortas bort.</p>', r'<div class="facit-matte">\[\frac{(n+2)(n+1)n!}{n!}=(n+2)(n+1)\]</div>'),
    ('matf1', '1.804', r'Skriv ut faktorerna ovanför \(n\)!', r'Skriv ut faktorerna som är större än \(n\)'),
    ('matf1', '1.805', r'Skriv (\(n+1\))! som (\(n+1\))\(n\)! och bryt ut \(n\)!.', r'Skriv \((n+1)!\) som \((n+1)\cdot n!\) och bryt ut \(n!\).'),
    ('matf1', '1.808', r'är \(n\)!. Därför ska \(n\)! = 120.', r'är \(n!\). Därför ska \(n!=120\).'),
    *[('matf1', u, r'\(n\)!', r'\(n!\)') for u in ('1.804', '1.805', '1.806')],
    ('fy1', '4.96', '135° − 90° = 45°', r'\(135^\circ-90^\circ=45^\circ\)'),
    ('fy1', '3.330', '90° − 20,6° = 69,4°', r'\(90^\circ-20{,}6^\circ=69{,}4^\circ\)'),
    ('fy2', '3.581', '180° − 40° = 140°', r'\(180^\circ-40^\circ=140^\circ\)'),
    ('ma1', '1.977', '70° + 70° + 40° = 180°', r'\(70^\circ+70^\circ+40^\circ=180^\circ\)'),
    ('mato1', '4.532', '180°−40°−65° = 75°', r'\(180^\circ-40^\circ-65^\circ=75^\circ\)'),
    ('mato1', '4.539', '(180°−40°)/2 = 70°', r'\(\frac{180^\circ-40^\circ}{2}=70^\circ\)'),
    ('mato1', '4.540', '180°−65° = 115°', r'\(180^\circ-65^\circ=115^\circ\)'),
    ('mato1', '4.545', '180°−50°−30° = 100°', r'\(180^\circ-50^\circ-30^\circ=100^\circ\)'),
    ('mato1', '4.553', '180°−60° = 120°', r'\(180^\circ-60^\circ=120^\circ\)'),
    ('mato1', '4.563', '360°/5 = 72°', r'\(\frac{360^\circ}{5}=72^\circ\)'),
    ('mato1', '4.564', '2·30° + 20·0,5° = 70°', r'\(2\cdot30^\circ+20\cdot0{,}5^\circ=70^\circ\)'),
    ('mato2', '2.705', '180°/2 = 90°', r'\(\frac{180^\circ}{2}=90^\circ\)'),
    ('mato2', '2.738', '−95° − 110° = −205°', r'\(-95^\circ-110^\circ=-205^\circ\)'),
    # Samma ekvation som 1.09 d respektive 1.92 d: egna tal.
    ('mato2', '1.65', r'd) \(\sin x=-1\)', r'd) \(\cos x=-1\)'),
    ('mato2', '1.65', r'<p>\(\sin x=-1\)</p>', r'<p>\(\cos x=-1\)</p>'),
    ('mato2', '1.65', r'\(\sin x=-1\): punkten \((0,-1)\)</p><p>Längst ned på enhetscirkeln.', r'\(\cos x=-1\): punkten \((-1,\,0)\)</p><p>Längst till vänster på enhetscirkeln.'),
    ('mato2', '1.65', 'Tre kvarts varv', 'Ett halvt varv'),
    ('mato2', '1.65', r'x=270^\circ', r'x=180^\circ'),
    ('mato2', '1.122', r'2\cos x+1=0', r'2\cos x+\sqrt3=0'),
    ('mato2', '1.122', r'2\cos x=-1\ \Rightarrow\ \cos x=-\frac12', r'2\cos x=-\sqrt3\ \Rightarrow\ \cos x=-\frac{\sqrt3}{2}'),
    ('mato2', '1.122', r'Referensvinkel \(60^\circ\)', r'Referensvinkel \(30^\circ\)'),
    ('mato2', '1.122', r'x=180^\circ-60^\circ=120^\circ,\quad x=180^\circ+60^\circ=240^\circ', r'x=180^\circ-30^\circ=150^\circ,\quad x=180^\circ+30^\circ=210^\circ'),
    ('mato2', '1.122', r'\(x=120^\circ\) eller \(x=240^\circ\)', r'\(x=150^\circ\) eller \(x=210^\circ\)'),
]
SVAR = {('mato2', '1.65'): [[60, 120], [120, 240], [60, 240], 180], ('mato2', '1.122'): [['150', '210'], 'x=90']}


def ga(o, f):
    for k in FALT:
        if isinstance(o.get(k), str):
            o[k] = f(o[k])
    for lista in ('spelDelar', 'alternativ'):
        for d in o.get(lista) or []:
            ga(d, f)


def main(skriv):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        egna = {}
        for ku, uid, a, b in TEXT:
            if ku == kurs:
                egna.setdefault(uid, []).append((re.compile(re.escape(a).replace(r'\ ', '[ \xa0\u202f]')), a, b))
        if kurs == 'mato1':
            for uid, rader in UTFYLLNAD.items():
                egna.setdefault(uid, []).extend((re.compile('<p>' + re.escape(r) + '</p>'), r, '') for r in rader)
        grader = 0
        for uid, q0 in list(k.Q.items()):
            q = k.kopia(uid)
            for m, a, b in egna.get(uid, []):
                fore = repr(q)
                ga(q, lambda s: m.sub(lambda _: b, s))
                if fore == repr(q) and '--kolla' in sys.argv:
                    print('SAKNAS', kurs, uid, a)
            if kurs == 'mato1':
                ga(q, lambda s: DUBBELT.sub(lambda m: m[1] + r'\(' + (m[2] + '=' if m[2] else '') + rf'\frac{{{m[3]}}}{{{m[4]}}}\)', s))
                if uid == '1.138':
                    ga(q, lambda s: s.replace(r'\(a=\tfrac{16}{3}\) (\(a=\dfrac{16}{3}\))', r'\(a=\frac{16}{3}\)'))
            if kurs in ('ma1', 'mato1', 'mato2'):
                fore = repr(q)
                ga(q, lambda s: NOLL.sub(r'0^\\circ\1', s))
                grader += fore != repr(q)
            if (kurs, uid) in SVAR:
                q['rättSvar'] = SVAR[kurs, uid]
            if q != q0:
                k.byt(q)
        print(kurs, 'gradtecken i', grader)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
