r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `grundlaggande_sannolikhet` (Sannolikheten för en händelse,
48 uppgifter, varav 47 ändras).

Brister:
- Facit var steglistor utan rubriker: lösa meningar i en lista, och elva av dem inleddes med samma två mallmeningar
  (”Identifiera först de lika sannolika möjliga utfallen …” och ”Sannolikheten är gynnsamma utfall dividerat med …”).
  5.51 hade samma mallmening som ledtråd och 5.46 ”Steg 1:”. Nu har alla facit rubriker som är specifika för uppgiften,
  och regeln står utskriven: klassisk sannolikhet, relativ frekvens eller förväntat antal.
- Kloner: 5.409 var samma fråga som 5.13 (jämnt tal på en tärning), 5.234 och 5.413 samma som 5.43 (mer än 4 på en
  tärning), 5.411 samma som 5.240 (hjärter), 5.412 samma som 5.241 (ess), 5.414 samma som 5.51 (3 av 8 fält),
  5.410 och 5.158 nästan samma kulpåse som 5.153, 5.243 samma lottlåda som 5.49, 5.244 samma lyckohjul som 5.164, och
  5.237 var samma uppgift som 5.164 med andra tal. Nu har de egna sammanhang: en tolvsidig och en åttasidig tärning,
  ett frågespel, klädda kort, en godispåse, glasögon i en klass, elbilar på en parkering, en skål med godis och en
  burk med knappar.
- Mallserien 5.408–5.414 hade samma ledtråd (”Hur många utfall är gynnsamma, och hur många är möjliga totalt?”) och
  samma facitmening. Nu har alla egna ledtrådar.
- Svarsformat: 5.408–5.414 hade ”Svara i bråkform.” och underkände därför 0,17 för 1/6. 5.556 godtog bara decimalform
  och 5.557 bara procent. Nu godtas bråk, decimaltal och procent (formatet sannolikhet).
- Låsta svar: 5.561, 5.568 och 5.569 behåller sina avrundade värden (tools/sprak-2026-11-17.test.js), och 5.242 är
  orörd (tools/felrapporter-2026-11-23-1345.test.js).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-grundlaggande-sannolikhet-2026-12-17.py [--skriv]
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad  # noqa: E402
from fas5_hjalp import lika, har, enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'grundlaggande_sannolikhet'

KLASS = r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma utfall}}{\text{möjliga utfall}}\)'
RELF = r'Relativ frekvens: \(\dfrac{\text{antal gånger det inträffade}}{\text{antal försök}}\)'
FORV = r'Förväntat antal: \(\text{sannolikhet}\cdot\text{antal försök}\)'


def br(a, b):
    """Bråket a/b som sträng i förkortad form, för rättSvar."""
    f = Fr(a, b)
    return f'{f.numerator}/{f.denominator}'


# --- Klassisk sannolikhet: ett steg ------------------------------------------------------------------------------

def u_5_01(g):
    har(g, 'Hur stor är sannolikheten att du får en nitlott?')
    lika(g['rättSvar'], br(9, 12))
    steg = [li('Räkna nitlotterna', mt(r'12-3=9')),
            li(KLASS, mt(r'P(\text{nitlott})=\frac{9}{12}=\frac34'))]
    return enkel(steg, r'\(\dfrac34\)', 'Hur många av lotterna ger inte vinst?')


def u_5_13(g):
    har(g, 'Hur stor är sannolikheten att få ett jämnt tal?')
    lika(g['rättSvar'], '1/2')
    steg = [li('De jämna utfallen', p('Av 1, 2, 3, 4, 5 och 6 är 2, 4 och 6 jämna, alltså 3 av 6 utfall.')),
            li(KLASS, mt(r'P(\text{jämnt})=\frac36=\frac12'))]
    return enkel(steg, r'\(\dfrac12\)', 'Vilka av talen 1–6 är jämna?')


def u_5_43(g):
    har(g, 'Hur stor är hennes vinstchans?')
    lika(g['rättSvar'], '1/3')
    steg = [li('Sidorna är lika sannolika, inte vinst och förlust',
               p('Vinst och förlust är inte lika sannolika, eftersom fyra sidor ger förlust och bara två ger vinst.')),
            li('Gynnsamma utfall', p('Mer än 4 betyder 5 eller 6, alltså 2 av 6 sidor.')),
            li(KLASS, mt(r'P(\text{mer än 4})=\frac26=\frac13'))]
    return enkel(steg, r'\(\dfrac13\)', 'Vilka sidor ger vinst? Är vinst och förlust lika sannolika?')


def u_5_45(g):
    har(g, 'Hur stor är sannolikheten att du får ett primtal?')
    lika(g['rättSvar'], '3/5')
    steg = [li('Primtalen bland 1–5', p('2, 3 och 5. Talet 1 är inte ett primtal.')),
            li(KLASS, mt(r'P(\text{primtal})=\frac35'))]
    return enkel(steg, r'\(\dfrac35\)', 'Vilka av talen 1–5 är primtal? Kom ihåg att 1 inte är ett primtal.')


def u_5_47(g):
    har(g, 'En påse innehåller 4 röda och 6 blå kulor.')
    lika(g['rättSvar'], '3/5')
    steg = [li(KLASS, p('Det finns 4 + 6 = 10 kulor, och 6 av dem är blå.'), mt(r'P(\text{blå})=\frac{6}{10}=\frac35'))]
    return enkel(steg, r'\(\dfrac35\)', 'Hur många kulor finns det sammanlagt?')


def u_5_51(g):
    har(g, 'Lyckohjulet har åtta lika stora fält. Hur stor är sannolikheten att få A?')
    lika(g['rättSvar'], '3/8')
    steg = [li(KLASS, p('Tre av de åtta lika stora fälten har A.'), mt(r'P(A)=\frac38'))]
    return enkel(steg, r'\(\dfrac38\)', 'Räkna fälten med A. Alla fält är lika stora.')


def u_5_153(g):
    har(g, 'I en låda finns 5 röda, 3 blå och 2 gröna kulor.')
    lika(g['rättSvar'], '3/10')
    steg = [li(KLASS, p('Det finns 5 + 3 + 2 = 10 kulor, och 3 av dem är blå.'), mt(r'P(\text{blå})=\frac{3}{10}'))]
    return enkel(steg, r'\(\dfrac{3}{10}\)', 'Lägg ihop alla kulor för att få antalet möjliga utfall.')


def u_5_158(g):
    har(g, 'ur en påse med 3 röda och 7 blå kulor')
    # Nästan samma kulpåse som 5.153 (3/10). Nytt sammanhang.
    steg = [li(KLASS, p('Alla 28 elever har samma chans att vinna, och 8 av dem har glasögon.'),
               mt(r'P(\text{glasögon})=\frac{8}{28}=\frac27'))]
    return enkel(steg, r'\(\dfrac27\)', 'Hur många elever kan vinna, och hur många av dem har glasögon?',
                 t='I en klass med 28 elever har 8 elever glasögon. Läraren lottar ut en biobiljett i klassen. Hur '
                   'stor är sannolikheten att vinnaren har glasögon?',
                 rättSvar=br(8, 28))


def u_5_234(g):
    har(g, 'Hur stor är sannolikheten att få ett tal större än 4?')
    # Samma fråga som 5.43 och 5.413. Ny tärning.
    steg = [li('Gynnsamma utfall', p('7 och 8, alltså 2 av 8 sidor.')),
            li(KLASS, mt(r'P(\text{större än 6})=\frac28=\frac14'))]
    return enkel(steg, r'\(\dfrac14\)', 'Vilka av talen 1–8 är större än 6?',
                 t='En åttasidig tärning har talen 1–8. Hur stor är sannolikheten att få ett tal som är större än 6?',
                 rättSvar=br(2, 8))


def u_5_235(g):
    har(g, 'Vilket tal har han glömt?')
    lika(g['rättSvar'], 6)
    steg = [li('Lista de jämna utfallen', p('Av 1, 2, 3, 4, 5 och 6 är 2, 4 och 6 jämna.')),
            li(KLASS, mt(r'P(\text{jämnt})=\frac36=\frac12'), p(r'Leo har glömt 6 och fick därför \(\frac26\).'))]
    return enkel(steg, '6')


def u_5_236(g):
    har(g, 'Ett hjul har 10 lika stora fält, varav 4 är blå.')
    lika(g['rättSvar'], '2/5')
    steg = [li(KLASS, mt(r'P(\text{blått})=\frac{4}{10}=\frac25'))]
    return enkel(steg, r'\(\dfrac25\)', 'Hur stor del av hjulet är blått?')


def u_5_239(g):
    har(g, 'Av 20 kort är 7 märkta med bokstaven A.')
    lika(g['rättSvar'], '13/20')
    steg = [li('Räkna korten utan A', mt(r'20-7=13')),
            li(KLASS, mt(r'P(\text{utan A})=\frac{13}{20}'))]
    return enkel(steg, r'\(\dfrac{13}{20}\)')


def u_5_240(g):
    har(g, 'Hur stor är sannolikheten att få hjärter?')
    lika(g['rättSvar'], '1/4')
    steg = [li('En vanlig kortlek', p('52 kort i fyra färger, 13 av varje färg.')),
            li(KLASS, mt(r'P(\text{hjärter})=\frac{13}{52}=\frac14'))]
    return enkel(steg, r'\(\dfrac14\)')


def u_5_241(g):
    har(g, 'Hur stor är sannolikheten att få ett ess?')
    lika(g['rättSvar'], '1/13')
    steg = [li(KLASS, p('Det finns ett ess i varje färg, alltså 4 ess bland 52 kort.'),
               mt(r'P(\text{ess})=\frac{4}{52}=\frac{1}{13}'))]
    return enkel(steg, r'\(\dfrac{1}{13}\)')


def u_5_408(g):
    har(g, 'Hur stor är sannolikheten att få en sexa?')
    lika(g['rättSvar'], '1/6')
    steg = [li(KLASS, p('En av tärningens sex sidor visar en sexa.'), mt(r'P(\text{sexa})=\frac16'))]
    return enkel(steg, r'\(\dfrac16\)', 'Hur många av tärningens sidor visar en sexa?', kgInstruktion=None)


def u_5_409(g):
    har(g, 'Hur stor är sannolikheten att den visar ett jämnt tal?')
    # Samma fråga som 5.13. Ny tärning.
    steg = [li('Tal som är delbara med 3', p('3, 6, 9 och 12, alltså 4 av 12 sidor.')),
            li(KLASS, mt(r'P(\text{delbart med 3})=\frac{4}{12}=\frac13'))]
    return enkel(steg, r'\(\dfrac13\)', 'Skriv upp talen mellan 1 och 12 som 3 går jämnt upp i.',
                 t='En tolvsidig tärning har talen 1–12. Hur stor är sannolikheten att den visar ett tal som är delbart '
                   'med 3?',
                 rättSvar=br(4, 12), kgInstruktion=None)


def u_5_410(g):
    har(g, 'I en påse ligger 3 röda, 5 blå och 2 gröna kulor.')
    # Nästan samma kulpåse som 5.153. Nytt sammanhang.
    steg = [li(KLASS, p('Det finns 6 + 5 + 9 = 20 bitar, och 9 av dem smakar citron.'),
               mt(r'P(\text{citron})=\frac{9}{20}'))]
    return enkel(steg, r'\(\dfrac{9}{20}\)', 'Börja med att räkna alla bitar i påsen.',
                 t='I en godispåse finns 6 jordgubbsbitar, 5 lakritsbitar och 9 citronbitar. Du tar en bit utan att '
                   'titta. Hur stor är sannolikheten att du får en citronbit?',
                 rättSvar=br(9, 20), kgInstruktion=None)


def u_5_411(g):
    har(g, 'Hur stor är sannolikheten att du får hjärter?')
    # Samma fråga som 5.240. Nytt sammanhang.
    steg = [li(KLASS, p('Alla 40 kort är lika sannolika, och 14 av dem handlar om musik.'),
               mt(r'P(\text{musik})=\frac{14}{40}=\frac{7}{20}'))]
    return enkel(steg, r'\(\dfrac{7}{20}\)', 'Förkorta bråket om det går.',
                 t='Ett frågespel har 40 kort: 10 om sport, 14 om musik och 16 om historia. Du drar ett kort på måfå. '
                   'Hur stor är sannolikheten att det handlar om musik?',
                 rättSvar=br(14, 40), kgInstruktion=None)


def u_5_412(g):
    har(g, 'Hur stor är sannolikheten att du får ett ess?')
    # Samma fråga som 5.241. Klädda kort i stället.
    steg = [li('Gynnsamma kort', p('Tre klädda kort i var och en av de fyra färgerna:'), mt(r'4\cdot3=12')),
            li(KLASS, mt(r'P=\frac{12}{52}=\frac{3}{13}'))]
    return enkel(steg, r'\(\dfrac{3}{13}\)', 'Hur många knektar, damer och kungar finns det sammanlagt?',
                 t='En vanlig kortlek har 52 kort i fyra färger. I varje färg finns en knekt, en dam och en kung. Du '
                   'drar ett kort på måfå. Hur stor är sannolikheten att du får en knekt, en dam eller en kung?',
                 rättSvar=br(12, 52), kgInstruktion=None)


def u_5_413(g):
    har(g, 'Hur stor är sannolikheten att få minst 5 när du kastar en vanlig tärning?')
    # Samma fråga som 5.43. Nytt sammanhang.
    steg = [li(KLASS, p('Alla 30 bilar har samma chans att väljas, och 11 av dem är elbilar.'),
               mt(r'P(\text{elbil})=\frac{11}{30}'))]
    return enkel(steg, r'\(\dfrac{11}{30}\)', 'Alla bilar har samma chans att väljas. Hur många av dem är elbilar?',
                 t='På en parkering står 30 bilar, och 11 av dem är elbilar. En kontrollant väljer en bil på måfå. Hur '
                   'stor är sannolikheten att det är en elbil?',
                 rättSvar=br(11, 30), kgInstruktion=None)


def u_5_414(g):
    har(g, 'Tre av de åtta lika stora fälten på ett lyckohjul är blå.')
    # Samma hjul som 5.51 (3 av 8). Nytt hjul.
    steg = [li(KLASS, p('Hjulet har 5 + 4 + 3 = 12 fält, och 4 av dem är gula.'), mt(r'P(\text{gult})=\frac{4}{12}=\frac13'))]
    return enkel(steg, r'\(\dfrac13\)', 'Vilken andel av fälten är gula?',
                 t='Ett lyckohjul har 12 lika stora fält: 5 röda, 4 gula och 3 gröna. Hur stor är sannolikheten att '
                   'pilen stannar på gult?',
                 rättSvar=br(4, 12), kgInstruktion=None)


def u_5_416(g):
    har(g, 'kan <strong>inte</strong> vara en sannolikhet?')
    steg = [li(r'En sannolikhet ligger mellan 0 och 1: \(0\le P\le1\)',
               p('0 betyder att händelsen är omöjlig och 1 att den är säker.')),
            li('Pröva alternativen', p('0, 0,99 och 1 ligger alla mellan 0 och 1. Men 1,2 är större än 1.'))]
    return enkel(steg, '1,2')


# --- Klassisk sannolikhet: flera steg -----------------------------------------------------------------------------

def u_5_12(g):
    har(g, 'Hur få fält kan hjulet ha?')
    lika(g['rättSvar'], [12, 4, 3, 5])
    steg = [li('Antalet fält ska gå att dela både i tredjedelar och fjärdedelar',
               p('Det minsta tal som är delbart med både 3 och 4 är 12.')),
            li(r'Röda fält: \(\frac13\) av 12', mt(r'\frac13\cdot12=4')),
            li(r'Blå fält: \(\frac14\) av 12', mt(r'\frac14\cdot12=3')),
            li('Resten får en annan färg', mt(r'12-4-3=5'))]
    return enkel(steg, '12 fält: 4 röda, 3 blå och 5 med en annan färg')


def u_5_42(g):
    har(g, 'den ena visar exakt två prickar mer än den andra')
    lika(g['rättSvar'], '2/9')
    par = [(a, b) for a in range(1, 7) for b in range(1, 7) if abs(a - b) == 2]
    lika(len(par), 8)
    steg = [li('Alla utfall med två tärningar', p(r'Varje tärning har 6 sidor, så det finns \(6\cdot6=36\) lika '
                                                  r'sannolika par (första, andra).')),
            li('Par där skillnaden är 2', p('(1, 3), (2, 4), (3, 5), (4, 6) och omvänt (3, 1), (4, 2), (5, 3), (6, 4): '
                                            '8 par.')),
            li(KLASS, mt(r'P=\frac{8}{36}=\frac29'))]
    return enkel(steg, r'\(\dfrac29\)')


def u_5_44(g):
    har(g, 'Kan du färglägga ett lyckohjul med 15 lika stora fält')
    steg = [li(r'Gröna fält: \(\frac13\) av 15', mt(r'\frac13\cdot15=5')),
            li('Resten ska delas så att de röda är dubbelt så många som de blå',
               p(r'Med \(b\) blå fält finns \(2b\) röda.'), al(r'15-5=10', r'2b+b=10\ \Rightarrow\ 3b=10')),
            li('Inget helt antal fält', p(r'10 är inte delbart med 3, så \(b\) blir inte ett heltal.'))]
    return enkel(steg, 'Det går inte, eftersom de 10 fält som inte är gröna inte kan delas i förhållandet 2 : 1.')


def u_5_46(g):
    har(g, 'Du väljer en karamell slumpmässigt.')
    lika(g['rättSvar'], '3/4')
    lika(Fr(1, 2) * 1 + Fr(1, 2) * Fr(1, 2), Fr(3, 4))
    steg = [li('Två lika sannolika fall för den okända karamellen', p(r'Grön med sannolikheten \(\frac12\) och röd med '
                                                                      r'sannolikheten \(\frac12\).')),
            li('Fall 1: båda är gröna', p('Då blir karamellen du väljer grön med sannolikheten 1.')),
            li('Fall 2: den andra är röd', p(r'Då är en av två karameller grön, sannolikheten \(\frac12\).')),
            li('Väg ihop fallen', mt(r'P(\text{grön})=\frac12\cdot1+\frac12\cdot\frac12=\frac34'))]
    return enkel(steg, r'\(\dfrac34\)')


def u_5_48(g):
    har(g, 'I en korg finns tre gånger så många röda bollar som vita.')
    lika(g['rättSvar'], '1/4')
    steg = [li('Välj ett exempel som passar', p('Om det finns 1 vit boll finns det 3 röda, alltså 4 bollar. Andelen '
                                                'vita blir densamma med till exempel 5 vita och 15 röda.')),
            li(KLASS, mt(r'P(\text{vit})=\frac{1}{1+3}=\frac14'))]
    return enkel(steg, r'\(\dfrac14\)')


def u_5_50(g):
    har(g, 'Förklara vad Amir har missat.')
    steg = [li('Vad väljs slumpmässigt?', p('Amir drar ett av fyra kort. Det är korten som är lika sannolika, inte de '
                                            'tre olika talen.')),
            li('Gynnsamma kort', p('Bara kortet med 2 är jämnt.')),
            li(KLASS, mt(r'P(\text{jämnt})=\frac14')),
            li('Amirs misstag', p('Talet 1 finns på två kort, så talen 1, 2 och 3 är inte lika sannolika.'))]
    return enkel(steg, r'\(\dfrac14\). Amir har räknat de tre olika talen som lika sannolika, men talet 1 finns på två '
                       r'kort.')


def u_5_151(g):
    har(g, 'Hur många kulor av varje färg fanns i påsen från början?')
    lika(g['rättSvar'], [4, 8])
    lika(Fr(4, 12), Fr(1, 3))
    lika(Fr(6, 14), Fr(3, 7))
    steg = [li(r'Uttryck de blå med antalet röda \(r\)', p(r'Om chansen för rött är \(\frac13\) är \(\frac23\) av kulorna '
                                                          r'blå, alltså dubbelt så många som de röda: \(2r\) blå.')),
            li('Efter två nya röda kulor', mt(r'P(\text{röd})=\frac{r+2}{3r+2}=\frac37')),
            li('Korsmultiplicera och lös', al(r'7(r+2)=3(3r+2)', r'7r+14=9r+6', r'r=4')),
            li('Kontroll', p(r'4 röda och 8 blå ger \(\frac{4}{12}=\frac13\). Med två röda till blir det '
                             r'\(\frac{6}{14}=\frac37\).'))]
    return enkel(steg, '4 röda och 8 blå kulor')


def u_5_164(g):
    har(g, 'Tre fält är gröna och sannolikheten för grönt är')
    lika(g['rättSvar'], 8)
    steg = [li(KLASS, p(r'Med \(n\) fält är'), mt(r'\frac{3}{n}=\frac38')),
            li('Jämför nämnarna', p(r'Täljarna är lika, så nämnarna är också lika: \(n=8\).'))]
    return enkel(steg, '8 fält')


def u_5_237(g):
    har(g, 'I en påse finns 5 röda kulor. Sannolikheten att dra rött är')
    # Samma uppgift som 5.164 med andra tal (5/n = 5/12). Nu en fjärdedel.
    steg = [li(KLASS, p(r'Med \(n\) kulor är'), mt(r'\frac{5}{n}=\frac14')),
            li(r'Lös ut \(n\)', p('De 5 röda kulorna är en fjärdedel av alla kulor.'), mt(r'n=4\cdot5=20'))]
    return enkel(steg, '20 kulor', 'De röda kulorna är en fjärdedel av alla kulor.',
                 t=r'I en påse finns 5 röda kulor. Sannolikheten att dra en röd kula är \(\frac14\). Hur många kulor '
                   r'finns det i påsen?',
                 rättSvar=20)


def u_5_238(g):
    har(g, 'I vilket lotteri är vinstchansen störst?')
    steg = [li(r'Vinstchansen är \(P=\dfrac{\text{vinstlotter}}{\text{alla lotter}}\)',
               al(r'P(A)=\frac38=0{,}375=37{,}5\ \%', r'P(B)=\frac{4}{10}=0{,}40=40\ \%')),
            li('Jämför', p('40 % är mer än 37,5 %.'))]
    return enkel(steg, 'Lotteri B')


def u_5_244(g):
    har(g, 'Ett lyckohjul har 9 röda fält.')
    # Samma typ av lyckohjul som 5.164. Nytt sammanhang.
    steg = [li(KLASS, p(r'Med \(n\) knappar är'), mt(r'\frac{9}{n}=\frac38')),
            li('Förläng bråket så att täljaren blir 9', mt(r'\frac38=\frac{3\cdot3}{8\cdot3}=\frac{9}{24}')),
            li('Jämför nämnarna', mt(r'n=24'))]
    return enkel(steg, '24 knappar', r'Med vilket tal ska du förlänga \(\frac38\) för att täljaren ska bli 9?',
                 t=r'I en burk med knappar är 9 knappar röda. Du tar en knapp utan att titta, och sannolikheten att den '
                   r'är röd är \(\frac38\). Hur många knappar finns det i burken?')


def u_5_245(g):
    har(g, 'Vilket av talen kan vara den exakta sannolikheten')
    steg = [li('Antalet röda kulor är sannolikheten gånger 20', p('Det antalet måste vara ett heltal.')),
            li('Pröva alternativen', al(r'0{,}33\cdot20=6{,}6', r'0{,}35\cdot20=7', r'0{,}36\cdot20=7{,}2',
                                        r'0{,}37\cdot20=7{,}4'))]
    return enkel(steg, '0,35')


# --- Antal ur sannolikhet -----------------------------------------------------------------------------------------

def u_5_49(g):
    har(g, 'Hur många av lotterna ger vinst?')
    lika(g['rättSvar'], '7')
    steg = [li('Sannolikheten är andelen vinstlotter', mt(r'\frac{x}{20}=0{,}35')),
            li(r'Lös ut \(x\)', mt(r'x=0{,}35\cdot20=7'))]
    return enkel(steg, '7 lotter')


def u_5_243(g):
    har(g, 'Ett lotteri har 30 lotter.')
    lika(g['rättSvar'], 12)
    # Samma lottlåda som 5.49. Nytt sammanhang.
    steg = [li('Sannolikheten är andelen sura bitar', mt(r'\frac{x}{30}=0{,}40')),
            li(r'Lös ut \(x\)', mt(r'x=0{,}40\cdot30=12'))]
    return enkel(steg, '12 sura bitar', 'Sannolikheten 0,40 betyder att 40 % av bitarna är sura.',
                 t='I en skål ligger 30 godisbitar. Sannolikheten att en bit du tar utan att titta är sur är 0,40. Hur '
                   'många sura godisbitar finns det i skålen?')


def u_5_415(g):
    har(g, 'Hur många vinstlotter kan du förvänta dig om du köper 200 lotter?')
    lika(g['rättSvar'], 30)
    steg = [li(FORV, mt(r'0{,}15\cdot200=30'))]
    return enkel(steg, '30 vinstlotter')


# --- Relativ frekvens ---------------------------------------------------------------------------------------------

def u_5_556(g):
    har(g, 'Hur stor är den relativa frekvensen för träff?')
    lika(g['rättSvar'], 0.75)
    steg = [li(RELF, mt(r'\frac{36}{48}=0{,}75'))]
    return enkel(steg, '0,75, alltså 75 %', rättSvar='3/4', svarFormat='sannolikhet', kgInstruktion=None)


def u_5_557(g):
    har(g, 'Du kastar en kapsyl 200 gånger.')
    lika(g['rättSvar'], 37)
    steg = [li(RELF, mt(r'\frac{74}{200}=0{,}37')),
            li('Den relativa frekvensen uppskattar sannolikheten',
               p('En kapsyl är inte symmetrisk, så sannolikheten kan bara uppskattas med försök.'))]
    return enkel(steg, '0,37, alltså 37 %', rättSvar='37/100', svarFormat='sannolikhet', svarEnhet=None,
                 tolerans=1e-9)


def u_5_558(g):
    har(g, 'Uppskatta hur många trasiga lampor')
    lika(g['rättSvar'], 72)
    steg = [li(RELF, mt(r'\frac{15}{1\,250}=0{,}012')),
            li(FORV, mt(r'0{,}012\cdot6\,000=72'))]
    return enkel(steg, '72 trasiga lampor')


def u_5_559(g):
    har(g, 'Vilken slutsats kan du dra av försöket?')
    steg = [li(RELF, mt(r'\frac{7}{10}=0{,}7')),
            li('Få försök varierar mycket', p('Med ett vanligt mynt är 7 krona på 10 kast inte ovanligt. Först efter '
                                              'många kast blir den relativa frekvensen stabil.'))]
    return enkel(steg, 'Tio kast är för få för att dra säkra slutsatser om myntet.')


def u_5_560(g):
    har(g, 'Vad brukar hända med den relativa frekvensen för sexa')
    steg = [li(KLASS, mt(r'P(\text{sexa})=\frac16')),
            li('Många kast', p(r'Den relativa frekvensen varierar mycket i början, men med fler kast hamnar den allt '
                               r'närmare \(\frac16\).'))]
    return enkel(steg, r'Den närmar sig \(\frac16\).')


def u_5_561(g):
    har(g, 'Vid en trafikräkning var 132 av de 480 fordonen lastbilar.')
    lika(g['rättSvar'], 0.28)  # låst av tools/sprak-2026-11-17.test.js
    steg = [li(RELF, mt(r'\frac{132}{480}=0{,}275\approx0{,}28')),
            li('Den relativa frekvensen uppskattar sannolikheten',
               p('Ungefär 28 % av fordonen var lastbilar.'))]
    return enkel(steg, 'cirka 0,28')


def u_5_562(g):
    har(g, 'Maja har vunnit 18 av sina 60 senaste matcher')
    lika(g['rättSvar'], 75)
    steg = [li(RELF, mt(r'\frac{18}{60}=0{,}3')),
            li(FORV, mt(r'0{,}3\cdot250=75'))]
    return enkel(steg, '75 matcher')


def u_5_568(g):
    har(g, 'På 1600-talet undrade spelare i Florens')
    lika(g['rättSvar'][1], 0.125)  # låst av tools/sprak-2026-11-17.test.js
    def ordningar(a, b, c):
        return len({x for x in __import__('itertools').permutations((a, b, c))})
    nio = [(1, 2, 6), (1, 3, 5), (1, 4, 4), (2, 2, 5), (2, 3, 4), (3, 3, 3)]
    tio = [(1, 3, 6), (1, 4, 5), (2, 2, 6), (2, 3, 5), (2, 4, 4), (3, 3, 4)]
    lika(sum(ordningar(*x) for x in nio), 25)
    lika(sum(ordningar(*x) for x in tio), 27)
    steg = [li('Håll isär de tre tärningarna', p(r'Varje tärning har 6 sidor, så det finns \(6^3=216\) lika sannolika '
                                                 r'utfall.')),
            li('Uppdelningarna kan ordnas på olika många sätt',
               p(r'Tre olika tal, till exempel 1 + 2 + 6, kan komma i \(3\cdot2\cdot1=6\) ordningar. Två lika tal, '
                 r'till exempel 1 + 4 + 4, kan komma i 3 ordningar. Tre lika tal, 3 + 3 + 3, kan bara komma på ett '
                 r'sätt.')),
            li('Summan 9', al(r'6+6+3+3+6+1=25\text{ utfall}', r'P(9)=\frac{25}{216}\approx0{,}116')),
            li('Summan 10', al(r'6+6+3+6+3+3=27\text{ utfall}', r'P(10)=\frac{27}{216}=0{,}125')),
            li('Tolka', p('Summan 10 är lite vanligare, fast båda summorna har sex uppdelningar. Galileo Galilei '
                          'förklarade det på det här sättet.'))]
    return enkel(steg, r'\(P(9)\approx0{,}116\) och \(P(10)=0{,}125\)')


def u_5_569(g):
    har(g, 'Av 600 kast med en tärning gav 130 en sexa.')
    lika(g['rättSvar'][1], 100)
    a = [li(RELF, mt(r'\frac{130}{600}\approx0{,}217'))]
    b = [li(FORV, p(r'Med en symmetrisk tärning är \(P(\text{sexa})=\frac16\).'), mt(r'600\cdot\frac16=100')),
         li('Jämför med försöket', p('130 sexor är betydligt fler än 100. Det tyder på att tärningen kanske inte är '
                                     'symmetrisk.'))]
    return dict(s=delad([facit(a, 'cirka 0,217'), facit(b, '100 sexor')]))


def u_5_575(g):
    har(g, 'Ungefär hur många röda kulor finns i påsen?')
    lika(g['rättSvar'], 8)
    steg = [li(RELF, mt(r'\frac{72}{200}=0{,}36'), p('Den används som uppskattning av sannolikheten för rött.')),
            li('Ställ upp en ekvation för antalet röda', p(r'Med \(r\) röda kulor finns \(r+15\) kulor.'),
               mt(r'\frac{r}{r+15}=0{,}36')),
            li('Lös ekvationen', al(r'r=0{,}36(r+15)', r'r=0{,}36r+5{,}4', r'0{,}64r=5{,}4', r'r\approx8{,}4')),
            li('Antalet är ett heltal', p('Det finns troligen ungefär 8 röda kulor.'))]
    return enkel(steg, 'ungefär 8 röda kulor')


def med_format(fn):
    """Ett svar som är ett bråk får formatet sannolikhet, så att också decimaltal och procent godtas när de är rätt
    avrundade (KG underkände annars 0,29 för 2/7 och 25 % för 1/4)."""
    def ny(g):
        d = fn(g)
        r = d.get('rättSvar', g.get('rättSvar'))
        if isinstance(r, str) and re.fullmatch(r'\d+/\d+', r):
            d['svarFormat'] = 'sannolikhet'
        return d
    return ny


ANDRINGAR = {k: med_format(f) for k, f in andringar(globals()).items()}
lika(len(ANDRINGAR), 47)

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
