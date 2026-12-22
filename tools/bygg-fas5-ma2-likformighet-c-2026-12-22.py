r"""Kvalitetslyft fas 5, Ma2c: likformighet, tredje delen 3.409–3.517 (15 uppgifter, 2026-12-22).

Förut:
- Facit 3.409–3.412 bestod av ”facit-metod”-stycken med räkningar i löptext.
- 3.475–3.481 och 3.504 hade ⇒-kedjor med \quad.
- 3.466–3.470 hade rubriker utan matematik, till exempel ”Längdskalan” och ”Räkna x”.
- 3.412 löste andragradsekvationen genom faktorisering.

Nu:
- Stegfacit där proportionen står i rubriken, och varje räkning står på en egen rad.
- 3.412 b löser \(y^2-9y+18=0\) med pq-formeln.
- 3.411 a löser \(\frac{h}{4{,}5}+\frac h8=1\) genom att multiplicera med 72. Formeln \(h=\frac{ab}{a+b}\) avslöjas
  därför inte före del b.
- Senare delar räknar själva om det de behöver.
- ”Ungefär” har ersatts med ”cirka” i 3.512, och bokstäverna i ledtrådarna står i matematikläge.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-likformighet-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'likformighet'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def u_3_409(g):
    a = [li(r'Mittpunkter ger längdskalan \(\frac12\) och areaskalan \(\left(\frac12\right)^2=\frac14\)',
            p(r'Den lilla triangeln \(CDE\) får en fjärdedel av hela arean, och fyrhörningen får tre fjärdedelar.')),
         li(r'\(\frac14\ne\frac34\), så areorna blir inte lika')]
    b = [li(r'Den lilla triangeln ska ha halva hela arean: areaskalan \(=\frac12\)'),
         li(r'Areaskalan \(=(\text{längdskalan})^2\): \(\left(\frac{CD}{18}\right)^2=\frac12\)',
            mt(r'\frac{CD}{18}=\frac{1}{\sqrt2}'), mt(r'CD=\frac{18}{\sqrt2}'), mt(r'CD=9\sqrt2\approx12{,}73\text{ cm}'))]
    c = [li(r'Lilla arean \(S\) ger hela arean \(S+mS=(m+1)S\)', p(r'Areaskalan från hela triangeln till den lilla är '
                                                                r'\(\frac{1}{m+1}\).')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\): \(\left(\frac{CD}{CA}\right)^2=\frac{1}{m+1}\)',
            p('Längder är positiva, så vi tar den positiva roten.'), mt(r'\frac{CD}{CA}=\frac{1}{\sqrt{m+1}}'))]
    return delfl(g, (a, 'Areorna växer med kvadraten på längdskalan.', 'Vad händer med arean när varje längd halveras?'),
                 (b, r'\(CD=9\sqrt2\approx12{,}73\) cm.', r'Skriv areaskalan som kvadraten på \(\frac{CD}{AC}\).'),
                 (c, r'\(\dfrac{CD}{CA}=\dfrac{1}{\sqrt{m+1}}\).', 'Uttryck först hela arean i termer av den lilla.'),
                 ledtrad='Vad händer med arean när varje längd halveras?')


def u_3_411(g):
    a = [li(r'Dra en lodrät linje från \(P\) till golvet i \(F\). Sätt \(DF=u\), så \(FB=6-u\)'),
         li(r'Stöttan \(DC\): \(\frac{h}{4{,}5}=\frac{u}{6}\)', p(r'Trianglarna \(DFP\) och \(DBC\) är likformiga.')),
         li(r'Stöttan \(AB\): \(\frac{h}{8}=\frac{6-u}{6}\)', p(r'Trianglarna \(BFP\) och \(BDA\) är likformiga.')),
         li(r'Addera proportionerna: \(\frac{h}{4{,}5}+\frac h8=\frac{u}{6}+\frac{6-u}{6}\)',
            mt(r'\frac{h}{4{,}5}+\frac h8=1'), p('Multiplicera med 72.'), mt(r'16h+9h=72'), mt(r'25h=72'),
            mt(r'h=2{,}88\text{ m}'))]
    b = [li(r'Väggavståndet \(w\) och \(DF=u\)', p(r'Höjderna på väggarna är \(a\) för \(A\) och \(b\) för \(C\).')),
         li(r'Två proportioner: \(\frac hb=\frac uw\) och \(\frac ha=\frac{w-u}{w}\)'),
         li(r'Addera: \(\frac ha+\frac hb=\frac{w-u}{w}+\frac uw\)', mt(r'\frac ha+\frac hb=1'),
            mt(r'h\left(\frac1a+\frac1b\right)=1'), mt(r'h\cdot\frac{a+b}{ab}=1'), mt(r'h=\frac{ab}{a+b}')),
         li(r'\(w\) har försvunnit', p('Uttrycket beror bara på stöttornas höjder på väggarna.'))]
    return delfl(g, (a, r'\(h=2{,}88\) m.', r'Dra en lodrät linje från \(P\) till golvet. Skriv en proportion för varje '
                                           r'stötta.'),
                 (b, r'\(h=\dfrac{ab}{a+b}\), som inte beror på avståndet mellan väggarna.',
                  r'Använd en symbol för väggavståndet och lägg ihop de båda proportionerna.'),
                 ledtrad=r'Dra en lodrät linje från \(P\) till golvet. Skriv en proportion för varje stötta.')


def u_3_412(g):
    xsteg = li(r'Likformiga trianglar: \(\frac{x}{12}=\frac{9-y}{9}\)',
               p(r'Triangeln ovanför rektangeln har basen \(x\) och höjden \(9-y\). Den är likformig med hela triangeln.'),
               mt(r'x=\frac{12(9-y)}{9}'), mt(r'x=\frac43(9-y)'))
    b = [xsteg,
         li(r'Arean: \(x\cdot y=24\)', mt(r'\frac43(9-y)\cdot y=24'), mt(r'12y-\frac43y^2=24'),
            p(r'Multiplicera med \(-\frac34\).'), mt(r'y^2-9y+18=0')),
         li(r'Pq-formeln: \(y=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)', p(r'Här är \(p=-9\) och \(q=18\).')),
         li(r'Sätt in p och q: \(-\frac p2=4{,}5\)', mt(r'y=4{,}5\pm\sqrt{20{,}25-18}'), mt(r'y=4{,}5\pm1{,}5'),
            p(r'\(y=3\) och \(y=6\) ligger båda mellan 0 och 9.'))]
    c = [xsteg,
         li(r'\(y=3\): \(x=\frac43\cdot6\)', mt(r'x=8'), mt(r'8\cdot3=24')),
         li(r'\(y=6\): \(x=\frac43\cdot3\)', mt(r'x=4'), mt(r'4\cdot6=24')),
         li(r'Båda har \(0\lt y\lt9\) och positiv bredd',
            p(r'Bredden kommer från likformigheten, så de övre hörnen hamnar på \(AC\) och \(BC\).'))]
    return delf(g, ([xsteg], r'\(x=\tfrac43(9-y)\).'), (b, r'\(y=3\) cm eller \(y=6\) cm.'),
                (c, 'Bredderna är 8 cm respektive 4 cm, och båda rektanglarna har arean 24 cm².'))


def para(rad, skala, skalrad, xrad, svar):
    return enkel([li(rad[0], p(rad[1])), li(skala, mt(skalrad)), li(xrad[0], mt(xrad[1]))], svar)


def u_3_466(g):
    return para((r'Kortaste sidan \(9\) motsvarar \(6\), och \(x\) motsvarar \(8\)',
                 r'Para ihop sidorna efter storlek. \(x\) är den mellersta sidan i den stora triangeln.'),
                r'Längdskalan: \(\frac96\)', r'\frac96=1{,}5', (r'\(x=1{,}5\cdot8\)', r'x=12'), r'\(x=12\) cm')


def u_3_467(g):
    return para((r'Kortaste sidan \(5\) motsvarar \(10\), och \(x\) motsvarar \(14\)',
                 r'Para ihop sidorna efter storlek. \(x\) är den mellersta sidan i den lilla triangeln.'),
                r'Skalan från stor till liten: \(\frac{5}{10}\)', r'\frac{5}{10}=0{,}5', (r'\(x=0{,}5\cdot14\)', r'x=7'),
                r'\(x=7\) cm')


def u_3_468(g):
    return para((r'Kortaste sidan \(10\) motsvarar \(4\), och \(x\) motsvarar \(9\)',
                 r'Para ihop sidorna efter storlek. \(x\) är den mellersta sidan i den stora triangeln.'),
                r'Längdskalan: \(\frac{10}{4}\)', r'\frac{10}{4}=2{,}5', (r'\(x=2{,}5\cdot9\)', r'x=22{,}5'),
                r'\(x=22{,}5\) m')


def u_3_469(g):
    return para((r'Längsta sidan \(12\) motsvarar \(8\), och \(x\) motsvarar \(6\)',
                 r'Para ihop sidorna efter storlek. \(x\) är den mellersta sidan i den stora triangeln.'),
                r'Längdskalan: \(\frac{12}{8}\)', r'\frac{12}{8}=1{,}5', (r'\(x=1{,}5\cdot6\)', r'x=9'), r'\(x=9\) cm')


def u_3_470(g):
    return para((r'Längsta sidan \(15\) motsvarar \(18\), och \(x\) motsvarar \(12\)',
                 r'Para ihop sidorna efter storlek. \(x\) är den kortaste sidan i den lilla triangeln.'),
                r'Skalan från stor till liten: \(\frac{15}{18}\)', r'\frac{15}{18}=\frac56',
                (r'\(x=\frac56\cdot12\)', r'x=10'), r'\(x=10\) cm')


def u_3_475(g):
    return enkel(
        [li(r'Två rätvinkliga trianglar med gemensam vinkel längst ned till höger',
            p('Båda har en rät vinkel och samma spetsiga vinkel, så de är likformiga.')),
         li(r'Mitt emot den gemensamma vinkeln: \(6\) och \(4\). Intill den: \(15\) och \(x\)'),
         li(r'Likformiga trianglar: \(\frac{x}{15}=\frac46\)', mt(r'x=15\cdot\frac46'), mt(r'x=10'))],
        r'\(x=10\).')


def u_3_476(g):
    return enkel(
        [li(r'Två rätvinkliga trianglar med gemensam vinkel längst upp till höger',
            p('Båda har en rät vinkel och samma spetsiga vinkel, så de är likformiga.')),
         li(r'Mitt emot den gemensamma vinkeln: \(5\) och \(3\). Intill den: \(x\) och \(7{,}5\)'),
         li(r'Likformiga trianglar: \(\frac{x}{7{,}5}=\frac53\)', mt(r'x=7{,}5\cdot\frac53'), mt(r'x=12{,}5'))],
        r'\(x=12{,}5\).')


def u_3_477(g):
    return enkel(
        [li(r'Vågrät linje i ögonhöjd \(1{,}6\) m',
            p('Siktlinjen och den vågräta linjen bildar två likformiga rätvinkliga trianglar.')),
         li(r'Lilla triangeln: basen \(4{,}0\) m och höjden \(4{,}0-1{,}6\)', mt(r'4{,}0-1{,}6=2{,}4')),
         li(r'Stora triangeln: basen \(4{,}0+16{,}0\) m och höjden \(h-1{,}6\)', mt(r'4{,}0+16{,}0=20{,}0')),
         li(r'Likformiga trianglar: \(\frac{h-1{,}6}{20{,}0}=\frac{2{,}4}{4{,}0}\)', mt(r'h-1{,}6=20{,}0\cdot0{,}6'),
            mt(r'h-1{,}6=12{,}0'), mt(r'h=13{,}6'))],
        'Tornet är 13,6 m högt.')


def u_3_481(g):
    return enkel(
        [li(r'Två rätvinkliga trianglar med lika vinklar vid spegeln',
            p('Mira och trädet står lodrätt, och ljuset har samma vinkel mot marken före och efter spegeln. '
              'Trianglarna är därför likformiga.')),
         li(r'Likformiga trianglar: \(\frac{h}{12{,}0}=\frac{1{,}5}{2{,}0}\)', mt(r'h=12{,}0\cdot0{,}75'), mt(r'h=9{,}0'))],
        'Trädet är 9,0 m högt.')


def u_3_504(g):
    return enkel(
        [li(r'Likformighet före och efter vikningen: \(\frac ba=\frac{a}{b/2}\)',
            p(r'Kalla kortsidan \(a\) och långsidan \(b\). Halvan har sidorna \(\frac b2\) och \(a\), och nu är \(a\) den '
              r'långa sidan.'),
            mt(r'b\cdot\frac b2=a\cdot a'), mt(r'b^2=2a^2'), mt(r'b=\sqrt2\,a')),
         li(r'A4 är fyra halveringar från A0: arean \(=\frac{1}{16}\text{ m}^2\)',
            mt(r'\frac{1\,000\,000}{16}=62\,500\text{ mm}^2')),
         li(r'Arean: \(a\cdot\sqrt2\,a=62\,500\)', mt(r'a^2=\frac{62\,500}{\sqrt2}'), mt(r'a\approx210{,}2\text{ mm}'),
            mt(r'b=\sqrt2\cdot210{,}2\approx297{,}3\text{ mm}'),
            p('Det stämmer med det vanliga måttet 210 × 297 mm.'))],
        '210 mm och 297 mm')


def u_3_512(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{40}{30}\)', mt(r'\frac{40}{30}=\frac43')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'\left(\frac43\right)^2=\frac{16}{9}')),
         li(r'Priset följer arean: \(120\cdot\frac{16}{9}\)', mt(r'120\cdot\frac{16}{9}\approx213'))],
        'Cirka 213 kr')


def u_3_517(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{6{,}0}{3{,}0}\)', mt(r'\frac{6{,}0}{3{,}0}=2')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'2^2=4')),
         li(r'Den stora arean \(=4\cdot2{,}50\)', mt(r'4\cdot2{,}50=10{,}0'))],
        '10,0 cm²')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
