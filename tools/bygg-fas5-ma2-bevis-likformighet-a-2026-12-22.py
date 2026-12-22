r"""Kvalitetslyft fas 5, Ma2c: bevis_likformighet, första delen 3.22–3.206 (16 uppgifter, 2026-12-22).

Förut:
- De flesta facit var lösa stycken utan steglista, och svarsraden började ofta med ”Alltså”.
- Nio uppgifter hade samma mallfras som ledtråd: ”Utgå från lika vinklar eller proportionella motsvarande sidor …”.
- 3.152 hade ett gathered-block.
- 3.177 hade en ⇒-kedja, och delkort b visade ”0{,}4cdot15” (backslash saknades).
- 3.109 och 3.146 saknade figur.

Nu:
- Varje bevis är en steglista där rubriken säger vad som visas, till exempel ”Gemensam vinkel: \(\angle A\)”.
  Likformighetsvillkoret står med ord (två par lika vinklar, tre par proportionella sidor, två proportionella
  sidor och lika vinkel mellan dem).
- Ledtrådarna är skrivna för varje uppgift.
- 3.109 har fått en figur av parallelltrapetsen med diagonalerna.
- 3.146 har fått en figur med de två trianglarna och sidornas längder.
- I 3.146 kallas eleven Isak i svaret, och ”Dessutom” har strukits.

Svaren är oförändrade i sak.

Kör: python3 tools/bygg-fas5-ma2-bevis-likformighet-a-2026-12-22.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit, svg, tt, linje, polygon, INK, BLA, ORA  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import prick  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'bevis_likformighet'

PAR_VV = r'Två par lika vinklar: \(\triangle ADE\sim\triangle ABC\)'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def sidetikett(P, Q, mitt, txt, avst=13):
    """Etikett vid mitten av sträckan PQ, flyttad bort från punkten mitt."""
    mx, my = (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2
    nx, ny = -(Q[1] - P[1]), Q[0] - P[0]
    lang = math.hypot(nx, ny)
    nx, ny = nx / lang, ny / lang
    if (mx + nx - mitt[0]) ** 2 + (my + ny - mitt[1]) ** 2 < (mx - mitt[0]) ** 2 + (my - mitt[1]) ** 2:
        nx, ny = -nx, -ny
    return tt(mx + nx * avst, my + ny * avst + 5, txt, 15)


def triangel_sidor(a, b, c, x0, ybas, s, fyll):
    """Triangel med basen c vågrätt och sidorna a (vänster) och b (höger), skala s px per enhet."""
    x = (a * a - b * b + c * c) / (2 * c)
    y = math.sqrt(a * a - x * x)
    A, B, C = (x0, ybas), (x0 + c * s, ybas), (x0 + x * s, ybas - y * s)
    mitt = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    kropp = polygon([A, B, C], fill=fyll, stroke=INK, w=2)
    kropp += sidetikett(A, C, mitt, f'{a:g}') + sidetikett(C, B, mitt, f'{b:g}') + sidetikett(A, B, mitt, f'{c:g}')
    return kropp


def fig_3_146():
    s = 13.5
    kropp = triangel_sidor(6, 8, 10, 22, 120, s, '#e0ecff')
    kropp += triangel_sidor(9, 12, 16, 196, 120, s, '#fde7d6')
    return svg(436, 150, kropp, 'Två trianglar. Den första har sidorna 6, 8 och 10. Den andra har sidorna 9, 12 och 16.')


def fig_3_109():
    A, B, C, D = (30, 166), (290, 166), (215, 46), (95, 46)
    # skärningspunkten P mellan AC och BD
    t = ((D[0] - A[0]) * (D[1] - B[1]) - (D[1] - A[1]) * (D[0] - B[0])) / (
        (C[0] - A[0]) * (D[1] - B[1]) - (C[1] - A[1]) * (D[0] - B[0]))
    P = (A[0] + t * (C[0] - A[0]), A[1] + t * (C[1] - A[1]))
    kropp = polygon([A, B, C, D], fill='#eef4ff', stroke=INK, w=2)
    kropp += linje(*A, *C, BLA, 2) + linje(*B, *D, ORA, 2)
    kropp += ''.join(prick(*q) for q in (A, B, C, D, P))
    kropp += tt(A[0] - 12, A[1] + 6, 'A', 16) + tt(B[0] + 12, B[1] + 6, 'B', 16)
    kropp += tt(C[0] + 14, C[1] - 8, 'C', 16) + tt(D[0] - 14, D[1] - 8, 'D', 16)
    kropp += tt(P[0], P[1] + 24, 'P', 16)
    return svg(320, 192, kropp, 'Parallelltrapets ABCD där AB är parallell med DC. Diagonalerna AC och BD skär varandra i P.')


def u_3_22(g):
    return enkel(
        [li(PAR_VV, p(r'Vinkeln \(A\) är gemensam, och \(DE\parallel BC\) ger \(\angle ADE=\angle ABC\) (likbelägna '
                      r'vinklar).')),
         li(r'Längdskalan \(k=\frac{AD}{AB}\) ger areaskalan \(k^2\)',
            p(r'Kalla arean av \(ABC\) för \(A\). Då har \(ADE\) arean \(k^2A\).')),
         li(r'Fyrhörningen \(DBCE\) är \(ABC\) utan \(ADE\)', mt(r'A_{DBCE}=A-k^2A'), mt(r'A_{DBCE}=(1-k^2)A'))],
        r'Arean av \(DBCE\) är \((1-k^2)\) gånger arean av \(ABC\).',
        ledtrad=r'Vilken areaskala hör till längdskalan \(k\)? Fyrhörningen är det som blir kvar när den lilla '
                r'triangeln tas bort.')


def u_3_26(g):
    return enkel(
        [li(r'Gemensam vinkel: \(\angle A\)', p(r'Vinkeln vid \(A\) ingår i båda trianglarna.')),
         li(r'Likbelägna vinklar: \(\angle ADE=\angle ABC\) och \(\angle AED=\angle ACB\)',
            p(r'\(DE\parallel BC\), och \(AB\) och \(AC\) skär båda de parallella linjerna.')),
         li(r'Två par lika vinklar räcker', p('Då är också det tredje vinkelparet lika, eftersom vinkelsumman är 180°.'))],
        r'\(\triangle ADE\sim\triangle ABC\) eftersom trianglarna har två par lika vinklar.',
        ledtrad=r'Vilken vinkel har trianglarna gemensam? Vad gäller för vinklarna vid \(D\) och \(B\) när \(DE\parallel BC\)?')


def u_3_52(g):
    return enkel(
        [li(r'Sidorna kring den lika vinkeln: \(\frac{DE}{AB}\) och \(\frac{DF}{AC}\)', mt(r'\frac{DE}{AB}=\frac96=1{,}5'),
            mt(r'\frac{DF}{AC}=\frac{15}{10}=1{,}5')),
         li(r'Två proportionella sidor och lika vinkel mellan dem: \(\triangle ABC\sim\triangle DEF\)',
            p(r'Båda sidparen har längdskalan 1,5, och vinkeln mellan sidorna är lika stor i båda trianglarna.')),
         li(r'Den tredje sidan bestäms av de andra: \(EF=1{,}5\cdot BC\)',
            p('Två sidor och vinkeln mellan dem bestämmer hela triangelns form. Den tredje sidan får därför samma '
              'längdskala, och den behöver inte mätas.'))],
        r'Trianglarna är likformiga eftersom \(\frac{DE}{AB}=\frac{DF}{AC}=1{,}5\) och vinklarna mellan sidorna är lika. '
        r'\(BC\) och \(EF\) behövs inte, eftersom två sidor och vinkeln mellan dem bestämmer triangeln.',
        ledtrad=r'Jämför de två sidorna kring den markerade vinkeln: \(\frac{DE}{AB}\) och \(\frac{DF}{AC}\).')


def u_3_60(g):
    return enkel(
        [li(PAR_VV, p(r'Vinkeln \(A\) är gemensam, och \(DE\parallel BC\) ger lika likbelägna vinklar vid \(D\) och \(B\).')),
         li(r'\(D\) är mittpunkt: \(\frac{AD}{AB}=\frac12\)', p('Längdskalan från den stora till den lilla triangeln '
                                                              'är därför en halv.')),
         li(r'Samma längdskala på \(AC\): \(\frac{AE}{AC}=\frac12\)', p(r'Då är \(AE=EC\), så \(E\) är mittpunkt på \(AC\).')),
         li(r'Samma längdskala på basen: \(\frac{DE}{BC}=\frac12\)', mt(r'DE=\frac12BC'))],
        r'\(E\) är mittpunkt på \(AC\) och \(DE=\frac12BC\).',
        ledtrad=r'Visa först att \(ADE\) och \(ABC\) är likformiga. Vad blir längdskalan när \(D\) är mittpunkt?')


def u_3_81(g):
    return enkel(
        [li(r'Jämför motsvarande sidor: kortast med kortast, längst med längst', mt(r'\frac64=1{,}5'), mt(r'\frac96=1{,}5'),
            mt(r'\frac{12}{8}=1{,}5')),
         li(r'Tre par proportionella sidor: längdskalan \(1{,}5\)',
            p('Alla tre sidparen har samma kvot, så trianglarna har samma form.'))],
        'Trianglarna är likformiga eftersom alla tre sidparen har kvoten 1,5.',
        ledtrad='Para ihop sidorna i storleksordning och beräkna kvoten för varje par.')


def u_3_109(g):
    return enkel(
        [li(r'Vertikalvinklar vid \(P\): \(\angle APB=\angle CPD\)'),
         li(r'Alternatvinklar: \(\angle BAP=\angle DCP\)', p(r'\(AB\parallel DC\), och diagonalen \(AC\) skär båda.')),
         li(r'Två par lika vinklar: \(\triangle ABP\sim\triangle CDP\)',
            p(r'Hörnen motsvarar varandra så här: \(A\) och \(C\), \(B\) och \(D\), \(P\) och \(P\).')),
         li(r'Motsvarande sidor har samma kvot: \(\frac{AP}{CP}=\frac{BP}{DP}\)',
            p(r'\(AP\) och \(CP\) ligger mot de lika vinklarna vid \(B\) och \(D\). \(BP\) och \(DP\) ligger mot de lika '
              r'vinklarna vid \(A\) och \(C\).'))],
        r'\(\frac{AP}{PC}=\frac{BP}{PD}\) eftersom trianglarna \(ABP\) och \(CDP\) är likformiga.',
        ledtrad=r'Jämför trianglarna \(ABP\) och \(CDP\). Vilka vinklar är lika vid \(P\), och vilka ger parallelliteten?',
        t=g['t'].replace('</p><p>Visa att', '</p>' + fig_3_109() + '<p>Visa att'))


def u_3_146(g):
    t = g['t'].replace('</p><p>Isak säger', '</p>' + fig_3_146() + '<p>Isak säger')
    return enkel(
        [li(r'Två proportionella sidor räcker bara med lika vinkel mellan dem',
            p('Isak vet inte att vinklarna mellan sidorna är lika stora. Två sidpar med samma kvot räcker därför inte.')),
         li(r'Kontrollera alla tre sidparen: \(\frac96\), \(\frac{12}{8}\) och \(\frac{16}{10}\)', mt(r'\frac96=1{,}5'),
            mt(r'\frac{12}{8}=1{,}5'), mt(r'\frac{16}{10}=1{,}6')),
         li(r'Den tredje kvoten är \(1{,}6\), inte \(1{,}5\)', p('Sidorna är inte proportionella, så trianglarna har '
                                                                  'inte samma form.'))],
        'Trianglarna är inte likformiga. Isaks resonemang räcker inte, eftersom han bara jämför två sidpar.',
        ledtrad='Räcker två sidpar med samma kvot? Kontrollera också det tredje sidparet.', t=t)


def u_3_147(g):
    return enkel(
        [li(r'\(\triangle ACH\) och \(\triangle ABC\): rät vinkel och gemensam vinkel \(A\)',
            p(r'\(ACH\) är rätvinklig vid \(H\) och \(ABC\) vid \(C\). Båda har vinkeln \(A\).')),
         li(r'\(\triangle BCH\) och \(\triangle ABC\): rät vinkel och gemensam vinkel \(B\)',
            p(r'\(BCH\) är rätvinklig vid \(H\). Den har vinkeln \(B\) gemensam med \(ABC\).')),
         li(r'Två par lika vinklar: båda är likformiga med \(\triangle ABC\)',
            p('Två trianglar som båda är likformiga med en tredje är också likformiga med varandra.'))],
        r'\(\triangle ACH\sim\triangle ABC\) och \(\triangle BCH\sim\triangle ABC\), eftersom varje liten triangel har två '
        r'par lika vinklar med \(ABC\).',
        ledtrad=r'Varje liten triangel har en rät vinkel vid \(H\). Vilken annan vinkel delar den med \(ABC\)?')


def u_3_148(g):
    return enkel(
        [li(r'Gemensam vinkel och proportionella sidor: \(\frac{AD}{AB}=\frac{AE}{AC}=0{,}6\)',
            p(r'Vinkeln \(A\) ligger mellan sidorna i båda trianglarna.')),
         li(r'Två proportionella sidor och lika vinkel mellan dem: \(\triangle ADE\sim\triangle ABC\)'),
         li(r'Motsvarande vinklar: \(\angle ADE=\angle ABC\)',
            p(r'Vinklarna ligger på samma sätt vid linjen \(AB\). Likbelägna vinklar som är lika betyder att linjerna är '
              r'parallella.'))],
        r'\(DE\parallel BC\) eftersom \(\triangle ADE\sim\triangle ABC\) ger \(\angle ADE=\angle ABC\).',
        ledtrad=r'Vilken vinkel ligger mellan sidorna \(AD\) och \(AE\)? Visa likformighet först och jämför sedan vinklarna '
                r'vid \(D\) och \(B\).')


def u_3_149(g):
    return enkel(
        [li(r'Vinkeln vid \(C\) i \(\triangle CDB\) är lika med \(\angle A\)',
            p(r'I \(\triangle ABC\) är \(\angle B=90^\circ-\angle A\). I \(\triangle CDB\) är \(\angle DCB=90^\circ-\angle B\).'),
            mt(r'\angle DCB=90^\circ-(90^\circ-\angle A)'), mt(r'\angle DCB=\angle A')),
         li(r'Två par lika vinklar: \(\triangle ADC\sim\triangle CDB\)',
            p(r'Båda har en rät vinkel vid \(D\), och \(\angle A=\angle DCB\).')),
         li(r'Kateterna mot de lika vinklarna: \(\frac{CD}{AD}=\frac{DB}{CD}\)',
            p(r'\(CD=h\) ligger mitt emot \(\angle A\) och \(DB=q\) mitt emot \(\angle DCB\). \(AD=p\) och \(CD=h\) är de '
              r'andra kateterna.'), mt(r'\frac hp=\frac qh')),
         li(r'Multiplicera båda leden med \(ph\)', mt(r'h^2=pq'))],
        r'\(h^2=pq\), eftersom trianglarna \(ADC\) och \(CDB\) är likformiga.',
        ledtrad=r'Jämför de två små trianglarna. Vilken vinkel i \(\triangle CDB\) är lika stor som \(\angle A\)?')


def u_3_150(g):
    return enkel(
        [li(r'Vinkelsumman är \(180^\circ\) i båda trianglarna',
            p(r'Om \(\angle A=\angle D=u\) och \(\angle B=\angle E=v\) blir den tredje vinkeln \(180^\circ-u-v\) i båda.')),
         li(r'Tre par lika vinklar: samma form',
            p('Trianglar med samma vinklar är förstoringar eller förminskningar av varandra.'))],
        'Trianglarna är likformiga, eftersom två par lika vinklar ger att även det tredje paret är lika.',
        ledtrad=r'Hur stor blir den tredje vinkeln i varje triangel, om de två andra är \(u\) och \(v\)?')


def u_3_151(g):
    sidor = li(r'Jämför motsvarande sidor: kortast med kortast, längst med längst', mt(r'\frac96=1{,}5'),
               mt(r'\frac{12}{8}=1{,}5'), mt(r'\frac{15}{10}=1{,}5'))
    a = [sidor, li(r'Tre par proportionella sidor: \(\triangle ABC\sim\triangle DEF\)')]
    b = [li(r'Längdskalan från \(ABC\) till \(DEF\): \(\frac{9}{6}\)', mt(r'\frac96=1{,}5'),
            p('Alla tre sidparen ger samma kvot.'))]
    return delfl(g, (a, 'Ja', 'Para ihop sidorna i storleksordning och jämför kvoterna.'),
                 (b, '1,5', r'Dela en sida i \(DEF\) med motsvarande sida i \(ABC\).'),
                 ledtrad='Para ihop sidorna i storleksordning och jämför kvoterna.')


def u_3_152(g):
    return enkel(
        [li(PAR_VV, p(r'\(\angle A\) är gemensam och \(\angle ADE=\angle ABC\) (likbelägna vinklar).')),
         li(r'Topptriangelsatsen: \(\frac{AB}{AD}=\frac{AC}{AE}\)', p('Motsvarande sidor har samma kvot.')),
         li(r'Skriv hela sidorna som summor: \(AB=AD+DB\) och \(AC=AE+EC\)', mt(r'\frac{AD+DB}{AD}=\frac{AE+EC}{AE}'),
            mt(r'1+\frac{DB}{AD}=1+\frac{EC}{AE}')),
         li(r'Ta bort \(1\) från båda leden', mt(r'\frac{DB}{AD}=\frac{EC}{AE}')),
         li(r'Vänd på båda bråken', mt(r'\frac{AD}{DB}=\frac{AE}{EC}'))],
        r'\(\dfrac{AD}{DB}=\dfrac{AE}{EC}\) följer av likformigheten.',
        ledtrad=r'Visa först att \(ADE\) och \(ABC\) är likformiga. Skriv sedan \(AB\) som \(AD+DB\).')


def u_3_153(g):
    return enkel(
        [li(r'Det tredje vinkelparet: \(\angle C=180^\circ-\angle A-\angle B\)',
            p(r'På samma sätt är \(\angle F=180^\circ-\angle D-\angle E\). Högerleden är lika, så \(\angle C=\angle F\).')),
         li(r'Tre par lika vinklar: \(\triangle ABC\sim\triangle DEF\)',
            p('Trianglarna har samma vinklar och därmed samma form.'))],
        r'Trianglarna är likformiga eftersom två par vinklar är lika, och \(\angle C=\angle F\) eftersom vinkelsumman är '
        r'\(180^\circ\).',
        ledtrad=r'Skriv \(\angle C\) och \(\angle F\) med hjälp av vinkelsumman.')


def u_3_177(g):
    hel = li(r'Hela triangelns area: \(16+84\)', mt(r'16+84=100'))
    a = [hel, li(r'Areaskalan: \(\frac{16}{100}=0{,}16\)', p('Areaskalan är längdskalan i kvadrat.')),
         li(r'Längdskalan: \(\sqrt{0{,}16}\)', mt(r'\frac{AD}{AB}=0{,}4'))]
    b = [li(r'\(AD=0{,}4\cdot AB\)', mt(r'AD=0{,}4\cdot15'), mt(r'AD=6\text{ cm}'))]
    return delfl(g, (a, r'\(AD:AB=0{,}4\)', r'Hela triangeln har arean \(16+84\). Areaskalan är längdskalan i kvadrat.'),
                 (b, '6 cm', r'Multiplicera \(AB\) med längdskalan.'),
                 ledtrad=r'Hela triangeln har arean \(16+84\). Areaskalan är längdskalan i kvadrat.')


def u_3_206(g):
    return enkel(
        [li(r'Gemensam vinkel: \(\angle A\)', p(r'Vinkeln vid \(A\) ingår i båda trianglarna.')),
         li(r'Likbelägna vinklar: \(\angle ADE=\angle ABC\) och \(\angle AED=\angle ACB\)',
            p(r'\(DE\parallel BC\), och \(AB\) och \(AC\) skär båda linjerna.')),
         li(PAR_VV)],
        'Trianglarna har två par lika stora vinklar och är därför likformiga.',
        ledtrad=r'Vilken vinkel är gemensam? Vilka vinklar blir lika när \(DE\parallel BC\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
