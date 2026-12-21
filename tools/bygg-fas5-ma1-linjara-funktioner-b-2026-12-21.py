r"""Kvalitetslyft fas 5, Ma1: linjara_funktioner, andra delen 2.409–2.764 och 8.10 (19 uppgifter, 2026-12-21).

Facit utan rubriker (2.438, 2.439, 2.474–2.479) och med ”Nyckelidé:”, ”Steg 1:” och ”Slutsats:” är nu steglistor
enligt agent/FACITMALL.md. 2.474–2.479 hade gemensamma ledtrådar och får egna. Huvudledtråden i 2.441 och 2.442 var en
kopia av delkort a) och byggs nu av delkortens ledtrådar. 2.764 skrev ”en elev” och använde b i stället för m.
Formler i löptext är satta som matematik. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-linjara-funktioner-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, al  # noqa: E402
from fas5_hjalp import enkel, delf, lt_delar, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'linjara_funktioner'
KFORMEL = r'\(k=\dfrac{\Delta y}{\Delta x}\)'


def byt_t(g, *par):
    t = g['t']
    for o, n in par:
        assert t.count(o) == 1, (g.get('id'), o)
        t = t.replace(o, n)
    return t


# ---------------------------------------------------------------- tolka talen i en formel

def u_2_409(g):
    return enkel([
        li(r'12 står framför \(x\): det är priset per timme',
           p(r'För varje timme du hyr cykeln tillkommer 12 kr.')),
        li(r'Om du lämnar tillbaka cykeln direkt är \(x=0\)', mt(r'y=75+12\cdot0=75'),
           p('De 75 kronorna betalar du alltså en gång, hur länge du än hyr cykeln.')),
    ], '75 kr är en fast startavgift.',
        ledtrad=r'Vad kostar hyran om du lämnar tillbaka cykeln direkt, alltså när \(x=0\)?',
        t=byt_t(g, ('Du hyr en cykel i x timmar. Priset y kr är',
                    r'Du hyr en cykel i \(x\) timmar. Priset \(y\) kr är')))


def u_2_437(g):
    return enkel([
        li(r'90 står framför \(x\), alltså antalet timmar', p('Varje timme kostar 90 kr. De 250 kr betalas bara en gång.')),
        li('Kontroll: jämför priset för 1 och 2 timmar', mt(r'y=250+90\cdot1=340'), mt(r'y=250+90\cdot2=430'),
           p(r'Den extra timmen kostar \(430-340=90\) kr.')),
    ], '90 kr per timme.',
        t=byt_t(g, ('Det kostar y kr att hyra en släpvagn i x timmar.',
                    r'Det kostar \(y\) kr att hyra en släpvagn i \(x\) timmar.')))


def u_2_438(g):
    return enkel([
        li(r'Tom tank betyder att vattennivån är 0 cm', mt(r'h(t)=0'), mt(r'180-15t=0')),
        li('Nivån sjunker 15 cm per minut från 180 cm', mt(r'15t=180'), mt(r't=\dfrac{180}{15}=12')),
        li('Kontroll: nivån efter 12 minuter', mt(r'h(12)=180-15\cdot12=0')),
    ], 'Efter 12 minuter.')


def u_2_439(g):
    return enkel([
        li(r'Kalla modellerna \(y=k_1x+m\) och \(y=k_2x+m\)',
           p(r'De har samma \(m\) men olika lutning, så \(k_1\neq k_2\).')),
        li(r'Graferna skär varandra där modellerna ger samma \(y\)',
           mt(r'k_1x+m=k_2x+m'), mt(r'k_1x=k_2x'), mt(r'(k_1-k_2)x=0')),
        li(r'\(k_1-k_2\) är inte noll, så \(x\) måste vara 0',
           p(r'Linjerna möts bara i \((0,m)\) på \(y\)-axeln. Två olika räta linjer kan inte skära varandra mer '
             'än en gång.')),
    ], r'Nej. Graferna skär varandra bara i \((0,m)\), alltså vid \(x=0\).')


def u_2_440(g):
    return enkel([
        li(r'Från början har det gått 0 minuter, alltså \(x=0\)', mt(r'y=300+250\cdot0=300'),
           p('Talet 250 är hur många liter som rinner in varje minut.')),
    ], '300 liter.',
        t=byt_t(g, ('Efter x minuter finns y liter', r'Efter \(x\) minuter finns \(y\) liter')))


def u_2_441(g):
    return sla_ihop(delf(g, (
        [li('Arbetet kostar 480 kr för varje timme', mt(r'480\cdot x=480x')),
         li('Lägg till 600 kr för resan, som betalas en gång', mt(r'y=480x+600'))],
        r'\(y=480x+600\)'), (
        [li('600 kr går till resan', mt(r'4\,000-600=3\,400'), p('Det finns 3 400 kr kvar till arbetet.')),
         li('Hur många gånger ryms 480 kr i 3 400 kr?', mt(r'\dfrac{3\,400}{480}\approx7{,}08')),
         li('Bara hela timmar räknas', mt(r'7\cdot480=3\,360'), mt(r'8\cdot480=3\,840'),
            p('Pengarna räcker till 7 timmar men inte till 8.'))],
        '7 hela timmar.')),
        lt_delar(g))


def u_2_442(g):
    return delf(g, (
        [li(r'Elanvändningen är noll när \(y=0\)', mt(r'4200-85x=0')),
         li('85 kWh mindre varje månad: hur många månader tar det att nå 0?', mt(r'85x=4200'),
            mt(r'x=\dfrac{4200}{85}\approx49{,}4'))],
        'Efter ungefär 49,4 månader.',
        r'Elanvändningen är noll när \(y=0\). Vilket \(x\) ger det?'), (
        [li(r'Tiden räknas från starten', mt(r'x\ge0')),
         li('Elanvändningen får inte bli negativ', mt(r'4200-85x\ge0'), mt(r'85x\le4200'),
            mt(r'x\le\dfrac{4200}{85}\approx49{,}4'))],
        r'\(0\le x\le\dfrac{4200}{85}\), alltså från starten till ungefär 49,4 månader.'), (
        [li('Formeln räknar med samma minskning varje månad',
            p('Enligt formeln minskar elanvändningen med 85 kWh varje månad, ända tills den är noll.')),
         li('Elanvändningen kan inte minska hur länge som helst',
            p('Belysning, datorer och maskiner som måste vara i gång gör att företaget alltid använder en del el. '
              'När de enkla åtgärderna är gjorda blir det svårare att spara ännu mer.'))],
        r'Nej. Att \(y\) inte är negativt betyder bara att formeln ger ett möjligt tal. Minskningen avtar '
        'troligen långt innan elanvändningen når noll.'))


# ---------------------------------------------------------------- k och m ur formel

def u_2_474(g):
    return enkel([
        li(r'Jämför \(y=-3x+5\) med \(y=kx+m\)', p(r'\(k\) är talet framför \(x\) och \(m\) är termen utan \(x\).')),
        li(r'Talet framför \(x\) är \(-3\)', p('Minustecknet hör till talet.'), mt(r'k=-3')),
        li(r'Termen utan \(x\) är 5', mt(r'm=5')),
    ], r'\(k=-3\) och \(m=5\)',
        ledtrad=r'Vilket tal står framför \(x\), och vilket tal står ensamt?')


def u_2_475(g):
    return enkel([
        li(r'Jämför \(y=0{,}5x-2\) med \(y=kx+m\)', mt(r'k=0{,}5')),
        li(r'\(-2\) är samma sak som \(+(-2)\)', p(r'Minustecknet hör till termen utan \(x\).'), mt(r'm=-2')),
    ], r'\(k=0{,}5\) och \(m=-2\)',
        ledtrad=r'Vilket tecken har termen utan \(x\)?')


def u_2_476(g):
    return enkel([
        li(r'Skriv \(y=4x\) som \(y=4x+0\)', p(r'Det står ingen term utan \(x\), så den är 0.')),
        li(r'Jämför med \(y=kx+m\)', mt(r'k=4'), mt(r'm=0')),
        li(r'Kontroll: linjen går genom origo', mt(r'y=4\cdot0=0')),
    ], r'\(k=4\) och \(m=0\)',
        ledtrad=r'Skriv formeln som \(y=4x+\ldots\). Vilket tal saknas på den tomma platsen?')


# ---------------------------------------------------------------- k och m ur graf

def u_2_477(g):
    return enkel([
        li(r'Linjen skär \(y\)-axeln i \((0,-1)\)', p(r'\(m\) är \(y\)-värdet där linjen skär \(y\)-axeln.'),
           mt(r'm=-1')),
        li(r'Från \((0,-1)\) till \((2,3)\): två steg åt höger och fyra steg uppåt',
           p('Lutningen: ' + KFORMEL), mt(r'k=\dfrac{4}{2}=2')),
    ], r'\(k=2\) och \(m=-1\)',
        ledtrad=r'Följ linjen mellan de två markerade punkterna. Hur långt går du åt höger, och hur långt uppåt?')


def u_2_478(g):
    return enkel([
        li(r'Linjen skär \(y\)-axeln i \((0,3)\)', mt(r'm=3')),
        li(r'Från \((0,3)\) till \((2,1)\): två steg åt höger och två steg nedåt',
           p(r'Linjen lutar nedåt, så \(\Delta y\) är negativ. Lutningen: ' + KFORMEL),
           mt(r'k=\dfrac{-2}{2}=-1')),
    ], r'\(k=-1\) och \(m=3\)',
        ledtrad=r'Linjen går nedåt åt höger. Vilket tecken får då \(k\)?')


def u_2_479(g):
    return enkel([
        li(r'Linjen skär \(y\)-axeln i \((0,2)\)', mt(r'm=2')),
        li(r'Från \((0,2)\) till \((2,3)\): två steg åt höger och ett steg uppåt',
           p('Lutningen: ' + KFORMEL), mt(r'k=\dfrac{1}{2}=0{,}5')),
        li(r'Kontroll: linjen når \(x\)-axeln vid \(x=-4\)', mt(r'0{,}5\cdot(-4)+2=0')),
    ], r'\(k=0{,}5\) och \(m=2\)',
        ledtrad=r'Linjen stiger mindre än en ruta per steg åt höger. Gå två steg åt höger i stället.')


def u_8_10(g):
    return enkel([
        li('De 90 kronorna betalas varje månad, hur mycket du än surfar',
           p(r'Det är den fasta kostnaden. Den finns även när \(x=0\).')),
        li('Varje extra gigabyte kostar 12 kr', mt(r'12\cdot x=12x'), p('Det är den rörliga kostnaden.')),
        li('Fast kostnad plus rörlig kostnad', mt(r'K=90+12x')),
    ], r'\(K=90+12x\)',
        ledtrad=r'Vilken kostnad finns även när \(x\) är noll?')


def u_2_754(g):
    return enkel([
        li(r'Läs av lutningen mellan \((0,4)\) och \((2,3)\)',
           p('Två steg åt höger och ett steg nedåt. Lutningen: ' + KFORMEL), mt(r'k=\dfrac{-1}{2}=-0{,}5')),
        li('Parallella linjer har samma lutning', mt(r'y=-0{,}5x+m')),
        li(r'Den nya linjen går genom \((4,-1)\)', mt(r'-1=-0{,}5\cdot4+m'), mt(r'-1=-2+m'), mt(r'm=1')),
    ], r'\(y=-0{,}5x+1\)')


def u_2_759(g):
    return enkel([
        li(r'Tabellen: \(y\) ökar med 4 när \(x\) ökar med 2', mt(r'k=\dfrac{4}{2}=2'),
           p(r'Vid \(x=0\) är \(y=-1\).'), mt(r'y=2x-1')),
        li(r'Grafen skär axlarna i \((0,5)\) och \((5,0)\)', mt(r'k=\dfrac{-5}{5}=-1'), mt(r'y=-x+5')),
        li('När grafens linje ligger 3 högre än tabellens', al(r'-x+5=2x-1+3', r'-x+5=2x+2', r'3=3x', r'x=1'),
           p(r'Kontroll: tabellens linje ger 1 och grafen 4.')),
        li('När tabellens linje ligger 3 högre än grafens', al(r'2x-1=-x+5+3', r'2x-1=-x+8', r'3x=9', r'x=3'),
           p(r'Kontroll: tabellens linje ger 5 och grafen 2.')),
    ], r'\(x=1\) och \(x=3\)')


def u_2_764(g):
    return enkel([
        li(r'Flytta punkten \((0,1)\)', p(r'Tre rutor åt höger ger \((3,1)\). Två rutor uppåt ger \((3,3)\).')),
        li('Lutningen ändras inte när grafen flyttas', mt(r'y=2x+m')),
        li(r'Den flyttade grafen går genom \((3,3)\)', mt(r'3=2\cdot3+m'), mt(r'm=-3')),
    ], r'\(y=2x-3\)',
        t=byt_t(g, ('En elev har ritat grafen till', 'Alva har ritat grafen till'),
                ('Sedan har eleven flyttat hela grafen', 'Hela grafen flyttas sedan')))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
