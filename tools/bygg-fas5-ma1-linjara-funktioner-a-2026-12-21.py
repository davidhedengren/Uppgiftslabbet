r"""Kvalitetslyft fas 5, Ma1: linjara_funktioner, första delen 2.06–2.329 (34 uppgifter, 2026-12-21).

Facit utan rubriker (”Steg 1:”, ”Så läser du av det:”) är nu steglistor enligt agent/FACITMALL.md, med rubriker som
säger vad som händer i just den uppgiften. Delkort som hade samma ledtråd (2.111, 2.112, 2.149, 2.256) har fått egna,
och huvudledtråden i uppgifter där den var en kopia av delkort a) byggs nu av delkortens ledtrådar. Rader med
\qquad och \Rightarrow är delade. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-linjara-funktioner-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, al  # noqa: E402
from fas5_hjalp import enkel, ers, rub, delf, lt_delar, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'linjara_funktioner'
RAD = r'\]</div><div class="facit-matte">\['
KFORMEL = r'\(k=\dfrac{\Delta y}{\Delta x}\)'


def byt_t(g, *par):
    t = g['t']
    for o, n in par:
        assert t.count(o) == 1, (g.get('id'), o)
        t = t.replace(o, n)
    return t


def u_2_06(g):
    return enkel([
        li(r'Riktningskoefficienten 6: \(y\) ökar med 6 när \(x\) ökar med 1'),
        li('Hur många steg om 6 behövs för att nå 24?', mt(r'6\cdot\Delta x=24'), mt(r'\Delta x=4')),
    ], r'\(x\) måste öka med 4.')


def u_2_30(g):
    return enkel([
        li(r'\(x\) ökar med 2 mellan kolumnerna', p(r'\(y\) ökar då med \(9-3=6\), \(15-9=6\) och \(21-15=6\).')),
        li('Lika stor ökning varje gång betyder ett linjärt samband'),
        li('Riktningskoefficienten: ' + KFORMEL, mt(r'k=\frac{6}{2}=3')),
    ], r'Ja, sambandet är linjärt och \(k=3\).')


def u_2_108(g):
    return enkel([
        li(r'Jämför med \(y=kx+m\)', p(r'Riktningskoefficienten är talet framför \(x\), med sitt tecken.'), mt(r'k=-2')),
    ], r'\(k=-2\)')


def u_2_109(g):
    return sla_ihop(
        ers(g, a=[(r'13\to7:\ -6,\qquad 7\to0:\ -7,\qquad 0\to-5:\ -5', r'13\to7:\ -6' + RAD + r'7\to0:\ -7' + RAD + r'0\to-5:\ -5')]),
        lt_delar(g, a=r'\(x\) ökar med 3 mellan kolumnerna. Ändras \(f(x)\) lika mycket varje gång?'))


AB_GAMMAL = r'<p>\[A=129+0{,}40i+3{,}90u\qquad B=279+0{,}40i+0{,}55u,\]</p>'
AB_NY = r'<p>\[A=129+0{,}40i+3{,}90u\]</p><p>\[B=279+0{,}40i+0{,}55u\]</p>'


def u_2_111(g):
    d = _u_2_111(g)
    d['t'] = byt_t(g, (AB_GAMMAL, AB_NY))
    for dd, gd in zip(d['delar'], g['spelDelar']):
        dd['t'] = byt_t(gd, (AB_GAMMAL, AB_NY))
    return d


def _u_2_111(g):
    return delf(g, (
        [li(r'Sätt in \(i=180\) och \(u=90\) i A', mt(r'A=129+0{,}40\cdot180+3{,}90\cdot90'), mt(r'A=552')),
         li('Sätt in samma minuter i B', mt(r'B=279+0{,}40\cdot180+0{,}55\cdot90'), mt(r'B=400{,}5'))],
        'Abonnemang B är billigast (400,50 kr mot 552 kr).',
        'Räkna ut kostnaden för båda abonnemangen med samma antal minuter och jämför.'
    ), (
        [li('Samma kostnad: sätt uttrycken lika', al(r'129+0{,}40i+3{,}90u', r'=279+0{,}40i+0{,}55u')),
         li(r'Termen \(0{,}40i\) finns i båda leden och tar ut varandra', mt(r'129+3{,}90u=279+0{,}55u')),
         li(r'Samla \(u\) i vänstra ledet', mt(r'3{,}35u=150'), mt(r'u=\frac{150}{3{,}35}\approx44{,}8'))],
        r'\(u\approx44{,}8\) minuter. Värdet på \(i\) spelar ingen roll, eftersom båda abonnemangen kostar lika mycket, '
        r'0,40 kr, för varje \(i\)-minut.',
        r'Sätt kostnaderna lika. Vad händer med termen \(0{,}40i\)?'
    ))


def u_2_112(g):
    return delf(g, (
        [li(r'Startvärdet är värdet när \(x=0\)', mt(r'm=12')),
         li(r'Funktionen minskar med 2,5 per steg, så \(k\) är negativt', mt(r'k=-2{,}5')),
         li(r'Sätt in i \(f(x)=kx+m\)', mt(r'f(x)=-2{,}5x+12'))],
        r'\(f(x)=12-2{,}5x\)',
        r'Startvärdet är \(m\). Ökar eller minskar funktionen när \(x\) ökar?'
    ), (
        [li(r'Sätt in \(x=4\) i \(f(x)=12-2{,}5x\)', mt(r'f(4)=12-2{,}5\cdot4'), mt(r'f(4)=12-10=2'))],
        r'\(f(4)=2\)',
        r'Byt ut \(x\) mot 4 och räkna multiplikationen först.'
    ))


def u_2_146(g):
    return enkel([
        li(r'Linjära funktioner kan skrivas \(y=kx+m\)',
           p(r'\(y=4\cdot2^x\) har \(x\) i exponenten och \(y=4x^2+2\) har \(x^2\). De är inte linjära.')),
        li(r'Proportionella funktioner går genom origo, alltså \(m=0\)',
           p(r'\(y=4x\) har \(m=0\) och är proportionell. \(y=4x+2\) har \(m=2\) och går inte genom origo.')),
    ], r'\(y=4x+2\)')


def u_2_147(g):
    return enkel([
        li(r'Första villkoret: \(K(2p)=1{,}5K(p)\)', mt(r'2kp+m=1{,}5(kp+m)'), mt(r'2kp+m=1{,}5kp+1{,}5m'),
           mt(r'0{,}5kp=0{,}5m'), mt(r'kp=m')),
        li(r'Det andra villkoret ger på samma sätt', mt(r'kq=m')),
        li(r'Då är \(kp=kq\)', mt(r'k(p-q)=0'), p(r'Eftersom \(p\ne q\) måste \(k=0\).')),
        li(r'Med \(k=0\) blir \(K(x)=m\)',
           p(r'Villkoret \(K(2p)=1{,}5K(p)\) blir \(m=1{,}5m\), så \(m=0\). Kostnaden blir då 0 för alla mängder, '
             'och det är ingen positiv kostnadsmodell.')),
    ], 'Ingen positiv linjär kostnadsmodell kan uppfylla påståendet för två olika positiva mängder.',
        t=byt_t(g, (r'<p>\[K(2p)=1{,}5K(p)\qquad\text{och}\qquad K(2q)=1{,}5K(q).\]</p>',
                    r'<p>\[K(2p)=1{,}5K(p)\]</p><p>och</p><p>\[K(2q)=1{,}5K(q)\]</p>')))


def u_2_149(g):
    return delf(g, (
        [li('Samma lön: sätt uttrycken lika', mt(r'700+0{,}04s=0{,}07s')),
         li(r'Samla \(s\) i högra ledet', mt(r'700=0{,}03s'), mt(r's=\frac{700}{0{,}03}\approx23\,333'))],
        'Vid en försäljning på cirka 23 333 kr.',
        r'Sätt de två lönerna lika och lös ut \(s\).'
    ), (
        [li('Jämför riktningskoefficienterna',
            p('Bilals lön ökar med 0,07 kr för varje krona i försäljning, Annas med 0,04 kr.')),
         li('Efter skärningspunkten drar Bilals lön ifrån')],
        'Bilal får högst lön vid större försäljning.',
        'Vems lön ökar mest för varje extra krona i försäljning?'
    ))


def u_2_150(g):
    return enkel([
        li(r'Sätt in \(k=-3\) och \(m=5\) i \(y=kx+m\)', mt(r'y=-3x+5')),
    ], r'\(y=-3x+5\)')


def u_2_151(g):
    return enkel([
        li(r'Riktningskoefficienten för \(f\): \(k=\dfrac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\frac{3-9}{5-2}=-2')),
        li(r'Bestäm \(m\) med \(f(5)=3\)', mt(r'3=-2\cdot5+m'), mt(r'm=13')),
        li(r'Nollstället för \(f\)', mt(r'-2x+13=0'), mt(r'x=6{,}5')),
        li(r'Vinkelräta linjer: \(k_f\cdot k_g=-1\)', mt(r'-2\cdot k_g=-1'), mt(r'k_g=\frac{1}{2}')),
        li(r'\(g\) har också nollstället \(x=6{,}5\)', mt(r'0=\frac{1}{2}\cdot6{,}5+m'), mt(r'm=-3{,}25')),
        li(r'Beräkna \(g(8)\)', mt(r'g(8)=\frac{1}{2}\cdot8-3{,}25=0{,}75')),
    ], r'\(g(8)=0{,}75\)')


def u_2_152(g):
    return enkel([
        li(r'\(x\) ökar från 3 till 8, alltså 5 steg', mt(r'\Delta x=5')),
        li(r'Varje steg ändrar \(f(x)\) med \(k=-4\)', mt(r'\Delta y=-4\cdot5=-20')),
        li('Kontroll', mt(r'f(8)=-4\cdot8+19=-13'), mt(r'f(3)=-4\cdot3+19=7'), mt(r'-13-7=-20')),
    ], r'\(-20\)')


def u_2_154(g):
    return enkel([
        li(r'Nollstället: där \(f(x)=0\)', mt(r'7-0{,}5x=0')),
        li(r'Lös ut \(x\)', mt(r'7=0{,}5x'), mt(r'x=14')),
    ], r'Nollstället är \(x=14\).')


def u_2_155(g):
    return delf(g, (
        [li(r'Skriv \(f(x)=kx+m\) och lägg ihop', mt(r'f(a)+f(b)=ka+m+kb+m'), mt(r'=k(a+b)+2m')),
         li(r'Byt \(a+b\) mot \(c+d\)', mt(r'k(c+d)+2m'), mt(r'=kc+m+kd+m'), mt(r'=f(c)+f(d)'))],
        r'\(f(a)+f(b)=f(c)+f(d)\) när \(a+b=c+d\).'
    ), (
        [li('Summan av x-värdena är densamma', mt(r'4+7=11=2+9')),
         li('Använd resultatet i a)', mt(r'f(4)+f(7)=f(2)+f(9)'), mt(r'=7+21=28'))],
        r'\(f(4)+f(7)=28\)'
    ))


def u_2_236(g):
    return enkel([
        li('Riktningskoefficienten: ' + KFORMEL, p(r'Med \(\Delta x=1\) blir \(\Delta y=-3\cdot1=-3\).')),
        li(r'Negativt \(k\) betyder att \(y\) minskar',
           p(r'När \(x\) ökar med 1 minskar \(y\) med 3. Ökar \(x\) med 3 minskar \(y\) med 9.')),
    ], r'När \(x\) ökar med 1 minskar \(y\) med 3.')


def u_2_239(g):
    return ers(g, _=[(r'6=2\cdot1+m\quad\Rightarrow\quad m=4', r'6=2\cdot1+m' + RAD + r'm=4')])


def u_2_248(g):
    return enkel([
        li('En linjär funktion som inte är konstant är växande eller avtagande',
           p('Därför ligger det minsta och det största värdet i definitionsmängdens ändpunkter. '
             'Det ger två möjligheter.')),
        li(r'Växande: grafen går genom \((-3,\ 2)\) och \((5,\ 18)\)',
           mt(r'k=\frac{18-2}{5-(-3)}=2'), mt(r'2=2\cdot(-3)+m'), mt(r'm=8')),
        li(r'Avtagande: grafen går genom \((-3,\ 18)\) och \((5,\ 2)\)',
           mt(r'k=\frac{2-18}{5-(-3)}=-2'), mt(r'18=-2\cdot(-3)+m'), mt(r'm=12')),
        li('Fler möjligheter finns inte',
           p('En konstant funktion har bara ett värde, men värdemängden har två olika gränser.')),
    ], r'\(f(x)=2x+8\) och \(f(x)=-2x+12\)')


def u_2_256(g):
    return delf(g, (
        [li('Ökningen per år mellan 2018 och 2023', mt(r'\frac{63-48}{5}=3'), p('Det blir 3 tusen användare per år.')),
         li('Fyra år till, från 2023 till 2027', mt(r'63+4\cdot3=75'))],
        'Cirka 75 000 användare.',
        'Hur många tusen användare tillkommer varje år mellan 2018 och 2023?'
    ), (
        [li('Modellen antar samma ökning varje år',
            p('I verkligheten kan ökningen avta eller öka, till exempel om tjänsten får konkurrens eller om nästan '
              'alla som vill redan använder den.'))],
        'Uppskattningen förutsätter att lika många användare tillkommer varje år, och det är inte säkert.',
        'Vad antar du om ökningen efter 2023 när du räknar med en linjär utveckling?'
    ))


def u_2_259(g):
    return ers(g, _=[rub(r'Räta linjens ekvation: \(y=kx+m\), där \(m\) är skärningen med y-axeln',
                         r'Startvolymen 72 liter är \(m\) och påfyllningen 6,5 liter per minut är \(k\)')])


def u_2_266(g):
    return enkel([
        li(r'Grafen går genom \((a,\ b)\) och \((b,\ a)\)', mt(r'k=\frac{a-b}{b-a}=-1'),
           p(r'Det går att räkna så eftersom \(a\ne b\).')),
        li(r'Bestäm \(m\) med \(f(a)=b\)', mt(r'-a+m=b'), mt(r'm=a+b')),
        li('Kontroll av det andra villkoret', mt(r'f(b)=-b+a+b=a')),
    ], r'\(f(x)=-x+a+b=a+b-x\)')


def u_2_320(g):
    return enkel([li(r'Jämför med \(f(x)=kx+m\)', p(r'Talet framför \(x\) är 4.'), mt(r'k=4'))], r'\(k=4\)')


def u_2_321(g):
    return enkel([li(r'\(m\) är värdet när \(x=0\)', mt(r'g(0)=-3\cdot0+5=5'))], r'\(m=5\)')


def u_2_322(g):
    return enkel([
        li(r'Skriv om med \(x\)-termen först', mt(r'h(x)=0{,}5x+8')),
        li(r'Talet framför \(x\) är \(k\)', mt(r'k=0{,}5')),
    ], r'\(k=0{,}5\)')


def u_2_323(g):
    return enkel([
        li(r'Riktningskoefficienten är \(-2\)', p(r'För varje steg i \(x\) ändras \(p(x)\) med \(-2\).')),
        li('Tre steg', mt(r'\Delta y=-2\cdot3=-6')),
    ], r'\(-6\)')


def u_2_324(g):
    return enkel([
        li(r'\(7-4x\) har \(k=-4\)', p(r'Talet framför \(x\) är \(-4\), fast det står sist.')),
        li(r'\(x\) ökar med 2,5', mt(r'\Delta y=-4\cdot2{,}5=-10')),
    ], r'\(-10\)')


def u_2_325(g):
    return enkel([
        li(r'\(m\) är värdet när \(x=0\)', mt(r'y=3\cdot0=0')),
        li(r'Ingen konstantterm betyder \(m=0\)', p('Grafen går genom origo.')),
    ], r'\(m=0\)')


def u_2_326(g):
    return enkel([
        li(r'Punkterna \((0,\ 12)\) och \((2,\ 15)\)', mt(r'\Delta y=15-12=3'), mt(r'\Delta x=2-0=2')),
        li('Riktningskoefficienten: ' + KFORMEL, mt(r'k=\frac{3}{2}=1{,}5')),
    ], r'\(k=1{,}5\)')


def u_2_327(g):
    return enkel([
        li(r'Sätt in \(k=-0{,}25\) och punkten \((4,\ 8)\) i \(g(x)=kx+m\)', mt(r'8=-0{,}25\cdot4+m'), mt(r'8=-1+m')),
        li(r'Lös ut \(m\)', mt(r'm=9')),
    ], r'\(m=9\)')


def u_2_329(g):
    return enkel([
        li(r'I \(y=kx+m\) är \(m\) konstanttermen', p(r'Talet 2,4 står först, men det står framför \(x\) och är \(k\).')),
        li(r'Sätt \(x=0\)', mt(r'y=2{,}4\cdot0-3=-3'), p('Minustecknet hör till konstanttermen.')),
    ], r'\(m=-3\), eftersom konstanttermen är värdet när \(x=0\).')


def huvud_ledtrad(g):
    """Huvudledtråden var en kopia av delkort a). Den byggs nu av delkortens ledtrådar."""
    return lt_delar(g)


u_2_29 = u_2_31 = u_2_107 = u_2_113 = u_2_115 = u_2_153 = u_2_254 = huvud_ledtrad

ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
