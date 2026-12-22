r"""Kvalitetslyft fas 5, Ma2c: topptriangel_transversal, andra delen 3.259–3.513 (22 uppgifter, 2026-12-22).

Förut:
- Facit 3.393–3.408 bestod av ”facit-metod”-stycken med räkningar i löptext, till exempel ”DE/15 = 4/10, så”.
- 3.482–3.498 hade ⇒- och ⇔-kedjor.
- Andra facit hade rubriker utan matematik, till exempel ”Räkna AE” och ”Multiplicera DE med längdskalan”.
- Ledtrådar till uppgifter med ett enda delkort började med ”a)”, och sträckor stod utan matematikläge.

Nu:
- Satsen står utskriven i rubriken: ”Topptriangelsatsen: …” eller ”Transversalsatsen: …”.
- Varje räkning står på en egen rad.
- 3.489 löser andragradsekvationen med pq-formeln i egna steg.
- Senare delar räknar själva om det de behöver: längdskalan i 3.396 b, \(x\) i 3.408 b och lampans höjd i 3.498 b.
- Ledtrådarna har sträckor i matematikläge, utan ”a)” på ensamma delkort.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-topptriangel-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'topptriangel_transversal'
TT = r'Topptriangelsatsen: \(\frac{DE}{BC}=\frac{AD}{AB}\)'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def ensam(steg, svar, ledtrad):
    f = facit(steg, svar)
    return dict(s=f, ledtrad=p(ledtrad), delar=[dict(s=f, ledtrad=p(ledtrad))])


def u_3_259(g):
    return enkel(
        [li(TT, p(r'\(DE\parallel BC\), så triangeln \(ADE\) är likformig med \(ABC\).'), mt(r'\frac{4}{BC}=\frac39'),
            mt(r'BC=\frac{4\cdot9}{3}'), mt(r'BC=12'))],
        r'\(BC=12\)',
        ledtrad=r'\(DE\) och \(BC\) är motsvarande sidor. Bestäm först längdskalan med \(AB\) och \(AD\).')


def u_3_260(g):
    return enkel(
        [li(r'Hela sidan \(AB=5+5\)', mt(r'AB=10')),
         li(r'Topptriangelsatsen: \(\frac{AE}{AC}=\frac{AD}{AB}\)', mt(r'\frac{AE}{14}=\frac{5}{10}'),
            mt(r'AE=\frac{14\cdot5}{10}'), mt(r'AE=7'))],
        '7.',
        ledtrad=r'Beräkna först \(AB\). Använd sedan att den lilla och den stora triangeln är likformiga.')


def u_3_261(g):
    return enkel(
        [li(r'Topptriangelsatsen: \(\frac{AD}{AB}=\frac{AE}{AC}\)', p(r'\(DE\parallel BC\) gör triangeln \(ADE\) likformig '
                                                                     r'med \(ABC\).'),
            mt(r'\frac{4}{10}=\frac{6}{AC}'), mt(r'AC=\frac{6\cdot10}{4}'), mt(r'AC=15'))],
        '15',
        ledtrad=r'Skriv en proportion med \(\frac{AD}{AB}\) och \(\frac{AE}{AC}\).')


def u_3_262(g):
    return enkel(
        [li(r'\(DE\) motsvarar \(BC\): \(DE=0{,}4\cdot BC\)', p('Alla längder i den lilla triangeln är 0,4 gånger '
                                                              'motsvarande längder i den stora.'),
            mt(r'DE=0{,}4\cdot20'), mt(r'DE=8'))],
        '8.',
        ledtrad=r'\(DE\) motsvarar \(BC\). Multiplicera den stora längden med längdskalan.')


def u_3_298(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{AB}{AD}=\frac93\)', mt(r'\frac93=3')),
         li(r'\(BC=3\cdot DE\)', mt(r'BC=3\cdot4'), mt(r'BC=12'))],
        '12',
        ledtrad=r'Jämför \(AB\) med \(AD\) för att få längdskalan.')


def u_3_313(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{AB}{AD}=\frac{11}{4}\)', p(r'\(DE\parallel BC\), så trianglarna \(ADE\) och \(ABC\) '
                                                            r'är likformiga.'),
            mt(r'\frac{11}{4}=2{,}75')),
         li(r'\(BC=2{,}75\cdot DE\)', mt(r'BC=2{,}75\cdot6'), mt(r'BC=16{,}5'))],
        r'\(BC=16{,}5\)',
        ledtrad=r'Jämför \(AD\) med hela \(AB\).')


def u_3_323(g):
    return enkel(
        [li(r'\(D\) är mittpunkt: \(\frac{AB}{AD}=2\)', p('Den stora triangeln har dubbelt så långa sidor.')),
         li(r'\(BC=2\cdot DE\)', mt(r'BC=2\cdot5'), mt(r'BC=10'))],
        r'\(BC=10\)',
        ledtrad=r'Om \(D\) är mittpunkt, hur många gånger längre är sidorna i den stora triangeln?')


def u_3_359(g):
    return enkel(
        [li(r'Topptriangelsatsen: \(\frac{AE}{AC}=\frac{AD}{AB}\)', mt(r'\frac{6}{15}=0{,}4')),
         li(r'\(AE=0{,}4\cdot AC\)', mt(r'AE=0{,}4\cdot20'), mt(r'AE=8'))],
        r'\(AE=8\)',
        ledtrad=r'Hur stor del av \(AB\) är \(AD\)? \(E\) delar \(AC\) i samma förhållande.')


def u_3_393(g):
    return ensam(
        [li(r'Hela sidan \(CA=CD+DA\)', mt(r'CA=4+6=10')),
         li(r'Topptriangelsatsen: \(\frac{DE}{AB}=\frac{CD}{CA}\)', mt(r'\frac{DE}{15}=\frac{4}{10}'),
            mt(r'DE=\frac{15\cdot4}{10}'), mt(r'DE=6\text{ cm}'))],
        r'\(DE=6\) cm.',
        r'Börja med att bestämma hela sidan \(CA\). Jämför sedan den lilla och den stora triangeln.')


def u_3_394(g):
    return ensam(
        [li(r'Transversalsatsen: \(\frac{EB}{CE}=\frac{DA}{CD}\)', p('Det sökta måttet är den nedre delen, inte hela sidan.'),
            mt(r'\frac{EB}{7{,}5}=\frac35'), mt(r'EB=\frac{7{,}5\cdot3}{5}'), mt(r'EB=4{,}5\text{ cm}'))],
        r'\(EB=4{,}5\) cm.',
        r'Det sökta måttet är den nedre delen \(EB\), inte hela sidan \(CB\).')


def u_3_395(g):
    return ensam(
        [li(r'Transversalsatsen: \(\frac{CD}{DA}=\frac{CE}{EB}\)', mt(r'\frac96=\frac{CE}{8}'), mt(r'CE=\frac{9\cdot8}{6}'),
            mt(r'CE=12\text{ cm}'))],
        r'\(CE=12\) cm.',
        'Jämför den övre och den nedre delen på samma sida, i samma ordning på båda sidorna.')


def u_3_396(g):
    k = li(r'Längdskalan från \(ABC\) till \(ADE\): \(\frac{AD}{AB}=\frac{6}{15}\)', mt(r'\frac{6}{15}=0{,}4'),
           p(r'\(A\) är den gemensamma spetsen, och \(DE\) motsvarar \(BC\).'))
    a = [k, li(r'\(DE=0{,}4\cdot BC\)', mt(r'DE=0{,}4\cdot25'), mt(r'DE=10\text{ cm}'))]
    b = [k, li(r'\(AE=0{,}4\cdot AC\)', mt(r'AE=0{,}4\cdot20'), mt(r'AE=8\text{ cm}')),
         li(r'\(EC=AC-AE\)', mt(r'EC=20-8'), mt(r'EC=12\text{ cm}'))]
    return delfl(g, (a, r'\(DE=10\) cm.', r'Här är \(A\) den gemensamma spetsen. Vilken sida motsvarar \(BC\)?'),
                 (b, r'\(EC=12\) cm.', r'Bestäm \(AE\) och subtrahera sedan från hela \(AC\).'),
                 ledtrad=r'Här är \(A\) den gemensamma spetsen. Vilken sida motsvarar \(BC\)?')


def u_3_397(g):
    return ensam(
        [li(r'Hela sidan \(AC=2x+x\)', mt(r'AC=3x')),
         li(r'Längdskalan från \(CAB\) till \(CED\): \(\frac{CE}{CA}=\frac{x}{3x}\)', mt(r'\frac{x}{3x}=\frac13'),
            p(r'\(x\) förkortas bort, så skalan är \(\frac13\) vad \(x\) än är.')),
         li(r'\(DE=\frac13\cdot AB\)', mt(r'DE=\frac93'), mt(r'DE=3\text{ cm}'))],
        r'\(DE=3\) cm. Skalan är \(\frac{x}{3x}=\frac13\), så \(x\) förkortas bort.',
        r'Den stora triangeln har hela \(AC\) som sida. Skriv den i termer av \(x\).')


def u_3_405(g):
    a = [li(r'Hela sidan \(CF=CD+DF\)', mt(r'CF=4+3=7')),
         li(r'Likformiga trianglar \(CDE\) och \(CFG\): \(\frac{FG}{DE}=\frac{CF}{CD}\)', mt(r'\frac{FG}{6}=\frac74'),
            mt(r'FG=\frac{6\cdot7}{4}'), mt(r'FG=10{,}5\text{ cm}'))]
    b = [li(r'Hela sidan \(CA=CD+DF+FA\)', mt(r'CA=4+3+5=12')),
         li(r'Likformiga trianglar \(CDE\) och \(CAB\): \(\frac{AB}{DE}=\frac{CA}{CD}\)', mt(r'\frac{AB}{6}=\frac{12}{4}'),
            mt(r'AB=\frac{6\cdot12}{4}'), mt(r'AB=18\text{ cm}'))]
    return delfl(g, (a, r'\(FG=10{,}5\) cm.', r'Använd hela \(CF\) när du jämför \(CDE\) med \(CFG\).'),
                 (b, r'\(AB=18\) cm.', r'Jämför \(CDE\) med den yttersta triangeln \(CAB\).'),
                 ledtrad=r'Använd hela \(CF\) när du jämför \(CDE\) med \(CFG\).')


def u_3_407(g):
    a = [li(r'Felix jämför \(CD\) med \(DA\)', p(r'\(DA\) är bara den nedre delen av sidan. Den stora triangelns sida är '
                                                r'hela \(CA\).'), mt(r'CA=CD+DA=9')),
         li(r'Rätt proportion: \(\frac{DE}{AB}=\frac{CD}{CA}\)', p(r'När \(DE\) jämförs med \(AB\) ska \(CD\) jämföras '
                                                                  r'med hela \(CA\).'))]
    b = [li(r'Hela sidan \(CA=3+6\)', mt(r'CA=9')),
         li(r'Topptriangelsatsen: \(\frac{DE}{12}=\frac39\)', mt(r'DE=\frac{12\cdot3}{9}'), mt(r'DE=4\text{ cm}'))]
    r = delfl(g, (a, r'Felix jämför \(CD\) med \(DA\) i stället för med hela \(CA\).',
                     'Vilka hela sidor tillhör de två likformiga trianglarna?'),
                 (b, r'\(DE=4\) cm.', 'Skriv om proportionen så att den lilla och den stora triangeln jämförs.'),
                 ledtrad='Vilka hela sidor tillhör de två likformiga trianglarna?')
    byt = [(r'\), alltså är \(DE=6\) cm.”', r'\), så \(DE=6\) cm.”'),
           ('En elev skriver: ”DE/12 = 3/6, alltså är DE = 6 cm.”', 'Felix skriver: ”DE/12 = 3/6, så DE = 6 cm.”')]

    def ny_text(t):
        for fore, efter in byt:
            assert fore in t
            t = t.replace(fore, efter)
        return t
    r['t'] = ny_text(g['t'])
    for dd, gd in zip(r['delar'], g['spelDelar']):
        dd['t'] = ny_text(gd['t'])
    return r


def u_3_408(g):
    xsteg = [li(r'Transversalsatsen: \(\frac{DA}{CD}=\frac{EB}{CE}\)', mt(r'\frac{x+2}{6}=\frac{x-1}{3}'),
                mt(r'3(x+2)=6(x-1)'), mt(r'3x+6=6x-6'), mt(r'12=3x'), mt(r'x=4'),
                p(r'Villkoret \(x\gt1\) är uppfyllt, så alla sträckor blir positiva.'))]
    b = xsteg + [li(r'Delarna: \(DA=4+2\) och \(EB=4-1\)', mt(r'DA=6'), mt(r'EB=3')),
                 li(r'Hela sidorna', mt(r'AC=6+6=12\text{ cm}'), mt(r'BC=3+3=6\text{ cm}'))]
    return delfl(g, (xsteg, r'\(x=4\).', 'Jämför den nedre delen med den övre på båda sidorna.'),
                 (b, r'\(AC=12\) cm och \(BC=6\) cm.', r'Bestäm \(x\). Sätt in det i delarnas längder och lägg ihop '
                                                       r'hela sidorna.'),
                 ledtrad='Jämför den nedre delen med den övre på båda sidorna.')


def u_3_482(g):
    return enkel(
        [li(r'Staget är parallellt med golvet: likformiga trianglar',
            p(r'Den lilla triangeln vid toppen är likformig med hela stegen. Hela benet är \(x+40\) cm.')),
         li(r'Topptriangelsatsen: \(\frac{x}{x+40}=\frac{60}{90}\)', mt(r'90x=60(x+40)'), mt(r'90x=60x+2400'),
            mt(r'30x=2400'), mt(r'x=80'))],
        'Staget sitter 80 cm från toppen.')


def u_3_488(g):
    return enkel(
        [li(r'\(DE\parallel AB\): topptriangeln \(DEC\) är likformig med \(ABC\)',
            p(r'Kalla längdskalan \(k=\frac{CD}{CA}\). Areaskalan är då \(k^2\).')),
         li(r'Topptriangeln ska ha halva arean: \(k^2=\frac12\)', mt(r'k=\frac{1}{\sqrt2}')),
         li(r'\(CD=k\cdot CA\)', mt(r'CD=\frac{12}{\sqrt2}'), mt(r'CD=6\sqrt2\approx8{,}49\text{ cm}'),
            p(r'\(D\) ligger inte mitt på \(AC\): halva sträckan skulle bara ge en fjärdedel av arean.'))],
        r'\(CD=6\sqrt2\approx8{,}49\) cm')


def u_3_489(g):
    return enkel(
        [li(r'Transversalsatsen: \(\frac{AD}{DB}=\frac{AE}{EC}\)', mt(r'\frac{x}{x+5}=\frac4x'), mt(r'x^2=4(x+5)'),
            mt(r'x^2-4x-20=0')),
         li(r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)', p(r'Här är \(p=-4\) och \(q=-20\).')),
         li(r'Sätt in p och q: \(-\frac p2=2\)', mt(r'x=2\pm\sqrt{4+20}'), mt(r'x=2\pm\sqrt{24}'),
            mt(r'x=2\pm2\sqrt6')),
         li(r'Längden är positiv: \(x=2+2\sqrt6\)', mt(r'x\approx6{,}90'),
            p(r'Den andra lösningen, \(2-2\sqrt6\), är negativ.'))],
        r'\(x=2+2\sqrt6\approx6{,}90\) cm')


def u_3_497(g):
    return enkel(
        [li(r'Trianglarna \(ABS\) och \(CDS\) är likformiga',
            p(r'\(AB\parallel DC\), så vinkel \(SAB\) = vinkel \(SCD\) och vinkel \(SBA\) = vinkel \(SDC\) '
              r'(alternatvinklar).')),
         li(r'Längdskalan: \(\frac{AB}{DC}=\frac{12}{4}\)', mt(r'\frac{12}{4}=3')),
         li(r'Höjderna från \(S\): \(h_{AB}=3h_{DC}\) och \(h_{AB}+h_{DC}=8\)', mt(r'3h_{DC}+h_{DC}=8'),
            mt(r'h_{DC}=2'), mt(r'h_{AB}=6')),
         li(r'Arean av \(ABS\): \(\frac{12\cdot6}{2}\)', mt(r'\frac{12\cdot6}{2}=36\text{ cm}^2'))],
        '36 cm²')


def u_3_498(g):
    hsteg = [li(r'Lyktstolpen och personen är lodräta: topptriangel',
                p(r'Den stora triangeln har basen \(4{,}0+2{,}4=6{,}4\) m och höjden \(H\). Den lilla har basen 2,4 m och '
                  r'höjden 1,8 m.')),
             li(r'Topptriangelsatsen: \(\frac{H}{6{,}4}=\frac{1{,}8}{2{,}4}\)', mt(r'H=6{,}4\cdot0{,}75'),
                mt(r'H=4{,}8\text{ m}'))]
    b = hsteg + [li(r'Ny skugga \(s\) på avståndet \(6{,}0\) m: \(\frac{s}{6{,}0+s}=\frac{1{,}8}{4{,}8}\)',
                    mt(r'4{,}8s=1{,}8(6{,}0+s)'), mt(r'4{,}8s=10{,}8+1{,}8s'), mt(r'3s=10{,}8'), mt(r's=3{,}6\text{ m}'),
                    p('Skuggan blir 1,2 m längre när personen går 2 m bort.'))]
    return delf(g, (hsteg, '4,8 m.'), (b, '3,6 m.'))


def u_3_513(g):
    a = [li(r'Transversalsatsen: \(\frac{AD}{DB}=\frac{AE}{EC}\)', mt(r'\frac{2{,}4}{3{,}6}=\frac{3{,}0}{y}'),
            mt(r'y=\frac{3{,}0\cdot3{,}6}{2{,}4}'), mt(r'y=4{,}5\text{ m}'))]
    b = [li(r'Hela masten: \(AB=2{,}4+3{,}6\)', mt(r'AB=6{,}0')),
         li(TT, mt(r'\frac{DE}{5{,}0}=\frac{2{,}4}{6{,}0}'), mt(r'DE=0{,}4\cdot5{,}0'), mt(r'DE=2{,}0\text{ m}'))]
    return delf(g, (a, '4,5 m.'), (b, '2,0 m.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
