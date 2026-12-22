r"""Kvalitetslyft fas 5, Ma2c: randvinkel_medelpunkt, sjätte delen 3.500–3.2163 (21 uppgifter, 2026-12-22).

Förut:
- 3.500–3.516 hade facit som löpande text, med ⇔-kedjor och \quad. 3.500 hade också \quad i uppgiftstexten.
- Påfyllnaden 3.2029–3.2163 hade korta rubriker utan matematik, till exempel ”Randvinkelsatsen”, ”Lös”,
  ”Vinkelsumman” och ”Kommentar”. Det fanns ⇒-kedjor.

Nu:
- Satsen står i rubriken med uppgiftens vinklar, och varje räkning står på en egen rad.
- 3.500 får vinklarna som \((2x+10)^\circ\) i löpande text, som i 3.422.
- 3.501 och 3.2034 (Thales sats och Pythagoras sats) och 3.2032 och 3.2135 får facitfigurer.
- 3.516 prövas med motstående vinklar i fyrhörningen.

Det här är sista delen av området.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-randvinkel-f-2026-12-22.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, tt  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_thales, fig_kordafyrhorning  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'randvinkel_medelpunkt'
PHI_2X = 2 * math.degrees(math.atan(0.5))  # AC = 2·BC ger tan A = 1/2 och medelpunktsvinkeln BMC = 2A


def sidtexter(fig, texter):
    """Lägg till sidetiketter (x, y, text) sist i en figur från fig_thales."""
    return fig.replace('</svg>', ''.join(tt(x, y, s, 15, fill='#b45309', bold=True, italic=True, halo=True)
                                         for x, y, s in texter) + '</svg>')


def u_3_500(g):
    return enkel(
        [li(r'Motstående vinklar i en inskriven fyrhörning: \(\angle A+\angle C=180^\circ\)',
            p('Vinklarna står på bågar som tillsammans är hela cirkeln. Randvinklarna är hälften av '
              'medelpunktsvinklarna, och de är tillsammans \\(360^\\circ\\).')),
         li(r'Ekvationen \((2x+10)+(3x-30)=180\)', mt(r'5x-20=180'), mt(r'5x=200'), mt(r'x=40')),
         li(r'\(\angle B=x+40\) med \(x=40\)', mt(r'\angle B=80^\circ')),
         li(r'\(D\) står mitt emot \(B\): \(\angle D=180^\circ-\angle B\)', mt(r'\angle D=180^\circ-80^\circ'),
            mt(r'\angle D=100^\circ')),
         li(r'Pröva: \(\angle A=90^\circ\), \(\angle C=90^\circ\) och summan \(360^\circ\)',
            mt(r'90^\circ+80^\circ+90^\circ+100^\circ=360^\circ'))],
        r'\(\angle D=100^\circ\)',
        t=r'<p>Fyrhörningen \(ABCD\) är inskriven i en cirkel, så att alla fyra hörnen ligger på cirkeln. Vinklarna '
          r'är \(\angle A=(2x+10)^\circ\), \(\angle B=(x+40)^\circ\) och \(\angle C=(3x-30)^\circ\).</p>'
          r'<p>Bestäm vinkeln \(D\).</p>')


def u_3_501(g):
    fig = sidtexter(fig_thales(PHI_2X, label='Diametern AB = 10 cm, rät vinkel vid C, BC = x och AC = 2x'),
                    [(124, 80, '2x'), (241, 88, 'x'), (100, 146, '10')])
    return enkel(
        [li(r'Thales sats: \(\angle ACB=90^\circ\)', fig,
            p(r'\(AB\) är en diameter, så \(AB=2\cdot5=10\) cm och den är hypotenusa.')),
         li(r'Pythagoras sats med \(BC=x\) och \(AC=2x\)', mt(r'x^2+(2x)^2=10^2'), mt(r'5x^2=100'), mt(r'x^2=20')),
         li(r'Arean \(=\frac{BC\cdot AC}{2}\), eftersom kateterna är bas och höjd',
            mt(r'\text{Arean}=\frac{x\cdot2x}{2}=x^2'), mt(r'\text{Arean}=20\text{ cm}^2'),
            p(r'Man behöver inte räkna ut \(x=\sqrt{20}\).'))],
        '20 cm²')


def u_3_507(g):
    a = [li(r'\(OA=OB\) är radier, så \(\angle OBA=\angle OAB=22^\circ\)'),
         li(r'Vinkelsumman i triangeln \(OAB\): \(\angle AOB=180^\circ-2\cdot22^\circ\)', mt(r'\angle AOB=136^\circ')),
         li(r'Randvinkelsatsen: \(v=\frac12\cdot\angle AOB\)', mt(r'v=\frac{136^\circ}{2}'), mt(r'v=68^\circ'))]
    b = [li(r'\(OA=OB\) ger \(\angle OBA=\angle OAB=w\)'),
         li(r'Vinkelsumman i triangeln \(OAB\): \(\angle AOB=180^\circ-2w\)'),
         li(r'Randvinkelsatsen: \(v=\frac12\cdot\angle AOB\)', mt(r'v=\frac{180^\circ-2w}{2}'), mt(r'v=90^\circ-w'))]
    return delf(g, (a, r'\(v=68^\circ\).'),
                (b, r'\(\angle AOB=180^\circ-2w\), så \(v=\dfrac{180^\circ-2w}{2}=90^\circ-w\).'))


def u_3_511(g):
    return enkel(
        [li(r'\(OB=OC\) är radier, så triangeln \(OBC\) är likbent',
            p(r'Basvinklarna är lika stora: \(\angle OBC=\angle OCB=v\).')),
         li(r'\(u=\angle AOB\) är en yttervinkel till triangeln \(OBC\)',
            p(r'\(C\), \(O\) och \(A\) ligger på diametern \(CA\).')),
         li(r'Yttervinkelsatsen: \(u=\angle OBC+\angle OCB\)', mt(r'u=v+v'), mt(r'u=2v'))],
        r'\(u\) är en yttervinkel till triangeln \(OBC\), så \(u=v+v=2v\).')


def u_3_516(g):
    return enkel(
        [li(r'Thales sats: \(\angle ACB=90^\circ\)', p(r'\(AB\) är en diameter.')),
         li(r'Vinkelsumman i triangeln \(ABC\): \(y=180^\circ-90^\circ-70^\circ\)', mt(r'y=20^\circ')),
         li(r'Randvinkelsatsen: bågen \(AC\) genom \(D\) har medelpunktsvinkeln \(2\cdot70^\circ\)',
            p(r'Randvinkeln \(70^\circ\) vid \(B\) står på den bågen.'), mt(r'2\cdot70^\circ=140^\circ')),
         li(r'Den andra bågen \(AC\) går genom \(B\)', mt(r'360^\circ-140^\circ=220^\circ')),
         li(r'Randvinkelsatsen: \(x=\frac12\cdot220^\circ\)', p(r'\(x\) vid \(D\) står på bågen genom \(B\).'),
            mt(r'x=110^\circ')),
         li(r'Pröva: \(B\) och \(D\) står mitt emot varandra, så \(x+70^\circ=180^\circ\)')],
        r'\(x=110^\circ\), \(y=20^\circ\)')


def u_3_2029(g):
    return enkel(
        [li(r'Randvinkelsatsen: \(\angle ACB=\frac12\cdot\angle AOB\)', p(r'Båda vinklarna står på bågen \(AB\).'),
            mt(r'\angle ACB=\frac{130^\circ}{2}'), mt(r'\angle ACB=65^\circ'))],
        r'\(65^\circ\)')


def u_3_2030(g):
    return enkel(
        [li(r'Thales sats: \(\angle ACB=90^\circ\)', p(r'Vinkeln vid \(C\) står på diametern \(AB\).')),
         li(r'Vinkelsumman i triangeln \(ABC\): \(\angle CBA=180^\circ-90^\circ-35^\circ\)', mt(r'\angle CBA=55^\circ'))],
        r'\(55^\circ\)',
        ledtrad=r'Vilken vinkel har triangeln vid \(C\) när \(AB\) är en diameter?')


def u_3_2031(g):
    return enkel(
        [li(r'Randvinklar på samma båge: \(4x+2=6x-20\)', mt(r'22=2x'), mt(r'x=11')),
         li(r'Pröva: båda vinklarna blir \(46^\circ\)', mt(r'4\cdot11+2=46'), mt(r'6\cdot11-20=46'))],
        r'\(x=11\)',
        ledtrad=r'Vinklarna står på samma båge \(AB\). Vad betyder det?')


def u_3_2032(g):
    return enkel(
        [li(r'Motstående vinklar i en inskriven fyrhörning: \(\angle A+\angle C=180^\circ\)', fig_kordafyrhorning(),
            p(r'Vinklarna står på bågarna \(b\) och \(360^\circ-b\). Randvinklarna är hälften av dem, så summan är '
              r'\(180^\circ\).')),
         li(r'\(\angle C=180^\circ-\angle A\)', mt(r'\angle C=180^\circ-104^\circ'), mt(r'\angle C=76^\circ'))],
        r'\(76^\circ\)',
        ledtrad=r'Vilka bågar står vinklarna vid \(A\) och \(C\) på? Hur stor är summan av bågarna?')


def u_3_2033(g):
    return enkel(
        [li(r'\(OA=OB\) är radier, så \(\angle OBA=\angle OAB=32^\circ\)'),
         li(r'Vinkelsumman i triangeln \(OAB\): \(\angle AOB=180^\circ-2\cdot32^\circ\)', mt(r'\angle AOB=116^\circ')),
         li(r'Randvinkelsatsen: \(\angle ACB=\frac12\cdot\angle AOB\)', mt(r'\angle ACB=\frac{116^\circ}{2}'),
            mt(r'\angle ACB=58^\circ'))],
        r'\(58^\circ\)',
        ledtrad=r'Vilka sträckor i triangeln \(OAB\) är lika långa?')


def u_3_2034(g):
    fig = sidtexter(fig_thales(2 * math.degrees(math.asin(5 / 13)),
                               label='Halvcirkel med diametern 13 cm som hypotenusa, sidan 5 cm och rät vinkel vid C'),
                    [(244, 91, '5'), (129, 84, '?'), (100, 146, '13')])
    return enkel(
        [li(r'Thales sats: vinkeln mitt emot diametern är \(90^\circ\)', fig,
            p('Triangeln är rätvinklig, och diametern är hypotenusa.')),
         li(r'Pythagoras sats: \(5^2+b^2=13^2\)', mt(r'b^2=169-25'), mt(r'b^2=144'), mt(r'b=12'))],
        '12 cm')


def u_3_2131(g):
    return enkel(
        [li(r'Vinklarna vid \(P\) och \(Q\) står på bågen \(AB\)',
            p('Anna och Bo sitter på cirkeln och på samma sida om scenen, så båda vinklarna är randvinklar.')),
         li(r'Randvinklar på samma båge är lika stora: \(x=34^\circ\)')],
        r'\(34^\circ\)')


def u_3_2132(g):
    return enkel(
        [li(r'Ett steg mellan två siffror: \(\frac{360^\circ}{12}=30^\circ\)'),
         li(r'\(x\) står på bågen från 12 till 3', p('Bågen går inte förbi 5 och är tre steg lång.'),
            mt(r'3\cdot30^\circ=90^\circ')),
         li(r'Randvinkelsatsen: \(x=\frac12\cdot90^\circ\)', mt(r'x=45^\circ'))],
        r'\(45^\circ\)')


def u_3_2133(g):
    return enkel(
        [li(r'Motstående vinklar: \(\angle A+\angle C=180^\circ\)', mt(r'3x+2x+20^\circ=180^\circ'),
            mt(r'5x=160^\circ'), mt(r'x=32^\circ')),
         li(r'Pröva: \(96^\circ+84^\circ=180^\circ\)', p(r'\(3\cdot32^\circ=96^\circ\) och \(2\cdot32^\circ+20^\circ=84^\circ\).'))],
        r'\(x=32^\circ\)')


def u_3_2134(g):
    return enkel(
        [li(r'\(OA=OB\) är radier, så vinklarna vid \(A\) och \(B\) är lika stora',
            p(r'Triangeln \(OAB\) är likbent.')),
         li(r'Basvinklarna delar på \(180^\circ-110^\circ\)', mt(r'x=\frac{180^\circ-110^\circ}{2}'), mt(r'x=35^\circ'))],
        r'\(35^\circ\)',
        ledtrad=r'Vilka sidor i triangeln \(OAB\) är lika långa?')


def u_3_2135(g):
    return enkel(
        [li(r'Randvinkeln \(90^\circ\) står på en båge med medelpunktsvinkeln \(180^\circ\)',
            fig_thales(115, label='Vinkelhakens räta vinkel vid C på kanten. Benen skär kanten i A och B, och AB är en '
                                  'diameter genom M'),
            p('Randvinkelsatsen: medelpunktsvinkeln är dubbelt så stor som randvinkeln.')),
         li(r'Medelpunktsvinkeln \(180^\circ\) betyder att \(AB\) går genom \(M\)',
            p('Kordan mellan markeringarna är därför en diameter. Gör Lisa samma sak en gång till skär de två '
              'diametrarna varandra i medelpunkten.'))],
        'En rät randvinkel står alltid på en diameter.',
        ledtrad=r'Hur stor är medelpunktsvinkeln som hör till en randvinkel på \(90^\circ\)?')


def u_3_2136(g):
    return enkel(
        [li(r'Tangenten är vinkelrät mot radien: \(\angle OAP=\angle OBP=90^\circ\)'),
         li(r'Vinkelsumman i fyrhörningen \(OAPB\) är \(360^\circ\)', mt(r'x=360^\circ-90^\circ-90^\circ-50^\circ'),
            mt(r'x=130^\circ'))],
        r'\(130^\circ\)',
        ledtrad=r'Hur stor vinkel bildar en tangent med radien i tangeringspunkten? Använd vinkelsumman i fyrhörningen '
                r'\(OAPB\).')


def u_3_2137(g):
    return enkel(
        [li(r'\(\angle A\) och \(\angle BOC\) står på bågen \(BC\)'),
         li(r'Randvinkelsatsen: \(x=2\cdot\angle A\)', mt(r'x=2\cdot48^\circ'), mt(r'x=96^\circ'))],
        r'\(96^\circ\)',
        ledtrad=r'Vinkeln \(A\) och vinkeln \(BOC\) står på samma båge.')


def u_3_2138(g):
    return enkel(
        [li(r'Åtta lika stora bågar: \(\frac{360^\circ}{8}=45^\circ\)', p('Hörnen delar cirkeln i åtta lika bågar.')),
         li(r'\(\angle CAD\) står på bågen \(CD\)', p('Det är en av de åtta bågarna.')),
         li(r'Randvinkelsatsen: \(x=\frac12\cdot45^\circ\)', mt(r'x=22{,}5^\circ'))],
        r'\(22{,}5^\circ\)',
        ledtrad=r'Vilken båge står vinkeln \(CAD\) på? Hur stor är medelpunktsvinkeln för den?')


def u_3_2139(g):
    return enkel(
        [li(r'\(x\) och \(\angle AOB=146^\circ\) står på bågen \(AB\)',
            p(r'\(C\) ligger på kanten, så synvinkeln från \(C\) är en randvinkel.')),
         li(r'Randvinkelsatsen: \(x=\frac12\cdot\angle AOB\)', mt(r'x=\frac{146^\circ}{2}'), mt(r'x=73^\circ'))],
        r'\(73^\circ\)')


def u_3_2163(g):
    return enkel(
        [li(r'\(MA=MB=AB\), så triangeln \(ABM\) är liksidig',
            p(r'\(MA\) och \(MB\) är radier, och \(AB\) är lika lång som radien.'), mt(r'\angle AMB=60^\circ')),
         li(r'Randvinkelsatsen: \(v=\frac12\cdot\angle AMB\)', p(r'\(v\) står på samma båge \(AB\).'),
            mt(r'v=\frac{60^\circ}{2}'), mt(r'v=30^\circ')),
         li(r'Vinkeln \(70^\circ\) vid \(B\) behövs inte')],
        r'\(30^\circ\)',
        ledtrad=r'Rita radierna \(MA\) och \(MB\). Vilken sorts triangel blir \(ABM\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
