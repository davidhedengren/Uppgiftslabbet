r"""Kvalitetslyft fas 5, Ma1a kapitel 0, området `decimaltal_positionssystem` (2026-12-17).

Ändringar:
- Ett sextiotal facit hade steg utan rubriker eller bara löpande text (tallinjerna 0.01–0.43, positionsvärdena,
  jämförelserna och problemlösningen 0.884–0.1054). Nu har varje steg en rubrik med uppgiftens egna tal.
- Mallrubrikerna ”Positionssystemet: ental, tiondelar (0,1), hundradelar (0,01), tusendelar (0,001)”, ”Jämför siffra
  för siffra från vänster; fyll på med nollor …” och ”Multiplikation med 10, 100, 1 000 flyttar kommat …” (också på
  divisionen i 0.103 b) är ersatta. 0.895 hade en lista med enhetsbyten som inte hörde till uppgiften.
- 0.896 påstod att 3 och 7 före kommat ger tal minst 1,7 från 5. Med 3 blir talet högst 3,750, alltså 1,25 från 5.
- Svarsinstruktioner i uppgiftstexten (”Svara i decimalform eller bråkform.” i 0.49, ”Svara med ett tal.” i 0.61,
  ”Svara ja eller nej.” i 0.109) står nu i delkortens kgInstruktion. ”Svara med talet i mitten.” i 0.419 upprepade
  frågan och är borttaget. 0.103 a skrev 3,7 utan {,} i formeln.
- Delade ledtrådar är ersatta med egna (0.46, 0.52, 0.73, 0.79, 0.82, 0.91, 0.109, 0.115, 0.693–0.698, 0.1088–0.1090,
  0.1127–0.1129 och delkorten i 0.1343–0.1352).
- Provvarianterna 0.1088–0.1090 och 0.1127–0.1129 behåller sina parallella frågor.
- Låsta värden behålls: alternativen i 0.55 och 0.401–0.404, rättSvar och nivå i 0.1047 och rubrikerna med siffror i
  0.1343–0.1352 (ma1-kap0-mangdtraning-2026-11-06).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-decimaltal-positionssystem-2026-12-17.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor, ers, rub, lt_delar, delf, utan_fras, sla_ihop  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'decimaltal_positionssystem'


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def steg_tio(fran, till, n, steg):
    r"""Steglängden på en tallinje: (till − från)/n."""
    return mt(rf'\frac{{{till}-{fran}}}{{{n}}}={steg}')


# --- Tallinjer ---------------------------------------------------------------------------------------------------

def u_0_01(g):
    har(g, 'Sätt ut talet 0,7 på tallinjen.')
    steg = [li('Mellan 0 och 1 finns 10 lika stora steg, så ett steg är 0,1', mt(r'\frac{1}{10}=0{,}1')),
            li('0,7 är sju tiondelar', p('Gå sju steg åt höger från 0.'))]
    return enkel(steg, 'Punkten sätts vid det sjunde delstrecket efter 0.')


def u_0_04(g):
    har(g, 'Sätt ut talet 0,28 på tallinjen.')
    steg = [li('Tio steg på 0,20–0,30, så ett steg är 0,01', steg_tio('0{,}20', '0{,}30', 10, r'0{,}01')),
            li('0,28 ligger 8 hundradelar efter 0,20', mt(r'0{,}20+8\cdot0{,}01=0{,}28'))]
    return enkel(steg, 'Punkten sätts vid det åttonde delstrecket efter 0,20.')


def u_0_07(g):
    har(g, 'Sätt ut talet 0,63 på tallinjen.')
    steg = [li('Tio steg på 0,60–0,70, så ett steg är 0,01', steg_tio('0{,}60', '0{,}70', 10, r'0{,}01')),
            li('0,63 ligger 3 hundradelar efter 0,60', mt(r'0{,}60+3\cdot0{,}01=0{,}63'))]
    return enkel(steg, 'Punkten sätts vid det tredje delstrecket efter 0,60.')


def u_0_10(g):
    har(g, 'Sätt ut talet 1,04 på tallinjen.')
    steg = [li('Tio steg på 1,00–1,10, så ett steg är 0,01', mt(r'\frac{1{,}10-1{,}00}{10}=0{,}01')),
            li('1,04 ligger 4 hundradelar efter 1,00', mt(r'1{,}00+4\cdot0{,}01=1{,}04'))]
    return enkel(steg, 'Punkten sätts vid det fjärde delstrecket efter 1,00.')


def u_0_13(g):
    har(g, 'Sätt ut talet -0,4 på tallinjen.')
    steg = [li('Tallinjen går från −1,0 till 1,0 med 10 steg, så ett steg är 0,2',
               mt(r'\frac{1{,}0-(-1{,}0)}{10}=\frac{2{,}0}{10}=0{,}2')),
            li('−0,4 ligger två steg till vänster om 0', mt(r'0-2\cdot0{,}2=-0{,}4'))]
    return enkel(steg, 'Punkten sätts vid det andra delstrecket till vänster om 0.')


def u_0_16(g):
    har(g, 'Vilket tal visar den markerade punkten A')
    steg = [li('Tio steg på 0,30–0,40, så ett steg är 0,01', mt(r'\frac{0{,}40-0{,}30}{10}=0{,}01')),
            li('A ligger 6 steg efter 0,30', mt(r'0{,}30+6\cdot0{,}01=0{,}36'))]
    return enkel(steg, '0,36')


def u_0_19(g):
    har(g, 'Vilket tal visar den markerade punkten P')
    steg = [li('Tallinjen visar 2,40–2,50, så ett steg är 0,01', mt(r'\frac{2{,}50-2{,}40}{10}=0{,}01')),
            li('P ligger 7 steg efter 2,40', mt(r'2{,}40+7\cdot0{,}01=2{,}47'))]
    return enkel(steg, '2,47')


def u_0_22(g):
    har(g, 'Vilket tal visar den markerade punkten B')
    steg = [li('Fem steg från −1,5 till −1,0, så ett steg är 0,1', mt(r'\frac{-1{,}0-(-1{,}5)}{5}=\frac{0{,}5}{5}=0{,}1')),
            li('Åt höger blir talen större, även under noll', p('B ligger tre steg till höger om −1,5.'),
               mt(r'-1{,}5+3\cdot0{,}1=-1{,}2'))]
    return enkel(steg, '−1,2')


def u_0_25(g):
    har(g, 'Sätt ut talen -0,2')
    steg = [li('Elva steg från −0,3 till 0,8, så ett steg är 0,1', mt(r'\frac{0{,}8-(-0{,}3)}{11}=\frac{1{,}1}{11}=0{,}1')),
            li('Noll ligger tre steg till höger om −0,3', p('Räkna sedan från noll.')),
            li('−0,2 till vänster om noll, 0,3 och 0,7 till höger',
               p('−0,2 ligger två steg till vänster om 0, 0,3 tre steg till höger och 0,7 sju steg till höger.'))]
    return enkel(steg, '−0,2 sätts två delstreck till vänster om 0. 0,3 och 0,7 sätts tre respektive sju delstreck '
                       'till höger om 0.')


def u_0_28(g):
    har(g, 'Bestäm vilka tal punkterna A')
    steg = [li('Tio steg på 0,40–0,50, så ett steg är 0,01', mt(r'\frac{0{,}50-0{,}40}{10}=0{,}01')),
            li('A ligger 2 steg efter 0,40', mt(r'0{,}40+2\cdot0{,}01=0{,}42')),
            li('B ligger 7 steg efter 0,40', mt(r'0{,}40+7\cdot0{,}01=0{,}47')),
            li('C står på slutstrecket 0,50', p('0,50 är samma tal som 0,5.'))]
    return enkel(steg, 'A = 0,42, B = 0,47 och C = 0,50')


def u_0_31(g):
    har(g, 'Sätt ut 0,208 på den första tallinjen.')
    a = [li('På den första tallinjen är ett steg 0,001', mt(r'\frac{0{,}210-0{,}200}{10}=0{,}001')),
         li('0,208 ligger 8 tusendelar efter 0,200', mt(r'0{,}200+8\cdot0{,}001=0{,}208'))]
    b = [li('På den andra tallinjen är ett steg 0,01', mt(r'\frac{0{,}30-0{,}20}{10}=0{,}01')),
         li('0,28 ligger 8 hundradelar efter 0,20', mt(r'0{,}20+8\cdot0{,}01=0{,}28'))]
    return delf(g, (a, 'Vid det åttonde delstrecket efter 0,200.'), (b, 'Vid det åttonde delstrecket efter 0,20.'))


def u_0_34(g):
    har(g, 'Sätt ut talen 1,4 , 1,04 och 1,14 på tallinjen.')
    steg = [li('25 steg från 1,00 till 1,50, så ett steg är 0,02', mt(r'\frac{1{,}50-1{,}00}{25}=\frac{0{,}50}{25}=0{,}02')),
            li('Skriv 1,4 som 1,40 och räkna steg från 1,00', mt(r'0{,}04\div0{,}02=2'), mt(r'0{,}14\div0{,}02=7'),
               mt(r'0{,}40\div0{,}02=20'), p('1,04, 1,14 och 1,40 ligger 2, 7 och 20 steg efter 1,00.')),
            li('Storleksordning', mt(r'1{,}04\lt1{,}14\lt1{,}4'))]
    return enkel(steg, r'Delstreck 2, 7 och 20 efter 1,00. Ordningen är \(1{,}04\lt1{,}14\lt1{,}4\).')


def u_0_37(g):
    har(g, 'På vilken tallinje sammanfaller 0,305 med ett delstreck?')
    steg = [li('Tallinje A: ett steg är 0,001', mt(r'\frac{0{,}310-0{,}300}{10}=0{,}001'),
               p('0,305 ligger på det femte delstrecket efter 0,300.')),
            li('Tallinje B: ett steg är 0,01', mt(r'\frac{0{,}40-0{,}30}{10}=0{,}01'),
               p('0,305 ligger mitt emellan delstrecken för 0,30 och 0,31.'))]
    return enkel(steg, 'På tallinje A. På tallinje B ligger 0,305 mitt emellan delstrecken för 0,30 och 0,31.')


def u_0_40(g):
    har(g, 'Vilket tal visar punkten M')
    steg = [li('20 steg från −0,30 till −0,20, så ett steg är 0,005',
               mt(r'\frac{-0{,}20-(-0{,}30)}{20}=\frac{0{,}10}{20}=0{,}005')),
            li('M ligger 11 steg till höger om −0,30', mt(r'-0{,}30+11\cdot0{,}005'), mt(r'=-0{,}30+0{,}055=-0{,}245'))]
    return enkel(steg, '−0,245')


def u_0_43(g):
    har(g, 'Sätt ut talen -0,3 , 0,3 och 0,30 på tallinjen.')
    steg = [li('Tio steg från −0,5 till 0,5, så ett steg är 0,1', mt(r'\frac{0{,}5-(-0{,}5)}{10}=0{,}1')),
            li('−0,3 ligger tre steg till vänster om 0', mt(r'0-3\cdot0{,}1=-0{,}3')),
            li('0,3 och 0,30 hamnar på samma punkt', p('0,30 är tre tiondelar och noll hundradelar, alltså samma tal '
                                                         'som 0,3. Punkten ligger tre steg till höger om 0.'))]
    return enkel(steg, '0,3 och 0,30 är samma tal och hamnar på samma punkt. −0,3 ligger lika långt från 0 på andra '
                       'sidan.')


# --- Positionsvärden ----------------------------------------------------------------------------------------------

def u_0_46(g):
    har(g, 'Vilket värde har siffran 7 i vart och ett av talen?')
    return delf(g, ([li('7 står på entalsplatsen i 47,3', mt(r'7\cdot1=7'))], '7',
                    'Står 7 på entalsplatsen eller tiotalsplatsen i 47,3?'),
                ([li('7 står på tiondelsplatsen i 5,72', mt(r'7\cdot0{,}1=0{,}7'))], '0,7',
                 'Står 7 före eller efter decimaltecknet i 5,72?'),
                ([li('7 står på hundradelsplatsen i 0,071', mt(r'7\cdot0{,}01=0{,}07'))], '0,07',
                 'Räkna platserna efter decimaltecknet i 0,071. Nollan räknas också.'))


def u_0_49(g):
    har(g, 'Vilket värde har den understrukna siffran?')
    return sla_ihop(utan_fras(g, ' Svara i decimalform eller bråkform.', 'Svara i decimalform eller bråkform.'),
                    delf(g, ([li('4 står på tiondelsplatsen', mt(r'4\cdot0{,}1=0{,}4'))], r'0,4 (\(\frac{4}{10}\))'),
                         ([li('6 står på hundradelsplatsen', mt(r'6\cdot0{,}01=0{,}06'))], r'0,06 (\(\frac{6}{100}\))'),
                         ([li('9 står på tusendelsplatsen', mt(r'9\cdot0{,}001=0{,}009'))],
                          r'0,009 (\(\frac{9}{1000}\))')))


def u_0_52(g):
    har(g, 'Vilken siffra står på hundradelsplatsen?')
    return delf(g, ([li('Andra siffran efter decimaltecknet i 4,37', p('3 är tiondelssiffran och 7 hundradelssiffran.'))],
                    '7', 'Tiondelarna står först efter decimaltecknet. Vilken plats kommer sedan?'),
                ([li('Andra siffran efter decimaltecknet i 0,508',
                     p('5 är tiondelssiffran, 0 hundradelssiffran och 8 tusendelssiffran.'))],
                 '0', 'En nolla kan också stå på en decimalplats.'),
                ([li('Andra siffran efter decimaltecknet i 12,946',
                     p('9 är tiondelssiffran, 4 hundradelssiffran och 6 tusendelssiffran.'))],
                 '4', 'Bry dig inte om heltalsdelen 12. Räkna bara platserna efter decimaltecknet.'))


def u_0_55(g):
    har(g, 'Vilken beskrivning av siffran 7 i talet 0,073 stämmer?')
    steg = [li('Decimalplatserna i 0,073', p('Efter decimaltecknet kommer tiondelar, hundradelar och tusendelar. I 0,073 '
                                             'är tiondelssiffran 0, hundradelssiffran 7 och tusendelssiffran 3.')),
            li('Siffran 7 är värd 7 hundradelar', mt(r'7\cdot0{,}01=0{,}07'))]
    return enkel(steg, 'Den står på hundradelsplatsen och bidrar med 0,07.')


def u_0_58(g):
    har(g, 'Ett tal består av 14 hundradelar och 8 tusendelar.')
    steg = [li('14 hundradelar är 0,14', mt(r'14\cdot0{,}01=0{,}14')),
            li('8 tusendelar är 0,008', mt(r'8\cdot0{,}001=0{,}008')),
            li('Lägg ihop delarna', mt(r'0{,}14+0{,}008=0{,}148'))]
    return enkel(steg, '0,148')


def u_0_61(g):
    har(g, 'Vilket värde bidrar siffran <strong>5</strong> med i talet?')
    return sla_ihop(utan_fras(g, ' Svara med ett tal.', 'Svara med ett tal.'),
                    delf(g, ([li('5 står på tiotalsplatsen i 52,8', mt(r'5\cdot10=50'))], '50'),
                         ([li('5 står på tiondelsplatsen i 3,51', mt(r'5\cdot0{,}1=0{,}5'))], '0,5'),
                         ([li('5 står på tusendelsplatsen i 0,005', mt(r'5\cdot0{,}001=0{,}005'))], '0,005')))


def u_0_64(g):
    har(g, 'tre hela och fyra tiondelar')
    return delf(g, ([li('Fyra tiondelar skrivs på första decimalplatsen', mt(r'3+0{,}4=3{,}4'))], '3,4'),
                ([li('Inga tiondelar: en nolla håller platsen', mt(r'2+0{,}07=2{,}07'))], '2,07'),
                ([li('Inga hela och inga tiondelar', mt(r'9\cdot0{,}01=0{,}09'))], '0,09'))


def u_0_67(g):
    har(g, 'fem hela och tolv hundradelar')
    return delf(g, ([li('Tolv hundradelar är en tiondel och två hundradelar', mt(r'12\cdot0{,}01=0{,}12')),
                     li('Lägg till de fem hela', mt(r'5+0{,}12=5{,}12'))], '5,12'),
                ([li('Tre tusendelar står på tredje decimalplatsen', mt(r'3\cdot0{,}001=0{,}003')),
                  li('Lägg till de åtta hela', mt(r'8+0{,}003=8{,}003'))], '8,003'),
                ([li('Fyrtiofem hundradelar är fyra tiondelar och fem hundradelar', mt(r'45\cdot0{,}01=0{,}45'))],
                 '0,45'))


def u_0_70(g):
    har(g, 'Skriv talen som en summa av platsvärden.')
    return delf(g, ([li('4 ental, 3 tiondelar och 7 hundradelar', mt(r'4{,}37=4+0{,}3+0{,}07'))],
                    r'\(4+0{,}3+0{,}07\)'),
                ([li('1 tiotal, 2 ental, 5 tiondelar och 4 tusendelar', mt(r'12{,}504=10+2+0{,}5+0{,}004'),
                     p('Hundradelssiffran är 0. Termen 0,00 behöver inte skrivas, men den får stå med.'))],
                 r'\(10+2+0{,}5+0{,}004\)'),
                ([li('8 hundradelar och 6 tusendelar', mt(r'0{,}086=0{,}08+0{,}006'))], r'\(0{,}08+0{,}006\)'))


def u_0_73(g):
    har(g, 'Skriv som ett decimaltal.')
    return delf(g, ([li('6 ental, 2 tiondelar och 4 hundradelar', mt(r'6+0{,}2+0{,}04=6{,}24'))], '6,24',
                    'Vilken decimalplats hamnar 0,04 på?'),
                ([li('3 ental, 0 tiondelar, 8 hundradelar och 1 tusendel', mt(r'3+0{,}08+0{,}001=3{,}081'))], '3,081',
                 'Ingen term ger tiondelar. Vilken siffra står då på tiondelsplatsen?'),
                ([li('5 tiondelar, 7 hundradelar och 9 tusendelar', mt(r'0{,}5+0{,}07+0{,}009=0{,}579'))], '0,579',
                 'Talet har inga hela. Vad står före decimaltecknet?'))


def u_0_76(g):
    har(g, 'Mira säger: ”Mellan 0,4 och 0,41 finns inget decimaltal.”')
    steg = [li('Motexempel: 0,405', mt(r'0{,}400\lt0{,}405\lt0{,}410')),
            li(r'Metod: medelvärdet av två tal \(a\lt b\)', mt(r'm=\frac{a+b}{2}')),
            li(r'\(m\) ligger lika långt från \(a\) som från \(b\)', mt(r'm-a=\frac{b-a}{2}\gt0'),
               mt(r'b-m=\frac{b-a}{2}\gt0'),
               p(r'Båda avstånden är positiva, så \(m\) ligger mellan \(a\) och \(b\) och är inte lika med något av dem.')),
            li(r'\(m\) är också ett decimaltal', p(r'Summan \(a+b\) har ändligt många decimaler, och division med 2 '
                                                   'lägger till högst en decimal.'))]
    return enkel(steg, r'Till exempel ligger 0,405 mellan 0,4 och 0,41. Medelvärdet \(\frac{a+b}{2}\) ligger alltid '
                       r'mellan två olika tal \(a\) och \(b\).')


def u_0_79(g):
    har(g, 'Sätt in rätt tecken')
    return delf(g, ([li('Skriv med två decimaler: 0,40 och 0,04', p('4 tiondelar är mer än 0 tiondelar.'))],
                    r'\(0{,}4\gt0{,}04\)', 'Hur många tiondelar har 0,4 och 0,04?'),
                ([li('En nolla sist ändrar inte värdet', mt(r'1{,}20=1{,}2'))], r'\(1{,}20=1{,}2\)',
                 'Hur många hundradelar är 1,2?'),
                ([li('Skriv 0,35 som 0,350', p('Tiondelarna är lika. 0 hundradelar är mindre än 5 hundradelar.'))],
                 r'\(0{,}305\lt0{,}35\)', 'Skriv 0,35 med tre decimaler och jämför.'))


def u_0_82(g):
    har(g, 'Sätt in rätt tecken')
    return delf(g, ([li('Skriv 2,8 som 2,80', p('De hela är lika. 0 tiondelar är mindre än 8 tiondelar.'))],
                    r'\(2{,}08\lt2{,}8\)', 'Jämför tiondelarna i 2,08 och 2,8.'),
                ([li('Nollan sist i 0,70 ändrar inte värdet', mt(r'0{,}70=0{,}7'))], r'\(0{,}70=0{,}7\)',
                 'Vad betyder nollan sist i 0,70?'),
                ([li('Jämför 5,099 och 5,101 från vänster', p('De hela är lika. 0 tiondelar är mindre än 1 tiondel.'))],
                 r'\(5{,}099\lt5{,}101\)', 'Många nior gör inte talet störst. Jämför tiondelarna först.'))


def u_0_85(g):
    har(g, 'Sätt talen i storleksordning från minst till störst')
    a = [li('Skriv talen med tre decimaler', mt(r'0{,}500,\ 0{,}050,\ 0{,}550,\ 0{,}505')),
         li('0,050 har inga tiondelar och är minst', mt(r'0{,}050\lt0{,}500\lt0{,}505\lt0{,}550'))]
    b = [li('Skriv talen med tre decimaler', mt(r'1{,}090,\ 1{,}900,\ 1{,}099,\ 1{,}009')),
         li('1,900 har flest tiondelar och är störst', mt(r'1{,}009\lt1{,}090\lt1{,}099\lt1{,}900'))]
    return delf(g, (a, '0,05; 0,5; 0,505; 0,55'), (b, '1,009; 1,09; 1,099; 1,9'))


def u_0_88(g):
    har(g, 'Sätt talen i storleksordning från störst till minst')
    steg = [li('Skriv alla tal med tre decimaler', mt(r'2{,}400,\ 2{,}040,\ 2{,}404'), mt(r'2{,}440,\ 2{,}004')),
            li('Fyra tiondelar: 2,440, 2,404 och 2,400', p('2,440 har flest hundradelar, och 2,404 är större än 2,400.')),
            li('Noll tiondelar: 2,040 och 2,004', p('2,040 har 4 hundradelar och 2,004 har 0.'))]
    return enkel(steg, '2,44; 2,404; 2,4; 2,04; 2,004')


def u_0_91(g):
    har(g, 'Vilket tal är störst?')
    return delf(g, ([li('Skriv 0,9 som 0,90', p('90 hundradelar är mer än 89 hundradelar.'))], '0,9',
                    'Hur många hundradelar är 0,9?'),
                ([li('Skriv 4,7 som 4,70', p('7 tiondelar är mer än 0 tiondelar.'))], '4,7',
                 'Jämför tiondelarna i 4,07 och 4,7.'),
                ([li('Skriv 2,11 som 2,110', p('110 tusendelar är mer än 109 tusendelar.'))], '2,11',
                 'Skriv 2,11 med tre decimaler.'))


def u_0_94(g):
    har(g, 'Vilket tal är minst?')
    return delf(g, ([li('Skriv 0,18 som 0,180', p('Tiondelarna är lika. 0,108 har 0 hundradelar och 0,180 har 8.'))],
                    '0,108', 'Skriv 0,18 med tre decimaler.'),
                ([li('Skriv 3,5 som 3,50', p('0 tiondelar är mindre än 5 tiondelar.'))], '3,05'),
                ([li('En nolla sist ändrar inte värdet', mt(r'7{,}070=7{,}07'))], 'Lika stora'))


def u_0_97(g):
    har(g, r'Beräkna: a) \(3{,}7\cdot10\)')
    return delf(g, ([li('Gånger 10: varje siffra blir värd tio gånger så mycket', mt(r'3{,}7\cdot10=37'))], '37'),
                ([li('Gånger 100: 4 tiondelar blir 4 tiotal och 6 hundradelar 6 ental', mt(r'0{,}46\cdot100=46'))],
                 '46'),
                ([li('Gånger 1 000: 8 tusendelar blir 8 ental', mt(r'0{,}008\cdot1000=8'))], '8'))


def u_0_100(g):
    har(g, r'Beräkna: a) \(\frac{48}{10}\)')
    return delf(g, ([li('Delat med 10: 48 ental blir 48 tiondelar', mt(r'\frac{48}{10}=4{,}8'))], '4,8'),
                ([li('Delat med 100: varje siffra blir värd en hundradel så mycket', mt(r'\frac{7{,}2}{100}=0{,}072'))],
                 '0,072'),
                ([li('Delat med 1 000: 305 ental blir 305 tusendelar', mt(r'\frac{305}{1000}=0{,}305'))], '0,305'))


def u_0_103(g):
    har(g, r'a) \(0{,}37\cdot\square=3,7\)')
    t = dict(t=g['t'].replace(r'=3,7\)', r'=3{,}7\)'),
             delar=[dict(t=d['t'].replace(r'=3,7\)', r'=3{,}7\)')) for d in g['spelDelar']])
    return sla_ihop(t, delf(g, ([li('3,7 är tio gånger så stort som 0,37', mt(r'0{,}37\cdot10=3{,}7'))], '10'),
                            ([li('0,052 är hundra gånger så litet som 5,2', mt(r'\frac{5{,}2}{100}=0{,}052'))], '100'),
                            ([li('Dela 46 med 1 000', mt(r'46\div1000=0{,}046')),
                              li(r'Kontroll: \(0{,}046\cdot1000\)', mt(r'0{,}046\cdot1000=46'))], '0,046')))


def u_0_106(g):
    har(g, 'Nora skriver 0,46 · 100 = 0,4600.')
    steg = [li('Gånger 100 gör talet hundra gånger så stort', mt(r'0{,}46\cdot100=46')),
            li('Noras nollor ändrar inte värdet', mt(r'0{,}4600=0{,}46'),
               p('Nora har bara skrivit samma tal med fler decimaler.'))]
    return enkel(steg, 'Svaret är 46 eftersom varje siffras värde ska bli hundra gånger så stort.')


def u_0_109(g):
    har(g, 'Är talen i varje par lika stora?')
    return sla_ihop(utan_fras(g, ' Svara ja eller nej.', 'Svara ja eller nej.'),
                    delf(g, ([li('Nollan sist i 0,60 ändrar inte värdet', mt(r'0{,}60=0{,}6'))], 'Ja',
                             'Hur många tiondelar är 0,60?'),
                         ([li('Nollan sist i 2,050 ändrar inte värdet', mt(r'2{,}050=2{,}05'))], 'Ja',
                          'Skriv 2,05 med tre decimaler.'),
                         ([li('Nollan direkt efter decimaltecknet flyttar fyran', mt(r'0{,}040=0{,}04'),
                              mt(r'0{,}4=0{,}40'), p('4 hundradelar är inte samma sak som 4 tiondelar.'))], 'Nej',
                          'Var står fyran i 0,4 och i 0,040?')))


def u_0_112(g):
    har(g, 'Fyll i den minsta siffran som gör olikheten sann.')
    return delf(g, ([li('Hundradelssiffran måste vara större än 5',
                        p(r'Med 5 blir talen lika. Med 6, 7, 8 eller 9 blir talet större, och den minsta är 6: '
                          r'\(0{,}46\gt0{,}45\).'))], '6'),
                ([li('Tiondelssiffran 0, 1 eller 2 ger ett mindre tal',
                     p(r'Med 3 blir talen lika. Den minsta siffran är 0: \(2{,}07\lt2{,}37\).'))], '0'),
                ([li('Tusendelssiffran måste vara större än 5',
                     p(r'Den minsta är 6: \(1{,}206\gt1{,}205\).'))], '6'))


def u_0_115(g):
    har(g, 'Fyll i den saknade siffran.')
    return delf(g, ([li('Rutan står på tiondelsplatsen, och 0,4 är 4 tiondelar', mt(r'3+0{,}4+0{,}05=3{,}45'))], '4',
                    'Vilken plats har rutan i 3,□5?'),
                ([li('Rutan står på hundradelsplatsen, och 0,08 är 8 hundradelar',
                     mt(r'0{,}7+0{,}08+0{,}002=0{,}782'))], '8',
                 'Rutan står på andra decimalplatsen. Vilken term är hundradelar?'),
                ([li('0,06 är 6 hundradelar', mt(r'12+0{,}06=12{,}06'))], '6',
                 'Tiondelssiffran är 0. Vilken term ger hundradelarna?'))


def u_0_118(g):
    har(g, 'Hur många olika siffror kan stå i rutan')
    steg = [li('Ental och tiondelar är lika: 2,3', p('Talen skiljer sig först vid hundradelarna.')),
            li('Hundradelssiffran måste vara mindre än 4', p('Med 4 i rutan blir talen lika: 2,347 = 2,347.')),
            li('Siffrorna 0, 1, 2 och 3 fungerar', p('Det är fyra siffror.'))]
    return enkel(steg, '4')


def u_0_121(g):
    har(g, 'Tiondelssiffran är hälften av entalssiffran.')
    steg = [li('Tiondelssiffran är hälften av entalssiffran 6', mt(r'6\div2=3')),
            li('6 ental, 3 tiondelar, 4 hundradelar och 9 tusendelar', mt(r'6+0{,}3+0{,}04+0{,}009=6{,}349'))]
    return enkel(steg, '6,349')


def u_0_124(g):
    har(g, 'Hur många gånger så stort är det största talet som det minsta?')
    steg = [li('Minst är 0,0425 och störst 4,25', p('Siffrorna 425 är desamma, men kommat står på olika platser.')),
            li('Kommat flyttas två steg, alltså gånger 100', mt(r'0{,}0425\cdot100=4{,}25'))]
    return enkel(steg, '100 gånger')


def u_0_127(g):
    har(g, 'Sätt in ett decimaltal mellan varje par.')
    return delf(g, ([li('Skriv talen med tre decimaler: 0,400 och 0,410', p('Till exempel ligger 0,405 emellan.'))],
                    '0,405 (flera svar är möjliga)'),
                ([li('Skriv talen med tre decimaler: 2,080 och 2,090', p('Till exempel ligger 2,085 emellan.'))],
                 '2,085 (flera svar är möjliga)'),
                ([li('Skriv talen med fyra decimaler: 5,0990 och 5,1000', p('Till exempel ligger 5,0995 emellan.'))],
                 '5,0995 (flera svar är möjliga)'))


def u_0_130(g):
    har(g, 'Ali säger: ”0,307 är större än 0,32 eftersom 307 är större än 32.”')
    steg = [li('Decimaler jämförs plats för plats, inte som heltal',
               p('307 och 32 betyder olika saker här: 307 tusendelar och 32 hundradelar.')),
            li('Skriv båda talen med tre decimaler', mt(r'0{,}307\ \text{och}\ 0{,}320')),
            li('Tiondelarna är lika, så hundradelarna avgör', p('0,307 har 0 hundradelar och 0,320 har 2.'))]
    return enkel(steg, r'Ali jämför decimaldelarna som om de vore heltal. Rätt är \(0{,}307\lt0{,}32\).')


def u_0_133(g):
    har(g, 'Ett tal ligger mellan 3,4 och 3,5.')
    steg = [li('Mellan 3,4 och 3,5 är tiondelssiffran 4', p('Talet börjar alltså med 3,4.')),
            li('Hundradelssiffran 7 och tusendelssiffran 2', mt(r'3+0{,}4+0{,}07+0{,}002=3{,}472'))]
    return enkel(steg, '3,472')


# --- Jämförelser och problemlösning ------------------------------------------------------------------------------

def u_0_403(g):
    har(g, 'Vilket av talen ligger mellan 2,49 och 2,50?')
    return ers(g, _=[rub('Jämför med samma antal decimaler', 'Skriv gränserna som 2,490 och 2,500')])


def u_0_404(g):
    har(g, 'Vilket påstående stämmer?')
    return ers(g, _=[rub('Jämför siffra för siffra från vänster; fyll på med nollor så att talen har lika många decimaler',
                         'Skriv talen i varje påstående med lika många decimaler')])


def u_0_419(g):
    har(g, 'från minst till störst? Svara med talet i mitten.')
    steg = [li('Skriv 0,58 och 0,6 med tre decimaler', mt(r'0{,}580,\ 0{,}605,\ 0{,}600')),
            li('Ordna från minst till störst', mt(r'0{,}580\lt0{,}600\lt0{,}605'))]
    return enkel(steg, '0,6', t=g['t'].replace(' Svara med talet i mitten.', ''))


def u_0_420(g):
    har(g, 'Vilket av talen 2,04; 2,4; 2,004 är störst?')
    steg = [li('Skriv 2,04 och 2,4 med tre decimaler', mt(r'2{,}040,\ 2{,}400,\ 2{,}004')),
            li('Bara 2,400 har tiondelar', p('De andra talen har 0 tiondelar.'))]
    return enkel(steg, '2,4')


def u_0_421(g):
    har(g, r'\(-0{,}805\) är minst?')
    steg = [li('Skriv −0,8 och −0,75 med tre decimaler', mt(r'-0{,}800,\ -0{,}750,\ -0{,}805')),
            li('Längst från noll åt vänster är minst', p('−0,805 ligger 0,805 från noll, längre än de andra.'))]
    return enkel(steg, '−0,805')


def u_0_422(g):
    har(g, 'bestäm skillnaden mellan det största och det minsta talet')
    steg = [li('Skriv 1,09 med tre decimaler', mt(r'1{,}009,\ 1{,}090,\ 1{,}019')),
            li('Störst är 1,090 och minst 1,009', p('Hundradelssiffrorna är 0, 9 och 1.')),
            li('Subtrahera: 1,090 − 1,009', mt(r'1{,}090-1{,}009=0{,}081'))]
    return enkel(steg, '0,081')


def u_0_693(g):
    har(g, 'Vilken siffra står på hundradelsplatsen i talet 3,472?')
    steg = [li('Hundradelarna står på andra platsen efter kommat', p('I 3,472 är 4 tiondelssiffran och 7 hundradelssiffran.'))]
    return enkel(steg, '7', 'Hundradelarna kommer efter tiondelarna. Vilken plats efter kommat är det?')


def u_0_694(g):
    har(g, 'Vilken siffra står på tusendelsplatsen i talet 15,038?')
    steg = [li('Tusendelarna står på tredje platsen efter kommat', p('I 15,038 är 0 tiondelssiffran, 3 hundradelssiffran och '
                                                                    '8 tusendelssiffran.'))]
    return enkel(steg, '8', 'Hur många platser efter kommat står tusendelarna?')


def u_0_695(g):
    har(g, 'Vilken siffra står på tiondelsplatsen i talet 0,625?')
    steg = [li('Tiondelarna står närmast efter kommat', p('I 0,625 är 6 tiondelssiffran.'))]
    return enkel(steg, '6', 'Vilken plats står närmast decimalkommat?')


def u_0_696(g):
    har(g, 'Skriv talet som består av 4 ental, 0 tiondelar och 6 hundradelar.')
    steg = [li('0 tiondelar ger en nolla på första decimalplatsen', mt(r'4+0{,}06=4{,}06'))]
    return enkel(steg, '4,06', 'Vilken siffra ska stå på tiondelsplatsen när det inte finns några tiondelar?')


def u_0_697(g):
    har(g, 'Skriv talet som består av 0 ental, 3 tiondelar och 9 hundradelar.')
    steg = [li('Inga ental: talet börjar med 0,', mt(r'0{,}3+0{,}09=0{,}39'))]
    return enkel(steg, '0,39', 'Vad skriver du före kommat när talet har 0 ental?')


def u_0_698(g):
    har(g, 'Skriv talet som består av 12 ental, 5 tiondelar och 0 hundradelar.')
    steg = [li('0 hundradelar behöver inte skrivas ut', mt(r'12+0{,}5=12{,}5'), p('12,50 är samma tal.'))]
    return enkel(steg, '12,5', 'Behövs nollan sist, eller ändrar den inte värdet?')


def u_0_884(g):
    har(g, 'Hur många hundradelar är 0,4?')
    steg = [li('En tiondel är tio hundradelar', mt(r'0{,}1=0{,}10')),
            li('Fyra tiondelar är fyrtio hundradelar', mt(r'0{,}4=0{,}40'))]
    return enkel(steg, '40')


def u_0_885(g):
    har(g, 'Fyra löpare sprang 100 m')
    steg = [li('Snabbast betyder kortast tid', p('Den minsta tiden söks.')),
            li('Skriv tiderna med två decimaler', mt(r'10{,}19,\ 10{,}90'), mt(r'10{,}09,\ 10{,}10')),
            li('10,09 har 0 tiondelar och är minst', p('De andra tiderna har minst 1 tiondel.'))]
    return enkel(steg, '10,09 s')


def u_0_886(g):
    har(g, 'Skriv sju tusendelar som ett decimaltal.')
    steg = [li('Tusendelar står på tredje decimalplatsen', mt(r'\frac{7}{1000}=0{,}007'))]
    return enkel(steg, '0,007')


def u_0_887(g):
    har(g, r'Beräkna \(0{,}3\cdot0{,}2\).')
    steg = [li(r'Räkna utan decimaltecken: \(3\cdot2\)', mt(r'3\cdot2=6')),
            li('Faktorerna har tillsammans två decimaler', mt(r'0{,}3\cdot0{,}2=0{,}06'))]
    return enkel(steg, '0,06')


def u_0_888(g):
    har(g, r'Beräkna \(4{,}5\div0{,}05\).')
    steg = [li('Multiplicera båda talen med 100', mt(r'\frac{4{,}5}{0{,}05}=\frac{450}{5}')),
            li('Dela med heltalet 5', mt(r'\frac{450}{5}=90'))]
    return enkel(steg, '90')


def u_0_891(g):
    har(g, 'Vilket tal ligger mitt emellan 2,7 och 2,8?')
    steg = [li('Skriv talen som 2,70 och 2,80', p('Mellan dem ligger 2,71, 2,72, …, 2,79.')),
            li('Medelvärdet ligger mitt emellan', mt(r'\frac{2{,}7+2{,}8}{2}=\frac{5{,}5}{2}=2{,}75'))]
    return enkel(steg, '2,75')


def u_0_892(g):
    har(g, 'I en längdhoppstävling mättes hoppen till 5,8 m')
    steg = [li('Skriv längderna med tre decimaler', mt(r'5{,}800,\ 5{,}080'), mt(r'5{,}790,\ 5{,}807')),
            li('Längst 5,807 m och kortast 5,080 m', mt(r'5{,}807-5{,}080=0{,}727')),
            li('0,727 m i centimeter: 1 m = 100 cm', mt(r'0{,}727\cdot100=72{,}7'))]
    return enkel(steg, '72,7 cm')


def u_0_893(g):
    har(g, 'Hur många gånger större är värdet av siffran 3 i talet 43,1 än i talet 1,43?')
    steg = [li('I 43,1 står 3 på entalsplatsen', mt(r'3\cdot1=3')),
            li('I 1,43 står 3 på hundradelsplatsen', mt(r'3\cdot0{,}01=0{,}03')),
            li('Jämför värdena', mt(r'\frac{3}{0{,}03}=100'))]
    return enkel(steg, '100 gånger')


def u_0_894(g):
    har(g, 'Ett tal multipliceras med 0,1, och resultatet blir 0,56.')
    steg = [li('Gånger 0,1 är samma sak som delat med 10', p('Talet blev tio gånger så litet.')),
            li('Gör tvärtom: multiplicera 0,56 med 10', mt(r'0{,}56\cdot10=5{,}6')),
            li(r'Kontroll: \(5{,}6\cdot0{,}1\)', mt(r'5{,}6\cdot0{,}1=0{,}56'))]
    return enkel(steg, '5,6')


def u_0_895(g):
    har(g, 'Ett tyg kostar 2,40 kr per decimeter.')
    return ers(g, _=[rub('Enhetsbyte: 1 km = 1 000 m, 1 kg = 1 000 g, 1 h = 60 min, 1 l = 1 000 ml, 1 m³ = 1 000 l',
                         'Enhetsbyte: 1 m = 10 dm')])


def u_0_896(g):
    har(g, 'Siffrorna 0, 3, 5 och 7 ska placeras i rutorna')
    steg = [li('Heltalssiffran ska vara 5', p('Med 3 före kommat blir talet högst 3,750, alltså minst 1,25 från 5. Med 7 '
                                              'blir det minst 7,035 och med 0 mindre än 1.')),
            li('Decimalerna i storleksordning: 0, 3 och 7', p('Då blir decimaldelen så liten som möjligt.'),
               mt(r'5{,}037')),
            li('Avståndet till 5', mt(r'5{,}037-5=0{,}037'))]
    return enkel(steg, '5,037')


def u_0_897(g):
    har(g, 'Hur många tal med exakt två decimaler ligger mellan 1,5 och 1,6?')
    steg = [li('Skriv gränserna som 1,50 och 1,60', p('De räknas inte med.')),
            li('Talen emellan är 1,51, 1,52, …, 1,59', mt(r'59-51+1=9'))]
    return enkel(steg, '9')


def u_0_898(g):
    har(g, r'Beräkna \(\dfrac{1}{0{,}2}+\dfrac{1}{0{,}25}+\dfrac{1}{0{,}5}\).')
    steg = [li('0,2 ryms fem gånger i 1', mt(r'\frac{1}{0{,}2}=5')),
            li('0,25 ryms fyra gånger och 0,5 två gånger', mt(r'\frac{1}{0{,}25}=4'), mt(r'\frac{1}{0{,}5}=2')),
            li('Addera: 5 + 4 + 2', mt(r'5+4+2=11'))]
    return enkel(steg, '11')


def u_0_899(g):
    har(g, 'Vilket är det minsta positiva talet med tre decimaler')
    steg = [li(r'Ett tal med tre decimaler är \(k\) tusendelar', mt(r'x=\frac{k}{1000}')),
            li(r'\(8x\) ska vara ett heltal', mt(r'8x=\frac{8k}{1000}'),
               p(r'1 000 ska alltså gå jämnt upp i \(8k\).')),
            li(r'\(1000=8\cdot125\), så \(k\) måste vara delbart med 125', mt(r'\frac{8k}{1000}=\frac{k}{125}')),
            li(r'Minsta \(k\) är 125', mt(r'0{,}125\cdot8=1'))]
    return enkel(steg, '0,125')


def u_0_1047(g):
    har(g, 'Vilket av talen nedan är näst störst?')
    steg = [li('Skriv 0,7, 0,07 och 0,77 med tre decimaler', mt(r'0{,}700,\ 0{,}070'), mt(r'0{,}707,\ 0{,}770')),
            li('0,070 har inga tiondelar och är minst', p('De andra talen har sju tiondelar.')),
            li('Hundradelar och tusendelar avgör resten', mt(r'0{,}770\gt0{,}707\gt0{,}700'))]
    return enkel(steg, '0,707')


def u_0_1050(g):
    har(g, 'Hur många tal med exakt tre decimaler ligger mellan 1,2 och 1,23?')
    steg = [li('Skriv gränserna som 1,200 och 1,230', p('De räknas inte med.')),
            li('Talen emellan är 1,201, 1,202, …, 1,229', mt(r'229-201+1=29'))]
    return enkel(steg, '29')


def u_0_1051(g):
    har(g, 'Ett tal fördubblas, och sedan dras 0,35 bort.')
    steg = [li('Baklänges: lägg först tillbaka 0,35', mt(r'1{,}05+0{,}35=1{,}4')),
            li('Halvera sedan', mt(r'1{,}4\div2=0{,}7')),
            li('Kontroll: fördubbla 0,7 och dra bort 0,35', mt(r'2\cdot0{,}7-0{,}35=1{,}05'))]
    return enkel(steg, '0,7')


def u_0_1052(g):
    har(g, 'Hundradelssiffran är 3 större än tiondelssiffran')
    steg = [li(r'Tiondelssiffran \(t\) och hundradelssiffran \(t+3\) har summan 11', mt(r't+(t+3)=11')),
            li('Dra bort 3 och dela med 2', mt(r'2t=8'), mt(r't=4')),
            li('Hundradelssiffran är 4 + 3 = 7', mt(r'0{,}47'))]
    return enkel(steg, '0,47')


def u_0_1053(g):
    har(g, 'Vilken siffra står på den hundrade decimalplatsen?')
    steg = [li('Mönstret 142857 har sex siffror', p('Var sjätte decimal börjar mönstret om.')),
            li(r'\(100=16\cdot6+4\)', p('Efter 16 hela varv återstår fyra decimaler.')),
            li('Den fjärde siffran i 142857 är 8', p('Den hundrade decimalen är alltså 8.'))]
    return enkel(steg, '8')


def u_0_1054(g):
    har(g, 'Två tal med en decimal vardera har summan 1,3 och produkten 0,36.')
    steg = [li('Tänk i tiondelar: summan 13 och produkten 36', p('Två heltal med summan 13 och produkten 36 söks.')),
            li('4 och 9 passar', mt(r'4+9=13'), mt(r'4\cdot9=36')),
            li('Tillbaka till tiondelar: 0,4 och 0,9', mt(r'0{,}4+0{,}9=1{,}3'), mt(r'0{,}4\cdot0{,}9=0{,}36'))]
    return enkel(steg, '0,9')


# --- Provvarianter: parallella frågor, egna rubriker och ledtrådar ----------------------------------------------

def _ordna(g, tal, tre, ordning, svar, forsta, lt):
    har(g, 'Skriv talen i storleksordning. Börja med det minsta.')
    steg = [li(f'Skriv {tal} med tre decimaler', mt(tre)),
            li(forsta, mt(ordning))]
    return enkel(steg, svar, lt)


def u_0_1088(g):
    return _ordna(g, '0,7, 0,07 och 0,77', r'0{,}700,\ 0{,}070,\ 0{,}707,\ 0{,}770',
                  r'0{,}070\lt0{,}700\lt0{,}707\lt0{,}770', '0,07; 0,7; 0,707; 0,77',
                  '0,070 har inga tiondelar och är minst', 'Hur många tiondelar har 0,07?')


def u_0_1089(g):
    return _ordna(g, '0,4, 0,04 och 0,44', r'0{,}400,\ 0{,}040,\ 0{,}404,\ 0{,}440',
                  r'0{,}040\lt0{,}400\lt0{,}404\lt0{,}440', '0,04; 0,4; 0,404; 0,44',
                  '0,440 har flest hundradelar och är störst', 'Vilket av talen har ingen fyra på tiondelsplatsen?')


def u_0_1090(g):
    return _ordna(g, '1,2, 1,02 och 1,22', r'1{,}200,\ 1{,}020,\ 1{,}202,\ 1{,}220',
                  r'1{,}020\lt1{,}200\lt1{,}202\lt1{,}220', '1,02; 1,2; 1,202; 1,22',
                  '1,202 är större än 1,200 tack vare 2 tusendelar',
                  'Alla tal har en hel. Jämför decimalerna plats för plats.')


def _faktor(g, fras, steg, lt):
    har(g, fras)
    svar = next(a['txt'] for a in g['alternativ'] if a['ratt'])
    return enkel(steg, svar, lt)


def u_0_1127(g):
    return _faktor(g, r'\(0{,}98\cdot45\)', [
        li('Faktorn 0,98 är mindre än 1', p(r'\(0{,}98\cdot45\) är lite mindre än hela 45.')),
        li('Division med 0,98 ger mer än 45', p('0,98 ryms fler gånger än 1 gör, så kvoten blir större än 45.'))],
        'Är 0,98 större eller mindre än 1? Vad händer då med 45?')


def u_0_1128(g):
    return _faktor(g, r'\(1{,}02\cdot60\)', [
        li('Faktorn 1,02 är större än 1', p(r'\(1{,}02\cdot60\) är lite mer än 60.')),
        li('Division med 1,02 ger mindre än 60', p('1,02 ryms färre gånger än 1 gör, så kvoten blir mindre än 60.'))],
        'Blir 1,02 · 60 lite mer eller lite mindre än 60?')


def u_0_1129(g):
    return _faktor(g, r'\(0{,}75\cdot80\)', [
        li('Faktorn 0,75 är tre fjärdedelar', p(r'\(0{,}75\cdot80\) är tre fjärdedelar av 80, alltså mindre än 80.')),
        li('Division med 0,75 ger mer än 80', p('0,75 ryms fler gånger än 1 gör, så kvoten blir större än 80.'))],
        'Tänk på 0,75 som tre fjärdedelar. Är tre fjärdedelar av 80 mer eller mindre än 80?')


# --- Mängdträningen 0.1343–0.1352: egna ledtrådar ---------------------------------------------------------------

def u_0_1343(g):
    har(g, r'a) \(3{,}4+2{,}5\)')
    return lt_delar(g, a='Lägg ihop tiondelarna för sig och de hela för sig.',
                    b='2 tiondelar räcker inte för att dra bort 8 tiondelar. Växla en hel till tiondelar.',
                    c='Skriv 12,6 som 12,60 så att båda talen har två decimaler.',
                    d='Skriv 10 som 10,00 innan du subtraherar.')


def u_0_1345(g):
    har(g, r'a) \(2{,}4\cdot 3\)')
    return lt_delar(g, a='Räkna 24 · 3. Hur många decimaler har 2,4?',
                    b='Räkna 15 · 4. Hur många decimaler har 1,5 och 0,4 tillsammans?',
                    c='Räkna 3 · 7. Hur många decimaler har 0,3 och 0,07 tillsammans?')


def u_0_1346(g):
    har(g, r'b) \(4{,}8\div 0{,}6\)')
    return lt_delar(g, b='Hur många gånger ryms 6 tiondelar i 48 tiondelar?',
                    c='Räkna i hundradelar: hur många gånger ryms 4 i 36?')


def u_0_1347(g):
    har(g, r'Beräkna \(5{,}06-2{,}8\) utan räknare.')
    return dict(ledtrad=p('Skriv 2,8 som 2,80 och ställ upp talen.'))


def u_0_1348(g):
    har(g, r'Beräkna \(3{,}2\cdot 1{,}5\) utan räknare.')
    return dict(ledtrad=p('Räkna 32 · 15 först. Hur många decimaler har faktorerna tillsammans?'))


def u_0_1349(g):
    har(g, r'a) \(0{,}7+0{,}65\)')
    return lt_delar(g, a='Skriv 0,7 som 0,70.', b='Skriv 6 som 6,00.', c='Räkna 25 · 25 först.',
                    d='Multiplicera båda talen med 100, så att du delar med 3.')


def u_0_1350(g):
    har(g, r'c) \(7\div 0{,}5\)')
    return lt_delar(g, c='Hur många halvor finns det i 7?')


def u_0_1351(g):
    har(g, r'Beräkna \(9{,}6\div 0{,}8\) utan räknare.')
    return dict(ledtrad=p('Hur många gånger ryms 8 tiondelar i 96 tiondelar?'))


def u_0_1352(g):
    har(g, r'a) \(14{,}3-9{,}75\)')
    return lt_delar(g, a='Skriv 14,3 som 14,30 innan du subtraherar.', b='Räkna 6 · 6. Hur många decimaler får svaret?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
