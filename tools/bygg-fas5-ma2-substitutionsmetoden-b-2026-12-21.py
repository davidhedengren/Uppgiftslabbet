r"""Kvalitetslyft fas 5, Ma2c: substitutionsmetoden, andra delen 1.900–1.917 och 1.1208–1.1214 (25 uppgifter,
2026-12-21).

1.900–1.917 hade samma två mallrubriker i nästan alla facit (”Substitutionsmetoden: sätt in uttrycket för den ena
variabeln i den andra ekvationen” och ”Sätt in värdet i en av ekvationerna”) och ⇒-kedjor. Nu säger rubriken vilket
uttryck som sätts in i vilken ekvation, och varje förenkling står på egen rad. 1.1208–1.1214 hade rubriker med
bokstäver som vanlig text (”Sätt in p och q”, ”x tar ut varandra”) och aligned-block. Ledtrådarna har formler som
matematik, och 1.904 och 1.1213 säger ”Alva” och ”Lisa” i stället för ”hon”. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-substitutionsmetoden-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'substitutionsmetoden'
SUB = 'Substitutionsmetoden'
# Rubrikerna ”Pq-formeln: …” och ”Sätt in p och q” krävs av tools/ma2-pq-metod-2026-11-04.test.js.
PQ = r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'


def en(steg, svar, ledtrad, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def xy(x, y):
    return rf'\(x={x}\) och \(y={y}\)'


def byt(text, gammal, ny):
    assert text.count(gammal) == 1, gammal
    return text.replace(gammal, ny)


def u_1_900(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(2x\) i \(x+y=9\)', *rader(r'x+2x=9', r'3x=9', r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=2x\)', mt(r'y=2\cdot3=6'))],
        xy(3, 6), r'Ersätt \(y\) i den andra ekvationen med uttrycket från den första.')


def u_1_901(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(x+1\) i \(x+y=7\)', *rader(r'x+(x+1)=7', r'2x+1=7', r'2x=6', r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=x+1\)', mt(r'y=3+1=4'))],
        xy(3, 4), r'Den första ekvationen säger att \(y\) är \(x+1\). Byt ut \(y\) i den andra ekvationen.')


def u_1_902(g):
    return en(
        [li(r'\(x\) är redan känt: sätt in \(x=3\) i \(2x+y=10\)', *rader(r'2\cdot3+y=10', r'6+y=10', r'y=4'))],
        xy(3, 4), r'Sätt in \(x=3\) i den andra ekvationen.')


def u_1_903(g):
    return en(
        [li(r'\(y\) är redan känt: sätt in \(y=4\) i \(x+2y=13\)', *rader(r'x+2\cdot4=13', r'x+8=13', r'x=5'))],
        xy(5, 4), r'Sätt in \(y=4\) i den andra ekvationen.')


def u_1_904(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(2x\) i \(3x+y=15\)', mt(r'3x+\underbrace{2x}_{y}=15'),
            p(r'Nu finns bara \(x\) kvar, och ekvationen kan lösas.'))],
        r'\(3x+2x=15\)', r'Byt ut \(y\) mot \(2x\).',
        t=byt(g['t'], 'Vilken ekvation får hon när hon sätter in', 'Vilken ekvation får Alva när hon sätter in'))


def u_1_905(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(x+3\) i \(x+y=11\)', *rader(r'x+(x+3)=11', r'2x+3=11', r'2x=8', r'x=4'))],
        r'\(x=4\)', r'Byt ut \(y\) mot \(x+3\) i den andra ekvationen.')


def u_1_906(g):
    return en(
        [li(r'Minustecknet framför \(y\) ska gälla hela \(x-2\)', mt(r'3x-(x-2)=10'),
            p(r'Utan parentes skulle bara \(x\) subtraheras. När parentesen tas bort byter båda termerna tecken: '
              r'\(3x-x+2=10\).'))],
        r'\(3x-(x-2)=10\)', r'Hela uttrycket \(x-2\) ersätter \(y\). Vad händer med minustecknet framför \(y\)?')


def u_1_907(g):
    return en(
        [li(r'Båda ekvationerna ger \(y\): sätt \(3x=x+4\)', *rader(r'3x=x+4', r'2x=4', r'x=2')),
         li(r'Sätt in \(x=2\) i \(y=3x\)', mt(r'y=3\cdot2=6'), p(r'Kontroll i \(y=x+4\): \(2+4=6\).'))],
        xy(2, 6), r'Om \(y=3x\) och \(y=x+4\) måste \(3x\) vara lika med \(x+4\).')


def u_1_908(g):
    return en(
        [li(rf'{SUB}: byt \(x\) mot \(2y\) i \(x+y=12\)', *rader(r'2y+y=12', r'3y=12', r'y=4')),
         li(r'Sätt in \(y=4\) i \(x=2y\)', mt(r'x=2\cdot4=8'))],
        xy(8, 4), r'Ersätt \(x\) i den andra ekvationen med \(2y\).')


def u_1_909(g):
    return en(
        [li(r'Sätt in \(x=2\) i \(y=5-x\)', mt(r'y=5-2=3'))],
        r'\(y=3\)', r'Sätt in \(x=2\) i \(y=5-x\).')


def u_1_910(g):
    return en(
        [li(r'I \(x+3y=10\) har \(x\) koefficienten 1', mt(r'x=10-3y'),
            p(r'Då räcker det att subtrahera \(3y\) från båda leden, och inga bråk uppstår. Övriga val kräver '
              r'division med 3, 4 eller \(-2\).'))],
        r'\(x\) ur den första ekvationen.', 'Leta efter en variabel med koefficienten 1.')


def u_1_911(g):
    return en(
        [li(r'Subtrahera \(2x\) från båda leden i \(2x+y=7\)', *rader(r'2x+y-2x=7-2x', r'y=7-2x'))],
        r'\(y=7-2x\)', r'Subtrahera \(2x\) från båda leden.')


def u_1_912(g):
    return en(
        [li(r'Båda ekvationerna ger \(y\): sätt \(2x=-x+6\)', *rader(r'2x=-x+6', r'3x=6', r'x=2')),
         li(r'Sätt in \(x=2\) i \(y=2x\)', mt(r'y=2\cdot2=4'), p(r'Kontroll i \(y=-x+6\): \(-2+6=4\).'))],
        xy(2, 4), r'Sätt de två uttrycken för \(y\) lika med varandra.')


def u_1_913(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(2x-1\) i \(x+y=5\)', *rader(r'x+(2x-1)=5', r'3x-1=5', r'3x=6', r'x=2')),
         li(r'Sätt in \(x=2\) i \(y=2x-1\)', mt(r'y=2\cdot2-1=3'))],
        xy(2, 3), r'Ersätt \(y\) i den andra ekvationen med \(2x-1\).')


def u_1_914(g):
    return en(
        [li(rf'{SUB}: byt \(x\) mot \(y+2\) i \(x+y=10\)', *rader(r'(y+2)+y=10', r'2y+2=10', r'2y=8', r'y=4')),
         li(r'Sätt in \(y=4\) i \(x=y+2\)', mt(r'x=4+2=6'))],
        xy(6, 4), r'Ersätt \(x\) i den andra ekvationen med \(y+2\).')


def u_1_915(g):
    return en(
        [li(r'Sätt in \(x=2\) i \(x+y=6\)', *rader(r'2+y=6', r'y=4')),
         li(r'Sätt in \(x=2\) och \(y=4\) i \(y=ax\)', *rader(r'4=a\cdot2', r'a=2'))],
        r'\(a=2\)', r'Bestäm först \(y\) ur den andra ekvationen.')


def u_1_916(g):
    return en(
        [li(r'Pröva \(x=1\) och \(y=3\) i \(y=3x\)', mt(r'3=3\cdot1'), p('Den första ekvationen stämmer.')),
         li(r'Pröva \(x=1\) och \(y=3\) i \(x+y=4\)', mt(r'1+3=4'), p('Den andra ekvationen stämmer också.'))],
        r'Ja, \((1,\ 3)\) är en lösning eftersom båda ekvationerna stämmer.',
        r'Sätt in \(x=1\) och \(y=3\) i båda ekvationerna.')


def u_1_917(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot 5 i \(y=2x+1\)', *rader(r'5=2x+1', r'4=2x', r'x=2'))],
        xy(2, 5), r'Den första ekvationen säger att \(y=5\). Sätt in det i den andra.')


def u_1_1208(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(3x-5\) i \(2x+3y=7\)', *rader(r'2x+3(3x-5)=7', r'2x+9x-15=7', r'11x=22',
                                                                   r'x=2')),
         li(r'Sätt in \(x=2\) i \(y=3x-5\)', mt(r'y=3\cdot2-5=1')),
         li(r'Kontroll i \(2x+3y=7\)', mt(r'2\cdot2+3\cdot1=7'))],
        xy(2, 1), r'Ersätt \(y\) i den andra ekvationen och glöm inte parentesen.')


def u_1_1209(g):
    return en(
        [li(rf'{SUB}: byt \(x\) mot \(2y+1\) i \(3x-4y=7\)', *rader(r'3(2y+1)-4y=7', r'6y+3-4y=7', r'2y=4',
                                                                   r'y=2')),
         li(r'Sätt in \(y=2\) i \(x=2y+1\)', mt(r'x=2\cdot2+1=5')),
         li(r'Kontroll i \(3x-4y=7\)', mt(r'3\cdot5-4\cdot2=7'))],
        xy(5, 2), r'Ersätt \(x\) i den andra ekvationen med \(2y+1\). Använd parentes.')


def u_1_1210(g):
    return en(
        [li(r'I skärningspunkterna har kurvorna samma \(y\)-värde', *rader(r'x^2=x+2', r'x^2-x-2=0')),
         li(PQ, p(r'Jämför med \(x^2+px+q=0\). Här är \(p=-1\) och \(q=-2\).')),
         li('Sätt in p och q', *rader(r'x=-\frac{-1}{2}\pm\sqrt{\left(\frac{-1}{2}\right)^2-(-2)}',
                                      r'x=0{,}5\pm\sqrt{0{,}25+2}', r'x=0{,}5\pm\sqrt{2{,}25}', r'x=0{,}5\pm1{,}5')),
         li(r'Två rötter, en med plus och en med minus', *rader(r'x_1=2', r'x_2=-1')),
         li(r'Kontroll: båda kurvorna ger samma \(y\)', mt(r'2^2=4=2+2'), mt(r'(-1)^2=1=-1+2'))],
        r'\(x=-1\) och \(x=2\).', r'Sätt in \(y=x^2\) i den andra ekvationen.')


def u_1_1211(g):
    return en(
        [li(r'Sätt in \(y=2\) i \(3x-y=4\)', *rader(r'3x-2=4', r'3x=6', r'x=2')),
         li(r'Sätt in \(x=2\) och \(y=2\) i \(y=2x+a\)', *rader(r'2=2\cdot2+a', r'2=4+a', r'a=-2'))],
        r'\(a=-2\)', r'Använd den andra ekvationen för att få \(x\).')


def u_1_1212(g):
    return en(
        [li(r'Lös ut \(y\) ur \(x+y=10\)', mt(r'y=10-x')),
         li(rf'{SUB}: byt \(y\) mot \(10-x\) i \(xy=21\)', *rader(r'x(10-x)=21', r'10x-x^2=21', r'x^2-10x+21=0')),
         li(PQ, p(r'Jämför med \(x^2+px+q=0\). Här är \(p=-10\) och \(q=21\).')),
         li('Sätt in p och q', *rader(r'x=-\frac{-10}{2}\pm\sqrt{\left(\frac{-10}{2}\right)^2-21}',
                                      r'x=5\pm\sqrt{25-21}', r'x=5\pm2')),
         li(r'Två rötter ger samma talpar', p(r'\(x=7\) ger \(y=3\), och \(x=3\) ger \(y=7\).'),
            p('Kontroll: summa och produkt stämmer.'), mt(r'3+7=10'), mt(r'3\cdot7=21'))],
        'Talen är 3 och 7.', r'Lös ut \(y\) ur den första ekvationen och sätt in i den andra.')


def u_1_1213(g):
    return en(
        [li(r'Likheten \(0=5\) är falsk vad \(x\) och \(y\) än är',
            p(r'Inga värden på \(x\) och \(y\) uppfyller båda ekvationerna. Linjerna är parallella och skär aldrig '
              'varandra.'))],
        'Systemet saknar lösning.', r'Kan \(0=5\) någonsin bli sant?',
        alternativ=[dict(a, txt='Lisa har räknat fel') if a['txt'] == 'Hon har räknat fel' else a
                    for a in g['alternativ']])


def u_1_1214(g):
    return en(
        [li(rf'{SUB}: byt \(y\) mot \(\frac{{x+1}}{{2}}\) i \(2y-x=1\)', *rader(r'2\cdot\frac{x+1}{2}-x=1',
                                                                                r'x+1-x=1', r'1=1')),
         li(r'Likheten \(1=1\) gäller för alla \(x\)',
            p(r'Varje punkt på den ena linjen ligger också på den andra. Ekvationerna beskriver samma linje.'))],
        'Oändligt många', r'Sätt in uttrycket för \(y\) i den andra ekvationen. Vad blir kvar?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
