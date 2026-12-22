r"""Kvalitetslyft fas 5, Ma2c: sats och bevis, implikation och ekvivalens, första delen 3.11–3.207 (20 uppgifter, 2026-12-22).

Förut:
- Facit saknade rubriker.
- Tre facit (3.11, 3.21, 3.207) började med samma mallmening: ”Kontrollera riktningen i påståendet: en implikation
  behöver bara gälla åt ett håll, medan en ekvivalens måste gälla åt båda.”
- 3.11 svarade ”Påståendet är inte en ekvivalens”, fast frågan gällde om det omvända påståendet är sant.
- Ledtråden i 3.107 var svaret. Ledtrådarna i 3.40, 3.51, 3.105 och 3.124 hade x²=16 och liknande som vanlig text.
- I 3.194 var vinklarna uppdelade på lösa stycken.

Nu:
- Varje facit prövar riktningarna var för sig, med rubriker som ”Pröva \(A\Rightarrow B\)” och ”Motexempel:
  \(x=-4\)”. I det här området är ⇒ och ⇔ själva ämnet och står kvar. De används inte som räknepilar.
- Nya motexempelfigurer i facit:
  - en romb utan räta vinklar (3.11)
  - en likbent triangel som inte är liksidig (3.71)
  - en likbent parallelltrapets med lika långa diagonaler (3.136)
- Svarsraderna stämmer med frågan och med det rätta alternativet.
- I 3.105 står de två påståendena i löptext i stället för i en bred visning med \qquad.

Svaren är oförändrade.

Figurerna ritas med `tools/fas5_geo_hjalp.py`.

Kör: python3 tools/bygg-fas5-ma2-sats-bevis-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_likbent, fig_romb, fig_trapets_diagonaler  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'sats_bevis'


def byt_t(g, *par):
    t = g['t']
    for gammal, ny in par:
        assert t.count(gammal) == 1, (g['id'], gammal)
        t = t.replace(gammal, ny)
    return t


def u_3_11(g):
    return enkel(
        [li('Det omvända påståendet: ”Om en fyrhörning är en romb, så är den en kvadrat”'),
         li(r'Motexempel: en romb med vinklarna \(60^\circ\) och \(120^\circ\)', fig_romb(),
            p('Alla fyra sidor är lika långa, så ABCD är en romb. Vinklarna är inte räta, så den är ingen kvadrat.'))],
        'Nej. En romb behöver inte ha räta vinklar, så det omvända påståendet är falskt.')


def u_3_21(g):
    return enkel(
        [li(r'En kvadrat har fyra vinklar på \(90^\circ\)',
            p('En rektangel är en fyrhörning med fyra räta vinklar. Varje kvadrat uppfyller det kravet.'))],
        'Ja. Alla kvadrater är rektanglar.')


def u_3_40(g):
    return enkel(
        [li(r'Pröva \(x=4\Rightarrow x^2=16\)', mt(r'4^2=16'), p('Den riktningen gäller.')),
         li(r'Pröva \(x^2=16\Rightarrow x=4\): motexempel \(x=-4\)', mt(r'(-4)^2=16'),
            p(r'\(x^2=16\) gäller också för \(x=-4\), så den riktningen gäller inte.'))],
        r'Implikation: \(x=4\Rightarrow x^2=16\).',
        ledtrad=r'Pröva först om \(x=4\) alltid ger \(x^2=16\). Pröva sedan om \(x^2=16\) alltid ger \(x=4\).')


def u_3_51(g):
    return enkel(
        [li(r'\(x^2=a^2\) har lösningarna \(x=a\) och \(x=-a\)'),
         li(r'Ekvivalens kräver att \(-a\) och \(a\) är samma lösning', mt(r'-a=a'), mt(r'2a=0'), mt(r'a=0')),
         li(r'Pröva \(a=0\): båda påståendena blir \(x=0\)', p(r'\(x^2=0\) gäller exakt när \(x=0\).'))],
        r'\(a=0\)',
        ledtrad=r'Ekvationen \(x^2=a^2\) har i allmänhet två lösningar. Vilka?')


def u_3_71(g):
    return enkel(
        [li('Det omvända: ”Om en triangel är likbent, så är den liksidig”'),
         li(r'Motexempel: \(AC=BC\) men \(AB\) är längre',
            fig_likbent('', '', '', 'Likbent triangel ABC där AC och BC är lika långa men AB är längre'),
            p('Triangeln är likbent men inte liksidig.'))],
        'Det omvända påståendet är falskt.')


def u_3_72(g):
    return enkel(
        [li(r'Ali har prövat \(n=1, 2, 3, 4\) och \(5\)', mt(r'43,\ 47,\ 53,\ 61,\ 71'),
            p('Fem exempel visar bara att påståendet stämmer för just de talen.')),
         li(r'Motexempel: \(n=40\)', mt(r'40^2+40+41=1681'), mt(r'1681=41^2'),
            p('1681 är inget primtal, så påståendet är faktiskt falskt.'))],
        'Påståendet stämmer för de fem prövade talen, men är inte bevisat för alla positiva heltal.')


def u_3_83(g):
    return enkel(
        [li(r'Pröva \(\Rightarrow\): en rät vinkel lämnar \(90^\circ\) åt de andra två',
            mt(r'180^\circ-90^\circ=90^\circ')),
         li(r'Pröva \(\Leftarrow\): två vinklar med summan \(90^\circ\) lämnar \(90^\circ\) åt den tredje',
            mt(r'180^\circ-90^\circ=90^\circ'), p('Sambandet gäller åt båda hållen.'))],
        r'\(\Leftrightarrow\)')


def u_3_104(g):
    return enkel(
        [li(r'Pröva \(A\Rightarrow B\): ett tal större än \(4\) har en kvadrat större än \(16\)',
            p('Talet är positivt, och då växer kvadraten med talet. Den riktningen gäller.')),
         li(r'Pröva \(B\Rightarrow A\): motexempel \(x=-5\)', mt(r'(-5)^2=25\gt16'), mt(r'-5\not\gt4'),
            p('Ett motexempel räcker för att den riktningen ska vara falsk.'))],
        'Endast A ⇒ B är sann.')


def u_3_105(g):
    return enkel(
        [li(r'\(\sqrt a\) är reellt bara när \(a\ge0\)'),
         li(r'Om \(a\gt0\) har \(x^2=a\) två lösningar: \(x=\sqrt a\) och \(x=-\sqrt a\)',
            p(r'Påståendet \(x=\sqrt a\) beskriver bara den positiva. Då är påståendena inte ekvivalenta.')),
         li(r'Om \(a=0\) ger båda påståendena \(x=0\)', p('Då gäller sambandet åt båda hållen.'))],
        r'Endast \(a=0\).',
        t=byt_t(g, (r'påståendena</p><p>\[x^2=a\qquad\text{och}\qquad x=\sqrt a\]</p><p>är ekvivalenta',
                    r'påståendena \(x^2=a\) och \(x=\sqrt a\) är ekvivalenta')),
        ledtrad=r'För \(a\gt0\) har \(x^2=a\) två rötter. Hur många av dem beskriver \(x=\sqrt a\)?')


def u_3_106(g):
    return enkel(
        [li(r'Pröva \(A\Rightarrow B\): ett tal större än \(5\) är också större än \(2\)'),
         li(r'Pröva \(B\Rightarrow A\): motexempel \(x=3\)', mt(r'3\gt2'), mt(r'3\not\gt5'),
            p('Den omvända riktningen gäller inte.'))],
        'A medför B, men B medför inte A.')


def u_3_107(g):
    return enkel(
        [li(r'Ett tal som är delbart med \(6\) kan skrivas \(6k\)', mt(r'6k=3\cdot2k'),
            p(r'Eftersom \(2k\) är ett heltal, är talet delbart med 3.'))],
        'Sant.',
        ledtrad=r'Skriv ett tal som är delbart med 6 som \(6k\). Kan det skrivas som 3 gånger ett heltal?')


def u_3_117(g):
    return enkel(
        [li(r'Varje steg motiveras, till exempel med att vinkelsumman i en triangel är \(180^\circ\)',
            p('Stegen bygger på givna fakta, definitioner eller satser som redan är bevisade.')),
         li('Exempel och mätningar räcker inte',
            p('De kan ge stöd, men de visar inte att resultatet alltid gäller.'))],
        'Man utgår från givna fakta och kända satser och visar steg för steg varför slutsatsen följer.')


def u_3_118(g):
    return enkel(
        [li(r'Pröva \(x^2=9\Rightarrow x=3\) eller \(x=-3\)',
            p('3 och −3 är de enda tal som har kvadraten 9.')),
         li(r'Pröva åt andra hållet: \(3^2=9\) och \((-3)^2=9\)', p('Sambandet gäller åt båda hållen.'))],
        r'Påståendena är ekvivalenta: \(x^2=9\Leftrightarrow x=3\) eller \(x=-3\).')


def u_3_124(g):
    return enkel(
        [li(r'\(x=3\) ska vara den enda lösningen: en dubbelrot',
            p(r'Då ska vänsterledet vara \((x-3)^2\).'), mt(r'(x-3)^2=x^2-6x+9')),
         li(r'Jämför med \(x^2-6x+c\)', mt(r'c=9')),
         li(r'Pröva: \(x^2-6x+9=0\) gäller bara för \(x=3\)', mt(r'(x-3)^2=0'))],
        r'\(c=9\).',
        ledtrad=r'Ekvationen måste ha \(x=3\) som dubbelrot. Jämför med \((x-3)^2\).')


def u_3_125(g):
    return enkel(
        [li(r'Diagonalen \(AC\) delar fyrhörningen i trianglarna \(ABC\) och \(ACD\)',
            p('Vinklarna vid A och C delas i två delar, en i varje triangel.')),
         li(r'Varje triangel har vinkelsumman \(180^\circ\)',
            p('Trianglarnas vinklar bildar tillsammans fyrhörningens fyra vinklar.'),
            mt(r'180^\circ+180^\circ=360^\circ'))],
        r'Diagonalen delar fyrhörningen i två trianglar, så vinkelsumman är \(180^\circ+180^\circ=360^\circ\).')


def u_3_136(g):
    return enkel(
        [li('Adam vänder på en sann implikation',
            p('Att en rektangel har lika långa diagonaler betyder inte att alla fyrhörningar med lika långa diagonaler är '
              'rektanglar.')),
         li(r'Motexempel: en likbent parallelltrapets med \(AC=BD\)', fig_trapets_diagonaler(),
            p('Diagonalerna är lika långa, men vinklarna är inte räta. Fyrhörningen är ingen rektangel.'))],
        'Slutsatsen är inte korrekt. Implikationen är inte en ekvivalens.')


def u_3_137(g):
    return enkel(
        [li(r'Mätningen gäller en enda triangel med \(48^\circ\) och \(67^\circ\)',
            p('En sats handlar om alla trianglar av ett visst slag. Ett exempel visar inte att sambandet måste gälla för '
              'alla.')),
         li('Figuren kan stödja ett bevis', p('Men den ersätter inte motiveringen.'))],
        'Mätningarna visar bara vad som gäller för just den ritade triangeln.')


def u_3_194(g):
    return enkel(
        [li(r'Triangeln i figuren har vinklarna \(40^\circ\), \(60^\circ\) och \(80^\circ\)',
            p('Alla tre vinklarna är olika, så triangeln har inte två lika stora vinklar.')),
         li('Ett motexempel räcker', p('Påståendet gäller alla trianglar. En enda triangel där det inte stämmer gör det '
                                       'falskt.'))],
        r'Triangeln med vinklarna \(40^\circ\), \(60^\circ\) och \(80^\circ\) är ett motexempel. Ett motexempel räcker '
        'för att ett påstående om alla trianglar är falskt.')


def u_3_196(g):
    return enkel(
        [li(r'Satsen har formen \(A\Rightarrow B\): antagandet \(A\) står efter om',
            p('Antagandet är att triangeln är likbent. Slutsatsen, efter så, är att basvinklarna är lika stora.'))],
        'Triangeln är likbent.')


def u_3_207(g):
    return enkel(
        [li(r'Pröva \(x=3\Rightarrow 2x=6\)', mt(r'2\cdot3=6')),
         li(r'Pröva \(2x=6\Rightarrow x=3\): dela båda leden med \(2\)', mt(r'x=\frac{6}{2}=3'),
            p('Båda riktningarna gäller.'))],
        'Ja, det är en ekvivalens.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
