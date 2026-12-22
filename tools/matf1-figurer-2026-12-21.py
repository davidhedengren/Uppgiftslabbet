r"""Matf1: figurer till facit och ändrade uppgiftstexter (kvalitetslyftet fas 5, 2026-12-22).

FACIT: figurer som bara visas i lösningen. De hämtas av tools/matf1-rubriker-2026-12-21.py med raden [G <id>].
NYA:   figurer som byts ut i uppgiftstexten.
TEXT:  byten i uppgiftstexten. De görs även i delkortens kopior av texten.

  python -X utf8 tools/matf1-figurer-2026-12-21.py [--skriv]     (körs före rubrikskriptet)
"""
import importlib.util
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ma4figurer', os.path.join(HÄR, 'ma4-figurer-2026-12-21.py'))
ma4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma4)
ma3 = ma4.ma3

FACIT = {
}
NYA = {
}
# Delkort vars texter inte är kopior av uppgiftstexten: id: (inledning, {etikett: fråga})
DELAR = {
    '4.487': (r"<p>Mängden alger i en damm betecknas med \(A(t)\) kg, där \(t\) är tiden i dygn. Från början finns det 60 kg alger.</p>",
              {'a': r"Utan skörd gäller \(A'=0{,}05A\). Bestäm \(A(t)\).",
               'b': r"Utan skörd gäller \(A'=0{,}05A\). Hur många kilogram alger finns efter 5 dygn enligt modellen?",
               'c': r"När 5 kg alger skördas per dygn från början blir modellen \(A'=0{,}05A-5\). Hur många kilogram alger finns efter 5 dygn?"}),
}

TEXT = {
    # Förändringsmodeller: dubbletter, sammanhang och enheter
    '4.360': [("<p>En temperatur följer Newtons avsvalningslag \\(T'=-0{,}09(T-20)\\) och \\(T(0)=80\\).</p><p>Efter hur lång tid når temperaturen 45 grader?</p>",
               "<p>Temperaturen \\(T\\) °C hos en kopp te följer \\(T'=-0{,}09(T-20)\\), där \\(t\\) är tiden i minuter och \\(T(0)=80\\).</p><p>Efter hur lång tid är temperaturen 45 °C?</p>")],
    '4.92': [("<p>En mängd följer \\(y'=-0{,}2y\\). Hur stor andel återstår efter 5 tidsenheter?</p>",
               "<p>Mängden läkemedel i en patients blod följer \\(y'=-0{,}2y\\), där \\(t\\) är tiden i timmar.</p><p>Hur stor andel av läkemedlet finns kvar efter 5 timmar?</p>")],
    '4.93': [("<p>En radioaktiv mängd följer \\(N'=-0{,}035N\\). Bestäm halveringstiden.</p>",
               "<p>Mängden av ett radioaktivt ämne följer \\(N'=-0{,}035N\\), där \\(t\\) är tiden i år. Bestäm halveringstiden.</p>")],
    '4.96': [('<p>En temperaturmodell är \\(T(t)=20+60e^{-0{,}15t}\\). När är temperaturen 35 °C?</p>',
               '<p>En kastrull med soppa ställs ut på balkongen. Efter \\(t\\) minuter är soppans temperatur \\(T(t)=5+75e^{-0{,}15t}\\) °C.</p><p>Efter hur lång tid är temperaturen 20 °C?</p>')],
    '4.488': [('<p>I 1,00 g kol i levande materia finns i genomsnitt \\(6{,}50\\cdot10^{10}\\) kol-14-atomer. Efter organismens död antas antalet avta proportionellt mot det antal som finns kvar. Halveringstiden är 5700 år.</p><p>I ett ben mäts \\(1{,}80\\cdot10^{10}\\) kol-14-atomer per gram kol.</p><ol type="a"><li>Bestäm benets ålder enligt modellen.</li><li>Mätvärdet har felmarginalen \\(\\pm10\\%\\). Bestäm ett intervall för benets möjliga ålder och förklara varför man inte kan ta \\(\\pm10\\%\\) av åldern i a).</li></ol>',
               '<p>I 1,00 g kol i levande materia finns i genomsnitt \\(6{,}50\\cdot10^{10}\\) kol-14-atomer. När organismen har dött avtar antalet med en hastighet som är proportionell mot antalet atomer som finns kvar. Halveringstiden är 5\u202f700 år.</p><p>I ett träföremål mäts \\(3{,}90\\cdot10^{10}\\) kol-14-atomer per gram kol.</p><ol type="a"><li>Bestäm föremålets ålder enligt modellen.</li><li>Mätvärdet har felmarginalen \\(\\pm5\\,\\%\\). Bestäm ett intervall för föremålets möjliga ålder och förklara varför man inte kan ta \\(\\pm5\\,\\%\\) av åldern i a).</li></ol>')],
    '4.18': [('<p>En tank innehåller 200 liter saltlösning med 1000 g salt. Lösning med salthalten 2,0 g/liter rinner in med 6,0 l/min, och väl blandad lösning rinner ut med samma flöde.</p><ol type="a"><li>Ställ upp en differentialekvation för saltmängden \\(y(t)\\) i gram.</li><li>Bestäm saltmängden efter 15 minuter.</li></ol>',
               '<p>En damm innehåller 200 m³ vatten med 1\u202f000 g näringssalter. Vatten med halten 2,0 g/m³ rinner in med 6,0 m³ per dygn. Väl blandat vatten rinner ut med samma flöde.</p><ol type="a"><li>Ställ upp en differentialekvation för mängden näringssalter \\(y(t)\\) i gram.</li><li>Bestäm mängden näringssalter efter 15 dygn.</li></ol>')],
    '4.116': [('<p>Ett föremål svalnar enligt \\(T(t)=20+Ce^{-kt}\\). Vid \\(t=0\\) är temperaturen 80 °C och efter 10 min är den 50 °C. Bestäm \\(C\\) och \\(k\\).</p>',
               '<p>En gryta med soppa svalnar enligt \\(T(t)=22+Ce^{-kt}\\), där \\(T\\) är temperaturen i °C efter \\(t\\) minuter. När \\(t=0\\) är temperaturen 70 °C och efter 10 minuter är den 40 °C.</p><p>Bestäm \\(C\\) och \\(k\\).</p>')],
    '4.162': [('<p>En tank innehåller 200 L vätska. Saltlösning med koncentrationen 0,05 kg/L rinner in med 4 L/min och lika mycket väl blandad vätska rinner ut.</p><p>Låt \\(M(t)\\) vara mängden salt i kg. Skriv differentialekvationen för \\(M\\).</p>',
               '<p>Ett klassrum har volymen 200 m³. Utomhusluft med 0,80 g koldioxid per m³ strömmar in med 10 m³/min och lika mycket väl blandad luft strömmar ut.</p><p>Låt \\(M(t)\\) vara mängden koldioxid i rummet i gram. Skriv en differentialekvation för \\(M\\) när rummet är tomt på människor.</p>')],
    '4.164': [("<p>En medicinmängd modelleras av</p><p>\\[M'=12-0{,}15M.\\]</p><p>Bestäm den jämviktsmängden medicin.</p>",
               "<p>Mängden medicin \\(M\\) mg i kroppen modelleras av</p><p>\\[M'=12-0{,}15M.\\]</p><p>Bestäm jämviktsmängden.</p>")],
    '4.176': [('<p>En medicinmängd \\(M(t)\\) i mg modelleras av</p><p>\\[M\'=18-0{,}3M,\\qquad M(0)=0.\\]</p><ol type="a"><li>Bestäm \\(M(t)\\).</li><li>När når mängden 45 mg?</li></ol>',
               '<p>Mängden medicin \\(M(t)\\) mg i kroppen modelleras av</p><p>\\[M\'=18-0{,}3M,\\qquad M(0)=0,\\]</p><p>där \\(t\\) är tiden i timmar.</p><ol type="a"><li>Bestäm \\(M(t)\\).</li><li>När når mängden 45 mg?</li></ol>')],
    '4.308': [("<p>En population modelleras av \\(P'=kP\\) och fördubblas på 6 år.</p><p>Bestäm konstanten \\(k\\).</p>",
               "<p>Antalet lodjur i ett område följer \\(P'=kP\\) och tredubblas på 9 år.</p><p>Bestäm konstanten \\(k\\).</p>")],
    '4.310': [("<p>En kropp svalnar enligt \\(T'=-k(T-20)\\). Temperaturen är 80 °C vid start och 50 °C efter 10 min.</p><p>Bestäm \\(k\\) exakt.</p>",
               "<p>En kopp te svalnar enligt \\(T'=-k(T-18)\\). Temperaturen är 90 °C från början och 42 °C efter 15 minuter.</p><p>Bestäm \\(k\\) exakt.</p>")],
    '4.491': [('<p>Efter en arbetsplatsolycka tas ett blodprov 20 timmar senare. Koncentrationen av ett ämne är då 0,00372 mg/ml. Efter ytterligare 8,0 timmar är koncentrationen 0,00219 mg/ml.</p><p>Antag att koncentrationens förändringshastighet är proportionell mot den aktuella koncentrationen. Bestäm enligt modellen koncentrationen vid olyckstillfället och avgör om den översteg 0,017 mg/ml.</p>',
               '<p>En patient får en dos av ett läkemedel. Efter 3,0 timmar är koncentrationen i blodet 4,8 mg/l. Efter ytterligare 5,0 timmar är den 2,9 mg/l.</p><p>Antag att koncentrationen avtar med en hastighet som är proportionell mot koncentrationen. Vilken koncentration hade läkemedlet direkt efter dosen enligt modellen?</p>')],
    '4.502': [("<p>I modellen \\(T'=-0{,}08(T-18)\\), vilken temperatur är jämviktstemperaturen?</p>",
               "<p>Bestäm jämviktstemperaturen i modellen \\(T'=-0{,}08(T-18)\\).</p>")],
    '4.505': [('<p>Ett föremål följer \\(T=20+60e^{-0{,}10t}\\). Efter hur lång tid är temperaturen 50 °C?</p>',
               '<p>En limpa tas ut ur ugnen. Efter \\(t\\) minuter är dess temperatur \\(T=22+150e^{-0{,}05t}\\) °C.</p><p>Efter hur lång tid är temperaturen 40 °C?</p>')],
    '4.507': [('<p>En termometer har temperaturen 80 °C i ett rum med 20 °C. Efter lång tid, vilket värde närmar sig temperaturen enligt Newtons avsvalningslag?</p>',
               '<p>En termometer som visar 80 °C läggs i ett rum som är 20 °C. Vilket värde närmar sig temperaturen efter lång tid enligt Newtons avsvalningslag?</p>')],
    '4.510': [("<p>En fallmodell är \\(v'=9{,}82-0{,}50v\\). Bestäm terminalhastigheten.</p>",
               "<p>En fallmodell är \\(v'=9{,}82-0{,}50v\\), där hastigheten mäts i m/s. Bestäm gränshastigheten.</p>")],
    '4.511': [("<p>En fallmodell är \\(v'=9{,}82-0{,}20v\\). Bestäm terminalhastigheten.</p>",
               "<p>En fallskärmshoppare faller enligt modellen \\(v'=9{,}82-cv\\), där hastigheten mäts i m/s. Gränshastigheten är 40 m/s. Bestäm \\(c\\).</p>")],
    '4.512': [("<p>En sten med massan 0,060 kg faller nedåt. Luftmotståndet modelleras som \\(0{,}030v\\) N uppåt. Vilken koefficient framför \\(v\\) får differentialekvationen \\(v'=9{,}82-cv\\)?</p>",
               "<p>En boll med massan 0,40 kg faller nedåt. Luftmotståndet modelleras som \\(0{,}10v\\) N uppåt. Vilken koefficient \\(c\\) får differentialekvationen \\(v'=9{,}82-cv\\)?</p>")],
    '4.487': [('<p>Antalet mördarsniglar \\(M(t)\\) i en trädgård modelleras först av</p><p>\\[M\'=0{,}03M,\\qquad M(0)=175.\\]</p><ol type="a"><li>Bestäm \\(M(t)\\).</li><li>Bestäm antalet sniglar efter 5 dygn.</li></ol><p>Anta i stället att ägaren tar bort 24 sniglar per dygn från början. Modellen blir då</p><p>\\[M\'=0{,}03M-24,\\qquad M(0)=175.\\]</p><ol type="a" start="3"><li>Bestäm antalet sniglar efter 5 dygn enligt den nya modellen.</li></ol>',
               '<p>Mängden alger i en damm betecknas med \\(A(t)\\) kg, där \\(t\\) är tiden i dygn. Från början finns det 60 kg alger.</p><p>Utan skörd gäller</p><p>\\[A\'=0{,}05A.\\]</p><ol type="a"><li>Bestäm \\(A(t)\\).</li><li>Hur många kilogram alger finns efter 5 dygn?</li></ol><p>Anta i stället att 5 kg alger skördas per dygn från början. Modellen blir då</p><p>\\[A\'=0{,}05A-5.\\]</p><ol type="a" start="3"><li>Hur många kilogram alger finns efter 5 dygn enligt den nya modellen?</li></ol>')],
    '4.11': [('Beräkna ungefär hur gammalt provet är.', 'Hur gammalt är provet?')],
    '4.555': [('\\dfrac{\\mathrm{d}M}{\\mathrm{d}t}', '\\dfrac{dM}{dt}')],
    '4.562': [('\\dfrac{\\mathrm{d}y}{\\mathrm{d}t}', '\\dfrac{dy}{dt}')],
    '4.560': [('\\dfrac{\\mathrm{d}p}{\\mathrm{d}x}', '\\dfrac{dp}{dx}')],
    # Andra ordningen och Euler: dubbletter
    '4.05': [("<p>Differentialekvationen \\(y''+8y'-9y=0\\) har många lösningar. Bestäm en lösning som inte är identiskt noll.</p>",
               "<p>Vilken av funktionerna är en lösning till differentialekvationen \\(y''+8y'-9y=0\\)?</p>")],
    '4.12': [('<p>Lös differentialekvationerna.</p><ol type="a"><li>\\(y\'-8y=0\\) med \\(y(0)=10\\).</li><li>\\(y\'\'+4y\'+13y=0\\).</li></ol>',
               '<p>Lös differentialekvationerna.</p><ol type="a"><li>\\(y\'-8y=0\\) med \\(y(0)=10\\).</li><li>\\(y\'\'+6y\'+25y=0\\).</li></ol>')],
    '4.13': [("<p>Bestäm den allmänna lösningen till \\(y''+4y'+13y=0\\) och kontrollera genom insättning vilken differentialekvation lösningen uppfyller.</p>",
               "<p>Bestäm den allmänna lösningen till \\(y''+4y'+13y=0\\). Kontrollera sedan lösningen genom insättning.</p>")],
    '4.102': [("<p>Lös \\(y''+4y'+13y=0\\), \\(y(0)=2\\), \\(y'(0)=0\\).</p>",
               "<p>Lös \\(y''+6y'+13y=0\\), \\(y(0)=2\\), \\(y'(0)=0\\).</p>")],
    '4.128': [("<p>Lös</p><p>\\[y''+4y=0,\\qquad y(0)=0,\\quad y'(0)=6.\\]</p>",
               "<p>Lös begynnelsevärdesproblemet</p><p>\\[y''+25y=0,\\qquad y(0)=0,\\quad y'(0)=10.\\]</p>")],
    '4.169': [("<p>Lös</p><p>\\[y''+9y=0,\\qquad y(0)=4,\\quad y'(0)=-3.\\]</p>",
               "<p>Lös begynnelsevärdesproblemet</p><p>\\[y''+49y=0,\\qquad y(0)=4,\\quad y'(0)=-7.\\]</p>")],
    '4.81': [("<p>Bestäm lämplig ansats för en partikulärlösning till \\(y''+4y=\\sin2x\\). Motivera.</p>",
               "<p>Bestäm en lämplig ansats för en partikulärlösning till \\(y''+25y=\\sin5x\\). Motivera.</p>")],
    '4.30': [("<p>Bestäm den allmänna lösningen till</p><p>\\[y''-3y'+2y=e^x.\\]</p>",
               "<p>Bestäm den allmänna lösningen till</p><p>\\[y''-4y'+3y=4e^x.\\]</p>")],
    '4.34': [("<p>Lös</p><p>\\[y''+4y=6\\cos(2x),\\qquad y(0)=0,\\qquad y'(0)=0.\\]</p><p>Beskriv också vad som är speciellt med lösningens amplitud.</p>",
               "<p>Lös begynnelsevärdesproblemet</p><p>\\[y''+9y=6\\cos(3x),\\qquad y(0)=0,\\qquad y'(0)=0.\\]</p><p>Beskriv också vad som är speciellt med lösningens amplitud.</p>")],
    '4.32': [('<p>För differentialekvationen</p><p>\\[y\'\'-4y\'+4y=e^{2x}\\]</p><p>förklarar Signe att ansatsen \\(y_p=Ae^{2x}\\) inte fungerar.</p><ol type="a"><li>Förklara varför.</li><li>Ange en lämplig ansats för en partikulärlösning.</li></ol>',
               '<p>För differentialekvationen</p><p>\\[y\'\'+2y\'+y=e^{-x}\\]</p><p>förklarar Signe att ansatsen \\(y_p=Ae^{-x}\\) inte fungerar.</p><ol type="a"><li>Förklara varför.</li><li>Ange en lämplig ansats för en partikulärlösning.</li></ol>')],
    '4.171': [("<p>Lös</p><p>\\[y''+y=2,\\qquad y(0)=0,\\quad y'(0)=1.\\]</p>",
               "<p>Lös begynnelsevärdesproblemet</p><p>\\[y''+4y=8,\\qquad y(0)=0,\\quad y'(0)=2.\\]</p>")],
    '4.155': [("<p>Lös</p><p>\\[y''+4y=\\cos x.\\]</p>",
               "<p>Bestäm den allmänna lösningen till</p><p>\\[y''+16y=30\\sin x.\\]</p>")],
    '4.400': [("<p>En funktion uppfyller \\(y''=2\\), \\(y(0)=2\\) och \\(y'(0)=3\\).</p><p>Bestäm \\(y(3)\\) och förklara hur de två begynnelsevillkoren används.</p>",
               "<p>En funktion uppfyller \\(y''=2\\), \\(y(0)=2\\) och \\(y'(0)=3\\).</p><p>Bestäm \\(y(3)\\).</p>")],
    '4.39': [("<p>För differentialekvationen \\(y'=x-y\\) gäller \\(y(0)=1\\). Använd Eulers stegmetod med steglängden \\(h=0{,}25\\) för att uppskatta \\(y(0{,}50)\\).</p>",
               "<p>För differentialekvationen \\(y'=x-y\\) gäller \\(y(0)=3\\). Använd Eulers stegmetod med steglängden \\(h=0{,}5\\) för att uppskatta \\(y(1)\\).</p>")],
    '4.173': [("<p>För \\(y'=x+y\\) gäller \\(y(0)=1\\). Använd Eulers metod med \\(h=0{,}2\\) för att approximera \\(y(0{,}4)\\).</p>",
               "<p>För \\(y'=2x+y\\) gäller \\(y(0)=1\\). Använd Eulers metod med \\(h=0{,}2\\) för att approximera \\(y(0{,}4)\\).</p>")],
    '4.111': [("<p>Använd Eulers metod med \\(h=0{,}2\\) för \\(y'=y\\), \\(y(0)=1\\). Bestäm \\(y(0{,}6)\\) approximativt.</p>",
               "<p>En bakterieodling växer enligt \\(N'=0{,}5N\\), där \\(N\\) är antalet bakterier efter \\(t\\) timmar. När \\(t=0\\) finns det 200 bakterier.</p><p>Använd Eulers metod med steglängden 1 timme för att uppskatta antalet bakterier efter 3 timmar.</p>")],
    '4.118': [("<p>För \\(y'=-y\\), \\(y(0)=1\\), ger Euler med \\(h=0{,}5\\) värdet \\(y(1)\\approx0{,}25\\). Den analytiska lösningen ger \\(e^{-1}\\approx0{,}368\\). Beräkna det absoluta felet och kommentera.</p>",
               "<p>För \\(y'=-0{,}4y\\) gäller \\(y(0)=10\\). Eulers metod med \\(h=1\\) ger \\(y(2)\\approx3{,}60\\). Den exakta lösningen ger \\(y(2)\\approx4{,}49\\).</p><p>Beräkna det absoluta felet. Hur kan felet bli mindre?</p>")],
    '4.112': [("<p>För \\(y'=y\\), \\(y(0)=1\\), ger Euler med \\(h=1\\) approximationen \\(y(1)\\approx2\\). Med \\(h=0{,}5\\) fås \\(y(1)\\approx2{,}25\\). Det exakta värdet är \\(e\\approx2{,}718\\). Vad visar jämförelsen?</p>",
               "<p>Begynnelsevärdesproblemet \\(y'=y\\), \\(y(0)=1\\) löses med Eulers metod. Med \\(h=1\\) blir \\(y(1)\\approx2\\), och med \\(h=0{,}5\\) blir \\(y(1)\\approx2{,}25\\). Det exakta värdet är \\(e\\approx2{,}718\\).</p><p>Vad visar jämförelsen om steglängden?</p>")],
    '4.26': [('<p>För begynnelsevärdesproblemet \\(y\'=y\\), \\(y(0)=1\\), används Eulers metod på intervallet \\(0\\le x\\le 1\\).</p><ol type="a"><li>Bestäm approximationen av \\(y(1)\\) med \\(h=0{,}5\\).</li><li>Bestäm approximationen med \\(h=0{,}25\\).</li><li>Jämför med exakt värde och kommentera hur steglängden påverkar felet.</li></ol>',
               '<p>Begynnelsevärdesproblemet \\(y\'=0{,}8y\\), \\(y(0)=5\\) löses med Eulers metod på intervallet \\(0\\le x\\le1\\).</p><ol type="a"><li>Bestäm approximationen av \\(y(1)\\) med \\(h=0{,}5\\).</li><li>Bestäm approximationen av \\(y(1)\\) med \\(h=0{,}25\\).</li><li>Jämför med det exakta värdet och kommentera hur steglängden påverkar felet.</li></ol>')],
    # Generaliserade integraler och logistisk tillväxt: dubbletter
    '3.88': [('<p>Avgör om integralen konvergerar och bestäm i så fall värdet:</p><p>\\[\\int_0^1\\frac{1}{\\sqrt{x}}\\,dx.\\]</p>',
               '<p>Avgör om integralen konvergerar och bestäm i så fall värdet:</p><p>\\[\\int_0^{27}\\frac{1}{\\sqrt[3]{x}}\\,dx.\\]</p>')],
    '3.270': [('<p>Beräkna \\(\\int_1^\\infty \\frac{1}{x^2}\\,dx\\).</p>',
               '<p>Beräkna \\(\\displaystyle\\int_4^\\infty\\frac{8}{x^2}\\,dx\\).</p>')],
    '3.271': [('<p>Beräkna \\(\\int_1^\\infty \\frac{1}{x^3}\\,dx\\).</p>',
               '<p>Beräkna \\(\\displaystyle\\int_2^\\infty\\frac{1}{x^3}\\,dx\\).</p>')],
    '3.272': [('<p>Är \\(\\int_1^\\infty \\frac1x\\,dx\\) konvergent eller divergent? Svara konvergent eller divergent.</p>',
               '<p>Är \\(\\displaystyle\\int_2^\\infty\\frac5x\\,dx\\) konvergent eller divergent?</p>')],
    '3.273': [('<p>Är \\(\\int_1^\\infty \\frac1{\\sqrt{x}}\\,dx\\) konvergent eller divergent? Motivera ditt svar.</p>',
               '<p>Är \\(\\displaystyle\\int_1^\\infty\\frac{1}{\\sqrt[3]{x}}\\,dx\\) konvergent eller divergent? Motivera ditt svar.</p>')],
    '3.274': [('<p>Beräkna \\(\\int_0^1 \\frac1{\\sqrt{x}}\\,dx\\).</p>',
               '<p>Beräkna \\(\\displaystyle\\int_0^9\\frac{1}{\\sqrt x}\\,dx\\).</p>')],
    '4.359': [("<p>En logistisk modell skrivs \\(P'=0{,}16P(1-P/160)\\).</p><p>För vilka positiva värden på \\(P\\) är tillväxthastigheten störst?</p>",
               "<p>Antalet abborrar \\(P\\) i en sjö följer modellen \\(P'=0{,}4P\\left(1-\\frac{P}{2\\,600}\\right)\\).</p><p>Vid vilket antal abborrar är tillväxthastigheten störst?</p>")],
    '4.496': [("<p>En logistisk modell är \\(P'=0{,}12P(1-P/500)\\). Vilket är det maximala populationsvärdet?</p>",
               "<p>Antalet harar \\(P\\) på en ö följer modellen \\(P'=0{,}12P\\left(1-\\frac{P}{500}\\right)\\).</p><p>Hur många harar kan ön som mest försörja?</p>")],
    '4.499': [("<p>En logistisk population har \\(K=3600\\), \\(P=400\\) och tillväxthastigheten 20 individer/vecka. Bestäm proportionalitetskonstanten \\(k\\) i \\(P'=kP(1-P/K)\\).</p>",
               "<p>En fågelkoloni växer enligt modellen \\(P'=kP\\left(1-\\frac PK\\right)\\) med \\(K=2\\,400\\). När kolonin har 600 fåglar ökar den med 36 fåglar per vecka.</p><p>Bestäm \\(k\\).</p>")],
    # Förändringshastigheter: dubbletter
    '3.246': [('<p>Radien i en cirkel är 60 cm och ökar med 30 cm/s. Hur snabbt ökar arean just då?</p>',
               '<p>En pizzadeg kavlas ut och är hela tiden cirkelformad. Radien ökar med 0,50 cm/s.</p><p>Hur snabbt ökar degens area när radien är 12 cm?</p>')],
    '3.248': [('<p>Radien i en cirkel är 10 cm och ökar med 3 cm/s. Hur snabbt ökar arean just då?</p>',
               '<p>En cirkelformad isfläck på en damm smälter från kanten. Radien minskar med 3,0 m per dygn.</p><p>Hur snabbt minskar isens area när radien är 10 m?</p>')],
    '3.249': [('<p>Sidan i en kvadrat är 5 cm och minskar med 0,6 cm/s. Bestäm areans förändringshastighet.</p>',
               '<p>En kvadrat på en skärm zoomas ut. Sidan är 20 cm och minskar med 0,8 cm/s.</p><p>Bestäm areans förändringshastighet.</p>')],
    '3.252': [('<p>Sidan i en kub är 3 cm och ökar med 4 cm/s. Hur snabbt ökar volymen?</p>',
               '<p>En kubformad isbit smälter så att den hela tiden är en kub. Sidan är 3,0 cm och minskar med 0,20 cm/min.</p><p>Hur snabbt minskar volymen?</p>')],
    '3.256': [('<p>Radien i ett klot är 3 cm och ökar med 0,5 cm/s. Hur snabbt ökar volymen?</p>',
               '<p>En klotformad såpbubbla blåses upp. Radien är 3,0 cm och ökar med 0,5 cm/s.</p><p>Hur snabbt ökar bubblans volym?</p>')],
    '3.257': [('<p>En cylinder har konstant radie 2 cm. Höjden ökar med 3 cm/s. Hur snabbt ökar volymen?</p>',
               '<p>Juice hälls i ett cylinderformat glas med innerradien 2 cm. Ytan stiger med 3 cm/s.</p><p>Hur snabbt ökar juicens volym?</p>')],
    '3.258': [('<p>En cylinder har konstant radie 0,5 cm. Höjden ökar med 4 cm/s. Hur snabbt ökar volymen?</p>',
               '<p>En cylinderformad spruta har innerradien 0,5 cm. Kolven dras ut med hastigheten 4 cm/s.</p><p>Hur snabbt ökar vätskans volym i sprutan?</p>')],
    '3.261': [('<p>Radien i en cirkel ökar med 30 cm/s. Hur snabbt ökar arean när radien är 60 cm?</p>',
               '<p>Ljuset från en strålkastare bildar en cirkel på ett scengolv. Cirkelns radie ökar med 30 cm/s.</p><p>Hur snabbt ökar den belysta arean när radien är 60 cm?</p>')],
    '3.265': [('<p>Vattenvolymen i ett cylinderformat mätglas ökar med 3,0 cm³/s. Radien är konstant 0,50 cm. Hur snabbt stiger vattenytan?</p>',
               '<p>En cylinderformad regntunna har radien 30 cm. Under ett skyfall rinner det ner 9,0 liter vatten per minut i tunnan.</p><p>Hur snabbt stiger vattenytan?</p>')],
    '3.307': [('<p>En rektangel har arean 100 cm². Basen är 16 cm och minskar med 1,0 cm/s. Hur snabbt måste höjden öka för att arean ska vara konstant?</p>',
               '<p>En gas är innesluten i en cylinder med en rörlig kolv. Temperaturen är konstant, och då är produkten av trycket \\(p\\) och volymen \\(V\\) konstant.</p><p>Just nu är trycket 150 kPa och volymen 2,0 dm³. Volymen minskar med 0,10 dm³/s. Hur snabbt ökar trycket?</p>')],
    '3.289': [('\\dfrac{\\mathrm{d}r}{\\mathrm{d}t}', '\\dfrac{dr}{dt}')],
    '3.292': [('\\dfrac{\\mathrm{d}x}{\\mathrm{d}t}', '\\dfrac{dx}{dt}')],
    '3.294': [('\\dfrac{\\mathrm{d}r}{\\mathrm{d}t}', '\\dfrac{dr}{dt}')],
    '3.299': [('\\dfrac{\\mathrm{d}V}{\\mathrm{d}t}', '\\dfrac{dV}{dt}')],
    '3.303': [('\\dfrac{\\mathrm{d}h}{\\mathrm{d}t}', '\\dfrac{dh}{dt}')],
    '3.305': [('\\dfrac{\\mathrm{d}A}{\\mathrm{d}t}', '\\dfrac{dA}{dt}')],
    '3.309': [('\\dfrac{\\mathrm{d}y}{\\mathrm{d}t}', '\\dfrac{dy}{dt}')],
    '3.304': [('\\dfrac{\\mathrm{d}h}{\\mathrm{d}t}', '\\dfrac{dh}{dt}'), ('\\dfrac{\\mathrm{d}r}{\\mathrm{d}t}', '\\dfrac{dr}{dt}')],
    # Kongruens och bevis: dubbletter
    '2.535': [('<p>Idag är det tisdag. Vilken veckodag är det om 1000 dagar?</p>',
               '<p>En hiss ska kontrolleras var 1 000:e dag. Den senaste kontrollen gjordes på en tisdag.</p><p>På vilken veckodag infaller nästa kontroll?</p>')],
    '2.536': [('<p>Idag är det måndag. Vilken veckodag är det om 100 dagar?</p>',
               '<p>Studentdagen är en fredag. Vilken veckodag är det 100 dagar före studentdagen?</p>')],
    '2.538': [('<p>Idag är det onsdag. Vilken veckodag är det om 365 dagar?</p>',
               '<p>Ett år infaller julafton på en onsdag. Det går 365 dagar till nästa julafton. Vilken veckodag infaller den på?</p>')],
    '2.586': [('<p>Bestäm den sista siffran i talet \\(7^{2026}\\).</p>',
               '<p>Bestäm den sista siffran i talet \\(3^{2026}+7^{2026}\\).</p>')],
    '2.93': [('<p>Bestäm resten när \\(7^{2027}\\) divideras med 10.</p>',
               '<p>Bestäm resten när \\(8^{2027}\\) divideras med 10.</p>')],
    '2.95': [('<p>En måndag inträffar en händelse. Vilken veckodag är det \\(2^{20}\\) dagar senare?</p>',
               '<p>En måndag inträffar en händelse. Vilken veckodag är det \\(5^8\\) dagar senare?</p>')],
    '2.196': [('<p>Bestäm resten när \\(58+79\\) divideras med 9.</p>',
               '<p>På en idrottsdag ska 58 elever i årskurs 1 och 79 elever i årskurs 2 tillsammans delas in i lag med 9 elever i varje.</p><p>Hur många elever blir över?</p>')],
    '2.92': [('<p>Beräkna \\(46\\cdot29\\pmod7\\).</p>',
               '<p>46 lådor med 29 äpplen i varje packas om i påsar med 7 äpplen.</p><p>Hur många äpplen blir över?</p>')],
    '2.558': [('<p>Bestäm resten när 1 734 divideras med 17.</p>',
               '<p>Bestäm resten när 1 750 divideras med 17.</p>')],
    '2.150': [('<p>Visa med ett direkt bevis att produkten av tre på varandra följande heltal alltid är delbar med 6.</p>',
               '<p>Visa med ett direkt bevis att \\(n^3-n\\) är delbart med 24 för alla udda heltal \\(n\\).</p>')],
    # Delbarhet, gemensamma faktorer och talbaser: dubbletter och enhetligt skrivsätt
    '2.335': [('<p>Bestäm det minsta icke-negativa heltalet \\(k\\) så att \\(2+k\\) är delbart med 7.</p>',
               '<p>Bestäm det minsta icke-negativa heltalet \\(k\\) så att \\(52+k\\) är delbart med 9.</p>')],
    '2.336': [('<p>Visa att om ett heltal \\(n\\) är delbart med 7, så är \\(n^2+7n\\) också delbart med 7.</p>',
               '<p>Visa att om ett heltal \\(n\\) är delbart med 6, så är \\(n^2\\) delbart med 36.</p>')],
    '2.522': [('<p>Talet \\(4a72\\) är fyrsiffrigt, där \\(a\\) är en siffra. Bestäm \\(a\\) så att talet är delbart med 9.</p>',
               '<p>Talet \\(4a72\\) är fyrsiffrigt, där \\(a\\) är en siffra. Bestäm \\(a\\) så att talet är delbart med 11.</p>')],
    '2.517': [('<p>Hur många positiva delare har talet 72?</p>',
               '<p>Hur många positiva delare har talet \\(N=2^3\\cdot5^2\\)?</p>')],
    '2.549': [('<p>Hur många positiva delare har talet 100?</p>',
               '<p>Hur många av de positiva delarna till 100 är jämna tal?</p>')],
    '2.551': [('<p>Bestäm det minsta positiva heltalet \\(n\\) så att \\(12n\\) är en jämn kvadrat (kvadraten av ett heltal).</p>',
               '<p>Bestäm det minsta positiva heltalet \\(n\\) så att \\(540n\\) är en jämn kvadrat (kvadraten av ett heltal).</p>')],
    '2.584': [('<p>Hur många positiva delare har talet 360?</p>',
               '<p>Vilket är det minsta positiva heltal som har exakt 10 positiva delare?</p>')],
    '2.555': [('<p>Bestäm största gemensamma delaren till 84 och 126.</p>',
               '<p>Bestäm största gemensamma delaren till 45 och 56.</p>')],
    '2.163': [('<p>Ett rektangulärt golv är 378 cm långt och 630 cm brett. Golvet ska täckas helt av lika stora kvadratiska plattor utan att plattor behöver kapas.</p><p>Vilken är den största möjliga sidlängden på plattorna?</p>',
               '<p>Två brädor är 378 cm och 630 cm långa. De ska kapas i lika långa bitar utan att något blir över.</p><p>Hur långa kan bitarna som mest bli?</p>')],
    '2.664': [('<p>210 apelsiner, 252 äpplen och 294 päron ska fördelas i kartonger med exakt samma innehåll. Inget får bli över. Hur många kartonger kan det som mest bli?</p>',
               '<p>En trekantig park har sidorna 210 m, 252 m och 294 m. Längs sidorna ska det stå lyktstolpar med lika stora mellanrum, och det ska stå en stolpe i varje hörn.</p><p>Hur stort kan mellanrummet som mest vara?</p>')],
    '2.556': [('<p>Två bussar avgår från samma hållplats kl. 07.00. Den ena går var 15:e minut och den andra var 20:e minut. Efter hur många minuter avgår de samtidigt nästa gång?</p>',
               '<p>Två cyklister startar samtidigt och cyklar runt en sjö. Den ena behöver 15 minuter per varv och den andra 20 minuter.</p><p>Efter hur många minuter är de tillbaka vid starten samtidigt för första gången?</p>')],
    '2.62': [('<p>Avgör om 693 är delbart med 3, 9 och 11.</p>',
               '<p>Undersök talet 693.</p><ol type="a"><li>Är talet delbart med 3?</li><li>Är talet delbart med 9?</li><li>Är talet delbart med 11?</li></ol>')],
    '2.61': [('<p>Bestäm \\(\\mathrm{sgd}(84,126)\\).</p>',
               '<p>Bestäm \\(\\text{SGD}(84, 126)\\).</p>')],
    '2.80': [('<p>Bestäm \\(\\mathrm{sgd}(168,252)\\).</p>',
               '<p>Bestäm \\(\\text{SGD}(168, 252)\\).</p>')],
    '2.114': [('<p>Använd Euklides algoritm för att bestämma \\(\\mathrm{sgd}(391,299)\\).</p>',
               '<p>Använd Euklides algoritm för att bestämma \\(\\text{SGD}(391, 299)\\).</p>')],
    '2.158': [('<p>Bestäm \\(\\mathrm{sgd}(420,588)\\) med Euklides algoritm.</p>',
               '<p>Bestäm \\(\\text{SGD}(420, 588)\\) med Euklides algoritm.</p>')],
    '2.207': [('<p>Bestäm \\(\\mathrm{sgd}(945,630)\\).</p>',
               '<p>Bestäm \\(\\text{SGD}(945, 630)\\).</p>')],
    '2.210': [('<p>Bestäm \\(\\mathrm{{sgd}}(672,840)\\).</p>',
               '<p>Bestäm \\(\\text{SGD}(672, 840)\\).</p>')],
    '2.212': [('<p>Använd Euklides algoritm för att bestämma \\(\\mathrm{{sgd}}(714,546)\\).</p>',
               '<p>Använd Euklides algoritm för att bestämma \\(\\text{SGD}(714, 546)\\).</p>')],
    # Kombinatorik och sannolikhet
    '1.619': [('Hur stor är sannolikheten att du får exakt 5 rätt?', 'Hur stor är sannolikheten att du får minst 5 rätt?')],
    '1.686': [('En uppfödare har 10 kaniner, och exakt 3 av dem inte överlever det kommande året och de övriga 7 överlever. En familj köper 2 slumpvis valda kaniner.',
               'En uppfödare har 10 kaninungar, 7 honor och 3 hanar. En familj köper 2 slumpvis valda ungar.'),
              ('Hur stor är sannolikheten att båda familjens kaniner lever efter ett år?', 'Hur stor är sannolikheten att båda är honor?')],
    '1.696': [(' ska vara större än 0,50? Svara med ett helt antal.', ' ska vara större än 0,50?')],
    '1.708': [('samma dag ska vara minst 0,5? Svara med ett helt antal.', 'samma dag ska vara minst 0,5?'),
              ('den 1 maj ska vara minst 0,5? Svara med ett helt antal.', 'den 1 maj ska vara minst 0,5?')],
    '1.725': [(' ska vara större än 0,50? Svara med ett helt antal.', ' ska vara större än 0,50?')],
    '1.728': [('mest sannolikt? Svara med ett helt antal.', 'mest sannolikt?')],
    # Venndiagram: samma uppgift fanns på två till fyra kort
    '1.319': [('<p>I en grupp med 70 personer tillhör 34 mängden \\(A\\), 32 mängden \\(B\\) och 6 båda.</p><p>Hur många tillhör varken \\(A\\) eller \\(B\\)?</p>',
               '<p>Av 70 gäster på en fest åt 34 tårta och 32 glass. 6 gäster åt båda delarna.</p><p>Hur många gäster åt varken tårta eller glass?</p>')],
    '1.334': [('<p>I en grupp med 62 personer tillhör 28 mängden \\(A\\), 31 mängden \\(B\\) och 6 båda.</p><p>Hur många tillhör varken \\(A\\) eller \\(B\\)?</p>',
               '<p>I ett bostadsområde finns 62 hushåll. 28 av dem har katt, 31 har hund och 6 har båda djuren.</p><p>Hur många hushåll har varken katt eller hund?</p>')],
    '1.320': [('<p>För två mängder gäller \\(|A|=20\\) och \\(|A\\cap B|=8\\).</p><p>Hur många element ligger i \\(A\\) men inte i \\(B\\)?</p>',
               '<p>I en klass är \\(A\\) de elever som spelar ett instrument och \\(B\\) de elever som sjunger i kör. 20 elever spelar ett instrument, och 8 av dem sjunger också i kör.</p><p>Bestäm \\(|A\\setminus B|\\).</p>')],
    '1.330': [('<p>För två mängder gäller \\(|A|=33\\) och \\(|A\\cap B|=8\\).</p><p>Hur många element ligger i \\(A\\) men inte i \\(B\\)?</p>',
               '<p>För två mängder gäller \\(|A|=33\\) och \\(|A\\setminus B|=25\\).</p><p>Bestäm \\(|A\\cap B|\\).</p>')],
    '1.322': [('<p>Tre mängder \\(A,B,C\\) har \\(|A|=17\\), \\(|B|=24\\), \\(|C|=17\\). Dessutom gäller \\(|A\\cap B|=6\\), \\(|A\\cap C|=5\\), \\(|B\\cap C|=9\\) och \\(|A\\cap B\\cap C|=1\\).</p><p>Bestäm \\(|A\\cup B\\cup C|\\).</p>',
               '<p>I en friidrottsklubb tränar 17 personer höjdhopp, 24 löpning och 17 längdhopp. 6 tränar både höjdhopp och löpning, 5 både höjdhopp och längdhopp och 9 både löpning och längdhopp. 1 person tränar alla tre grenarna.</p><p>Hur många tränar minst en av grenarna?</p>')],
    '1.333': [('<p>Två ändliga mängder har \\(|A|=25\\), \\(|B|=26\\) och \\(|A\\cap B|=4\\).</p><p>Bestäm \\(|A\\cup B|\\).</p>',
               '<p>Två ändliga mängder har \\(|A|=25\\), \\(|B|=26\\) och \\(|A\\cup B|=47\\).</p><p>Bestäm \\(|A\\cap B|\\).</p>')],
    '1.335': [('<p>Av 60 deltagare valde 30 aktivitet A och 25 aktivitet B. 5 valde båda.</p><p>Hur många valde minst en av aktiviteterna?</p>',
               '<p>På ett läger med 60 deltagare paddlade 30 kanot och 25 klättrade. 5 deltagare gjorde båda delarna.</p><p>Hur många deltagare gjorde minst en av aktiviteterna?</p>')],
    '1.365': [('<p>Av 65 deltagare valde 30 aktivitet A och 31 aktivitet B. 5 valde båda.</p><p>Hur många valde minst en av aktiviteterna?</p>',
               '<p>Av 65 gäster på ett kafé köpte 30 kaffe och 31 en bulle. 5 gäster köpte båda delarna.</p><p>Hur många gäster köpte exakt en av sakerna?</p>')],
    '1.347': [('<p>62 deltagare får välja aktivitet A, aktivitet B, båda eller ingen. 36 väljer A, 31 väljer B och 8 väljer båda.</p><p>Hur många väljer minst en av aktiviteterna?</p>',
               '<p>På en friluftsdag får 62 elever välja mellan skidor och skridskor. De får också göra båda delarna eller avstå. 36 elever åker skidor, 31 åker skridskor och 8 gör båda delarna.</p><p>Hur många elever gör minst en av aktiviteterna?</p>')],
    '1.348': [('<p>I en grupp på 102 personer tillhör 48 mängden \\(A\\) och 40 mängden \\(B\\). 14 personer tillhör ingen av mängderna.</p><p>Bestäm \\(|A\\cap B|\\).</p>',
               '<p>Av 102 bilar på en parkering är 48 elbilar och 40 röda. 22 av bilarna är varken elbilar eller röda.</p><p>Hur många av bilarna är röda elbilar?</p>')],
    '1.360': [('<p>I en grupp på 90 personer tillhör 50 mängden \\(A\\) och 40 mängden \\(B\\). 17 personer tillhör ingen av mängderna.</p><p>Bestäm \\(|A\\cap B|\\).</p>',
               '<p>I en undersökning med 90 personer dricker 54 kaffe och 40 te på morgonen. 17 personer dricker varken kaffe eller te.</p><p>Hur många dricker både kaffe och te?</p>')],
    '1.350': [('<p>Tre grupper har storlekarna 59, 54 och 47. Parvisa snitt har storlekarna 18, 17 och 19, och 5 personer finns i alla tre.</p><p>Hur många finns i minst en grupp?</p>',
               '<p>En dag har en butik 140 kunder. 59 köper frukt, 54 bröd och 47 mjölk. 18 köper både frukt och bröd, 17 både frukt och mjölk och 19 både bröd och mjölk. 5 kunder köper alla tre varorna.</p><p>Hur många kunder köper ingen av varorna?</p>')],
    '1.368': [('<p>Tre grupper har storlekarna 57, 54 och 51. Parvisa snitt har storlekarna 21, 15 och 19, och 5 personer finns i alla tre.</p><p>Hur många finns i minst en grupp?</p>',
               '<p>På ett gym tränar 57 medlemmar styrka, 54 kondition och 51 yoga. 21 tränar både styrka och kondition, 15 både styrka och yoga och 19 både kondition och yoga. 5 medlemmar tränar alla tre.</p><p>Hur många medlemmar tränar exakt en av träningsformerna?</p>')],
    '1.351': [('<p>För tre mängder gäller \\(|A|=60\\), \\(|B|=56\\), \\(|C|=50\\), \\(|A\\cap B|=19\\), \\(|A\\cap C|=14\\), \\(|B\\cap C|=20\\) och \\(|A\\cup B\\cup C|=119\\).</p><p>Bestäm \\(|A\\cap B\\cap C|\\).</p>',
               '<p>På en filmfestival visas tre filmer. 60 personer ser film A, 56 film B och 50 film C. 19 ser både A och B, 14 både A och C och 20 både B och C. Totalt ser 121 personer minst en av filmerna.</p><p>Hur många ser alla tre filmerna?</p>')],
    '1.369': [('<p>För tre mängder gäller \\(|A|=58\\), \\(|B|=56\\), \\(|C|=44\\), \\(|A\\cap B|=22\\), \\(|A\\cap C|=16\\), \\(|B\\cap C|=20\\) och \\(|A\\cup B\\cup C|=106\\).</p><p>Bestäm \\(|A\\cap B\\cap C|\\).</p>',
               '<p>Ett företag har 120 anställda. 58 är utbildade i första hjälpen, 56 i brandskydd och 44 har truckkort. 22 har både första hjälpen och brandskydd, 16 både första hjälpen och truckkort och 20 både brandskydd och truckkort. 15 anställda har ingen av utbildningarna.</p><p>Hur många anställda har alla tre utbildningarna?</p>')],
    '1.205': [('<p>På en skola läser 52 elever franska, 44 elever tyska och 18 elever båda språken.</p><p>Hur många läser minst ett av språken?</p>',
               '<p>På en skola läser 78 elever franska, tyska eller båda språken. 44 av dem läser tyska.</p><p>Hur många läser franska men inte tyska?</p>')],
    '1.563': [('<p>Bestäm kardinaltalet \\(|A|\\) för \\(A=\\{2,4,6,8,10\\}\\).</p>',
               '<p>\\(A\\) är mängden av alla bokstäver som finns i ordet ANANAS.</p><p>Bestäm kardinaltalet \\(|A|\\).</p>')],
    '1.164': [('<p>a) Hur många elever tillhör minst en av grupperna (\\(A\\cup B\\))?</p><p>b) Hur många elever tillhör exakt en av grupperna?</p>',
               '<ol type="a"><li>Hur många elever tillhör minst en av grupperna (\\(A\\cup B\\))?</li><li>Hur många elever tillhör exakt en av grupperna?</li></ol>')],
    # Binomialsatsen och mängdlära: samma uppgift på två kort
    '1.547': [('Utveckla \\((2x-1)^3\\).', 'Utveckla \\((2x-5)^3\\).')],
    '1.566': [('Hur många delmängder har mängden \\(\\{a,b,c,d\\}\\)? Räkna även med den tomma mängden och hela mängden.',
               'Hur många delmängder till \\(\\{a,b,c,d\\}\\) har minst ett element?')],
    '1.567': [('Hur många delmängder har mängden \\(\\{a,b,c,d,e\\}\\)? Räkna även med den tomma mängden och hela mängden.',
               'En mängd har 64 delmängder, när den tomma mängden och hela mängden räknas med. Hur många element har mängden?')],
    '1.569': [('\\(A=\\{1,3,5\\}\\) och \\(B=\\{2,3,4\\}\\)', '\\(A=\\{2,4,6\\}\\) och \\(B=\\{1,2,3,4\\}\\)')],
    '1.571': [('\\(A=\\{2,4,6\\}\\)', '\\(A=\\{2,3,5\\}\\)')],
    '1.574': [('\\(A=\\{2,4,6\\}\\)', '\\(A=\\{2,4,7\\}\\)')],
    # Oklara gränser och svarsformer i frågan
    '1.111': [('alla jämna heltal mellan 2 och 20 med mängdbyggare', 'alla jämna heltal från 2 till och med 20 med mängdbyggare')],
    '1.15': [('Svara sant eller falskt.', 'Är påståendet sant eller falskt?'),
             ('<p>a) Är talet \\(2\\) ett element i \\(A\\)?</p><p>b) Är mängden \\(\\{2\\}\\) ett element i \\(A\\)?</p>',
              '<ol type="a"><li>Talet \\(2\\) är ett element i \\(A\\).</li><li>Mängden \\(\\{2\\}\\) är ett element i \\(A\\).</li></ol>'),
             ('Är talet \\(2\\) ett element i \\(A\\)?', 'Talet \\(2\\) är ett element i \\(A\\).'),
             ('Är mängden \\(\\{2\\}\\) ett element i \\(A\\)?', 'Mängden \\(\\{2\\}\\) är ett element i \\(A\\).')],
    '1.790': [(' Svara med bokstäverna.', '')],
    # Permutationer och kombinationer: samma uppgift på två kort
    '1.74': [('Tio personer ska', 'Nio personer ska')],
    '1.196': [('Fem elever och tre lärare', 'Fyra elever och tre lärare')],
    '1.590': [('Hur många olika bokstavskoder kan bildas av bokstäverna L, A, R och S om exakt tre bokstäver ska användas utan upprepning?',
               'Hur många olika bokstavskoder med tre bokstäver kan bildas av bokstäverna i ordet FYSIK? Varje bokstav får användas högst en gång.')],
    '1.467': [('11 olika personer sitter runt ett runt bord. Rotationer räknas som samma placering.',
               'Nio personer sätter sig runt ett runt bord. Två placeringar räknas som samma om den ena är en vridning av den andra.')],
    '1.740': [('med 6 bokstäver kan bildas av bokstäverna i PAPPAN', 'med 8 bokstäver kan bildas av bokstäverna i KOKOSNÖT'),
              ('kan bildas av bokstäverna i MATEMATIK', 'kan bildas av bokstäverna i PARALLELL')],
    '1.154': [('Hur många femkortshänder kan väljas', 'Hur många olika händer med tre kort kan väljas')],
    '1.642': [('En pokerhand består av 5 kort ur en vanlig kortlek med 52 kort.', 'I ett kortspel med 40 olika kort får varje spelare 4 kort.'),
              ('Hur många olika pokerhänder finns det?', 'Hur många olika uppsättningar kort kan en spelare få?')],
    '1.216': [('bland 7 personer från avdelning A och 6 personer från avdelning B', 'bland 8 personer från avdelning A och 5 personer från avdelning B')],
    '1.469': [('En grupp på 5 personer ska väljas bland 17 personer. Fyra personer har en särskild kompetens.', 'Du ska ta med dig 4 av 12 böcker på semestern. Fem av böckerna är deckare.'),
              ('Hur många grupper innehåller minst två av de fyra?', 'Hur många urval innehåller minst två deckare?')],
    '1.596': [('På Lotto väljer man 7 nummer av 35 möjliga och ordningen spelar ingen roll. Hur många olika rader finns?',
               'På Vikinglotto väljer man 6 nummer av 48 möjliga. Ordningen spelar ingen roll. Hur många olika rader finns det?')],
    '1.597': [('I ett möte finns 4 deltagare från Norge, 5 från Sverige och 3 från Danmark. Hur många delegationer med tre personer kan bildas om exakt en från varje land ska vara med?',
               'På en restaurang arbetar 6 kockar, 8 servitörer och 4 diskare. Till ett kvällspass behövs en av varje. På hur många sätt kan personalen till passet väljas?')],
    '1.598': [('I ett möte finns', 'På ett möte finns')],
    '1.599': [('I ett möte finns 4 deltagare från Norge, 5 från Sverige och 3 från Danmark. Hur många delegationer med tre personer kan bildas om exakt två ska vara från Sverige?',
               'I en hylla står 6 olika matematikböcker och 4 olika fysikböcker. Du ska låna två matematikböcker och en fysikbok. På hur många sätt kan du välja böckerna?')],
    '1.600': [('Ett hockeylag har 3 målvakter, 10 backar och 15 forwards.', 'Ett innebandylag har 2 målvakter, 8 backar och 9 forwards.')],
    '1.601': [('I en tennisklubb finns 10 kvinnor och 10 män.', 'I en badmintonklubb finns 8 kvinnor och 6 män.')],
    '1.629': [('En bartender har 10 olika smaksirap. Två av dem, mynta och chili, passar inte ihop.', 'En glassbar har 9 olika smaker. Två av dem, mynta och chili, passar inte ihop.'),
              ('På hur många sätt kan hon välja 4 sirap om inte både mynta och chili får komma med?', 'På hur många sätt kan man välja 4 olika smaker om inte både mynta och chili får vara med?')],
    # Kombinatorik: samma uppgift på två kort
    '1.575': [('Hur många femsiffriga tal kan bildas med siffrorna 2, 4, 6, 8 och 9', 'Hur många fyrsiffriga tal kan bildas med siffrorna 3, 5, 7 och 8')],
    '1.577': [('Hur många udda tresiffriga tal kan bildas av siffrorna 1, 2, 4 och 6', 'Hur många jämna tresiffriga tal kan bildas av siffrorna 1, 2, 4 och 5')],
    '1.581': [('Ett företag vill märka 2844 skåp med en bokstav från A–Z följd av två siffror 00–99. Räcker märkningarna för att alla skåp ska få en unik kod?',
               'Ett bibliotek vill märka 1 500 hyllor med en bokstav från A–Z följd av två siffror 0–9. Räcker märkningarna för att alla hyllor ska få en egen kod?')],
    '1.506': [('minst 3 kulor av samma färg? Det finns minst tre av varje färg.', 'minst 5 kulor av samma färg? Det finns minst fem av varje färg.')],
    '1.610': [('minst 3 kort i samma färg', 'minst 5 kort i samma färg')],
    '1.611': [('minst 3 kort av samma valör', '4 kort av samma valör')],
    '1.613': [('En enkät har 5 frågor med 3 svarsalternativ per fråga. Hur många elever behövs för att garantera att två elever har exakt samma svarsrad?',
               'På en pizzeria väljer varje kund en av 3 bottnar, en av 4 ostar och en av 6 toppingar. Hur många kunder behövs för att garantera att två kunder beställer exakt likadana pizzor?')],
    '1.151': [('Visa att två av de valda talen är på varandra följande.', 'Visa att två av de valda talen har skillnaden 10.')],
    # Svårlästa villkor
    '1.387': [('Ett 6-siffrigt identitetsnummer ska börja med en av 8 tillåtna första siffror. På varje återstående plats är 3 av de tio siffrorna förbjudna, oberoende av de andra platserna.',
               'Ett passernummer har sex siffror. Den första siffran får inte vara 0 eller 1. På de andra platserna får siffrorna 0, 1 och 8 inte användas.')],
    '1.389': [('Ett 5-siffrigt identitetsnummer ska börja med en av 8 tillåtna första siffror. På varje återstående plats är 2 av de tio siffrorna förbjudna, oberoende av de andra platserna.',
               'Ett bokningsnummer har fem siffror. Siffrorna 0 och 1 används inte, eftersom de liknar bokstäverna O och l.'),
              ('Hur många nummer är möjliga?', 'Hur många bokningsnummer är möjliga?')],
    # Inledning till talföljder: samma räkning på flera kort
    '2.421': [(r'\sum_{k=1}^{9}k^2', r'\sum_{k=4}^{9}k^2')],
    '2.430': [(r'\sum_{k=1}^{10}(2+3(k-1))', r'\sum_{k=1}^{6}3\cdot2^{k-1}')],
    '2.438': [('Vilket tal står på plats 17?', 'På vilken plats står talet 54?')],
    '2.699': [(' Avrunda till fyra decimaler.', ''), (' Avrunda till två värdesiffror.', '')],
    # Talföljder: samma talföljd på två kort
    '2.181': [('a_1=7', 'a_1=50'), ('d=4', 'd=-4')],
    '2.183': [('a_1=3', 'a_1=2'), ('kvoten \\(q=2\\)', 'kvoten \\(k=5\\)'), ('a_8', 'a_6')],
    '2.185': [('160,80,40,20', '162,54,18,6')],
    '2.03': [('<p>Svara med numren i stigande ordning, separerade med kommatecken.</p>', '')],
    # Fyra kort handlade om läktare, och två av dem hade samma tal
    '2.186': [('En läktare har 25 rader. Första raden har 18 platser och varje ny rad har 2 platser fler än föregående rad.',
               'Nora sparar 18 kr den första dagen. Varje ny dag sparar hon 2 kr mer än dagen före.'),
              ('Hur många sittplatser finns totalt?', 'Hur mycket har hon sparat totalt efter 25 dagar?')],
    '2.441': [('En läktare har 14 rader. Första raden har 12 platser och varje följande rad har 4 fler platser än föregående.',
               'Emil simtränar. Det första passet simmar han 12 längder, och varje nytt pass simmar han 4 längder mer än passet före.'),
              ('Hur många platser finns totalt?', 'Hur många längder simmar han totalt under 14 pass?')],
    '2.442': [('En storhet är 1500 första året och ökar med 7 % per år.', 'År 1 finns det 1 500 elbilar i en kommun. Antalet ökar med 7 % per år.'),
              ('Bestäm värdet år 11 enligt den geometriska modellen.', 'Hur många elbilar finns det år 11?')],
    # En månadslön ökade med 5 % varje månad, från 22 000 kr till 90 555 kr
    '2.617': [('Frans arbetade 30 månader på ett företag. Första månadslönen var 22 000 kr, och varje följande månad ökade lönen med 5,0 %.',
               'Frans öppnar en webbutik. Den första månaden säljer han för 22 000 kr. Därefter ökar försäljningen med 5,0 % varje månad.'),
              ('Hur stor var månadslönen den sista månaden?', 'Hur mycket säljer han för den trettionde månaden?'),
              ('Hur mycket tjänade Frans sammanlagt under de 30 månaderna?', 'Hur mycket säljer han för totalt under de 30 första månaderna?')],
    '2.640': [('Hur mycket vatten finns kvar efter den \\(n\\):te påfyllningen? Svara med ett uttryck i \\(n\\).',
               'Skriv ett uttryck för hur mycket vatten som finns kvar efter den \\(n\\):te påfyllningen.')],
}

# Byten som bara gäller inledningen till delkorten
INTRO = {
    '1.172': [(r'\(1{,}2,', r'\(1,2,')],  # talen 1, 2, … stod som decimaltalet 1,2
}


def main():
    k = ma3.Strangbyte('matf1')
    for uid, svg in NYA.items():
        q = k.kopia(uid)
        q['t'], n = re.subn(r'<svg.*?</svg>', lambda _: svg, q['t'], count=1, flags=re.S)
        assert n == 1, uid
        k.byt(q)
    for uid, byten in TEXT.items():
        q = k.kopia(uid)
        for a, b in byten:
            assert a in q['t'] or b in q['t'], (uid, a)
            assert not (b and a in b), (uid, a)
            q['t'] = q['t'].replace(a, b)
            for d in q.get('spelDelar') or []:
                for f in ('t', 'fraga'):
                    if d.get(f):
                        d[f] = d[f].replace(a, b)
            if q.get('spelIntro'):
                q['spelIntro'] = q['spelIntro'].replace(a, b)
        k.byt(q)
    for uid, byten in INTRO.items():
        q = k.kopia(uid)
        for a, b in byten:
            assert a in q['spelIntro'] or b in q['spelIntro'], uid
            q['spelIntro'] = q['spelIntro'].replace(a, b)
        k.byt(q)
    for uid, (intro, fragor) in DELAR.items():
        q = k.kopia(uid)
        q['spelIntro'] = intro
        assert [d['etikett'] for d in q['spelDelar']] == list(fragor), uid
        for d in q['spelDelar']:
            d['fraga'] = fragor[d['etikett']]
            d['t'] = intro + '<p>' + d['fraga'] + '</p>'
        k.byt(q)
    # Delkorten och deras inledning ska ha samma figur som uppgiften
    svg = re.compile(r'<svg.*?</svg>', re.S)
    for uid in NYA:
        q = k.kopia(uid)
        ny = svg.findall(q['t'])[0]
        for d in [q] + (q.get('spelDelar') or []):
            for f in ('t', 'spelIntro'):
                if d.get(f):
                    d[f] = svg.sub(lambda _: ny, d[f], count=1)
        k.byt(q)
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
