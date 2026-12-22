r"""Kvalitetslyft fas 5, Ma2c: geometriska begrepp och definitioner, första delen 3.01–3.224 (24 uppgifter, 2026-12-22).

Förut:
- Facit var en eller två meningar utan rubriker, eller en rubrik som bara upprepade regeln (”Vertikalvinklar är lika
  stora”).
- Ingen definitionsuppgift hade en figur.
- Flera ledtrådar var svaret, till exempel 3.93, 3.94, 3.210, 3.219 och 3.31 (”En transversal skär andra linjer.”).
  Ledtrådarna i 3.220–3.224 var mallen ”Identifiera först vilken vinkelregel som gäller.”
- I 3.31 började svarsraden med ”Rätt svar:”.

Nu:
- Varje facit har en egen figur som visar begreppet: diagonal, bisektris, höjd, transversal, alternatvinklar,
  likbelägna vinklar, sidovinklar, vertikalvinklar, korda, radie och diameter, randvinkel och medelpunktsvinkel,
  sträcka och stråle, och likbent triangel. Rubriken säger vad figuren visar, med figurens beteckningar.
- Ledtrådarna pekar mot nästa tanke utan att ge svaret.
- 3.189 och 3.190: huvudfacit förklarar begreppen, och delkorten, som frågar efter begreppets namn, har egna facit.

Figurerna står bara i facit. Uppgifterna prövar om eleven känner begreppen, och en figur i uppgiften skulle visa
dem. Svaren är oförändrade.

Figurerna ritas med `tools/fas5_geo_hjalp.py`.

Kör: python3 tools/bygg-fas5-ma2-geometriska-begrepp-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit, delad, BLA, ORA  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'geometriska_begrepp_definitioner'


from fas5_geo_hjalp import (fig_parallella, fig_sidovinklar, fig_vertikal, fig_likbent, fig_bisektris,  # noqa: E402
                            fig_diagonal, fig_hojd, fig_cirkel, fig_rand_medel, fig_linjer)


# ---------------------------------------------------------------- uppgifterna

def u_3_01(g):
    a = [li(r'Diagonalen \(AC\) binder ihop två hörn som inte är grannar', fig_diagonal(),
            p('Hörnen A och C ligger inte bredvid varandra. En sträcka mellan grannhörn, till exempel AB, är en sida.'))]
    b = [li('Bisektrisen delar vinkeln i två lika stora delar', fig_bisektris('35°'),
            p('Vinkeln är 70°, och bisektrisen delar den i två vinklar på 35°.'))]
    c = [li(r'Höjden \(h\) går från ett hörn vinkelrätt mot motstående sida', fig_hojd(),
            p('Höjden från C går till H på sidan AB och bildar en rät vinkel där. Ibland hamnar H på förlängningen av '
              'sidan.'))]
    return delf(g, (a, 'En sträcka mellan två hörn som inte ligger bredvid varandra.'),
                (b, 'En stråle som delar en vinkel i två lika stora delar.'),
                (c, 'En sträcka från ett hörn vinkelrätt mot motstående sida.'))


def u_3_31(g):
    return enkel(
        [li(r'Transversalen skär linjerna \(L_1\) och \(L_2\)',
            fig_parallella(62, [], 'Två linjer L1 och L2 och en transversal som skär båda'),
            p('Den blå linjen går tvärs över de två svarta linjerna och skär dem i var sin punkt. De andra linjerna '
              'behöver inte vara parallella.'))],
        'En linje som skär två eller flera andra linjer.',
        ledtrad='Ordet kommer från latinets <em>trans</em>, som betyder tvärs över. Vad gör linjen med de andra '
                'linjerna?')


def u_3_93(g):
    return enkel(
        [li(r'\(u\) och \(v\) har samma läge: ovanför linjen och till höger om transversalen',
            fig_parallella(62, [('P1', 0, 62, 'u', ORA), ('P2', 0, 62, 'v', ORA)],
                           'Likbelägna vinklar u och v vid två parallella linjer'),
            p('Vinklarna u och v ligger på samma sätt vid var sin skärningspunkt. När linjerna är parallella är '
              'likbelägna vinklar lika stora.'))],
        'De ligger i motsvarande läge vid de två skärningspunkterna.',
        ledtrad='Rita två parallella linjer och en linje som skär dem. Jämför vinklarna vid de två skärningspunkterna.')


def u_3_94(g):
    return enkel(
        [li(r'Mellan \(L_1\) och \(L_2\), på var sin sida om transversalen',
            fig_parallella(62, [('P1', 180, 242, 'u', ORA), ('P2', 0, 62, 'v', ORA)],
                           'Alternatvinklar u och v mellan två parallella linjer'),
            p('Vinkeln u ligger till vänster om transversalen och v till höger, båda mellan de parallella linjerna. '
              'Alternatvinklar vid parallella linjer är lika stora.'))],
        'De ligger mellan de parallella linjerna och på varsin sida om transversalen.',
        ledtrad='Alternat betyder växelvis. Var ligger vinklarna i förhållande till de parallella linjerna och till den '
                'skärande linjen?')


def u_3_96(g):
    return enkel(
        [li(r'Samma form: motsvarande vinklar är lika stora', p('Figurerna kan vara olika stora och vridna, men vinklarna '
                                                               'stämmer parvis.')),
         li(r'Samma skala \(k\) för alla motsvarande sidor',
            p('Är en sida dubbelt så lång i den ena figuren, är alla sidor dubbelt så långa. Kvoten mellan motsvarande '
              'sidor är densamma.'))],
        'Motsvarande vinklar är lika och motsvarande längder har samma skalfaktor.',
        ledtrad='Tänk på en förstoring av ett foto. Vad ändras och vad är oförändrat?')


def u_3_189(g):
    huvud = [
        facit([li(r'Kordan \(PQ\): båda ändpunkterna ligger på cirkeln', fig_cirkel('korda'))],
              'En sträcka mellan två punkter på en cirkel.'),
        facit([li('Bisektrisen delar vinkeln i två lika stora delar', fig_bisektris('35°'))],
              'En stråle som delar en vinkel i två lika stora delar.'),
        facit([li(r'Transversalen skär linjerna \(L_1\) och \(L_2\)',
                  fig_parallella(62, [], 'Två linjer L1 och L2 och en transversal som skär båda'))],
              'En linje som skär två andra linjer.'),
    ]
    delar = [
        dict(s=facit([li(r'Båda ändpunkterna \(P\) och \(Q\) ligger på cirkeln', fig_cirkel('korda'))], 'Korda.'),
             ledtrad=p('Sträckan börjar och slutar på cirkeln. Vad kallas en sådan sträcka?')),
        dict(s=facit([li('Två lika stora delar av vinkeln', fig_bisektris('35°'))], 'Bisektris.'),
             ledtrad=p('Förledet bi betyder två. Vad delar linjen i två delar?')),
        dict(s=facit([li(r'Linjen skär både \(L_1\) och \(L_2\)',
                         fig_parallella(62, [], 'Två linjer L1 och L2 och en transversal som skär båda'))],
                     'Transversal.'),
             ledtrad=p('Ordet kommer från latinets <em>trans</em>, tvärs över.')),
    ]
    return dict(s=delad(huvud), delar=delar,
                ledtrad=p('Var ligger ändpunkterna, vad delas och vad skärs? Rita en liten figur för varje begrepp.'))


def u_3_190(g):
    fig = fig_rand_medel()
    huvud = [
        facit([li(r'Randvinkeln \(u\) har spetsen \(C\) på cirkeln', fig,
                  p('Vinkelbenen CA och CB går till två andra punkter på cirkeln.'))],
              'En vinkel med spetsen på cirkelns rand.'),
        facit([li(r'Medelpunktsvinkeln \(v\) har spetsen i medelpunkten \(O\)',
                  p('Vinkelbenen OA och OB är radier. I figuren står u och v på samma båge AB.'))],
              'En vinkel med spetsen i cirkelns medelpunkt.'),
    ]
    delar = [
        dict(s=facit([li(r'Spetsen \(C\) ligger på randen', fig)], 'Randvinkel.'),
             ledtrad=p('Var ligger vinkelns spets: på cirkeln eller i mitten?')),
        dict(s=facit([li(r'Spetsen \(O\) är cirkelns medelpunkt', fig)], 'Medelpunktsvinkel.'),
             ledtrad=p('Vad heter punkten mitt i cirkeln?')),
    ]
    return dict(s=delad(huvud), delar=delar, ledtrad=p('Titta på var vinkelns spets ligger.'))


def u_3_191(g):
    return enkel(
        [li(r'Radien \(r\) går från \(O\) till cirkeln', fig_cirkel('radie')),
         li(r'Diametern \(AB\) går genom \(O\): \(d=2r\)',
            p('Diametern består av två radier efter varandra, OA och OB.'))],
        'En diameter går genom medelpunkten och är dubbelt så lång som radien.')


def u_3_192(g):
    return enkel(
        [li(r'Diametern \(AB\) är en korda genom medelpunkten', fig_cirkel('radie'),
            p('Ju närmare medelpunkten en korda går, desto längre blir den. Den längsta går genom O.'))],
        'Diametern.')


def u_3_210(g):
    return enkel(
        [li(r'Sträckan \(AB\) har två ändpunkter', fig_linjer('sträcka'),
            p('En linje har ingen ändpunkt, en stråle har en och en sträcka har två.'))],
        'Sträcka',
        ledtrad='Vilket begrepp har ingen ändpunkt, en ändpunkt eller två ändpunkter?')


def u_3_211(g):
    return enkel(
        [li(r'Strålen börjar i \(A\) och fortsätter åt ett håll', fig_linjer('stråle'),
            p('En stråle har en ändpunkt, A. Pilen visar att den fortsätter obegränsat.'))],
        'Stråle',
        ledtrad='Tänk på ljuset från en ficklampa. Var börjar det och var slutar det?')


def u_3_212(g):
    return enkel(
        [li(r'Bisektrisen delar \(70^\circ\) i två vinklar på \(35^\circ\)', fig_bisektris('35°'))],
        'Delar en vinkel i två lika stora vinklar.')


def u_3_213(g):
    return enkel(
        [li(r'Diagonalen \(AC\) binder ihop hörn som inte är grannar', fig_diagonal(),
            p('A och C ligger inte bredvid varandra. Diagonalen går genom figurens inre.'))],
        'Den förbinder två hörn som inte ligger bredvid varandra.')


def u_3_214(g):
    return enkel(
        [li(r'Den blå linjen skär \(L_1\) och \(L_2\)',
            fig_parallella(62, [], 'Två linjer L1 och L2 och en transversal som skär båda'),
            p('En linje som skär två eller flera andra linjer kallas transversal.'))],
        'Transversal',
        ledtrad='Ordet kommer från latinets <em>trans</em>, som betyder tvärs över.')


def u_3_215(g):
    return enkel(
        [li(r'Sidovinklar: \(v+68^\circ=180^\circ\)', fig_sidovinklar(),
            p('Tillsammans bildar vinklarna en rät linje.'), mt(r'v=180^\circ-68^\circ'), mt(r'v=112^\circ'))],
        r'\(112^\circ\)')


def u_3_216(g):
    return enkel(
        [li(r'Vertikalvinkeln \(v\) ligger mitt emot \(47^\circ\)', fig_vertikal(),
            p(r'Båda är sidovinklar till samma vinkel, \(180^\circ-47^\circ=133^\circ\). Därför är de lika stora.'),
            mt(r'v=47^\circ'))],
        r'\(47^\circ\)',
        ledtrad='Rita två linjer som skär varandra. Vilken vinkel ligger mitt emot den givna?')


def u_3_217(g):
    return enkel(
        [li(r'Alternatvinkeln \(v\) ligger på andra sidan transversalen',
            fig_parallella(56, [('P2', 56, 180, '124°', BLA), ('P1', 236, 360, 'v', ORA)],
                           'Alternatvinklarna 124 grader och v vid två parallella linjer'),
            p('Båda vinklarna ligger mellan de parallella linjerna. Vid parallella linjer är alternatvinklar lika '
              'stora.'), mt(r'v=124^\circ'))],
        r'\(124^\circ\)',
        ledtrad='Rita figuren. Alternatvinkeln ligger mellan de parallella linjerna, på andra sidan den skärande linjen.')


def u_3_218(g):
    return enkel(
        [li(r'Den likbelägna vinkeln \(v\) har samma läge vid den andra linjen',
            fig_parallella(73, [('P1', 0, 73, '73°', BLA), ('P2', 0, 73, 'v', ORA)],
                           'Likbelägna vinklar 73 grader och v vid två parallella linjer'),
            p('Transversalen lutar lika mycket mot båda linjerna, eftersom de är parallella.'), mt(r'v=73^\circ'))],
        r'\(73^\circ\)',
        ledtrad='Likbelägna vinklar ligger i samma läge vid de två skärningspunkterna. Vad betyder det när linjerna är '
                'parallella?')


def u_3_219(g):
    return enkel(
        [li(r'Benen \(AC\) och \(BC\) är lika långa', fig_likbent('', 'v', 'v', 'Likbent triangel ABC med AC = BC och '
                                                                              'basvinklarna v'),
            p('Strecken visar de lika långa sidorna. Basvinklarna vid A och B blir då också lika stora.'))],
        'Minst två sidor är lika långa.',
        ledtrad='Vad kallas de två sidor som möts i toppen av triangeln?')


def u_3_220(g):
    return enkel(
        [li(r'Vinkelsumman i en triangel: \(48^\circ+67^\circ+v=180^\circ\)', mt(r'v=180^\circ-48^\circ-67^\circ'),
            mt(r'v=65^\circ'))],
        r'\(65^\circ\)',
        ledtrad='Vad är summan av vinklarna i en triangel?')


def u_3_221(g):
    return enkel(
        [li(r'Basvinklarna \(v\) är lika stora', fig_likbent('38°', 'v', 'v', 'Likbent triangel med toppvinkeln 38 '
                                                                            'grader och basvinklarna v')),
         li(r'Vinkelsumman: \(2v+38^\circ=180^\circ\)', mt(r'2v=142^\circ'), mt(r'v=71^\circ'))],
        r'\(71^\circ\)',
        ledtrad='De två basvinklarna är lika stora. Hur mycket av vinkelsumman är kvar när toppvinkeln är borträknad?')


def u_3_222(g):
    return enkel(
        [li(r'Båda basvinklarna är \(64^\circ\)', p('I en likbent triangel är vinklarna vid basen lika stora.')),
         li(r'Vinkelsumman: \(v+64^\circ+64^\circ=180^\circ\)', mt(r'v=180^\circ-128^\circ'), mt(r'v=52^\circ'))],
        'Toppvinkeln är 52°.')


def u_3_223(g):
    return enkel(
        [li(r'Vinkelsumman i en fyrhörning: \(360^\circ\)', mt(r'90^\circ+105^\circ+82^\circ=277^\circ')),
         li(r'Den fjärde vinkeln är det som saknas till \(360^\circ\)', mt(r'360^\circ-277^\circ=83^\circ'))],
        r'\(83^\circ\)',
        ledtrad='Hur stor del av vinkelsumman är redan använd av de tre kända vinklarna?')


def u_3_224(g):
    return enkel(
        [li(r'Bisektrisen delar \(86^\circ\) mitt itu', fig_bisektris('43°', 86), mt(r'\frac{86^\circ}{2}=43^\circ'))],
        r'\(43^\circ\)',
        ledtrad='Vad betyder det att en bisektris delar en vinkel?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
