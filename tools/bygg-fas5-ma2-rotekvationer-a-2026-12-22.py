r"""Kvalitetslyft fas 5, Ma2c: rotekvationer, första delen 2.18–2.516 (19 uppgifter, 2026-12-22).

Tretton facit var löpande stycken utan rubriker, med ⇒-kedjor, ”alltså” och ”Kontroll: båda värdena uppfyller
ursprungsekvationen” utan att insättningen visades. 2.515 hoppade över hela räkningen (”Efter förenkling
fås”), och 2.29 påstod att den andra roten är \(1-3a\) utan att visa varför. Pq-uppgifterna hade aligned-block
och rubriker som ”Beräkna båda rötterna”. Nu har varje facit egna steg för villkoret, kvadreringen, lösningen och
prövningen i ursprungsekvationen, och prövningen visas med siffror för varje rot. 2.97 och 2.473 löses genom att
bryta ut \(x\), 2.476 med kvadratrotsmetoden och 2.29 med summan av rötterna. 2.38 och 2.251 är exakt samma
uppgift; de får olika facit (villkoret först eller prövning sist), och dubbletten noteras i loggen för beslut.
Ledtrådarna i 2.29, 2.475 och 2.515 skriver matematik i matematikläge. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-rotekvationer-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'rotekvationer'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def pq(p_, q_, halv, *rader):
    """Två steg som de äldre pq-testerna kräver: formeln med p och q, sedan insättningen."""
    return [li(PQR, p(rf'Här är \(p={p_}\) och \(q={q_}\).')),
            li(rf'Sätt in p och q: \(-\frac{{p}}{{2}}={halv}\)', *[mt(r) for r in rader])]


def u_2_18(g):
    return en(
        [li(r'Kvadrera båda leden: \((x+1)^2=x^2+2x+1\)', mt(r'3x+1=x^2+2x+1'), mt(r'x^2-x=0')),
         li(r'Bryt ut \(x\)', mt(r'x(x-1)=0'), p(r'Nollproduktmetoden ger \(x=0\) eller \(x=1\).')),
         li('Pröva båda i ekvationen med roten kvar', mt(r'x=0\colon\ \sqrt{1}=1=0+1'),
            mt(r'x=1\colon\ \sqrt{4}=2=1+1'), p('Båda rötterna stämmer.'))],
        r'\(x=0\) eller \(x=1\)')


def u_2_29(g):
    return en(
        [li(r'Sätt in \(x=a\): \(\sqrt{a+4}=2a\)', p(r'En kvadratrot är aldrig negativ, så \(2a\ge0\) och \(a\ge0\).')),
         li('Kvadrera båda leden', mt(r'a+4=4a^2'), mt(r'4a^2-a-4=0'), mt(r'a^2-\frac{1}{4}a-1=0')),
         li(r'Pq-formeln med \(p=-\frac{1}{4}\) och \(q=-1\)', mt(r'a=\frac{1}{8}\pm\sqrt{\frac{1}{64}+1}'),
            mt(r'a=\frac{1\pm\sqrt{65}}{8}'),
            p(r'Bara \(a=\frac{1+\sqrt{65}}{8}\approx1{,}13\) uppfyller \(a\ge0\).')),
         li(r'Kvadrera \(\sqrt{x+4}=x+a\) för att hitta den andra roten', mt(r'x+4=x^2+2ax+a^2'),
            mt(r'x^2+(2a-1)x+a^2-4=0'),
            p(r'Rötternas summa är \(1-2a\). Den ena roten är \(a\), så den andra är \(1-2a-a=1-3a\).')),
         li(r'Pröva \(x=1-3a\) i högerledet', mt(r'(1-3a)+a=1-2a'),
            p(r'Med \(a\approx1{,}13\) är \(1-2a\lt0\). Högerledet blir negativt, men roten kan inte vara negativ.'))],
        r'\(a=\frac{1+\sqrt{65}}{8}\), och ingen ytterligare lösning finns.',
        ledtrad=r'Sätt \(x=a\) i ekvationen. Tänk på att högerledet måste vara minst 0. Kontrollera sedan den andra roten efter kvadrering.')


def u_2_38(g):
    return en(
        [li(r'Villkor: högerledet \(x-1\) får inte vara negativt', mt(r'x\ge1')),
         li('Kvadrera båda leden', mt(r'x+5=(x-1)^2'), mt(r'x+5=x^2-2x+1'), mt(r'x^2-3x-4=0')),
         *pq('-3', '-4', r'1{,}5', r'x=1{,}5\pm\sqrt{2{,}25+4}', r'x=1{,}5\pm\sqrt{6{,}25}', r'x=1{,}5\pm2{,}5'),
         li(r'Pröva \(x=4\) och \(x=-1\) mot villkoret',
            p(r'\(x=-1\) bryter mot \(x\ge1\) och är en falsk rot. Kontroll av \(x=4\): \(\sqrt{9}=3=4-1\).'))],
        r'\(x=4\)')


def u_2_59(g):
    return en(
        [li(r'Roten är ensam: kvadrera båda leden', mt(r'3x-2=25')),
         li(r'Lös den linjära ekvationen', mt(r'3x=27'), mt(r'x=9')),
         li(r'Pröva: \(\sqrt{3\cdot9-2}=\sqrt{25}=5\)', p('Lösningen stämmer.'))],
        r'\(x=9\).', ledtrad=r'Kvadrera båda leden, så att du får \(3x-2=25\). Pröva svaret i ekvationen.')


def u_2_70(g):
    return en(
        [li(r'Villkor: \(x-1\ge0\)', mt(r'x\ge1')),
         li('Kvadrera båda leden', mt(r'x+7=x^2-2x+1'), mt(r'x^2-3x-6=0')),
         li(r'Pq-formeln med \(p=-3\) och \(q=-6\)', mt(r'x=\frac{3}{2}\pm\sqrt{\frac{9}{4}+6}'),
            mt(r'x=\frac{3}{2}\pm\sqrt{\frac{33}{4}}'), mt(r'x=\frac{3\pm\sqrt{33}}{2}')),
         li(r'Bara roten med plustecken uppfyller \(x\ge1\)',
            p(r'\(\frac{3-\sqrt{33}}{2}\approx-1{,}37\) är en falsk rot. \(\frac{3+\sqrt{33}}{2}\approx4{,}37\) ger \(\sqrt{11{,}37}\approx3{,}37=4{,}37-1\).'))],
        r'\(x=\frac{3+\sqrt{33}}{2}\approx4{,}37\).')


def u_2_78(g):
    return en(
        [li(r'Båda rötterna är definierade när \(x\ge5\)', p(r'\(x-5\ge0\) ger \(x\ge5\), och då är också \(x+4\ge0\).')),
         li(r'Isolera \(\sqrt{x+4}\) och kvadrera', mt(r'\sqrt{x+4}=5-\sqrt{x-5}'),
            mt(r'x+4=25-10\sqrt{x-5}+x-5')),
         li(r'Lös ut \(\sqrt{x-5}\)', mt(r'10\sqrt{x-5}=16'), mt(r'\sqrt{x-5}=\frac{8}{5}')),
         li('Kvadrera en gång till', mt(r'x-5=\frac{64}{25}'), mt(r'x=\frac{189}{25}')),
         li(r'Pröva \(x=\frac{189}{25}=7{,}56\)', mt(r'\sqrt{11{,}56}+\sqrt{2{,}56}=3{,}4+1{,}6=5'))],
        r'\(x=\frac{189}{25}\)')


def u_2_97(g):
    return en(
        [li(r'Villkor: \(x-2\ge0\)', mt(r'x\ge2')),
         li(r'Kvadrera båda leden: \((x-2)^2=x^2-4x+4\)', mt(r'x+4=x^2-4x+4'), mt(r'x^2-5x=0')),
         li(r'Bryt ut \(x\)', mt(r'x(x-5)=0'), p(r'Nollproduktmetoden ger \(x=0\) eller \(x=5\).')),
         li(r'\(x=0\) bryter mot villkoret',
            p(r'\(x=0\) ger \(\sqrt{4}=2\) men högerledet \(-2\). Kontroll av \(x=5\): \(\sqrt{9}=3=5-2\).'))],
        r'\(x=5\)')


def u_2_111(g):
    a = [li(r'Sätt in \(x=9\) i ekvationen', mt(r'\sqrt{9+a}=9')),
         li('Kvadrera båda leden', mt(r'9+a=81'), mt(r'a=72')),
         li(r'Pröva: \(\sqrt{9+72}=\sqrt{81}=9\)', p(r'Med \(a=72\) är \(x=9\) en lösning.'))]
    b = [li(r'Ekvationen med \(a=72\), som är givet i frågan', mt(r'\sqrt{x+72}=x')),
         li('Kvadrera båda leden', mt(r'x+72=x^2'), mt(r'x^2-x-72=0')),
         *pq('-1', '-72', r'0{,}5', r'x=0{,}5\pm\sqrt{0{,}25+72}', r'x=0{,}5\pm\sqrt{72{,}25}', r'x=0{,}5\pm8{,}5'),
         li(r'Pröva \(x=-8\) i ekvationen med roten kvar',
            p(r'\(\sqrt{-8+72}=\sqrt{64}=8\), men högerledet är \(-8\). Roten \(-8\) är falsk, så bara \(x=9\) fungerar.'))]
    return delf(g, (a, r'\(a=72\).', r'Sätt in \(x=9\) i \(\sqrt{x+a}=x\) och kvadrera.'),
                (b, 'Nej, det finns ingen ytterligare lösning.',
                 r'Lös \(\sqrt{x+72}=x\) och pröva varje rot i ekvationen med roten kvar.'))


def u_2_118(g):
    return en(
        [li(r'Roten är ensam: kvadrera båda leden', mt(r'x+5=16')),
         li(r'Lös ut \(x\)', mt(r'x=11')),
         li(r'Pröva: \(\sqrt{11+5}=\sqrt{16}=4\)', p('Lösningen stämmer.'))],
        r'\(x=11\).', ledtrad=r'Vilket tal har kvadratroten 4? Sätt \(x+5\) lika med det talet.')


def u_2_251(g):
    return en(
        [li('Kvadrera båda leden', mt(r'x+5=(x-1)^2'), mt(r'x+5=x^2-2x+1'), mt(r'x^2-3x-4=0'),
            p('Kvadreringen kan ge falska rötter, så rötterna prövas sist.')),
         *pq('-3', '-4', r'1{,}5', r'x=1{,}5\pm\sqrt{2{,}25+4}', r'x=1{,}5\pm\sqrt{6{,}25}', r'x=1{,}5\pm2{,}5'),
         li(r'Pröva \(x=4\) och \(x=-1\) i ekvationen med roten kvar', mt(r'x=4\colon\ \sqrt{9}=3=4-1'),
            mt(r'x=-1\colon\ \sqrt{4}=2\ne-2'), p(r'\(x=-1\) är en falsk rot.'))],
        r'\(x=4\)')


def u_2_268(g):
    return en(
        [li(r'Kvadrera båda leden: \(\left(\sqrt{2x-1}\right)^2=2x-1\)', mt(r'2x-1=25')),
         li(r'Lös ut \(x\)', mt(r'2x=26'), mt(r'x=13')),
         li(r'Pröva: \(\sqrt{2\cdot13-1}=\sqrt{25}=5\)', p('Lösningen stämmer.'))],
        r'\(x=13\)')


def u_2_283(g):
    return en(
        [li(r'Villkor: \(x-2\ge0\)', mt(r'x\ge2')),
         li('Kvadrera båda leden', mt(r'x+10=(x-2)^2'), mt(r'x+10=x^2-4x+4'), mt(r'x^2-5x-6=0')),
         *pq('-5', '-6', r'2{,}5', r'x=2{,}5\pm\sqrt{6{,}25+6}', r'x=2{,}5\pm\sqrt{12{,}25}', r'x=2{,}5\pm3{,}5'),
         li(r'Pröva \(x=6\) och \(x=-1\)', mt(r'x=6\colon\ \sqrt{16}=4=6-2'), mt(r'x=-1\colon\ \sqrt{9}=3\ne-3'),
            p(r'\(x=-1\) är en falsk rot.'))],
        r'\(x=6\).')


def u_2_472(g):
    return en(
        [li(r'Byt variabel: \(y=\sqrt{x+4}\) med \(y\ge0\)',
            p(r'Då är \(x=y^2-4\), och varje \(y\ge0\) ger precis ett \(x\).'), mt(r'y=y^2-4+a'),
            mt(r'y^2-y+(a-4)=0')),
         li(r'Kvadratkomplettering: \(\left(y-\frac{1}{2}\right)^2=\frac{17}{4}-a\)',
            p(r'Om \(a\gt\frac{17}{4}\) finns ingen lösning. Om \(a=\frac{17}{4}\) finns bara \(y=\frac{1}{2}\).')),
         li(r'Rötterna \(y=\frac{1}{2}\pm\sqrt{\frac{17}{4}-a}\) när \(a\lt\frac{17}{4}\)',
            p(r'Den större roten är alltid positiv. Den mindre är negativ när \(\sqrt{\frac{17}{4}-a}\gt\frac{1}{2}\).'),
            mt(r'\frac{17}{4}-a\gt\frac{1}{4}'), mt(r'a\lt4')),
         li(r'Antal tillåtna rötter för olika \(a\)',
            p(r'För \(a\lt4\) är bara den större roten tillåten: en lösning. För \(4\le a\lt\frac{17}{4}\) är båda rötterna minst 0: två lösningar.'))],
        r'Exakt en reell lösning fås för \(a\lt4\) eller \(a=17/4\).')


def u_2_473(g):
    return en(
        [li(r'Villkor: \(x+2\ge0\)', mt(r'x\ge-2')),
         li(r'Kvadrera båda leden: \((x+2)^2=x^2+4x+4\)', mt(r'3x+4=x^2+4x+4'), mt(r'x^2+x=0')),
         li(r'Bryt ut \(x\)', mt(r'x(x+1)=0'), p(r'Nollproduktmetoden ger \(x=0\) eller \(x=-1\).')),
         li('Pröva båda rötterna', mt(r'x=0\colon\ \sqrt{4}=2=0+2'), mt(r'x=-1\colon\ \sqrt{1}=1=-1+2'),
            p('Båda stämmer.'))],
        r'\(x=0\) eller \(x=-1\).')


def u_2_474(g):
    return en(
        [li(r'Roten är ensam: kvadrera båda leden', mt(r'2x+1=49')),
         li(r'Lös den linjära ekvationen', mt(r'2x=48'), mt(r'x=24')),
         li(r'Pröva: \(\sqrt{2\cdot24+1}=\sqrt{49}=7\)', p('Lösningen stämmer.'))],
        r'\(x=24\).')


def u_2_475(g):
    return en(
        [li(r'Roten är aldrig negativ, så \(x\ge0\)', p(r'Högerledet är \(x\).')),
         li('Kvadrera båda leden', mt(r'2x+3=x^2'), mt(r'x^2-2x-3=0')),
         *pq('-2', '-3', '1', r'x=1\pm\sqrt{1+3}', r'x=1\pm2'),
         li(r'Pröva \(x=3\) och \(x=-1\)', mt(r'x=3\colon\ \sqrt{9}=3'), mt(r'x=-1\colon\ \sqrt{1}=1\ne-1'),
            p(r'\(x=-1\) bryter mot \(x\ge0\) och är en falsk rot.'))],
        r'\(x=3\).',
        ledtrad=r'Vänsterledet är en kvadratrot, så \(x\) måste vara minst 0. Kvadrera och pröva rötterna.')


def u_2_476(g):
    return en(
        [li(r'Villkor: \(x+2\ge0\)', mt(r'x\ge-2')),
         li('Kvadrera båda leden', mt(r'4x+5=x^2+4x+4'), mt(r'x^2=1')),
         li(r'Kvadratrotsmetoden: \(x=\pm1\)', mt(r'x=1\colon\ \sqrt{9}=3=1+2'), mt(r'x=-1\colon\ \sqrt{1}=1=-1+2'),
            p('Båda rötterna stämmer.'))],
        r'\(x=-1\) eller \(x=1\).')


def u_2_515(g):
    return en(
        [li(r'Avståndsformeln: \(PA=\sqrt{(x-1)^2+3^2}\) och \(PB=\sqrt{(x-7)^2+3^2}\)',
            mt(r'\sqrt{(x-1)^2+9}'), mt(r'=\sqrt{(x-7)^2+9}+2')),
         li('Kvadrera båda leden', p(r'Kvadrera \(PA=PB+2\): \(PA^2=PB^2+4PB+4\).'), mt(r'(x-1)^2+9'), mt(r'=(x-7)^2+9+4PB+4'), mt(r'x^2-2x+1'), mt(r'=x^2-14x+53+4PB'),
            mt(r'12x-52=4PB'), mt(r'PB=3x-13')),
         li(r'Kvadrera \(\sqrt{(x-7)^2+9}=3x-13\)', p(r'Villkor: \(3x-13\ge0\), så \(x\ge\frac{13}{3}\).'),
            mt(r'x^2-14x+58=9x^2-78x+169'), mt(r'8x^2-64x+111=0'), mt(r'x^2-8x+\frac{111}{8}=0')),
         li(r'Pq-formeln med \(p=-8\) och \(q=\frac{111}{8}\)', mt(r'x=4\pm\sqrt{16-\frac{111}{8}}'),
            mt(r'x=4\pm\sqrt{\frac{17}{8}}'), mt(r'x=4\pm\frac{\sqrt{34}}{4}')),
         li(r'Bara \(x\approx5{,}46\) uppfyller \(x\ge\frac{13}{3}\)',
            p(r'\(x\approx2{,}54\) är falsk. Med \(x\approx5{,}46\) blir \(PA\approx5{,}37\) och \(PB\approx3{,}37\), och skillnaden är 2.'))],
        r'\(x=4+\frac{\sqrt{34}}4\approx5{,}46\)',
        ledtrad=r'Skriv avstånden med avståndsformeln och sätt \(PA=PB+2\). Kvadrera två gånger och pröva rötterna.')


def u_2_516(g):
    return en(
        [li(r'Roten är ensam: kvadrera båda leden', mt(r'x+12=25')),
         li(r'Lös ut \(x\)', mt(r'x=13')),
         li(r'Pröva: \(\sqrt{13+12}=\sqrt{25}=5\)', p('Lösningen stämmer.'))],
        r'\(x=13\).', ledtrad=r'Vilket tal har kvadratroten 5? Sätt \(x+12\) lika med det talet.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
