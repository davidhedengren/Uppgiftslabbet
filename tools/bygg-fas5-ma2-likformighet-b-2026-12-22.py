r"""Kvalitetslyft fas 5, Ma2c: likformighet, andra delen 3.209–3.404 (13 uppgifter, 2026-12-22).

Förut:
- Facit 3.398–3.404 hade bara ”facit-metod”-stycken, med räkningar i löptext som ”Alltså 15x = 9x + 72, så”.
- Andra facit hade rubriker utan matematik, till exempel ”Areaskalan”, ”Längdskalan” och ”Räkna x”, och 3.247 hade ⇒.
- Ledtrådar utan delar började med ”a)” (3.399, 3.400), och bokstäver stod utan matematikläge.

Nu:
- Stegfacit där proportionen står i rubriken, till exempel ”Likformiga trianglar:
  \(\frac{x}{x+8}=\frac{9}{15}\)”.
- Varje räkning står på en egen rad.
- Senare delar räknar själva om det de behöver: \(DB\) i 3.402 b och arean i 3.404 b.
- 3.398 b räknar omkretsen med längdskalan direkt.
- Ledtrådarna har bokstäverna i matematikläge.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-likformighet-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'likformighet'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def ensam(steg, svar, ledtrad):
    """Uppgift med ett enda delkort: samma facit och ledtråd i uppgiften och delkortet."""
    f = facit(steg, svar)
    return dict(s=f, ledtrad=p(ledtrad), delar=[dict(s=f, ledtrad=p(ledtrad))])


def u_3_209(g):
    return enkel(
        [li(r'Para ihop motsvarande sidor: \(DE\leftrightarrow AB\), \(DF\leftrightarrow AC\), \(EF\leftrightarrow BC\)',
            p('Triangeln är vriden, så gå efter hörnens namn och inte efter hur sidorna ligger.')),
         li(r'Längdskalan: \(\frac96=\frac{12}{8}\)', mt(r'\frac96=1{,}5'), mt(r'\frac{12}{8}=1{,}5')),
         li(r'\(x\) motsvarar sidan \(10\): \(x=1{,}5\cdot10\)', mt(r'x=15'))],
        r'\(x=15\)')


def u_3_246(g):
    return enkel(
        [li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'3^2=9')),
         li(r'Den stora arean \(=8\cdot9\)', mt(r'8\cdot9=72'))],
        '72 cm².')


def u_3_247(g):
    return enkel(
        [li(r'Areaskalan \(=\frac{100}{25}\)', mt(r'\frac{100}{25}=4')),
         li(r'Areaskalan \(=k^2\), där \(k\) är längdskalan', mt(r'k^2=4'), mt(r'k=\sqrt4'), mt(r'k=2'))],
        '2')


def u_3_297(g):
    return enkel(
        [li(r'\(PQ\) motsvarar \(KL\)', p('Längdskalan 2 betyder att varje sida i den stora triangeln är dubbelt så lång.')),
         li(r'\(PQ=2\cdot KL\)', mt(r'PQ=2\cdot7'), mt(r'PQ=14'))],
        '14 cm')


def u_3_311(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{DE}{AB}=\frac{10}{4}\)', mt(r'\frac{10}{4}=2{,}5')),
         li(r'\(DF\) motsvarar \(AC\): \(DF=2{,}5\cdot7\)', mt(r'DF=17{,}5'))],
        '17,5 cm')


def u_3_335(g):
    return enkel(
        [li(r'Längdskalan ur baserna: \(\frac{10}{4}\)', mt(r'\frac{10}{4}=2{,}5')),
         li(r'\(x\) motsvarar sidan \(6\): \(x=2{,}5\cdot6\)', mt(r'x=15'))],
        r'\(x=15\)')


def u_3_398(g):
    k = li(r'Längdskalan: \(\frac{KL}{PQ}=\frac{10}{4}\)', p(r'\(KL\) motsvarar \(PQ\) eftersom \(K\leftrightarrow P\) och '
                                                        r'\(L\leftrightarrow Q\).'), mt(r'\frac{10}{4}=2{,}5'))
    a = [k, li(r'\(MK\) motsvarar \(RP\): \(MK=2{,}5\cdot8\)', mt(r'MK=20\text{ cm}'))]
    b = [k, li(r'Omkretsen ändras med samma längdskala: \(2{,}5\cdot(4+6+8)\)', mt(r'2{,}5\cdot18=45\text{ cm}'))]
    return delf(g, (a, r'\(MK=20\) cm.'), (b, '45 cm.'))


def u_3_399(g):
    return ensam(
        [li(r'Likformiga trianglar: båda är rätvinkliga och har samma vinkel mot marken',
            p('Trädet och staven står lodrätt, och solstrålarna är parallella. Två vinklar är lika, så trianglarna är '
              'likformiga.')),
         li(r'Motsvarande sidor: \(\frac{h}{7{,}6}=\frac{1{,}5}{1{,}2}\)', mt(r'h=\frac{7{,}6\cdot1{,}5}{1{,}2}'),
            mt(r'h=9{,}5\text{ m}'))],
        'Trädet är 9,5 m högt.',
        'Jämför höjd med skugglängd för både trädet och staven.')


def u_3_400(g):
    return ensam(
        [li(r'\(DE\parallel AB\) ger likformiga trianglar \(CDE\) och \(CAB\)',
            p(r'Vinkeln vid \(C\) är gemensam, och \(DE\) och \(AB\) är parallella. Sätt \(CD=x\), så \(CA=x+8\).')),
         li(r'Likformiga trianglar: \(\frac{x}{x+8}=\frac{9}{15}\)', mt(r'15x=9(x+8)'), mt(r'15x=9x+72'), mt(r'6x=72'),
            mt(r'x=12'))],
        'Ån är 12 m bred.',
        r'Skriv hela \(CA\) som \(x+8\). Jämför trianglarna \(CDE\) och \(CAB\).')


def u_3_401(g):
    a = [li(r'Likformiga trianglar \(BED\) och \(BAC\)',
            p(r'Båda är rätvinkliga och har vinkeln vid \(B\) gemensam. \(AB=4+6=10\) m.')),
         li(r'Motsvarande sidor: \(\frac{AC}{10}=\frac{3{,}6}{6}\)', mt(r'AC=\frac{10\cdot3{,}6}{6}'), mt(r'AC=6\text{ m}'))]
    b = [li(r'Avståndet till den låga änden: \(FB=EB-EF\)', mt(r'FB=6-3=3\text{ m}')),
         li(r'Likformiga trianglar: \(\frac{FG}{3}=\frac{3{,}6}{6}\)', p(r'Trianglarna \(BFG\) och \(BED\) är likformiga.'),
            mt(r'FG=\frac{3\cdot3{,}6}{6}'), mt(r'FG=1{,}8\text{ m}'))]
    return delfl(g, (a, r'\(AC=6\) m.', r'Jämför avstånden till takets låga ände \(B\).'),
                 (b, r'\(FG=1{,}8\) m.', r'Hur långt är det från \(F\) till den låga änden \(B\)?'),
                 ledtrad=r'Jämför avstånden till takets låga ände \(B\).')


def u_3_402(g):
    x = [li(r'Likformiga trianglar \(BDE\) och \(BCA\)',
            p(r'Båda är rätvinkliga och har vinkeln vid \(B\) gemensam. Sätt \(DB=x\), så \(CB=x+1{,}2\).')),
         li(r'Motsvarande sidor: \(\frac{x}{x+1{,}2}=\frac{1{,}5}{2{,}4}\)', mt(r'2{,}4x=1{,}5(x+1{,}2)'),
            mt(r'2{,}4x=1{,}5x+1{,}8'), mt(r'0{,}9x=1{,}8'), mt(r'x=2{,}0\text{ m}'))]
    b = x + [li(r'Hela taklinjen: \(CB=CD+DB\)', mt(r'CB=1{,}2+2{,}0'), mt(r'CB=3{,}2\text{ m}'))]
    return delfl(g, (x, r'\(DB=2{,}0\) m.', r'Jämför \(DB\) med hela \(CB\), inte med bara \(CD\).'),
                 (b, r'\(CB=3{,}2\) m.', r'Bestäm först \(DB\). Lägg sedan ihop de två delarna av taklinjen.'),
                 ledtrad=r'Jämför \(DB\) med hela \(CB\), inte med bara \(CD\).')


def u_3_403(g):
    a = [li(r'Den stora triangelns bas är \(6+x\)', p(r'Kalla skuggan \(x\). Lampans stolpe och personen står lodrätt, '
                                                    r'så trianglarna är likformiga.')),
         li(r'Likformiga trianglar: \(\frac{1{,}6}{x}=\frac{4{,}8}{6+x}\)', mt(r'1{,}6(6+x)=4{,}8x'),
            mt(r'9{,}6+1{,}6x=4{,}8x'), mt(r'9{,}6=3{,}2x'), mt(r'x=3{,}0\text{ m}'))]
    b = [li(r'Den stora triangelns bas är \(8{,}0+s\)', p(r'Kalla den nya skuggan \(s\).')),
         li(r'Likformiga trianglar: \(\frac{1{,}6}{s}=\frac{4{,}8}{8{,}0+s}\)', mt(r'1{,}6(8{,}0+s)=4{,}8s'),
            mt(r'12{,}8+1{,}6s=4{,}8s'), mt(r'12{,}8=3{,}2s'), mt(r's=4{,}0\text{ m}'),
            p('Lampan är tre gånger så högt upp som personen, så skuggan blir alltid halva avståndet till stolpen.'))]
    return delf(g, (a, 'Skuggan är 3,0 m.'), (b, 'Skuggan är 4,0 m.'))


def u_3_404(g):
    a = [li(r'Längdskalan från \(CDE\) till \(CAB\): \(\frac{CA}{CD}=\frac96\)', p(r'\(CA=6+3=9\) cm.'),
            mt(r'\frac96=\frac32')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'\left(\frac32\right)^2=\frac94')),
         li(r'Arean av \(ABC\): \(24\cdot\frac94\)', mt(r'24\cdot\frac94=54\text{ cm}^2'))]
    b = a + [li(r'Fyrhörningen är den stora triangeln utan \(CDE\): \(54-24\)', mt(r'54-24=30\text{ cm}^2'))]
    return delf(g, (a, '54 cm².'), (b, '30 cm².'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
