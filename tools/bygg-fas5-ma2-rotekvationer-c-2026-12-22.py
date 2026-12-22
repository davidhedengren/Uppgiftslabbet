r"""Kvalitetslyft fas 5, Ma2c: rotekvationer, tredje delen 2.1207–2.1216 och 2.1838–2.1849 (22 uppgifter, 2026-12-22).

De enkla rotekvationerna hade två steg utan prövning (2.1207–2.1213), ⇒ i raderna och gathered-block (2.1215).
2.1838–2.1849 hade samma mallrubrik ”Kvadrera båda leden: \(\sqrt{A}=B\ \Rightarrow\ A=B^2\)” i nästan varje
facit och prövningen inbakad i rubriken för att lösa ut \(x\). Nu har varje facit egna steg för att isolera roten,
kvadrera, lösa och pröva. Rubrikerna är skrivna för uppgiften, och prövningen visas med siffror. 2.1215 löses med
variabelbytet \(t=\sqrt{x}\), så att ingen falsk rot uppstår. ”Ungefär” i 2.1216 blir ”cirka”. Svaren är
omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-rotekvationer-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'rotekvationer'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1207(g):
    return en(
        [li(r'Kvadrera båda leden: \(\left(\sqrt{x}\right)^2=x\)', mt(r'x=9^2'), mt(r'x=81')),
         li(r'Pröva: \(\sqrt{81}=9\)', p('Lösningen stämmer.'))],
        r'\(x=81\)', ledtrad=r'Vilket tal har kvadratroten 9? Kvadrera båda leden.')


def u_2_1208(g):
    return en(
        [li(r'Kvadrera båda leden: \(x-3=5^2\)', mt(r'x-3=25')),
         li(r'Addera 3 till båda leden', mt(r'x=28')),
         li(r'Pröva: \(\sqrt{28-3}=\sqrt{25}=5\)', p('Lösningen stämmer.'))],
        r'\(x=28\)', ledtrad=r'Kvadrera båda leden, så att du får \(x-3=25\).')


def u_2_1209(g):
    return en(
        [li(r'Kvadrera båda leden: \(5x=10^2\)', mt(r'5x=100')),
         li('Dela båda leden med 5', mt(r'x=20')),
         li(r'Pröva: \(\sqrt{5\cdot20}=\sqrt{100}=10\)', p('Lösningen stämmer.'))],
        r'\(x=20\)', ledtrad=r'Kvadrera båda leden och dela sedan med 5. Pröva i \(\sqrt{5x}=10\).')


def u_2_1210(g):
    return en(
        [li(r'Vilket tal har kvadratroten 3? \(x+1=9\)', mt(r'x=8')),
         li(r'Pröva \(x=8\) i ekvationen', mt(r'\sqrt{8+1}=\sqrt{9}=3'), p('Båda leden är 3.'))],
        r'\(x=8\)', ledtrad=r'Sätt in alternativen i \(\sqrt{x+1}\). Vilket ger 3?')


def u_2_1211(g):
    return en(
        [li(r'Vänsterledet med \(x=7\)', mt(r'\sqrt{7+2}=\sqrt{9}=3')),
         li(r'Högerledet med \(x=7\)', mt(r'7-4=3'), p(r'Båda leden är 3, så \(x=7\) är en lösning.'))],
        'Ja', ledtrad=r'Beräkna \(\sqrt{x+2}\) och \(x-4\) var för sig med \(x=7\). Blir de lika?')


def u_2_1212(g):
    return en(
        [li(r'Kvadrera båda leden: \(3x-2=7^2\)', mt(r'3x-2=49')),
         li('Lös förstagradsekvationen', mt(r'3x=51'), mt(r'x=17')),
         li(r'Pröva: \(\sqrt{3\cdot17-2}=\sqrt{49}=7\)', p('Lösningen stämmer.'))],
        r'\(x=17\)', ledtrad=r'Kvadrera båda leden, så att du får \(3x-2=49\).')


def u_2_1213(g):
    return en(
        [li(r'Subtrahera 2 så att roten står ensam', mt(r'\sqrt{x+5}=4')),
         li('Kvadrera båda leden', mt(r'x+5=16'), mt(r'x=11')),
         li(r'Pröva: \(\sqrt{11+5}+2=4+2=6\)', p('Lösningen stämmer.'))],
        r'\(x=11\)', ledtrad=r'Få \(\sqrt{x+5}\) ensam i vänsterledet innan du kvadrerar.')


def u_2_1214(g):
    return en(
        [li(r'Kvadrera båda leden: \(x^2-16=9\)', mt(r'x^2=25')),
         li(r'Kvadratrotsmetoden: \(x=\pm5\)', p(r'Både 5 och \(-5\) har kvadraten 25.')),
         li(r'Pröva: \(\sqrt{(\pm5)^2-16}=\sqrt{9}=3\)', p('Båda rötterna stämmer.'))],
        r'\(x=\pm5\)', ledtrad=r'Kvadrera båda leden och lös \(x^2=25\). Pröva båda rötterna.')


def u_2_1215(g):
    return en(
        [li(r'Byt variabel: \(t=\sqrt{x}\) med \(t\ge0\)', p(r'Då är \(x=t^2\).'), mt(r't=t^2-20'),
            mt(r't^2-t-20=0')),
         li(r'Faktorisera: två tal med summan \(-1\) och produkten \(-20\)', mt(r'(t-5)(t+4)=0'),
            p(r'\(t=-4\) är omöjligt eftersom \(t=\sqrt{x}\ge0\). Därför är \(t=5\).')),
         li(r'Tillbaka till \(x\): \(x=t^2=25\)', mt(r'\sqrt{25}=5=25-20'), p('Lösningen stämmer.'))],
        r'\(x=25\)', ledtrad=r'Sätt \(t=\sqrt{x}\). Då är \(x=t^2\), och du får en andragradsekvation i \(t\).')


def u_2_1216(g):
    return en(
        [li(r'Sätt in \(v=14\) och kvadrera båda leden', mt(r'14^2=2\cdot9{,}82\cdot h'), mt(r'196=19{,}64h')),
         li(r'Dela med \(19{,}64\)', mt(r'h=\frac{196}{19{,}64}\approx10{,}0'),
            p(r'Kontroll: \(\sqrt{19{,}64\cdot9{,}98}\approx14\).'))],
        'Det har fallit från cirka 10,0 m.', ledtrad=r'Sätt in \(v=14\), kvadrera båda leden och lös ut \(h\).')


def u_2_1838(g):
    return en(
        [li(r'Kvadrera båda leden: \(\left(\sqrt{x+2}\right)^2=6^2\)', mt(r'x+2=36')),
         li(r'Subtrahera 2', mt(r'x=34')),
         li(r'Pröva: \(\sqrt{34+2}=\sqrt{36}=6\)', p('Lösningen stämmer.'))],
        r'\(x=34\)')


def u_2_1839(g):
    return en(
        [li(r'Kvadrera båda leden: \(9^2=81\)', mt(r'3x=81')),
         li('Dela med 3', mt(r'x=27')),
         li(r'Pröva: \(\sqrt{3\cdot27}=\sqrt{81}=9\)', p('Lösningen stämmer.'))],
        r'\(x=27\)')


def u_2_1840(g):
    return en(
        [li(r'Roten är ensam: \(x-6=5^2\)', mt(r'x-6=25')),
         li('Addera 6', mt(r'x=31')),
         li(r'Pröva: \(\sqrt{31-6}=\sqrt{25}=5\)', p('Lösningen stämmer.'))],
        r'\(x=31\)')


def u_2_1841(g):
    return en(
        [li(r'Kalla talet \(x\): \(\sqrt{x}=1{,}5\)', p('Kvadrera båda leden.'), mt(r'x=1{,}5^2')),
         li(r'Beräkna \(1{,}5\cdot1{,}5\)', mt(r'x=2{,}25'), p(r'Kontroll: \(\sqrt{2{,}25}=1{,}5\).'))],
        'Talet är 2,25.', ledtrad=r'Kalla talet \(x\) och skriv \(\sqrt{x}=1{,}5\). Hur blir du av med kvadratroten?')


def u_2_1842(g):
    return en(
        [li(r'Kvadrera båda leden: \(4x-3=81\)', p(r'\(9^2=81\).')),
         li('Lös förstagradsekvationen', mt(r'4x=84'), mt(r'x=21')),
         li(r'Pröva: \(\sqrt{4\cdot21-3}=\sqrt{81}=9\)', p('Lösningen stämmer.'))],
        r'\(x=21\)')


def u_2_1843(g):
    return en(
        [li(r'Kvadrering tar bort rottecknet: \(\left(\sqrt{x-1}\right)^2=x-1\)', mt(r'x-1=16')),
         li(r'Sedan löses ut \(x\)', mt(r'x=17'), p(r'Kontroll: \(\sqrt{16}=4\).'))],
        'Det första steget är att kvadrera båda leden.')


def u_2_1844(g):
    return en(
        [li(r'Kvadrera båda leden: \(1-x=9\)', p(r'\(3^2=9\).')),
         li(r'Lös ut \(x\): subtrahera 1 och byt tecken', mt(r'-x=8'), mt(r'x=-8')),
         li(r'Pröva: \(\sqrt{1-(-8)}=\sqrt{9}=3\)', p('Lösningen stämmer, fast den är negativ.'))],
        r'\(x=-8\)')


def u_2_1845(g):
    return en(
        [li(r'Sätt in \(t=3\) i \(t=\sqrt{\frac{h}{5}}\)', mt(r'\sqrt{\frac{h}{5}}=3')),
         li(r'Kvadrera båda leden', mt(r'\frac{h}{5}=9')),
         li('Multiplicera med 5', mt(r'h=45'), p(r'Kontroll: \(\sqrt{\frac{45}{5}}=\sqrt{9}=3\).'))],
        'Stenen släpptes från 45 m höjd.')


def u_2_1846(g):
    return en(
        [li(r'Pröva \(x=5\): \(\sqrt{2\cdot5+6}\) och \(5-1\)', mt(r'\sqrt{16}=4'), mt(r'5-1=4'),
            p(r'Båda leden är 4, så \(x=5\) är en lösning.')),
         li(r'Pröva \(x=-1\): \(\sqrt{2\cdot(-1)+6}\) och \(-1-1\)', mt(r'\sqrt{4}=2'), mt(r'-1-1=-2'),
            p(r'Leden är olika, så \(x=-1\) är ingen lösning.'))],
        r'Lösningen är \(x=5\).')


def u_2_1847(g):
    return en(
        [li(r'Lika stora rötter: \(\sqrt{2x-7}=\sqrt{x+5}\)', p('Kvadrera båda leden, så att rottecknen försvinner.'),
            mt(r'2x-7=x+5')),
         li(r'Lös ut \(x\)', mt(r'x=12')),
         li(r'Pröva: båda blir \(\sqrt{17}\)', mt(r'\sqrt{2\cdot12-7}=\sqrt{17}'), mt(r'\sqrt{12+5}=\sqrt{17}'))],
        r'\(x=12\)')


def u_2_1848(g):
    return en(
        [li(r'Dela med 2 så att \(\sqrt{x}\) står ensam', mt(r'\sqrt{x}=7')),
         li(r'Kvadrera båda leden: \(x=7^2\)', mt(r'x=49'), p(r'Kontroll: \(2\sqrt{49}=2\cdot7=14\).'))],
        r'\(x=49\)')


def u_2_1849(g):
    return en(
        [li(r'En kvadratrot är aldrig negativ: \(\sqrt{x+2}\ge0\)', p(r'Vänsterledet kan inte bli \(-3\).')),
         li(r'Kvadrering ger en falsk rot: \(x+2=9\)', mt(r'x=7'), mt(r'\sqrt{7+2}=3\ne-3'),
            p('Ekvationen saknar lösning.'))],
        'Ekvationen har ingen lösning.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
