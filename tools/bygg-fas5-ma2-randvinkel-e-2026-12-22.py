r"""Kvalitetslyft fas 5, Ma2c: randvinkel_medelpunkt, femte delen 3.414–3.425 (12 uppgifter, 2026-12-22).

Förut:
- Uppgifterna på nivå 3–5 hade facit som löpande text utan rubriker.
- Det fanns ⇒-kedjor, \quad, ”alltså” och kontrollrader i facit.
- Ledtrådarna hade beteckningar utan matematikläge.

Nu:
- Stegfacit där satsen står i rubriken: randvinkelsatsen, Thales sats, yttervinkelsatsen och motstående vinklar i en
  inskriven fyrhörning.
- Delkorten får egna delfacit. En senare del får räkna om en tidigare dels svar, men inte tvärtom.
- 3.419 b (spelaren i \(R\)) får en facitfigur med förlängningen till \(S\).
- 3.423 (Thales sats utan randvinkelsatsen) får en facitfigur med basvinklarna \(u\) och \(v\).

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-randvinkel-e-2026-12-22.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, svg, tt, linje, polygon  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import pkt, btext, prick, vbage, INK, BLA, ORA, GRO  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'randvinkel_medelpunkt'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def cirkel_svg(O, r):
    return f'<circle cx="{O[0]}" cy="{O[1]}" r="{r}" fill="#edf4f8" stroke="{INK}" stroke-width="2.2"/>'


def fig_mal():
    """Målet AB som korda, spelaren P på cirkeln och R innanför. AR förlängs till S på cirkeln."""
    O, r = (150, 125), 100
    A, B, P = pkt(*O, r, 242), pkt(*O, r, 298), pkt(*O, r, 105)  # bågen AB är 56°, så randvinklarna är 28°
    R = (174, 128)
    dx, dy = R[0] - A[0], R[1] - A[1]
    fx, fy = A[0] - O[0], A[1] - O[1]
    a, b, c = dx * dx + dy * dy, 2 * (fx * dx + fy * dy), fx * fx + fy * fy - r * r
    t = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    S = (A[0] + t * dx, A[1] + t * dy)
    d = [cirkel_svg(O, r), linje(*A, *B, INK, 4),
         linje(*P, *A, GRA2, 1.6), linje(*P, *B, GRA2, 1.6),
         linje(*A, *R, INK, 2.4), linje(*R, *S, INK, 2.2, '7 5'), linje(*B, *R, INK, 2.4), linje(*B, *S, INK, 2.4)]
    a1, a2, s = vbage(S, A, B, 30, GRO)
    d += [s, btext(*S, 50, a1, a2, '28°', GRO)]
    a1, a2, s = vbage(R, A, B, 22, ORA)
    d += [s]
    a1, a2, s = vbage(B, R, S, 40, BLA)
    d += [s]
    d += [prick(*A), prick(*B), prick(*P), prick(*R), prick(*S),
          tt(A[0] - 12, A[1] + 14, 'A', 16), tt(B[0] + 12, B[1] + 14, 'B', 16), tt(P[0] - 4, P[1] - 10, 'P', 16),
          tt(R[0] - 20, R[1] - 2, 'R', 16, fill=ORA, bold=True, halo=True), tt(S[0] + 6, S[1] - 10, 'S', 16),
          tt((A[0] + B[0]) / 2, A[1] + 38, 'mål', 14, halo=True)]
    return svg(300, 270, ''.join(d), 'Målet AB som korda i cirkeln. AR är förlängd till S på cirkeln. Vinkeln vid S är '
                                     '28 grader, vinkeln ARB är orange och vinkeln RBS blå')


GRA2 = '#9aa5b1'


def fig_thales_uv():
    O, r = (150, 126), 95
    A, B, C = pkt(*O, r, 180), pkt(*O, r, 0), pkt(*O, r, 118)
    d = [cirkel_svg(O, r), polygon([A, B, C], fill='#d9e8f5', stroke=INK, w=2.4),
         linje(*O, *C, INK, 2.4)]
    for V, P1, P2, rr, rt, farg, s in ((A, B, C, 34, 54, BLA, 'u'), (C, A, O, 18, 32, BLA, 'u'),
                                        (B, A, C, 34, 54, GRO, 'v'), (C, O, B, 22, 40, GRO, 'v')):
        a1, a2, sv = vbage(V, P1, P2, rr, farg)
        d += [sv, btext(*V, rt, a1, a2, s, farg)]
    d += [prick(*A), prick(*B), prick(*C), prick(*O), tt(A[0] - 14, A[1] + 5, 'A', 16), tt(B[0] + 14, B[1] + 5, 'B', 16),
          tt(*pkt(*O, r + 16, 118), 'C', 16), tt(O[0], O[1] + 20, 'M', 15)]
    return svg(300, 245, ''.join(d), 'Diametern AB och radien MC. Basvinklarna u i triangeln AMC och v i triangeln BMC')


def u_3_414(g):
    return enkel(
        [li(r'Randvinkeln vid \(C\) står på den större bågen \(AB\)',
            p(r'Det är bågen som inte går genom \(C\). Vinkeln \(110^\circ\) hör till den mindre bågen.')),
         li(r'Medelpunktsvinkeln för den större bågen: \(360^\circ-110^\circ\)', mt(r'360^\circ-110^\circ=250^\circ')),
         li(r'Randvinkelsatsen: \(x=\frac12\cdot250^\circ\)', mt(r'x=125^\circ')),
         li(r'Pröva: \(x\gt90^\circ\) stämmer med den trubbiga vinkeln i figuren',
            p(r'Svaret \(55^\circ\) hade hört till fel båge.'))],
        r'\(x=125^\circ\)',
        ledtrad=r'Vilken båge \(AB\) står randvinkeln vid \(C\) på? Det är bågen som inte går genom \(C\).')


def u_3_415(g):
    sats = p(r'De två vinklarna står på bågar som tillsammans är hela cirkeln. Enligt randvinkelsatsen är summan '
             r'hälften av \(360^\circ\).')
    a = [li(r'Motstående vinklar i en inskriven fyrhörning: \(\angle A+\angle C=180^\circ\)', sats),
         li(r'\(C\) står mitt emot \(A\)', mt(r'x=180^\circ-72^\circ'), mt(r'x=108^\circ'))]
    b = [li(r'Motstående vinklar i en inskriven fyrhörning: \(\angle B+\angle D=180^\circ\)', sats),
         li(r'\(D\) står mitt emot \(B\)', mt(r'y=180^\circ-95^\circ'), mt(r'y=85^\circ')),
         li(r'Pröva: vinkelsumman i en fyrhörning är \(360^\circ\)', mt(r'72^\circ+95^\circ+108^\circ+85^\circ=360^\circ'))]
    return delf(g, (a, r'\(x=108^\circ\)', r'Vilken vinkel står mitt emot \(\angle C\)?'),
                (b, r'\(y=85^\circ\)', r'Vilken vinkel står mitt emot \(\angle D\)?'))


def u_3_416(g):
    return enkel(
        [li(r'\(MA=MB\) är radier, så \(\angle MBA=\angle MAB=22^\circ\)', p(r'Triangeln \(AMB\) är likbent.')),
         li(r'Vinkelsumman i triangeln \(AMB\): \(\angle AMB=180^\circ-2\cdot22^\circ\)', mt(r'\angle AMB=136^\circ')),
         li(r'Randvinkelsatsen: \(x=\frac12\cdot\angle AMB\)', p(r'\(x\) står på samma båge \(AB\) som \(136^\circ\).'),
            mt(r'x=\frac{136^\circ}{2}'), mt(r'x=68^\circ'))],
        r'\(x=68^\circ\)',
        ledtrad=r'Vad vet du om sträckorna \(MA\) och \(MB\)? Vilken sorts triangel är \(AMB\)?')


def u_3_417(g):
    a = [li(r'Randvinklar på samma båge: \(3x+10=5x-22\)', mt(r'32=2x'), mt(r'x=16'))]
    b = [li(r'Randvinkeln med \(x=16\): \(\angle ACB=3\cdot16+10\)', mt(r'\angle ACB=58^\circ'),
            p(r'Den andra vinkeln ger samma värde, \(5\cdot16-22=58\).')),
         li(r'Randvinkelsatsen: \(\angle AMB=2\cdot\angle ACB\)', mt(r'\angle AMB=2\cdot58^\circ'),
            mt(r'\angle AMB=116^\circ'))]
    return delf(g, (a, r'\(x=16\)', 'Vad gäller för två randvinklar som står på samma båge?'),
                (b, r'\(\angle AMB=116^\circ\)', 'Jämför en randvinkel och en medelpunktsvinkel som står på samma båge.'))


def u_3_418(g):
    thales = [li(r'Thales sats: \(\angle ACB=90^\circ\)', p(r'Vinkeln vid \(C\) står på diametern \(AB\).')),
              li(r'Vinkelsumman i triangeln \(ABC\): \(\angle ABC=180^\circ-90^\circ-36^\circ\)',
                 mt(r'\angle ABC=54^\circ'))]
    b = thales + [li(r'\(\angle ADC\) och \(\angle ABC\) står på bågen \(AC\)',
                     p(r'Det är bågen som inte går genom \(B\) och \(D\). Randvinklar på samma båge är lika stora.'),
                     mt(r'\angle ADC=\angle ABC=54^\circ'))]
    return delfl(g, (thales, r'\(54^\circ\)', r'Hur stor är vinkeln vid \(C\) när \(AB\) är en diameter?'),
                 (b, r'\(54^\circ\)', r'Bestäm först \(\angle ABC\). Står \(\angle ADC\) på samma båge?'),
                 ledtrad=r'<p>a) Hur stor är vinkeln vid \(C\) när \(AB\) är en diameter?</p><p>b) Vilken båge står '
                         r'\(\angle ADC\) på? Finns det en annan randvinkel på samma båge?</p>')


def u_3_419(g):
    a = [li(r'\(\angle APB\) och \(\angle AQB\) står på bågen \(AB\)',
            p(r'\(P\) och \(Q\) ligger på samma cirkelbåge, så båda vinklarna är randvinklar på bågen \(AB\).'),
            mt(r'\angle AQB=\angle APB=28^\circ'))]
    b = [li(r'Förläng \(AR\) till punkten \(S\) på cirkeln', fig_mal(),
            p(r'\(S\) ligger på samma båge som \(P\), så \(\angle ASB=28^\circ\).')),
         li(r'\(\angle ARB\) är en yttervinkel till triangeln \(RSB\)',
            p(r'\(A\), \(R\) och \(S\) ligger på en rät linje.')),
         li(r'Yttervinkelsatsen: \(\angle ARB=\angle RSB+\angle RBS\)', mt(r'\angle ARB=28^\circ+\angle RBS')),
         li(r'\(\angle RBS\gt0^\circ\), så \(\angle ARB\gt28^\circ\)',
            p(r'Spelaren i \(R\) ser målet under en större vinkel.'))]
    return delfl(g, (a, r'\(28^\circ\)', r'Står vinkeln vid \(Q\) på samma båge som vinkeln vid \(P\)?'),
                 (b, r'\(\angle ARB=28^\circ+\angle RBS\) och \(\angle RBS\gt0^\circ\), så vinkeln är större än '
                     r'\(28^\circ\).',
                  r'Förläng \(AR\) tills den når cirkeln. Använd yttervinkelsatsen i den triangel som bildas.'),
                 ledtrad=r'<p>a) Står vinkeln vid \(Q\) på samma båge som vinkeln vid \(P\)?</p><p>b) Förläng \(AR\) '
                         r'tills den når cirkeln. Använd yttervinkelsatsen i den triangel som bildas.</p>')


def u_3_420(g):
    bage = li(r'Fem lika långa sidor ger fem lika stora bågar', mt(r'\frac{360^\circ}{5}=72^\circ'))
    a = [bage, li(r'\(\angle AMB\) är medelpunktsvinkeln på bågen \(AB\)', mt(r'\angle AMB=72^\circ'))]
    b = [bage, li(r'\(\angle CAD\) står på bågen \(CD\)', p(r'Bågen \(CD\) har medelpunktsvinkeln \(72^\circ\).')),
         li(r'Randvinkelsatsen: \(\angle CAD=\frac12\cdot72^\circ\)', mt(r'\angle CAD=36^\circ'))]
    c = [bage, li(r'\(\angle BAE\) står på bågarna \(BC\), \(CD\) och \(DE\)',
                  p(r'Det är bågen från \(B\) till \(E\) som inte går genom \(A\).'), mt(r'3\cdot72^\circ=216^\circ')),
         li(r'Randvinkelsatsen: \(\angle BAE=\frac12\cdot216^\circ\)', mt(r'\angle BAE=108^\circ')),
         li(r'Pröva: vinkelsumman i en femhörning är \(540^\circ\)', mt(r'\frac{540^\circ}{5}=108^\circ'))]
    return delfl(g, (a, r'\(72^\circ\)', 'Hur många lika stora bågar delas cirkeln i?'),
                 (b, r'\(36^\circ\)', r'Vilken båge står \(\angle CAD\) på, och hur stor medelpunktsvinkel motsvarar '
                                      r'den?'),
                 (c, r'\(108^\circ\)', r'Vilka bågar ligger mellan \(B\) och \(E\) på den sida som inte innehåller '
                                       r'\(A\)?'),
                 ledtrad=r'<p>a) Hur många lika stora bågar delas cirkeln i?</p><p>b) Vilken båge står \(\angle CAD\) '
                         r'på?</p><p>c) Vilka bågar ligger mellan \(B\) och \(E\) på den sida som inte innehåller '
                         r'\(A\)?</p>')


def u_3_421(g):
    return enkel(
        [li(r'\(MA=MB\) är radier, så triangeln \(ABM\) är likbent',
            p(r'Basvinklarna är lika stora: \(\angle MAB=\angle MBA=v\).')),
         li(r'\(w=\angle AMC\) är en yttervinkel till triangeln \(ABM\)',
            p(r'\(B\), \(M\) och \(C\) ligger på en rät linje, eftersom \(BC\) är en diameter.')),
         li(r'Yttervinkelsatsen: \(w=\angle MAB+\angle MBA\)', mt(r'w=v+v'), mt(r'w=2v')),
         li(r'Det här är randvinkelsatsen när ett vinkelben går genom \(M\)',
            p('Övriga fall visas genom att dra diametern från randvinkelns spets och använda det här fallet två '
              'gånger.'))],
        r'\(w\) är en yttervinkel till triangeln \(ABM\), så \(w=v+v=2v\).',
        ledtrad=r'Vilka sträckor i figuren är radier? Vilken sorts triangel är \(ABM\)? Vilken sats handlar om en '
                'yttervinkel till en triangel?')


def u_3_422(g):
    xsteg = li(r'Motstående vinklar: \(\angle A+\angle C=180^\circ\)', mt(r'(2x+10)+(3x-5)=180'), mt(r'5x+5=180'),
               mt(r'5x=175'), mt(r'x=35'))
    b = [xsteg, li(r'\(\angle B=x+60\) med \(x=35\)', mt(r'\angle B=95^\circ')),
         li(r'\(D\) står mitt emot \(B\): \(\angle D=180^\circ-\angle B\)', mt(r'\angle D=180^\circ-95^\circ'),
            mt(r'\angle D=85^\circ')),
         li(r'Pröva: \(\angle A=80^\circ\), \(\angle C=100^\circ\) och summan \(360^\circ\)',
            mt(r'80^\circ+95^\circ+100^\circ+85^\circ=360^\circ'))]
    return delf(g, ([xsteg], r'\(x=35\)', 'Vilka av vinklarna står mitt emot varandra?'),
                (b, r'\(\angle D=85^\circ\)', r'Bestäm \(x\) först. Vilken vinkel står mitt emot \(D\)?'))


def u_3_423(g):
    return enkel(
        [li(r'\(MA=MB=MC\) är radier', fig_thales_uv(),
            p(r'Trianglarna \(AMC\) och \(BMC\) är därför likbenta.')),
         li(r'Basvinklarna: \(\angle MAC=\angle MCA=u\) och \(\angle MBC=\angle MCB=v\)',
            p(r'Vinkeln vid \(C\) i den stora triangeln är \(\angle ACB=u+v\).')),
         li(r'Vinkelsumman i triangeln \(ABC\): \(u+v+(u+v)=180^\circ\)', mt(r'2(u+v)=180^\circ'), mt(r'u+v=90^\circ')),
         li(r'\(\angle ACB=u+v=90^\circ\), vilket är Thales sats')],
        r'Vinkelsumman ger \(2(u+v)=180^\circ\), så \(\angle ACB=u+v=90^\circ\).',
        ledtrad=r'Sträckan \(MC\) delar triangeln \(ABC\) i två trianglar. Vilken sorts trianglar är de? Inför namn på '
                r'basvinklarna och använd vinkelsumman i \(ABC\).')


def u_3_424(g):
    return enkel(
        [li(r'\(\angle DBC\) och \(\angle DAC\) står på bågen \(DC\)', mt(r'\angle DBC=25^\circ')),
         li(r'\(\angle ACB\) och \(\angle ADB\) står på bågen \(AB\)', mt(r'\angle ACB=35^\circ')),
         li(r'\(x=\angle APB\) är en yttervinkel till triangeln \(BPC\)',
            p(r'\(A\), \(P\) och \(C\) ligger på kordan \(AC\).')),
         li(r'Yttervinkelsatsen: \(x=\angle PBC+\angle PCB\)', mt(r'x=25^\circ+35^\circ'), mt(r'x=60^\circ'))],
        r'\(x=60^\circ\)')


def u_3_425(g):
    steg = li(r'Ett steg mellan två siffror: \(\frac{360^\circ}{12}=30^\circ\)')
    a = [steg, li(r'\(x\) vid 7 står på bågen från 12 till 3', p('Bågen går inte genom 7 och är tre steg lång.'),
                  mt(r'3\cdot30^\circ=90^\circ')),
         li(r'Randvinkelsatsen: \(x=\frac12\cdot90^\circ\)', mt(r'x=45^\circ'))]
    b = [steg, li(r'\(y\) vid 1 står på bågen från 3 till 12 som inte går genom 1',
                  p('Bågen går via 4, 5, …, 11 och är nio steg lång.'), mt(r'9\cdot30^\circ=270^\circ')),
         li(r'Randvinkelsatsen: \(y=\frac12\cdot270^\circ\)', mt(r'y=135^\circ')),
         li(r'Pröva: \(x\) och \(y\) står mitt emot varandra i fyrhörningen', mt(r'45^\circ+135^\circ=180^\circ'))]
    return delfl(g, (a, r'\(x=45^\circ\)', 'Hur stor medelpunktsvinkel motsvarar ett steg mellan två siffror?'),
                 (b, r'\(y=135^\circ\)', r'Går den båge som \(y\) står på genom 1? Räkna stegen på den andra sidan av '
                                         r'cirkeln.'),
                 ledtrad=r'<p>a) Hur stor medelpunktsvinkel motsvarar ett steg mellan två siffror? Vilken båge står '
                         r'\(x\) på?</p><p>b) Går den båge som \(y\) står på genom 1? Räkna stegen på den andra '
                         r'sidan.</p>')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
