r"""Kvalitetslyft fas 5, Ma2c: sats och bevis, femte delen 3.2122–3.2168 (12 uppgifter, 2026-12-22).

Förut: påfyllnaden hade redan stegfacit, men med problem.
- Rubrikerna saknade matematik: ”Ett motexempel”, ”Slutsats”, ”Beviset”, ”Q ⇒ P” i vanlig text.
- Flera facit hade ”alltså”.
- 3.2129 och 3.2168 räknade med ⇒- och ⇔-kedjor på en rad.
- I 3.2130 stod det felaktiga beviset som en lång ⇒-kedja i uppgiftstexten.

Nu:
- Rubrikerna har uppgiftens matematik, till exempel ”Motexempel: \(2\) är ett jämnt primtal”, ”Bryt ut \(3\):
  \(3n+3=3(n+1)\)” och ”Pröva \(P\Rightarrow Q\): motexempel \(x=0\)”.
- Varje räkning står på en egen rad.
- Alternativen i 3.2123 och 3.2125 har inte längre ”alltså”. Det rätta svaret i 3.2125 är detsamma.
- I 3.2130 står bevisets steg på var sin rad i uppgiftstexten. Stegen är desamma, och alternativen hänvisar fortfarande
  till dem med ord.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-sats-bevis-e-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'sats_bevis'


def byt_t(g, *par):
    t = g['t']
    for gammal, ny in par:
        assert t.count(gammal) == 1, (g['id'], gammal)
        t = t.replace(gammal, ny)
    return t


def alt(g, *par):
    """Byt text i alternativens txt och kommentar. Varje gammal text ska finnas exakt en gång."""
    import json
    js = json.dumps(g['alternativ'], ensure_ascii=False)
    for gammal, ny in par:
        assert js.count(gammal) == 1, (g['id'], gammal)
        js = js.replace(gammal, ny)
    return json.loads(js)


def u_3_2122(g):
    return enkel(
        [li(r'Motexemplet ska vara ett primtal som inte är udda'),
         li(r'Motexempel: \(2\) är ett jämnt primtal',
            p('Talet 2 är bara delbart med 1 och sig självt, och det är jämnt. 9 och 15 är udda men inga primtal, och 1 '
              'är inget primtal.'))],
        '2')


def u_3_2123(g):
    return enkel(
        [li(r'Påståendet har formen \(A\Rightarrow B\). Det omvända är \(B\Rightarrow A\)',
            p(r'\(A\): det regnar. \(B\): gatan är blöt. Det omvända blir ”Om gatan är blöt, så regnar det”.')),
         li('Det omvända påståendet är inte säkert sant',
            p('Gatan kan till exempel vara blöt för att den har spolats.'))],
        'Om gatan är blöt, så regnar det.',
        alternativ=alt(g, ('Det är en ekvivalens, alltså båda', 'Det är en ekvivalens, det vill säga båda')))


def u_3_2124(g):
    return enkel(
        [li(r'Det omvända \(B\Rightarrow A\): ”Om diagonalerna är vinkelräta, så är fyrhörningen en romb”',
            p('Ett motexempel har vinkelräta diagonaler men är ingen romb.')),
         li(r'Motexempel: en drake med olika långa sidpar',
            p('En drake har vinkelräta diagonaler, men sidorna är två par olika långa. Den är ingen romb.'))],
        'En drake med olika långa sidpar.')


def u_3_2125(g):
    return enkel(
        [li(r'Lägg ihop \(n\), \(n+1\) och \(n+2\)', mt(r'n+(n+1)+(n+2)=3n+3')),
         li(r'Bryt ut \(3\): \(3n+3=3(n+1)\)',
            p(r'\(n+1\) är ett heltal, så summan är 3 gånger ett heltal. Den är delbar med 3 för varje \(n\).'))],
        r'\(3n+3=3(n+1)\), som är delbart med 3 för alla \(n\).',
        alternativ=alt(g, ('Summan är 3n + 3 = 3(n + 1), alltså delbar med 3 för alla n.',
                           'Summan är 3n + 3 = 3(n + 1), som är delbart med 3 för alla n.'),
                       ('Summan är 3n, alltså delbar med 3.', 'Summan är 3n, som är delbart med 3.')))


def u_3_2126(g):
    return enkel(
        [li(r'Två udda tal kan skrivas \(2m+1\) och \(2n+1\)',
            p(r'\(m\) och \(n\) är heltal. Kalla summan \(S\).')),
         li(r'Lägg ihop och bryt ut \(2\)', mt(r'S=(2m+1)+(2n+1)'), mt(r'S=2m+2n+2'), mt(r'S=2(m+n+1)'),
            p('Summan är 2 gånger ett heltal och därför jämn, för alla udda tal.'))],
        r'\((2m+1)+(2n+1)=2(m+n+1)\)')


def u_3_2127(g):
    return enkel(
        [li(r'Nödvändigt: kvadrat \(\Rightarrow\) fyra räta vinklar',
            p('Alla kvadrater har fyra räta vinklar. Utan räta vinklar kan fyrhörningen inte vara en kvadrat.')),
         li(r'Inte tillräckligt: motexempel en rektangel \(3\) cm gånger \(5\) cm',
            p('Den har fyra räta vinklar men är ingen kvadrat. Villkoret räcker inte.'))],
        'Nödvändigt men inte tillräckligt.')


def u_3_2128(g):
    return enkel(
        [li(r'Diagonalerna från ett hörn ger \(6-2=4\) trianglar',
            p('Från ett hörn går diagonaler till de tre hörn som inte är grannar.')),
         li(r'Varje triangel har vinkelsumman \(180^\circ\)', mt(r'4\cdot180^\circ=720^\circ'))],
        r'\(720^\circ\)')


def u_3_2129(g):
    return enkel(
        [li(r'\(A\Rightarrow B\) är sant precis när ”inte \(B\Rightarrow\) inte \(A\)” är sant',
            p(r'Det räcker att visa: om \(n\) är udda, så är \(n^2\) udda.')),
         li(r'Ett udda tal kan skrivas \(n=2k+1\)', mt(r'n^2=(2k+1)^2'), mt(r'n^2=4k^2+4k+1'),
            mt(r'n^2=2(2k^2+2k)+1'),
            p(r'\(n^2\) är udda. Då är också det ursprungliga påståendet bevisat.'))],
        r'Visa att om \(n\) är udda, så är \(n^2\) udda.',
        ledtrad=r'Det kan vara enklare att visa vad som händer när \(n\) är udda.')


def u_3_2130(g):
    return enkel(
        [li(r'Steget från \((a+b)(a-b)=b(a-b)\) till \(a+b=b\)', p(r'Där delar man båda leden med \(a-b\).')),
         li(r'Eftersom \(a=b\) är \(a-b=0\)', p('Man får inte dela med 0. Därför blir beviset fel i just det steget.'))],
        r'När båda leden delas med \(a-b\), som är 0.',
        t=byt_t(g, (r'<div class="facit-matte">\[a^2=ab\ \Rightarrow\ a^2-b^2=ab-b^2\ \Rightarrow\ (a+b)(a-b)=b(a-b)\ '
                    r'\Rightarrow\ a+b=b\ \Rightarrow\ 2b=b\ \Rightarrow\ 2=1\]</div>',
                    ''.join(f'<div class="facit-matte">\\[{r}\\]</div>' for r in
                            (r'a^2=ab', r'a^2-b^2=ab-b^2', r'(a+b)(a-b)=b(a-b)', r'a+b=b', r'2b=b', r'2=1')))),
        ledtrad=r'Vad är \(a-b\) när \(a=b\)?')


def u_3_2166(g):
    return enkel(
        [li(r'Varje påstående är sant, till exempel \(2\cdot180^\circ=360^\circ\)'),
         li(r'Kedjan börjar med \(360^\circ\), det som ska bevisas',
            p('Hugo utgår från slutsatsen och slutar med det man vet från början. Ett bevis ska gå åt andra hållet.')),
         li(r'Rätt ordning: diagonalen \(AC\) ger två trianglar',
            p(r'Varje triangel har vinkelsumman \(180^\circ\), så fyrhörningens vinkelsumma är \(2\cdot180^\circ=360^\circ\).'))],
        'Påståendena är sanna, men beviset utgår från det som ska bevisas.')


def u_3_2167(g):
    return enkel(
        [li(r'Pröva \(\Rightarrow\) med Pythagoras sats omvänd: \(a^2+b^2=c^2\)', mt(r'5^2+12^2=25+144'),
            mt(r'25+144=169=13^2'), p('Triangeln är rätvinklig, så pilen åt höger gäller.')),
         li(r'Pröva \(\Leftarrow\): motexempel med sidorna \(3\), \(4\) och \(5\)',
            p('Den triangeln är också rätvinklig men har andra sidor. Pilen åt vänster gäller inte.'))],
        r'\(\Rightarrow\)')


def u_3_2168(g):
    return enkel(
        [li(r'Pröva Ellas \(Q\Rightarrow P\) med \(x=5\)', mt(r'5^2=25'), mt(r'5\cdot5=25'), p('Den riktningen gäller.')),
         li(r'Lös \(x^2=5x\) genom att bryta ut \(x\)', mt(r'x^2-5x=0'), mt(r'x(x-5)=0'), mt(r'x=0\text{ eller }x=5')),
         li(r'Pröva Omars \(P\Rightarrow Q\): motexempel \(x=0\)',
            p(r'\(x=0\) uppfyller \(P\) men inte \(Q\). Den riktningen gäller inte.'))],
        'Ella har rätt.',
        ledtrad=r'Lös ekvationen \(x^2=5x\). Finns det någon lösning som inte är 5?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
