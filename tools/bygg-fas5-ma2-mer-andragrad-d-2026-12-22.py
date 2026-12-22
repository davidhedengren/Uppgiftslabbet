r"""Kvalitetslyft fas 5, Ma2c: mer_om_andragradsekvationer, sista delen 2.1518–2.1549 (32 uppgifter, 2026-12-22).

Korten från 2026-12-08 hade redan steglistor, men 24 av dem hade aligned-block, ⇒ eller ⇔. Flera rubriker var
allmänna: ”Kontroll”, ”Lös båda”, ”Två tal”, ”Tolka”, ”Båda går”, ”Alla lösningar”, ”Lösningarna” och
”Gränsfallen”. Nu står varje beräkning på en egen rad. Rubrikerna säger vad som görs i just den uppgiften, och
kontrollerna visar vilken ekvation som prövas. Svarsraderna skriver ”eller” mellan lösningarna. Svaren är
omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-mer-andragrad-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'mer_om_andragradsekvationer'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1518(g):
    return en(
        [li(r'Normalform med \(p=6\) och \(q=9\)', p(r'Ekvationen står redan på formen \(x^2+px+q=0\).')),
         li(r'Talet under rottecknet: \(\left(\frac{p}{2}\right)^2-q\)', mt(r'3^2-9=0')),
         li(r'Roten ur 0 är 0, så båda rötterna blir \(x=-3\)', mt(r'x=-3\pm0'),
            p(r'Kvadreringsregeln visar samma sak: \(x^2+6x+9=(x+3)^2\).'))],
        'Exakt en lösning')


def u_2_1519(g):
    return en(
        [li(r'Leta efter \(f(x)=0\) i tabellen', p(r'Funktionsvärdet är 0 när \(x=-1\) och när \(x=3\).')),
         li('En andragradsekvation har högst två lösningar', p('Därför finns det inga fler lösningar än de två i tabellen.')),
         li(r'Kontroll: \(f(3)=3^2-2\cdot3-3\)', mt(r'f(3)=9-6-3=0'))],
        r'\(x=-1\) eller \(x=3\).')


def u_2_1520(g):
    return en(
        [li(r'Lösningarna till \(f(x)=k\) är skärningarna med linjen \(y=k\)',
            p(r'Linjen är parallell med \(x\)-axeln. Under toppen skär den parabeln i två punkter, och över toppen inte alls.')),
         li(r'Exakt en skärning i maximipunkten \((2,\ 4)\)', p(r'Linjen nuddar parabeln bara när den går genom toppen, så \(k=4\).')),
         li(r'Kontroll: \(-x^2+4x=4\)', mt(r'x^2-4x+4=0'), mt(r'(x-2)^2=0'), p(r'Den enda lösningen är \(x=2\).'))],
        r'\(k=4\)')


def u_2_1521(g):
    return en(
        [li(r'Sätt in lösningen \(x=3\): vänsterledet ska bli 0', mt(r'3^2+3k-3=0'), mt(r'6+3k=0')),
         li(r'Lös ut \(k\)', mt(r'3k=-6'), mt(r'k=-2')),
         li(r'Kontroll med \(x^2-2x-3=0\)', mt(r'3^2-2\cdot3-3=0'))],
        r'\(k=-2\)')


def u_2_1522(g):
    return en(
        [li(r'Sätt in \(x=2\) i \(x^2-5x+q=0\)', mt(r'2^2-5\cdot2+q=0'), mt(r'-6+q=0')),
         li(r'Lös ut \(q\)', mt(r'q=6')),
         li(r'Kontroll: \(x^2-5x+6=(x-2)(x-3)\)', p('Lösningarna är 2 och 3, så 2 är en lösning.'))],
        r'\(q=6\)')


def u_2_1523(g):
    return en(
        [li(r'Skriv \(x^4\) som \((x^2)^2\)', mt(r'(x^2)^2=16'),
            p(r'Talen med kvadraten 16 är 4 och \(-4\), så \(x^2=4\) eller \(x^2=-4\).')),
         li(r'\(x^2=-4\) saknar lösning', p('En kvadrat kan inte vara negativ.')),
         li(r'Kvadratrotsmetoden: \(x^2=4\) ger \(x=\pm\sqrt4\)', mt(r'x=\pm2'))],
        r'\(x=-2\) eller \(x=2\).')


def u_2_1524(g):
    return en(
        [li(r'Nollproduktmetoden: \(A\cdot B=0\) ger \(A=0\) eller \(B=0\)', mt(r'x^2-1=0'), mt(r'x+5=0')),
         li(r'Första faktorn: \(x^2=1\) ger två lösningar', mt(r'x=\pm1')),
         li(r'Andra faktorn: \(x+5=0\)', mt(r'x=-5'))],
        r'\(x=-5\), \(x=-1\) eller \(x=1\).')


def u_2_1525(g):
    return en(
        [li(r'Kalla talet \(x\): kvadraten minus talet är 12', mt(r'x^2-x=12'), mt(r'x^2-x-12=0')),
         li(PQR, p(r'Här är \(p=-1\) och \(q=-12\).'), mt(r'x=\frac{1}{2}\pm\sqrt{\frac{1}{4}+12}'),
            mt(r'x=\frac{1}{2}\pm\sqrt{\frac{49}{4}}'), mt(r'x=\frac{1}{2}\pm\frac{7}{2}')),
         li(r'Två tal: \(x=4\) och \(x=-3\)', mt(r'4^2-4=12'), mt(r'(-3)^2-(-3)=9+3=12'))],
        r'Talet är \(-3\) eller \(4\).')


def u_2_1526(g):
    return en(
        [li(r'Talet \(-3\) hamnar under rottecknet i pq-formeln', mt(r'x=-\frac{p}{2}\pm\sqrt{-3}')),
         li(r'\(\sqrt{-3}\) är inget reellt tal', p('Inget reellt tal i kvadrat blir negativt, så ekvationen saknar reella lösningar.'))],
        'Den saknar reella lösningar.')


def u_2_1527(g):
    return en(
        [li(r'Nollproduktmetoden: \(x^2\cdot(x+7)=0\)', p('Produkten är 0 när någon faktor är 0.'), mt(r'x^2=0'), mt(r'x+7=0')),
         li(r'\(x^2=0\) bara när \(x=0\)', mt(r'x=0')),
         li(r'\(x+7=0\) ger \(x=-7\)', mt(r'x=-7'))],
        r'\(x=-7\) eller \(x=0\).')


def u_2_1528(g):
    return en(
        [li(r'Rötterna \(-2\) och 5 ger faktorerna \((x+2)\) och \((x-5)\)',
            p(r'Ekvationen \((x+2)(x-5)=0\) har lösningarna \(-2\) och 5.')),
         li(r'Multiplicera ut \((x+2)(x-5)\)', mt(r'x^2-5x+2x-10'), mt(r'=x^2-3x-10')),
         li(r'Kontroll med \(x=-2\) och \(x=5\)', mt(r'(-2)^2-3\cdot(-2)-10=0'), mt(r'5^2-3\cdot5-10=0'))],
        r'\(x^2-3x-10=0\)')


def u_2_1529(g):
    return en(
        [li(r'Lösningarna är \(x\)-värdena där grafen skär linjen \(y=5\)',
            p(r'Skärningspunkterna är \((-4,\ 5)\) och \((2,\ 5)\).')),
         li(r'Kontroll: \(f(2)\) och \(f(-4)\)', mt(r'f(2)=4+4-3=5'), mt(r'f(-4)=16-8-3=5'))],
        r'\(x=-4\) eller \(x=2\).')


def u_2_1530(g):
    return en(
        [li(r'Exakt en lösning när \(\left(\frac{p}{2}\right)^2-q=0\)', p(r'Här är \(p=12\) och \(q=c\).'),
            mt(r'\left(\frac{12}{2}\right)^2-c=0')),
         li(r'Lös ut \(c\)', mt(r'36-c=0'), mt(r'c=36')),
         li(r'Kontroll: \(x^2+12x+36=(x+6)^2\)', p(r'Uttrycket är 0 bara när \(x=-6\).'))],
        r'\(c=36\)')


def u_2_1531(g):
    return en(
        [li(r'Multiplicera båda leden med \(x\), som inte är 0', mt(r'x^2-4x=12'), mt(r'x^2-4x-12=0')),
         li(r'Pq-formeln med \(p=-4\) och \(q=-12\)', mt(r'x=2\pm\sqrt{4+12}'), mt(r'x=2\pm4')),
         li(r'Två fall: \(x=6\) och \(x=-2\)', p('Ingen av lösningarna är 0, så båda gäller.'),
            mt(r'6-4=\frac{12}{6}'), mt(r'-2-4=\frac{12}{-2}'))],
        r'\(x=-2\) eller \(x=6\).')


def u_2_1532(g):
    return en(
        [li(r'Bara \(x^4\) och \(x^2\): byt \(x^2\) mot \(t\)', mt(r't^2-10t+9=0')),
         li(r'Pq-formeln med \(p=-10\) och \(q=9\)', mt(r't=5\pm\sqrt{25-9}'), mt(r't=5\pm4'),
            p(r'Det ger \(t=9\) eller \(t=1\).')),
         li(r'Tillbaka till \(x\): \(x^2=9\)', mt(r'x=\pm3')),
         li(r'Tillbaka till \(x\): \(x^2=1\)', mt(r'x=\pm1'))],
        r'\(x=-3\), \(x=-1\), \(x=1\) eller \(x=3\).')


def u_2_1533(g):
    return en(
        [li(r'Uttrycket \(2x-1\) finns två gånger: sätt \(t=2x-1\)', mt(r't^2-4t-5=0')),
         li(r'Pq-formeln med \(p=-4\) och \(q=-5\)', mt(r't=2\pm\sqrt{4+5}'), mt(r't=2\pm3'),
            p(r'Det ger \(t=5\) eller \(t=-1\).')),
         li(r'Tillbaka till \(x\): \(2x-1=5\)', mt(r'2x=6'), mt(r'x=3')),
         li(r'Tillbaka till \(x\): \(2x-1=-1\)', mt(r'2x=0'), mt(r'x=0'))],
        r'\(x=0\) eller \(x=3\).')


def u_2_1534(g):
    return en(
        [li(r'Kalla ena sidan \(x\): den andra är \(13-x\)', p('Två sidor tillsammans är halva omkretsen, 13 m.')),
         li(r'Arean: \(x(13-x)=40\)', mt(r'13x-x^2=40'), mt(r'x^2-13x+40=0')),
         li(r'Pq-formeln med \(p=-13\) och \(q=40\)', mt(r'x=6{,}5\pm\sqrt{42{,}25-40}'), mt(r'x=6{,}5\pm\sqrt{2{,}25}'),
            mt(r'x=6{,}5\pm1{,}5')),
         li('Båda lösningarna ger samma rum', p(r'\(x=8\) ger den andra sidan 5 m, och \(x=5\) ger den andra sidan 8 m.'),
            mt(r'2\cdot(5+8)=26'))],
        'Sidorna är 5 m och 8 m.')


def u_2_1535(g):
    return en(
        [li(r'Sätt \(h(x)=4\)', mt(r'-0{,}25x^2+2x+1=4'), mt(r'-0{,}25x^2+2x-3=0')),
         li(r'Dela med \(-0{,}25\) så att \(x^2\) får koefficienten 1', mt(r'x^2-8x+12=0')),
         li(r'Pq-formeln med \(p=-8\) och \(q=12\)', mt(r'x=4\pm\sqrt{16-12}'), mt(r'x=4\pm2')),
         li(r'Två avstånd: \(x=2\) och \(x=6\)',
            p('Strålen är 4 m hög på väg upp, 2 m från munstycket, och på väg ned, 6 m från munstycket.'))],
        'Strålen är 4 m hög 2 m och 6 m från munstycket.')


def u_2_1536(g):
    return en(
        [li(r'Sätt in \(x=-2\) och håll reda på tecknen', mt(r'(-2)^2+a\cdot(-2)+12=0'), mt(r'4-2a+12=0')),
         li(r'Lös ut \(a\)', mt(r'16=2a'), mt(r'a=8')),
         li(r'Kontroll: \(x^2+8x+12=(x+2)(x+6)\)', p(r'Lösningarna är \(-2\) och \(-6\).'))],
        r'\(a=8\)')


def u_2_1537(g):
    return en(
        [li(r'I en skärningspunkt är \(y\)-värdena lika', mt(r'x^2=x+6'), mt(r'x^2-x-6=0')),
         li(r'Pq-formeln med \(p=-1\) och \(q=-6\)', mt(r'x=\frac{1}{2}\pm\sqrt{\frac{1}{4}+6}'),
            mt(r'x=\frac{1}{2}\pm\sqrt{\frac{25}{4}}'), mt(r'x=\frac{1}{2}\pm\frac{5}{2}')),
         li(r'Två skärningspunkter: \(x=3\) och \(x=-2\)', p(r'Punkterna är \((3,\ 9)\) och \((-2,\ 4)\).'))],
        r'\(x=-2\) eller \(x=3\).')


def u_2_1538(g):
    return en(
        [li(r'Bryt ut \(x\), som finns i alla termer', mt(r'x(x^2-4x-5)=0')),
         li(r'Nollproduktmetoden: \(x=0\) eller \(x^2-4x-5=0\)', mt(r'x=0')),
         li(r'Pq-formeln med \(p=-4\) och \(q=-5\)', mt(r'x=2\pm\sqrt{4+5}'), mt(r'x=2\pm3'),
            p(r'Det ger \(x=5\) eller \(x=-1\).'))],
        r'\(x=-1\), \(x=0\) eller \(x=5\).')


def u_2_1539(g):
    return en(
        [li(r'Sätt in den kända lösningen \(x=3\) för att bestämma \(b\)', mt(r'9+3b+21=0'), mt(r'3b=-30'), mt(r'b=-10')),
         li(r'Pq-formeln för \(x^2-10x+21=0\)', mt(r'x=5\pm\sqrt{25-21}'), mt(r'x=5\pm2')),
         li('Lösningarna är 3 och 7', p(r'Den andra lösningen är \(x=7\).'))],
        r'\(x=7\)')


def u_2_1540(g):
    return en(
        [li(r'Två olika lösningar när \(\left(\frac{p}{2}\right)^2-q\gt0\)', p(r'Här är \(p=4\) och \(q=k\).'),
            mt(r'\left(\frac{4}{2}\right)^2-k\gt0')),
         li(r'Lös olikheten \(4-k\gt0\)', mt(r'4\gt k'), mt(r'k\lt4')),
         li(r'Prova \(k=3\) och \(k=5\)', p(r'\(k=3\): \(x^2+4x+3=0\) har lösningarna \(-1\) och \(-3\).'),
            p(r'\(k=5\): talet under rottecknet blir \(-1\), så det finns ingen reell lösning.'))],
        r'\(k\lt4\)')


def u_2_1541(g):
    return en(
        [li(r'Talet under rottecknet med \(p=-2k\) och \(q=3k+4\)', mt(r'\left(\frac{p}{2}\right)^2-q=k^2-(3k+4)')),
         li('Exakt en lösning när talet under rottecknet är 0', mt(r'k^2-3k-4=0')),
         li(r'Pq-formeln i \(k\) med \(p=-3\) och \(q=-4\)', mt(r'k=\frac{3}{2}\pm\sqrt{\frac{9}{4}+4}'),
            mt(r'k=\frac{3}{2}\pm\frac{5}{2}')),
         li(r'Kontroll: \(k=4\) och \(k=-1\) ger jämna kvadrater', mt(r'x^2-8x+16=(x-4)^2'), mt(r'x^2+2x+1=(x+1)^2'))],
        r'\(k=-1\) eller \(k=4\).')


def u_2_1542(g):
    return en(
        [li(r'Sätt \(t=\sqrt x\), så att \(x=t^2\)', mt(r't^2-5t+6=0')),
         li(r'Pq-formeln med \(p=-5\) och \(q=6\)', mt(r't=\frac{5}{2}\pm\sqrt{\frac{25}{4}-6}'), mt(r't=\frac{5}{2}\pm\frac{1}{2}'),
            p(r'Det ger \(t=3\) eller \(t=2\).')),
         li(r'Tillbaka till \(x\): \(\sqrt x=3\) och \(\sqrt x=2\)', mt(r'x=3^2=9'), mt(r'x=2^2=4')),
         li(r'Kontroll i \(x-5\sqrt x+6=0\)', mt(r'9-5\cdot3+6=0'), mt(r'4-5\cdot2+6=0'))],
        r'\(x=4\) eller \(x=9\).')


def u_2_1543(g):
    return en(
        [li(r'Sätt uttrycken lika: \(x^2=2x+m\)', mt(r'x^2-2x-m=0')),
         li(r'Talet under rottecknet med \(p=-2\) och \(q=-m\)', mt(r'(-1)^2-(-m)=1+m')),
         li(r'Exakt en gemensam punkt när \(1+m=0\)', mt(r'm=-1'), mt(r'x^2-2x+1=(x-1)^2'),
            p(r'Linjen nuddar parabeln i \((1,\ 1)\).'))],
        r'\(m=-1\)')


def u_2_1544(g):
    return en(
        [li(r'Sidan mittemot väggen är \(30-2x\)', p(r'Stängslet räcker till två sidor som är \(x\) m och en sida mittemot väggen.')),
         li(r'Arean: \(x(30-2x)=100\)', mt(r'30x-2x^2=100'), mt(r'-2x^2+30x-100=0')),
         li(r'Dela med \(-2\) så att \(x^2\) får koefficienten 1', mt(r'x^2-15x+50=0')),
         li(r'Pq-formeln med \(p=-15\) och \(q=50\)', mt(r'x=7{,}5\pm\sqrt{56{,}25-50}'), mt(r'x=7{,}5\pm2{,}5')),
         li('Båda värdena ger en hage med arean 100 m²', p('Hagen blir 5 m gånger 20 m eller 10 m gånger 10 m.'),
            mt(r'5\cdot20=100'), mt(r'10\cdot10=100'))],
        'Hagen ska gå 5 m eller 10 m ut från väggen.')


def u_2_1545(g):
    return en(
        [li(r'Sätt \(t=x^2-2x\)', mt(r't^2-11t+24=0')),
         li(r'Pq-formeln med \(p=-11\) och \(q=24\)', mt(r't=\frac{11}{2}\pm\sqrt{\frac{121}{4}-24}'),
            mt(r't=\frac{11}{2}\pm\frac{5}{2}'), p(r'Det ger \(t=8\) eller \(t=3\).')),
         li(r'\(t=8\): lös \(x^2-2x-8=0\)', mt(r'x=1\pm\sqrt{1+8}'), mt(r'x=1\pm3'),
            p(r'Det ger \(x=4\) eller \(x=-2\).')),
         li(r'\(t=3\): lös \(x^2-2x-3=0\)', mt(r'x=1\pm\sqrt{1+3}'), mt(r'x=1\pm2'),
            p(r'Det ger \(x=3\) eller \(x=-1\).'))],
        r'\(x=-2\), \(x=-1\), \(x=3\) eller \(x=4\).')


def u_2_1546(g):
    return en(
        [li('Inga reella lösningar när talet under rottecknet är negativt', mt(r'\left(\frac{k}{2}\right)^2-9\lt0')),
         li(r'Lös olikheten \(\frac{k^2}{4}\lt9\)', mt(r'k^2\lt36')),
         li(r'\(k^2\lt36\) när \(k\) ligger mellan \(-6\) och 6',
            p(r'Till exempel ger \(k=7\) att \(k^2=49\gt36\), men \(k=-5\) ger \(k^2=25\lt36\).')),
         li(r'Ändpunkterna \(k=-6\) och \(k=6\) ingår inte', p(r'Då blir ekvationen \((x\pm3)^2=0\) med exakt en lösning.'))],
        r'\(-6\lt k\lt6\)')


def u_2_1547(g):
    return en(
        [li(r'Sätt uttrycken lika: \(x^2+7=kx-9\)', mt(r'x^2-kx+16=0')),
         li(r'Exakt en lösning när \(\left(\frac{k}{2}\right)^2-16=0\)', mt(r'\frac{k^2}{4}=16'), mt(r'k^2=64'), mt(r'k=\pm8')),
         li(r'Kontroll: båda värdena på \(k\) ger en jämn kvadrat', mt(r'x^2-8x+16=(x-4)^2'), mt(r'x^2+8x+16=(x+4)^2'))],
        r'\(k=-8\) eller \(k=8\).')


def u_2_1548(g):
    return en(
        [li(r'Pq-formeln: lösningarna är \(4{,}5\pm\sqrt{20{,}25-q}\)',
            p(r'Kalla roten \(r=\sqrt{20{,}25-q}\). Lösningarna är \(4{,}5-r\) och \(4{,}5+r\).')),
         li(r'Den större lösningen är dubbelt så stor: \(4{,}5+r=2(4{,}5-r)\)', mt(r'4{,}5+r=9-2r'), mt(r'3r=4{,}5'),
            mt(r'r=1{,}5')),
         li(r'Bestäm \(q\) ur \(r^2=20{,}25-q\)', mt(r'2{,}25=20{,}25-q'), mt(r'q=18')),
         li(r'Kontroll: \(x^2-9x+18=(x-3)(x-6)\)', p('Lösningarna är 3 och 6, och 6 är dubbelt så stort som 3.'))],
        r'\(q=18\)')


def u_2_1549(g):
    return en(
        [li(r'Skärningspunkter: \(x^2-4x+7=k\)', mt(r'x^2-4x+(7-k)=0')),
         li(r'Pq-formeln med \(p=-4\) och \(q=7-k\)', mt(r'x=2\pm\sqrt{4-(7-k)}'), mt(r'x=2\pm\sqrt{k-3}')),
         li(r'Avståndet mellan lösningarna är \(2\sqrt{k-3}\)', mt(r'2\sqrt{k-3}=6'), mt(r'\sqrt{k-3}=3'), mt(r'k-3=9'),
            mt(r'k=12')),
         li(r'Kontroll: skärningarna \(x=-1\) och \(x=5\)', mt(r'5-(-1)=6'))],
        r'\(k=12\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
