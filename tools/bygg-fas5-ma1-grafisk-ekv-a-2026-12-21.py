r"""Kvalitetslyft fas 5, Ma1: grafisk_ekvationslosning, första delen 2.05–2.145 (24 uppgifter, 2026-12-21).

Alla avläsningar är kontrollerade mot figurerna. Facit var löpande text eller hade mallrubriken ”Lös ekvationen
grafiskt: läs av x där grafen når den sökta nivån”. De är nu steglistor med rubriker som säger vad som läses av i just
den grafen. Formler i uppgiftstexterna (”f(x) = 4”, ”y = 4”) är satta som matematik. Raden ”Kontrollera ditt
resonemang: …” är borttagen (samma beslut som i tidigare områden). Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-grafisk-ekv-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'grafisk_ekvationslosning'


def byt_t(g, *par, falt='t'):
    t = g[falt]
    for o, n in par:
        assert t.count(o) == 1, (g['id'], o)
        t = t.replace(o, n)
    return t


def u_2_05(g):
    return enkel([
        li(r'Följ den streckade linjen \(y=4\) till grafen', p('Linjen skär grafen på två ställen.')),
        li('Läs av x-koordinaterna i skärningspunkterna', mt(r'x=-1'), mt(r'x=3'),
           p('Ekvationen frågar efter x, inte efter höjden 4.')),
    ], r'\(x=-1\) och \(x=3\)',
        t=byt_t(g, ('Lös ekvationen f(x) = 4 med hjälp av grafen. Den streckade linjen är y = 4.',
                    r'Lös ekvationen \(f(x)=4\) med hjälp av grafen. Den streckade linjen är \(y=4\).')))


def u_2_27(g):
    return enkel([
        li(r'Kalla det som står i parentesen \(u\)', mt(r'u=x-2'), p(r'Ekvationen blir \(f(u)=1\).')),
        li('Läs av var grafen har höjden 1', mt(r'u=-3'), mt(r'u=1'), mt(r'u=4')),
        li(r'Lös \(x-2=u\) för varje värde', mt(r'x=-3+2=-1'), mt(r'x=1+2=3'), mt(r'x=4+2=6'),
           p(r'För \(x=6\) blir \(x-2=4\), som ligger inom definitionsmängden.')),
    ], r'\(x=-1\), \(x=3\) och \(x=6\)',
        ledtrad=r'Leta först upp de tal som \(f\) ger värdet 1 för. Vad måste \(x-2\) då vara?',
        t=byt_t(g, ('Lös ekvationen f(x − 2) = 1 med hjälp av grafen.',
                    r'Lös ekvationen \(f(x-2)=1\) med hjälp av grafen.'),
                ('Grafen visar f för hela definitionsmängden −4 ≤ x ≤ 5.',
                 r'Grafen visar \(f\) för hela definitionsmängden \(-4\le x\le5\).')))


def u_2_28(g):
    return enkel([
        li(r'Den streckade linjen visar höjden \(y=5\)'),
        li('Läs av x-koordinaten där linjen möter grafen', mt(r'x=1')),
    ], r'\(x=1\)', t=byt_t(g, ('Lös ekvationen f(x) = 5 grafiskt.', r'Lös ekvationen \(f(x)=5\) grafiskt.')))


def u_2_52(g):
    return enkel([
        li(r'Linjen \(y=2\) skär grafen i fyra punkter', p('Två av dem kan läsas av direkt i rutnätet.'),
           mt(r'x=-3'), mt(r'x=3')),
        li(r'Segmentet från \((-2,\ 4)\) till \((0,\ 1)\)',
           p(r'Där sjunker \(y\) med 3 när \(x\) ökar med 2, alltså 1,5 för varje steg i \(x\). '
             r'Från höjden 1 vid \(x=0\) till höjden 2 går man \(\dfrac{1}{1{,}5}=\dfrac{2}{3}\) steg åt vänster.'),
           mt(r'x=-\frac{2}{3}')),
        li('Grafen är symmetrisk kring y-axeln', mt(r'x=\frac{2}{3}')),
        li(r'Grafen ligger på eller över linjen \(y=2\) mellan skärningarna',
           mt(r'-3\le x\le-\frac{2}{3}'), mt(r'\frac{2}{3}\le x\le3'),
           p(r'Gränserna ingår, eftersom \(f(x)=2\) uppfyller \(f(x)\ge2\).')),
    ], r'\(-3\le x\le-\frac{2}{3}\) eller \(\frac{2}{3}\le x\le3\). Gränserna ingår eftersom \(f(x)=2\) '
       r'uppfyller \(f(x)\ge2\).',
        t=byt_t(g, ('Bestäm alla x som uppfyller f(x) ≥ 2.', r'Bestäm alla \(x\) som uppfyller \(f(x)\ge2\).')))


def u_2_96(g):
    return enkel([
        li('Hitta höjden 9 på y-axeln',
           p('Varje ruta är 2 enheter, så 9 ligger mitt emellan 8 och 10. Där går den streckade linjen.')),
        li(r'Den streckade linjen skär grafen där \(x=4\)', mt(r'x=4')),
    ], r'\(x=4\)',
        t=byt_t(g, ('Lös ekvationen f(x) = 9 grafiskt. Den streckade linjen är y = 9.',
                    r'Lös ekvationen \(f(x)=9\) grafiskt. Den streckade linjen är \(y=9\).')))


def u_2_97(g):
    return enkel([
        li(r'Graferna skär varandra där \(f(x)=g(x)\)',
           p(r'Skärningspunkterna är \((0,\ 1)\) och \((3,\ 4)\).'), mt(r'x=0'), mt(r'x=3')),
        li(r'Mellan skärningarna ligger \(f\) under \(g\)',
           p(r'Där är \(f(x)\lt g(x)\). I skärningspunkterna är graferna lika höga, så gränserna ingår inte.'),
           mt(r'0\lt x\lt3')),
    ], r'\(f(x)=g(x)\) för \(x=0\) och \(x=3\). \(f(x)\lt g(x)\) för \(0\lt x\lt3\).',
        t=byt_t(g, ('Bestäm alla lösningar till f(x) = g(x). För vilka x är f(x) &lt; g(x)?',
                    r'Bestäm alla lösningar till \(f(x)=g(x)\). För vilka \(x\) är \(f(x)\lt g(x)\)?')))


def u_2_98(g):
    return enkel([
        li('Bollen är på marken när höjden är 0',
           p(r'Grafen når höjden 0 vid två tidpunkter: \(t=0\) och \(t=6\).')),
        li(r'Kastet sker vid \(t=0\), så landningen är den andra tidpunkten', mt(r't=6')),
    ], '6 sekunder.',
        t=byt_t(g, ('som kastas från marken vid t = 0.', r'som kastas från marken vid \(t=0\).')))


def u_2_99(g):
    return enkel([
        li(r'Kalla det som står i parentesen \(u\)', mt(r'u=2x-1'), p(r'Ekvationen blir \(f(u)=4\).')),
        li('Grafen har höjden 4 i de två topparna', mt(r'u=-2'), mt(r'u=3')),
        li(r'Lös \(2x-1=-2\)', mt(r'2x=-1'), mt(r'x=-0{,}5')),
        li(r'Lös \(2x-1=3\)', mt(r'2x=4'), mt(r'x=2')),
    ], r'\(x=-0{,}5\) och \(x=2\)',
        ledtrad=r'Vilka tal ger höjden 4 i grafen? Vad måste \(2x-1\) då vara?',
        t=byt_t(g, ('Lös ekvationen f(2x − 1) = 4 med hjälp av grafen.',
                    r'Lös ekvationen \(f(2x-1)=4\) med hjälp av grafen.')))


def u_2_100(g):
    return enkel([
        li(r'Graferna skär varandra i punkten \((2,\ 3)\)'),
        li(r'Ekvationen \(f(x)=g(x)\) frågar efter \(x\)',
           p(r'Talet 3 är höjden där graferna möts, alltså \(f(2)=g(2)=3\).'), mt(r'x=2')),
    ], r'\(x=2\)', t=byt_t(g, ('Lös ekvationen f(x) = g(x) grafiskt.', r'Lös ekvationen \(f(x)=g(x)\) grafiskt.')))


def u_2_101(g):
    return enkel([
        li('Höjder där antalet skärningar kan ändras',
           p(r'Grafen har topparna på höjden 4, botten på höjden \(-2\) och ändpunkterna på höjden 0.')),
        li(r'\(0\lt p\lt4\): fyra skärningar', p(r'Den vågräta linjen \(y=p\) skär alla fyra segmenten i olika punkter.')),
        li(r'\(p=0\): fortfarande fyra',
           p(r'Linjen går genom ändpunkterna \(x=-4\) och \(x=4\) och skär de två inre segmenten.')),
        li(r'\(p=4\) och \(p\lt0\): färre än fyra',
           p(r'Vid \(p=4\) finns bara de två topparna. För \(-2\lt p\lt0\) finns två skärningar, '
             r'vid \(p=-2\) en och för \(p\lt-2\) eller \(p\gt4\) ingen.')),
    ], r'\(0\le p\lt4\)',
        t=byt_t(g, ('För vilka reella p har f(x) = p exakt fyra lösningar?',
                    r'För vilka reella \(p\) har \(f(x)=p\) exakt fyra lösningar?')))


def u_2_102(g):
    return enkel([
        li('Graferna skär varandra mitt emellan 7 och 8 timmar', mt(r'x\approx7{,}5')),
        li('Läs av kostnaden i skärningspunkten', p('Höjden ligger ungefär mitt emellan 80 och 90 kr.'),
           mt(r'y\approx85')),
        li('Kontroll med linjernas startvärden och lutningar',
           p('A börjar på 40 kr och ökar med 6 kr per timme. B börjar på 10 kr och ökar med 10 kr per timme.'),
           mt(r'40+6x=10+10x'), mt(r'30=4x'), mt(r'x=7{,}5'), mt(r'40+6\cdot7{,}5=85')),
    ], 'Efter 7,5 timmar kostar båda alternativen 85 kr.',
        t=byt_t(g, ('Tiden x är i timmar', r'Tiden \(x\) är i timmar')))


def u_2_103(g):
    d = delf(g, (
        [li(r'Gå lodrätt från \(x=2\) till grafen', p('Grafen har sin lägsta punkt där, på höjden 6.'), mt(r'f(2)=6'))],
        r'\(f(2)=6\)',
        'Börja på x-axeln vid 2. Hur högt ligger grafen där?'
    ), (
        [li(r'Gå vågrätt från 9 på y-axeln', p('Den streckade linjen skär grafen på två ställen.')),
         li('Läs av x-koordinaterna i skärningspunkterna', mt(r'x=-1'), mt(r'x=5'))],
        r'\(x=-1\) och \(x=5\)',
        'Börja på y-axeln vid 9. Var skär den streckade linjen grafen?'
    ))
    d['t'] = byt_t(g, ('a) Bestäm f(2).<br>b) Lös ekvationen f(x) = 9.',
                       r'a) Bestäm \(f(2)\).<br>b) Lös ekvationen \(f(x)=9\).'))
    d['delar'][0]['t'] = byt_t(g['spelDelar'][0], ('<p>Bestäm f(2).</p>', r'<p>Bestäm \(f(2)\).</p>'))
    d['delar'][1]['t'] = byt_t(g['spelDelar'][1], ('<p>Lös ekvationen f(x) = 9.</p>', r'<p>Lös ekvationen \(f(x)=9\).</p>'))
    return d


def u_2_104(g):
    return enkel([
        li(r'Punkten \((4,\ 12)\) betyder att \(x=4\) ger \(y=12\)', mt(r'f(4)=12')),
        li('De andra slutsatserna går inte att dra',
           p(r'\(f(12)=4\) blandar ihop \(x\) och \(y\). Punkten säger inget om vad \(f\) ger för andra \(x\).')),
    ], r'\(f(4)=12\)', ledtrad=r'Vilken koordinat är \(x\), och vilken är \(f(x)\)?',
        t=byt_t(g, ('Punkten (4,12) ligger på grafen y = f(x).', r'Punkten \((4,\ 12)\) ligger på grafen \(y=f(x)\).')))


def u_2_105(g):
    return enkel([
        li('Plattformen når 4 m på väg upp',
           p('Den stiger 6 m på 2 minuter, alltså 3 m per minut.'), mt(r't=\frac{4}{3}\approx1{,}33')),
        li('Plattformen passerar 4 m på väg ned',
           p(r'Den sjunker 6 m på 3 minuter, alltså 2 m per minut. Från 6 m till 4 m tar det 1 minut efter \(t=5\).'),
           mt(r't=6')),
        li('Tiden mellan de två tidpunkterna', mt(r'6-1{,}33\approx4{,}7')),
    ], 'Ungefär 4,7 minuter.')


def u_2_136(g):
    return enkel([
        li(r'Graferna skär varandra i ungefär \((-1;\ 2{,}5)\)'),
        li('Ekvationen frågar efter x-koordinaten', mt(r'x=-1')),
    ], r'\(x=-1\)', t=byt_t(g, ('Lös ekvationen f(x) = g(x) grafiskt.', r'Lös ekvationen \(f(x)=g(x)\) grafiskt.')))


def u_2_137(g):
    return enkel([
        li('Höjder där antalet skärningar kan ändras',
           p(r'Botten ligger på \(-2\), ändpunkterna på 1 och 0 och topparna på 4 och 3.')),
        li(r'\(-2\lt p\lt0\): två skärningar', p('Linjen skär bara de två segmenten som möts i botten.')),
        li(r'\(0\le p\le3\): tre eller fyra skärningar',
           p(r'Vid \(p=0\) tillkommer ändpunkten \((5,\ 0)\). Mellan 0 och 3 skär linjen tre eller fyra segment. '
             r'Vid \(p=3\) går linjen genom den högra toppen, så det blir tre.')),
        li(r'\(3\lt p\lt4\): två skärningar',
           p(r'Linjen skär bara de två segmenten vid den högsta toppen. Vid \(p=4\) finns bara toppen själv.')),
    ], r'\(-2\lt p\lt0\) eller \(3\lt p\lt4\)',
        t=byt_t(g, ('För vilka reella p har f(x) = p exakt två lösningar?',
                    r'För vilka reella \(p\) har \(f(x)=p\) exakt två lösningar?')))


def u_2_138(g):
    return enkel([
        li('Läs av skärningspunkten i figuren',
           p(r'Den ligger lite till höger om \(x=2\) och strax under \(y=6\).'), mt(r'x\approx2{,}3'), mt(r'y\approx5{,}7')),
        li(r'Kontroll med \(f(x)=g(x)\)', mt(r'2x+1=8-x'), mt(r'3x=7'), mt(r'x=\frac{7}{3}\approx2{,}33'),
           mt(r'y=2\cdot\frac{7}{3}+1=\frac{17}{3}\approx5{,}67')),
    ], r'Ungefär \((2{,}3;\ 5{,}7)\).',
        t=byt_t(g, ('Två funktioner är f(x) = 2x + 1 och g(x) = 8 − x.',
                    r'Två funktioner är \(f(x)=2x+1\) och \(g(x)=8-x\).')))


def u_2_139(g):
    return enkel([
        li(r'Yttre steget: \(f(u)=3\) i de två topparna', mt(r'u=-2'), mt(r'u=2'),
           p(r'Alltså måste \(f(x)=-2\) eller \(f(x)=2\).')),
        li(r'\(f(x)=-2\) är omöjligt', p(r'Grafens lägsta värde är \(-1\).')),
        li('Ytterdelarna: höjden ändras 3 på 2 steg',
           p(r'Från \((-4,\ 0)\) upp till höjden 2 behövs \(\dfrac{2}{3}\cdot2=\dfrac{4}{3}\) steg.'),
           mt(r'x=-4+\frac{4}{3}=-\frac{8}{3}'), p('På andra sidan, av symmetrin:'), mt(r'x=\frac{8}{3}')),
        li('Innerdelarna: höjden ändras 4 på 2 steg',
           p(r'Från \((0,\ -1)\) upp till höjden 2 är det 3 enheter, alltså \(\dfrac{3}{4}\cdot2=\dfrac{3}{2}\) steg.'),
           mt(r'x=-\frac{3}{2}'), mt(r'x=\frac{3}{2}')),
    ], r'\(x=-\frac{8}{3}\), \(x=-\frac{3}{2}\), \(x=\frac{3}{2}\) och \(x=\frac{8}{3}\)',
        t=byt_t(g, ('Lös ekvationen f(f(x)) = 3.', r'Lös ekvationen \(f(f(x))=3\).')))


def u_2_140(g):
    return enkel([
        li('Börja på y-axeln vid 1 och gå vågrätt till grafen'),
        li('Gå lodrätt ned till x-axeln', mt(r'x=3')),
    ], r'\(x=3\)', t=byt_t(g, ('Lös ekvationen f(x) = 1 grafiskt.', r'Lös ekvationen \(f(x)=1\) grafiskt.')))


def u_2_141(g):
    return enkel([
        li(r'Grafens högsta punkt ligger där \(x=1\)', p('Där är höjden 4.'), mt(r'f(1)=4')),
        li('Grafen skär x-axeln i två punkter', mt(r'x=-1'), mt(r'x=3')),
        li('Grafen ligger över x-axeln mellan skärningspunkterna', mt(r'-1\lt x\lt3'),
           p(r'Gränserna ingår inte, eftersom \(f(x)=0\) där och inte större än 0.')),
    ], r'\(f(1)=4\). \(f(x)=0\) för \(x=-1\) och \(x=3\). \(f(x)\gt0\) för \(-1\lt x\lt3\).',
        t=byt_t(g, ('Bestäm f(1). Bestäm sedan grafiskt alla lösningar till f(x) = 0 och det intervall där f(x) &gt; 0.',
                    r'Bestäm \(f(1)\). Bestäm sedan grafiskt alla lösningar till \(f(x)=0\) och det intervall där '
                    r'\(f(x)\gt0\).')))


def u_2_142(g):
    return enkel([
        li('Hitta 45 liter på y-axeln',
           p('Varje numrerat steg är 15 liter, så 45 är det tredje steget. Där går den streckade linjen.')),
        li(r'Den streckade linjen skär grafen vid \(t=5\)', mt(r't=5')),
    ], '5 minuter.',
        t=byt_t(g, ('Grafen visar vattenmängden W(t) efter t minuter.',
                    r'Grafen visar vattenmängden \(W(t)\) liter efter \(t\) minuter.')))


def u_2_143(g):
    return enkel([
        li(r'Grafiskt: graferna skär varandra i \((4,\ 2)\)', mt(r'x=4')),
        li(r'Algebraiskt: lös \(-x+6=0{,}5x\)', mt(r'6=1{,}5x'), mt(r'x=4')),
        li('Kontroll', mt(r'f(4)=-4+6=2'), mt(r'g(4)=0{,}5\cdot4=2')),
    ], r'\(x=4\)',
        t=byt_t(g, ('Figuren visar f(x) = −x + 6 och g(x) = 0,5x. Bestäm x-värdet där funktionerna är lika',
                    r'Figuren visar \(f(x)=-x+6\) och \(g(x)=0{,}5x\). Bestäm det \(x\) där funktionerna är lika')))


def u_2_144(g):
    return enkel([
        li(r'\(f(x)=0\) där grafen skär x-axeln', p('Grafen går genom x-axeln på tre ställen.')),
        li('Läs av de tre x-värdena', mt(r'x=-3'), mt(r'x=1'), mt(r'x=4')),
    ], r'\(x=-3\), \(x=1\) och \(x=4\)',
        t=byt_t(g, ('Lös ekvationen f(x) = 0 grafiskt.', r'Lös ekvationen \(f(x)=0\) grafiskt.')))


def u_2_145(g):
    return enkel([
        li(r'Yttre steget: \(f(u)=2\)', mt(r'u=-3'), mt(r'u=1'), p(r'Alltså måste \(f(x)=-3\) eller \(f(x)=1\).')),
        li(r'\(f(x)=-3\) är omöjligt', p(r'Grafens lägsta värde är \(-2\).')),
        li(r'Inre steget: linjen \(y=1\) skär grafen tre gånger',
           p('Varje segment ändras 4 i höjd på 2 steg, alltså 2 för varje steg i x.'),
           mt(r'x=-2{,}5'), mt(r'x=0{,}5'), mt(r'x=1{,}5')),
        li('Kontroll', p(r'Varje \(x\) ger först \(f(x)=1\) och sedan \(f(1)=2\).')),
    ], r'\(x=-2{,}5\), \(x=0{,}5\) och \(x=1{,}5\)',
        t=byt_t(g, ('Lös ekvationen f(f(x)) = 2.', r'Lös ekvationen \(f(f(x))=2\).')))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
