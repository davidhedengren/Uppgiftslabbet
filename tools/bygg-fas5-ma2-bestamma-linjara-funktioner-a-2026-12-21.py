r"""Kvalitetslyft fas 5, Ma2c: bestamma_linjara_funktioner, första delen 1.11–1.707 (25 uppgifter, 2026-12-21).

De flesta facit saknade rubriker och hade ⇒-kedjor, divisioner med snedstreck (”k=(3-(-5))/(4-0)=8/4=2”) och
hakparenteser med punkt efter. 1.702–1.707 hade facit i löpande text. Fyra uppgifter hade samma ledtråd (”Skriv
linjen som y=kx+m. Använd de givna villkoren …”) och får egna. 1.11 löses med pq-formeln (Ma2-undantaget i
FACITMALL) i stället för en gissad faktorisering, och figuren med de två linjerna står kvar sist i facit. Delkorten
i 1.138 får ledtrådar. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-bestamma-linjara-funktioner-a-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'bestamma_linjara_funktioner'
K = r'Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
FORM = r'Räta linjens ekvation: \(y=kx+m\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def delar(g, *d, ledtrad=None, **ovr):
    ut = sla_ihop(delf(g, *d), ovr)
    if ledtrad is not None:
        ut['ledtrad'] = p(ledtrad)
    return ut


# ---------------------------------------------------------------- linjer genom punkter

def u_1_11(g):
    fig = re.findall(r'<span class="fig smal"><svg.*?</svg></span>', g['s'], re.S)
    assert len(fig) == 1
    return en(
        [li(r'Kalla skärningspunkterna med axlarna \(A=(a,\ 0)\) och \(B=(0,\ b)\)',
            p(r'Båda ligger på de positiva axlarna, så \(a\gt0\) och \(b\gt0\).')),
         li(r'Triangelns area: \(\dfrac{\text{bas}\cdot\text{höjd}}{2}\)', mt(r'\dfrac{ab}{2}=45'), mt(r'ab=90'),
            mt(r'b=\dfrac{90}{a}')),
         li(r'Linjen genom \(A\) och \(B\) har \(k=-\dfrac ba\) och \(m=b\)', mt(r'y=-\dfrac bax+b')),
         li(r'Punkten \(P(2,\ 10)\) ligger på linjen', mt(r'10=-\dfrac{2b}{a}+b'),
            p(r'Sätt in \(b=\dfrac{90}{a}\):'), mt(r'10=-\dfrac{180}{a^2}+\dfrac{90}{a}')),
         li(r'Multiplicera med \(a^2\), dela med 10 och skriv på normalform', mt(r'10a^2=-180+90a'),
            mt(r'a^2-9a+18=0')),
         li(r'pq-formeln: \(a=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)',
            p(r'Här är \(p=-9\) och \(q=18\).'), mt(r'a=4{,}5\pm\sqrt{20{,}25-18}'), mt(r'a=4{,}5\pm1{,}5'),
            p(r'\(a=3\) eller \(a=6\).')),
         li(r'Två linjer uppfyller villkoren',
            p(r'\(a=3\) ger \(b=30\) och \(k=-10\). \(a=6\) ger \(b=15\) och \(k=-2{,}5\).'),
            p(r'Kontroll med \(P\): \(-10\cdot2+30=10\) och \(-2{,}5\cdot2+15=10\).'), fig[0])],
        r'Linjerna är \(y=-10x+30\) och \(y=-2{,}5x+15\).',
        r'Kalla skärningspunkterna \((a,\ 0)\) och \((0,\ b)\). Arean ger ett samband mellan \(a\) och \(b\). '
        r'Använd sedan att linjen går genom \(P\).')


def u_1_14(g):
    return en(
        [li(K, mt(r'k=\dfrac{15-7}{6-2}=\dfrac84=2')),
         li(r'Sätt in punkten \((2,\ 7)\) i \(y=2x+m\)', mt(r'7=2\cdot2+m'), mt(r'm=3'))],
        r'\(y=2x+3\)',
        r'Beräkna först riktningskoefficienten med de två punkterna. Sätt sedan in en av punkterna i \(y=kx+m\).')


def u_1_19(g):
    return en(
        [li(K, mt(r'k=\dfrac{3-(-5)}{4-0}=\dfrac84=2')),
         li(r'\(m\) är \(y\)-värdet när \(x=0\)', p(r'Punkten \((0,\ -5)\) ligger på \(y\)-axeln, så \(m=-5\).'))],
        r'\(y=2x-5\)', r'En av punkterna ligger på \(y\)-axeln. Vad säger den om \(m\)?')


def u_1_72(g):
    return en(
        [li(r'Skärningen med \(x\)-axeln är en punkt med \(y=0\)', p(r'Linjen går genom \((4,\ 0)\) och '
                                                                 r'\((10,\ -9)\).')),
         li(K, mt(r'k=\dfrac{-9-0}{10-4}=\dfrac{-9}{6}=-1{,}5')),
         li(r'Sätt in punkten \((4,\ 0)\) i \(y=-1{,}5x+m\)', mt(r'0=-1{,}5\cdot4+m'), mt(r'm=6'))],
        r'Linjen har ekvationen \(y=-1{,}5x+6\).',
        r'Vilken punkt på \(x\)-axeln går linjen genom? Då har du två punkter.')


def u_1_87(g):
    return en(
        [li('Skärningarna med axlarna är två punkter på linjen', p(r'\((0,\ 4)\) och \((-2,\ 0)\).')),
         li(K, mt(r'k=\dfrac{4-0}{0-(-2)}=\dfrac42=2')),
         li(r'\(m\) är där linjen skär \(y\)-axeln', mt(r'm=4'))],
        r'\(y=2x+4\)', r'Skriv skärningarna med axlarna som två punkter.')


def u_1_114(g):
    return en(
        [li(r'Avståndet från origo till \(P\): \(OP=\sqrt{x^2+y^2}\)', mt(r'OP=\sqrt{3^2+4^2}=\sqrt{25}=5')),
         li(r'\(A\) ligger på den positiva \(y\)-axeln, 5 från origo', p(r'\(A=(0,\ 5)\), så \(m=5\).')),
         li(K, mt(r'k=\dfrac{4-5}{3-0}=-\dfrac13'))],
        r'Linjen är \(y=-\dfrac13x+5\).',
        r'Beräkna först avståndet \(OP\). Eftersom \(A\) ligger på positiva \(y\)-axeln bestämmer det direkt '
        r'koordinaterna för \(A\).')


def u_1_124(g):
    return en(
        [li(K, mt(r'k=\dfrac{-5-5}{2-(-3)}=\dfrac{-10}{5}=-2')),
         li(r'Sätt in punkten \((-3,\ 5)\) i \(y=-2x+m\)', mt(r'5=-2\cdot(-3)+m'), mt(r'5=6+m'), mt(r'm=-1'))],
        r'Linjen är \(y=-2x-1\).')


def u_1_144(g):
    return en(
        [li(K, mt(r'k=\dfrac{12-4}{3-(-1)}=\dfrac84=2')),
         li(r'Sätt in punkten \((-1,\ 4)\) i \(y=2x+m\)', mt(r'4=2\cdot(-1)+m'), mt(r'm=6'))],
        r'\(y=2x+6\)')


def u_1_261(g):
    return en(
        [li(FORM, p(r'\(k\) är riktningskoefficienten och \(m\) är \(y\)-värdet där linjen skär \(y\)-axeln.'),
            mt(r'k=4'), mt(r'm=3'))],
        r'\(y=4x+3\)')


def u_1_262(g):
    return en(
        [li(K, mt(r'k=\dfrac{10-2}{3-(-1)}=\dfrac84=2')),
         li(r'Sätt in punkten \((-1,\ 2)\) i \(y=2x+m\)', mt(r'2=2\cdot(-1)+m'), mt(r'm=4'))],
        r'\(y=2x+4\)',
        r'Beräkna först \(k\) med de två punkterna. Sätt sedan in en av punkterna för att bestämma \(m\).')


def u_1_263(g):
    return en(
        [li(r'Ändringen i \(y\) delad med ändringen i \(x\)',
            p(r'När \(x\) ökar från 0 till 2 ökar \(y\) från \(-1\) till 5.'), mt(r'k=\dfrac{5-(-1)}{2-0}=3')),
         li(r'\(m\) är \(y\)-värdet när \(x=0\)', mt(r'm=-1')),
         li(r'Kontroll med sista kolumnen', mt(r'3\cdot5-1=14'))],
        r'\(y=3x-1\)')


def u_1_264(g):
    return en(
        [li('Skärningarna med axlarna är två punkter på linjen', p(r'\((0,\ 7)\) och \((3{,}5;\ 0)\).')),
         li(K, mt(r'k=\dfrac{0-7}{3{,}5-0}=-2')),
         li(r'\(m\) är där linjen skär \(y\)-axeln', mt(r'm=7'))],
        r'\(y=-2x+7\)')


# ---------------------------------------------------------------- villkor på funktionen

def u_1_16(g):
    return en(
        [li(r'Sätt in \(f(x)=kx+m\) i sig själv', mt(r'f(f(x))=k(kx+m)+m'), mt(r'=k^2x+km+m')),
         li(r'Jämför med \(4x+3\)', p(r'Termerna med \(x\) och konstanterna ska vara lika:'), mt(r'k^2=4'),
            mt(r'km+m=3')),
         li(r'\(k=2\) och \(f(1)=3\)', mt(r'2+m=3'), mt(r'm=1'),
            p(r'Kontroll: \(km+m=2+1=3\). Det stämmer.')),
         li(r'\(k=-2\) och \(f(1)=3\)', mt(r'-2+m=3'), mt(r'm=5'),
            p(r'Då är \(km+m=-10+5=-5\), inte 3. Det fallet går bort.'))],
        r'\(f(x)=2x+1\)',
        r'Sätt in \(kx+m\) i stället för \(x\) i \(f\). Vilka villkor på \(k\) och \(m\) ger det?')


def u_1_56(g):
    return en(
        [li(r'Villkoren ger två ekvationer', mt(r'kp+m=q'), mt(r'kq+m=p')),
         li(r'Subtrahera den andra ekvationen från den första', p(r'\(m\) tar ut sig:'), mt(r'k(p-q)=q-p'),
            mt(r'k(p-q)=-(p-q)')),
         li(r'Dela med \(p-q\), som inte är 0 eftersom \(p\ne q\)', mt(r'k=-1')),
         li(r'Sätt in \(k=-1\) i den första ekvationen', mt(r'-p+m=q'), mt(r'm=p+q'), mt(r'f(x)=-x+p+q')),
         li(r'Sätt in \(x=\dfrac{p+q}{2}\)', mt(r'f\!\left(\dfrac{p+q}{2}\right)=-\dfrac{p+q}{2}+p+q'),
            mt(r'=\dfrac{p+q}{2}'))],
        r'\(k=-1\) och \(f\!\left(\dfrac{p+q}{2}\right)=\dfrac{p+q}{2}\).',
        r'Sätt in \(x=p\) och \(x=q\) i \(f(x)=kx+m\). Subtrahera sedan ekvationerna.')


def u_1_82(g):
    return en(
        [li(r'Skärningspunkten \(P\): sätt uttrycken lika', mt(r'x+a=-x+6'), mt(r'x=\dfrac{6-a}{2}'),
            p(r'Sätt in i \(y=-x+6\):'), mt(r'y=\dfrac{6+a}{2}')),
         li(r'Rektangelns area är \(x\cdot y\) för punkten \(P\)', mt(r'\dfrac{6-a}{2}\cdot\dfrac{6+a}{2}=8'),
            mt(r'\dfrac{36-a^2}{4}=8')),
         li(r'Lös ut \(a^2\) ur areavillkoret', mt(r'36-a^2=32'), mt(r'a^2=4'), mt(r'a=\pm2')),
         li(r'Kontroll: \(P\) ska ligga i första kvadranten',
            p(r'\(a=2\) ger \(P=(2,\ 4)\) och \(a=-2\) ger \(P=(4,\ 2)\). Båda ligger i första kvadranten.'))],
        r'\(a=-2\) eller \(a=2\).')


def u_1_105(g):
    return en(
        [li('Översätt villkoren till ekvationer', p(r'\(f(2)=8\) och \(g(2)=5\) ger'), mt(r'2a+b=8'),
            mt(r'a+2b=5')),
         li(r'Lös ut \(b\) ur den första ekvationen', mt(r'b=8-2a')),
         li(r'Sätt in i den andra ekvationen', mt(r'a+2(8-2a)=5'), mt(r'16-3a=5'), mt(r'a=\dfrac{11}{3}')),
         li(r'Beräkna \(b\)', mt(r'b=8-\dfrac{22}{3}=\dfrac23'))],
        r'\(f(x)=\dfrac{11}{3}x+\dfrac23\) och \(g(x)=\dfrac23x+\dfrac{11}{3}\).',
        r'Översätt först villkoren till två ekvationer med de okända konstanterna \(a\) och \(b\).')


def u_1_193(g):
    return en(
        [li(r'\(x\) ökar med 3 och \(f(x)\) minskar från 7 till \(-2\)', mt(r'k=\dfrac{-2-7}{3}=-3')),
         li(r'\(f(0)=13\) ger \(m\)', mt(r'm=13'), mt(r'f(x)=-3x+13')),
         li(r'Använd \(f(a)=7\)', mt(r'-3a+13=7'), mt(r'-3a=-6'), mt(r'a=2'))],
        r'\(a=2\)')


# ---------------------------------------------------------------- tillämpningar

def u_1_138(g):
    return delar(
        g,
        ([li('Kostnaderna är lika när uttrycken är lika', mt(r'129+1{,}20x=249+0{,}60x')),
          li(r'Subtrahera \(0{,}60x\) och 129 från båda leden', mt(r'0{,}60x=120')),
          li(r'Dela med 0,60', mt(r'x=\dfrac{120}{0{,}60}=200'))],
         '200 minuter.', r'Sätt \(A(x)=B(x)\) och lös ekvationen.'),
        ([li('Jämför priset per minut', p('A kostar 1,20 kr per minut och B 0,60 kr per minut. Vid 200 minuter '
                                         'kostar de lika mycket, och efter det ökar kostnaden för A snabbare.'))],
         'B är billigast för fler än 200 minuter.', r'Jämför talen framför \(x\) i \(A(x)\) och \(B(x)\).'),
        ledtrad=r'Sätt kostnaderna lika för att hitta skärningspunkten. Jämför sedan talen framför \(x\).')


def u_1_202(g):
    return en(
        [li('Startavgiften betalas även för 0 km', p(r'Den är konstanttermen, 55.')),
         li(r'Priset per kilometer står framför \(x\)', p(r'Varje kilometer kostar 18 kr, vilket ger termen \(18x\).'))],
        r'Prisfunktionen är \(P(x)=55+18x\).')


def u_1_702(g):
    return en(
        [li(K, p(r'Mätningarna ger punkterna \((2,\ 18)\) och \((5,\ 12)\).'),
            mt(r'k=\dfrac{12-18}{5-2}=-2\ \text{cm/h}')),
         li(r'Längden från början är \(m\) i \(L=-2t+m\)', mt(r'18=-2\cdot2+m'), mt(r'm=22')),
         li('Ljuset har brunnit ut när längden är 0', mt(r'-2t+22=0'), mt(r't=11'))],
        'Ljuset var 22 cm från början och har brunnit ut efter 11 timmar.',
        r'Bestäm hur mycket kortare ljuset blir per timme. Vad är \(L(0)\)? När är \(L(t)=0\)?')


def u_1_703(g):
    return en(
        [li(r'Två punkter på linjen \(F=kC+m\)', p(r'\((0,\ 32)\) och \((100,\ 212)\).'),
            mt(r'k=\dfrac{212-32}{100-0}=1{,}8')),
         li(r'\(m\) är \(F\) när \(C=0\)', mt(r'm=32'), mt(r'F=1{,}8C+32')),
         li(r'Sätt in \(C=25\)', mt(r'F=1{,}8\cdot25+32=45+32=77'))],
        '77 °F.', r'Ställ upp \(F=kC+m\) med hjälp av de två punkterna.')


def u_1_704(g):
    return en(
        [li('Längdökningen per gram', p(r'Från 100 g till 250 g blir fjädern 6 cm längre.'),
            mt(r'k=\dfrac{26-20}{250-100}=\dfrac{6}{150}'), mt(r'=0{,}04\ \text{cm/g}')),
         li(r'Gå bakåt 100 g från 20 cm', p(r'100 g gör fjädern \(0{,}04\cdot100=4\) cm längre.'),
            mt(r'L_0=20-4=16\ \text{cm}'))],
        '16 cm.')


def u_1_705(g):
    return en(
        [li('Minskningen per timme', p('Från 10.00 till 13.00 går det 3 timmar, och batteriet minskar med 30 '
                                       'procentenheter.'), mt(r'\dfrac{80-50}{3}=10')),
         li('Tid kvar från 13.00', mt(r'\dfrac{50}{10}=5'), p('13.00 + 5 timmar = 18.00.'))],
        'Klockan 18.00.', 'Hur många procentenheter minskar batteriet per timme?')


def u_1_706(g):
    return en(
        [li('Priset per kilometer är lutningen', p(r'Grafen går genom \((2,\ 95)\) och \((6,\ 175)\).'),
            mt(r'k=\dfrac{175-95}{6-2}=\dfrac{80}{4}=20')),
         li('Startavgiften är priset för 0 km', p('Gå bakåt 2 km från 95 kr:'), mt(r'95-2\cdot20=55'))],
        'Startavgiften är 55 kr och priset 20 kr/km.')


def u_1_707(g):
    return en(
        [li('Värdeminskningen per år', mt(r'\dfrac{240\,000-150\,000}{3}=30\,000\ \text{kr}')),
         li(r'Värdet efter \(t\) år', mt(r'V=240\,000-30\,000t')),
         li('Bilen ska vara värd 60 000 kr', mt(r'240\,000-30\,000t=60\,000'), mt(r'30\,000t=180\,000'),
            mt(r't=6'))],
        'Efter 6 år.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
