r"""Kvalitetslyft fas 5, Ma2c: likformighet, första delen 3.07–3.161 (14 uppgifter, 2026-12-22).

Förut:
- Facit var löpande text med stycken som ”\[h/14=1{,}8/2{,}4\].”, eller hade rubriker utan matematik.
- Det fanns ⇒ i 3.121 och 3.161.
- 3.161 hänvisade till ”höjdsatsen \(h^2=pq\)”, som inte ingår i kursen.

Nu:
- Stegfacit där proportionen eller skalan står i rubriken, till exempel ”Likformiga trianglar:
  \(\frac{h}{14}=\frac{1{,}8}{2{,}4}\)” och ”Areaskalan \(=(\text{längdskalan})^2\)”.
- Skuggorna i 3.57, 3.86 och 3.160 får en figur med de två likformiga trianglarna.
- 3.161 löses med likformigheten mellan de två små trianglarna, och ledtråden har skrivits om.
- 3.43 får egna delfacit och ledtrådar.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-likformighet-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, svg, tt, linje, polygon, INK, ORA, GRA  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import ratvinkel  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'likformighet'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def fig_skuggor(H, S, h, s, tH, tS, th, ts, okand, namn, label):
    """Ett högt föremål och en person med sina skuggor. Personen ritas förstorad men med samma form."""
    k = min(130 / H, 150 / S)
    ks = k * max(1, 0.55 * H / h)
    yb, x0 = 165, 64
    x1 = x0 + S * k + 80
    f = {n: (ORA if n == okand else INK) for n in ('H', 'S', 'h', 's')}
    d = [linje(20, yb, x1 + s * ks + 30, yb, '#9aa5b1', 1.6)]
    for x, hh, ss, th_, ts_, fh, fs, nm, k in ((x0, H, S, tH, tS, f['H'], f['S'], namn[0], k),
                                              (x1, h, s, th, ts, f['h'], f['s'], namn[1], ks)):
        P = [(x, yb), (x, yb - hh * k), (x + ss * k, yb)]
        d += [polygon(P, fill='#edf4f8', stroke='none'), linje(*P[1], *P[2], '#d69e2e', 2, '6 4'),
              linje(*P[0], *P[1], INK, 3.2), linje(*P[0], *P[2], GRA, 2.4), ratvinkel(x, yb, 0, 10),
              tt(x - 8, yb - hh * k / 2 + 5, th_, 15, 'end', fh, True, True),
              tt(x + ss * k / 2, yb + 21, ts_, 15, 'middle', fs, True, True),
              tt(x, yb - hh * k - 8, nm, 14, 'middle', GRA)]
    return svg(round(x1 + s * ks + 36), 192, ''.join(d), label)


def u_3_07(g):
    return enkel(
        [li(r'\(DE\parallel AB\) ger likformiga trianglar \(CDE\) och \(CAB\)',
            p(r'Vinkeln vid \(C\) är gemensam, och vinklarna vid \(D\) och \(A\) är likbelägna.')),
         li(r'Hela sidan \(CA=CD+DA\)', mt(r'CA=3+5=8')),
         li(r'Motsvarande sidor: \(\frac{AB}{DE}=\frac{CA}{CD}\)', mt(r'\frac{AB}{6}=\frac83'),
            mt(r'AB=\frac{6\cdot8}{3}'), mt(r'AB=16'))],
        r'\(AB=16\).')


def u_3_14(g):
    return enkel(
        [li(r'Stora triangelns bas: \(6{,}0+2{,}4\) m', mt(r'6{,}0+2{,}4=8{,}4'),
            p('Stolpen och personen står lodrätt, och ljusstrålen från stolpens topp går över personens huvud. '
              'Trianglarna är därför likformiga.')),
         li(r'Likformiga trianglar: \(\frac{H}{8{,}4}=\frac{1{,}80}{2{,}4}\)', mt(r'\frac{1{,}80}{2{,}4}=0{,}75'),
            mt(r'H=8{,}4\cdot0{,}75'), mt(r'H=6{,}3'))],
        'Lyktstolpen är 6,3 m hög.')


def u_3_29(g):
    return enkel(
        [li(r'Areaskalan \(=\frac{96}{54}\)', mt(r'\frac{96}{54}=\frac{16}{9}')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'\text{längdskalan}=\sqrt{\frac{16}{9}}'),
            mt(r'\text{längdskalan}=\frac43')),
         li(r'Den större sidan \(=9\cdot\frac43\)', mt(r'9\cdot\frac43=12'))],
        'Sidan är 12 cm.')


def u_3_35(g):
    return enkel(
        [li(r'Längdskalan \(=\frac{15}{6}\)', mt(r'\frac{15}{6}=2{,}5'),
            p('Alla sidor i den stora triangeln är 2,5 gånger så långa som motsvarande sidor i den lilla.')),
         li(r'Motsvarande sida \(=8\cdot2{,}5\)', mt(r'8\cdot2{,}5=20'))],
        '20 cm.')


def u_3_43(g):
    a = [li(r'Jämför kända motsvarande sidor: \(\frac{10}{5}\) och \(\frac{14}{7}\)', mt(r'\frac{10}{5}=2'),
            mt(r'\frac{14}{7}=2'), p('Båda paren ger samma kvot, så längdskalan är 2.'))]
    b = [li(r'Längdskalan \(2\): \(x=2\cdot9\)', p(r'\(x\) motsvarar sidan 9 i den lilla triangeln.'), mt(r'x=18'))]
    return delfl(g, (a, '2 gånger', 'Jämför två motsvarande sidor som båda är kända.'),
                 (b, r'\(x=18\)', r'Vilken sida i den lilla triangeln motsvarar \(x\)?'),
                 ledtrad='Jämför först ett par kända motsvarande sidor.')


def u_3_48(g):
    return enkel(
        [li(r'Varje längd multipliceras med längdskalan \(2{,}4\)',
            p('Den stora skylten har samma form, och varje sida är 2,4 gånger så lång som på den lilla.')),
         li(r'Motsvarande sida \(=3{,}5\cdot2{,}4\)', mt(r'3{,}5\cdot2{,}4=8{,}4'))],
        '8,4 cm')


def u_3_57(g):
    return enkel(
        [li(r'Likformiga trianglar: \(\frac{h}{14}=\frac{1{,}8}{2{,}4}\)',
            fig_skuggor(10.5, 14, 1.8, 2.4, 'h', '14 m', '1,8 m', '2,4 m', 'H', ('träd', 'person'),
                        'Trädet och personen med sina skuggor. Solstrålarna ger två likformiga trianglar'),
            p('Solstrålarna är parallella, så trädet och personen bildar likformiga trianglar med sina skuggor.'),
            mt(r'\frac{1{,}8}{2{,}4}=0{,}75')),
         li(r'Lös ut \(h\): \(h=14\cdot0{,}75\)', mt(r'h=10{,}5'))],
        'Trädet är 10,5 m högt.')


def u_3_73(g):
    return enkel(
        [li(r'Areaskalan \(=\frac{81}{36}\)', mt(r'\frac{81}{36}=\frac94')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'\text{längdskalan}=\sqrt{\frac94}'),
            mt(r'\text{längdskalan}=\frac32')),
         li(r'Den större sidan \(=8\cdot\frac32\)', mt(r'8\cdot\frac32=12'))],
        '12 cm.')


def u_3_77(g):
    return enkel(
        [li(r'Längdskalan \(1{,}5\): \(DE=1{,}5\cdot AB\)', p(r'Sidan \(DE\) motsvarar \(AB\).')),
         li(r'Sätt in \(AB=7{,}2\) cm', mt(r'DE=1{,}5\cdot7{,}2'), mt(r'DE=10{,}8'))],
        '10,8 cm')


def u_3_86(g):
    return enkel(
        [li(r'Skuggornas längdskala: \(\frac{7{,}2}{2{,}4}\)',
            fig_skuggor(5.4, 7.2, 1.8, 2.4, 'h', '7,2 m', '1,8 m', '2,4 m', 'H', ('flaggstång', 'person'),
                        'Flaggstången och personen med sina skuggor. Solstrålarna ger två likformiga trianglar'),
            p('Solstrålarna är parallella, så trianglarna är likformiga.'), mt(r'\frac{7{,}2}{2{,}4}=3')),
         li(r'Höjderna har samma längdskala: \(h=1{,}8\cdot3\)', mt(r'h=5{,}4'))],
        'Flaggstången är 5,4 m hög.')


def u_3_121(g):
    return enkel(
        [li(r'Likformiga trianglar: \(\frac{\text{bildhöjd}}{\text{föremålshöjd}}='
            r'\frac{\text{sensoravstånd}}{\text{föremålsavstånd}}\)',
            p('Strålarna genom hålet bildar två likformiga trianglar. Räkna i mm: 1,80 m = 1800 mm och 3,0 m = 3000 mm.')),
         li(r'Sensoravståndet från början: \(\frac{18}{1800}=\frac{d}{3000}\)', mt(r'd=\frac{18\cdot3000}{1800}'),
            mt(r'd=30\text{ mm}')),
         li(r'De nya avstånden', mt(r'1{,}40\cdot30=42\text{ mm}'), mt(r'3000+600=3600\text{ mm}')),
         li(r'Den nya bildhöjden: \(\frac{h}{1800}=\frac{42}{3600}\)', mt(r'h=\frac{1800\cdot42}{3600}'),
            mt(r'h=21\text{ mm}'))],
        'Den nya bildhöjden är 21 mm.')


def u_3_130(g):
    return enkel(
        [li(r'Längdskalan \(k=\frac{30}{18}\)', mt(r'k=\frac53')),
         li(r'Areaskalan \(=k^2\)', mt(r'\left(\frac53\right)^2=\frac{25}{9}')),
         li(r'Den större arean \(=216\cdot\frac{25}{9}\)', mt(r'216\cdot\frac{25}{9}=600'))],
        '600 cm².')


def u_3_160(g):
    return enkel(
        [li(r'Skuggornas längdskala: \(\frac{8{,}8}{2{,}2}\)',
            fig_skuggor(6.6, 8.8, 1.65, 2.2, 'h', '8,8 m', '1,65 m', '2,2 m', 'H', ('träd', 'person'),
                        'Trädet och personen med sina skuggor. Solstrålarna ger två likformiga trianglar'),
            p('Solstrålarna är parallella, så trianglarna är likformiga.'), mt(r'\frac{8{,}8}{2{,}2}=4')),
         li(r'Höjderna har samma längdskala: \(h=1{,}65\cdot4\)', mt(r'h=6{,}6'))],
        'Trädet är 6,6 m högt.')


def u_3_161(g):
    return enkel(
        [li(r'De två små trianglarna är likformiga',
            p(r'Båda är rätvinkliga vid höjdens fotpunkt. Varje liten triangel har en spetsig vinkel gemensam med den '
              r'stora triangeln, och därför har de två små trianglarna samma vinklar.')),
         li(r'Motsvarande sidor: \(\frac{h}{4}=\frac{9}{h}\)',
            p(r'Kateterna \(h\) och 4 i den ena triangeln motsvarar 9 och \(h\) i den andra.'),
            mt(r'h^2=4\cdot9'), mt(r'h^2=36'), mt(r'h=6\text{ cm}')),
         li(r'Hypotenusan \(=4+9\)', mt(r'4+9=13\text{ cm}'))],
        'Höjden är 6 cm och hypotenusan 13 cm.',
        ledtrad=r'De två mindre trianglarna är likformiga. Ställ upp en proportion med \(h\) i båda trianglarna.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
