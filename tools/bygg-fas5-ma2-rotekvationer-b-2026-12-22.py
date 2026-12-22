r"""Kvalitetslyft fas 5, Ma2c: rotekvationer, andra delen 2.604–6.13 och 2.1119–2.1128 (17 uppgifter, 2026-12-22).

2.624, 2.722 och 2.767 hade löpande stycken utan rubriker, ⇔-kedjor, ”alltså” och ”dvs.”. 2.624 inleddes med
”Idé.” utanför stegen. Pq-uppgifterna hade aligned-block och rubriker som ”Beräkna båda rötterna”. 2.1119–2.1128
hade ⇒ i raderna, prövning i ord utan insättning och ”Ungefär” i svaren. Nu har varje facit egna steg för att
isolera roten, kvadrera, lösa och pröva, och varje rot prövas med siffror. 2.722 och 2.1124 faktoriseras, så att
2.722 inte får samma facit som 2.475 (samma ekvation, noteras för beslut). Svaren är omräknade; 2.1127 och 2.1128
svarar med ”cirka”.

Kör: python3 tools/bygg-fas5-ma2-rotekvationer-b-2026-12-22.py [--skriv]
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


def u_2_604(g):
    return en(
        [li(r'Kvadrera båda leden: \(\left(\sqrt{x+7}\right)^2=x+7\)', mt(r'x+7=16')),
         li(r'Lös ut \(x\)', mt(r'x=9')),
         li(r'Pröva: \(\sqrt{9+7}=\sqrt{16}=4\)', p('Lösningen stämmer.'))],
        r'\(x=9\)', ledtrad=r'Vilket tal har kvadratroten 4? Sätt \(x+7\) lika med det talet.')


def u_2_624(g):
    a = [li(r'Pythagoras sats för vajrarna: \(\sqrt{x^2+12^2}\) och \(\sqrt{(21-x)^2+12^2}\)',
            mt(r'\sqrt{x^2+144}'), mt(r'+\sqrt{(21-x)^2+144}=33')),
         li(r'Isolera \(\sqrt{(21-x)^2+144}\) och kvadrera', mt(r'\sqrt{(21-x)^2+144}'), mt(r'=33-\sqrt{x^2+144}'),
            mt(r'x^2-42x+585'), mt(r'=1089-66\sqrt{x^2+144}'), mt(r'+x^2+144')),
         li(r'Samla roten i ett led och dela med 6', mt(r'66\sqrt{x^2+144}=648+42x'), mt(r'11\sqrt{x^2+144}=108+7x')),
         li('Kvadrera en gång till', mt(r'121(x^2+144)'), mt(r'=11\,664+1512x+49x^2'), mt(r'72x^2-1512x+5760=0'),
            mt(r'x^2-21x+80=0')),
         li(r'Pq-formeln med \(p=-21\) och \(q=80\)', mt(r'x=10{,}5\pm\sqrt{110{,}25-80}'), mt(r'x=10{,}5\pm5{,}5')),
         li(r'Pröva \(x=5\) och \(x=16\)', p(r'\(x=5\) ger'), mt(r'\sqrt{169}+\sqrt{400}=13+20=33'),
            p(r'\(x=16\) ger'), mt(r'\sqrt{400}+\sqrt{169}=20+13=33'),
            p('Båda stämmer. Masten står 5 m från den ena förankringen och 16 m från den andra.'))]
    b = [li(r'Vajrarnas längd \(S(x)\) är 33 m bara när \(x=5\) och \(x=16\)',
            p(r'Mellan dessa punkter ändras \(S(x)\) utan hopp, så den är antingen hela tiden större eller hela tiden mindre än 33.')),
         li(r'Pröva ett värde i varje intervall', mt(r'S(0)=12+\sqrt{585}\approx36{,}2\gt33'),
            mt(r'S(10{,}5)=2\sqrt{254{,}25}\approx31{,}9\lt33'), mt(r'S(21)=S(0)\approx36{,}2\gt33')),
         li(r'Längden är högst 33 m mellan \(x=5\) och \(x=16\)',
            p(r'Ändpunkterna räknas med, eftersom längden där är exakt 33 m.'))]
    return delf(g, (a, r'\(x=5\) eller \(x=16\).'), (b, r'\(5\le x\le16\).'))


def u_2_697(g):
    return en(
        [li(r'Villkor: \(x-5\ge0\)', mt(r'x\ge5')),
         li('Kvadrera båda leden', mt(r'x+7=(x-5)^2'), mt(r'x+7=x^2-10x+25'), mt(r'x^2-11x+18=0')),
         *pq('-11', '18', r'5{,}5', r'x=5{,}5\pm\sqrt{30{,}25-18}', r'x=5{,}5\pm\sqrt{12{,}25}', r'x=5{,}5\pm3{,}5'),
         li(r'Pröva \(x=9\) och \(x=2\)', mt(r'x=9\colon\ \sqrt{16}=4=9-5'), mt(r'x=2\colon\ \sqrt{9}=3\ne-3'),
            p(r'\(x=2\) bryter mot \(x\ge5\) och är en falsk rot.'))],
        r'\(x=9\).',
        ledtrad=r'Högerledet \(x-5\) får inte vara negativt. Kvadrera, använd pq-formeln och pröva rötterna.')


def u_2_721(g):
    return en(
        [li(r'Pröva \(x=3\) i \(\sqrt{x+6}=x\)', mt(r'\sqrt{3+6}=\sqrt{9}=3'), p('Båda leden är 3.')),
         li(r'Pröva \(x=-2\)', mt(r'\sqrt{-2+6}=\sqrt{4}=2'),
            p(r'Högerledet är \(-2\). En kvadratrot är aldrig negativ, så \(x=-2\) är en falsk rot från kvadreringen.'))],
        'Bara x = 3 är en lösning.',
        ledtrad=r'Sätt in \(x=3\) och \(x=-2\) i \(\sqrt{x+6}=x\). Får du samma värde i båda leden?')


def u_2_722(g):
    return en(
        [li('Kvadrera båda leden', mt(r'2x+3=x^2'), mt(r'x^2-2x-3=0')),
         li(r'Faktorisera: två tal med summan \(-2\) och produkten \(-3\)', mt(r'(x-3)(x+1)=0'),
            p(r'Nollproduktmetoden ger \(x=3\) eller \(x=-1\).')),
         li(r'Pröva \(x=3\) och \(x=-1\)', mt(r'x=3\colon\ \sqrt{9}=3'), mt(r'x=-1\colon\ \sqrt{1}=1\ne-1'),
            p(r'\(x=-1\) är en falsk rot.'))],
        r'\(x=3\)',
        ledtrad=r'Kvadrera båda leden. Pröva sedan båda rötterna i \(\sqrt{2x+3}=x\).')


def u_2_767(g):
    a = [li(r'Sätt in \(x=1{,}5\) i båda leden', mt(r'\sqrt{1{,}5a+1{,}5}=2\cdot1{,}5=3')),
         li('Kvadrera båda leden', mt(r'1{,}5a+1{,}5=9'), mt(r'1{,}5a=7{,}5'), mt(r'a=5'))]
    b = [li(r'Kvadrera \(\sqrt{5x+1{,}5}=2x\)', mt(r'5x+1{,}5=4x^2'), mt(r'x^2-1{,}25x-0{,}375=0')),
         li(r'Pq-formeln med \(p=-1{,}25\) och \(q=-0{,}375\)', mt(r'x=0{,}625\pm\sqrt{0{,}390625+0{,}375}'),
            mt(r'x=0{,}625\pm0{,}875'), p(r'Rötterna är \(x=1{,}5\) och \(x=-0{,}25\).')),
         li(r'Pröva \(x=-0{,}25\)',
            p(r'Högerledet blir \(2\cdot(-0{,}25)=-0{,}5\). En kvadratrot är aldrig negativ, så \(x=-0{,}25\) är en falsk rot.'))]
    return delf(g, (a, r'\(a=5\).', r'Sätt in \(x=1{,}5\) i båda leden och lös ut \(a\).'),
                (b, r'Nej, ekvationen har bara roten \(x=1{,}5\).',
                 'Kvadrera båda leden, lös andragradsekvationen och pröva varje rot i den ursprungliga ekvationen.'))


def u_6_13(g):
    return en(
        [li(r'Högerledet \(x\) är en kvadratrot, så \(x\ge0\)', p('Kvadreringen kan ge falska rötter.')),
         li('Kvadrera båda leden', mt(r'x+6=x^2'), mt(r'x^2-x-6=0')),
         *pq('-1', '-6', r'0{,}5', r'x=0{,}5\pm\sqrt{0{,}25+6}', r'x=0{,}5\pm\sqrt{6{,}25}', r'x=0{,}5\pm2{,}5'),
         li(r'Pröva \(x=3\) och \(x=-2\)', mt(r'x=3\colon\ \sqrt{9}=3'), mt(r'x=-2\colon\ \sqrt{4}=2\ne-2'),
            p(r'\(x=-2\) bryter mot \(x\ge0\).'))],
        r'\(x=3\).', ledtrad=r'En kvadratrot kan inte vara negativ, så \(x\ge0\). Kvadrera och pröva rötterna.')


def u_2_1119(g):
    return en(
        [li(r'Subtrahera 3 så att roten står ensam', mt(r'\sqrt{x}=4')),
         li('Kvadrera båda leden', mt(r'x=16')),
         li(r'Pröva: \(\sqrt{16}+3=4+3=7\)', p('Lösningen stämmer.'))],
        r'\(x=16\)', ledtrad=r'Få \(\sqrt{x}\) ensam i vänsterledet innan du kvadrerar.')


def u_2_1120(g):
    return en(
        [li(r'Dela med 2 så att roten står ensam', mt(r'\sqrt{x-1}=3')),
         li('Kvadrera båda leden', mt(r'x-1=9'), mt(r'x=10')),
         li(r'Pröva: \(2\sqrt{10-1}=2\cdot3=6\)', p('Lösningen stämmer.'))],
        r'\(x=10\)', ledtrad=r'Dela båda leden med 2, så att \(\sqrt{x-1}\) står ensam.')


def u_2_1121(g):
    return en(
        [li('Kvadrera båda leden', mt(r'x^2+9=25'), mt(r'x^2=16')),
         li(r'Kvadratrotsmetoden: \(x=\pm4\)', p(r'Båda ger \(x^2=16\).')),
         li(r'Pröva: \(\sqrt{(\pm4)^2+9}=\sqrt{25}=5\)', p('Båda rötterna stämmer, eftersom vänsterledet inte beror på tecknet.'))],
        r'\(x=\pm4\)', ledtrad=r'Kvadrera båda leden och lös \(x^2=16\). Pröva båda rötterna.')


def u_2_1122(g):
    return en(
        [li('Kvadrera båda leden så att båda rötterna försvinner', mt(r'5x+1=2x+7')),
         li(r'Lös den linjära ekvationen', mt(r'3x=6'), mt(r'x=2')),
         li(r'Pröva: båda leden blir \(\sqrt{11}\)', mt(r'\sqrt{5\cdot2+1}=\sqrt{11}'), mt(r'\sqrt{2\cdot2+7}=\sqrt{11}'))],
        r'\(x=2\)', ledtrad=r'Kvadrera båda leden, så att du får \(5x+1=2x+7\).')


def u_2_1123(g):
    return en(
        [li(r'Kvadrera båda leden', mt(r'\left(\sqrt{x+3}\right)^2=(x-3)^2')),
         li(r'Andra kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', mt(r'(x-3)^2=x^2-6x+9'), mt(r'x+3=x^2-6x+9'))],
        r'\(x+3=x^2-6x+9\)', ledtrad=r'Vänsterledet blir \(x+3\). Högerledet \((x-3)^2\) utvecklas med kvadreringsregeln.')


def u_2_1124(g):
    return en(
        [li(r'Kvadrera båda leden: \((x-5)^2=x^2-10x+25\)', mt(r'x+1=x^2-10x+25'), mt(r'x^2-11x+24=0')),
         li(r'Faktorisera: två tal med summan \(-11\) och produkten \(24\)', mt(r'(x-3)(x-8)=0'),
            p(r'Nollproduktmetoden ger \(x=3\) eller \(x=8\).')),
         li(r'Pröva \(x=8\) och \(x=3\)', mt(r'x=8\colon\ \sqrt{9}=3=8-5'), mt(r'x=3\colon\ \sqrt{4}=2\ne-2'),
            p(r'\(x=3\) är en falsk rot.'))],
        r'\(x=8\)', ledtrad=r'Kvadrera och lös andragradsekvationen. Pröva båda rötterna i \(\sqrt{x+1}=x-5\).')


def u_2_1125(g):
    return en(
        [li(r'\(x\) är lika med en kvadratrot, så \(x\ge0\)', p('Kvadrera båda leden.'), mt(r'x^2=3x+10'),
            mt(r'x^2-3x-10=0')),
         li(r'Pq-formeln med \(p=-3\) och \(q=-10\)', mt(r'x=1{,}5\pm\sqrt{2{,}25+10}'), mt(r'x=1{,}5\pm3{,}5')),
         li(r'Pröva \(x=5\) och \(x=-2\)', mt(r'x=5\colon\ 5=\sqrt{25}'),
            p(r'\(x=-2\) bryter mot \(x\ge0\) och är en falsk rot.'))],
        r'\(x=5\)')


def u_2_1126(g):
    return en(
        [li(r'Kvadrera båda leden: \((x+2)^2=x^2+4x+4\)', mt(r'2x+7=x^2+4x+4'), mt(r'x^2+2x-3=0')),
         li(r'Pq-formeln med \(p=2\) och \(q=-3\)', mt(r'x=-1\pm\sqrt{1+3}'), mt(r'x=-1\pm2')),
         li(r'Pröva \(x=1\) och \(x=-3\)', mt(r'x=1\colon\ \sqrt{9}=3=1+2'), mt(r'x=-3\colon\ \sqrt{1}=1\ne-1'),
            p(r'\(x=-3\) är en falsk rot.'))],
        r'\(x=1\)', ledtrad=r'Kvadrera båda leden. Högerledet \((x+2)^2\) utvecklas med kvadreringsregeln. Pröva rötterna.')


def u_2_1127(g):
    return en(
        [li(r'Dela med \(2\pi\) så att roten står ensam', mt(r'\sqrt{\frac{L}{9{,}82}}=\frac{2{,}0}{2\pi}')),
         li('Kvadrera båda leden', mt(r'\frac{L}{9{,}82}=\left(\frac{1}{\pi}\right)^2')),
         li(r'Multiplicera med \(9{,}82\)', mt(r'L=\frac{9{,}82}{\pi^2}\approx0{,}995'),
            p(r'Kontroll: \(2\pi\sqrt{\frac{0{,}995}{9{,}82}}\approx2{,}0\).'))],
        'Pendeln är cirka 0,99 m lång.', ledtrad=r'Dela båda leden med \(2\pi\) och kvadrera sedan.')


def u_2_1128(g):
    return en(
        [li(r'Sätt in \(t=3{,}0\) och kvadrera båda leden', mt(r'\frac{2h}{9{,}82}=3{,}0^2=9')),
         li(r'Lös ut \(h\)', mt(r'2h=9\cdot9{,}82'), mt(r'h=\frac{88{,}38}{2}\approx44{,}2'),
            p(r'Kontroll: \(\sqrt{\frac{2\cdot44{,}19}{9{,}82}}=\sqrt{9}=3\).'))],
        'Föremålet släpptes från cirka 44,2 m.', ledtrad=r'Kvadrera båda leden och lös ut \(h\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
