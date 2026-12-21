r"""Kvalitetslyft fas 5, Ma1: linjara_funktioner, tredje delen 2.823–2.842 (20 uppgifter, 2026-12-21).

Serien från 2026-12-18 hade samma två rubriker i alla facit (”Jämför med y = kx + m”, ”Läs av k och m” och ”Hur
mycket ändras y per steg åt höger?”), och grafuppgifterna 2.835–2.842 hade samma ledtråd. Varje facit har nu rubriker
som säger vad som händer i just den uppgiften, och varje uppgift har en egen ledtråd. Bokstäverna k, m, x och y i
uppgiftstexten är satta som matematik. Svaren och figurerna är oförändrade; avläsningarna är kontrollerade mot
figurerna.

Kör: python3 tools/bygg-fas5-ma1-linjara-funktioner-c-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'linjara_funktioner'
KFORMEL = r'\(k=\dfrac{\Delta y}{\Delta x}\)'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\))', re.S)


def mb(t):
    """Ensamma bokstäver k, m, x och y i löptext blir matematik; taggar, figurer och formler rörs inte."""
    return ''.join(b if BITAR.fullmatch(b) else re.sub(r'(?<![\w\\-])([kmxy])(?!\w)', r'\\(\1\\)', b)
                   for b in BITAR.split(t))


def uppg(g, steg, svar, ledtrad):
    d = enkel(steg, svar, ledtrad=ledtrad)
    t = mb(g['t'])
    if t != g['t']:
        d['t'] = t
    return d


# ---------------------------------------------------------------- k och m ur formeln

def u_2_823(g):
    return uppg(g, [
        li(r'\(y=2x+3\) har formen \(y=kx+m\)', p(r'\(k\) står framför \(x\) och \(m\) står för sig.')),
        li(r'Talet framför \(x\) är 2', mt(r'k=2')),
        li(r'Talet som står för sig är 3', mt(r'm=3'), p(r'Linjen skär \(y\)-axeln i \((0,3)\).')),
    ], r'\(k=2\) och \(m=3\)', r'Titta först på talet framför \(x\). Vilket tal står för sig?')


def u_2_824(g):
    return uppg(g, [
        li(r'\(k\) är talet framför \(x\) i \(y=5x+1\)', mt(r'k=5'),
           p(r'\(y\) ökar med 5 när \(x\) ökar med 1.')),
        li(r'\(m\) är värdet på \(y\) när \(x=0\)', mt(r'y=5\cdot0+1=1'), mt(r'm=1')),
    ], r'\(k=5\) och \(m=1\)', r'Vilket tal multipliceras med \(x\), och vad blir \(y\) när \(x=0\)?')


def u_2_825(g):
    return uppg(g, [
        li(r'Skriv \(y=3x-4\) som \(y=3x+(-4)\)', p('Minustecknet hör till det sista talet.')),
        li(r'Jämför \(y=3x+(-4)\) med \(y=kx+m\)', mt(r'k=3'), mt(r'm=-4')),
    ], r'\(k=3\) och \(m=-4\)', 'Ta med tecknet som står framför det sista talet.')


def u_2_826(g):
    return uppg(g, [
        li(r'Talet framför \(x\) är \(-2\), med sitt minustecken', mt(r'k=-2'), p('Linjen lutar nedåt åt höger.')),
        li(r'Linjen skär \(y\)-axeln där \(x=0\)', mt(r'y=-2\cdot0+6=6'), mt(r'm=6')),
    ], r'\(k=-2\) och \(m=6\)', r'Minustecknet framför \(x\)-termen hör till \(k\).')


def u_2_827(g):
    return uppg(g, [
        li(r'Det första minustecknet hör till talet framför \(x\)', mt(r'k=-4')),
        li(r'Det andra minustecknet hör till talet som står för sig', mt(r'm=-1'),
           p(r'Kontroll: när \(x=0\) är \(y=-4\cdot0-1=-1\).')),
    ], r'\(k=-4\) och \(m=-1\)', r'Båda minustecknen behövs. Vilket hör till talet framför \(x\)?')


def u_2_828(g):
    return uppg(g, [
        li(r'\(x\) betyder \(1\cdot x\)', mt(r'y=1x+7')),
        li(r'Jämför \(y=1x+7\) med \(y=kx+m\)', mt(r'k=1'), mt(r'm=7')),
    ], r'\(k=1\) och \(m=7\)', r'Du kan skriva \(x\) som \(1\cdot x\).')


def u_2_829(g):
    return uppg(g, [
        li(r'\(-x\) betyder \(-1\cdot x\)', mt(r'y=-1x+4')),
        li(r'Läs av talen i \(y=-1x+4\)', mt(r'k=-1'), mt(r'm=4')),
    ], r'\(k=-1\) och \(m=4\)', r'Skriv \(-x\) som ett tal gånger \(x\).')


def u_2_830(g):
    return uppg(g, [
        li('Det finns inget tal som står för sig, så det är 0', mt(r'y=6x+0')),
        li(r'Jämför \(y=6x+0\) med \(y=kx+m\)', mt(r'k=6'), mt(r'm=0'), p('Linjen går genom origo.')),
    ], r'\(k=6\) och \(m=0\)', r'Vad blir \(y\) när \(x\) är noll?')


def u_2_831(g):
    return uppg(g, [
        li(r'\(y\) är 3 vad \(x\) än är', p('Linjen är vågrät och lutar inte alls.'), mt(r'y=0x+3')),
        li(r'Jämför \(y=0x+3\) med \(y=kx+m\)', mt(r'k=0'), mt(r'm=3')),
    ], r'\(k=0\) och \(m=3\)', r'Hur mycket ändras \(y\) om \(x\) ökar med ett steg?')


def u_2_832(g):
    return uppg(g, [
        li('Byt plats på termerna', p('En summa blir densamma i vilken ordning termerna står.'), mt(r'y=2x+9')),
        li(r'Jämför \(y=2x+9\) med \(y=kx+m\)', mt(r'k=2'), mt(r'm=9')),
    ], r'\(k=2\) och \(m=9\)', r'Leta upp \(x\) även när det står sist.')


def u_2_833(g):
    return uppg(g, [
        li(r'Flytta fram \(x\)-termen med sitt minustecken', mt(r'y=-3x+8')),
        li(r'Läs av talen i \(y=-3x+8\)', mt(r'k=-3'), mt(r'm=8')),
    ], r'\(k=-3\) och \(m=8\)', r'Skriv \(x\)-termen först och låt dess tecken följa med.')


def u_2_834(g):
    return uppg(g, [
        li(r'Hela decimaltalet framför \(x\) är \(k\)', mt(r'k=0{,}5'),
           p(r'\(y\) ökar med en halv när \(x\) ökar med 1.')),
        li(r'\(-3\) står för sig', mt(r'm=-3')),
    ], r'\(k=0{,}5\) och \(m=-3\)', r'Vilket tal står framför \(x\)? Glöm inte tecknet på det sista talet.')


# ---------------------------------------------------------------- k och m ur grafen

def u_2_835(g):
    return uppg(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,2)\)', mt(r'm=2')),
        li(r'Från \((0,2)\) till \((1,3)\): ett steg åt höger och ett steg uppåt', mt(r'k=1'),
           p(r'\(y\) ökar med 1 för varje steg åt höger.')),
    ], r'\(k=1\) och \(m=2\)',
        r'En av punkterna ligger på \(y\)-axeln. Hur långt uppåt är det till nästa punkt?')


def u_2_836(g):
    return uppg(g, [
        li(r'Den nedre punkten ligger på \(y\)-axeln: \((0,-3)\)', mt(r'm=-3')),
        li(r'Från \((0,-3)\) till \((1,-1)\): ett steg åt höger och två steg uppåt', mt(r'k=2')),
    ], r'\(k=2\) och \(m=-3\)',
        r'Den nedre punkten ligger på \(y\)-axeln. Hur många rutor uppåt är det till den andra punkten?')


def u_2_837(g):
    return uppg(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,2)\)', mt(r'm=2')),
        li(r'Från \((0,2)\) till \((1,1)\): ett steg åt höger och ett steg nedåt', mt(r'k=-1'),
           p(r'\(y\) minskar, så \(k\) är negativt.')),
    ], r'\(k=-1\) och \(m=2\)', 'Linjen går nedåt åt höger. Hur många rutor nedåt går den på ett steg?')


def u_2_838(g):
    return uppg(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,-1)\)', mt(r'm=-1')),
        li(r'Från \((-1,1)\) till \((0,-1)\): ett steg åt höger och två steg nedåt', mt(r'k=-2')),
    ], r'\(k=-2\) och \(m=-1\)',
        r'Gå från punkten till vänster till punkten på \(y\)-axeln. Hur många rutor nedåt är det?')


def u_2_839(g):
    return uppg(g, [
        li(r'En linje genom origo skär \(y\)-axeln i \((0,0)\)', mt(r'm=0')),
        li(r'Från \((0,0)\) till \((1,3)\): ett steg åt höger och tre steg uppåt', mt(r'k=3')),
    ], r'\(k=3\) och \(m=0\)', r'Var skär en linje genom origo \(y\)-axeln?')


def u_2_840(g):
    return uppg(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,-3)\)', mt(r'm=-3')),
        li(r'Från \((0,-3)\) till \((3,0)\): tre steg åt höger och tre steg uppåt',
           p('Lutningen: ' + KFORMEL), mt(r'k=\dfrac{3}{3}=1')),
    ], r'\(k=1\) och \(m=-3\)',
        r'Gå från punkten på \(y\)-axeln till punkten på \(x\)-axeln. Hur långt går du åt höger, och hur långt uppåt?')


def u_2_841(g):
    return uppg(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,1)\)', mt(r'm=1')),
        li(r'Från \((0,1)\) till \((2,2)\): två steg åt höger och ett steg uppåt',
           p('Lutningen: ' + KFORMEL), mt(r'k=\dfrac{1}{2}=0{,}5')),
    ], r'\(k=0{,}5\) och \(m=1\)',
        'Mellan punkterna går du två steg åt höger. Hur mycket stiger linjen på de två stegen?')


def u_2_842(g):
    return uppg(g, [
        li(r'Linjen skär \(y\)-axeln i \((0,3)\)', mt(r'm=3')),
        li(r'Från \((0,3)\) till \((2,2)\): två steg åt höger och ett steg nedåt',
           p('Lutningen: ' + KFORMEL), mt(r'k=\dfrac{-1}{2}=-0{,}5')),
    ], r'\(k=-0{,}5\) och \(m=3\)',
        r'Linjen sjunker långsamt. Jämför \(\Delta y\) och \(\Delta x\) mellan de två punkterna.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
