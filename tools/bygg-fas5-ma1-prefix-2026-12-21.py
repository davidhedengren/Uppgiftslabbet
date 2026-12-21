r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `prefix` (2026-12-21).

Ändringar:
- Tjugoen enkla omvandlingar hade mallrubrikerna ”Använd sambandet mellan enheterna”/”Använd prefixets betydelse” och
  ”Omvandla talvärdet”. Nu står sambandet i första rubriken (”1 kW = 1 000 W”), och den andra säger åt vilket håll talet
  ändras (”Watt är mindre, så talet 3,2 blir större”).
- Felläsningarna av prefix (0.412, 0.673–0.682) hade bara en svarsrad. Nu skrivs båda värdena med tiopotenser och
  kvoten visar hur många gånger för stort eller litet värdet blir. ”han”/”hon” i frågorna är ersatt med namnen.
- Staplarna med två skikt (0.663–0.672) och kapningen med spill (0.417, 0.683–0.692) hade samma tre mallrubriker och
  mallmeningar. Nu har rubrikerna uppgiftens tal, och svaret säger vad som räknas (lock, väggskivor, bitar …).
- 0.244, 0.246, 0.249, 0.327, 0.628, 0.633, 0.757, 0.1071, 0.1072 och provvarianterna 0.1097–0.1099 fick steg med rubriker.
- ”Skriv mängderna i samma enhet” i 0.624–0.632 säger nu vad som skrivs om. Mängdträningen 0.1381–0.1383 säger med vilket
  tal man multiplicerar eller dividerar.
- Delade ledtrådar och mallledtrådar (”Blir talvärdet större eller mindre när du byter …”, ”Börja med att skriva båda
  mängderna i samma enhet”, ”Räkna först ut vad som går åt per enhet tid …”) är ersatta med egna.
- Låsta värden behålls: decimalformen i 0.244 och 0.246, figuren i 0.629, ”16 s” i 0.633, ”4,5 MW” i 0.757, svaren i
  0.1261–0.1265 och formatet i 0.1383.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-prefix-2026-12-21.py [--skriv]
"""
import re
import sys
from decimal import Decimal
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers, rub, lt_delar, delf, sla_ihop  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'prefix'
GAMLA = {'Använd sambandet mellan enheterna', 'Använd prefixets betydelse', 'Omvandla talvärdet',
         'Omvandla det givna värdet'}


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
    g, d = _delar(x)
    return ' '.join(g) + (',' + d if d else '')


def L(x):
    g, d = _delar(x)
    return r'\,'.join(g) + ('{,}' + d if d else '')


def D(text):
    return Decimal(str(text).replace(' ', '').replace(',', '.'))


def byt_t(g, *par):
    t = g['t']
    for o, n in par:
        assert t.count(o) == 1, (g['id'], o)
        t = t.replace(o, n)
    return t


# --- Enkla omvandlingar: sambandet och åt vilket håll talet ändras --------------------------------------------------

def tva(g, fras, samband, riktning, ledtrad=None):
    har(g, fras)
    gamla = re.findall(r'<p class="facit-rubrik">(.*?)</p>', g['s'])
    assert len(gamla) == 2 and set(gamla) <= GAMLA, (g['id'], gamla)
    d = ers(g, _=[rub(gamla[0], samband), rub(gamla[1], riktning)])
    if ledtrad:
        d['ledtrad'] = p(ledtrad)
    return d


def u_0_240(g): return tva(g, 'Omvandla 3,2 kW till W.', '1 kW = 1 000 W', 'Watt är mindre, så talet 3,2 blir större')
def u_0_241(g): return tva(g, 'Hur många ampere är 450 mA?', '1 mA = 0,001 A', 'Ampere är större, så talet 450 blir mindre')
def u_0_242(g): return tva(g, 'Omvandla 0,075 MW till kW.', '1 MW = 1 000 kW', 'Kilowatt är mindre, så talet 0,075 blir större')
def u_0_243(g): return tva(g, 'Hur många meter är 2,4 mm?', '1 mm = 0,001 m', 'Meter är större, så talet 2,4 blir mindre')
def u_0_245(g): return tva(g, 'Omvandla 0,36 kV till V.', '1 kV = 1 000 V', 'Volt är mindre, så talet 0,36 blir större')
def u_0_247(g): return tva(g, 'Hur många kilowatt är 7500 W?', '1 000 W = 1 kW', 'Kilowatt är större, så talet 7 500 blir mindre')
def u_0_248(g): return tva(g, 'Kim ska omvandla 0,0045 A till mA.', '1 A = 1 000 mA',
                           'Milliampere är mindre, så talet 0,0045 blir större')
def u_0_250(g): return tva(g, 'Omvandla 0,015 m till mm.', '1 m = 1 000 mm', 'Millimeter är mindre, så talet 0,015 blir större')
def u_0_251(g): return tva(g, 'Hur många milligram är 640 µg?', '1 mg = 1 000 µg', 'Milligram är större, så talet 640 blir mindre')


def u_0_613(g): return tva(g, 'Hur många meter är 4,7 km?', '1 km = 1 000 m', 'Meter är mindre, så talet 4,7 blir större',
                           'Hur många meter är en kilometer?')
def u_0_614(g): return tva(g, 'Omvandla 250 mg till gram.', '1 g = 1 000 mg', 'Gram är större, så talet 250 blir mindre',
                           'Hur många milligram går det på ett gram?')
def u_0_615(g): return tva(g, 'Hur många kilowatt är det?', '1 MW = 1 000 kW', 'Kilowatt är mindre, så talet 0,85 blir större',
                           'Mega betyder miljon och kilo tusen. Hur många kilowatt är en megawatt?')
def u_0_616(g): return tva(g, 'Omvandla 62 µm till mm.', '1 mm = 1 000 µm', 'Millimeter är större, så talet 62 blir mindre',
                           'Hur många mikrometer ryms på en millimeter?')
def u_0_617(g): return tva(g, 'Hur många MB är det?', '1 GB = 1 000 MB', 'Megabyte är mindre, så talet 3,4 blir större',
                           'Giga är tusen gånger mega. Ska talet 3,4 bli större eller mindre?')
def u_0_618(g): return tva(g, 'Omvandla 750 mL till L.', '1 L = 1 000 mL', 'Liter är större, så talet 750 blir mindre',
                           'Hur många milliliter rymmer en literflaska?')
def u_0_619(g): return tva(g, 'Hur många millisekunder är 0,042 s?', '1 s = 1 000 ms',
                           'Millisekunder är mindre, så talet 0,042 blir större', 'Hur många millisekunder är en sekund?')
def u_0_620(g): return tva(g, 'Omvandla 18 cm till meter.', '1 m = 100 cm', 'Meter är större, så talet 18 blir mindre',
                           'Centi betyder hundradel. Hur många centimeter är en meter?')
def u_0_621(g): return tva(g, 'Hur många newton är 2,6 kN?', '1 kN = 1 000 N', 'Newton är mindre, så talet 2,6 blir större',
                           'Kilo betyder tusen. Ska talet 2,6 bli större eller mindre?')
def u_0_622(g): return tva(g, 'Omvandla 95 nm till µm.', '1 µm = 1 000 nm', 'Mikrometer är större, så talet 95 blir mindre',
                           'Nano är en miljarddel och mikro en miljondel. Hur många nanometer är en mikrometer?')
def u_0_754(g): return tva(g, 'Hur många meter är 3 km?', '1 km = 1 000 m', 'Meter är mindre, så talet 3 blir större',
                           'Kilo betyder tusen. Ska talet bli större eller mindre när enheten är meter?')
def u_0_755(g): return tva(g, 'Hur många milligram är 2,5 g?', '1 g = 1 000 mg', 'Milligram är mindre, så talet 2,5 blir större',
                           'Milli betyder tusendel. Hur många milligram är ett gram?')
def u_0_756(g): return tva(g, 'Hur många mikrometer (µm) är 3 mm?', '1 mm = 1 000 µm',
                           'Mikrometer är mindre, så talet 3 blir större',
                           'Mikro är tusen gånger mindre än milli. Ska talet bli större eller mindre?')


def u_0_244(g):
    har(g, 'Ett hårstrå är 8,5 µm tjockt.')
    return enkel([
        li(r'Mikro betyder en miljondel: 1 µm = \(10^{-6}\) m',
           mt(r'8{,}5\,\mu\mathrm{m}=8{,}5\cdot10^{-6}\,\mathrm{m}')),
        li('Dividera 8,5 med en miljon: decimaltecknet flyttas 6 steg åt vänster',
           mt(r'8{,}5\cdot10^{-6}=0{,}0000085')),
    ], '0,0000085 m')


def u_0_246(g):
    har(g, 'En radiostation sänder på frekvensen 5,2 MHz.')
    return enkel([
        li('Mega betyder en miljon: 1 MHz = 1 000 000 Hz', mt(r'5{,}2\,\mathrm{MHz}=5{,}2\cdot1\,000\,000\,\mathrm{Hz}')),
        li('Multiplicera 5,2 med en miljon: decimaltecknet flyttas 6 steg åt höger',
           mt(r'5{,}2\cdot1\,000\,000=5\,200\,000')),
    ], '5 200 000 Hz')


def u_0_249(g):
    har(g, 'En processor har klockfrekvensen 2,8 GHz.')
    return enkel([
        li(r'Giga är \(10^9\) och mega \(10^6\), så 1 GHz = 1 000 MHz', mt(r'\frac{10^9}{10^6}=10^3=1000')),
        li('Megahertz är mindre, så talet 2,8 multipliceras med 1 000', mt(r'2{,}8\cdot1000=2800\,\mathrm{MHz}')),
    ], '2 800 MHz')


def u_0_757(g):
    har(g, 'Hur många megawatt (MW) är 4 500 kW?')
    return enkel([
        li('Mega är tusen gånger kilo, så 1 MW = 1 000 kW', mt(r'1\,\mathrm{MW}=1\,000\,000\,\mathrm{W}=1000\,\mathrm{kW}')),
        li('Megawatt är större, så talet 4 500 divideras med 1 000', mt(r'\frac{4\,500}{1\,000}=4{,}5\,\mathrm{MW}')),
    ], '4,5 MW')


def u_0_1071(g):
    har(g, r'Skriv \(0{,}045\) Mg i hektogram.')
    return enkel([
        li(r'Skriv 0,045 Mg i gram: 1 Mg = \(10^6\) g', mt(r'0{,}045\cdot10^6\,\mathrm{g}=45\,000\,\mathrm{g}')),
        li('Skriv 45 000 g i hektogram: 1 hg = 100 g', mt(r'\frac{45\,000}{100}=450\,\mathrm{hg}')),
        li('Kontrollera via kilogram', p('0,045 Mg är 45 kg, och 1 kg är 10 hg. Då är 45 kg lika med 450 hg.')),
    ], '450 hg')


def u_0_1072(g):
    har(g, 'Tre provrör innehåller 3 500 µl, 0,4 cl respektive 3,2 ml vätska.')
    return enkel([
        li('Skriv allt i milliliter: 1 ml = 1 000 µl och 1 cl = 10 ml',
           mt(r'3\,500\,\mu\mathrm{l}=3{,}5\,\mathrm{ml}'), mt(r'0{,}4\,\mathrm{cl}=4\,\mathrm{ml}')),
        li('Jämför de tre mängderna i milliliter', mt(r'3{,}2\lt3{,}5\lt4'),
           p('Talet 0,4 ser minst ut, men centiliter är den största av enheterna.')),
    ], '4 ml')


# --- Felläst prefix: hur många gånger för stort eller litet ---------------------------------------------------------

PRE = {'G': 9, 'M': 6, 'k': 3, '': 0, 'm': -3, 'µ': -6, 'n': -9}


def U(pre, enh):
    return (r'\mu\mathrm{' + enh + '}') if pre == 'µ' else (r'\mathrm{' + pre + enh + '}')


def fel(g, fras, tal, rp, fp, enh, ledtrad=None, t=()):
    har(g, fras)
    er, ef = PRE[rp], PRE[fp]
    d = ef - er
    rader = [mt(rf'{L(D(tal))}\,{U(pre, enh)}={L(D(tal))}\cdot10^{{{e}}}\,\mathrm{{{enh}}}')
             for pre, e in ((rp, er), (fp, ef)) if e != 0]
    if 0 in (er, ef):
        rader.append(p(f'{tal} {enh} har inget prefix.'))
    s1 = li(f'Skriv {tal} {rp}{enh} och {tal} {fp}{enh} med tiopotenser', *rader)
    if d > 0:
        s2 = li(rf'Värdet {tal} {fp}{enh} är \(10^{{{d}}}\) gånger för stort',
                mt(rf'\frac{{10^{{{ef}}}}}{{10^{{{er}}}}}=10^{{{d}}}'))
        ord_ = 'för stor'
    else:
        s2 = li(rf'Värdet {tal} {fp}{enh} är \(10^{{{-d}}}\) gånger för litet',
                mt(rf'\frac{{10^{{{er}}}}}{{10^{{{ef}}}}}=10^{{{-d}}}'))
        ord_ = 'för liten'
    ratt = [a['txt'] for a in g['alternativ'] if a['ratt']]
    assert len(ratt) == 1 and re.search(rf'10\^\{{?{abs(d)}\}}?\\\) gånger {ord_}', ratt[0]), (g['id'], ratt, d)
    ut = enkel([s1, s2], ratt[0], ledtrad)
    if t:
        ut['t'] = byt_t(g, *t)
    return ut


def u_0_412(g): return fel(g, 'En laddare drar effekten 2 mW.', '2', 'm', 'M', 'W',
                           t=[('effekten han räknar med', 'effekten Elias räknar med')])
def u_0_673(g): return fel(g, 'En pipett tar upp 5 µL', '5', 'µ', 'm', 'L',
                           'Skriv både 5 µL och 5 mL i liter. Hur många gånger större är det ena?',
                           t=[('volymen hon räknar med', 'volymen Saga räknar med')])
def u_0_674(g): return fel(g, 'En sats väger 3 kg', '3', 'k', 'm', 'g',
                           'Är milligram större eller mindre än kilogram, och hur många gånger?',
                           t=[('massan han räknar med', 'massan Ali räknar med')])
def u_0_675(g): return fel(g, 'En detalj i ett datorchip är 8 nm bred.', '8', 'n', 'm', 'm',
                           'Nano är \\(10^{-9}\\) och milli \\(10^{-3}\\). Är millimeter större eller mindre än nanometer?')
def u_0_676(g): return fel(g, 'En fil är 250 MB stor.', '250', 'M', 'k', 'B',
                           'Är kilobyte större eller mindre än megabyte, och hur många gånger?',
                           t=[('när hon räknar på nedladdningen', 'när nedladdningen beräknas'),
                              ('filstorleken hon räknar med', 'filstorleken Wilma räknar med')])
def u_0_677(g): return fel(g, 'En fördröjning i ett nätverk är 4 ms', '4', 'm', '', 's',
                           'Vilken är störst av sekund och millisekund, och hur många gånger?')
def u_0_678(g): return fel(g, 'En dos av ett läkemedel är 12 µg', '12', 'µ', '', 'g', 'Hur många mikrogram är ett gram?')
def u_0_679(g): return fel(g, 'Strömmen genom en lysdiod är 7 mA', '7', 'm', 'µ', 'A',
                           'Är mikroampere större eller mindre än milliampere?',
                           t=[('strömmen han räknar med', 'strömmen Adam räknar med')])
def u_0_680(g): return fel(g, 'Ett kraftverk ger 0,5 GW', '0,5', 'G', 'k', 'W', 'Vilka tiopotenser står G och k för?')
def u_0_681(g): return fel(g, 'En spalt är 60 mm bred.', '60', 'm', 'µ', 'm', 'Hur många mikrometer är en millimeter?',
                           t=[('bredden hon räknar med', 'bredden Lova räknar med')])
def u_0_682(g): return fel(g, 'Ett prov innehåller 9 ng av ett ämne.', '9', 'n', 'm', 'g', 'Vilka tiopotenser står n och m för?')


# --- Staplar med två skikt ------------------------------------------------------------------------------------------

def skikt(g, fras, omv_text, omv, a, b, H, en, pl, ledtrad):
    """omv: LaTeX-rader för omvandlingarna. a, b: skiktens tjocklek i mm. H: högsta höjd i mm. en: ”Ett lock är {} mm
    tjockt”."""
    har(g, fras)
    A, B, HH = D(a), D(b), D(H)
    s = A + B
    n = int(HH / s)
    assert n == g['rättSvar'] and n * s <= HH < (n + 1) * s, (g['id'], n)
    return enkel([
        li(f'Skriv {omv_text} i millimeter', *[mt(r) for r in omv]),
        li(en.format(T(s)), mt(rf'{L(A)}+{L(B)}={L(s)}\,\mathrm{{mm}}')),
        li(f'{n} {pl} ryms, men inte {n + 1}',
           mt(rf'{n}\cdot{L(s)}={L(n * s)}\le{L(HH)}'), mt(rf'{n + 1}\cdot{L(s)}={L((n + 1) * s)}\gt{L(HH)}')),
    ], f'Som mest {n} {pl}.', ledtrad)


MM = r'\,\mathrm{mm}'


def u_0_663(g): return skikt(g, 'Ett lock består av ett lager papper', '60 µm', [r'60\,\mu\mathrm{m}=0{,}06' + MM],
                             '0,15', '0,06', '3', 'Ett lock är {} mm tjockt', 'lock', 'Hur tjockt är ett lock i millimeter?')
def u_0_664(g): return skikt(g, 'En väggskiva består av en träskiva', '2,5 cm och 0,5 m',
                             [r'2{,}5\,\mathrm{cm}=25' + MM, r'0{,}5\,\mathrm{m}=500' + MM], '25', '4', '500',
                             'En väggskiva är {} mm tjock', 'väggskivor',
                             'Skriv alla mått i millimeter. Hur tjock är en väggskiva?')
def u_0_665(g): return skikt(g, 'Ett skyddsglas till en mobil består av', '350 µm', [r'350\,\mu\mathrm{m}=0{,}35' + MM],
                             '0,8', '0,35', '25', 'Ett skyddsglas är {} mm tjockt', 'skyddsglas',
                             'Hur många millimeter är 350 µm?')
def u_0_666(g): return skikt(g, 'På ett kretskort läggs ett kopparlager', '12 µm', [r'12\,\mu\mathrm{m}=0{,}012' + MM],
                             '0,012', '0,004', '0,5', 'Ett dubbelt skikt är {} mm tjockt', 'dubbla skikt',
                             'Hur många millimeter är 12 µm?')
def u_0_667(g): return skikt(g, 'Ett golv läggs med laminat', '8 cm', [r'8\,\mathrm{cm}=80' + MM], '3,2', '0,9', '80',
                             'En golvbit med matta är {} mm tjock', 'golvbitar',
                             'Hur många millimeter hög får högen vara?')
def u_0_668(g): return skikt(g, 'En trätrall består av en planka', '0,045 m och 1,2 m',
                             [r'0{,}045\,\mathrm{m}=45' + MM, r'1{,}2\,\mathrm{m}=1\,200' + MM], '45', '15', '1200',
                             'En trall är {} mm tjock', 'trallar', 'Skriv plankans tjocklek och förrådets höjd i millimeter.')
def u_0_669(g): return skikt(g, 'Ett busskort består av ett plastkort', '250 µm', [r'250\,\mu\mathrm{m}=0{,}25' + MM],
                             '0,25', '0,1', '9', 'Ett busskort med film är {} mm tjockt', 'busskort',
                             'Hur tjockt är ett busskort med skyddsfilm, i millimeter?')
def u_0_670(g): return skikt(g, 'En bänkskiva består av en träskiva', '1,8 cm och 0,75 m',
                             [r'1{,}8\,\mathrm{cm}=18' + MM, r'0{,}75\,\mathrm{m}=750' + MM], '18', '6', '750',
                             'En bänkskiva med filtmatta är {} mm tjock', 'bänkskivor',
                             'Hur tjock är en bänkskiva med filtmatta, i millimeter?')
def u_0_671(g): return skikt(g, 'Ett kuvert består av en kartongbit', '900 µm och 4,5 cm',
                             [r'900\,\mu\mathrm{m}=0{,}9' + MM, r'4{,}5\,\mathrm{cm}=45' + MM], '0,6', '0,9', '45',
                             'Ett kuvert är {} mm tjockt', 'kuvert', 'Skriv bubbelfilmens tjocklek och lådans höjd i millimeter.')
def u_0_672(g): return skikt(g, 'Ett etikettark består av ett papper', '75 µm', [r'75\,\mu\mathrm{m}=0{,}075' + MM],
                             '0,125', '0,075', '2,4', 'Ett ark är {} mm tjockt', 'ark',
                             'Hur många millimeter är 75 µm? Hur tjockt blir ett ark?')


# --- Kapning med spill ----------------------------------------------------------------------------------------------

def kap(g, fras, Lm, bit, spill, ord_, pl, ledtrad=None, t=()):
    har(g, fras)
    LM, BIT, SP = D(Lm), D(bit), D(spill)
    Lmm = LM * 1000
    tot = BIT + SP
    kvot = Lmm / tot
    n = int(kvot)
    assert n == g['rättSvar'], (g['id'], n)
    steg = [li(f'Skriv {Lm} m i millimeter', mt(rf'{L(LM)}\,\mathrm{{m}}={L(Lmm)}{MM}')),
            li(f'Varje {ord_} tar {bit} mm plus {spill} mm spill', mt(rf'{L(BIT)}+{L(SP)}={L(tot)}{MM}'))]
    if kvot == n:
        steg.append(li(f'Dela {T(Lmm)} mm med {T(tot)} mm', mt(rf'\frac{{{L(Lmm)}}}{{{L(tot)}}}={n}'),
                       p('Divisionen går jämnt upp, så hela längden används.')))
    else:
        steg.append(li(f'{n} {pl} ryms, men inte {n + 1}',
                       mt(rf'\frac{{{L(Lmm)}}}{{{L(tot)}}}\approx{L(kvot.quantize(Decimal("0.01")))}'),
                       mt(rf'{n}\cdot{L(tot)}={L(n * tot)}\le{L(Lmm)}'),
                       mt(rf'{n + 1}\cdot{L(tot)}={L((n + 1) * tot)}\gt{L(Lmm)}')))
    ut = enkel(steg, f'{n} hela {pl}.', ledtrad)
    if t:
        ut['t'] = byt_t(g, *t)
    return ut


def u_0_417(g): return kap(g, 'En tråd är 1,05 m lång.', '1,05', '2,5', '0,5', 'bit', 'bitar')
def u_0_683(g): return kap(g, 'En tråd är 2,4 m lång.', '2,4', '3', '0,4', 'bit', 'bitar')
def u_0_684(g): return kap(g, 'En metallstång är 0,96 m lång.', '0,96', '5', '1', 'bit', 'bitar',
                           'Hur många millimeter är stången, och hur mycket går åt för varje bit med sågspåret?')
def u_0_685(g): return kap(g, 'En list är 1,5 m lång', '1,5', '4,5', '0,5', 'distans', 'distanser',
                           'Varje distans kostar 4,5 mm plus spillet. Hur lång är listen i millimeter?')
def u_0_686(g): return kap(g, 'som är 3,2 m lång i bitar som är 7 mm långa', '3,2', '7', '1', 'bit', 'bitar',
                           'Hur mycket plast går åt till en bit när lasern bränner bort 1 mm?')
def u_0_687(g): return kap(g, 'En kabel som är 0,84 m lång', '0,84', '2', '0,8', 'bit', 'bitar',
                           'Hur lång är kabeln i millimeter?')
def u_0_688(g): return kap(g, 'En metallstång är 2,1 m lång. Ellen sågar den', '2,1', '6', '1', 'bit', 'bitar',
                           'Hur mycket av stången försvinner för varje bit som Ellen sågar av?',
                           t=[('Hur många hela bitar kan hon få?', 'Hur många hela bitar kan Ellen få?')])
def u_0_689(g): return kap(g, 'En list är 1,26 m lång', '1,26', '3,5', '0,7', 'distans', 'distanser',
                           'Hur många millimeter går åt till en distans, spillet inräknat?')
def u_0_690(g): return kap(g, 'som är 0,72 m lång i bitar som är 1,5 mm långa', '0,72', '1,5', '0,3', 'bit', 'bitar',
                           'Skriv remsans längd i millimeter. Hur mycket går åt per bit?')
def u_0_691(g): return kap(g, 'En kabel som är 4,5 m lång', '4,5', '9', '1', 'bit', 'bitar',
                           'Varje bit tar 9 mm plus spillet. Hur lång är kabeln i millimeter?')
def u_0_692(g): return kap(g, 'En metallstång är 1,68 m lång.', '1,68', '4', '0,8', 'bit', 'bitar',
                           'Hur lång är stången i millimeter? Hur mycket tar varje bit med sågspåret?')


# --- Omgångar, brickor och tid --------------------------------------------------------------------------------------

SAMMA = 'Skriv mängderna i samma enhet'


def samma(g, fras, ny, ledtrad):
    har(g, fras)
    return dict(ers(g, _=[rub(SAMMA, ny)]), ledtrad=p(ledtrad))


def u_0_623(g):
    har(g, 'Ett laboratorium har 0,024 g av ett ämne.')
    return dict(ledtrad=p('Hur många mikrogram är 0,024 g?'))


def u_0_624(g): return samma(g, 'En flaska innehåller 1,2 L vätska.', 'Skriv 1,2 L i milliliter',
                             'Hur många milliliter finns i flaskan? Hur många prov räcker det till?')
def u_0_625(g): return samma(g, 'Ett apotek har 0,5 kg pulver.', 'Skriv 0,5 kg i milligram',
                             'Hur många milligram är ett kilogram?')
def u_0_626(g): return samma(g, 'Ett minneskort rymmer 2,5 MB', 'Skriv 2,5 MB i kilobyte',
                             'Hur många bilder på 8 kB ryms? Bara hela bilder räknas.')
def u_0_627(g): return samma(g, 'En rulle innehåller 0,9 m tråd.', 'Skriv 0,9 m i millimeter',
                             'Hur många millimeter tråd finns på rullen?')
def u_0_629(g): return samma(g, 'En tillverkare har 4,8 g av ett ämne till tabletter.', 'Skriv 4,8 g i milligram',
                             'Hur många tabletter på 120 mg kan tillverkas av ämnet?')
def u_0_630(g): return samma(g, 'En hårddisk har 6 GB ledigt', 'Skriv 6 GB i megabyte',
                             'Hur många filmer på 250 MB ryms på hårddisken?')
def u_0_631(g): return samma(g, 'En kabel är 1,4 m lång.', 'Skriv 1,4 m i millimeter',
                             'Hur många uttag räcker kabeln till om varje kräver 35 mm?')
def u_0_632(g): return samma(g, 'En sats väger 0,036 kg.', 'Skriv 0,036 kg i milligram',
                             'Hur många milligram väger satsen? Hur många doser blir det?')


def u_0_628(g):
    har(g, 'En behållare rymmer 0,018 L.')
    return enkel([
        li('Skriv 0,018 L i mikroliter: 1 L = 1 000 000 µL', mt(r'0{,}018\,\mathrm{L}=18\,000\,\mu\mathrm{L}')),
        li('Dela 18 000 µL med 45 µL för att få antalet droppar', mt(r'\frac{18\,000}{45}=400')),
        li('40 droppar per serie ger antalet serier', mt(r'\frac{400}{40}=10')),
    ], '10 hela serier.', 'Hur många mikroliter rymmer behållaren?')


def u_0_327(g):
    har(g, 'En mätare gör 250 mätningar per sekund')
    return enkel([
        li('På en sekund sparas 250 · 2 400 byte', mt(r'250\cdot2\,400=600\,000\,\mathrm{byte}')),
        li('9 MB är 9 000 000 byte', mt(r'9\cdot1\,000\,000=9\,000\,000\,\mathrm{byte}')),
        li('Dela minnet med det som sparas per sekund', mt(r'\frac{9\,000\,000}{600\,000}=15')),
    ], '15 s')


def u_0_633(g):
    har(g, 'En mätare sparar 1 800 byte per mätning')
    return enkel([
        li('På en sekund sparas 400 · 1 800 byte', mt(r'400\cdot1\,800=720\,000\,\mathrm{byte}')),
        li('12 MB är 12 000 000 byte', mt(r'12\cdot1\,000\,000=12\,000\,000\,\mathrm{byte}')),
        li('Dela och avrunda nedåt till hela sekunder', mt(r'\frac{12\,000\,000}{720\,000}\approx16{,}67'),
           p('Efter 17 s skulle minnet behöva 12 240 000 byte, och det ryms inte.')),
    ], '16 s', 'Hur många byte sparas på en sekund?')


def lt(g, fras, text):
    har(g, fras)
    return dict(ledtrad=p(text))


def u_0_634(g): return lt(g, 'En logg skriver 2,5 kB per rad', 'Hur många kilobyte skrivs varje sekund? Hur många kilobyte är 9 MB?')
def u_0_635(g): return lt(g, 'En pump doserar 3,2 mL per minut.', 'Hur många milliliter rymmer tanken?')
def u_0_636(g): return lt(g, 'En kamera lagrar 6 kB per bild', 'Hur mycket lagrar kameran på en sekund, i kilobyte?')
def u_0_637(g): return lt(g, 'En videoinspelning tar 4 MB per minut.', 'Hur många megabyte rymmer kortet?')
def u_0_638(g): return lt(g, 'En burk innehåller 0,336 g verksam substans.', 'Hur många milligram tar patienten varje dag?')
def u_0_639(g): return lt(g, 'En flaska rymmer 1,5 L.', 'Hur många sprutor räcker flaskan till?')
def u_0_640(g): return lt(g, 'En maskin drar in 0,25 mm tråd per varv', 'Hur många millimeter tråd går åt på en sekund?')
def u_0_641(g): return lt(g, 'En fil som är 18 MB laddas ned', 'Hur många kilobyte är filen?')


# --- Provvarianterna 0.1097–0.1099 ----------------------------------------------------------------------------------

def u_0_1097(g):
    har(g, r'a) \(3{,}4\,\text{kW}\) = ______ W')
    return delf(g,
                ([li('Kilo betyder tusen: 1 kW = 1 000 W', mt(r'3{,}4\cdot1000=3400\,\mathrm{W}'))], '3 400 W',
                 'Ska talet 3,4 bli större eller mindre när enheten blir watt?'),
                ([li(r'\(6{,}2\cdot10^{-2}\) s är 0,062 s', mt(r'6{,}2\cdot10^{-2}=0{,}062')),
                  li('1 s = 1 000 ms, så multiplicera med 1 000', mt(r'0{,}062\cdot1000=62\,\mathrm{ms}'))], '62 ms',
                 'Skriv först tiden som ett decimaltal i sekunder. Hur många millisekunder är en sekund?'))


def u_0_1098(g):
    har(g, r'a) \(2{,}6\,\text{kW}\) = ______ W')
    return delf(g,
                ([li('Kilo betyder tusen: 1 kW = 1 000 W', mt(r'2{,}6\cdot1000=2600\,\mathrm{W}'))], '2 600 W',
                 'Hur många watt är en kilowatt?'),
                ([li(r'\(4{,}8\cdot10^{-2}\) s är 0,048 s', mt(r'4{,}8\cdot10^{-2}=0{,}048')),
                  li('1 s = 1 000 ms, så multiplicera med 1 000', mt(r'0{,}048\cdot1000=48\,\mathrm{ms}'))], '48 ms',
                 'Exponenten −2 betyder hundradelar. Skriv tiden i sekunder först.'))


def u_0_1099(g):
    har(g, r'a) \(0{,}45\,\text{MW}\) = ______ kW')
    return delf(g,
                ([li('Mega är tusen gånger kilo: 1 MW = 1 000 kW', mt(r'0{,}45\cdot1000=450\,\mathrm{kW}'))], '450 kW',
                 'Mega är tusen gånger kilo. Ska talet 0,45 bli större eller mindre?'),
                ([li(r'\(10^{-3}\) s är 1 ms, så \(7{,}5\cdot10^{-3}\) s är 7,5 ms',
                     mt(r'7{,}5\cdot10^{-3}\,\mathrm{s}=0{,}0075\,\mathrm{s}=7{,}5\,\mathrm{ms}'))], '7,5 ms',
                 'Vilket prefix motsvarar \\(10^{-3}\\)?'))


# --- Mängdträningen 0.1381–0.1383: med vilket tal man multiplicerar eller dividerar ---------------------------------

def u_0_1381(g):
    har(g, r'a) Skriv \(4\ \text{km}\) i m.')
    return ers(g,
               a=[rub('Flytta decimaltecknet 3 steg åt höger', 'Multiplicera 4 med 1 000: decimaltecknet flyttas 3 steg åt höger')],
               b=[rub('Flytta decimaltecknet 3 steg åt vänster', 'Dividera 350 med 1 000: decimaltecknet flyttas 3 steg åt vänster')],
               c=[rub('Flytta decimaltecknet 6 steg åt höger', 'Multiplicera 2,5 med en miljon: decimaltecknet flyttas 6 steg åt höger')],
               d=[rub('Flytta decimaltecknet 6 steg åt vänster', 'Dividera 80 med en miljon: decimaltecknet flyttas 6 steg åt vänster')])


def u_0_1382(g):
    har(g, r'a) Skriv \(12\ \text{cm}\) i m.')
    return sla_ihop(
        ers(g, a=[rub('Flytta decimaltecknet 2 steg åt vänster', 'Dividera 12 med 100: decimaltecknet flyttas 2 steg åt vänster')],
            b=[rub(r'k betyder \(10^{3}\)', r'Kilo betyder \(10^{3}\), så 1 kg = 1 000 g'),
               rub('Flytta decimaltecknet 3 steg åt höger', 'Multiplicera 0,6 med 1 000: decimaltecknet flyttas 3 steg åt höger')]),
        lt_delar(g, b='Hur många gram är ett kilogram?'))


def u_0_1383(g):
    har(g, r'Skriv \(1{,}5\ \text{GW}\) i W.')
    return ers(g, _=[rub('Flytta decimaltecknet 9 steg åt höger',
                         'Multiplicera 1,5 med en miljard: decimaltecknet flyttas 9 steg åt höger')])


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
