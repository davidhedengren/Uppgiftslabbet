# -*- coding: utf-8 -*-
"""Kvalitetslyftet fas 4 (2026-12-16): pedagogisk återkoppling i Fy1, tredje omgången.

De 20 sista Fy1-korten med generisk kommentar på fel svar, och 8.814 som saknade kommentarer helt:

- `coulomb` och `laddning` (7 kort, samma fråga om attraktion eller bortstötning): ”Kontrollera laddningarnas tecken.”.
  Korten hade samma tre kommentarer ordagrant, så alla tre skrivs om för varje kort, med kortets egna laddningar.
- `potential` (4 kort): ”Följ potentialskillnaden och använd de givna värdena.”, och 8.814 utan kommentarer.
- `varme` (4 kort): ”Jämför med förklaringen i facit.” och ”Detta stämmer.”.
- ”Det är tvärtom.” (2.345, 4.469, 4.1052, 5.725, 9.548). Där byts bara den generiska kommentaren och ”Rätt.” på
  det rätta svaret; övriga kommentarer var redan skrivna för svaret och står kvar (ny text = nuvarande text).

Samma regler och kontroller som i första omgången (vars `main` används). Logg: agent/KVALITETSLYFT_FAS4_FY1_2026-12-16.md.

    python tools/bygg-fy1-aterkoppling-ovriga-2026-12-16.py          # kontrollera
    python tools/bygg-fy1-aterkoppling-ovriga-2026-12-16.py --skriv  # skriv uppgifter.js
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    'forsta_omgangen', Path(__file__).resolve().parent / 'bygg-fy1-aterkoppling-2026-12-16.py')
forsta = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(forsta)

TECKEN = 'Kontrollera laddningarnas tecken.'
LIKA = 'Lika tecken ger bortstötning; olika tecken ger attraktion.'
PAVERKAR = 'Laddade kulor påverkar varandra.'
POT = 'Följ potentialskillnaden och använd de givna värdena.'
JMF = 'Jämför med förklaringen i facit.'
STAMMER = 'Detta stämmer.'
TVARTOM = 'Det är tvärtom.'
RATT = 'Rätt.'


def behall(txt, text):
    """Kommentaren är redan skriven för svaret och står kvar."""
    return (txt, text, text)


KOMMENTARER = {
    # ---------------- coulomb och laddning ----------------
    '8.21a': [
        ('Kulorna stöter bort varandra.', LIKA,
         'Båda kulorna är positivt laddade. Laddningar med samma tecken stöter bort varandra, så kulorna trycks isär.'),
        ('Kulorna dras mot varandra.', TECKEN,
         'Kulor dras mot varandra bara när laddningarna har olika tecken. Här är både +4,0 nC och +6,0 nC positiva.'),
        ('Ingen kraft verkar mellan kulorna.', PAVERKAR,
         'Två laddade kulor påverkar alltid varandra med en elektrisk kraft, och 3,0 cm är ett litet avstånd. Kraften '
         'blir noll bara om en av kulorna är oladdad.'),
    ],
    '8.23a': [
        ('Kulorna dras mot varandra.', LIKA,
         'Den vänstra kulan är positiv och den högra negativ. Olika tecken ger attraktion, så kulorna dras mot '
         'varandra.'),
        ('Kulorna stöter bort varandra.', TECKEN,
         'Bortstötning gäller när laddningarna har samma tecken. Den högra kulan har minustecken, −5,0 nC, så '
         'laddningarna är olika och attraherar varandra.'),
        ('Ingen kraft verkar mellan kulorna.', PAVERKAR,
         'Att laddningarna är lika stora med olika tecken betyder inte att krafterna tar ut varandra. Varje kula '
         'påverkas av den andra kulans laddning, och de dras mot varandra.'),
    ],
    '8.24a': [
        ('Kulorna stöter bort varandra.', LIKA,
         '+7,0 nC och +5,0 nC är båda positiva. Lika tecken ger en bortstötande kraft, oavsett att laddningarna är '
         'olika stora.'),
        ('Kulorna dras mot varandra.', TECKEN,
         'Olika storlek på laddningarna avgör inte om kulorna dras ihop. Det är tecknet som avgör, och båda '
         'laddningarna är positiva.'),
        ('Ingen kraft verkar mellan kulorna.', PAVERKAR,
         'Avståndet 6,0 cm gör kraften svagare än om kulorna var närmare, men inte noll. Coulombkraften avtar med '
         'avståndet i kvadrat och försvinner aldrig helt.'),
    ],
    '8.57a': [
        ('Kulorna stöter bort varandra.', LIKA,
         'Kulorna har plusladdning båda två, och laddningar med samma tecken stöter bort varandra.'),
        ('Kulorna dras mot varandra.', TECKEN,
         'Attraktion kräver en positiv och en negativ laddning. Här saknas minustecken: både +4,0 nC och +6,0 nC '
         'är positiva.'),
        ('Ingen kraft verkar mellan kulorna.', PAVERKAR,
         'Kulorna rör inte varandra, men elektriska krafter verkar på avstånd genom det elektriska fältet. Därför '
         'påverkar de varandra trots 5,0 cm mellanrum.'),
    ],
    '8.74a': [
        ('Kulorna stöter bort varandra.', LIKA,
         'Både +5,0 nC och +8,0 nC är positiva. Med samma tecken på laddningarna blir kraften mellan kulorna '
         'bortstötande.'),
        ('Kulorna dras mot varandra.', TECKEN,
         'Det kan vara lätt att tro att den större laddningen drar till sig den mindre, men det är tecknen som avgör '
         'riktningen. Två positiva laddningar stöter bort varandra.'),
        ('Ingen kraft verkar mellan kulorna.', PAVERKAR,
         'Enligt Coulombs lag är kraften noll bara om någon av laddningarna är noll. Här är båda skilda från noll, '
         'så kulorna påverkar varandra.'),
    ],
    '8.159b': [
        ('Kulorna stöter bort varandra.', LIKA,
         'Partiklarna är båda positiva. Lika tecken ger bortstötning, så de trycks ifrån varandra.'),
        ('Kulorna dras mot varandra.', TECKEN,
         'Partiklarna skulle dras mot varandra om den ena var negativ. +6,0 nC och +5,0 nC har samma tecken.'),
        ('Ingen kraft verkar mellan kulorna.', PAVERKAR,
         'Även på 8,0 cm avstånd verkar en elektrisk kraft mellan partiklarna. Den är liten, men den är inte noll.'),
    ],
    '8.67c': [
        ('Kulorna stöter bort varandra.', LIKA,
         'Båda kulorna har +4,0 µC, alltså laddningar med samma tecken. De stöter därför bort varandra.'),
        ('Kulorna dras mot varandra.', TECKEN,
         'Kulorna har nyss rört vid varandra, men det betyder inte att de dras ihop. Nu är båda positivt laddade, och '
         'lika tecken ger bortstötning.'),
        ('Ingen kraft verkar mellan kulorna.', PAVERKAR,
         'Kontakten har inte gjort kulorna oladdade. Var och en har +4,0 µC, och två laddade kulor påverkar alltid '
         'varandra med en elektrisk kraft.'),
    ],
    # ---------------- potential ----------------
    '8.144b': [
        ('40 mA, från A till B.', '10 V / 250 Ω = 40 mA. A har högre potential än B.',
         r'Spänningen över resistorn är 7,5 − (−2,5) = 10 V, så \(I=U/R=10/250\) A = 40 mA. Strömmen går från A, '
         'som har högre potential, till B.'),
        ('40 mA, från B till A.', POT,
         'Strömstyrkan stämmer, men riktningen är fel. Strömmen genom en resistor går från högre till lägre '
         'potential, och A har högre potential (7,5 V) än B (−2,5 V).'),
        ('20 mA, från A till B.', POT,
         'Riktningen stämmer, men du har nog räknat 7,5 − 2,5 = 5,0 V. B har potentialen −2,5 V, så '
         'potentialskillnaden är 7,5 − (−2,5), och då blir strömmen större.'),
        ('20 mA, från B till A.', POT,
         'Här är två saker fel. Minustecknet i B:s potential, −2,5 V, gör potentialskillnaden större än 5,0 V. Och '
         'strömmen går från högre potential (A) till lägre (B), inte tvärtom.'),
    ],
    '8.150c': [
        ('20 mA, från A till B.', 'Potentialskillnaden är 5 V, inte potentialen i en enda punkt.',
         r'Spänningen över resistorn är 12 − 7,0 = 5,0 V, så \(I=5{,}0/250\) A = 20 mA. Strömmen går från A, som har '
         'högre potential, till B.'),
        ('20 mA, från B till A.', POT,
         'Strömstyrkan stämmer, men strömmen går från högre till lägre potential. A har 12 V och B 7,0 V, så '
         'strömmen går från A till B.'),
        ('48 mA, från A till B.', POT,
         '48 mA får man om man delar 12 V med 250 Ω. Men 12 V är A:s potential räknat från jordpunkten, inte '
         'spänningen över resistorn. Använd skillnaden mellan A och B.'),
        ('28 mA, från B till A.', POT,
         '28 mA får man med B:s potential, 7,0 V, i stället för spänningen över resistorn. Strömmen beror på '
         'potentialskillnaden mellan resistorns ändar, och den går från A till B.'),
    ],
    '8.151a': [
        ('Den stiger med 9,0 V.', 'Batteriets pluspol har 9,0 V högre potential än minuspolen.',
         'Batteriet lyfter laddningarna från minuspolen till pluspolen. Pluspolen ligger därför 9,0 V högre än '
         'minuspolen.'),
        ('Den sjunker med 9,0 V.', POT,
         'Så blir det om du går från plus till minus. Från minuspolen till pluspolen stiger potentialen med '
         'batteriets ems, 9,0 V.'),
        ('Den är oförändrad.', POT,
         'Potentialen är densamma längs en ledning utan resistans, men inte genom ett batteri. Batteriet ger en '
         'potentialskillnad på 9,0 V mellan polerna.'),
    ],
    '8.151b': [
        ('Den sjunker.', 'En resistor ger ett spänningsfall i strömmens riktning.',
         'Strömmen går från hög till låg potential genom resistorn. I strömmens riktning sjunker därför potentialen, '
         r'med \(U=RI\).'),
        ('Den stiger.', POT,
         'Potentialen stiger bara genom batteriet, från minus- till pluspolen. Genom en resistor går strömmen nedför '
         'i potential, så den sjunker i strömmens riktning.'),
        ('Den är oförändrad.', POT,
         'Potentialen är oförändrad längs en ledning utan resistans. Över en resistor med ström finns ett '
         r'spänningsfall \(U=RI\), och det är skilt från noll.'),
    ],
    '8.814': [
        ('B och D', None,
         r'B och D har samma potential, −2 V. Då är spänningen mellan dem noll, och lägesenergin ändras inte: '
         r'\(\Delta E=q\Delta V=0\).'),
        ('A och D', None,
         r'A har +2 V och D −2 V, så potentialskillnaden är 4 V. Lägesenergin ändras med \(q\Delta V\), och den är '
         'noll bara om potentialerna är lika.'),
        ('B och C', None,
         'B har −2 V och C 0 V. Skillnaden är bara 2 V, men lägesenergin ändras ändå. Det krävs två plattor med exakt '
         'samma potential.'),
        ('A och B', None,
         '+2 V och −2 V har samma belopp men olika tecken, så potentialskillnaden är 4 V, inte noll. Jämför '
         'potentialerna med tecken.'),
    ],
    # ---------------- värme ----------------
    '7.11': [
        ('Järn leder värme från handen snabbare än trä.', STAMMER,
         'Båda plattorna har frysens temperatur. Järn leder bort värmen från handen mycket snabbare än trä, och det '
         'är värmeflödet från handen som känns som kyla.'),
        ('Järnet har lägre temperatur än träet.', JMF,
         'Efter lång tid i samma frys har plattorna samma temperatur. Att järnet känns kallare beror på att det leder '
         'bort värmen från handen snabbare.'),
        ('Trä leder värme från handen snabbare än järn.', JMF,
         'Det är järnet som är den goda värmeledaren, trä isolerar. Den platta som leder bort värmen snabbast från '
         'handen känns kallast.'),
    ],
    '7.125': [
        ('Vatten', JMF,
         'Stor specifik värmekapacitet betyder att det krävs mycket energi för varje grad. Vattnet får därför den '
         r'minsta temperaturökningen, inte den största: \(\Delta T=E/(cm)\).'),
        ('Aluminium', STAMMER,
         r'Med samma energi och massa ger \(\Delta T=E/(cm)\) störst temperaturökning för det ämne som har minst '
         r'\(c\). Aluminium har mindre specifik värmekapacitet än vatten.'),
        ('Båda får lika stor temperaturökning', JMF,
         'Samma energi och massa ger samma temperaturökning bara om ämnena har samma specifika värmekapacitet. Här '
         r'är \(c\) olika, så temperaturökningarna blir olika.'),
    ],
    '7.126': [
        ('Termisk jämvikt', STAMMER,
         'När två föremål har samma temperatur går ingen värme mellan dem längre. Det tillståndet kallas termisk '
         'jämvikt.'),
        ('Kokpunkt', JMF,
         'Kokpunkten är den temperatur där en vätska kokar. Här kokar inget vatten; metallen och vattnet har bara '
         'fått samma temperatur.'),
        ('Smältpunkt', JMF,
         'Smältpunkten är den temperatur där ett fast ämne smälter. Metallen smälter inte i vattnet; den och vattnet '
         'har bara nått samma temperatur.'),
    ],
    '7.128': [
        ('Genom värmeledning', JMF,
         'Värmeledning kräver ett ämne där partiklarna stöter i varandra. Mellan solen och jorden är det nästan '
         'tomrum, så energin kan inte ledas dit.'),
        ('Genom strålning', STAMMER,
         'Strålning består av elektromagnetiska vågor som kan gå genom tomrum. Det är så solens energi når jorden.'),
        ('Genom strömmande luft', JMF,
         'Strömmande luft kräver luft, och i rymden finns ingen. Energin från solen måste ta sig fram på ett sätt som '
         'fungerar i tomrum.'),
    ],
    # ---------------- ”Det är tvärtom.” ----------------
    '2.345': [
        behall('Både medelfarten och medelhastigheten är 5,0 m/s.',
               'Medelhastigheten bygger på förflyttningen, som är noll.'),
        behall('Både medelfarten och medelhastigheten är 0.',
               'Leo har sprungit 400 m, så medelfarten är inte noll.'),
        ('Medelfarten är 0 och medelhastigheten är 5,0 m/s.', TVARTOM,
         'Du har bytt plats på storheterna. Medelfarten räknas med hela vägsträckan, 400 m, och blir 5,0 m/s. '
         'Medelhastigheten räknas med förflyttningen, som är noll efter ett helt varv.'),
        behall('Medelfarten är 5,0 m/s och medelhastigheten är 0.',
               'Förflyttningen är noll efter ett helt varv.'),
    ],
    '4.469': [
        behall('Massan är densamma, tyngden blir mindre.', 'Massan är mängden materia. Tyngden beror på g.'),
        behall('Båda blir mindre.', 'Massan ändras inte när man flyttar sig.'),
        ('Massan blir mindre, tyngden är densamma.', TVARTOM,
         'Du har bytt plats på massa och tyngd. Massan är mängden materia och ändras inte av resan. Tyngden '
         r'\(F_g=mg\) beror på \(g\), som är mindre på månen.'),
        behall('Båda är oförändrade.', 'Tyngden beror på tyngdaccelerationen, som är mindre på månen.'),
    ],
    '4.1052': [
        behall('Både massan och tyngden blir mindre', 'Massan ändras inte.'),
        ('Massan blir mindre men tyngden är densamma', TVARTOM,
         'Det är tyngden som ändras, inte massan. Astronauten består av lika mycket materia på månen, men månen drar '
         r'svagare i astronauten eftersom \(g\) är mindre där.'),
        ('Massan är densamma men tyngden blir mindre', RATT,
         r'Massan är mängden materia och är densamma överallt. Tyngden \(F_g=mg\) blir mindre på månen, eftersom '
         'tyngdaccelerationen är mindre där.'),
        behall('Båda är desamma som på jorden', 'Tyngden beror på tyngdaccelerationen, som är mindre på månen.'),
    ],
    '5.725': [
        behall('Både rörelsemängden och rörelseenergin bevaras', 'Det gäller bara vid elastiska stötar.'),
        ('Rörelsemängden bevaras men rörelseenergin minskar', RATT,
         'Utan yttre krafter bevaras rörelsemängden i alla stötar. När vagnarna fastnar blir en del av '
         'rörelseenergin värme och deformation, så rörelseenergin minskar.'),
        ('Rörelseenergin bevaras men rörelsemängden minskar', TVARTOM,
         'Det är rörelsemängden som alltid bevaras när inga yttre krafter verkar. Rörelseenergin bevaras inte här, '
         'eftersom vagnarna fastnar och en del energi blir värme och deformation.'),
        behall('Ingen av dem bevaras', 'Rörelsemängden bevaras.'),
    ],
    '9.548': [
        behall('Båda minskar lika mycket', 'Gamma och beta absorberas på helt olika sätt.'),
        ('Gammastrålningen stoppas helt, men betastrålningen ändras inte', TVARTOM,
         'Du har bytt plats på strålslagen. Betapartiklar stoppas av några millimeter aluminium, medan gammafotoner '
         'tar sig igenom 5 mm aluminium nästan utan att påverkas.'),
        ('Betastrålningen minskar kraftigt, men gammastrålningen nästan inte', RATT,
         '5 mm aluminium räcker för att stoppa de flesta betapartiklarna. Gammastrålningen är mycket mer '
         'genomträngande och påverkas knappt av så tunn metall.'),
        behall('Ingen av dem påverkas', 'Några millimeter aluminium stoppar betastrålning.'),
    ],
}

if __name__ == '__main__':
    forsta.main(KOMMENTARER)
