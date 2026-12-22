r"""Kvalitetslyft fas 5, Ma2c: jämföra exponential- och potensfunktioner, tredje delen 2.1183–2.1193 (9 uppgifter, 2026-12-22).

De korta korten från påfyllnaden 2026-11 hade en rubrik som upprepades ordagrant i texten under, rubriker utan
matematik och ⇒. Nu står kännetecknet i rubriken med matematik, till exempel ”I \(2x^5\) står \(x\) i basen och
exponenten 5 är fast”, och flervalen förklarar varför de andra alternativen inte passar. 2.1188 visar värdena vid
\(x=200\) som ledtråden pekar mot. Ledtrådarna i 2.1184, 2.1187 och 2.1193 har fått matematik. Uppgiftstexterna och svaren
är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-jamfora-exp-pot-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'jamfora_exponential_potens'


def u_2_1183(g):
    return enkel(
        [li(r'I \(2x^5\) står \(x\) i basen och exponenten 5 är fast',
            p(r'Det är formen \(y=k\cdot x^n\) med \(k=2\) och \(n=5\).')),
         li(r'Inte exponentiell, eftersom \(x\) inte står i exponenten',
            p(r'Inte heller linjär, eftersom \(x\) är upphöjt till 5.'))],
        'Potensfunktion')


def u_2_1184(g):
    return enkel(
        [li(r'\(y\) multipliceras med 3 när \(x\) ökar med 1', p(r'\(1,\ 3,\ 9,\ 27\) och \(y=1\) när \(x=0\).')),
         li(r'Pröva \(y=3^x\)', mt(r'3^0=1'), mt(r'3^3=27'),
            p(r'\(y=x^3\) ger \(0\) när \(x=0\), och \(y=3x\) ökar bara med 3 i varje steg.'))],
        r'\(y=3^x\)',
        ledtrad=r'Vad händer med \(y\) när \(x\) ökar med 1? Pröva också \(x=0\) i formlerna.')


def u_2_1186(g):
    return enkel(
        [li(r'I en exponentialekvation står \(x\) i exponenten', p(r'Det gäller bara \(5^x=125\).')),
         li(r'I de andra står \(x\) i basen eller som faktor',
            p(r'\(x^5=125\) och \(x^2=125\) är potensekvationer, och \(5x=125\) är en linjär ekvation.'))],
        r'\(5^x=125\)')


def u_2_1187(g):
    return enkel(
        [li(r'\(x^3=64\) är en potensekvation: ta tredje roten', mt(r'x=\sqrt[3]{64}'), mt(r'x=4')),
         li(r'\(4^x=64\) är en exponentialekvation: skriv 64 som \(4^3\)', mt(r'4^x=4^3'), mt(r'x=3'))],
        r'\(x=4\) respektive \(x=3\)',
        ledtrad=r'\(x^3=64\) löser du med en rot. I \(4^x=64\) skriver du 64 som en potens av 4.')


def u_2_1188(g):
    return enkel(
        [li(r'Jämför vid \(x=200\)', mt(r'f(200)=100\cdot200^2=4\cdot10^6'),
            mt(r'g(200)=1{,}1^{200}\approx1{,}9\cdot10^8'), p(r'\(g\) har redan gått om \(f\) med stor marginal.')),
         li(r'\(g\) har fast förändringsfaktor \(1{,}1\)',
            p(r'En exponentialfunktion med faktor större än 1 växer till slut snabbare än varje potensfunktion, oavsett '
              'konstanter som 100.'))],
        r'\(g(x)=1{,}1^x\)')


def u_2_1189(g):
    return enkel(
        [li(r'Pröva \(x=3\): \(f(3)=9\) och \(g(3)=8\)', p('Funktionerna är inte lika.')),
         li(r'Pröva \(x=4\)', mt(r'f(4)=4^2=16'), mt(r'g(4)=2^4=16'), p('Här är de lika.'))],
        r'\(x=4\)')


def u_2_1190(g):
    return enkel(
        [li(r'Pröva \(t=11\): den linjära modellen är fortfarande större', mt(r'P(11)=1000\cdot1{,}05^{11}\approx1710'),
            mt(r'Q(11)=1000+65\cdot11=1715')),
         li(r'Pröva \(t=12\): den exponentiella modellen har gått om', mt(r'P(12)=1000\cdot1{,}05^{12}\approx1796'),
            mt(r'Q(12)=1000+65\cdot12=1780'))],
        'Efter 12 år')


def u_2_1192(g):
    return enkel(
        [li(r'\(f(x)=x^3\): faktorn beror på kvoten \(\frac{8}{4}\)', mt(r'\frac{f(8)}{f(4)}=\left(\frac{8}{4}\right)^3'),
            mt(r'=2^3=8')),
         li(r'\(g(x)=3^x\): faktorn beror på skillnaden \(8-4\)', mt(r'\frac{g(8)}{g(4)}=3^{8-4}'), mt(r'=3^4=81'))],
        '8 respektive 81')


def u_2_1193(g):
    return enkel(
        [li(r'En ökning med 30 % ger faktorn \(1{,}3\) i varje steg',
            p(r'Samma förändringsfaktor för varje steg i \(x\) betyder exponentiell tillväxt:'), mt(r'y=C\cdot1{,}3^x')),
         li(r'En linjär modell ökar med samma tal, inte samma procent',
            p(r'En potensmodell \(y=Cx^n\) har ingen fast procentuell ökning per steg.'))],
        'Exponentiell modell',
        ledtrad=r'Med vilket tal multipliceras storheten när \(x\) ökar med 1? Vilken modell har en fast '
                'förändringsfaktor?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
