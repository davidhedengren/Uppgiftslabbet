r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner_tillampningar, första delen 2.24–2.253 (12 uppgifter, 2026-12-22).

Facit var stycken utan rubriker (de flesta) eller steg med aligned-block och \qquad, med ⇒, ”alltså” och formeln
\(x=-\frac{b}{2a}\), som kursen inte använder. Nu har varje facit steg som börjar i sammanhanget (vad som söks och
vilken funktion som beskriver det) och visar symmetrilinjen med nollställena eller \(-\frac{p}{2}\) och
andragradsekvationerna med pq-formeln, p och q utskrivna. Kraven i ma2-pq-runda2 står kvar: 2.24 och 2.65 har rubriken
”Pq-formeln” och p och q utskrivna. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-agf-tillampningar-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner_tillampningar'
PQ = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_24(g):
    return en(
        [li(r'Gränspunkterna uppfyller \(h(x)=4\)', mt(r'-0{,}20x^2+2{,}4x=4'),
            p(r'Flytta över 4 och multiplicera med \(-5\).'), mt(r'x^2-12x+20=0')),
         li(PQ, p(r'Här är \(p=-12\) och \(q=20\).'), mt(r'x=6\pm\sqrt{36-20}'), mt(r'x=6\pm4'),
            mt(r'x=2\ \text{eller}\ x=10')),
         li(r'Parabeln är nedåtvänd: höjden är minst 4 m mellan \(x=2\) och \(x=10\)',
            p('Gränserna ingår, eftersom höjden får vara exakt 4 m.'))],
        r'\(2\le x\le10\), där \(x\) mäts i meter.')


def u_2_31(g):
    return en(
        [li(r'Arean: \(A(x)=x(12-2x)\)', p(r'Höjden är \(y=12-2x\).')),
         li(r'Villkoret \(x\ge2y\) ger ett intervall för \(x\)', mt(r'x\ge2(12-2x)'), mt(r'x\ge24-4x'), mt(r'5x\ge24'),
            mt(r'x\ge4{,}8')),
         li(r'Utan villkoret är arean störst på symmetrilinjen \(x=3\)',
            p(r'\(A(x)\) har nollställena 0 och 6, och mitt emellan ligger 3. Parabeln är nedåtvänd, så arean '
              r'minskar för \(x\gt3\).')),
         li(r'Störst tillåten area när \(x=4{,}8\)', p(r'Det är det minsta tillåtna \(x\).'), mt(r'y=12-2\cdot4{,}8=2{,}4'),
            mt(r'A=4{,}8\cdot2{,}4=11{,}52'))],
        r'Största arean är \(4{,}8\cdot2{,}4=11{,}52\).')


def u_2_35(g):
    return en(
        [li(r'Gränspunkterna uppfyller \(h(x)=6\)', mt(r'-0{,}08(x-10)^2+8=6'), mt(r'-0{,}08(x-10)^2=-2'),
            mt(r'(x-10)^2=25')),
         li('Två tal har kvadraten 25', mt(r'x-10=5\ \text{eller}\ x-10=-5'), mt(r'x=15\ \text{eller}\ x=5')),
         li(r'Parabeln är nedåtvänd: höjden är minst 6 m mellan \(x=5\) och \(x=15\)', mt(r'15-5=10'))],
        'Området är 10 m brett.')


def u_2_65(g):
    return en(
        [li(r'Säkerhetsmarginalen ger den krävda höjden \(7{,}5+0{,}5=8{,}0\) m',
            p('Tunneltaket måste vara minst 8,0 m över marken över hela fordonets bredd.')),
         li(r'Gränserna uppfyller \(h(x)=8\)', mt(r'0{,}25x(12-x)=8'), mt(r'x(12-x)=32'), mt(r'x^2-12x+32=0')),
         li(PQ, p(r'Här är \(p=-12\) och \(q=32\).'), mt(r'x=6\pm\sqrt{36-32}'), mt(r'x=6\pm2'),
            mt(r'x=4\ \text{eller}\ x=8')),
         li(r'Bredden mellan gränserna: \(8-4=4\) m',
            p(r'Höjden är minst 8 m mellan \(x=4\) och \(x=8\), som har tunnelns mitt \(x=6\) mitt emellan sig.'))],
        'Fordonet kan vara högst 4,0 m brett.')


def u_2_80(g):
    topp = li(r'Bryt ut \(-0{,}04\): symmetrilinjen för \(x^2-20x\) är \(x=10\)',
              mt(r'h(x)=-0{,}04(x^2-20x)+0{,}6'), p('Parabeln är nedåtvänd, så bollen är högst där.'))
    hojd = li(r'Högsta höjden \(h(10)\)', mt(r'h(10)=-0{,}04\cdot100'), mt(r'+0{,}80\cdot10+0{,}6'), mt(r'=-4+8+0{,}6=4{,}6'))
    rib = li(r'Höjden vid mållinjen: \(h(18)\)', mt(r'h(18)=-0{,}04\cdot324'), mt(r'+0{,}80\cdot18+0{,}6'),
             mt(r'=-12{,}96+14{,}4+0{,}6=2{,}04'), p(r'\(2{,}04\lt2{,}44\), så bollen går under ribban.'))
    return delf(g, ([topp, hojd], '4,6 m'), ([rib], 'Ja'))


def u_2_106(g):
    return en(
        [li(r'Nollställena 0 och 12 ger \(h(x)=ax(x-12)\)', p(r'Marken är \(x\)-axeln och öppningens kanter ligger i '
                                                              r'\(x=0\) och \(x=12\).')),
         li(r'Bestäm \(a\) med höjden 4,5 m i mitten, \(x=6\)', mt(r'a\cdot6\cdot(6-12)=4{,}5'), mt(r'-36a=4{,}5'),
            mt(r'a=-0{,}125')),
         li(r'Fordonets övre hörn: \(h(x)=3\)', mt(r'-0{,}125x(x-12)=3'), p(r'Multiplicera med \(-8\).'),
            mt(r'x^2-12x+24=0')),
         li(PQ, p(r'Här är \(p=-12\) och \(q=24\).'), mt(r'x=6\pm\sqrt{36-24}'), mt(r'x=6\pm\sqrt{12}')),
         li(r'Bredden är avståndet mellan lösningarna', mt(r'2\sqrt{12}\approx6{,}93'))],
        'Fordonet kan vara högst cirka 6,9 m brett.')


def u_2_120(g):
    return en(
        [li(r'Höjden 35 m: \(h(t)=35\)', mt(r'-5t^2+30t+10=35'), mt(r'-5t^2+30t-25=0'), p(r'Dela med \(-5\).'),
            mt(r't^2-6t+5=0')),
         li(PQ, p(r'Här är \(p=-6\) och \(q=5\).'), mt(r't=3\pm\sqrt{9-5}'), mt(r't=3\pm2'),
            p(r'Båda lösningarna, \(t=1\) och \(t=5\), är positiva: pjäsen passerar 35 m på väg upp och på väg ner.'))],
        'Efter 1 s och 5 s.')


def u_2_155(g):
    return en(
        [li(r'Arean: \(A(x)=x(18-3x)\)', p(r'Det övre högra hörnet är \((x,\ 18-3x)\).')),
         li(r'Nollställena \(x=0\) och \(x=6\) ger symmetrilinjen \(x=3\)', mt(r'18-3x=0'), mt(r'x=6'),
            mt(r'x=\frac{0+6}{2}=3'), p('Parabeln är nedåtvänd, så arean är störst där.')),
         li(r'Största arean \(A(3)\)', mt(r'y=18-3\cdot3=9'), mt(r'A(3)=3\cdot9=27'))],
        r'Största arean är \(3\cdot9=27\) areaenheter.')


def u_2_156(g):
    return en(
        [li(r'Sidorna är \(x\) och \(20-x\)', p('Halva omkretsen är 20 cm.'), mt(r'A(x)=x(20-x)')),
         li(r'Gränserna uppfyller \(x(20-x)=91\)', mt(r'20x-x^2=91'), mt(r'x^2-20x+91=0')),
         li(PQ, p(r'Här är \(p=-20\) och \(q=91\).'), mt(r'x=10\pm\sqrt{100-91}'), mt(r'x=10\pm3')),
         li(r'Arean är minst 91 cm² mellan \(x=7\) och \(x=13\)', p(r'\(A(x)\) är en nedåtvänd parabel.'))],
        r'\(7\le x\le13\) cm')


def u_2_162(g):
    return en(
        [li(r'Intäkten: \(I=pq\)', mt(r'I=p(500-2p)'), mt(r'=500p-2p^2')),
         li(r'Kostnaden med \(q=500-2p\)', mt(r'K=6000+50(500-2p)'), mt(r'=31\,000-100p')),
         li(r'Vinsten: \(V=I-K\)', mt(r'V(p)=-2p^2+600p-31\,000')),
         li(r'Bryt ut \(-2\): symmetrilinjen för \(p^2-300p\) är \(p=150\)', mt(r'V(p)=-2(p^2-300p)-31\,000'),
            p('Parabeln är nedåtvänd, så vinsten är störst där.')),
         li(r'Största vinsten \(V(150)\)', mt(r'V(150)=-2\cdot150^2'), mt(r'+600\cdot150-31\,000'),
            mt(r'=-45\,000+90\,000-31\,000'), mt(r'=14\,000'))],
        'Priset 150 kr ger maximal vinst 14 000 kr.')


def u_2_166(g):
    return en(
        [li(r'Gränspunkterna uppfyller \(h(x)=6\)', mt(r'-0{,}25x^2+2x+3=6'), mt(r'-0{,}25x^2+2x-3=0'),
            p(r'Multiplicera med \(-4\).'), mt(r'x^2-8x+12=0')),
         li(PQ, p(r'Här är \(p=-8\) och \(q=12\).'), mt(r'x=4\pm\sqrt{16-12}'), mt(r'x=4\pm2')),
         li(r'Parabeln är nedåtvänd: höjden är minst 6 m mellan \(x=2\) och \(x=6\)', mt(r'6-2=4'))],
        r'Bredden är \(6-2=4\) m.')


def u_2_253(g):
    return en(
        [li(r'Arean: \(A(x)=x(40-2x)\)', p(r'Djupet är \(x\) m, och sidan längs väggen är \(40-2x\) m.')),
         li(r'Nollställena 0 och 20 ger symmetrilinjen \(x=10\)', mt(r'x=\frac{0+20}{2}=10'),
            p(r'Utan villkoret vore arean störst när \(x=10\), men djupet måste vara minst 12 m.')),
         li(r'För \(x\gt10\) minskar arean', p(r'Parabeln är nedåtvänd. På det tillåtna intervallet \(12\le x\lt20\) '
                                             r'är arean därför störst när \(x=12\).')),
         li(r'Måtten och arean när \(x=12\)', mt(r'40-2\cdot12=16'), mt(r'A(12)=12\cdot16=192'))],
        'Djupet 12 m och sidan längs väggen 16 m ger den största arean 192 m².')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
