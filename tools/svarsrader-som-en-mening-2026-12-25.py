# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 322: svarsrader i Fy2 som svarar på frågan med en hel, naturlig mening.

"Jorden mäter cirka 6,9 h", "Cirka 8,4 kg motsvarade den frigjorda energin" och "Den rörelseenergin är"
var svårlästa. Talen är oförändrade.

    python -X utf8 tools/svarsrader-som-en-mening-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
from ersatt import ersatt  # noqa: E402

SVAR = '<strong>Svar:</strong> '
RADER = {
    '1.2': [(SVAR + r'\(7{,}0\,\text{m/s}^2\), in mot kurvans mitt.', SVAR + r'Accelerationen är \(7{,}0\,\text{m/s}^2\), in mot kurvans mitt.')],
    '2.66': [('Våghastigheten är 3,0 m/s.', 'Våghastigheten är 3,0 m/s. Linans punkter har bara rört sig upp och ned.')],
    '2.385': [('Den effektiva längden ska vara 4,25 cm.', 'Den effektiva längden är 4,25 cm.')],
    '2.414': [('Spännkraften ska vara 300 N.', 'Spännkraften är 300 N.')],
    '3.2': [(SVAR + r'Cirka \(7{,}7\cdot10^{12}\,\text{m/s}^2\), i fältets riktning.', SVAR + r'Accelerationen är cirka \(7{,}7\cdot10^{12}\,\text{m/s}^2\) i fältets riktning.')],
    '3.8': [(r'Strömmen måste vara \(1{,}2\) A (\(1{,}18\) A).', 'Strömmen måste vara 1,2 A.')],
    '3.367': [('Strömmen måste vara 30 A.', 'Strömmen är 30 A.')],
    '4.17': [('Den rörelseenergin är 8,0', 'Rörelseenergin är 8,0')],
    '4.395': [('Vätskan kan ha brytningsindex högst 1,40.', 'Vätskans brytningsindex kan vara högst 1,40.')],
    '4.412': [('Vätskan kan ha brytningsindex högst 1,35.', 'Vätskans brytningsindex kan vara högst 1,35.')],
    '6.1': [(r'\(\gamma\approx1{,}15\), utan enhet.', 'Gammafaktorn är cirka 1,15.')],
    '6.2': [(r'\(\gamma=1{,}25\), utan enhet.', 'Gammafaktorn är 1,25.')],
    '6.5': [('Jorden mäter cirka 6,9 h.', 'Astronauten sover cirka 6,9 h enligt jordens klockor.')],
    '6.6': [('Vilolivslängden är cirka 2,07 µs med', 'Medellivslängden i vilosystemet är cirka 2,07 µs med')],
    '6.7': [('Pionens fart är cirka 0,807c.', 'Pionernas fart är cirka 0,807c.')],
    '6.9': [(r'Jorden: cirka \(2{,}04\cdot10^{11}\) m. Pelle: cirka \(1{,}35\cdot10^{11}\) m.',
             r'Skeppet färdas cirka \(2{,}04\cdot10^{11}\) m i jordens system. Jorden rör sig cirka \(1{,}35\cdot10^{11}\) m i Pelles system.')],
    '6.12': [(SVAR + 'Cirka 34,6 ljusår med', SVAR + 'Avståndet är cirka 34,6 ljusår med')],
    '6.13': [('Farten behöver vara cirka 0,70c.', 'Farten är cirka 0,70c.')],
    '6.17': [('Resenären upplever cirka 2,8 år.', 'Resan tar cirka 2,8 år enligt klockan ombord.')],
    '6.18': [('Avståndet ombord är cirka 2,7 ljusår.', 'Besättningen mäter avståndet till cirka 2,7 ljusår.')],
    '6.19': [(SVAR + r'Cirka \(1{,}06\cdot10^3\) km enligt kaptenen.', SVAR + r'Kaptenen mäter avståndet till cirka \(1{,}06\cdot10^3\) km.')],
    '6.21': [(SVAR + 'Cirka 99,0 m. Ja, tåget ryms i markens referenssystem.', SVAR + 'Tåget är cirka 99,0 m långt i markens system. Ja, hela tåget ryms i tunneln samtidigt i det systemet.')],
    '6.23': [('Livstiden mätt från jorden är cirka 35 µs.', 'Medellivslängden är cirka 35 µs enligt jordens klockor.')],
    '6.24': [('Myonen hinner cirka 10 km i jordens system.', 'Myonerna färdas i genomsnitt cirka 10 km i jordens system.')],
    '6.25': [('Besättningen upplever cirka 3,6 år.', 'Det går cirka 3,6 år ombord.')],
    '6.28': [('Resan tar cirka 5,3 år enligt jorden.', 'Resan tar cirka 5,3 år enligt jordens klockor.')],
    '6.33': [(SVAR + r'Cirka \(8{,}0\cdot10^{-7}\) J, alltså 0,80 µJ.', SVAR + r'Energin är cirka \(8{,}0\cdot10^{-7}\) J, alltså 0,80 µJ.')],
    '6.36': [(SVAR + r'Cirka \(9{,}7\cdot10^{-12}\) kg i massekvivalent.', SVAR + r'Rörelseenergin motsvarar massan \(9{,}7\cdot10^{-12}\) kg.')],
    '6.37': [(SVAR + r'Cirka \(3{,}6\cdot10^{-28}\) kg per klyvning.', SVAR + r'Energin motsvarar massan \(3{,}6\cdot10^{-28}\) kg.')],
    '6.40': [('Cirka 8,4 kg motsvarade den frigjorda energin.', 'Den frigjorda energin motsvarar cirka 8,4 kg.')],
    '6.48': [(SVAR + r'Cirka \(5{,}85\cdot10^7\) m/s, lägre än den klassiska farten.', SVAR + r'Farten är cirka \(5{,}85\cdot10^7\) m/s, lägre än den klassiska farten.')],
    '6.49': [(SVAR + r'Klassiskt blir det \(5{,}93\cdot10^8\) m/s. Det är ett fysikaliskt omöjligt resultat som visar modellens begränsning.',
              SVAR + r'Den klassiska formeln ger farten \(5{,}93\cdot10^8\) m/s. Det är orimligt, eftersom farten är större än ljusets.')],
    '6.54': [(r'Cirka \(4{,}26\cdot10^9\) kg motsvarar den utstrålade energin varje sekund.', r'Energin som strålar ut varje sekund motsvarar cirka \(4{,}26\cdot10^9\) kg.'),
             ('Modellens totala bränsletid är cirka 10,5 miljarder år, varav cirka 5,9 miljarder återstår efter 4,6 miljarder år.', 'Bränslet räcker totalt i cirka 10,5 miljarder år. Då återstår cirka 5,9 miljarder år.')],
    '6.55': [('Satellitklockan visar cirka 7,2 µs mindre tid per dygn i denna modell.', 'Satellitklockan hamnar cirka 7,2 µs efter markklockan på ett dygn.'),
             ('Det beräknade signalavståndet kan bli cirka 2,2 km fel för den givna tidsavvikelsen.', 'Signalavståndet blir cirka 2,2 km fel.')],
    '6.58': [('Minst cirka 1,022 MeV krävs i modellen, vilket motsvarar våglängden 1,21 pm.', 'Fotonen måste ha energin 1,022 MeV, vilket motsvarar våglängden 1,21 pm.')],
    '6.63': [('Längden är cirka 22 m från perrongen.', 'Från perrongen mäts längden till cirka 22 m.')],
    '6.301': [(SVAR + r'\(\gamma\approx1{,}67\).', SVAR + 'Gammafaktorn är cirka 1,67.')],
    '6.320': [(SVAR + r'\(\gamma=1{,}25\).', SVAR + 'Gammafaktorn är 1,25.')],
    '6.321': [(SVAR + r'\(\gamma\approx1{,}67\).', SVAR + 'Gammafaktorn är cirka 1,67.')],
    '6.322': [(SVAR + r'\(\gamma\approx7{,}09\).', SVAR + 'Gammafaktorn är cirka 7,09.')],
    '6.327': [(SVAR + r'\(\gamma\approx2{,}3\).', SVAR + 'Gammafaktorn är cirka 2,3.')],
    '6.328': [('Jorden mäter 10 min.', 'Måltiden tar 10 min mätt från jorden.')],
    '6.331': [('Laboratoriet mäter 1,2 m.', 'Staven är 1,2 m lång mätt i laboratoriet.')],
    '6.332': [('Resenärerna mäter cirka 1,8 ljusår.', 'Resenärerna mäter avståndet till cirka 1,8 ljusår.')],
    '6.337': [('Tunneln mäts till cirka 260 m från tåget.', 'Tunneln är cirka 260 m lång mätt från tåget.')],
    '6.339': [('Astronauten mäter skeppets vanliga egenlängd.', 'Astronauten mäter skeppets egenlängd.')],
    '6.346': [(SVAR + r'\(\gamma=3\).', SVAR + 'Gammafaktorn är 3.')],
    '6.348': [(SVAR + r'Cirka \(8{,}1\cdot10^{13}\) J frigörs.', SVAR + r'Den frigjorda energin är cirka \(8{,}1\cdot10^{13}\) J.')],
    '6.365': [(SVAR + r'\(\gamma=2\)', SVAR + 'Gammafaktorn är 2.')],
    '6.370': [('a) Cirka 4,7 år enligt jorden. b) Cirka 2,0 år enligt besättningen.', 'Resan tar cirka 4,7 år enligt jordens klockor och cirka 2,0 år enligt klockan ombord.')],
    '6.371': [('Pionen hinner cirka 24 m.', 'En pion hinner i genomsnitt cirka 24 m.')],
    '2.104': [('Ljudnivån på arbetsplatsen är cirka 67 dB (66,8 dB med en decimal).', 'Ljudnivån på arbetsplatsen är cirka 67 dB.')],
    '3.301': [('Magnetfältet inuti spolen är 6,3 mT.', 'Flödestätheten mitt i spolen är 6,3 mT.')],
    '3.613': [('Potentialskillnaden är cirka 270 V.', 'Spänningen är 270 V.'), ('Sökt: potentialskillnaden', 'Sökt: spänningen')],
    '4.392': [('Oljan kan ha brytningsindex högst 1,28.', 'Oljans brytningsindex kan vara högst 1,28.')],
    '4.454': [('Glödtrådens temperatur är cirka 2800 °C (cirka 2837 °C före avrundning).', 'Glödtrådens temperatur är cirka 2800 °C.')],
    '5.28': [('m = 0,01.', 'm = +0,01.')],
    '5.354': [('Den absoluta magnituden är 4,13.', 'Den absoluta magnituden är +4,13.')],
}
RADER_FY1 = {
    '7.221': [('Isens massa ska vara cirka 4,55 gånger ångans massa.', 'Isens massa är cirka 4,55 gånger så stor som ångans massa.')],
}

if __name__ == '__main__':
    for kurs, rader in (('fy1', RADER_FY1), ('fy2', RADER)):
        k = Kortbyte(kurs)
        for id_, par in rader.items():
            q = k.kopia(id_)
            if ersatt(q, par):
                k.byt(q)
        print(kurs, *k.spara('--skriv' in sys.argv), sep='\n')
