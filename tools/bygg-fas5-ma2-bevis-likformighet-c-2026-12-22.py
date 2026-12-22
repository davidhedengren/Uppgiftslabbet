r"""Kvalitetslyft fas 5, Ma2c: bevis_likformighet, tredje delen 3.438–3.487 (16 uppgifter, 2026-12-22).

Förut:
- Bevisen på A-nivå (3.438–3.446) var lösa stycken med ”Steg 1”, punktlistor och ⟹-kedjor.
- I 3.438 och 3.443 hamnade halva beviset i svarsraden.
- 3.471–3.487 hade lösa stycken eller ⇒-kedjor.
- Ledtrådarna hade hörn och sträckor utan matematikläge.

Nu:
- Varje bevis är en steglista där rubriken visar vinklarna eller kvoterna som används, och svarsraden är slutsatsen.
- 3.438 behåller bedömningsraden ”Kommunikation (1 A-poäng)” efter facit, eftersom analysverktyget läser den.
- I Novas citat i 3.445 står ”Därför är” i stället för ”Alltså är”.
- Delkort b i 3.440 och 3.441 motiverar likformigheten kort på nytt.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-bevis-likformighet-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'bevis_likformighet'
KOMM = ('<p><strong>Kommunikation (1 A-poäng).</strong> Lösningen använder tydliga beteckningar och redovisar hur de '
        'avgörande leden leder fram till slutsatsen.</p>')


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def u_3_438(g):
    steg = [li(r'Alternatvinklar: \(\angle BEA=\angle EAC=v\)',
               p(r'\(BE\parallel AC\), och linjen \(AE\) skär båda.')),
            li(r'Triangeln \(ABE\) är likbent: \(BE=AB\)',
               p(r'\(\angle BAE=v\), eftersom \(AD\) är bisektris. Triangeln har två lika stora vinklar, \(v\) vid \(A\) och '
                 r'\(v\) vid \(E\), så sidorna mitt emot dem är lika långa.')),
            li(r'Två par lika vinklar: \(\triangle BDE\sim\triangle CDA\)',
               p(r'\(\angle BDE=\angle CDA\) (vertikalvinklar) och \(\angle BED=\angle CAD=v\) (steg 1). Hörnen motsvarar '
                 r'varandra: \(B\) och \(C\), \(D\) och \(D\), \(E\) och \(A\).')),
            li(r'Motsvarande sidor: \(\frac{BD}{DC}=\frac{BE}{AC}\)'),
            li(r'Sätt in \(BE=AB\) från steg 2', mt(r'\frac{BD}{DC}=\frac{AB}{AC}'))]
    return dict(s=facit(steg, r'\(\dfrac{BD}{DC}=\dfrac{AB}{AC}\)') + KOMM,
                ledtrad=p(r'Använd alternatvinklar vid de parallella linjerna \(BE\) och \(AC\). Vad kan du då säga om '
                          r'triangeln \(ABE\)? Leta sedan efter två likformiga trianglar med ett hörn i \(D\).'))


def u_3_439(g):
    a = [li(r'Bisektrissatsen: \(\frac{BD}{DC}=\frac{AB}{AC}\)', mt(r'\frac{BD}{DC}=\frac{12}{8}'),
            mt(r'\frac{BD}{DC}=\frac32')),
         li(r'\(BC=15\) cm delas i \(3+2=5\) delar', mt(r'BD=\frac35\cdot15'), mt(r'BD=9\text{ cm}'),
            p(r'Då är \(DC=6\) cm.'))]
    b = [li(r'Bisektrissatsen i \(\triangle ABD\): \(\frac{AI}{ID}=\frac{AB}{BD}\)',
            p(r'\(BI\) delar vinkeln \(B\) mitt itu och möter den motstående sidan \(AD\) i \(I\). Sidorna intill vinkeln '
              r'\(B\) är \(AB=12\) cm och \(BD=9\) cm.'),
            mt(r'\frac{AI}{ID}=\frac{12}{9}'), mt(r'\frac{AI}{ID}=\frac43'))]
    return delfl(g, (a, r'\(BD=9\) cm.', r'I vilket förhållande delas \(BC\)? Hur många delar blir det totalt?'),
                 (b, r'\(\frac{AI}{ID}=\frac{4}{3}\).', r'\(BI\) är bisektris i triangeln \(ABD\). Vilken sida delar den, '
                                                         r'och vilka två sidor ligger intill vinkeln \(B\)?'),
                 ledtrad=r'<p>a) I vilket förhållande delas \(BC\)? Hur många delar blir det totalt?</p>'
                         r'<p>b) Använd bisektrissatsen en gång till, men nu i triangeln \(ABD\).</p>')


def u_3_440(g):
    lika_d = li(r'Motstående vinklar i en parallellogram: \(\angle ADE=\angle FBA\)')
    lika_a = li(r'Alternatvinklar: \(\angle DAE=\angle BFA\)', p(r'\(AD\parallel BF\), och linjen \(AF\) skär båda.'))
    lik = li(r'Två par lika vinklar: \(\triangle ADE\sim\triangle FBA\)',
             p(r'Hörnen motsvarar varandra: \(A\) och \(F\), \(D\) och \(B\), \(E\) och \(A\).'))
    a = [lika_d, lika_a, lik,
         li(r'Motsvarande sidor: \(\frac{DE}{BA}=\frac{AD}{FB}\)', mt(r'DE\cdot BF=AB\cdot AD'),
            p('Högerledet beror bara på parallellogrammens sidor, så produkten är densamma hur linjen genom A än dras.'))]
    b = [li(r'\(\triangle ADE\sim\triangle FBA\): \(\frac{DE}{AB}=\frac{AD}{BF}\)',
            p(r'\(\angle D=\angle B\) (motstående vinklar i parallellogrammen) och \(\angle DAE=\angle BFA\) '
              r'(alternatvinklar, eftersom \(AD\parallel BF\)).'), mt(r'\frac{8}{10}=\frac{6}{BF}')),
         li(r'Lös ut \(BF\): \(BF=\frac{10\cdot6}{8}\)', mt(r'BF=7{,}5\text{ cm}'))]
    return delfl(g, (a, r'Trianglarna har två par lika stora vinklar och är därför likformiga, vilket ger '
                        r'\(DE\cdot BF=AB\cdot AD\).',
                     r'Vilka vinklar är lika stora i en parallellogram? Vilka linjer är parallella, och vilka '
                     r'alternatvinklar bildas vid \(F\)?'),
                 (b, r'\(BF=7{,}5\) cm.', r'Leta efter två likformiga trianglar: en med hörnen \(A\), \(D\) och \(E\), och '
                                          r'en med hörnen \(F\), \(B\) och \(A\).'),
                 ledtrad=r'<p>a) Vilka vinklar är lika stora i en parallellogram? Vilka linjer är parallella, och vilka '
                         r'alternatvinklar bildas vid \(F\)?</p><p>b) Ställ upp förhållandet mellan motsvarande sidor.</p>')


def u_3_441(g):
    lik = li(r'Likformiga trianglar med spetsen i skuggans ände',
             p('Lampstolpen och personen står lodrätt. Den stora triangeln har lampans höjd, den lilla personens längd, och '
               'de har samma vinkel vid skuggans spets.'))
    a = [lik,
         li(r'Topptriangelsatsen: \(\frac{s}{6+s}=\frac{1{,}8}{4{,}5}\)', mt(r'\frac{s}{6+s}=0{,}4'), mt(r's=0{,}4(6+s)'),
            mt(r's=2{,}4+0{,}4s'), mt(r'0{,}6s=2{,}4'), mt(r's=4'))]
    b = [lik,
         li(r'Personen står \(x\) m från lampan: \(\frac{s}{x+s}=0{,}4\)', mt(r's=0{,}4x+0{,}4s'), mt(r'0{,}6s=0{,}4x'),
            mt(r's=\frac23x')),
         li(r'Spetsens avstånd till lampan: \(x+s=\frac53x\)',
            p(r'Varje meter som personen går flyttar spetsen \(\frac53\) meter, var personen än befinner sig.')),
         li(r'Spetsens fart \(=\frac53\cdot1{,}2\)', mt(r'\frac53\cdot1{,}2=2{,}0\text{ m/s}'))]
    return delf(g, (a, '4 m.'), (b, '2,0 m/s.'))


def u_3_442(g):
    a = [li(r'Lodrät sträcka från korsningen till marken, \(x\) m från den höga stolpen',
            p('Varje lina ger då en stor och en liten triangel som är likformiga.')),
         li(r'Linan från den låga stolpens topp: \(\frac h3=\frac x8\)',
            p(r'Den stora triangeln har höjden 3 m och basen 8 m, den lilla höjden \(h\) och basen \(x\).')),
         li(r'Linan från den höga stolpens topp: \(\frac h6=\frac{8-x}{8}\)'),
         li(r'Addera: \(\frac h3+\frac h6=\frac x8+\frac{8-x}{8}\)', mt(r'\frac{2h}{6}+\frac h6=1'), mt(r'\frac{3h}{6}=1'),
            mt(r'h=2'))]
    b = [li(r'Höjderna \(a\) och \(b\), avståndet \(d\) och punkten under korsningen \(x\) från stolpen \(a\)'),
         li(r'Linan från stolpen \(b\) till foten av stolpen \(a\): \(\frac hb=\frac xd\)',
            p(r'Trianglarna är rätvinkliga och har samma vinkel vid foten av stolpen \(a\).')),
         li(r'Linan från stolpen \(a\) till foten av stolpen \(b\): \(\frac ha=\frac{d-x}{d}\)'),
         li(r'Addera: \(\frac ha+\frac hb=\frac{d-x}{d}+\frac xd\)', mt(r'\frac ha+\frac hb=1'),
            p(r'Dela båda leden med \(h\).'), mt(r'\frac1a+\frac1b=\frac1h')),
         li(r'Avståndet \(d\) försvinner', p(r'\(h\) beror bara på stolparnas höjder.'))]
    return delfl(g, (a, r'\(h=2\) m.', 'Dra en lodrät sträcka från korsningspunkten ner till marken. Varje lina ger två '
                                       'likformiga trianglar. Ställ upp ett förhållande för varje lina och addera.'),
                 (b, r'Likformighetssambanden adderas till \(\frac1h=\frac1a+\frac1b\), och avståndet mellan stolparna '
                     r'förkortas bort.', r'Inför avståndet \(d\) mellan stolparna och ett okänt avstånd \(x\). Ställ upp ett '
                                         r'förhållande för varje lina och addera.'),
                 ledtrad='Dra en lodrät sträcka från korsningspunkten ner till marken. Varje lina ger då två likformiga '
                         'trianglar. Ställ upp ett förhållande för varje lina och addera.')


def u_3_443(g):
    return enkel(
        [li(r'Mittparallellsatsen: \(DE\parallel AB\) och \(DE=\frac12AB\)',
            p(r'\(D\) och \(E\) är mittpunkter på \(BC\) och \(AC\).')),
         li(r'Vertikalvinklar: \(\angle DTE=\angle ATB\)'),
         li(r'Alternatvinklar: \(\angle TDE=\angle TAB\)', p(r'\(DE\parallel AB\), och \(AD\) skär båda.')),
         li(r'Två par lika vinklar: \(\triangle TDE\sim\triangle TAB\)',
            p(r'Hörnen motsvarar varandra: \(T\) och \(T\), \(D\) och \(A\), \(E\) och \(B\).')),
         li(r'Längdskalan \(\frac{DE}{AB}=\frac12\) gäller också \(\frac{TD}{TA}\)', mt(r'\frac{TD}{TA}=\frac12'),
            mt(r'AT=2\cdot TD'),
            p(r'På samma sätt är \(BT=2\cdot TE\). Punkten \(T\) kallas triangelns tyngdpunkt.'))],
        r'\(AT=2\cdot TD\), eftersom trianglarna \(TDE\) och \(TAB\) är likformiga med längdskalan \(\frac12\).',
        ledtrad=r'Dra sträckan \(DE\). Vad säger mittparallellsatsen om \(DE\)? Leta sedan efter två likformiga '
                r'trianglar med ett hörn i \(T\).')


def u_3_444(g):
    a = [li(r'Vertikalvinklar: \(\angle APD=\angle CPM\)'),
         li(r'Alternatvinklar: \(\angle PAD=\angle PCM\)', p(r'\(AD\parallel BC\) (motstående sidor i kvadraten), och '
                                                             r'\(AC\) skär båda.')),
         li(r'Två par lika vinklar: \(\triangle APD\sim\triangle CPM\)'),
         li(r'\(M\) är mittpunkt: \(CM=\frac12BC=\frac12AD\)', mt(r'\frac{AP}{PC}=\frac{AD}{CM}'),
            mt(r'\frac{AP}{PC}=2'))]
    b = [li(r'Arean av \(\triangle ACD\): halva kvadraten', mt(r'\frac{6\cdot6}{2}=18\text{ cm}^2')),
         li(r'Samma höjd från \(D\): areorna förhåller sig som \(AP:AC\)',
            p(r'Trianglarna \(APD\) och \(ACD\) har samma höjd från \(D\) mot linjen \(AC\).')),
         li(r'\(AP:PC=2:1\) ger \(AP=\frac23AC\)', mt(r'\frac23\cdot18=12\text{ cm}^2'))]
    return delfl(g, (a, r'Trianglarna är likformiga med längdskalan \(AD:CM=2\), så \(AP:PC=2:1\).',
                     r'Leta efter två likformiga trianglar med ett gemensamt hörn i \(P\). Vilka sidor i kvadraten är '
                     r'parallella?'),
                 (b, '12 cm².', r'Jämför triangeln \(APD\) med triangeln \(ACD\). De har samma höjd från \(D\).'),
                 ledtrad=r'<p>a) Leta efter två likformiga trianglar med ett gemensamt hörn i \(P\). Vilka sidor i kvadraten '
                         r'är parallella?</p><p>b) Jämför triangeln \(APD\) med triangeln \(ACD\). De har samma höjd från '
                         r'\(D\).</p>')


def u_3_445(g):
    return enkel(
        [li(r'Sida–vinkel–sida kräver vinkeln mellan sidorna: här \(\angle A\)',
            p(r'Sidorna \(AB\) och \(AC\) möts i hörnet \(A\). Det är \(\angle A=\angle D\) som skulle behövas.')),
         li(r'Nova vet bara att \(\angle B=\angle E\)', p('Den vinkeln ligger inte mellan sidorna som har samma förhållande.')),
         li(r'Motexempel: \(\angle B=40^\circ\), \(AB=10\) och \(AC=8\)',
            p(r'Rita \(AB\) och en stråle från \(B\) med vinkeln \(40^\circ\). En cirkel med medelpunkt \(A\) och radien 8 '
              r'skär strålen i två punkter. Det ger två olika trianglar med samma data, en spetsvinklig och en trubbvinklig.'))],
        'Slutsatsen är inte bevisad. Den lika stora vinkeln ligger inte mellan de sidor som har samma förhållande.',
        ledtrad=r'I vilket hörn möts sidorna \(AB\) och \(AC\)? Är det den vinkeln som Nova vet är lika stor?',
        t=g['t'].replace('Alltså är trianglarna likformiga.', 'Därför är trianglarna likformiga.'))


def u_3_446(g):
    return enkel(
        [li(r'Dela \(h^2=pq\) med \(ph\): \(\frac hp=\frac qh\)', mt(r'\frac{CH}{AH}=\frac{HB}{CH}')),
         li(r'Rät vinkel och proportionella sidor: \(\triangle AHC\sim\triangle CHB\)',
            p(r'Båda trianglarna har en rät vinkel vid \(H\), och sidorna kring den räta vinkeln har samma förhållande. '
              r'Hörnen motsvarar varandra: \(A\) och \(C\), \(H\) och \(H\), \(C\) och \(B\).')),
         li(r'Motsvarande vinklar: \(\angle HCB=\angle HAC\)'),
         li(r'Vinkelsumman i \(\triangle AHC\): \(\angle HAC+\angle ACH=90^\circ\)'),
         li(r'Vinkeln vid \(C\): \(\angle ACB=\angle ACH+\angle HCB\)', mt(r'\angle ACB=\angle ACH+\angle HAC'),
            mt(r'\angle ACB=90^\circ'))],
        r'\(\angle ACB=\angle ACH+\angle HAC=90^\circ\), så vinkeln vid \(C\) är rät.',
        ledtrad=r'Skriv om \(h^2=pq\) som ett förhållande mellan två kvoter. Vilka två trianglar har en rät vinkel och '
                r'sidor i det förhållandet?')


def u_3_471(g):
    return enkel(
        [li(r'Den tredje vinkeln i den vänstra triangeln: \(180^\circ-47^\circ-71^\circ\)', mt(r'180^\circ-47^\circ-71^\circ=62^\circ')),
         li(r'Båda trianglarna har vinklarna \(47^\circ\), \(62^\circ\) och \(71^\circ\)',
            p('Två par lika stora vinklar räcker för likformighet.'))],
        'Ja')


def u_3_472(g):
    return enkel(
        [li(r'Den vänstra triangeln: \(180^\circ-40^\circ-75^\circ\)', mt(r'180^\circ-40^\circ-75^\circ=65^\circ'),
            p(r'Vinklarna är \(40^\circ\), \(65^\circ\) och \(75^\circ\).')),
         li(r'Den högra triangeln: \(180^\circ-75^\circ-60^\circ\)', mt(r'180^\circ-75^\circ-60^\circ=45^\circ'),
            p(r'Vinklarna är \(45^\circ\), \(60^\circ\) och \(75^\circ\).')),
         li(r'Bara \(75^\circ\) finns i båda', p('Trianglarna har olika form.'))],
        'Nej')


def u_3_473(g):
    return enkel(
        [li(r'Motsvarande vinklar är lika: \(x=\angle C\)',
            p(r'Vinkeln \(x\) sitter i hörnet \(F\), som motsvarar \(C\).')),
         li(r'Vinkelsumman i \(\triangle ABC\): \(\angle C=180^\circ-38^\circ-64^\circ\)', mt(r'\angle C=78^\circ'))],
        r'\(x=78^\circ\).')


def u_3_474(g):
    return enkel(
        [li(r'Motsvarande vinklar är lika: \(x=\angle B\)',
            p(r'Vinkeln \(x\) sitter i hörnet \(E\), som motsvarar \(B\).')),
         li(r'Vinkeln vid \(B\) är utsatt: \(\angle B=34^\circ\)')],
        r'\(x=34^\circ\).')


def u_3_480(g):
    return enkel(
        [li(r'Två par lika vinklar: \(\triangle ABP\sim\triangle CDP\)',
            p(r'Brädan och golvet är parallella, så \(\angle BAP=\angle DCP\) (alternatvinklar). Vinklarna vid \(P\) är '
              r'vertikalvinklar.')),
         li(r'Längdskalan: \(\frac{AB}{CD}=\frac{40}{60}\)', mt(r'\frac{BP}{PD}=\frac23')),
         li(r'Benet \(BD=110\) cm delas i \(2+3=5\) delar', mt(r'x=\frac25\cdot110'), mt(r'x=44'))],
        'Leden sitter 44 cm från B.',
        ledtrad=r'Benen, brädan och golvet bildar två trianglar som möts i \(P\). Varför är de likformiga, och hur '
                r'förhåller sig \(BP\) till \(PD\)?')


def u_3_483(g):
    return enkel(
        [li(r'Den lilla triangeln ovanför lådan har kateterna \(x\) och \(6-x\)',
            p('Taket har samma lutning hela vägen, så den lilla triangeln är likformig med hela triangeln med kateterna '
              '10 dm och 6 dm.')),
         li(r'Samma förhållande mellan kateterna: \(\frac{6-x}{x}=\frac{6}{10}\)', mt(r'10(6-x)=6x'), mt(r'60-10x=6x'),
            mt(r'60=16x'), mt(r'x=3{,}75'))],
        'Lådans sida kan vara högst 3,75 dm (37,5 cm).')


def u_3_487(g):
    return enkel(
        [li(r'Två par lika vinklar: \(\triangle ABD\sim\triangle ACB\)',
            p(r'Vinkeln \(A\) är gemensam och \(\angle ABD=\angle ACB\). Hörnen motsvarar varandra: \(A\) och \(A\), \(B\) '
              r'och \(C\), \(D\) och \(B\).')),
         li(r'Motsvarande sidor: \(\frac{AB}{AC}=\frac{AD}{AB}\)', mt(r'AB^2=AD\cdot AC'), mt(r'AB^2=4\cdot9=36'),
            mt(r'AB=6'))],
        r'\(x=6\).',
        ledtrad=r'Hitta två trianglar som har två par lika stora vinklar. Sidan \(AB\) finns i båda. Vilka sidor '
                r'motsvarar den?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
