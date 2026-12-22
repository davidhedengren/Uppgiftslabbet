r"""Kvalitetslyft fas 5, Ma2c: potensekvationer, tredje delen 2.1251–2.1261 (9 uppgifter, 2026-12-22).

Facit hade rubriker, men också ”Kontroll” som allmän rubrik, aligned-block, ⇒ och \quad och flera räkningar på
samma rad. Nu säger kontrollrubrikerna vad som prövas (”\((-3)^3=-27\)”), och varje rad har en räkning. Figurerna i
2.1252 och 2.1253 står kvar. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-potensekvationer-c-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensekvationer'


def figur(s):
    m = re.findall(r'<span class="fig[^"]*"><svg[\s\S]*?</svg></span>', s)
    assert len(m) == 1, len(m)
    return m[0]


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1251(g):
    return en(
        [li(r'Udda exponent: \(x^3=a\) ger \(x=\sqrt[3]{a}\)', mt(r'x=\sqrt[3]{-27}=-3'),
            p('Med udda exponent finns bara en lösning, och den kan vara negativ.')),
         li(r'Pröva: \((-3)^3=-27\)', mt(r'(-3)\cdot(-3)\cdot(-3)=-27'))],
        r'\(x=-3\)')


def u_2_1252(g):
    return en(
        [li(r'Lösningen är \(x\)-koordinaten där \(y=x^3\) och \(y=8\) skär varandra', figur(g['s']), mt(r'x=2'),
            p('Graferna skär varandra bara en gång, så det finns bara en lösning.')),
         li(r'Pröva: \(2^3=8\)', mt(r'2\cdot2\cdot2=8'))],
        r'\(x=2\)',
        ledtrad=r'Var skär linjen \(y=8\) kurvan? Läs av \(x\)-koordinaten.')


def u_2_1253(g):
    return en(
        [li(r'Jämn exponent: \(x^4=a\) med \(a\gt0\) ger två lösningar', mt(r'x=\sqrt[4]{10}\approx1{,}78'),
            mt(r'x=-\sqrt[4]{10}\approx-1{,}78'),
            p(r'Ett negativt tal upphöjt till 4 blir positivt, så båda fungerar.')),
         li(r'Graferna \(y=x^4\) och \(y=10\) skär varandra två gånger', figur(g['s']))],
        'Två lösningar.')


def u_2_1255(g):
    return en(
        [li(r'Upphöj båda leden till 3: \(\left(x^{1/3}\right)^3=x^{\frac{1}{3}\cdot3}=x\)', mt(r'x=4^3=64')),
         li(r'Pröva: \(64^{1/3}=\sqrt[3]{64}\)', mt(r'\sqrt[3]{64}=4'))],
        r'\(x=64\)')


def u_2_1257(g):
    return en(
        [li('Isolera potensen', mt(r'5x^4=80'), mt(r'x^4=16')),
         li(r'Jämn exponent: \(x^4=16\) ger \(x=\pm\sqrt[4]{16}\)', mt(r'x=\pm2')),
         li(r'Pröva i \(5x^4-80\)', mt(r'5\cdot(\pm2)^4-80=5\cdot16-80=0'))],
        r'\(x=2\ \text{eller}\ x=-2\)')


def u_2_1258(g):
    return en(
        [li(r'Förändringsfaktor \(a\) per år: sex år ger \(a^6\)', mt(r'40\,000\cdot a^6=52\,000'), mt(r'a^6=1{,}3')),
         li(r'Upphöj båda leden till \(\frac{1}{6}\)', mt(r'a=1{,}3^{1/6}\approx1{,}0447')),
         li('Faktorn 1,0447 betyder en ökning med 4,5 %',
            p('Ökningen per år är mindre än 30 % / 6 = 5 %, eftersom varje års ökning räknas på det nya, större '
              'antalet.'))],
        r'\(4{,}5\ \%\) per år',
        ledtrad=r'Skriv en ekvation med förändringsfaktorn \(a\). Hur många gånger multipliceras den?')


def u_2_1259(g):
    return en(
        [li(r'Jämn exponent: \(u^4=16\) ger \(u=\pm2\)', p(r'Här är \(u=3x+1\).'), mt(r'3x+1=2'), mt(r'3x+1=-2')),
         li(r'Lös \(3x+1=2\)', mt(r'3x=1'), mt(r'x=\frac{1}{3}')),
         li(r'Lös \(3x+1=-2\)', mt(r'3x=-3'), mt(r'x=-1')),
         li(r'Pröva båda i \((3x+1)^4\)', mt(r'\left(3\cdot\tfrac13+1\right)^4=2^4=16'),
            mt(r'\left(3\cdot(-1)+1\right)^4=(-2)^4=16'))],
        r'\(x=\tfrac13\ \text{eller}\ x=-1\)',
        ledtrad=r'Låt \(3x+1\) vara ett enda tal. Vilka två tal upphöjda till 4 ger 16?')


def u_2_1260(g):
    return en(
        [li(r'Cylinderns volym: \(V=\pi r^2h\) med \(h=2r\)', mt(r'V=\pi r^2\cdot2r=2\pi r^3')),
         li(r'1 liter = 1 000 cm³', mt(r'2\pi r^3=1\,000'), mt(r'r^3=\frac{1\,000}{2\pi}\approx159{,}2')),
         li(r'Udda exponent: \(r=\sqrt[3]{159{,}2}\)', mt(r'r\approx5{,}42')),
         li(r'Diametern är dubbla radien: \(d=2r\)', mt(r'd\approx10{,}8'))],
        r'\(d\approx10{,}8\) cm',
        ledtrad=r'Skriv volymen med bara \(r\) genom att ersätta \(h\) med \(2r\). Räkna i cm³.')


def u_2_1261(g):
    return en(
        [li(r'\(a\gt0\): två lösningar', p(r'\(x=\sqrt[4]{a}\) och \(x=-\sqrt[4]{a}\) är två olika tal.')),
         li(r'\(a\lt0\): inga lösningar', p(r'\(x^4\) är aldrig negativt, eftersom exponenten är jämn.')),
         li(r'\(a=0\): bara \(x=0\)', mt(r'x^4=0'), mt(r'x=0'),
            p(r'Då sammanfaller \(\sqrt[4]{a}\) och \(-\sqrt[4]{a}\), och det finns bara en lösning.'))],
        r'\(a=0\)',
        ledtrad=r'Pröva ett positivt, ett negativt och ett tredje slags tal för \(a\). Hur många lösningar ger vart och '
                'ett?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
