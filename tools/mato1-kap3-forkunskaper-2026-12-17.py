r"""Ma3c kapitel 2–3: andraderivata, primitiva funktioner och integraler först där de gås igenom (2026-12-17).

Fortsättning på tools/mato1-kap1-forkunskaper-2026-12-17.py, mato1-kap2-forkunskaper-2026-12-17.py och
mato1-exponential-ordning-2026-12-17.py (användaren: ”talet e har vi heller inte gått igenom vid detta skede”,
”a^x, e flyttas”). Samma princip: ett kort använder bara det som eleven har gått igenom i ett tidigare område.

Flyttas oförändrade (nivå och svar behålls, omrTidigare och familjTidigare sparar det gamla området):
- f'' före andraderivatan → andraderivatan: 2.226, 2.344, 2.345, 2.346, 2.1229, 2.1200.
- f bestäms ur f' och ett startvärde i extrempunkter → primitiva_villkor: 2.378, 3.25, 3.67, 3.340.
- arean beräknas med en integral i extrempunkter och extremvarde_modellering → integralberakning: 3.775, 3.234.
- förändringen i f som area under f' i derivatan_och_grafen → integral_area: 3.1243.
- bestämda integraler i primitiva_villkor → integralberakning: 3.186, 5.11, 3.1199.

Skrivs om på plats:
- primitiva 3.283, 3.618, 3.620, 3.622: inget integraltecken. Lösningen säger ”ger” med potensregeln baklänges, som
  läroboken gör innan integraler. 3.618–3.622 får också rubriker och en svarsrad.
- derivatan_och_grafen 3.31, 3.233, 3.416 och derivata_potens 2.1544: ordet ”primitiv” är borttaget.

  python -X utf8 tools/mato1-kap3-forkunskaper-2026-12-17.py [--skriv]
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

A2, PV, IB, IA = 'andraderivatan', 'primitiva_villkor', 'integralberakning', 'integral_area'
FLYTT = {
    '2.226': (A2, 'Andraderivatan och funktionens graf'), '2.344': (A2, 'Andraderivatan och funktionens graf'),
    '2.345': (A2, 'Andraderivatan och funktionens graf'), '2.346': (A2, 'Andraderivatan och funktionens graf'),
    '2.1229': (A2, 'Andraderivatan och funktionens graf'), '2.1200': (A2, 'Andraderivatan och funktionens graf'),
    '2.378': (PV, 'Återskapa funktion från derivata'), '3.25': (PV, 'Återskapa funktion från derivata'),
    '3.67': (PV, 'Återskapa funktion från derivata'), '3.340': (PV, 'Återskapa funktion från derivata'),
    '3.775': (IB, 'Area med integraler'), '3.234': (IB, 'Area med integraler'),
    '3.1243': (IA, 'Integral som area under en graf'),
    '3.186': (IB, 'Integralkalkylens huvudsats'), '5.11': (IB, 'Integralkalkylens huvudsats'),
    '3.1199': (IB, 'Beräkna bestämda integraler'),
}
FRAN = {'2.226': 'begreppet_derivata', '2.344': 'numerisk_derivering', '2.345': 'numerisk_derivering', '2.346': 'numerisk_derivering',
        '2.1229': 'derivata_potens', '2.1200': 'talet_e', '2.378': 'extrempunkter', '3.25': 'extrempunkter', '3.67': 'extrempunkter',
        '3.340': 'extrempunkter', '3.775': 'extrempunkter', '3.234': 'extremvarde_modellering', '3.1243': 'derivatan_och_grafen',
        '3.186': 'primitiva_villkor', '5.11': 'primitiva_villkor', '3.1199': 'primitiva_villkor'}

OL = '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
KONST = r'<li><p class="facit-rubrik">Alla primitiva funktioner: lägg till en konstant \(C\)</p><div class="facit-matte">\[{F}\]</div></li>'
BAKLANGES = r'Potensregeln baklänges: \(x^n\) ger \(\dfrac{x^{n+1}}{n+1}\)'


def facit(steg, svar):
    return OL + ''.join(steg) + r'</ol><p class="facit-svar"><strong>Svar:</strong> \(' + svar + r'\)</p></div>'


NYTT = {
    '3.618': dict(
        s=facit([r'<li><p class="facit-rubrik">En primitiv funktion till varje term</p><div class="facit-matte">\[2x\ \text{ger}\ x^2,\qquad 3e^x\ \text{ger}\ 3e^x\]</div><p>Derivatan av \(e^x\) är \(e^x\), så \(e^x\) är en primitiv funktion till sig själv.</p></li>',
                 KONST.replace('{F}', r'F(x)=x^2+3e^x+C')], r'F(x)=x^2+3e^x+C'),
        ledtrad=r'<p>Bestäm en primitiv funktion till varje term för sig. Glöm inte konstanten \(C\).</p>'),
    '3.620': dict(
        s=facit([r'<li><p class="facit-rubrik">Skriv \(\dfrac{1}{x^2}=x^{-2}\)</p><div class="facit-matte">\[f(x)=3x+x^{-2}\]</div></li>',
                 r'<li><p class="facit-rubrik">' + BAKLANGES + r'</p><div class="facit-matte">\[3x\ \text{ger}\ \frac{3x^2}{2},\qquad x^{-2}\ \text{ger}\ \frac{x^{-1}}{-1}=-\frac1x\]</div></li>',
                 KONST.replace('{F}', r'F(x)=\frac32x^2-\frac1x+C,\qquad x\gt0')], r'F(x)=\frac32x^2-\frac1x+C'),
        ledtrad=r'<p>Skriv om \(1/x^2\) som \(x^{-2}\) innan du använder potensregeln baklänges.</p>'),
    '3.622': dict(
        s=facit([r'<li><p class="facit-rubrik">Skriv roten som en potens: \(\sqrt{x}=x^{1/2}\)</p><div class="facit-matte">\[f(x)=7x^{1/2}\]</div></li>',
                 r'<li><p class="facit-rubrik">' + BAKLANGES + r'</p><div class="facit-matte">\[7\cdot\frac{x^{3/2}}{3/2}=7\cdot\frac23x^{3/2}=\frac{14}{3}x^{3/2}\]</div></li>',
                 KONST.replace('{F}', r'F(x)=\frac{14}{3}x^{3/2}+C')], r'F(x)=\frac{14}{3}x^{3/2}+C'),
        ledtrad=r'<p>Skriv roten som en potens: \(\sqrt{x}=x^{1/2}\). Använd sedan potensregeln baklänges.</p>'),
}
BYT = {
    '3.283': [('s', r'<p class="facit-rubrik">Integrera båda termerna med potensregeln</p><p>Integrera de två termerna var för sig.</p><div class="facit-matte">\[\int16x^3\,dx=4x^4\]</div><div class="facit-matte">\[\int2x\,dx=x^2\]</div>',
               r'<p class="facit-rubrik">' + BAKLANGES + r'</p><p>Ta en term i taget.</p><div class="facit-matte">\[16x^3\ \text{ger}\ \frac{16x^4}{4}=4x^4,\qquad 2x\ \text{ger}\ \frac{2x^2}{2}=x^2\]</div>')],
    '2.1544': [('alternativ', 'Här har exponenten ökat. Det är en primitiv funktion, inte derivatan.',
                'Här har exponenten ökat med 1. När du deriverar ska den minska med 1.')],
    '3.31': [('s', '<p>Funktionens absoluta höjdläge kan inte bestämmas enbart från derivatan; olika primitiva funktioner är vertikalt förskjutna.</p>',
              '<p>Hur högt grafen ligger går inte att avgöra från derivatan. Funktioner med samma derivata kan skilja sig med en konstant, och då är graferna förskjutna i y-led.</p>')],
    '3.233': [('s', 'Eftersom alla primitiva funktioner till samma derivata skiljer sig med en konstant har alla möjliga grafer samma form och är endast förskjutna i y-led.',
               'Funktioner med samma derivata skiljer sig bara med en konstant. Därför har alla möjliga grafer samma form och är bara förskjutna i y-led.')],
    '3.416': [('t', r'<p>Figuren visar grafen till en primitiv funktion \(F\) till \(f\).</p>',
               r"<p>Figuren visar grafen till funktionen \(F\), och \(f\) är derivatan av \(F\): \(f(x)=F'(x)\).</p>")],
}


def main():
    k = Kortbyte('mato1')
    for uid, r in NYTT.items():
        q = k.kopia(uid)
        assert q['omr'] == 'primitiva' and q['svarstyp'] == 'text', uid
        q.update(r)
        k.byt(q)
    for uid, par in BYT.items():
        q = k.kopia(uid)
        for f, a, b in par:
            if f == 'alternativ':
                for alt in q['alternativ']:
                    if alt.get('kommentar') == a:
                        alt['kommentar'] = b
                continue
            if a not in q[f] and b in q[f]:
                continue
            assert q[f].count(a) == 1, (uid, f, a)
            q[f] = q[f].replace(a, b)
        k.byt(q)
    for uid, (omr, fam) in FLYTT.items():
        q = k.kopia(uid)
        if q['omr'] == omr:
            continue
        assert q['omr'] == FRAN[uid], (uid, q['omr'])
        lista = lambda v: [v] if isinstance(v, str) else list(v or [])  # 5.11 har en sträng; KG läser båda via lista()
        q['omrTidigare'] = list(dict.fromkeys(lista(q.get('omrTidigare')) + [q['omr']]))
        q['familjTidigare'] = list(dict.fromkeys(lista(q.get('familjTidigare')) + [q['familj']]))
        q.update(omr=omr, familj=fam, kap=3)
        k.byt(q)
    from collections import Counter
    aktuell = [k.nya.get(q['id'], q) for q in k.bank]
    for o in ('numerisk_derivering', 'extrempunkter', 'derivatan_och_grafen', A2, PV, IA, IB):
        U = [q for q in aktuell if q.get('omr') == o]
        print(o, len(U), sorted(Counter(q['traningsniva'] for q in U).items()))
    k.spara('--skriv' in sys.argv)


main()
