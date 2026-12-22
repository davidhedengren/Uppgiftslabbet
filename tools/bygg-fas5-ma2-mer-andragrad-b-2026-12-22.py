r"""Kvalitetslyft fas 5, Ma2c: mer_om_andragradsekvationer, andra delen 2.487–6.20 (13 uppgifter, 2026-12-22).

Sju facit (2.620, 2.630, 2.785, 2.786, 2.787, 2.789, 6.14, 6.20) saknade rubriker eller hade bara en mening, och
2.630 räknade ut den gemensamma ekvationen före delarna så att delkorten saknade den. 2.487, 2.692, 2.788, 2.790 och
2.791 hade aligned-block och ⇒, och delkorten i 2.630 saknade ledtrådar. Nu har varje del sina egna steg med
rubriker, och delkorten i 2.630 får egna ledtrådar. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-mer-andragrad-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'mer_om_andragradsekvationer'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_2_487(g):
    return en(
        [li(r'Multiplicera båda leden med \(x\), som inte är 0', mt(r'x^2+6=5x')),
         li('Samla alla termer i vänsterledet', mt(r'x^2-5x+6=0')),
         li(PQR, p(r'Här är \(p=-5\) och \(q=6\).'), mt(r'x=2{,}5\pm\sqrt{6{,}25-6}'), mt(r'x=2{,}5\pm0{,}5')),
         li(r'Två fall: \(x=2\) och \(x=3\)', p('Båda är skilda från 0 och är tillåtna.'),
            mt(r'2+\frac{6}{2}=5'), mt(r'3+\frac{6}{3}=5'))],
        r'\(x=2\) eller \(x=3\).')


def u_2_620(g):
    return delf(
        g,
        ([li(r'Gemensamma punkter: \(x^2+2=kx+1\)', mt(r'x^2-kx+1=0')),
          li(r'Pq-formeln med \(p=-k\) och \(q=1\)', mt(r'x=\frac{k}{2}\pm\sqrt{\frac{k^2}{4}-1}')),
          li('Inga lösningar när talet under rottecknet är negativt', *rader(r'\frac{k^2}{4}-1\lt0', r'k^2\lt4',
                                                                            r'-2\lt k\lt2'))],
         r'\(-2\lt k\lt2\).'),
        ([li(r'Gemensamma punkter: \(x^2+2=2x+1\)', mt(r'x^2-2x+1=0')),
          li(r'Kvadreringsregeln: \(x^2-2x+1=(x-1)^2\)', mt(r'(x-1)^2=0'), mt(r'x=1')),
          li(r'\(y\)-koordinaten ur parabelns ekvation', mt(r'y=1^2+2=3'))],
         r'\((1,\ 3)\).'),
        ([li(r'Gemensamma punkter: \(x^2+2=k(x-1)-2\)', mt(r'x^2+2=kx-k-2'), mt(r'x^2-kx+k+4=0')),
          li(r'Pq-formeln med \(p=-k\) och \(q=k+4\)', mt(r'x=\frac{k}{2}\pm\sqrt{\frac{k^2}{4}-k-4}')),
          li('Exakt en punkt när talet under rottecknet är 0', mt(r'\frac{k^2}{4}-k-4=0'), mt(r'k^2-4k-16=0')),
          li(r'Lös för \(k\) med pq-formeln', mt(r'k=2\pm\sqrt{4+16}'), mt(r'k=2\pm\sqrt{20}'),
             mt(r'k=2\pm2\sqrt5'))],
         r'\(k=2+2\sqrt5\) eller \(k=2-2\sqrt5\).'))


def u_2_630(g):
    return delf(
        g,
        ([li(r'Gemensam punkt: \(f(x)=g(x)\)', mt(r'x^2-6x+5=kx-4'), mt(r'x^2-(6+k)x+9=0')),
          li(r'Pq-formeln med \(p=-(6+k)\) och \(q=9\)', mt(r'x=\frac{6+k}{2}\pm\sqrt{\left(\frac{6+k}{2}\right)^2-9}')),
          li('Exakt en lösning när talet under rottecknet är 0', mt(r'\left(\frac{6+k}{2}\right)^2=9'),
             mt(r'\frac{6+k}{2}=\pm3')),
          li(r'Lös för \(k\)', mt(r'6+k=6\ \text{ger}\ k=0'), mt(r'6+k=-6\ \text{ger}\ k=-12'))],
         r'\(k=0\) eller \(k=-12\).',
         r'Sätt \(f(x)=g(x)\). Hur många lösningar får ekvationen när talet under rottecknet är 0?'),
        ([li(r'Med \(k=0\) blir ekvationen \(x^2-6x+9=0\)', mt(r'(x-3)^2=0'), mt(r'x=3'),
             p(r'\(y=g(3)=0\cdot3-4=-4\).')),
          li(r'Med \(k=-12\) blir ekvationen \(x^2+6x+9=0\)', mt(r'(x+3)^2=0'), mt(r'x=-3'),
             p(r'\(y=g(-3)=-12\cdot(-3)-4=32\).')),
          li(r'Kontroll med \(f\)', mt(r'f(3)=9-18+5=-4'), mt(r'f(-3)=9+18+5=32'))],
         r'\((3,\ -4)\) och \((-3,\ 32)\).',
         r'Sätt in varje värde på \(k\). Ekvationen blir en jämn kvadrat. Använd sedan \(g\) för \(y\).'))


def u_2_692(g):
    return delf(
        g,
        ([li(r'Bara \(x^2\)-term och konstant: isolera \(x^2\)', mt(r'x^2=16')),
          li(r'Kvadratrotsmetoden: \(x^2=16\) ger \(x=\pm\sqrt{16}\)', mt(r'x=\pm4'))],
         r'\(x=-4\) eller \(x=4\).'),
        ([li(r'Bryt ut den gemensamma faktorn \(x\), eftersom konstanttermen saknas', mt(r'x(x+5)=0')),
          li('Nollproduktmetoden: någon faktor är 0', mt(r'x=0'), mt(r'x+5=0\ \text{ger}\ x=-5'),
             p(r'Dela inte med \(x\), för då försvinner lösningen \(x=0\).'))],
         r'\(x=0\) eller \(x=-5\).'),
        ([li(r'Pq-formeln med \(p=4\) och \(q=-21\), eftersom alla tre termerna finns', mt(r'x=-2\pm\sqrt{4+21}'),
             mt(r'x=-2\pm5')),
          li(r'Två fall: \(-2+5\) och \(-2-5\)', mt(r'x=3'), mt(r'x=-7'))],
         r'\(x=3\) eller \(x=-7\).'))


def u_2_785(g):
    return en(
        [li(r'Lösningarna till \(f(x)=0\) är grafens skärningar med \(x\)-axeln', p('Räkna skärningspunkterna för varje graf.')),
         li(r'B nuddar \(x\)-axeln och C skär den två gånger', p('B ger en lösning och C två lösningar.')),
         li(r'A ligger helt ovanför \(x\)-axeln', p('Graf A skär aldrig axeln, så ekvationen saknar reella lösningar.'))],
        'Graf A.')


def u_2_786(g):
    return en(
        [li(r'Dela båda leden med 2 så att \(x^2\) får koefficienten 1', mt(r'x^2-1{,}5x+2{,}5=0')),
         li(r'Talet under rottecknet i pq-formeln: \(\left(\frac{p}{2}\right)^2-q\)', mt(r'0{,}75^2-2{,}5'),
            mt(r'=0{,}5625-2{,}5\lt0')),
         li('Ett negativt tal under rottecknet', p('Roten ur ett negativt tal är inget reellt tal, så antalet lösningar är 0.'))],
        'Ingen reell lösning.')


def u_2_787(g):
    return en(
        [li(r'Lösningarna är skärningarna mellan parabeln och linjen \(y=k\)', p(r'Linjen är parallell med \(x\)-axeln.')),
         li(r'Minimipunkten \((2,\ -3)\) är parabelns lägsta punkt', p(r'För \(k=-3\) nuddar linjen minimipunkten: en lösning.'),
            p(r'För \(k\lt-3\) ligger linjen under hela parabeln: inga lösningar.')),
         li(r'Två skärningar när linjen ligger ovanför minimipunkten', mt(r'k\gt-3'))],
        r'\(k\gt-3\).')


def u_2_788(g):
    return en(
        [li(r'Sätt \(t=x-1\)', mt(r't^2-5t+6=0')),
         li(r'Pq-formeln: \(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)', p(r'Här är \(p=-5\) och \(q=6\).')),
         li(r'Sätt in p och q: \(-\frac{p}{2}=2{,}5\)', mt(r't=2{,}5\pm\sqrt{6{,}25-6}'), mt(r't=2{,}5\pm0{,}5'),
            p(r'Det ger \(t=3\) eller \(t=2\).')),
         li(r'Tillbaka till \(x\) med \(x=t+1\)', mt(r'x=3+1=4'), mt(r'x=2+1=3')),
         li(r'Kontroll med \(x=4\)', mt(r'3^2-5\cdot3+6=0'))],
        r'\(x=3\) eller \(x=4\).')


def u_2_789(g):
    return en(
        [li(r'Viktor dividerar med \(x\)', p(r'Det är bara tillåtet om \(x\ne0\). Lösningen \(x=0\) försvinner då.'),
            mt(r'0^2=6\cdot0')),
         li(r'Rätt: samla allt i ett led och bryt ut \(x\)', mt(r'x^2-6x=0'), mt(r'x(x-6)=0')),
         li('Nollproduktmetoden: någon faktor är 0', mt(r'x=0'), mt(r'x=6'))],
        r'Han tappar lösningen \(x=0\). Ekvationen har lösningarna \(x=0\) och \(x=6\).')


def u_2_790(g):
    return en(
        [li(r'Bredden är \(x\) m och längden \(x+3\) m', p('Rektangelns area är bredd gånger längd:'), mt(r'x(x+3)=40'),
            mt(r'x^2+3x-40=0')),
         li(PQR, p(r'Här är \(p=3\) och \(q=-40\).')),
         li(r'Sätt in p och q: \(-\frac{p}{2}=-1{,}5\)', mt(r'x=-1{,}5\pm\sqrt{2{,}25+40}'),
            mt(r'x=-1{,}5\pm\sqrt{42{,}25}'), mt(r'x=-1{,}5\pm6{,}5')),
         li(r'Två fall: \(x=5\) och \(x=-8\)', p('En bredd kan inte vara negativ. Rabatten är 5 m bred och 8 m lång.'),
            mt(r'5\cdot8=40'))],
        'Rabatten är 5 m bred.')


def u_2_791(g):
    return en(
        [li(r'Sätt \(h(t)=16\)', mt(r'-5t^2+20t+1=16'), mt(r'-5t^2+20t-15=0')),
         li(r'Dela med \(-5\) så att \(t^2\) får koefficienten 1', mt(r't^2-4t+3=0')),
         li(r'Pq-formeln: \(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)', p(r'Här är \(p=-4\) och \(q=3\).')),
         li(r'Sätt in p och q: \(-\frac{p}{2}=2\)', mt(r't=2\pm\sqrt{4-3}'), mt(r't=2\pm1')),
         li(r'Två tider: \(t=1\) och \(t=3\)', p('Efter 1 s passerar bollen 16 m på väg upp, och efter 3 s på väg ned.'))],
        'Efter 1 s och 3 s.')


def u_6_14(g):
    return en(
        [li(r'Kvadratkomplettera: \((x-4)^2=x^2-8x+16\)', mt(r'x^2-8x+k=(x-4)^2-16+k')),
         li(r'Ekvationen blir \((x-4)^2=16-k\)', p('En enda lösning när högerledet är 0.')),
         li(r'Lös \(16-k=0\)', mt(r'k=16'), p(r'Då är \((x-4)^2=0\), med den enda lösningen \(x=4\).'))],
        r'\(k=16\).')


def u_6_20(g):
    return en(
        [li(r'Gemensamma punkter: \(x^2+10=kx+1\)', mt(r'x^2-kx+9=0')),
         li(r'Pq-formeln med \(p=-k\) och \(q=9\)', mt(r'x=\frac{k}{2}\pm\sqrt{\frac{k^2}{4}-9}')),
         li('Exakt en punkt när talet under rottecknet är 0', *rader(r'\frac{k^2}{4}=9', r'k^2=36', r'k=\pm6')),
         li(r'Kontroll med \(k=6\)', mt(r'x^2-6x+9=(x-3)^2'), p(r'Linjen nuddar parabeln i \((3,\ 19)\).'))],
        r'\(k=-6\) eller \(k=6\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
