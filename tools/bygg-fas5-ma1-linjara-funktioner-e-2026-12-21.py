r"""Kvalitetslyft fas 5, Ma1: linjara_funktioner 2.859–2.878 (20 uppgifter, 2026-12-21).

Sista delen av serien från 2026-12-18: insättning i formeln, avläsning i graf och prismodeller. Rubrikerna
(”Lägg till 5”, ”Priset per timme”, ”Den fasta delen av priset”, ”Lägg till den fasta avgiften”, ”Kostnaden för 1
timmar”) och ledtrådarna var desamma i flera uppgifter. Varje facit har nu rubriker för just den uppgiften, och
varje uppgift och delkort har en egen ledtråd. Prismodellerna slutar med en kontroll där det hjälper. Bokstäverna
x och y i uppgiftstexterna är satta som matematik. Svaren och figurerna är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-linjara-funktioner-e-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'linjara_funktioner'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\))', re.S)


def mb(t):
    """Ensamma bokstäver k, m, x och y i löptext blir matematik; taggar, figurer och formler rörs inte."""
    return ''.join(b if BITAR.fullmatch(b) else re.sub(r'(?<![\w\\-])([kmxy])(?!\w)', r'\\(\1\\)', b)
                   for b in BITAR.split(t))


def texter(g):
    ut = {k: mb(g[k]) for k in ('t', 'spelIntro') if g.get(k) and mb(g[k]) != g[k]}
    if g.get('spelDelar'):
        ut['delar'] = [{'t': mb(d['t'])} if mb(d['t']) != d['t'] else {} for d in g['spelDelar']]
    return ut


def en(g, steg, svar, ledtrad):
    return sla_ihop(enkel(steg, svar, ledtrad=ledtrad), texter(g))


def delar(g, *d):
    return sla_ihop(delf(g, *d), texter(g))


# ---------------------------------------------------------------- sätt in ett värde på x

def u_2_859(g):
    return en(g, [
        li(r'Byt \(x\) mot 3 i \(y=2x+5\)', mt(r'y=2\cdot3+5')),
        li(r'\(2\cdot3=6\), och sedan lägger du till 5', mt(r'y=6+5=11')),
    ], r'\(y=11\)', r'\(2x\) betyder \(2\cdot x\). Vad blir \(2\cdot3\)?')


def u_2_860(g):
    return en(g, [
        li(r'Sätt in 2 i stället för \(x\)', mt(r'y=5\cdot2-3')),
        li(r'\(5\cdot2=10\), och sedan drar du bort 3', mt(r'y=10-3=7')),
    ], r'\(y=7\)', r'Räkna \(5\cdot2\) först.')


def u_2_861(g):
    return en(g, [
        li(r'Byt \(x\) mot 4 i \(y=-3x+10\)', mt(r'y=-3\cdot4+10')),
        li(r'\(-3\cdot4=-12\), och 12 är mer än 10', mt(r'y=-12+10=-2'), p('Därför blir svaret negativt.')),
    ], r'\(y=-2\)', r'Vad blir \(-3\cdot4\)? Lägg sedan till 10.')


def u_2_862(g):
    return en(g, [
        li(r'Sätt in \((-2)\) med parentes', mt(r'y=4\cdot(-2)+1')),
        li(r'Plus gånger minus blir minus: \(4\cdot(-2)=-8\)', mt(r'y=-8+1=-7')),
    ], r'\(y=-7\)', r'Sätt parentes runt \(-2\). Vilket tecken får \(4\cdot(-2)\)?')


# ---------------------------------------------------------------- läs av i grafen

def u_2_863(g):
    return en(g, [
        li(r'Gå från \(x=4\) på \(x\)-axeln rakt upp till linjen', p(r'Linjen passerar \((4,3)\).')),
        li(r'Kontroll: linjen går genom \((0,-1)\) och \((1,0)\)',
           p(r'\(y\) ökar med 1 för varje steg åt höger. Fyra steg från \((0,-1)\) ger'), mt(r'y=-1+4=3')),
    ], r'\(y=3\)', r'Börja vid \(x=4\) på \(x\)-axeln. Gå uppåt tills du når linjen.')


def u_2_864(g):
    return en(g, [
        li(r'Gå från \(x=-1\) på \(x\)-axeln rakt upp till linjen', p(r'Linjen passerar \((-1,3)\).')),
        li(r'Kontroll: ett steg åt vänster från \((0,1)\)',
           p('Linjen sjunker två rutor för varje steg åt höger, så åt vänster stiger den två rutor.'),
           mt(r'y=1+2=3')),
    ], r'\(y=3\)', r'Linjen lutar nedåt. Hitta \(x=-1\) och gå rakt upp till linjen.')


def u_2_865(g):
    return en(g, [
        li(r'Från \((0,-2)\) till \((1,0)\): ett steg åt höger och två steg uppåt', mt(r'k=2')),
        li(r'Kontroll: ett steg till åt höger', p(r'Linjen passerar \((2,2)\), alltså två rutor högre igen.')),
    ], r'\(k=2\)', 'Gå från den nedre markerade punkten till den andra. Hur många rutor uppåt går linjen?')


def u_2_866(g):
    return en(g, [
        li(r'Den övre markerade punkten ligger på \(y\)-axeln', p(r'Linjen skär \(y\)-axeln i \((0,4)\).'),
           mt(r'm=4')),
    ], r'\(m=4\)', r'Vilken av de två markerade punkterna har \(x=0\)?')


# ---------------------------------------------------------------- skriv en prisformel

def u_2_867(g):
    return en(g, [
        li('Framkörningen kostar 300 kr, en gång', p('Beloppet är detsamma hur länge snickaren arbetar.')),
        li(r'Arbetet kostar 450 kr för varje timme', mt(r'450\cdot x=450x')),
        li('Lägg ihop arbetet och framkörningen', mt(r'y=450x+300')),
    ], r'\(y=450x+300\)', 'Vad betalar du en gång? Vad betalar du för varje timme?')


def u_2_868(g):
    return en(g, [
        li('Startavgiften på 50 kr betalar du en gång'),
        li(r'Hyran är 80 kr för varje timme', mt(r'80\cdot x=80x')),
        li('Priset är hyran plus startavgiften', mt(r'y=80x+50')),
        li('Kontroll: två timmar', mt(r'y=80\cdot2+50=210'), p('Två timmar à 80 kr och 50 kr i startavgift är 210 kr.')),
    ], r'\(y=80x+50\)', 'Vilket av beloppen ska du multiplicera med antalet timmar?')


def u_2_869(g):
    return en(g, [
        li('Att göra i ordning trycket kostar 90 kr', p('Avgiften är densamma hur många tröjor som trycks.')),
        li(r'Varje tröja kostar 20 kr', mt(r'20\cdot x=20x')),
        li('Hela beställningen', mt(r'y=20x+90')),
    ], r'\(y=20x+90\)', r'Räkna först ut vad själva trycket kostar för \(x\) tröjor.')


def u_2_870(g):
    return en(g, [
        li('Startavgiften på 40 kr betalas när resan börjar'),
        li(r'12 kr för varje kilometer', mt(r'12\cdot x=12x')),
        li('Resans pris', mt(r'y=12x+40')),
    ], r'\(y=12x+40\)', r'För varje kilometer tillkommer samma belopp. Vad blir det för \(x\) kilometer?')


# ---------------------------------------------------------------- tolka talen i en prisformel

def u_2_871(g):
    return en(g, [
        li(r'520 multipliceras med antalet timmar \(x\)', p('Varje timme lägger till 520 kr.')),
        li('250 kr är en fast avgift', p(r'Den betalas en gång och ändras inte med \(x\).')),
    ], '520 kr per timme.', 'Vilket av talen 520 och 250 multipliceras med antalet timmar?')


def u_2_872(g):
    return en(g, [
        li(r'Sätt \(x=0\), alltså inga hyrda dagar', mt(r'y=150+60\cdot0=150')),
        li('60 kr är priset per dag', p('Det är den del av priset som växer med antalet dagar.')),
    ], '150 kr.', r'Vilken del av priset står kvar om du sätter \(x=0\)?')


def u_2_873(g):
    return en(g, [
        li(r'35 står framför \(x\), antalet timmar', p('Varje extra timme kostar 35 kr.')),
        li('Kontroll: jämför 2 och 3 timmar', mt(r'y=100+35\cdot2=170'), mt(r'y=100+35\cdot3=205'),
           p(r'Skillnaden är \(205-170=35\) kr.')),
    ], '35 kr per timme.', 'Hur mycket dyrare blir det om du hyr cykeln en timme till?')


def u_2_874(g):
    return en(g, [
        li('Leveransen kostar lika mycket hur många lådor du än köper', p(r'Den delen av priset står utan \(x\).')),
        li(r'Sätt \(x=0\)', mt(r'y=8\cdot0+65=65')),
    ], '65 kr.', 'Vilken del av priset ändras inte med antalet lådor?')


# ---------------------------------------------------------------- prismodeller med delar

def u_2_875(g):
    return delar(g, (
        [li('Timpriset är 400 kr', p('Den fasta avgiften på 200 kr ingår inte i timpriset.'))],
        '400 kr.', 'Vilket av de två beloppen hör till själva arbetet?'), (
        [li('Tre timmars arbete', mt(r'400\cdot3=1\,200')),
         li('Den fasta avgiften läggs till en gång', mt(r'1\,200+200=1\,400'))],
        '1 400 kr.', 'Räkna ut arbetet för 3 timmar och lägg sedan till 200 kr.'), (
        [li(r'Arbetet kostar \(400x\) kr för \(x\) timmar', mt(r'400\cdot x=400x')),
         li('Den fasta avgiften kommer till', mt(r'y=400x+200')),
         li(r'Kontroll med \(x=3\)', mt(r'y=400\cdot3+200=1\,400'))],
        r'\(y=400x+200\)', r'Vilken del av priset ska du multiplicera med \(x\)?'))


def u_2_876(g):
    return delar(g, (
        [li(r'Sätt \(x=0\): verkstaden har inte arbetat något', mt(r'y=350+600\cdot0=350'))],
        '350 kr.', 'Vad kostar besöket om arbetet tar 0 timmar?'), (
        [li(r'600 står framför \(x\), antalet timmar', p('Varje arbetstimme kostar 600 kr.'))],
        '600 kr per timme.', 'Vilket tal i formeln multipliceras med antalet timmar?'), (
        [li(r'Sätt in \(x=2\)', mt(r'y=350+600\cdot2')),
         li('Två timmars arbete kostar 1 200 kr', mt(r'y=350+1\,200=1\,550'))],
        '1 550 kr.', r'Sätt in 2 i stället för \(x\) i formeln.'))


def u_2_877(g):
    return delar(g, (
        [li('En timmes hyra', mt(r'45\cdot1=45')),
         li('Startavgiften läggs till', mt(r'45+75=120'))],
        '120 kr.', 'Startavgiften betalar du bara en gång. Lägg den till priset för en timme.'), (
        [li(r'\(x\) timmar kostar \(45x\) kr', mt(r'45\cdot x=45x')),
         li('Startavgiften kommer till', mt(r'y=45x+75'))],
        r'\(y=45x+75\)', 'Vilket belopp ändras med antalet timmar?'), (
        [li('Sex timmars hyra', mt(r'45\cdot6=270')),
         li('Startavgiften betalas bara en gång', mt(r'270+75=345'))],
        '345 kr.', 'Sex timmar à 45 kr, och startavgiften en gång.'))


def u_2_878(g):
    return delar(g, (
        [li(r'500 multipliceras med antalet timmar \(x\)', p('300 kr är den fasta avgiften.'))],
        '500 kr per timme.', 'Vilket av talen 500 och 300 hör till varje arbetstimme?'), (
        [li(r'Sätt in \(x=4\)', mt(r'y=500\cdot4+300')),
         li('Fyra timmars arbete kostar 2 000 kr', mt(r'y=2\,000+300=2\,300'))],
        '2 300 kr.', r'Byt \(x\) mot 4 i formeln.'), (
        [li('Dra bort den fasta avgiften från fakturan', mt(r'1\,800-300=1\,500'),
            p('1 500 kr gäller själva arbetet.')),
         li('Hur många timmar à 500 kr blir 1 500 kr?', mt(r'x=\dfrac{1\,500}{500}=3')),
         li('Kontroll: 3 timmar ger fakturan 1 800 kr', mt(r'500\cdot3+300=1\,800'))],
        '3 timmar.', 'Börja med att dra bort den fasta avgiften från fakturan.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
