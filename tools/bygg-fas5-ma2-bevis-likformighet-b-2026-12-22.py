r"""Kvalitetslyft fas 5, Ma2c: bevis_likformighet, andra delen 3.253–3.410 (13 uppgifter, 2026-12-22).

Förut:
- Nivå 1-uppgifterna 3.253–3.314 hade lösa stycken eller rubriker utan matematik, till exempel ”Följ hörnens ordning”
  och ”Samma form men olika storlek”.
- 3.406 och 3.410 hade ”facit-metod”-stycken med ”Därför är” och ”Arean blir”, och svaren stod i löptext.
- Ledtrådarna hade hörn och sträckor utan matematikläge.

Nu:
- Varje facit är en steglista där rubriken visar vinklarna, kvoterna eller formeln som används.
- Svarsraderna i flervalsuppgifterna har samma text som det rätta alternativet.
- Delkort c i 3.410 räknar själv ut arean av \(CDP\).
- Delkort b i 3.406 och 3.410 motiverar likformigheten kort på nytt, i stället för att hänvisa till a.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-bevis-likformighet-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'bevis_likformighet'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def u_3_253(g):
    return enkel(
        [li(r'Samma vinklar: \(40^\circ\), \(60^\circ\) och \(80^\circ\) i båda',
            p('Trianglarna har parvis lika stora vinklar. Två par räcker för likformighet.'))],
        'Vinkel–vinkel',
        ledtrad='Jämför vinklarna. Vilket likformighetsfall bygger på vinklar?')


def u_3_254(g):
    return enkel(
        [li(r'Likbelägna vinklar: \(\angle ADE=\angle ABC\)',
            p(r'\(DE\parallel BC\), och linjen \(AB\) skär båda. Vinklarna vid \(D\) och \(B\) ligger i samma läge.'))],
        r'\(\angle ABC\)',
        ledtrad=r'\(AD\) ligger på samma linje som \(AB\), och \(DE\) är parallell med \(BC\).')


def u_3_255(g):
    return enkel(
        [li(r'Samma vinklar: \(\triangle ADE\sim\triangle ABC\)',
            p(r'Vinkeln \(A\) är gemensam, och \(DE\parallel BC\) ger lika vinklar vid \(D\) och \(B\).')),
         li(r'Olika storlek: \(DE\ne BC\)', p('Den lilla triangeln har kortare sidor. Trianglarna är likformiga men inte '
                                              'kongruenta.'))],
        r'\(\triangle ADE\sim\triangle ABC\)',
        ledtrad='Jämför vinklarna som bildas av de parallella linjerna. Är trianglarna lika stora?')


def u_3_256(g):
    return enkel(
        [li(r'Motsvarande sidor i samma ordning: \(AB\leftrightarrow DE\) och \(AC\leftrightarrow DF\)',
            p(r'Kvoterna har sidan i \(ABC\) i täljaren och den motsvarande sidan i \(DEF\) i nämnaren.'),
            mt(r'\frac{AB}{DE}=\frac{AC}{DF}'))],
        r'\(\dfrac{AB}{DE}=\dfrac{AC}{DF}\)',
        ledtrad='Para ihop motsvarande sidor innan du skriver kvoterna.')


def u_3_257(g):
    return enkel(
        [li(r'Kvoten för varje sidpar: \(\frac63\), \(\frac84\) och \(\frac{10}{5}\)', mt(r'\frac63=2'), mt(r'\frac84=2'),
            mt(r'\frac{10}{5}=2')),
         li(r'Tre par proportionella sidor: längdskalan \(2\)', p('Alla sidpar har samma kvot, så trianglarna har samma '
                                                                 'form.'))],
        'Ja',
        ledtrad='Para ihop sidorna i storleksordning och beräkna kvoten för varje par.')


def u_3_258(g):
    return enkel(
        [li(r'Den tredje vinkeln: \(180^\circ-u-v\) i båda trianglarna',
            p(r'Om två vinklar är \(u\) och \(v\) i båda trianglarna, blir den tredje lika stor i båda.'))],
        'Nej',
        ledtrad='Använd att vinkelsumman i varje triangel är 180°.')


def u_3_282(g):
    return enkel(
        [li(r'Vinkel–vinkel: två par lika vinklar, här \(42^\circ\) och \(63^\circ\)',
            p('Två trianglar är likformiga om två vinklar i den ena är lika stora som två vinklar i den andra. Den tredje '
              'vinkeln, 75°, blir då också lika, eftersom vinkelsumman är 180°.'))],
        'Vinkel–vinkel (V–V): två par lika stora vinklar')


def u_3_283(g):
    return enkel(
        [li(r'Likbelägna vinklar: \(\angle AED=\angle ACB\)',
            p(r'\(AC\) skär de parallella sträckorna \(DE\) och \(BC\). Vinklarna vid \(E\) och \(C\) ligger i samma läge.'))],
        r'\(\angle ACB\)',
        ledtrad=r'Vilken linje går genom \(E\) och \(C\)? Jämför vinklarna vid de två parallella sträckorna.')


def u_3_284(g):
    return enkel(
        [li(r'Hörnen \(B\leftrightarrow E\) och \(C\leftrightarrow F\) ger \(BC\leftrightarrow EF\)',
            p(r'Sidan mellan \(B\) och \(C\) motsvarar sidan mellan \(E\) och \(F\).'))],
        r'\(EF\)',
        ledtrad=r'Följ hörnens motsvarighet: \(B\) hör ihop med \(E\) och \(C\) med \(F\).')


def u_3_286(g):
    return enkel(
        [li(r'Vinkel–vinkel: ett par till, till exempel \(\angle B=\angle E\)',
            p(r'Är två vinklar lika är den tredje också lika, eftersom vinkelsumman är \(180^\circ\). Ett par räcker inte, '
              'för då kan formen fortfarande skilja sig.'))],
        'Ett ytterligare par vinklar är lika stora.',
        t=g['t'].replace('Beskriv vad du dessutom behöver visa om vinklarna.', 'Vad mer behöver du visa om vinklarna?'))


def u_3_314(g):
    return enkel(
        [li(r'Två par lika vinklar ger även det tredje: \(180^\circ-u-v\)',
            p('Då har trianglarna samma vinklar och samma form.'))],
        'Vinkel–vinkel (VV)')


def u_3_406(g):
    vv = [li(r'Vertikalvinklar: \(\angle APB=\angle CPD\)'),
          li(r'Alternatvinklar: \(\angle PAB=\angle PCD\)', p(r'\(AB\parallel CD\), och \(AC\) skär båda.')),
          li(r'Två par lika vinklar: \(\triangle PAB\sim\triangle PCD\)',
             p(r'Hörnen motsvarar varandra: \(A\) och \(C\), \(B\) och \(D\), \(P\) och \(P\).'))]
    b = [li(r'\(\triangle PAB\sim\triangle PCD\): \(\frac{PC}{AP}=\frac{CD}{AB}\)',
            p(r'Vertikalvinklarna vid \(P\) och alternatvinklarna vid \(A\) och \(C\) är lika.'),
            mt(r'\frac{PC}{4}=\frac{12{,}5}{5}')),
         li(r'Lös ut \(PC\): \(PC=\frac{4\cdot12{,}5}{5}\)', mt(r'PC=10\text{ cm}'))]
    return delfl(g, (vv, r'Vertikalvinklarna vid \(P\) och alternatvinklarna vid \(A\) och \(C\) är lika, så trianglarna '
                         r'är likformiga.', r'Använd en vinkel vid skärningspunkten och en vinkel som följer av '
                                            r'\(AB\parallel CD\).'),
                 (b, r'\(PC=10\) cm.', r'Hörnet \(A\) motsvarar \(C\), och \(B\) motsvarar \(D\).'),
                 ledtrad=r'<p>a) Använd en vinkel vid skärningspunkten och en vinkel som följer av \(AB\parallel CD\).</p>'
                         r'<p>b) Hörnet \(A\) motsvarar \(C\), och \(B\) motsvarar \(D\).</p>')


def u_3_410(g):
    lik = li(r'Två par lika vinklar: \(\triangle PAB\sim\triangle PCD\)',
             p(r'Vertikalvinklarna vid \(P\) är lika, och \(AB\parallel CD\) ger lika alternatvinklar vid \(A\) och \(C\).'))
    a = [lik, li(r'Motsvarande sidor: \(\frac{AP}{PC}=\frac{AB}{CD}\)', mt(r'\frac{AP}{PC}=\frac{18}{8}'),
                 mt(r'\frac{AP}{PC}=\frac94'))]
    skala = li(r'Längdskalan från \(PAB\) till \(PCD\): \(\frac{8}{18}=\frac49\)',
               p(r'\(CD\) motsvarar \(AB\).'))
    area = li(r'Areaskalan \(=\left(\frac49\right)^2\)', mt(r'81\cdot\left(\frac49\right)^2=81\cdot\frac{16}{81}'),
              mt(r'81\cdot\frac{16}{81}=16\text{ cm}^2'))
    b = [lik, skala, area]
    c = [lik, skala, area,
         li(r'Höjden från \(P\) mot \(AB\): \(\frac{18\cdot h_1}{2}=81\)', mt(r'h_1=\frac{2\cdot81}{18}'), mt(r'h_1=9\text{ cm}')),
         li(r'Höjden från \(P\) mot \(CD\): \(\frac{8\cdot h_2}{2}=16\)', mt(r'h_2=\frac{2\cdot16}{8}'), mt(r'h_2=4\text{ cm}')),
         li(r'Trapetsens höjd: \(h_1+h_2\)', mt(r'9+4=13\text{ cm}')),
         li(r'Parallelltrapetsens area: \(\frac{(a+b)\cdot h}{2}\)', mt(r'\frac{(18+8)\cdot13}{2}'),
            mt(r'\frac{26\cdot13}{2}=169\text{ cm}^2'))]
    return delfl(g, (a, r'\(\dfrac{AP}{PC}=\dfrac94\).', 'Undersök trianglarna på var sin sida om skärningspunkten.'),
                 (b, '16 cm².', 'Areaskalan är längdskalan i kvadrat. Vilka sidor motsvarar varandra?'),
                 (c, '169 cm².', r'Bestäm avstånden från \(P\) till de två parallella sidorna med hjälp av '
                                 r'triangelareorna.'),
                 ledtrad=r'<p>a) Undersök trianglarna på var sin sida om skärningspunkten.</p>'
                         r'<p>b) Areaskalan är längdskalan i kvadrat.</p>'
                         r'<p>c) Bestäm avstånden från \(P\) till de två parallella sidorna med hjälp av triangelareorna.</p>')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
