r"""Kvalitetslyft fas 5, Ma2c: sats och bevis, tredje delen 3.248–3.356 (18 uppgifter, 2026-12-22).

Förut:
- Facit saknade rubriker eller hade rubriker utan matematik.
- 3.281 hade en kedja med ⇔ som räknepil på en rad.
- 3.356 jämförde med \((-2)^3=-8\) på ett sätt som blandade ihop \(x^2=4\) och \(x^3=8\).
- Ledtrådarna i 3.281, 3.324, 3.348 och 3.356 hade matematik som vanlig text.

Nu:
- Varje facit prövar riktningen eller motexemplet i rubriken, till exempel ”Pröva \(Q\Rightarrow P\): motexempel
  \(x=3\)” och ”Motexempel: \(n=3\)”.
- I det här området är ⇒ och ⇔ själva ämnet och står kvar. De används inte som räknepilar.
- 3.281 löses genom att bryta ut \(x\).
- 3.356 jämför \(x^3=8\) med \(x^2=4\) och motiverar varför kuben bara har en reell lösning.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-sats-bevis-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'sats_bevis'


def u_3_248(g):
    return enkel(
        [li(r'Kalla vertikalvinklarna \(u\) och \(w\) och sidovinkeln mellan dem \(v\)',
            p('Vertikalvinklar bildas när två linjer skär varandra.')),
         li(r'Båda är sidovinklar till \(v\)', mt(r'u=180^\circ-v'), mt(r'w=180^\circ-v'),
            p(r'Därför är \(u=w\).'))],
        'Sant.')


def u_3_249(g):
    return enkel(
        [li('Det omvända: ”Om en fyrhörning är en parallellogram, så är den en romb”'),
         li(r'Motexempel: en parallellogram med sidorna \(3\) cm och \(5\) cm',
            p('Motstående sidor är parallella, men alla fyra sidor är inte lika långa. Den är ingen romb.'))],
        'Nej.')


def u_3_250(g):
    return enkel(
        [li(r'Pröva Noahs \(P\Rightarrow Q\)', mt(r'(-3)^2=9'), p('Den riktningen gäller.')),
         li(r'Pröva Lovas \(Q\Rightarrow P\): motexempel \(x=3\)', mt(r'3^2=9'),
            p(r'\(x=3\) uppfyller \(Q\) men inte \(P\). Den riktningen gäller inte.'))],
        'Noah har rätt.')


def u_3_251(g):
    return enkel(
        [li(r'Pröva \(\Rightarrow\): en liksidig triangel har tre lika stora vinklar',
            mt(r'180^\circ/3=60^\circ')),
         li(r'Pröva \(\Leftarrow\): tre vinklar på \(60^\circ\)',
            p('Lika stora vinklar står mot lika långa sidor, så alla sidor är lika långa. Sambandet gäller åt båda '
              'hållen.'))],
        r'\(\Leftrightarrow\)')


def u_3_252(g):
    return enkel(
        [li(r'Påståendet har formen \(A\Rightarrow B\): antagandet \(A\) står efter om',
            p('Antagandet är att heltalet är delbart med 4. Slutsatsen, efter så, är att det är jämnt.'))],
        'Att heltalet är delbart med 4.')


def u_3_277(g):
    return enkel(
        [li(r'\(A\Rightarrow B\) läses ”\(A\) medför \(B\)”',
            p(r'Om \(A\) gäller, så gäller också \(B\). Pilen pekar åt ett håll.'))],
        r'\(\Rightarrow\)')


def u_3_278(g):
    return enkel(
        [li(r'\(A\Leftrightarrow B\) läses ”\(A\) om och endast om \(B\)”',
            p(r'Både \(A\Rightarrow B\) och \(B\Rightarrow A\) gäller. Pilen pekar åt båda hållen.'))],
        r'\(\Leftrightarrow\)')


def u_3_279(g):
    return enkel(
        [li(r'Pröva \(n\) delbart med 4 \(\Rightarrow\) \(n\) jämnt', mt(r'n=4k=2\cdot2k'),
            p('Talet är 2 gånger ett heltal och därför jämnt.')),
         li(r'De andra påståendena har motexempel',
            p('6 är jämnt men inte delbart med 4. 5 är udda men inte delbart med 3. 1 är positivt men inte jämnt.'))],
        r'\(n\) delbart med 4 \(\Rightarrow\) \(n\) jämnt.')


def u_3_280(g):
    return enkel(
        [li(r'Kvadrera båda leden i \(x=5\)', mt(r'x^2=5^2=25'),
            p(r'Alltid när \(x=5\) är \(x^2=25\). Det omvända gäller inte, eftersom även \(x=-5\) ger 25.'))],
        r'\(x^2=25\)')


def u_3_281(g):
    return enkel(
        [li(r'Pröva \(x=4\Rightarrow x^2=4x\)', mt(r'4^2=16'), mt(r'4\cdot4=16')),
         li(r'Lös \(x^2=4x\) genom att bryta ut \(x\)', mt(r'x^2-4x=0'), mt(r'x(x-4)=0'), mt(r'x=0\text{ eller }x=4')),
         li(r'Motexempel: \(x=0\)', p(r'\(x=0\) uppfyller \(x^2=4x\) men inte \(x=4\).'))],
        'Nej.',
        ledtrad=r'Lös ekvationen \(x^2=4x\). Hur många lösningar har den?')


def u_3_300(g):
    return enkel(
        [li(r'Ett heltal som slutar på 0 kan skrivas \(10k\)', mt(r'10k=5\cdot2k'),
            p(r'Talet är 5 gånger heltalet \(2k\), så det är delbart med 5.'))],
        'Ja.')


def u_3_304(g):
    return enkel(
        [li(r'Påståendet ”för alla \(x\) gäller …” faller på ett enda undantag',
            p('Ett ”alla”-påstående säger att något gäller i varje fall. Ett fall där det inte gäller, ett motexempel, '
              'räcker för att visa att det är falskt.'))],
        'Ett motexempel.')


def u_3_324(g):
    return enkel(
        [li(r'Varje tal större än \(3\) är också större än \(1\)', mt(r'x\gt3\gt1'),
            p(r'Implikationen gäller därför för alla reella \(x\).'))],
        'Ja.',
        ledtrad=r'Tänk på vilka tal som uppfyller \(x\gt3\).')


def u_3_328(g):
    return enkel(
        [li(r'Motexempel: en rektangel med sidorna \(2\) cm och \(5\) cm',
            p('Den är en fyrhörning, men sidorna är inte lika långa.')),
         li('Varför räcker inte de andra förslagen?',
            p('Kvadrater har fyra lika långa sidor. Triangeln och cirkeln är inte fyrhörningar och säger därför inget om '
              'påståendet.'))],
        'En rektangel som inte är en kvadrat.')


def u_3_329(g):
    return enkel(
        [li(r'Motexempel: \(x=2\)', mt(r'2\gt1'), mt(r'2\not\gt3'),
            p('Talet 2 är större än 1 men inte större än 3, så Lisa har fel.')),
         li(r'Åt andra hållet gäller \(x\gt3\Rightarrow x\gt1\)')],
        'Nej.')


def u_3_348(g):
    return enkel(
        [li(r'Pröva \(n=1\) och \(n=2\)', mt(r'2^1+1=3'), mt(r'2^2+1=5'), p('Båda är primtal.')),
         li(r'Motexempel: \(n=3\)', mt(r'2^3+1=9'), mt(r'9=3\cdot3'),
            p('9 är inget primtal. Ett motexempel räcker för att påståendet är falskt.'))],
        r'\(n=3\)',
        ledtrad=r'Pröva \(n=1,\ 2,\ 3,\ \ldots\) tills uttrycket inte blir ett primtal.')


def u_3_352(g):
    return enkel(
        [li(r'Vinkelsumman i en triangel: \(A+B+C=180^\circ\)', mt(r'x+45^\circ+65^\circ=180^\circ')),
         li(r'Ta bort \(110^\circ\) från båda leden', mt(r'x=180^\circ-110^\circ'), mt(r'x=70^\circ'))],
        r'\(x=70^\circ\)',
        ledtrad=r'De tre inre vinklarna i en triangel har summan \(180^\circ\).')


def u_3_356(g):
    return enkel(
        [li(r'\(x=2\) ger \(2^3=8\)'),
         li(r'Kuben växer hela tiden med \(x\)',
            p(r'Om \(x\gt2\) är \(x^3\gt8\), och om \(x\lt2\) är \(x^3\lt8\). Inget annat reellt tal har kuben 8.')),
         li(r'Jämför med \(x^2=4\): där fungerar också \(x=-2\)', mt(r'(-2)^2=4'), mt(r'(-2)^3=-8'),
            p(r'Ett negativt tal har en negativ kub, så \(-2\) är ingen lösning till \(x^3=8\).'))],
        'Sant.',
        ledtrad=r'Vad blir \((-2)^3\)? Finns det något annat tal än 2 vars kub är 8?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
