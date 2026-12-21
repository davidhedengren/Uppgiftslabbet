r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `tiopotenser_prefix` (2026-12-21).

Ändringar:
- Sexton omvandlingar från grundpotensform hade samma mallrubrik, ”Från grundpotensform: \(10^n\) flyttar kommat \(n\)
  steg …”, och tretton till saknade rubriker. Nu säger första steget vad uppgiftens tiopotens betyder
  (”\(6{,}02\cdot10^4\) betyder 6,02 · 10 000”) och andra steget åt vilket håll decimaltecknet flyttas.
- Omvandlingarna till grundpotensform (0.232–0.235, 0.413, 0.414, 0.593–0.602, 0.1109–0.1111) har två steg med egna
  rubriker: hur långt decimaltecknet flyttas och varför exponenten blir positiv eller negativ.
- Flervalen 0.328, 0.330 och 0.643–0.662 hade bara en svarsrad. Nu har de steg med rubriker. I 0.653–0.662 och 0.330
  står hur många gånger talfaktorn ändras och hur mycket exponenten ändras åt andra hållet.
- 0.1151–0.1153 fick steg, och ”Svara i minuter och sekunder” i 0.1151 och 0.1152 är omskrivet till en fråga.
- Delade ledtrådar är ersatta med egna. I mängdträningen 0.1386 och 0.1387 säger rubrikerna också åt vilket håll
  decimaltecknet flyttas (rubrikerna har fortfarande uppgiftens tal).
- Låsta värden behålls: decimalformen i 0.236, 0.415, 0.607–0.612, 0.1100 och 0.1384, verktygen i 0.329, texten och
  alternativen i 0.644, 0.648 och 0.649 och svaret i 0.1073.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-tiopotenser-prefix-2026-12-21.py [--skriv]
"""
import re
import sys
from decimal import Decimal
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers, rub, lt_delar, sla_ihop  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'tiopotenser_prefix'
RAD = r'\]</div><div class="facit-matte">\['


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def _delar(x):
    s = format(Decimal(x).normalize(), 'f')
    hel, _, dec = s.partition('.')
    grupper = []
    while len(hel) > 3:
        grupper.insert(0, hel[-3:])
        hel = hel[:-3]
    grupper.insert(0, hel)
    return grupper, dec


def T(x):
    """Tal i löptext: 60 200, 0,0035."""
    g, d = _delar(x)
    return ' '.join(g) + (',' + d if d else '')


def L(x):
    """Tal i LaTeX: 60\\,200, 0{,}0035."""
    g, d = _delar(x)
    return r'\,'.join(g) + ('{,}' + d if d else '')


def D(text):
    return Decimal(text.replace(' ', '').replace(',', '.'))


DELAR = {1: 'tiondel', 2: 'hundradel', 3: 'tusendel', 4: 'tiotusendel', 5: 'hundratusendel', 6: 'miljondel'}
MINUS = '\u2212'


def ex(n):
    return f'{MINUS}{-n}' if n < 0 else str(n)


# --- Från grundpotensform till decimalform ------------------------------------------------------------------------

def dec(g, fras, a, n, ledtrad=None):
    """a · 10^n skrivs som vanligt tal. Två steg: vad tiopotensen betyder och åt vilket håll decimaltecknet flyttas."""
    har(g, fras)
    A = D(a)
    v = A.scaleb(n)
    pot = Decimal(1).scaleb(abs(n))
    assert Decimal(str(g['rättSvar'])) == v, (g['id'], g['rättSvar'], v)
    if n > 0:
        steg = [li(rf'\({L(A)}\cdot10^{{{n}}}\) betyder {a} · {T(pot)}',
                   mt(rf'10^{{{n}}}={L(pot)}')),
                li(f'Multiplicera med {T(pot)}: decimaltecknet i {a} flyttas {n} steg åt höger',
                   mt(rf'{L(A)}\cdot{L(pot)}={L(v)}'))]
    else:
        steg = [li(rf'\({L(A)}\cdot10^{{{n}}}\) betyder {a} delat med {T(pot)}',
                   p(rf'\(10^{{{n}}}\) är en {DELAR[-n]}:'),
                   mt(rf'10^{{{n}}}=\frac{{1}}{{{L(pot)}}}')),
                li(f'Dividera med {T(pot)}: decimaltecknet i {a} flyttas {-n} steg åt vänster',
                   mt(rf'\frac{{{L(A)}}}{{{L(pot)}}}={L(v)}'))]
    return enkel(steg, T(v), ledtrad)


def u_0_236(g): return dec(g, r'Skriv \(6{,}02\cdot10^4\) i vanlig decimalform.', '6,02', 4)
def u_0_237(g): return dec(g, r'Skriv \(3{,}5\cdot10^{-3}\) i vanlig decimalform.', '3,5', -3)
def u_0_238(g): return dec(g, r'Skriv \(1{,}2\cdot10^6\) i vanlig decimalform.', '1,2', 6)
def u_0_239(g): return dec(g, r'Skriv \(8{,}4\cdot10^{-5}\) i vanlig decimalform.', '8,4', -5)
def u_0_331(g): return dec(g, r'Skriv \(2{,}6\cdot10^{-3}\) i vanlig decimalform.', '2,6', -3)
def u_0_333(g): return dec(g, r'Skriv \(7{,}25\cdot10^{-5}\) i vanlig decimalform.', '7,25', -5)
def u_0_415(g): return dec(g, r'Skriv \(3{,}4\cdot10^5\) i decimalform.', '3,4', 5)
def u_0_416(g): return dec(g, r'Skriv \(7{,}2\cdot10^{-3}\) i decimalform.', '7,2', -3)


def u_0_603(g): return dec(g, r'Skriv \(3{,}4\cdot10^{3}\) i vanlig decimalform.', '3,4', 3,
                           'Hur många nollor har tusen? Ska 3,4 bli större eller mindre?')
def u_0_604(g): return dec(g, r'Skriv \(7{,}25\cdot10^{-3}\) i vanlig decimalform.', '7,25', -3,
                           'Exponenten −3 betyder en tusendel. Hur skriver du 7,25 tusendelar som decimaltal?')
def u_0_605(g): return dec(g, r'Skriv \(1{,}08\cdot10^{5}\) i vanlig decimalform.', '1,08', 5,
                           'Hur många nollor har talet \\(10^5\\)? Tänk på att 1,08 redan har två decimaler.')
def u_0_606(g): return dec(g, r'Skriv \(9{,}6\cdot10^{-5}\) i vanlig decimalform.', '9,6', -5,
                           'Svaret är ett mycket litet tal. Hur många nollor står efter decimaltecknet före siffran 9?')
def u_0_607(g): return dec(g, r'Skriv \(2{,}5\cdot10^{6}\) som ett vanligt tal utan potenser.', '2,5', 6,
                           'Tiopotensen \\(10^6\\) är en miljon. Hur mycket är två och en halv miljon?')
def u_0_608(g): return dec(g, r'Skriv \(4{,}03\cdot10^{-2}\) som ett vanligt tal utan potenser.', '4,03', -2,
                           'Exponenten −2 betyder en hundradel. Ska svaret vara större eller mindre än 4,03?')
def u_0_609(g): return dec(g, r'Skriv \(8{,}1\cdot10^{4}\) som ett vanligt tal utan potenser.', '8,1', 4,
                           'Vad är \\(10^4\\) skrivet som vanligt tal?')
def u_0_610(g): return dec(g, r'Skriv \(6{,}7\cdot10^{-6}\) som ett vanligt tal utan potenser.', '6,7', -6,
                           'Exponenten −6 betyder en miljondel. Hur många steg ska decimaltecknet flyttas, och åt vilket håll?')
def u_0_611(g): return dec(g, r'Skriv \(1{,}25\cdot10^{7}\) som ett vanligt tal utan potenser.', '1,25', 7,
                           'Talet \\(10^7\\) är tio miljoner. Hur mycket är 1,25 gånger tio miljoner?')
def u_0_612(g): return dec(g, r'Skriv \(5{,}04\cdot10^{-4}\) som ett vanligt tal utan potenser.', '5,04', -4,
                           'Dividera 5,04 med 10 fyra gånger. Hur många nollor hamnar efter decimaltecknet?')
def u_0_752(g): return dec(g, r'Skriv \(4{,}5\cdot10^3\) i decimalform.', '4,5', 3,
                           'Hur mycket är 4,5 tusen?')
def u_0_753(g): return dec(g, r'Skriv \(7{,}2\cdot10^{-4}\) i decimalform.', '7,2', -4,
                           'Exponenten −4 betyder en tiotusendel. Ska svaret vara större eller mindre än 1?')
def u_0_1100(g): return dec(g, r'Skriv \(5{,}3\cdot10^{3}\) utan tiopotenser.', '5,3', 3,
                            'Hur mycket är 5,3 tusen?')
def u_0_1101(g): return dec(g, r'Skriv \(4{,}2\cdot10^{4}\) utan tiopotenser.', '4,2', 4,
                            'Talet \\(10^4\\) är tiotusen. Hur mycket är 4,2 gånger tiotusen?')
def u_0_1102(g): return dec(g, r'Skriv \(7{,}6\cdot10^{-3}\) utan tiopotenser.', '7,6', -3,
                            'Exponenten −3 betyder en tusendel. Hur skriver du 7,6 tusendelar som decimaltal?')


def u_0_334(g):
    har(g, r'Vilket tal motsvarar \(3{,}1\cdot10^{-2}\)?')
    return enkel([
        li(r'\(3{,}1\cdot10^{-2}\) betyder 3,1 delat med 100',
           p(r'\(10^{-2}\) är en hundradel:'), mt(r'10^{-2}=\frac{1}{100}')),
        li('Dividera med 100: decimaltecknet i 3,1 flyttas 2 steg åt vänster',
           mt(r'\frac{3{,}1}{100}=0{,}031')),
    ], '0,031')


# --- Till grundpotensform ------------------------------------------------------------------------------------------

def gpf(g, fras, tal, a, n, ledtrad=None, enhet=''):
    """Ett tal skrivs i grundpotensform. Två steg: hur långt decimaltecknet flyttas och vilken exponent det ger."""
    har(g, fras)
    X, A = D(tal), D(a)
    assert A.scaleb(n) == X and 1 <= A < 10, (g['id'], tal, a, n)
    rs = g['rättSvar']
    if isinstance(rs, list):
        assert D(str(rs[0])) == A and rs[1] == n, (g['id'], rs)
    else:
        assert Decimal(str(rs)) == X, (g['id'], rs)
    k = abs(n)
    pot = Decimal(1).scaleb(k)
    riktning = 'vänster' if n > 0 else 'höger'
    s1 = li(f'Flytta decimaltecknet {k} steg åt {riktning} i {tal}, så att talfaktorn blir {a}',
            p(f'Talfaktorn {a} är minst 1 och mindre än 10.'))
    if n > 0:
        rubrik = f'{tal} är {T(pot)} gånger så stort som {a}, så exponenten blir {n}' if k <= 6 else \
            f'Decimaltecknet flyttades {k} steg åt vänster, så exponenten blir {n}'
        kontroll = mt(rf'{L(A)}\cdot{L(pot)}={L(X)}') if k <= 6 else None
    else:
        rubrik = f'{tal} är {a} delat med {T(pot)}, så exponenten blir {ex(n)}' if k <= 6 else \
            f'Decimaltecknet flyttades {k} steg åt höger, så exponenten blir {ex(n)}'
        kontroll = mt(rf'\frac{{{L(A)}}}{{{L(pot)}}}={L(X)}') if k <= 6 else \
            p('Talet är mindre än 1, så exponenten är negativ.')
    e = rf'\,\mathrm{{{enhet}}}' if enhet else ''
    delar2 = [kontroll] if kontroll else []
    s2 = li(rubrik, *delar2, mt(rf'{L(X)}{e}={L(A)}\cdot10^{{{n}}}{e}'))
    svar = rf'\({L(A)}\cdot10^{{{n}}}\)' + (f' {enhet}' if enhet else '')
    return enkel([s1, s2], svar, ledtrad)


def u_0_232(g): return gpf(g, 'Skriv 4 500 i grundpotensform.', '4 500', '4,5', 3)
def u_0_233(g): return gpf(g, 'Skriv 0,0032 i grundpotensform.', '0,0032', '3,2', -3)
def u_0_234(g): return gpf(g, 'Skriv 78 000 000 i grundpotensform.', '78 000 000', '7,8', 7)
def u_0_235(g): return gpf(g, 'Skriv 0,000045 i grundpotensform.', '0,000045', '4,5', -5)
def u_0_413(g): return gpf(g, 'Skriv 12 300 000 i grundpotensform.', '12 300 000', '1,23', 7)
def u_0_414(g): return gpf(g, 'Skriv 0,000000056 i grundpotensform.', '0,000000056', '5,6', -8)


def u_0_593(g): return gpf(g, 'Skriv 62 000 i grundpotensform.', '62 000', '6,2', 4,
                           'Var ska decimaltecknet stå för att talet framför tiopotensen ska bli 6,2?')
def u_0_594(g): return gpf(g, 'Skriv 0,00047 i grundpotensform.', '0,00047', '4,7', -4,
                           'Talet är mindre än 1. Blir exponenten då positiv eller negativ?')
def u_0_595(g): return gpf(g, 'Skriv avståndet i grundpotensform.', '9 300 000', '9,3', 6,
                           '9 300 000 är 9,3 miljoner. Vilken tiopotens är en miljon?', enhet='m')
def u_0_596(g): return gpf(g, 'Skriv 0,0812 i grundpotensform.', '0,0812', '8,12', -2,
                           'Hur många steg åt höger måste decimaltecknet flyttas för att du ska få 8,12?')
def u_0_597(g): return gpf(g, 'Skriv 154 000 000 i grundpotensform.', '154 000 000', '1,54', 8,
                           'Räkna siffrorna efter den första siffran 1. Hur många är de?')
def u_0_598(g): return gpf(g, 'Skriv 0,000006 i grundpotensform.', '0,000006', '6', -6,
                           'Talet är sex miljondelar. Vilken tiopotens är en miljondel?')
def u_0_599(g): return gpf(g, 'Skriv invånarantalet i grundpotensform.', '38 500', '3,85', 4,
                           'Var ska decimaltecknet stå för att talet framför tiopotensen ska ligga mellan 1 och 10?')
def u_0_600(g): return gpf(g, 'Skriv 0,00205 i grundpotensform.', '0,00205', '2,05', -3,
                           'Flytta decimaltecknet förbi den första siffran som inte är noll. Hur många steg blir det?')
def u_0_601(g): return gpf(g, 'Skriv 720 000 000 000 i grundpotensform.', '720 000 000 000', '7,2', 11,
                           'Räkna siffrorna efter 7 i 720 000 000 000. Hur många steg ska decimaltecknet flyttas?')
def u_0_602(g): return gpf(g, 'Skriv diametern i grundpotensform.', '0,0000000094', '9,4', -9,
                           'Räkna stegen från decimaltecknet fram till efter siffran 9. Blir exponenten positiv eller negativ?',
                           enhet='m')


def u_0_1109(g): return gpf(g, 'Skriv 0,00062 i grundpotensform.', '0,00062', '6,2', -4,
                            'Talet är mindre än 1. Hur många steg åt höger flyttas decimaltecknet till 6,2?')
def u_0_1110(g): return gpf(g, 'Skriv 62000000 i grundpotensform.', '62 000 000', '6,2', 7,
                            'Talet är 62 miljoner. Hur många steg åt vänster flyttas decimaltecknet till 6,2?')
def u_0_1111(g): return gpf(g, 'Skriv 0,0084 i grundpotensform.', '0,0084', '8,4', -3,
                            'Talet är 8,4 tusendelar. Vilken tiopotens är en tusendel?')


def u_0_326(g):
    har(g, 'Två positiva tal har summan 0,0055.')
    return enkel([
        li(r'Kalla det mindre talet \(x\): då är det större \(10x\)',
           mt(r'x+10x=11x=0{,}0055')),
        li('Dividera 0,0055 med 11',
           mt(r'x=\frac{0{,}0055}{11}=0{,}0005')),
        li(r'Det större talet är \(10x=0{,}005\), alltså 5 tusendelar',
           mt(r'0{,}005=5\cdot10^{-3}'),
           p('Kontroll:'), mt(r'0{,}005+0{,}0005=0{,}0055')),
    ], r'\(5\cdot10^{-3}\)')


# --- Normalisera och jämföra ---------------------------------------------------------------------------------------

def hl(g, fras, va, ea, hb, ledtrad):
    """Felaktig likhet va · 10^ea = hb · 10^ea: talfaktorn ändras med en faktor och exponenten ska ändras åt andra hållet."""
    har(g, fras)
    VA, HB = D(va), D(hb)
    if VA > HB:
        k = VA / HB
        d = len(str(int(k))) - 1
        eb = ea + d
        s1 = li(f'Talfaktorn går från {va} till {hb}, alltså {T(k)} gånger mindre', mt(rf'{L(VA)}={L(HB)}\cdot{L(k)}'))
        s2 = li(f'Tiopotensen ska då bli {T(k)} gånger större: exponenten {ex(ea)} ökar med {d}',
                mt(rf'{L(VA)}\cdot10^{{{ea}}}={L(HB)}\cdot10^{{{eb}}}'))
    else:
        k = HB / VA
        d = len(str(int(k))) - 1
        eb = ea - d
        s1 = li(f'Talfaktorn går från {va} till {hb}, alltså {T(k)} gånger större', mt(rf'{L(HB)}={L(VA)}\cdot{L(k)}'))
        s2 = li(f'Tiopotensen ska då bli {T(k)} gånger mindre: exponenten {ex(ea)} minskar med {d}',
                mt(rf'{L(VA)}\cdot10^{{{ea}}}={L(HB)}\cdot10^{{{eb}}}'))
    assert k == Decimal(10) ** d, (g['id'], k)
    ratt = [a['txt'] for a in g['alternativ'] if a['ratt']]
    svar = rf'\({L(HB)}\cdot10^{{{eb}}}\)'
    norm = lambda x: re.sub(r'[{}\s]', '', x)  # noqa: E731
    assert len(ratt) == 1 and norm(ratt[0]) == norm(svar), (g['id'], ratt, svar)
    return enkel([s1, s2], ratt[0] + '.', ledtrad)


def u_0_330(g): return hl(g, r'Lina skriver \(48\cdot10^4=4{,}8\cdot10^3\).', '48', 4, '4,8',
                          'Om 48 delas med 10, vad måste då hända med tiopotensen för att produkten ska vara densamma?')
def u_0_647(g): return hl(g, r'En beräkning ger \(10\cdot10^{6}\).', '10', 6, '1',
                          'Talfaktorn 10 är för stor. Om den delas med 10, vad måste hända med tiopotensen?')
def u_0_653(g): return hl(g, r'Hassan skriver \(320\cdot10^5=3{,}2\cdot10^5\).', '320', 5, '3,2',
                          'Hur många gånger mindre än 320 är 3,2?')
def u_0_654(g): return hl(g, r'Tilda skriver \(0{,}45\cdot10^6=4{,}5\cdot10^6\).', '0,45', 6, '4,5',
                          'Talfaktorn har blivit större. Hur måste tiopotensen ändras för att talet ska behålla sitt värde?')
def u_0_655(g): return hl(g, r'Noah skriver \(76\cdot10^{-3}=7{,}6\cdot10^{-3}\).', '76', -3, '7,6',
                          'Vilket tal är större, −3 eller −2? Vilken exponent ger en tio gånger större tiopotens?')
def u_0_656(g): return hl(g, r'Maja skriver \(0{,}08\cdot10^4=8\cdot10^4\).', '0,08', 4, '8',
                          'Hur många gånger större än 0,08 är 8?')
def u_0_657(g): return hl(g, r'Viktor skriver \(1250\cdot10^2=1{,}25\cdot10^2\).', '1250', 2, '1,25',
                          'Hur många steg flyttas decimaltecknet när 1250 blir 1,25?')
def u_0_658(g): return hl(g, r'Ebba skriver \(0{,}0031\cdot10^8=3{,}1\cdot10^8\).', '0,0031', 8, '3,1',
                          'Hur många steg åt höger flyttas decimaltecknet när 0,0031 blir 3,1?')
def u_0_659(g): return hl(g, r'Liam skriver \(95\cdot10^{-7}=9{,}5\cdot10^{-7}\).', '95', -7, '9,5',
                          'Talfaktorn har delats med 10. Ska exponenten −7 då bli −8 eller −6?')
def u_0_660(g): return hl(g, r'Selma skriver \(0{,}7\cdot10^{-2}=7\cdot10^{-2}\).', '0,7', -2, '7',
                          'Talfaktorn har multiplicerats med 10. Ska exponenten −2 då bli −1 eller −3?')
def u_0_661(g): return hl(g, r'Oscar skriver \(640\cdot10^{-4}=6{,}4\cdot10^{-4}\).', '640', -4, '6,4',
                          'Hur många gånger mindre än 640 är 6,4? Hur ändras då exponenten −4?')
def u_0_662(g): return hl(g, r'Alice skriver \(0{,}025\cdot10^9=2{,}5\cdot10^9\).', '0,025', 9, '2,5',
                          'Hur många gånger större än 0,025 är 2,5?')


def u_0_328(g):
    har(g, 'Vilken exponent får deras produkt när även den skrivs i grundpotensform?')
    return enkel([
        li('Multiplicera talfaktorerna för sig och tiopotenserna för sig',
           mt(r'a\cdot10^m\cdot b\cdot10^n=ab\cdot10^{m+n}')),
        li(r'Eftersom \(1\le a\lt10\) och \(1\le b\lt10\) ligger \(ab\) mellan 1 och 100',
           mt(r'1\le ab\lt100'),
           p(r'Om \(ab\lt10\) är produkten redan i grundpotensform, med exponenten \(m+n\).')),
        li(r'Om \(ab\ge10\): dela talfaktorn med 10 och öka exponenten med 1',
           p(r'Till exempel ger \(2\cdot10^3\cdot6\cdot10^4\) talfaktorn 12:'),
           mt(r'12\cdot10^{7}=1{,}2\cdot10^{8}')),
    ], r'\(m+n\) om ab &lt; 10; \(m+n+1\) om ab ≥ 10.')


def u_0_643(g):
    har(g, 'Vilken exponent får deras kvot')
    return enkel([
        li('Dividera talfaktorerna för sig och tiopotenserna för sig',
           mt(r'\frac{a\cdot10^m}{b\cdot10^n}=\frac{a}{b}\cdot10^{m-n}')),
        li(r'Eftersom \(1\le a\lt10\) och \(1\le b\lt10\) ligger \(\frac ab\) mellan 0,1 och 10',
           p(r'Om \(\frac ab\ge1\) är kvoten redan i grundpotensform, med exponenten \(m-n\).')),
        li(r'Om \(\frac ab\lt1\): multiplicera talfaktorn med 10 och minska exponenten med 1',
           p(r'Till exempel ger \(\frac{2\cdot10^7}{5\cdot10^3}\) talfaktorn 0,4:'),
           mt(r'0{,}4\cdot10^{4}=4\cdot10^{3}')),
    ], r'\(m-n\) om a/b ≥ 1; \(m-n-1\) om a/b &lt; 1.')


def u_0_644(g):
    har(g, 'Vilket av talen är inte skrivet i grundpotensform?')
    return enkel([
        li(r'I grundpotensform gäller \(1\le a\lt10\) för talfaktorn',
           p(r'Talfaktorn får vara 1, som i \(1\cdot10^{-4}\), och 9,99 och 3,05 ligger också i intervallet. '
             'Exponenten får vara vilket heltal som helst, även 0.')),
        li(r'I \(10\cdot10^{3}\) är talfaktorn 10, som är för stor',
           p('Dela talfaktorn med 10 och öka exponenten med 1:'),
           mt(r'10\cdot10^{3}=1\cdot10^{4}')),
    ], r'\(10\cdot10^{3}\).')


def u_0_645(g):
    har(g, 'Vilket villkor måste talfaktorn a uppfylla')
    return enkel([
        li('Talfaktorn får vara 1 men inte 10',
           p(r'\(1\cdot10^{3}\) är i grundpotensform. Talet \(10\cdot10^{3}\) skrivs i stället \(1\cdot10^{4}\).')),
        li('Talfaktorn får inte vara mindre än 1',
           p(r'\(0{,}5\cdot10^{3}\) skrivs i stället \(5\cdot10^{2}\). Med villkoret \(1\le a\lt10\) får varje '
             'positivt tal exakt en grundpotensform.')),
    ], r'\(1\le a&lt;10\).')


def u_0_646(g):
    har(g, r'Det multipliceras med \(10^4\).')
    return enkel([
        li(r'Multiplicera tiopotenserna genom att addera exponenterna',
           mt(r'a\cdot10^n\cdot10^4=a\cdot10^{n+4}')),
        li('Talfaktorn a ändras inte',
           p(r'Villkoret \(1\le a\lt10\) gäller fortfarande, så resultatet är redan i grundpotensform.')),
    ], r'Det är \(a\cdot10^{n+4}\) och är i grundpotensform.')


def u_0_648(g):
    har(g, 'Vilket påstående om talet 0 stämmer?')
    return enkel([
        li(r'I grundpotensform är talfaktorn minst 1',
           p(r'Både \(a\) och \(10^n\) är då positiva, så produkten \(a\cdot10^n\) är aldrig 0.')),
        li('Därför finns ingen grundpotensform för 0',
           p(r'\(10^0=1\), så \(10^0\) är inte 0, och \(0\cdot10^0\) har talfaktorn 0, som är för liten.')),
    ], '0 kan inte skrivas i grundpotensform.')


def u_0_649(g):
    har(g, r'Vilket påstående stämmer om det negativa talet \(-3{,}4\cdot10^5\)?')
    return enkel([
        li(r'Titta först på talet utan minustecken: \(3{,}4\cdot10^5\)',
           p('Talfaktorn 3,4 är minst 1 och mindre än 10, så det talet är i grundpotensform.')),
        li('Minustecknet står framför hela talet',
           p('Ett negativt tal skrivs med minustecknet först. Exponenten 5 ändras inte, eftersom den anger storleken.')),
    ], 'Det är redan skrivet i grundpotensform.')


def u_0_650(g):
    har(g, r'Talen \(4{,}5\cdot10^{8}\) och \(7{,}2\cdot10^{8}\) adderas.')
    return enkel([
        li(r'Exponenterna är lika, så talfaktorerna kan adderas',
           mt(r'4{,}5\cdot10^{8}+7{,}2\cdot10^{8}=11{,}7\cdot10^{8}')),
        li('Talfaktorn 11,7 är för stor: dela med 10 och öka exponenten med 1',
           mt(r'11{,}7\cdot10^{8}=1{,}17\cdot10^{9}')),
    ], r'\(1{,}17\cdot10^{9}\).')


def u_0_651(g):
    har(g, 'och kvadreras. När behöver resultatet normaliseras om?')
    return enkel([
        li('Kvadrera talfaktorn och tiopotensen för sig',
           mt(r'(a\cdot10^n)^2=a^2\cdot10^{2n}')),
        li(r'Talfaktorn \(a^2\) är för stor när \(a^2\ge10\)',
           mt(r'a\ge\sqrt{10}\approx3{,}16'),
           p(r'Till exempel ger \(4\cdot10^2\) i kvadrat \(16\cdot10^4=1{,}6\cdot10^5\), men \(2\cdot10^2\) i '
             r'kvadrat ger \(4\cdot10^4\), som redan är i grundpotensform.')),
    ], r'När \(a\ge\sqrt{10}\).')


def u_0_652(g):
    har(g, 'Hur avgör man vilket som är störst?')
    return enkel([
        li('En högre exponent ger alltid ett större tal',
           p(r'Talfaktorn är mindre än 10, så även \(9{,}9\cdot10^{5}\) är mindre än \(1\cdot10^{6}\):'),
           mt(r'9{,}9\cdot10^{5}=990\,000\lt1\,000\,000')),
        li('Vid lika exponent avgör talfaktorn',
           mt(r'3{,}2\cdot10^{4}\lt5{,}1\cdot10^{4}')),
    ], 'Jämför exponenterna först, talfaktorerna bara vid lika exponent.')


# --- Tillämpningar -------------------------------------------------------------------------------------------------

def u_0_1151(g):
    har(g, 'Avståndet från solen till jorden är')
    assert g['t'].count(' Svara i minuter och sekunder.') == 1
    t = g['t'].replace('Hur lång tid tar det för ljuset från solen att nå jorden? Svara i minuter och sekunder.',
                       'Hur lång tid, i minuter och sekunder, tar det för ljuset från solen att nå jorden?')
    assert t != g['t']
    return enkel([
        li(r'Tid är sträcka delat med fart: \(t=\frac{s}{v}\)',
           mt(r't=\frac{1{,}496\cdot10^{11}}{2{,}998\cdot10^{8}}')),
        li('Dividera talfaktorerna och tiopotenserna för sig',
           mt(r't=\frac{1{,}496}{2{,}998}\cdot10^{3}\,\mathrm{s}'),
           mt(r't\approx0{,}4990\cdot10^{3}\,\mathrm{s}\approx499\,\mathrm{s}')),
        li('Dela upp 499 s i hela minuter och sekunder',
           mt(r'8\cdot60\,\mathrm{s}=480\,\mathrm{s}'), mt(r'499-480=19')),
    ], '8 minuter och 19 sekunder',
        'Räkna först ut tiden i sekunder. Hur många hela minuter ryms i den tiden?', t=t)


def u_0_1152(g):
    har(g, 'Avståndet från solen till Mars är')
    t = g['t'].replace('Hur lång tid tar det för ljuset från solen att nå Mars? Svara i minuter och sekunder.',
                       'Hur lång tid, i minuter och sekunder, tar det för ljuset från solen att nå Mars?')
    assert t != g['t']
    return enkel([
        li(r'Tid är sträcka delat med fart: \(t=\frac{s}{v}\)',
           mt(r't=\frac{2{,}28\cdot10^{11}}{3\cdot10^{8}}')),
        li('Dividera talfaktorerna och tiopotenserna för sig',
           mt(r't=\frac{2{,}28}{3}\cdot10^{3}\,\mathrm{s}'),
           mt(r't=0{,}76\cdot10^{3}\,\mathrm{s}=760\,\mathrm{s}')),
        li('Dela upp 760 s i hela minuter och sekunder',
           mt(r'12\cdot60\,\mathrm{s}=720\,\mathrm{s}'), mt(r'760-720=40')),
    ], '12 minuter och 40 sekunder',
        'Dividera 2,28 med 3 och \\(10^{11}\\) med \\(10^{8}\\) för sig. Hur många hela minuter ryms sedan i tiden?', t=t)


def u_0_1153(g):
    har(g, 'Avståndet från jorden till månen är')
    return enkel([
        li(r'Tid är sträcka delat med fart: \(t=\frac{s}{v}\)',
           mt(r't=\frac{3{,}84\cdot10^8}{3{,}0\cdot10^8}')),
        li(r'Tiopotenserna är lika och tar ut varandra',
           mt(r't=\frac{3{,}84}{3{,}0}\,\mathrm{s}=1{,}28\,\mathrm{s}')),
    ], '1,28 s')


# --- Mängdträningen 0.1386 och 0.1387: rubrikerna säger också åt vilket håll ---------------------------------------

def u_0_1386(g):
    har(g, r'a) Skriv \(5000\) i grundpotensform.')
    gam = 'Flytta decimaltecknet {} steg så att det står en siffra före det'
    return sla_ihop(
        ers(g, a=[rub(gam.format(3), r'Flytta decimaltecknet 3 steg åt vänster: 5000 = 5 · 1000')],
            b=[rub(gam.format(5), r'Flytta decimaltecknet 5 steg åt vänster: 340 000 = 3,4 · 100 000')],
            c=[rub(gam.format(3), r'Flytta decimaltecknet 3 steg åt höger: 0,007 = 7 · 0,001')],
            d=[rub(gam.format(5), r'Flytta decimaltecknet 5 steg åt höger: 0,000062 = 6,2 · 0,00001')]),
        lt_delar(g, a='Hur många nollor har 5000? Vilken tiopotens är tusen?',
                 b='Var ska decimaltecknet stå för att talet framför tiopotensen ska bli 3,4?',
                 c='0,007 är sju tusendelar. Vilken tiopotens är en tusendel?',
                 d='Hur många steg åt höger måste decimaltecknet flyttas för att du ska få 6,2?'))


def u_0_1387(g):
    har(g, r'Skriv \(72\ 000\) i grundpotensform.')
    d = ers(g, _=[rub('Flytta decimaltecknet 4 steg så att det står en siffra före det',
                      'Flytta decimaltecknet 4 steg åt vänster: 72 000 = 7,2 · 10 000')])
    d['ledtrad'] = p('72 000 är 72 tusen. Var ska decimaltecknet stå för att talet framför tiopotensen ska bli 7,2?')
    return d


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
