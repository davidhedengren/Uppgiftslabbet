r"""Kvalitetslyft fas 5, Ma2c: topptriangel_transversal, första delen 3.08–3.186 (18 uppgifter, 2026-12-22).

Förut:
- Facit var löpande text med stycken som ”\[12/4=3\].”, eller hade rubriker utan matematik.
- Exempel på rubriker: ”Topptriangelsatsen”, ”Räkna AB” och ”Areaskalan”.
- Det fanns ⇒-kedjor med \quad.
- Ledtrådarna skrev sträckor som AB=AD+DB utan matematikläge.

Nu:
- Satsen står utskriven i rubriken: ”Topptriangelsatsen: \(\frac{DE}{BC}=\frac{AD}{AB}\)” eller
  ”Transversalsatsen: \(\frac{AD}{DB}=\frac{AE}{EC}\)”.
- Varje räkning står på en egen rad.
- Ledtrådarna har sträckorna i matematikläge.
- 3.99 och 3.176 får egna delfacit, och del b räknar själv om längdskalan.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-topptriangel-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'topptriangel_transversal'
TT = r'Topptriangelsatsen: \(\frac{DE}{BC}=\frac{AD}{AB}\)'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def hel(a, b, s):
    return li(rf'Hela sidan \(AB=AD+DB\)', mt(rf'AB={a}+{b}={s}'))


def u_3_08(g):
    return enkel(
        [hel(4, 8, 12),
         li(TT, p(r'\(DE\parallel BC\), så triangeln \(ADE\) är likformig med \(ABC\).'), mt(r'\frac{5}{BC}=\frac{4}{12}'),
            mt(r'BC=\frac{5\cdot12}{4}'), mt(r'BC=15'))],
        r'\(BC=15\).',
        ledtrad=r'\(AB=AD+DB\). Jämför sedan den lilla och den stora triangeln.')


def u_3_36(g):
    return enkel(
        [li(r'Areaskalan: \(\frac{27}{75}\)', mt(r'\frac{27}{75}=\frac{9}{25}')),
         li(r'Längdskalan \(=\sqrt{\text{areaskalan}}\)', mt(r'\sqrt{\frac{9}{25}}=\frac35')),
         li(r'Längdskalan gäller \(AD\) och \(AB\): \(\frac{AD}{AB}=\frac35\)', mt(r'\frac{6}{AB}=\frac35'),
            mt(r'AB=\frac{5\cdot6}{3}'), mt(r'AB=10')),
         li(r'\(DB=AB-AD\)', mt(r'DB=10-6=4'))],
        '4 cm', t=g['t'].replace(r'Dessutom är \(AD=6\) cm.', r'Sträckan \(AD\) är 6 cm.'),
        ledtrad=r'Areaskalan är kvadraten på längdskalan. Ta därför kvadratroten ur \(\frac{27}{75}\).')


def u_3_69(g):
    return enkel(
        [li(r'\(D\) är mittpunkt: \(\frac{AD}{AB}=\frac{5}{10}\)', mt(r'\frac{5}{10}=\frac12'),
            p(r'\(DE\parallel BC\), så triangeln \(ADE\) är en halvering av \(ABC\).')),
         li(r'\(BC\) är dubbelt så lång som \(DE\)', mt(r'BC=2\cdot8'), mt(r'BC=16'))],
        '16 cm', t=g['t'].replace(r'Dessutom är \(DE=8\) cm.', r'Sträckan \(DE\) är 8 cm.'),
        ledtrad=r'\(D\) är mittpunkt. Hur många gånger större är hela triangeln än den lilla?')


def u_3_97(g):
    return enkel(
        [hel(4, 6, 10),
         li(r'Topptriangelsatsen: \(\frac{AD}{AB}=\frac{AE}{AC}\)', mt(r'\frac{4}{10}=\frac{5}{AC}'),
            mt(r'AC=\frac{5\cdot10}{4}'), mt(r'AC=12{,}5')),
         li(r'\(EC=AC-AE\)', mt(r'EC=12{,}5-5'), mt(r'EC=7{,}5\text{ cm}'))],
        r'\(EC=7{,}5\) cm.',
        ledtrad=r'Parallelliteten ger \(\frac{AD}{AB}=\frac{AE}{AC}\). Glöm inte att \(EC=AC-AE\).')


def u_3_98(g):
    return enkel(
        [hel(4, 6, 10),
         li(TT, mt(r'\frac{6}{BC}=\frac{4}{10}'), mt(r'BC=\frac{6\cdot10}{4}'), mt(r'BC=15'))],
        r'\(BC=15\)',
        ledtrad=r'Bestäm först hela sidan \(AB\) och därefter längdskalan.')


def u_3_99(g):
    k = li(r'Längdskalan från \(CDE\) till \(CAB\): \(\frac{CA}{CD}\)', mt(r'\frac{5+10}{5}=3'),
           p(r'\(DE\parallel AB\), så trianglarna är likformiga.'))
    a = [k, li(r'\(AB=3\cdot DE\)', mt(r'AB=3\cdot6'), mt(r'AB=18'))]
    b = [k, li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'3^2=9')),
         li(r'Hela arean \(=9\cdot12\)', mt(r'9\cdot12=108'))]
    return delfl(g, (a, r'\(AB=18\)', r'Jämför \(CD\) med hela sidan \(CA\).'),
                 (b, 'Arean är 108.', 'Hur förhåller sig areaskalan till längdskalan?'),
                 ledtrad='Bestäm först längdskalan. Areaskalan är sedan kvadraten på längdskalan.')


def u_3_100(g):
    return enkel(
        [li(r'Längdskalan från \(ADE\) till \(ABC\): \(\frac{AB}{AD}\)', mt(r'\frac{6+4}{6}=\frac53')),
         li(r'\(BC=\frac53\cdot DE\)', mt(r'BC=\frac53\cdot7{,}2'), mt(r'BC=12'))],
        '12 cm', t=g['t'].replace(r'Dessutom är \(DE=7,2\) cm.', r'Sträckan \(DE\) är 7,2 cm.'),
        ledtrad=r'Använd \(\frac{DE}{BC}=\frac{AD}{AB}\).')


def u_3_101(g):
    return enkel(
        [li(r'Hela sidorna: \(AB=6+3\) och \(AC=8+4\)', mt(r'AB=9'), mt(r'AC=12')),
         li(r'Jämför \(\frac{AD}{AB}\) och \(\frac{AE}{AC}\)', mt(r'\frac{AD}{AB}=\frac69=\frac23'),
            mt(r'\frac{AE}{AC}=\frac{8}{12}=\frac23')),
         li(r'Omvändningen av topptriangelsatsen: lika kvoter ger \(DE\parallel BC\)',
            p('Sidorna delas i samma förhållande.'))],
        'Ja.',
        ledtrad=r'Jämför \(\frac{AD}{AB}\) med \(\frac{AE}{AC}\). Om kvoterna är lika gäller omvändningen av '
                r'topptriangelsatsen.')


def u_3_102(g):
    return enkel(
        [hel(4, 6, 10),
         li(TT, mt(r'\frac{5}{BC}=\frac{4}{10}'), mt(r'BC=\frac{5\cdot10}{4}'), mt(r'BC=12{,}5'))],
        r'\(BC=12{,}5\).',
        ledtrad=r'\(AB=AD+DB\) och \(\frac{DE}{BC}=\frac{AD}{AB}\).')


def u_3_110(g):
    return enkel(
        [li(r'Hela sidorna: \(AB=4+6=10\) och \(AC=x+9\)'),
         li(r'Topptriangelsatsen: \(\frac{AD}{AB}=\frac{AE}{AC}\)', mt(r'\frac{4}{10}=\frac{x}{x+9}'),
            mt(r'4(x+9)=10x'), mt(r'4x+36=10x'), mt(r'36=6x'), mt(r'x=6'))],
        r'\(x=6\).',
        ledtrad=r'Parallelliteten ger \(\frac{AD}{AB}=\frac{AE}{AC}\). Skriv \(AC=x+9\).')


def u_3_131(g):
    return enkel(
        [hel(6, 3, 9),
         li(TT, p('Triangeln är vänd med spetsen nedåt, men satsen gäller på samma sätt.'), mt(r'\frac{8}{BC}=\frac{6}{9}'),
            mt(r'BC=\frac{8\cdot9}{6}'), mt(r'BC=12'))],
        r'\(BC=12\).',
        ledtrad=r'\(AB=AD+DB\). Använd sedan likformighet.')


def u_3_162(g):
    return enkel(
        [li(r'Transversalsatsen: \(\frac{AD}{DB}=\frac{AE}{EC}\)', mt(r'\frac46=\frac x9'), mt(r'x=\frac{4\cdot9}{6}'),
            mt(r'x=6')),
         li(r'Längdskalan från \(ADE\) till \(ABC\): \(\frac{AB}{AD}\)', mt(r'\frac{10}{4}=2{,}5')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'2{,}5^2=6{,}25')),
         li(r'Hela arean \(=8\cdot6{,}25\)', mt(r'8\cdot6{,}25=50'))],
        r'\(x=6\), arean är 50 areaenheter')


def u_3_163(g):
    return enkel(
        [li(TT, p(r'Här är \(AB\) given direkt.'), mt(r'\frac{DE}{12}=\frac58'), mt(r'DE=\frac{12\cdot5}{8}'),
            mt(r'DE=7{,}5'))],
        r'\(DE=7{,}5\)')


def u_3_164(g):
    return enkel(
        [li(r'Längdskalan från \(CDE\) till \(CAB\): \(\frac{CA}{CD}\)', mt(r'\frac{4+6}{4}=2{,}5')),
         li(r'\(AB=2{,}5\cdot DE\)', mt(r'AB=2{,}5\cdot5'), mt(r'AB=12{,}5')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'2{,}5^2=6{,}25'), mt(r'6\cdot6{,}25=37{,}5'))],
        r'\(AB=12{,}5\), arean är 37,5')


def u_3_165(g):
    return enkel(
        [hel(2, 6, 8),
         li(TT, mt(r'\frac{3}{BC}=\frac{2}{8}'), mt(r'BC=\frac{3\cdot8}{2}'), mt(r'BC=12'))],
        r'\(BC=12\).')


def u_3_176(g):
    k = li(r'Topptriangelsatsen: \(\frac{AD}{AB}=\frac{4}{4+6}\)', mt(r'\frac{4}{10}=\frac25'))
    a = [k, li(r'\(AE\) är lika stor del av \(AC\): \(AE=\frac25\cdot15\)', mt(r'AE=6'))]
    b = [k, li(r'\(DE\) är lika stor del av \(BC\): \(\frac{8}{BC}=\frac25\)', mt(r'BC=\frac{8\cdot5}{2}'), mt(r'BC=20'))]
    return delfl(g, (a, r'\(AE=6\)', r'Hur stor del av \(AB\) är \(AD\)? Samma del av \(AC\) är \(AE\).'),
                 (b, r'\(BC=20\)', r'Jämför \(AD\) med hela \(AB\). Samma skala gäller för \(DE\) och \(BC\).'),
                 ledtrad=r'Beräkna först \(AB=AD+DB\). Eftersom \(DE\parallel BC\) är trianglarna likformiga.')


def u_3_185(g):
    return enkel(
        [hel(5, 5, 10),
         li(TT, p(r'\(D\) är mittpunkt, så \(DE\) är hälften av \(BC\).'), mt(r'\frac{7}{BC}=\frac{5}{10}'),
            mt(r'BC=\frac{7\cdot10}{5}'), mt(r'BC=14'))],
        r'\(BC=14\).')


def u_3_186(g):
    return enkel(
        [li(r'Transversalsatsen: \(\frac{AD}{DB}=\frac{AE}{EC}\)', mt(r'\frac35=\frac{6}{EC}'), mt(r'3\cdot EC=30'),
            mt(r'EC=10'))],
        r'\(EC=10\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
