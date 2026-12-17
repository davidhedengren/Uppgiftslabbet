r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `oberoende_handelser` (Försök med två föremål, 62 uppgifter).

Brister:
- 35 facit var steglistor utan rubriker (lösa meningar i en lista). Nu har varje steg en rubrik, och regeln står utskriven:
  multiplikationsprincipen \(P(A\text{ och }B)=P(A)\cdot P(B)\), komplementet \(1-P(A)\) eller ”minst en” som
  \(1-P(\text{ingen})\). 5.152 och 5.641–5.664 hade redan rubriker; där tas bara bråkinstruktionen bort (se nedan).
- För breda rader på mobil: rader som \(P(\text{…})=a\cdot b=c\) delas före sista likhetstecknet. I 5.02, 5.14, 5.660
  och 5.661 får delfacit dessutom rubriker med regeln, i stället för ”Identifiera händelserna” och ”Multiplicera”.
- Andragradsekvationer: 5.154 a (\(2p(1-p)=0{,}42\)) och 5.134 (\(t^2-1{,}4t+0{,}48=0\)) löses nu grafiskt med pq-formeln
  som alternativ, och båda har `geogebra: true` och `miniräknare: true`.
- Mallserier: 5.417–5.423 och 5.424–5.431 hade var sin gemensam ledtråd. Nu har alla egna ledtrådar.
- Kloner: 5.137 hade samma tal som 5.135 (0,3 · 0,4) och handlar nu om glömda nycklar och mobil. 5.423 var samma fråga
  som 5.132 (exakt två kronor på tre kast) och gäller nu exakt en krona på fem kast. 5.131 var samma beräkning som 5.430
  (exakt en av två med 0,8) och handlar nu om cykellampor med 0,85. 5.573 var nästan samma som 5.130 (exakt två
  straffkast av tre) och är nu en väderapp, med samma svar 0,441. 5.431 var en maskin som startar, som 5.165, och är nu
  straffar i fotboll. 5.418 är en frågesport med ja/nej-frågor i stället för ännu ett myntkast.
- Svarsformat: ”Svara i bråkform.” i 15 uppgifter, formatet procent i 5.131 och numeriskt i 5.425 och 5.431. Nu har alla
  sannolikhetssvar formatet sannolikhet, som godtar bråk, decimaltal och procent när de är rätt avrundade.
- Låsta värden: 5.573 (0,441 med snäv tolerans) och 5.641–5.664 (tools/ma1-oberoende-handelser-2026-10-25.test.js).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-oberoende-handelser-2026-12-17.py [--skriv]
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li, facit, delad, Plot, ROD  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'oberoende_handelser'

MULT = r'Multiplikationsprincipen för oberoende händelser: \(P(A\text{ och }B)=P(A)\cdot P(B)\)'
KOMP = r'Komplementhändelsen: \(P(\text{inte }A)=1-P(A)\)'
MINST = r'Minst en: \(P(\text{minst en})=1-P(\text{ingen})\)'
VAGAR = 'Lägg ihop sannolikheterna för de olika ordningarna'


def br(a, b):
    f = Fr(a, b)
    return f'{f.numerator}/{f.denominator}'


# --- Begrepp ------------------------------------------------------------------------------------------------------

def u_5_15(g):
    har(g, 'Påverkar resultatet i första kastet sannolikheten för krona i det andra kastet?')
    steg = [li('Myntet har inget minne', p('Det andra kastet görs på samma sätt oavsett hur det första blev.')),
            li('Oberoende händelser', p(r'Sannolikheten för krona är \(\frac12\) i varje kast.'))]
    return enkel(steg, r'Nej, sannolikheten är fortfarande \(\frac12\).')


def u_5_432(g):
    har(g, 'Vad betyder det att två händelser är oberoende?')
    steg = [li('Oberoende händelser', p('Om den ena händelsen inträffar eller inte ändrar inte sannolikheten för den '
                                        'andra. Till exempel påverkar ett myntkast inte nästa.')),
            li('Skilj från ”utesluter varandra”', p('Händelser som inte kan inträffa samtidigt utesluter varandra. Det '
                                                     'är något annat än oberoende.'))]
    return enkel(steg, 'Den ena händelsen påverkar inte sannolikheten för den andra.')


def u_5_129(g):
    har(g, 'Är händelserna oberoende av varandra?')
    steg = [li(r'Oberoende om \(P(A\text{ och }B)=P(A)\cdot P(B)\)', mt(r'P(A)\cdot P(B)=0{,}40\cdot0{,}50=0{,}20')),
            li('Jämför med det givna värdet', p(r'\(P(A\text{ och }B)=0{,}20\), samma som produkten.'))]
    return enkel(steg, r'Händelserna är oberoende, eftersom \(0{,}40\cdot0{,}50=0{,}20\).')


# --- Båda inträffar -----------------------------------------------------------------------------------------------

def u_5_135(g):
    har(g, 'Sannolikheten för regn är 0,3 på lördag och 0,4 på söndag.')
    lika(g['rättSvar'], '0.12')
    steg = [li(MULT, al(r'P(\text{regn båda dagarna})=0{,}3\cdot0{,}4', r'=0{,}12'))]
    return enkel(steg, '0,12')


def u_5_137(g):
    har(g, 'Två oberoende händelser har sannolikheterna 0,4 och 0,3.')
    # Samma tal som 5.135. Nytt sammanhang.
    nara(0.1 * 0.15, 0.015)
    steg = [li(MULT, al(r'P(\text{glömmer båda})=0{,}10\cdot0{,}15', r'=0{,}015'))]
    return enkel(steg, '0,015', 'Multiplicera sannolikheterna för de två händelserna.',
                 t='Leo glömmer nycklarna hemma med sannolikheten 0,10 och mobilen med sannolikheten 0,15. Det ena '
                   'påverkar inte det andra. Hur stor är sannolikheten att han glömmer både nycklarna och mobilen samma '
                   'dag?',
                 rättSvar='0.015')


def u_5_165(g):
    har(g, 'En maskin startar med sannolikheten 0,95 vid varje startförsök.')
    lika(g['rättSvar'], '0.9025')
    steg = [li(MULT, al(r'P(\text{startar båda gångerna})', r'=0{,}95\cdot0{,}95', r'=0{,}9025'))]
    return enkel(steg, '0,9025')


def u_5_417(g):
    har(g, 'Hur stor är sannolikheten att båda visar en sexa?')
    lika(g['rättSvar'], '1/36')
    steg = [li(MULT, al(r'P(\text{två sexor})=\frac16\cdot\frac16', r'=\frac{1}{36}'))]
    return enkel(steg, r'\(\dfrac{1}{36}\)', 'Hur stor är sannolikheten för en sexa på en tärning?', kgInstruktion=None)


def u_5_418(g):
    har(g, 'Du singlar slant tre gånger.')
    # Ännu ett myntkast, som 5.646. Nytt sammanhang med samma tal.
    steg = [li('Chansen att gissa rätt på en fråga', p(r'Två svar, ja och nej, så \(P(\text{rätt})=\frac12\).')),
            li(MULT, al(r'P(\text{alla rätt})=\frac12\cdot\frac12\cdot\frac12', r'=\frac18'))]
    return enkel(steg, r'\(\dfrac18\)', 'Hur stor är chansen att gissa rätt på en ja/nej-fråga?',
                 t='I en frågesport finns tre frågor som besvaras med ja eller nej. Du gissar på alla tre. Hur stor är '
                   'sannolikheten att du gissar rätt på alla?',
                 kgInstruktion=None)


def u_5_419(g):
    har(g, 'Hur stor är sannolikheten att pilen stannar på 5 och myntet visar krona?')
    lika(g['rättSvar'], '1/10')
    steg = [li(MULT, mt(r'P(5\text{ och krona})=\frac15\cdot\frac12=\frac{1}{10}'))]
    return enkel(steg, r'\(\dfrac{1}{10}\)', 'Hjulet och myntet påverkar inte varandra. Bestäm sannolikheten för var '
                                            'och en först.', kgInstruktion=None)


def u_5_420(g):
    har(g, 'en etta i första kastet och ett jämnt tal i det andra?')
    lika(g['rättSvar'], '1/12')
    steg = [li('Sannolikheten i varje kast', al(r'P(\text{etta})=\frac16', r'P(\text{jämnt})=\frac36=\frac12')),
            li(MULT, mt(r'P=\frac16\cdot\frac12=\frac{1}{12}'))]
    return enkel(steg, r'\(\dfrac{1}{12}\)', 'Hur många av tärningens sidor är jämna?', kgInstruktion=None)


def u_5_643(g):
    har(g, 'Hur stor är sannolikheten att båda visar ett udda tal?')
    return dict(kgInstruktion=None)


def u_5_645(g):
    har(g, 'Koden till ett cykellås består av tre siffror')
    return dict(kgInstruktion=None)


def u_5_646(g):
    har(g, 'Hur stor är sannolikheten att få krona fyra gånger i rad')
    return dict(kgInstruktion=None)


def u_5_648(g):
    har(g, 'Du snurrar på hjulet två gånger.')
    return dict(kgInstruktion=None)


def u_5_649(g):
    har(g, 'minst en av dem visar en etta eller en tvåa?')
    return dict(kgInstruktion=None)


def u_5_652(g):
    har(g, 'En familj har tre barn.')
    return dict(kgInstruktion=None)


def u_5_653(g):
    har(g, 'Hur stor är sannolikheten att summan blir 11?')
    return dict(kgInstruktion=None)


def u_5_657(g):
    har(g, 'alla är födda på en lördag')
    return dict(kgInstruktion=None)


def u_5_424(g):
    har(g, 'Sannolikheten för \\(A\\) är 0,3 och för \\(B\\) är den 0,6.')
    lika(g['rättSvar'], 0.18)
    steg = [li(MULT, mt(r'P(A\text{ och }B)=0{,}3\cdot0{,}6=0{,}18'))]
    return enkel(steg, '0,18', 'När händelserna är oberoende multiplicerar du deras sannolikheter.')


def u_5_425(g):
    har(g, 'Beräkna \\(P(A\\text{ och }B)\\).')
    lika(g['rättSvar'], 0.2)
    steg = [li(MULT, mt(r'P(A\text{ och }B)=0{,}5\cdot0{,}4=0{,}2'))]
    return enkel(steg, '0,2', 'Att multiplicera med 0,5 är detsamma som att ta hälften.', svarFormat='sannolikhet')


def u_5_426(g):
    har(g, 'Chansen att det regnar i morgon är 0,2.')
    lika(g['rättSvar'], 0.02)
    steg = [li(MULT, al(r'P(\text{regn och försening})=0{,}2\cdot0{,}1', r'=0{,}02'))]
    return enkel(steg, '0,02', 'Båda ska inträffa. Multiplicera 0,2 med 0,1.')


def u_5_427(g):
    har(g, 'Hur stor är sannolikheten att hon sätter alla tre')
    lika(g['rättSvar'], 0.343)
    steg = [li(MULT, al(r'P(\text{alla tre})=0{,}7\cdot0{,}7\cdot0{,}7=0{,}7^3', r'=0{,}343'))]
    return enkel(steg, '0,343', 'Samma sannolikhet ska multipliceras tre gånger.')


def u_5_428(g):
    har(g, 'Hur stor är sannolikheten att båda är hela?')
    lika(g['rättSvar'], 0.9604)
    steg = [li(KOMP, al(r'P(\text{hel})=1-0{,}02', r'=0{,}98')),
            li(MULT, al(r'P(\text{båda hela})=0{,}98\cdot0{,}98', r'=0{,}9604'))]
    return enkel(steg, '0,9604', 'Bestäm först sannolikheten att en komponent är hel.')


def u_5_429(g):
    har(g, 'Hur stor är sannolikheten att du får grönt vid båda?')
    lika(g['rättSvar'], 0.36)
    steg = [li(KOMP, al(r'P(\text{grönt})=1-0{,}4', r'=0{,}6')),
            li(MULT, al(r'P(\text{grönt vid båda})=0{,}6\cdot0{,}6', r'=0{,}36'))]
    return enkel(steg, '0,36', 'Frågan gäller grönt, men sannolikheten för rött är given.')


def u_5_431(g):
    har(g, 'En maskin startar med sannolikheten 0,9 vid varje försök.')
    lika(g['rättSvar'], 0.6561)
    # Samma sammanhang som 5.165 (maskin som startar). Nytt sammanhang med samma tal.
    steg = [li(MULT, al(r'P(\text{fyra mål})=0{,}9^4', r'=0{,}6561'))]
    return enkel(steg, '0,6561', 'Alla fyra straffar ska bli mål. Multiplicera samma sannolikhet fyra gånger.',
                 t='En fotbollsspelare sätter en straff med sannolikheten 0,9. Straffarna påverkar inte varandra. Hur '
                   'stor är sannolikheten att hon sätter fyra straffar i rad?',
                 kgInstruktion=None, svarFormat='sannolikhet')


def u_5_159(g):
    har(g, 'att du får krona och att tärningen visar mer än 4?')
    lika(g['rättSvar'], '1/6')
    steg = [li('Sannolikheten för var och en', al(r'P(\text{krona})=\frac12', r'P(\text{mer än 4})=\frac26=\frac13')),
            li(MULT, mt(r'P=\frac12\cdot\frac13=\frac16'))]
    return enkel(steg, r'\(\dfrac16\)')


def u_5_133(g):
    har(g, 'Du singlar slant och kastar en vanlig tärning.')
    lika(g['rättSvar'], ['1/12', '1/4'])
    a = [li(MULT, al(r'P(\text{krona och sexa})=\frac12\cdot\frac16', r'=\frac{1}{12}'))]
    b = [li(r'Jämnt tal på tärningen', p(r'2, 4 och 6, alltså \(P(\text{jämnt})=\frac36=\frac12\).')),
         li(MULT, al(r'P(\text{klave och jämnt})=\frac12\cdot\frac12', r'=\frac14'))]
    return flerdel([('', a, r'\(\dfrac{1}{12}\)', 'Myntet och tärningen påverkar inte varandra. Multiplicera.', ''),
                    ('', b, r'\(\dfrac14\)', 'Hur stor är sannolikheten för ett jämnt tal på tärningen?', '')],
                   svarFormat=['sannolikhet', 'sannolikhet'])


def u_5_136(g):
    har(g, 'Om någon komponent går sönder stannar systemet.')
    lika(g['rättSvar'], ['0.729', '0.271'])
    a = [li('Systemet fungerar bara om alla tre komponenterna fungerar', p('Alla tre ska fungera samtidigt.')),
         li(MULT, al(r'P(\text{fungerar})=0{,}90^3', r'=0{,}729'))]
    b = [li(KOMP, p('Systemet stannar om det inte fungerar.'), al(r'P(\text{stannar})=1-0{,}729', r'=0{,}271'))]
    return flerdel([('', a, '0,729', 'Alla tre komponenterna måste fungera.', ''),
                    ('', b, '0,271', 'Systemet stannar när det inte fungerar. Använd a.', '')])


# --- Exakt en, exakt två ------------------------------------------------------------------------------------------

def u_5_131(g):
    har(g, 'Du sår två frön.')
    # Samma beräkning som 5.430 (exakt en av två med 0,8). Nytt sammanhang och ny sannolikhet.
    nara(2 * 0.85 * 0.15, 0.255)
    steg = [li('Två ordningar ger att bara en lampa fungerar', p('Framlampan fungerar och baklampan inte, eller tvärtom.')),
            li(MULT, al(r'0{,}85\cdot0{,}15=0{,}1275', r'0{,}15\cdot0{,}85=0{,}1275')),
            li(VAGAR, al(r'P(\text{bara en})=2\cdot0{,}1275', r'=0{,}255'))]
    return enkel(steg, '0,255, alltså 25,5 %', 'Det finns två sätt: bara framlampan eller bara baklampan fungerar.',
                 t='En cykel har en framlampa och en baklampa. Efter vintern fungerar varje lampa med sannolikheten 0,85, '
                   'oberoende av den andra. Hur stor är sannolikheten att bara en av lamporna fungerar?',
                 rättSvar=0.255, svarFormat='sannolikhet', tolerans=1e-9)


def u_5_430(g):
    har(g, 'Hur stor är sannolikheten att hon träffar exakt en gång?')
    lika(g['rättSvar'], 0.32)
    steg = [li('Exakt en träff kan komma på två sätt', p('Träff–miss eller miss–träff.')),
            li(MULT, al(r'0{,}8\cdot0{,}2=0{,}16', r'0{,}2\cdot0{,}8=0{,}16')),
            li(VAGAR, al(r'P(\text{exakt en})=0{,}16+0{,}16', r'=0{,}32'))]
    return enkel(steg, '0,32', 'Träffen kan komma i första eller i andra kastet.')


def u_5_421(g):
    har(g, 'Hur stor är sannolikheten att få krona exakt en gång?')
    lika(g['rättSvar'], '1/2')
    steg = [li('Alla utfall med två kast', p('KK, KL, LK och LL är lika sannolika.')),
            li('Exakt en krona', p('KL och LK, alltså 2 av 4 utfall.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P=\frac24=\frac12'))]
    return enkel(steg, r'\(\dfrac12\)', 'Skriv upp alla fyra utfallen med K för krona och L för klave.',
                 kgInstruktion=None)


def u_5_422(g):
    har(g, 'Hur stor är sannolikheten att du får exakt en sexa?')
    lika(g['rättSvar'], '5/18')
    steg = [li('Sexan kan komma i första eller i andra kastet', p('Sexa–inte sexa eller inte sexa–sexa.')),
            li(MULT, mt(r'\frac16\cdot\frac56=\frac{5}{36}')),
            li(VAGAR, al(r'P(\text{exakt en sexa})=2\cdot\frac{5}{36}=\frac{10}{36}', r'=\frac{5}{18}'))]
    return enkel(steg, r'\(\dfrac{5}{18}\)', 'Hur stor är sannolikheten att inte få en sexa? Sexan kan komma i båda '
                                             'kasten.', kgInstruktion=None)


def u_5_132(g):
    har(g, 'Hur stor är sannolikheten att få exakt två kronor?')
    lika(g['rättSvar'], '3/8')
    steg = [li('Alla utfall med tre kast', p(r'Varje kast har två utfall, så det finns \(2^3=8\) lika sannolika utfall.')),
            li('Exakt två kronor', p('KKL, KLK och LKK, alltså 3 utfall.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P=\frac38'))]
    return enkel(steg, r'\(\dfrac38\)')


def u_5_423(g):
    har(g, 'Hur stor är sannolikheten att få krona exakt två gånger?')
    # Samma fråga som 5.132. Fem kast och exakt en krona.
    steg = [li('Alla utfall med fem kast', p(r'Det finns \(2^5=32\) lika sannolika utfall.')),
            li('Exakt en krona', p('Kronan kan komma i kast 1, 2, 3, 4 eller 5, alltså 5 utfall.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P=\frac{5}{32}'))]
    return enkel(steg, r'\(\dfrac{5}{32}\)', 'I hur många av kasten kan den enda kronan komma?',
                 t='Du kastar ett mynt fem gånger. Hur stor är sannolikheten att få krona exakt en gång?',
                 rättSvar='5/32', kgInstruktion=None)


def u_5_405(g):
    har(g, 'Vad har hon missat?')
    steg = [li(r'\((1/2)^3\) är sannolikheten för en bestämd ordning', p('Till exempel KKL, alltså krona, krona, klave.')),
            li('Två kronor kan komma i tre ordningar', p('KKL, KLK och LKK.')),
            li(VAGAR, al(r'P(\text{exakt två kronor})=3\cdot\frac18', r'=\frac38'))]
    return enkel(steg, r'Hon har bara räknat en ordning. Det finns tre ordningar, så sannolikheten är \(\frac38\).')


def u_5_406(g):
    har(g, 'Vilket uttryck ger sannolikheten för exakt en träff?')
    steg = [li('Exakt en träff kan komma på två sätt', p('Träff–miss eller miss–träff.')),
            li(MULT, p('Varje ordning har sannolikheten'), mt(r'0{,}30\cdot0{,}70')),
            li(VAGAR, mt(r'P(\text{exakt en})=2\cdot0{,}30\cdot0{,}70'))]
    return enkel(steg, r'\(2\cdot0{,}30\cdot0{,}70\)')


def u_5_130(g):
    har(g, 'Hur stor är sannolikheten för exakt två träffar?')
    lika(g['rättSvar'], '0.443625')
    nara(3 * 0.65 ** 2 * 0.35, 0.443625)
    steg = [li('Missen kan komma i något av de tre kasten', p('TTM, TMT och MTT, där T är träff och M miss.')),
            li(MULT, mt(r'0{,}65\cdot0{,}65\cdot0{,}35=0{,}147875')),
            li(VAGAR, al(r'P(\text{exakt två})=3\cdot0{,}147875', r'=0{,}443625'))]
    return enkel(steg, r'\(0{,}443625\approx0{,}44\)')


def u_5_573(g):
    har(g, 'En basketspelare sätter 70 % av sina straffkast.')
    lika(g['rättSvar'], 0.441)  # låst av tools/ma1-oberoende-handelser-2026-10-25.test.js
    # Nästan samma uppgift som 5.130 (exakt två straffkast av tre). Nytt sammanhang, samma svar.
    steg = [li('Den felaktiga dagen kan vara vilken som helst av de tre', p('RRF, RFR och FRR, där R är rätt och F fel.')),
            li(MULT, mt(r'0{,}7\cdot0{,}7\cdot0{,}3=0{,}147')),
            li(VAGAR, al(r'P(\text{exakt två})=3\cdot0{,}147', r'=0{,}441'))]
    return enkel(steg, '0,441', 'Vilken av de tre dagarna kan vara fel? Varje ordning har samma sannolikhet.',
                 t='En väderapp spår rätt med sannolikheten 0,7 varje dag, oberoende av de andra dagarna. Hur stor är '
                   'sannolikheten att appen spår rätt exakt två av tre dagar?',
                 kgInstruktion=None)


def u_5_407(g):
    har(g, 'Ett rättvist mynt kastas fyra gånger.')
    lika(g['rättSvar'], '5/16')
    steg = [li('Alla utfall med fyra kast', p(r'Det finns \(2^4=16\) lika sannolika utfall.')),
            li('Minst tre kronor betyder tre eller fyra kronor', p('Tre kronor: klaven kan komma i 4 olika kast, alltså '
                                                                    '4 utfall. Fyra kronor: 1 utfall.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P=\frac{4+1}{16}=\frac{5}{16}'))]
    return enkel(steg, r'\(\dfrac{5}{16}\)')


# --- Minst en och ekvationer --------------------------------------------------------------------------------------

def u_5_39(g):
    har(g, 'Hur stor är sannolikheten för \\(B\\)?')
    lika(g['rättSvar'], 0.6)
    steg = [li(MINST, p(r'Ingen inträffar om varken \(A\) eller \(B\) inträffar. Med \(q=P(B)\):'),
               mt(r'1-(1-0{,}75)(1-q)=0{,}90')),
            li(r'Lös ut \(1-q\)', al(r'0{,}25(1-q)=0{,}10', r'1-q=0{,}4')),
            li(r'Bestäm \(q\)', mt(r'q=0{,}6'))]
    return enkel(steg, r'\(P(B)=0{,}6\)')


def u_5_138(g):
    har(g, 'Hur många sidor har tärningen?')
    lika(g['rättSvar'], 'n=5')
    steg = [li(MULT, p(r'Sannolikheten för rött är \(\frac1n\) i varje kast.'), mt(r'\left(\frac1n\right)^4=\frac{1}{625}')),
            li('Jämför nämnarna', mt(r'n^4=625')),
            li(r'Vilket tal upphöjt till 4 är 625?', mt(r'5^4=5\cdot5\cdot5\cdot5=625\ \Rightarrow\ n=5'))]
    return enkel(steg, r'\(n=5\)')


def graf_5_154():
    Pl = Plot(0, 1.05, 0, 0.6, W=360, H=250, ml=46).axlar(xt=(0.2, 0.4, 0.6, 0.8, 1), yt=(0.1, 0.2, 0.3, 0.4, 0.5),
                                                          xlabel='p')
    Pl.streck(0, 0.42, 1.05, 0.42, ROD, 1.8, '7 5')
    Pl.kurva(lambda x: 2 * x * (1 - x), 0, 1.02)
    Pl.punkt(0.3, 0.42, 'p = 0,3', -8, -12, anchor='end')
    Pl.punkt(0.7, 0.42, 'p = 0,7', 8, -12)
    Pl.text(0.5, 0.36, 'y = 0,42', ROD, 13)
    return Pl.svg('Grafen till y = 2p(1 − p), en nedåtvänd parabel, och den vågräta linjen y = 0,42. De skär varandra '
                  'där p = 0,3 och p = 0,7.')


def u_5_154(g):
    har(g, 'Vilka två värden kan \\(p\\) ha?')
    for q in (0.3, 0.7):
        nara(2 * q * (1 - q), 0.42)
    nara(3 * 0.3 ** 2 * 0.7 + 0.3 ** 3, 0.216)
    nara(3 * 0.7 ** 2 * 0.3 + 0.7 ** 3, 0.784)
    a = [li('Exakt en lyckad på två försök', p('Lyckas–misslyckas eller misslyckas–lyckas:'), mt(r'2p(1-p)=0{,}42')),
         li('Lös ekvationen grafiskt', p(r'Rita \(y=2p(1-p)\) och linjen \(y=0{,}42\). Graferna skär varandra där '
                                         r'\(p=0{,}3\) och \(p=0{,}7\).'), graf_5_154()),
         li('Alternativ: pq-formeln', al(r'p^2-p+0{,}21=0', r'p=0{,}5\pm\sqrt{0{,}25-0{,}21}', r'=0{,}5\pm0{,}2'))]
    b = [li('Minst två av tre: exakt två eller tre', mt(r'P=3p^2(1-p)+p^3')),
         li(r'\(p=0{,}3\)', mt(r'3\cdot0{,}09\cdot0{,}7+0{,}027=0{,}216')),
         li(r'\(p=0{,}7\)', mt(r'3\cdot0{,}49\cdot0{,}3+0{,}343=0{,}784'))]
    c = [li('Jämför med 0,5', p('0,216 är mindre än 0,5 och 0,784 är större.'))]
    return flerdel([('', a, r'\(p=0{,}3\) eller \(p=0{,}7\)', 'Exakt en lyckad kan komma i första eller andra försöket. '
                                                              'Ställ upp en ekvation och lös den grafiskt.', ''),
                    ('', b, r'0,216 för \(p=0{,}3\) och 0,784 för \(p=0{,}7\)', 'Minst två betyder exakt två eller alla '
                                                                                 'tre.', ''),
                    ('', c, r'\(p=0{,}7\)', 'Vilket av värdena i b är större än 0,5?', '')],
                   geogebra=True, miniräknare=True)


def graf_5_134():
    Pl = Plot(0.3, 1.1, 0.3, 0.52, W=360, H=250, ml=50).axlar(xt=(0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0),
                                                              yt=(0.35, 0.4, 0.45, 0.5), xlabel='t')
    Pl.streck(0.3, 0.48, 1.1, 0.48, ROD, 1.8, '7 5')
    Pl.kurva(lambda x: x * (1.4 - x), 0.3, 1.1)
    Pl.punkt(0.6, 0.48, 't = 0,6', -8, -12, anchor='end')
    Pl.punkt(0.8, 0.48, 't = 0,8', 8, -12)
    Pl.text(0.4, 0.463, 'y = 0,48', ROD, 13)
    return Pl.svg('Grafen till y = t(1,4 − t), en nedåtvänd parabel, och den vågräta linjen y = 0,48. De skär varandra '
                  'där t = 0,6 och t = 0,8.')


def u_5_134(g):
    har(g, 'Bestäm \\(p\\) och \\(q\\).')
    lika(g['rättSvar'], [0.8, 0.6])
    nara(1 - 0.2 * 0.4, 0.92)
    nara(0.8 * 0.4 + 0.2 * 0.6, 0.44)
    steg = [li(r'Minst en: \(P=p+q-pq\)', mt(r'p+q-pq=0{,}92')),
            li(r'Exakt en: \(P=p(1-q)+(1-p)q=p+q-2pq\)', mt(r'p+q-2pq=0{,}44')),
            li('Subtrahera ekvationerna', al(r'pq=0{,}92-0{,}44=0{,}48', r'p+q=0{,}92+0{,}48=1{,}4')),
            li(r'p och q är lösningar till \(t(1{,}4-t)=0{,}48\)',
               p(r'Om \(p=t\) är \(q=1{,}4-t\). Rita \(y=t(1{,}4-t)\) och linjen \(y=0{,}48\). Graferna skär varandra '
                 r'där \(t=0{,}6\) och \(t=0{,}8\).'), graf_5_134()),
            li('Alternativ: pq-formeln', al(r't^2-1{,}4t+0{,}48=0', r't=0{,}7\pm\sqrt{0{,}49-0{,}48}', r'=0{,}7\pm0{,}1')),
            li(r'Villkoret \(p\ge q\)', p(r'Alltså är \(p=0{,}8\) och \(q=0{,}6\). Kontroll: \(1-0{,}2\cdot0{,}4=0{,}92\) '
                                         r'och \(0{,}8\cdot0{,}4+0{,}2\cdot0{,}6=0{,}44\).'))]
    return enkel(steg, r'\(p=0{,}8\) och \(q=0{,}6\)', geogebra=True, miniräknare=True)


# --- Uppgifter vars facit bara behövde kortare rader och tydligare rubriker ----------------------------------------

def u_5_02(g):
    har(g, 'Hur stor är sannolikheten att bara den första sensorn fungerar?')
    lika(g['rättSvar'], ['0.72', '0.18'])
    a = [li(MULT, p('Sensorerna är oberoende, så sannolikheterna för att var och en fungerar multipliceras.'),
            al(r'P(\text{båda fungerar})', r'=0{,}90\cdot0{,}80=0{,}72'))]
    b = [li(KOMP, p('Sensor 2 ska inte fungera.'), al(r'P(\text{sensor 2 fungerar inte})', r'=1-0{,}80=0{,}20')),
         li(MULT, p('Sensor 1 fungerar och sensor 2 fungerar inte.'),
            al(r'P(\text{bara sensor 1})', r'=0{,}90\cdot0{,}20=0{,}18'))]
    return flerdel([('', a, r'\(0{,}72\), alltså \(72\,\%\)', 'Båda sensorerna ska fungera, och de påverkar inte varandra.', ''),
                    ('', b, r'\(0{,}18\), alltså \(18\,\%\)', 'Hur stor är sannolikheten att den andra sensorn inte fungerar?', '')])


def u_5_14(g):
    har(g, 'För varje frö i en påse är chansen att det gror 75 %.')
    lika(g['rättSvar'], ['30', '0.5625', '0.375'])
    a = [li(r'Förväntat antal: \(\text{sannolikhet}\cdot\text{antal frön}\)', mt(r'0{,}75\cdot40=30'))]
    b = [li(MULT, al(r'P(\text{båda gror})', r'=0{,}75\cdot0{,}75=0{,}5625'))]
    c = [li('Det första gror och det andra inte, eller tvärtom',
            al(r'P(\text{gror, gror inte})=0{,}75\cdot0{,}25', r'=0{,}1875',
               r'P(\text{gror inte, gror})=0{,}25\cdot0{,}75', r'=0{,}1875')),
         li(VAGAR, al(r'P(\text{bara ett gror})', r'=2\cdot0{,}1875=0{,}375'))]
    return flerdel([('', a, '30 frön', 'Hur många är 75 % av 40 frön?', ''),
                    ('', b, '0,5625', 'Båda fröna ska gro. Vilken sannolikhet har du för vart och ett?', ''),
                    ('', c, '0,375', 'Det kan vara antingen det första eller det andra fröet som gror.', '')])


def u_5_660(g):
    har(g, 'Bestäm \\(P(B)\\) och \\(P(A\\text{ eller }B)\\).')
    lika(g['rättSvar'], [0.3, 0.65])
    steg = [li(MULT, p(r'Sätt in de kända värdena och lös ut \(P(B)\).'),
               al(r'0{,}5\cdot P(B)=0{,}15', r'P(B)=\frac{0{,}15}{0{,}5}=0{,}3')),
            li(r'Additionssatsen: \(P(A\text{ eller }B)=P(A)+P(B)-P(A\text{ och }B)\)',
               p('Det som hör till både A och B räknas två gånger när du adderar, så det dras bort en gång.'),
               al(r'P(A\text{ eller }B)', r'=0{,}5+0{,}3-0{,}15', r'=0{,}65'))]
    return enkel(steg, r'\(P(B)=0{,}3\) och \(P(A\text{ eller }B)=0{,}65\)')


def u_5_661(g):
    har(g, 'kast')
    lika(g['rättSvar'], 4)
    steg = [li(MINST, p(r'Ingen sexa på ett kast har sannolikheten \(\frac56\), så ingen sexa på \(n\) kast har '
                        r'sannolikheten \(\left(\frac56\right)^n\).'),
               mt(r'P(\text{minst en sexa})=1-\left(\frac56\right)^n')),
            li('Pröva n tills sannolikheten blir större än 0,5',
               al(r'n=3:\ 1-\left(\frac56\right)^3\approx0{,}42', r'n=4:\ 1-\left(\frac56\right)^4\approx0{,}52'))]
    return enkel(steg, '4 kast')


ANDRINGAR = andringar(globals())


def med_format(fn):
    """Bråksvar får formatet sannolikhet, så att rätt avrundade decimaltal och procent också godtas."""
    def ny(g):
        d = fn(g)
        r = d.get('rättSvar', g.get('rättSvar'))
        if isinstance(r, str) and re.fullmatch(r'\d+/\d+', r):
            d['svarFormat'] = 'sannolikhet'
        return d
    return ny


ANDRINGAR = {k: med_format(f) for k, f in ANDRINGAR.items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
