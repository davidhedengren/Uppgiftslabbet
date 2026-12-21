r"""Kvalitetslyft fas 5, Ma1: linjara_funktioner 2.843–2.858 (16 uppgifter med delkort, 2026-12-21).

Serien från 2026-12-18 hade samma rubriker (”Talet framför x i y = kx + m”, ”m är y när x = 0”, ”Läs av där x = 0”,
”Hur mycket ändras y per steg åt höger?”) och samma ledtrådar i delkorten i flera uppgifter, och huvudledtråden var
densamma i fyra uppgifter. Varje delkort har nu ett facit och en ledtråd för just den formeln, grafen eller
tabellen, och huvudledtråden byggs av delkortens ledtrådar. Bokstäverna k, m, x och y i uppgiftstexterna är satta
som matematik. Svaren och figurerna är oförändrade; avläsningarna är kontrollerade mot figurerna.

Kör: python3 tools/bygg-fas5-ma1-linjara-funktioner-d-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'linjara_funktioner'
KFORMEL = r'\(k=\dfrac{\Delta y}{\Delta x}\)'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\))', re.S)


def mb(t):
    """Ensamma bokstäver k, m, x och y i löptext blir matematik; taggar, figurer och formler rörs inte."""
    return ''.join(b if BITAR.fullmatch(b) else re.sub(r'(?<![\w\\-])([kmxy])(?!\w)', r'\\(\1\\)', b)
                   for b in BITAR.split(t))


def texter(g):
    ut = {k: mb(g[k]) for k in ('t', 'spelIntro') if mb(g[k]) != g[k]}
    ut['delar'] = [{'t': mb(d['t'])} if mb(d['t']) != d['t'] else {} for d in g['spelDelar']]
    return ut


def uppg(g, *delar):
    return sla_ihop(delf(g, *delar), texter(g))


# ---------------------------------------------------------------- k, m och y ur formeln

def u_2_843(g):
    return uppg(g, (
        [li(r'\(k\) är talet framför \(x\) i \(y=3x+2\)', mt(r'k=3'),
            p(r'\(y\) ökar med 3 varje gång \(x\) ökar med 1.'))],
        r'\(k=3\)', r'Vilket tal står framför \(x\) i \(y=3x+2\)?'), (
        [li(r'Sätt \(x=0\) i \(y=3x+2\)', mt(r'y=3\cdot0+2=2'), p(r'Linjen skär \(y\)-axeln i \((0,2)\).'))],
        r'\(m=2\)', r'Vilket tal står kvar i \(y=3x+2\) när \(x=0\)?'), (
        [li(r'Byt \(x\) mot 2 i \(y=3x+2\)', mt(r'y=3\cdot2+2')),
         li(r'Först \(3\cdot2=6\), sedan lägger du till 2', mt(r'y=6+2=8'))],
        r'\(y=8\)', r'Byt ut \(x\) mot 2 och räkna \(3\cdot2\) först.'))


def u_2_844(g):
    return uppg(g, (
        [li(r'4 står framför \(x\) i \(y=4x-2\)', mt(r'k=4')),
         li(r'Kontroll: jämför \(x=0\) och \(x=1\)', mt(r'y=4\cdot0-2=-2'), mt(r'y=4\cdot1-2=2'),
            p(r'\(y\) ökar med 4 när \(x\) ökar med 1.'))],
        r'\(k=4\)', r'Hur mycket ökar \(y\) när \(x\) ökar från 0 till 1 i \(y=4x-2\)?'), (
        [li(r'\(-2\) står för sig, med sitt minustecken', mt(r'y=4\cdot0-2=-2'))],
        r'\(m=-2\)', 'Glöm inte minustecknet framför 2.'), (
        [li(r'Byt \(x\) mot 3 i \(y=4x-2\)', mt(r'y=4\cdot3-2')),
         li(r'\(4\cdot3=12\), och sedan drar du bort 2', mt(r'y=12-2=10'))],
        r'\(y=10\)', r'Räkna först \(4\cdot3\) och dra sedan bort 2.'))


def u_2_845(g):
    return uppg(g, (
        [li(r'Talet framför \(x\) är \(-2\)', mt(r'k=-2'), p(r'\(y\) minskar med 2 när \(x\) ökar med 1.'))],
        r'\(k=-2\)', r'Är linjen \(y=-2x+5\) stigande eller fallande? Vilket tecken får \(k\)?'), (
        [li(r'När \(x=0\) blir \(-2x\) noll', mt(r'y=-2\cdot0+5=5'))],
        r'\(m=5\)', r'Vad blir \(-2x\) när \(x=0\)?'), (
        [li(r'Byt \(x\) mot 4 i \(y=-2x+5\)', mt(r'y=-2\cdot4+5')),
         li(r'\(-2\cdot4=-8\), och sedan lägger du till 5', mt(r'y=-8+5=-3'))],
        r'\(y=-3\)', r'Räkna ut \(-2\cdot4\) först. Vad blir det när du sedan lägger till 5?'))


def u_2_846(g):
    return uppg(g, (
        [li(r'Skriv \(y=6-x\) som \(y=-1x+6\)', p(r'Minustecknet följer med \(x\)-termen, och \(x\) är \(1\cdot x\).')),
         li(r'Talet framför \(x\) är \(-1\)', mt(r'k=-1'))],
        r'\(k=-1\)', r'Skriv \(x\)-termen först. Vilket tal står framför \(x\) då?'), (
        [li('Talet som står för sig är 6', mt(r'y=6-0=6'))],
        r'\(m=6\)', r'Vilket tal i \(y=6-x\) står utan \(x\)?'), (
        [li(r'Byt \(x\) mot \(-2\) och sätt en parentes runt', mt(r'y=6-(-2)')),
         li('Att dra bort ett negativt tal är samma sak som att lägga till', mt(r'y=6+2=8'))],
        r'\(y=8\)', r'Sätt in \(-2\) i stället för \(x\), med en parentes runt.'))


# ---------------------------------------------------------------- k, m och y ur grafen

def u_2_847(g):
    return uppg(g, (
        [li(r'Linjen skär \(y\)-axeln i den nedre punkten, \((0,1)\)', p(r'Där är \(x=0\), så \(m\) är 1.'))],
        r'\(m=1\)', r'Vid vilken av de markerade punkterna skär linjen \(y\)-axeln?'), (
        [li(r'Från \((0,1)\) till \((1,3)\): ett steg åt höger och två steg uppåt', mt(r'k=2'))],
        r'\(k=2\)', r'Gå från punkten på \(y\)-axeln till den andra markerade punkten. Hur många rutor uppåt?'), (
        [li(r'Gå från \(x=-2\) på \(x\)-axeln rakt ned till linjen', p(r'Linjen passerar \((-2,-3)\).')),
         li(r'Kontroll med formeln \(y=2x+1\)', mt(r'y=2\cdot(-2)+1=-3'))],
        r'\(y=-3\)', r'Börja vid \(x=-2\) på \(x\)-axeln. Gå nedåt tills du når linjen.'))


def u_2_848(g):
    return uppg(g, (
        [li(r'Den övre markerade punkten ligger på \(y\)-axeln: \((0,-2)\)', p(r'Där är \(x=0\), så \(m\) är \(-2\).'))],
        r'\(m=-2\)', r'Vilken av de markerade punkterna ligger på \(y\)-axeln?'), (
        [li(r'Från \((0,-2)\) till \((1,-3)\): ett steg åt höger och ett steg nedåt', mt(r'k=-1'))],
        r'\(k=-1\)', r'Följ linjen ett steg åt höger från \((0,-2)\). Går den uppåt eller nedåt, och hur mycket?'), (
        [li(r'Gå från \(x=2\) på \(x\)-axeln rakt ned till linjen', p(r'Linjen passerar \((2,-4)\).')),
         li(r'Kontroll: två steg åt höger från \((0,-2)\)', p('Varje steg sänker linjen en ruta.'),
            mt(r'y=-2-2=-4'))],
        r'\(y=-4\)', r'Börja vid \(x=2\) på \(x\)-axeln och gå rakt ned till linjen.'))


# ---------------------------------------------------------------- tre formler i samma uppgift

def u_2_849(g):
    return uppg(g, (
        [li(r'4 står framför \(x\) i \(y=4x+3\)', mt(r'k=4'))],
        r'\(k=4\)', r'Vilket tal multipliceras med \(x\) i \(y=4x+3\)?'), (
        [li(r'\(-5\) står framför \(x\), med sitt minustecken', mt(r'k=-5'), p('Linjen lutar nedåt åt höger.'))],
        r'\(k=-5\)', r'Tecknet framför 5 hör till \(k\).'), (
        [li(r'\(x\) är samma sak som \(1\cdot x\)', mt(r'y=1x-6'), mt(r'k=1'))],
        r'\(k=1\)', r'Vilket tal står osynligt framför \(x\) i \(y=x-6\)?'))


def u_2_850(g):
    return uppg(g, (
        [li(r'Sätt \(x=0\) i \(y=2x+8\)', mt(r'y=2\cdot0+8=8'))],
        r'\(m=8\)', r'Vilket tal står för sig i \(y=2x+8\)?'), (
        [li(r'\(-7\) står för sig, med sitt minustecken', mt(r'y=3\cdot0-7=-7'))],
        r'\(m=-7\)', 'Ta med tecknet framför 7.'), (
        [li(r'\(y=-4x\) är samma sak som \(y=-4x+0\)', mt(r'y=-4\cdot0=0'), p('Linjen går genom origo.'))],
        r'\(m=0\)', r'Det står inget tal för sig i \(y=-4x\). Vad blir \(y\) när \(x=0\)?'))


def u_2_851(g):
    return uppg(g, (
        [li(r'7 står framför \(x\) i \(y=7x-1\)', mt(r'k=7'), p(r'Talet \(-1\) påverkar inte lutningen.'))],
        r'\(k=7\)', r'Bry dig inte om \(-1\). Vilket tal står framför \(x\)?'), (
        [li(r'\(-x\) är samma sak som \(-1\cdot x\)', mt(r'k=-1'))],
        r'\(k=-1\)', r'Vilket tal står osynligt framför \(x\) i \(-x\)?'), (
        [li(r'Skriv \(y=9-2x\) som \(y=-2x+9\)', p(r'Minustecknet följer med \(x\)-termen.'), mt(r'k=-2'))],
        r'\(k=-2\)', r'Här står \(x\)-termen sist. Vilket tecken har den?'))


def u_2_852(g):
    return uppg(g, (
        [li(r'6 står för sig i \(y=5x+6\)', mt(r'y=5\cdot0+6=6'))],
        r'\(m=6\)', r'Vad är \(y\) där linjen \(y=5x+6\) skär \(y\)-axeln?'), (
        [li(r'Sätt \(x=0\) i \(y=-2x-4\)', mt(r'y=-2\cdot0-4=-4'))],
        r'\(m=-4\)', r'Båda talen är negativa. Vilket av dem står utan \(x\)?'), (
        [li(r'Talet utan \(x\) står först i \(y=-8+3x\)', mt(r'y=-8+3\cdot0=-8'))],
        r'\(m=-8\)', 'Talet som står för sig kan stå först. Ta med dess tecken.'))


def u_2_853(g):
    return uppg(g, (
        [li(r'Byt \(x\) mot 2 i \(y=x+5\)', mt(r'y=2+5=7'))],
        r'\(y=7\)', r'Sätt in 2 i stället för \(x\) i \(y=x+5\).'), (
        [li(r'Byt \(x\) mot 2 i \(y=3x-1\)', mt(r'y=3\cdot2-1')),
         li(r'\(3\cdot2=6\), och sedan drar du bort 1', mt(r'y=6-1=5'))],
        r'\(y=5\)', r'Tänk på att \(3x\) betyder \(3\cdot x\).'), (
        [li(r'Byt \(x\) mot 2 i \(y=-4x+7\)', mt(r'y=-4\cdot2+7')),
         li(r'\(-4\cdot2=-8\), och sedan lägger du till 7', mt(r'y=-8+7=-1'))],
        r'\(y=-1\)', r'Räkna \(-4\cdot2\) först och lägg sedan till 7.'))


def u_2_854(g):
    return uppg(g, (
        [li(r'Byt \(x\) mot \(-1\) i \(y=x+4\)', mt(r'y=-1+4=3'))],
        r'\(y=3\)', r'Börja på \(-1\) på tallinjen och gå 4 steg åt höger.'), (
        [li(r'Sätt in \((-1)\) i \(y=2x-5\)', mt(r'y=2\cdot(-1)-5')),
         li(r'\(2\cdot(-1)=-2\), och sedan drar du bort 5', mt(r'y=-2-5=-7'))],
        r'\(y=-7\)', r'Vad blir \(2\cdot(-1)\)? Dra sedan bort 5.'), (
        [li(r'Sätt in \((-1)\) i \(y=-3x-2\)', mt(r'y=-3\cdot(-1)-2')),
         li(r'Minus gånger minus blir plus: \(-3\cdot(-1)=3\)', mt(r'y=3-2=1'))],
        r'\(y=1\)', r'Vilket tecken får \(-3\cdot(-1)\)?'))


# ---------------------------------------------------------------- k, m och y ur en tabell

def u_2_855(g):
    return uppg(g, (
        [li(r'I kolumnen där \(x=0\) står \(y=4\)', p(r'Linjen skär \(y\)-axeln i \((0,4)\).'))],
        r'\(m=4\)', r'Leta upp kolumnen där \(x\) är noll.'), (
        [li(r'\(x\) ökar med 1 mellan kolumnerna', p(r'\(y\) ökar från 4 till 6 och från 6 till 8.')),
         li(r'\(y\) ökar med 2 per steg', mt(r'k=\dfrac{2}{1}=2'))],
        r'\(k=2\)', r'Hur mycket ökar \(y\) från en kolumn till nästa?'), (
        [li(r'Ett steg till åt höger: från \(x=2\) till \(x=3\)', mt(r'y=8+2=10')),
         li(r'Kontroll med \(y=2x+4\)', mt(r'y=2\cdot3+4=10'))],
        r'\(y=10\)', r'Fortsätt tabellen med en kolumn för \(x=3\).'))


def u_2_856(g):
    return uppg(g, (
        [li(r'Kolumnen med \(x=0\) har \(y=5\)', p(r'Linjen skär \(y\)-axeln i \((0,5)\).'))],
        r'\(m=5\)', r'Var skär linjen \(y\)-axeln? Titta i tabellen där \(x=0\).'), (
        [li(r'\(y\) minskar med 1 när \(x\) ökar med 1', p('5, 4, 3: ett mindre för varje kolumn.'), mt(r'k=-1'))],
        r'\(k=-1\)', r'Linjen är fallande. Hur mycket minskar \(y\) för varje kolumn?'), (
        [li(r'Från \(x=2\) till \(x=3\) minskar \(y\) med 1 till', mt(r'y=3-1=2'))],
        r'\(y=2\)', r'Vilket värde på \(y\) kommer efter 5, 4 och 3?'))


def u_2_857(g):
    return uppg(g, (
        [li(r'\(x=0\) står i mittenkolumnen', p(r'Där är \(y=-2\).'), mt(r'm=-2'))],
        r'\(m=-2\)', r'Kolumnen med \(x=0\) står inte först här. Var står den?'), (
        [li(r'Från \(-5\) till \(-2\) och från \(-2\) till 1', mt(r'-2-(-5)=3'), mt(r'1-(-2)=3')),
         li(r'\(y\) ökar med 3 när \(x\) ökar med 1', mt(r'k=3'))],
        r'\(k=3\)', r'Hur långt är det på tallinjen från \(-5\) till \(-2\)?'), (
        [li(r'Ett steg till: från \(x=1\) till \(x=2\)', mt(r'y=1+3=4'))],
        r'\(y=4\)', r'Öka \(y\) lika mycket som mellan de andra kolumnerna.'))


def u_2_858(g):
    return uppg(g, (
        [li(r'Den första kolumnen har \(x=0\) och \(y=-1\)', p(r'Linjen skär \(y\)-axeln i \((0,-1)\).'))],
        r'\(m=-1\)', r'Vilket värde på \(y\) står under \(x=0\)?'), (
        [li(r'Mellan kolumnerna ökar \(x\) med 2 och \(y\) med 4', mt(r'3-(-1)=4'), mt(r'7-3=4')),
         li('Lutningen: ' + KFORMEL, mt(r'k=\dfrac{4}{2}=2'))],
        r'\(k=2\)', r'Hur mycket ökar \(y\) när \(x\) ökar med 2? Hur mycket blir det per steg?'), (
        [li(r'Från \(x=4\) till \(x=6\) ökar \(y\) med 4 till', mt(r'y=7+4=11')),
         li(r'Kontroll med \(y=2x-1\)', mt(r'y=2\cdot6-1=11'))],
        r'\(y=11\)', r'Nästa kolumn har \(x=6\). Hur mycket växer \(y\) mellan två kolumner?'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
