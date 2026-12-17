r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `beroende_handelser` (Dragning utan återläggning, 62 uppgifter).

Brister:
- Nästan alla facit var steglistor utan rubriker. Sju inleddes (och delkorten i 5.126) med samma två mallmeningar (”Ta hänsyn till att det
  första utfallet förändrar situationen …”), fem med ”Steg 1:”, och sexton hade samma allmänna rubrik (”Utan
  återläggning: räkna med det som finns kvar efter förra dragningen, och multiplicera längs grenen”). Nu har varje steg en
  rubrik för just uppgiften, och regeln står utskriven: multiplicera längs vägen, lägg ihop vägarna, komplementet eller att
  grenarna från samma punkt har summan 1.
- Kloner med nya sammanhang. 5.03 var samma uppgift som 5.252 a (4 och 6 kulor, olika färg) och 5.246 samma som 5.124
  (3 röda av 5, båda röda). 5.31 hade samma tal som 5.126 c (7 av 12, två i rad) och 5.436 samma beräkning som 5.446
  (2/10 · 1/9). Serien 5.433–5.444 var tolv kulpåsar med var sin gemensam ledtråd. Nu har alla egna sammanhang och
  ledtrådar. Kulpåsarna 5.36, 5.122, 5.128, 5.248, 5.250, 5.251 och 5.252 har också fått vardagliga sammanhang.
- 5.55 räknade med binomialkoefficienter, som inte ingår i Ma1. Nu används sannolikheter som i 5.127.
- 5.125 och 5.250 löses med två heltal i rad vars produkt är känd, så ingen andragradsekvation behövs.
- Svarsformat: ”Svara i bråkform.” i 25 uppgifter och ”Svara med ett bråk eller ett decimaltal.” i 8.09 togs bort. Alla
  sannolikhetssvar har formatet sannolikhet, som godtar bråk, decimaltal och procent när de är rätt avrundade. 5.613 och
  5.614 kräver inte längre en decimal.
- Låsta: träden i 5.16, 5.123 och 5.124 och svaren i 5.600–5.615 (`tools/ma1-omgang-b-trad-2026-10-24.test.js`), och
  meningen ”Enbart sannolikheten …” i 5.607 (`tools/fellogg-2026-11-04-0757.test.js`).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-beroende-handelser-2026-12-17.py [--skriv]
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'beroende_handelser'

MULT = r'Multiplicera längs vägen: \(P(A\text{ och sedan }B)=P(A)\cdot P(B\text{ efter }A)\)'
VAGAR = r'Två ordningar ger händelsen: \(P=P(\text{väg 1})+P(\text{väg 2})\)'
KOMP = r'Komplementhändelsen: \(P(\text{minst en})=1-P(\text{ingen})\)'
SUMMA1 = 'Grenarna från samma punkt har summan 1'


def D(a, b):
    return rf'\(\dfrac{{{a}}}{{{b}}}\)'


def kontroll(tal, svar):
    assert Fr(tal) == Fr(svar), (tal, svar)


# --- Begrepp och uttryck ------------------------------------------------------------------------------------------

def u_5_119(g):
    har(g, 'Varför är de två dragningarna beroende?')
    steg = [li('Jämför kortleken före och efter första draget',
               p('Före första draget finns 52 kort. Efter det finns 51 kort, och det kort som drogs saknas.')),
            li('Beroende: sannolikheten i andra draget beror på första draget',
               p('Om det första kortet var ett ess finns 3 ess kvar av 51, annars 4 ess av 51. Andra dragningens '
                 'sannolikhet beror alltså på vad som hände först.'))]
    return enkel(steg, 'Första draget ändrar vilka och hur många kort som finns kvar inför det andra.')


def u_5_447(g):
    har(g, 'Varför ändras sannolikheten vid den andra dragningen')
    steg = [li('Påsen är inte densamma vid andra dragningen',
               p('Den första kulan ligger inte kvar. Det finns en kula mindre, och av den färg som drogs finns en färre.')),
            li('Både täljare och nämnare kan ändras',
               p(r'Med 3 röda av 8 kulor är \(P(\text{röd})=\frac38\). Efter en röd kula är det \(\frac27\), efter en '
                 r'blå \(\frac37\).'))]
    return enkel(steg, 'Antalet kulor, och kanske antalet av en färg, har minskat.',
                 'Tänk på en påse med 3 röda och 5 blå kulor. Vad finns kvar efter att en röd kula har dragits?')


def u_5_448(g):
    har(g, 'I vilket fall är två dragningar ur samma påse oberoende?')
    steg = [li('Oberoende: den första dragningen påverkar inte den andra',
               p('Då måste påsen se likadan ut inför andra dragningen som inför den första.')),
            li('Det gäller bara med återläggning',
               p('Läggs kulan tillbaka är både antalet kulor och antalet av varje färg detsamma. Utan återläggning '
                 'ändras påsen, och dragningarna blir beroende.'))]
    return enkel(steg, 'När den första kulan läggs tillbaka före andra dragningen.',
                 'Vad måste gälla för påsen för att andra dragningen ska ha samma sannolikheter som den första?')


def u_5_54(g):
    har(g, 'Vilket uttryck ger sannolikheten att båda är röda?')
    steg = [li('Första kulan röd: 3 av 7', mt(r'P(\text{röd först})=\frac37')),
            li('Efter en röd kula finns 2 röda av 6 kvar', mt(r'P(\text{röd igen})=\frac26')),
            li(MULT, mt(r'\frac37\cdot\frac26'))]
    return enkel(steg, r'\(\frac37\cdot\frac26\)')


def u_5_149(g):
    har(g, 'Vilken förklaring är riktig?')
    steg = [li('Vad finns kvar efter en vit kula?',
               p('Om den första kulan är vit finns 3 vita kvar av 9 kulor. Både täljaren och nämnaren minskar med 1.')),
            li(MULT, mt(r'\frac4{10}\cdot\frac39=\frac{12}{90}=\frac2{15}'),
               p(r'Ebbas \(\frac4{10}\cdot\frac4{10}\) gäller bara om kulan läggs tillbaka.'))]
    return enkel(steg, r'Den andra faktorn ska vara \(\frac39\), eftersom en vit kula och en kula totalt har försvunnit.')


def u_5_120(g):
    har(g, 'Visa generellt vilken av sannolikheterna som är störst.')
    steg = [li(r'a) Med återläggning är andelen vita \(\frac kn\) vid båda dragen',
               mt(r'P(\text{två vita})=\frac kn\cdot\frac kn=\left(\frac kn\right)^2')),
            li(r'b) Utan återläggning finns \(k-1\) vita av \(n-1\) kvar',
               mt(r'P(\text{två vita})=\frac kn\cdot\frac{k-1}{n-1}')),
            li(r'c) Första faktorn är lika, så jämför \(\frac kn\) med \(\frac{k-1}{n-1}\)',
               p('Multiplicera båda med \\((n-1)n\\), som är positivt:'),
               al(r'k(n-1)=kn-k', r'n(k-1)=kn-n')),
            li(r'Villkoret \(k\lt n\) avgör',
               p(r'Eftersom \(k\lt n\) är \(kn-k\gt kn-n\). Alltså är \(\frac kn\gt\frac{k-1}{n-1}\), och sannolikheten '
                 'är större med återläggning.'))]
    return enkel(steg, r'a) \(\left(\frac kn\right)^2\), b) \(\frac kn\cdot\frac{k-1}{n-1}\), c) sannolikheten är '
                       'större med återläggning.')


# --- Båda av samma sort -------------------------------------------------------------------------------------------

def u_5_16(g):
    har(g, 'innehåller 4 röda och 3 blå kulor')
    lika(g['rättSvar'], '2/7')
    steg = [li('Första kulan röd: 4 av 7', mt(r'P(\text{röd})=\frac47')),
            li('Efter en röd kula finns 6 kulor kvar, och alla 3 blå finns kvar', mt(r'P(\text{blå efter röd})=\frac36')),
            li(MULT, mt(r'\frac47\cdot\frac36=\frac{12}{42}=\frac27'))]
    return enkel(steg, D(2, 7))


def u_5_31(g):
    har(g, 'Bestäm sannolikheten att båda är flickor.')
    steg = [li('Första eleven åker buss: 9 av 14', mt(r'P(\text{buss})=\frac9{14}')),
            li('Efter en bussåkare finns 8 bussåkare kvar av 13 elever', mt(r'P(\text{buss igen})=\frac8{13}')),
            li(MULT, mt(r'\frac9{14}\cdot\frac8{13}=\frac{72}{182}=\frac{36}{91}'))]
    kontroll(Fr(9, 14) * Fr(8, 13), '36/91')
    return enkel(steg, D(36, 91), 'Om den första som lottas ut åker buss, hur många bussåkare finns kvar, och av hur många '
                                  'elever?',
                 t='Två av klassens 14 elever lottas ut att representera klassen i elevrådet. 9 av eleverna åker buss '
                   'till skolan. Hur stor är sannolikheten att båda som lottas ut åker buss?',
                 rättSvar='36/91')


def u_5_122(g):
    har(g, 'Bestäm sannolikheten att båda är svarta.')
    steg = [li('Första gästen får havsutsikt: 6 av 10 rum', mt(r'P(\text{havsutsikt})=\frac6{10}')),
            li('Ett rum med havsutsikt är upptaget, så 5 av 9 rum återstår', mt(r'P(\text{havsutsikt igen})=\frac59')),
            li(MULT, mt(r'\frac6{10}\cdot\frac59=\frac{30}{90}=\frac13'))]
    return enkel(steg, D(1, 3), 'Hur många lediga rum, och hur många med havsutsikt, finns kvar när den första gästen har '
                                'fått ett rum med havsutsikt?',
                 t='Ett hotell har 10 lediga rum, och 6 av dem har havsutsikt. Två gäster får var sitt rum genom '
                   'lottning. Hur stor är sannolikheten att båda får havsutsikt?')


def u_5_124(g):
    har(g, 'innehåller 3 röda och 2 blå kulor')
    lika(g['rättSvar'], '0.30')
    steg = [li('Första kulan röd: 3 av 5', mt(r'P(\text{röd})=\frac35')),
            li('Efter en röd kula finns 2 röda av 4 kvar', mt(r'P(\text{röd igen})=\frac24')),
            li(MULT, mt(r'\frac35\cdot\frac24=\frac6{20}=0{,}3'))]
    return enkel(steg, '0,3')


def u_5_172(g):
    har(g, 'Bestäm sannolikheten att ingen är defekt.')
    steg = [li('Ingen defekt betyder att båda kommer från de 8 fungerande', mt(r'P(\text{första fungerar})=\frac8{10}')),
            li('Efter en fungerande finns 7 fungerande av 9 kvar', mt(r'P(\text{andra fungerar})=\frac79')),
            li(MULT, mt(r'\frac8{10}\cdot\frac79=\frac{56}{90}=\frac{28}{45}'))]
    return enkel(steg, D(28, 45))


def u_5_246(g):
    har(g, 'Hur stor är sannolikheten att båda är röda?')
    steg = [li('Första barnet tar ett äpple: 4 av 8 frukter', mt(r'P(\text{äpple})=\frac48')),
            li('Ett äpple är taget, så 3 äpplen av 7 frukter är kvar', mt(r'P(\text{äpple igen})=\frac37')),
            li(MULT, mt(r'\frac48\cdot\frac37=\frac{12}{56}=\frac3{14}'))]
    kontroll(Fr(4, 8) * Fr(3, 7), '3/14')
    return enkel(steg, D(3, 14), 'Hur många äpplen och hur många frukter finns kvar när det första barnet har tagit ett '
                                 'äpple?',
                 t='I en fruktskål ligger 4 äpplen och 4 päron. Två barn tar var sin frukt utan att titta. Hur stor är '
                   'sannolikheten att båda tar ett äpple?',
                 rättSvar='3/14')


def u_5_436(g):
    har(g, 'I en påse finns 2 röda och 8 blå kulor.')
    steg = [li('Första pralinen har nötter: 3 av 12', mt(r'P(\text{nötter})=\frac3{12}')),
            li('Sedan finns 2 med nötter av 11 kvar', mt(r'P(\text{nötter igen})=\frac2{11}')),
            li(MULT, mt(r'\frac3{12}\cdot\frac2{11}=\frac6{132}=\frac1{22}'))]
    kontroll(Fr(3, 12) * Fr(2, 11), '1/22')
    return enkel(steg, D(1, 22), 'Hur många praliner med nötter finns kvar efter den första, och hur många praliner '
                                 'totalt?',
                 t='En ask med 12 praliner innehåller 3 med nötter. Du tar två praliner utan att titta. Hur stor är '
                   'sannolikheten att båda innehåller nötter?',
                 rättSvar='1/22', kgInstruktion=None)


def u_5_437(g):
    har(g, 'I en påse finns 6 röda och 6 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att '
           'båda är röda?')
    steg = [li('Första lagkaptenen är tjej: 6 av 12', mt(r'P(\text{tjej})=\frac6{12}')),
            li('Sedan finns 5 tjejer av 11 kvar', mt(r'P(\text{tjej igen})=\frac5{11}')),
            li(MULT, mt(r'\frac6{12}\cdot\frac5{11}=\frac{30}{132}=\frac5{22}'))]
    return enkel(steg, D(5, 22), 'Samma person kan inte bli lagkapten två gånger. Hur många tjejer finns kvar när den '
                                 'första lagkaptenen är en tjej?',
                 t='Ett lag har 6 tjejer och 6 killar. Två lagkaptener lottas ut, en i taget. Hur stor är '
                   'sannolikheten att båda är tjejer?', kgInstruktion=None)


def u_5_438(g):
    har(g, 'I en påse finns 3 röda och 7 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att '
           'båda är röda?')
    steg = [li('Första äpplet grönt: 3 av 10', mt(r'P(\text{grönt})=\frac3{10}')),
            li('Sedan finns 2 gröna av 9 kvar', mt(r'P(\text{grönt igen})=\frac29')),
            li(MULT, mt(r'\frac3{10}\cdot\frac29=\frac6{90}=\frac1{15}'))]
    return enkel(steg, D(1, 15), 'Vilken sannolikhet har det första äpplet att vara grönt, och vilken har det andra om det '
                                 'första var grönt?',
                 t='I en påse ligger 10 äpplen: 3 gröna och 7 röda. Du tar två äpplen utan att titta. Hur stor är '
                   'sannolikheten att båda är gröna?', kgInstruktion=None)


def u_5_445(g):
    har(g, 'Hur stor är sannolikheten att båda är ess?')
    steg = [li('Första kortet ess: 4 av 52', mt(r'P(\text{ess})=\frac4{52}')),
            li('Ett ess är draget, så 3 ess av 51 kort är kvar', mt(r'P(\text{ess igen})=\frac3{51}')),
            li(MULT, mt(r'\frac4{52}\cdot\frac3{51}=\frac{12}{2\,652}=\frac1{221}'))]
    return enkel(steg, D(1, 221), kgInstruktion=None)


def u_5_446(g):
    har(g, 'Hur stor är sannolikheten att både Ida och Omar får en biljett?')
    steg = [li('Första biljetten går till Ida eller Omar: 2 av 10', mt(r'P(\text{Ida eller Omar})=\frac2{10}')),
            li('Andra biljetten går till den av dem som är kvar: 1 av 9', mt(r'P(\text{den andra})=\frac19')),
            li(MULT, mt(r'\frac2{10}\cdot\frac19=\frac2{90}=\frac1{45}'))]
    return enkel(steg, D(1, 45), kgInstruktion=None)


def u_8_09(g):
    har(g, 'Två brickor tas utan återläggning.')
    lika(g['rättSvar'], 0.1)
    steg = [li('Första brickan röd: 2 av 5', mt(r'P(\text{röd})=\frac25')),
            li('Sedan finns 1 röd bricka av 4 kvar', mt(r'P(\text{röd igen})=\frac14')),
            li(MULT, mt(r'\frac25\cdot\frac14=\frac2{20}=\frac1{10}=0{,}1'))]
    return enkel(steg, r'\(\dfrac{1}{10}=0{,}1\)', svarFormat='sannolikhet', kgInstruktion=None)


def u_5_603(g):
    har(g, 'Hur stor är sannolikheten att båda kulorna är gula?')
    steg = [li('Första kulan gul: 5 av 9', mt(r'P(\text{gul})=\frac59')),
            li('Efter en gul kula finns 4 gula av 8 kvar', mt(r'P(\text{gul igen})=\frac48')),
            li(MULT, mt(r'\frac59\cdot\frac48=\frac{20}{72}=\frac5{18}'))]
    return enkel(steg, D(5, 18), kgInstruktion=None)


def u_5_610(g):
    har(g, 'Två grenar i trädet saknar sannolikhet.')
    steg = [li('Kille först: 4 av 12', mt(r'P(\text{kille})=\frac4{12}')),
            li('Efter en kille finns 3 killar av 11 kvar', mt(r'P(\text{kille igen})=\frac3{11}')),
            li(MULT, mt(r'\frac4{12}\cdot\frac3{11}=\frac{12}{132}=\frac1{11}'))]
    return enkel(steg, D(1, 11), kgInstruktion=None)


# --- En sort först och sedan en annan ----------------------------------------------------------------------------

def u_5_439(g):
    har(g, 'I en påse finns 4 röda och 6 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att '
           'den första är röd och den andra blå?')
    steg = [li('Första burken läsk: 4 av 10', mt(r'P(\text{läsk})=\frac4{10}')),
            li('Alla 6 vattenburkar finns kvar av 9 burkar', mt(r'P(\text{vatten efter läsk})=\frac69')),
            li(MULT, mt(r'\frac4{10}\cdot\frac69=\frac{24}{90}=\frac4{15}'))]
    return enkel(steg, D(4, 15), 'Hur många vattenburkar finns kvar när du har tagit en läsk, och hur många burkar totalt?',
                 t='I ett kylskåp står 4 burkar läsk och 6 burkar mineralvatten. Du tar två burkar utan att titta. Hur '
                   'stor är sannolikheten att den första är läsk och den andra mineralvatten?', kgInstruktion=None)


def u_5_440(g):
    har(g, 'I en påse finns 3 röda och 5 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att '
           'den första är röd och den andra blå?')
    steg = [li('Första receptet vegetariskt: 3 av 8', mt(r'P(\text{vegetariskt})=\frac38')),
            li('Alla 5 andra recept finns kvar av 7', mt(r'P(\text{inte vegetariskt})=\frac57')),
            li(MULT, mt(r'\frac38\cdot\frac57=\frac{15}{56}'))]
    return enkel(steg, D(15, 56), 'Ett vegetariskt recept är draget. Hur många recept som inte är vegetariska finns kvar?',
                 t='I en mapp ligger 8 recept, och 3 av dem är vegetariska. Du drar två recept på måfå för veckans '
                   'middagar. Hur stor är sannolikheten att det första är vegetariskt och det andra inte?',
                 kgInstruktion=None)


def u_5_441(g):
    har(g, 'I en påse finns 5 röda och 2 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att '
           'den första är röd och den andra blå?')
    steg = [li('Första löken ger gula blommor: 5 av 7', mt(r'P(\text{gul})=\frac57')),
            li('Båda lökarna för röda blommor finns kvar av 6', mt(r'P(\text{röd efter gul})=\frac26')),
            li(MULT, mt(r'\frac57\cdot\frac26=\frac{10}{42}=\frac5{21}'))]
    return enkel(steg, D(5, 21), 'Hur många lökar finns kvar efter den första, och hur många av dem ger röda blommor?',
                 t='I en påse ligger 7 tulpanlökar som ser likadana ut. 5 ger gula blommor och 2 ger röda. Du planterar '
                   'två lökar. Hur stor är sannolikheten att den första ger gula blommor och den andra röda?',
                 kgInstruktion=None)


def u_5_611(g):
    har(g, 'Ali tar två bitar utan att titta och äter upp dem.')
    steg = [li('Första biten en kola: 7 av 10', mt(r'P(\text{kola})=\frac7{10}')),
            li('Alla 3 lakritsbitar finns kvar av 9', mt(r'P(\text{lakrits efter kola})=\frac39')),
            li(MULT, mt(r'\frac7{10}\cdot\frac39=\frac{21}{90}=\frac7{30}'))]
    return enkel(steg, D(7, 30), kgInstruktion=None)


# --- Nästa dragning när den första är känd -----------------------------------------------------------------------

def u_5_248(g):
    har(g, 'En kula dras och visar sig vara röd.')
    steg = [li('Den första yoghurten är känd', p('En jordgubbsyoghurt är tagen. Kvar finns 7 yoghurtar, och 4 av dem '
                                                 'har jordgubbssmak.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P=\frac47'))]
    return enkel(steg, D(4, 7), 'Du vet redan vad den första blev. Räkna med det som finns kvar i kylskåpet.',
                 t='I kylskåpet står 8 yoghurtar, och 5 av dem har jordgubbssmak. Du tar en yoghurt utan att titta, och '
                   'det blir jordgubb. Hur stor är sannolikheten att nästa yoghurt du tar också har jordgubbssmak?')


def u_5_433(g):
    har(g, 'I en påse finns 4 röda och 6 blå kulor. En röd kula dras och läggs <strong>inte</strong> tillbaka.')
    steg = [li('En lakritsbit är redan uppäten', p('Kvar finns 9 bitar, och 3 av dem är lakrits.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P=\frac39=\frac13'))]
    return enkel(steg, D(1, 3), 'Hur många bitar finns kvar i påsen, och hur många av dem är lakrits?',
                 t='En godispåse innehåller 4 lakritsbitar och 6 kolor. Du har redan tagit en lakritsbit och ätit upp '
                   'den. Hur stor är sannolikheten att nästa bit du tar också är lakrits?', kgInstruktion=None)


def u_5_434(g):
    har(g, 'I en påse finns 3 röda och 5 blå kulor. En röd kula dras och läggs <strong>inte</strong> tillbaka.')
    steg = [li('En vinstlott är redan dragen', p('Kvar finns 7 lotter, och 2 av dem är vinstlotter.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P=\frac27'))]
    return enkel(steg, D(2, 7), 'Kims lott ligger inte kvar. Hur många lotter och hur många vinster är kvar?',
                 t='På ett lotteri finns 8 lotter kvar, och 3 av dem är vinstlotter. Kim drar en lott och vinner. Hur stor '
                   'är sannolikheten att nästa lott som dras också är en vinstlott?', kgInstruktion=None)


def u_5_435(g):
    har(g, 'I en påse finns 5 röda och 2 blå kulor. En röd kula dras och läggs <strong>inte</strong> tillbaka.')
    steg = [li('Ett laddat batteri är redan taget', p('Kvar finns 6 batterier, och 4 av dem är laddade.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P=\frac46=\frac23'))]
    return enkel(steg, D(2, 3), 'Hur många batterier finns kvar i lådan, och hur många av dem är laddade?',
                 t='I en låda ligger 7 batterier. 5 är laddade och 2 är urladdade. Du tar ett batteri, och det är '
                   'laddat. Hur stor är sannolikheten att nästa batteri du tar också är laddat?', kgInstruktion=None)


def u_5_600(g):
    har(g, 'Träddiagrammet visar dragningarna.')
    steg = [li('Frågetecknet står på grenen röd efter röd',
               p('Efter en röd kula finns 8 kulor kvar, och 5 av dem är röda.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P(\text{röd igen})=\frac58'))]
    return enkel(steg, D(5, 8), kgInstruktion=None)


def u_5_601(g):
    har(g, 'Två elever lottas ut, en i taget, ur en grupp.')
    steg = [li(SUMMA1, p(r'Grenen med \(\frac25\) och grenen med frågetecknet utgår från samma punkt.'),
               mt(r'1-\frac25=\frac35'))]
    return enkel(steg, D(3, 5), kgInstruktion=None)


def u_5_602(g):
    har(g, 'Vilken sannolikhet ska stå vid frågetecknet?')
    steg = [li('Frågetecknet står på grenen vit efter vit',
               p('Efter en vit kula finns 6 kulor kvar, och 1 av dem är vit.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P(\text{vit igen})=\frac16'))]
    return enkel(steg, D(1, 6), kgInstruktion=None)


def u_5_604(g):
    har(g, 'Elsa tar två strumpor utan att titta.')
    steg = [li('Frågetecknet står på grenen vit efter svart',
               p('Efter en svart strumpa finns 7 strumpor kvar, och alla 5 vita finns kvar.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P(\text{vit})=\frac57'))]
    return enkel(steg, D(5, 7), kgInstruktion=None)


def u_5_608(g):
    har(g, 'där 5 är hjärter, dras två kort utan återläggning.')
    steg = [li('Frågetecknet står på grenen hjärter efter hjärter',
               p('Efter ett hjärter finns 11 kort kvar, och 4 av dem är hjärter.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)',
               mt(r'P(\text{hjärter igen})=\frac4{11}'))]
    return enkel(steg, D(4, 11), kgInstruktion=None)


def u_5_609(g):
    har(g, 'En grupp har 6 tjejer och 4 killar.')
    steg = [li('Frågetecknet står på grenen kille efter tjej',
               p('Efter att en tjej har lottats ut finns 9 personer kvar, och alla 4 killar är bland dem.')),
            li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P(\text{kille})=\frac49'))]
    return enkel(steg, D(4, 9), kgInstruktion=None)


# --- Två ordningar ------------------------------------------------------------------------------------------------

def u_5_03(g):
    har(g, 'Hur stor är sannolikheten att kulorna har olika färg?')
    steg = [li('Olika sorter: kanel–vanilj eller vanilj–kanel',
               al(r'P(\text{K, V})=\frac5{12}\cdot\frac7{11}=\frac{35}{132}',
                  r'P(\text{V, K})=\frac7{12}\cdot\frac5{11}=\frac{35}{132}')),
            li(VAGAR, mt(r'\frac{35}{132}+\frac{35}{132}=\frac{70}{132}=\frac{35}{66}'))]
    kontroll(2 * Fr(5, 12) * Fr(7, 11), '35/66')
    return enkel(steg, D(35, 66), 'Du kan få kanel först och vanilj sedan, eller tvärtom. Räkna båda vägarna.',
                 t='I en skål ligger 5 kanelbullar och 7 vaniljbullar. Du tar två bullar utan att titta. Hur stor är '
                   'sannolikheten att du får en bulle av varje sort?', rättSvar='35/66')


def u_5_251(g):
    har(g, 'av de två kulorna är röd.')
    steg = [li('Exakt en vänsterfotad: först höger och sedan vänster, eller tvärtom',
               al(r'P(\text{H, V})=\frac58\cdot\frac37=\frac{15}{56}', r'P(\text{V, H})=\frac38\cdot\frac57=\frac{15}{56}')),
            li(VAGAR, mt(r'\frac{15}{56}+\frac{15}{56}=\frac{30}{56}=\frac{15}{28}'))]
    return enkel(steg, D(15, 28), 'Den vänsterfotade kan lottas ut först eller sist. Räkna båda ordningarna.',
                 t='I en fotbollstrupp med 8 spelare är 5 högerfotade och 3 vänsterfotade. Tränaren lottar vilka två '
                   'spelare som ska slå hörnorna. Hur stor är sannolikheten att <strong>exakt en</strong> av dem är vänsterfotad?')


def u_5_442(g):
    har(g, 'I en påse finns 2 röda och 8 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att '
           'det blir en kula av varje färg?')
    steg = [li('En vänsterhänt: först vänsterhänt eller först högerhänt',
               al(r'P(\text{V, H})=\frac2{10}\cdot\frac89=\frac{16}{90}', r'P(\text{H, V})=\frac8{10}\cdot\frac29=\frac{16}{90}')),
            li(VAGAR, mt(r'\frac{16}{90}+\frac{16}{90}=\frac{32}{90}=\frac{16}{45}'))]
    return enkel(steg, D(16, 45), 'Den vänsterhänta kan väljas först eller sist. Hur stor är sannolikheten för varje '
                                  'ordning?',
                 t='I en grupp på 10 personer är 2 vänsterhänta. Två personer väljs ut på måfå. Hur stor är '
                   'sannolikheten att exakt en av dem är vänsterhänt?', kgInstruktion=None)


def u_5_443(g):
    har(g, 'I en påse finns 6 röda och 6 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att '
           'det blir en kula av varje färg?')
    steg = [li('En av varje: mjölk–mörk eller mörk–mjölk',
               al(r'P(\text{mjölk, mörk})=\frac6{12}\cdot\frac6{11}', r'=\frac{36}{132}',
                  r'P(\text{mörk, mjölk})=\frac6{12}\cdot\frac6{11}', r'=\frac{36}{132}')),
            li(VAGAR, mt(r'\frac{36}{132}+\frac{36}{132}=\frac{72}{132}=\frac6{11}'))]
    return enkel(steg, D(6, 11), 'Vilka två ordningar ger en bit av varje sort? Efter första biten finns 11 bitar kvar.',
                 t='I en skål ligger 6 bitar mjölkchoklad och 6 bitar mörk choklad. Du tar två bitar utan att titta. Hur '
                   'stor är sannolikheten att du får en bit av varje sort?', kgInstruktion=None)


def u_5_444(g):
    har(g, 'I en påse finns 3 röda och 7 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att '
           'det blir en kula av varje färg?')
    steg = [li('En av varje: grönt–svart eller svart–grönt',
               al(r'P(\text{grönt, svart})=\frac3{10}\cdot\frac79', r'=\frac{21}{90}',
                  r'P(\text{svart, grönt})=\frac7{10}\cdot\frac39', r'=\frac{21}{90}')),
            li(VAGAR, mt(r'\frac{21}{90}+\frac{21}{90}=\frac{42}{90}=\frac7{15}'))]
    return enkel(steg, D(7, 15), 'Det gröna teet kan komma först eller sist. Räkna båda vägarna och addera.',
                 t='I en ask ligger 10 tepåsar: 3 med grönt te och 7 med svart te. Du tar två påsar utan att titta. Hur '
                   'stor är sannolikheten att du får en påse av varje sort?', kgInstruktion=None)


def u_5_605(g):
    har(g, 'Hur stor är sannolikheten att knapparna får olika färg?')
    steg = [li('Olika färg: vit–svart eller svart–vit',
               al(r'P(\text{vit, svart})=\frac79\cdot\frac28=\frac{14}{72}', r'P(\text{svart, vit})=\frac29\cdot\frac78=\frac{14}{72}')),
            li(VAGAR, mt(r'\frac{14}{72}+\frac{14}{72}=\frac{28}{72}=\frac7{18}'))]
    return enkel(steg, D(7, 18), kgInstruktion=None)


def u_5_249(g):
    har(g, 'kulan är röd?')
    steg = [li('Den första kulan kan vara röd eller blå',
               al(r'P(\text{röd, röd})=\frac4{10}\cdot\frac39=\frac{12}{90}',
                  r'P(\text{blå, röd})=\frac6{10}\cdot\frac49=\frac{24}{90}')),
            li(VAGAR, mt(r'\frac{12}{90}+\frac{24}{90}=\frac{36}{90}=\frac25')),
            li('Jämför med första dragningen', p(r'Det är samma andel röda som från början, \(\frac4{10}=\frac25\). Den '
                                                  'som drar andra kulan vet inte vad den första blev, så chansen är '
                                                  'densamma.'))]
    return enkel(steg, D(2, 5))


def u_5_253(g):
    har(g, 'Du får veta att exakt en av de två kulorna är röd.')
    steg = [li('Exakt en röd kan bara ske som röd–blå eller blå–röd',
               al(r'P(\text{röd, blå})=\frac27\cdot\frac56=\frac{10}{42}', r'P(\text{blå, röd})=\frac57\cdot\frac26=\frac{10}{42}')),
            li('Båda ordningarna är lika sannolika',
               p('Vi vet att en av de två ordningarna har hänt, och de har samma sannolikhet. Röd först är därför '
                 'hälften av fallen.'))]
    return enkel(steg, D(1, 2))


# --- Minst en -----------------------------------------------------------------------------------------------------

def u_5_17(g):
    har(g, 'Bestäm sannolikheten att minst ett av korten är ett vinstkort.')
    steg = [li('Motsatsen till minst ett vinstkort är två nitkort', mt(r'P(\text{två nit})=\frac7{10}\cdot\frac69=\frac{42}{90}=\frac7{15}')),
            li(KOMP, mt(r'1-\frac7{15}=\frac8{15}'))]
    return enkel(steg, D(8, 15))


def u_5_128(g):
    har(g, 'av de två kulorna är blå.')
    steg = [li('Motsatsen till minst en trasig är två hela lampor', mt(r'P(\text{två hela})=\frac58\cdot\frac47=\frac{20}{56}=\frac5{14}')),
            li(KOMP, mt(r'1-\frac5{14}=\frac9{14}'))]
    return enkel(steg, D(9, 14), 'Det finns bara ett sätt att inte få någon trasig lampa. Vilket?',
                 t='I en låda ligger 8 glödlampor, och 3 av dem är trasiga. Du tar två lampor utan att titta. Hur stor '
                   'är sannolikheten att <strong>minst en</strong> av dem är trasig?')


def u_5_614(g):
    har(g, 'Hur stor är sannolikheten att du vinner på minst en av dina tre lotter?')
    steg = [li('Motsatsen till minst en vinst är tre nitlotter',
               al(r'P(\text{tre nitar})=\frac{54}{60}\cdot\frac{53}{59}\cdot\frac{52}{58}', r'\approx0{,}7248')),
            li(KOMP, mt(r'1-0{,}7248\approx0{,}275=27{,}5\,\%'))]
    return enkel(steg, r'Cirka \(27{,}5\,\%\)', kgInstruktion='Svara i procent.')


def u_5_615(g):
    har(g, 'Hur stor är sannolikheten att minst en av dem är kille?')
    steg = [li('Motsatsen till minst en kille är tre tjejer',
               al(r'P(\text{tre tjejer})', r'=\frac59\cdot\frac48\cdot\frac37=\frac{60}{504}=\frac5{42}')),
            li(KOMP, mt(r'1-\frac5{42}=\frac{37}{42}'))]
    return enkel(steg, D(37, 42), kgInstruktion=None)


# --- Tre dragningar -----------------------------------------------------------------------------------------------

def u_5_36(g):
    har(g, 'Bestäm sannolikheten att exakt två av de tre kulorna är gröna.')
    steg = [li('Exakt två har gjort läxan: tre möjliga ordningar',
               p('Den som inte har gjort läxan kan tillfrågas först, i mitten eller sist: GGI, GIG och IGG.')),
            li(MULT, mt(r'P(\text{GGI})=\frac6{10}\cdot\frac59\cdot\frac48=\frac{120}{720}=\frac16'),
               p(r'De andra ordningarna har samma faktorer i annan ordning, så de ger också \(\frac16\).')),
            li('Lägg ihop de tre ordningarna', mt(r'3\cdot\frac16=\frac12'))]
    return enkel(steg, D(1, 2), 'Skriv upp ordningarna med två som har gjort läxan och en som inte har gjort den. Räkna en '
                                'av dem.',
                 t='I en klass med 10 elever har 6 gjort läxan. Läraren frågar tre olika elever, en i taget, på måfå. '
                   'Hur stor är sannolikheten att exakt två av dem har gjort läxan?')


def u_5_167(g):
    har(g, 'Tre kulor dras slumpmässigt, en i taget utan återläggning.')
    steg = [li('Exakt två röda: tre möjliga ordningar', p('Den blå kulan kan komma först, i mitten eller sist: RRB, RBR och '
                                                          'BRR.')),
            li(MULT, al(r'P(\text{RRB})=\frac46\cdot\frac35\cdot\frac24=\frac{24}{120}',
                        r'P(\text{RBR})=\frac46\cdot\frac25\cdot\frac34=\frac{24}{120}',
                        r'P(\text{BRR})=\frac26\cdot\frac45\cdot\frac34=\frac{24}{120}'),
               p('Täljarna innehåller samma faktorer 4, 3 och 2 i olika ordning, och nämnarna är alltid 6, 5 och 4.')),
            li('Lägg ihop de tre ordningarna', mt(r'3\cdot\frac{24}{120}=\frac{72}{120}=\frac35'))]
    return enkel(steg, r'\(\dfrac35=0{,}6\)')


# --- Med och utan återläggning ------------------------------------------------------------------------------------

def u_5_56(g):
    har(g, 'Hur stor är skillnaden mellan sannolikheterna?')
    lika(g['rättSvar'], ['5/9', '40/81', '5/81'])
    a = [li('Olika färg utan återläggning: röd–blå eller blå–röd',
            al(r'P(\text{R, B})=\frac59\cdot\frac48=\frac{20}{72}', r'P(\text{B, R})=\frac49\cdot\frac58=\frac{20}{72}')),
         li(VAGAR, mt(r'\frac{20}{72}+\frac{20}{72}=\frac{40}{72}=\frac59'))]
    b = [li('Med återläggning finns 9 kulor vid båda dragen',
            al(r'P(\text{R, B})=\frac59\cdot\frac49=\frac{20}{81}', r'P(\text{B, R})=\frac49\cdot\frac59=\frac{20}{81}')),
         li(VAGAR, mt(r'\frac{20}{81}+\frac{20}{81}=\frac{40}{81}'))]
    c = [li('Skriv bråken med samma nämnare och subtrahera', mt(r'\frac59-\frac{40}{81}=\frac{45}{81}-\frac{40}{81}=\frac5{81}'))]
    return flerdel([('', a, D(5, 9), 'Efter första kulan finns 8 kulor kvar. Olika färg kan komma i två ordningar.', ''),
                    ('', b, D(40, 81), 'Med återläggning ser påsen likadan ut vid andra draget.', ''),
                    ('', c, D(5, 81), r'Förläng \(\frac59\) så att nämnaren blir 81.', '')],
                   svarFormat=['sannolikhet'] * 3)


def u_5_247(g):
    har(g, 'I en påse finns 2 röda och 4 blå kulor. Två kulor dras.')
    lika(g['rättSvar'], ['1/15', '1/9'])
    a = [li('Efter en röd kula finns 1 röd av 5 kvar', mt(r'P(\text{röd, röd})=\frac26\cdot\frac15=\frac2{30}=\frac1{15}'))]
    b = [li('Med återläggning är chansen för röd \\(\\frac26\\) vid båda dragen',
            mt(r'P(\text{röd, röd})=\frac26\cdot\frac26=\frac4{36}=\frac19'))]
    return flerdel([('', a, D(1, 15), 'Hur många röda och hur många kulor finns kvar efter den första röda?', ''),
                    ('', b, D(1, 9), 'Den första kulan läggs tillbaka. Hur ser påsen ut vid andra draget?', '')],
                   svarFormat=['sannolikhet'] * 2)


def u_5_252(g):
    har(g, 'Bestäm sannolikheten för exakt en röd med återläggning.')
    lika(g['rättSvar'], ['8/15', '12/25'])
    a = [li('Exakt en svensk låt: svensk–annan eller annan–svensk',
            al(r'P(\text{S, A})=\frac4{10}\cdot\frac69=\frac{24}{90}', r'P(\text{A, S})=\frac6{10}\cdot\frac49=\frac{24}{90}')),
         li(VAGAR, mt(r'\frac{24}{90}+\frac{24}{90}=\frac{48}{90}=\frac8{15}'))]
    b = [li('Alla tio låtar kan väljas båda gångerna',
            al(r'P(\text{S, A})=\frac4{10}\cdot\frac6{10}=\frac{24}{100}', r'P(\text{A, S})=\frac6{10}\cdot\frac4{10}=\frac{24}{100}')),
         li(VAGAR, mt(r'\frac{24}{100}+\frac{24}{100}=\frac{48}{100}=\frac{12}{25}'))]
    intro = 'En spellista har 10 låtar, och 4 av dem är svenska. Appen spelar två låtar valda på måfå.'
    return flerdel([('Appen spelar aldrig samma låt två gånger. Hur stor är sannolikheten att exakt en av de två låtarna '
                     'är svensk?', a, D(8, 15), 'Den svenska låten kan komma först eller sist. Efter första låten finns '
                                                '9 kvar att välja bland.', ''),
                    ('Appen väljer varje gång bland alla tio låtar, så samma låt kan komma två gånger. Hur stor är '
                     'sannolikheten att exakt en av de två låtarna är svensk?', b, D(12, 25),
                     'Nu finns alla tio låtar kvar inför andra valet. Räkna båda ordningarna.', '')],
                   intro=intro, svarFormat=['sannolikhet'] * 2)


def u_5_613(g):
    har(g, 'Hur många procentenheter större är sannolikheten att båda är sura')
    steg = [li('Med återläggning finns 5 sura av 12 vid båda dragen',
               mt(r'\frac5{12}\cdot\frac5{12}=\frac{25}{144}\approx0{,}1736')),
            li('Utan återläggning finns 4 sura av 11 vid andra draget',
               mt(r'\frac5{12}\cdot\frac4{11}=\frac{20}{132}\approx0{,}1515')),
            li('Skillnaden i procentenheter', mt(r'17{,}36\,\%-15{,}15\,\%\approx2{,}2'))]
    return enkel(steg, 'Cirka 2,2 procentenheter', kgInstruktion=None)


# --- Okänt antal --------------------------------------------------------------------------------------------------

def u_5_125(g):
    har(g, 'Hur många röda kulor finns i påsen?')
    lika(g['rättSvar'], '6')
    steg = [li(r'Kalla antalet röda kulor \(r\) och multiplicera längs vägen röd–röd',
               al(r'P(\text{röd, röd})', r'=\frac r{10}\cdot\frac{r-1}9=\frac{r(r-1)}{90}')),
            li(r'Sätt uttrycket lika med \(\frac13\)', al(r'\frac{r(r-1)}{90}=\frac13', r'r(r-1)=30')),
            li(r'\(r\) och \(r-1\) är två heltal i rad med produkten 30', p(r'\(6\cdot5=30\), så \(r=6\).')),
            li('Kontroll', mt(r'\frac6{10}\cdot\frac59=\frac{30}{90}=\frac13'))]
    return enkel(steg, '6 röda kulor')


def u_5_250(g):
    har(g, 'Hur många röda kulor finns i påsen?')
    lika(g['rättSvar'], 3)
    steg = [li(r'Kalla antalet lakritsbitar \(r\) och multiplicera längs vägen',
               al(r'P(\text{två lakrits})', r'=\frac r7\cdot\frac{r-1}6=\frac{r(r-1)}{42}')),
            li(r'Sätt uttrycket lika med \(\frac17\)', al(r'\frac{r(r-1)}{42}=\frac17', r'r(r-1)=6')),
            li(r'\(r\) och \(r-1\) är två heltal i rad med produkten 6', p(r'\(3\cdot2=6\), så \(r=3\).')),
            li('Kontroll', mt(r'\frac37\cdot\frac26=\frac6{42}=\frac17'))]
    return enkel(steg, '3 lakritsbitar', r'Kalla antalet lakritsbitar \(r\). Hur många finns kvar efter den första?',
                 t=r'I en skål ligger 7 godisbitar, och några av dem är lakrits. Du tar två bitar utan att titta. '
                   r'Sannolikheten att båda är lakrits är \(\frac17\). Hur många lakritsbitar finns i skålen?')


def u_5_607(g):
    har(g, 'Hur många röda kulor fanns i påsen från början?')
    steg = [li(r'Kalla antalet kulor \(N\) och antalet röda \(r\)',
               p(r'Första dragningen: \(\frac rN=\frac59\).'),
               p(r'Efter en blå kula finns alla \(r\) röda kvar av \(N-1\) kulor: \(\frac r{N-1}=\frac58\).')),
            li(r'Båda uttrycken ger \(r\)', al(r'r=\frac{5N}9=\frac{5(N-1)}8', r'8N=9(N-1)', r'N=9')),
            li(r'Sätt in \(N=9\)', mt(r'r=\frac{5\cdot9}9=5'),
               p(r'Enbart sannolikheten \(\frac59\) i första dragningen hade inte räckt för att bestämma antalet kulor.'))]
    return enkel(steg, '5 röda kulor')


# --- Villkor ------------------------------------------------------------------------------------------------------

def u_5_55(g):
    har(g, 'Givet att minst en av de dragna kulorna är röd')
    lika(g['rättSvar'], '1/3')
    steg = [li('Båda röda', mt(r'P(\text{båda röda})=\frac35\cdot\frac24=\frac6{20}=\frac3{10}')),
            li(KOMP, al(r'P(\text{minst en röd})', r'=1-\frac25\cdot\frac14=1-\frac1{10}=\frac9{10}')),
            li('Hur stor del av fallen med minst en röd är båda röda?',
               mt(r'\frac{3/10}{9/10}=\frac39=\frac13'))]
    return enkel(steg, D(1, 3), r'Räkna \(P(\text{båda röda})\) och \(P(\text{minst en röd})\). Hur stor del av den '
                                r'andra är den första?')


def u_5_127(g):
    har(g, 'Du får veta att minst en av de två kulorna är röd.')
    lika(g['rättSvar'], '1/5')
    steg = [li('Båda röda', al(r'P(\text{båda röda})', r'=\frac4{10}\cdot\frac39=\frac{12}{90}=\frac2{15}')),
            li(KOMP, al(r'P(\text{minst en röd})', r'=1-\frac6{10}\cdot\frac59=1-\frac13=\frac23')),
            li('Hur stor del av fallen med minst en röd är båda röda?',
               mt(r'\frac{2/15}{2/3}=\frac2{15}\cdot\frac32=\frac15'))]
    return enkel(steg, D(1, 5))


# --- Träd och flerval ---------------------------------------------------------------------------------------------

def u_5_123(g):
    har(g, 'Fyll i de saknade sannolikheterna i träddiagrammet.')
    lika(g['rättSvar'], [['2/5', '2/6'], '2/5', '14/15'])
    a = [li(SUMMA1, p('Efter en röd kula finns 5 kulor kvar, och 2 av dem är blå.'), mt(r'1-\frac35=\frac25')),
         li('Blå i första dragningen: 2 av 6', mt(r'1-\frac46=\frac26'))]
    b = [li(MULT, mt(r'P(\text{röd, röd})=\frac46\cdot\frac35=\frac{12}{30}=\frac25'))]
    c = [li('Motsatsen till minst en röd är två blå', mt(r'P(\text{blå, blå})=\frac26\cdot\frac15=\frac2{30}=\frac1{15}')),
         li(KOMP, mt(r'1-\frac1{15}=\frac{14}{15}'))]
    return flerdel([('', a, r'\(\dfrac25\) och \(\dfrac26\)', 'Grenarna från samma punkt ska tillsammans bli 1.', ''),
                    ('', b, D(2, 5), 'Följ vägen röd–röd i trädet och multiplicera.', ''),
                    ('', c, D(14, 15), 'Det finns bara ett sätt att inte få någon röd kula. Räkna det och dra bort från 1.',
                     '')],
                   svarFormat=[None, 'sannolikhet', 'sannolikhet'])


def u_5_126(g):
    har(g, 'En klass har 12 elever, varav 5 spelar fotboll.')
    lika(g['rättSvar'], ['5/12', '5/33', '7/22'])
    a = [li(r'Klassisk sannolikhet: \(P=\dfrac{\text{gynnsamma}}{\text{möjliga}}\)', mt(r'P(\text{fotboll})=\frac5{12}'))]
    b = [li('Efter en fotbollsspelare finns 4 spelare av 11 elever kvar',
            mt(r'\frac5{12}\cdot\frac4{11}=\frac{20}{132}=\frac5{33}'))]
    c = [li('Ingen spelar fotboll: först en av 7, sedan en av 6 av 11',
            mt(r'\frac7{12}\cdot\frac6{11}=\frac{42}{132}=\frac7{22}'))]
    return flerdel([('', a, D(5, 12), 'Hur många av klassens elever spelar fotboll?', ''),
                    ('', b, D(5, 33), 'Om den första spelar fotboll, hur många fotbollsspelare och elever finns kvar?', ''),
                    ('', c, D(7, 22), 'Hur många elever spelar inte fotboll? Följ två sådana elever i rad.', '')],
                   svarFormat=['sannolikhet'] * 3)


def u_5_606(g):
    har(g, 'Vilken sannolikhet i trädet är fel?')
    steg = [li(SUMMA1, p(r'Efter röd ska grenarna röd och blå bli 1 tillsammans, men \(\frac58+\frac37\ne1\).')),
            li('Räkna grenen röd efter röd', p(r'Efter en röd kula finns 4 röda av 7 kvar. Grenen ska vara \(\frac47\), '
                                               r'inte \(\frac58\).'))]
    return enkel(steg, r'Grenen röd efter röd, \(\frac58\).')


def u_5_612(g):
    har(g, 'Vilken fråga besvarar beräkningen?')
    steg = [li(r'\(\frac37\) är röd i första dragningen', p('3 av 7 kulor är röda från början.')),
            li(r'\(\frac26\) är röd igen efter en röd', p('Efter en röd kula finns 2 röda av 6 kvar.')),
            li(MULT, p('Produkten följer vägen röd och sedan röd, alltså att båda kulorna är röda.'))]
    return enkel(steg, 'Hur stor är sannolikheten att båda kulorna är röda?')


ANDRINGAR = andringar(globals())


def med_format(fn):
    """Bråksvar får formatet sannolikhet, så att rätt avrundade decimaltal och procent också godtas."""
    def ny(g):
        d = fn(g)
        r = d.get('rättSvar', g.get('rättSvar'))
        if isinstance(r, str) and re.fullmatch(r'\d+/\d+', r):
            d['svarFormat'] = 'sannolikhet'
        if g.get('kgInstruktion') == 'Svara i bråkform.' and 'kgInstruktion' not in d:
            d['kgInstruktion'] = None
        return d
    return ny


ANDRINGAR = {k: med_format(f) for k, f in ANDRINGAR.items()}

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
