# -*- coding: utf-8 -*-
r"""Omgång 199: en modell säger vad den beskriver

"Två modeller är A(t) och B(t). När har de samma värde?" får ett verkligt innehåll på nivå 2 och uppåt: tidvatten,
prenumeranter, sparpengar, ett tåg som startar. Ljudnivå, skörd och area får enhet. På nivå 1 sägs det i stället rakt ut
att det är en funktion. Läkemedlet i Ma3c 3.1341 var slut efter sex timmar men ökade sedan igen; nu slutar modellen där.

Kör:  python -X utf8 tools/modeller-med-innehall-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from ersatt import ersatt       # noqa: E402
from kortbyte import Kortbyte   # noqa: E402

BYT = {
    'ma1': {
        '2.244': [(r'<p>Två modeller ges av</p><p>\(A(x)=200+50x\)<br>\(B(x)=200\cdot1{,}2^x\)</p>',
                   r'<p>Två idrottsklubbar har lika många medlemmar i dag. Så här många räknar klubb A och klubb B med att ha om \(x\) år:</p><p>\(A(x)=200+50x\)<br>\(B(x)=200\cdot1{,}2^x\)</p>'),
                  ('Vad ger modellerna för', 'Hur många medlemmar har klubbarna för'), ('Pröva heltal där modellerna möts', 'Pröva heltal där klubbarna är nästan lika stora')],
        '6.32': [(r'Två modeller är \(A(t)=80\cdot1{,}05^t\) och \(B(t)=140+2t\). När har modellerna samma värde?',
                  r'Två poddar har \(A(t)=80\cdot1{,}05^t\) och \(B(t)=140+2t\) lyssnare \(t\) veckor efter starten. När har de lika många lyssnare?'),
                 ('Samma värde: sätt modellerna lika', 'Lika många lyssnare: sätt uttrycken lika'), ('Rita båda modellerna och läs av skärningen', 'Rita båda graferna och läs av skärningen'),
                 (r'</strong> \(t\approx15{,}6\)', r'</strong> Efter cirka 15,6 veckor')],
        '6.62': [(r'En befolkning modelleras med \(P(t)=5\,000\cdot1{,}04^t\).', r'En kommuns befolkning efter \(t\) år beskrivs av modellen \(P(t)=5\,000\cdot1{,}04^t\).'),
                 ('ökar med 4 % varje tidsenhet, hela tiden', 'ökar med 4 % varje år, hela tiden'), ('alltså 4 % per tidsenhet', 'alltså 4 % per år'),
                 ('Befolkningen ökar med 4 % per tidsenhet.', 'Befolkningen ökar med 4 % per år.'), ('Förändringsfaktorn är 1,04 varje tidsenhet.', 'Förändringsfaktorn är 1,04 varje år.'),
                 ('exakt 200 personer varje tidsenhet', 'exakt 200 personer varje år'), ('Befolkningen minskar med 4 % per tidsenhet.', 'Befolkningen minskar med 4 % per år.')],
        '6.68': [(r'En linjär modell är \(L(t)=100+10t\). En exponentiell modell ska ha formen \(E(t)=100(1+p)^t\).',
                  r'Ett sparat belopp kan växa på två sätt. Med samma ökning i kronor varje år blir det \(L(t)=100+10t\) tkr efter \(t\) år. Med samma ökning i procent varje år blir det \(E(t)=100(1+p)^t\) tkr.'),
                 (r'a) Bestäm \(p\) så att modellerna har samma värde vid \(t=8\).', r'a) Bestäm \(p\) så att beloppen är lika stora efter 8 år.'),
                 (r'b) Bestäm alla skärningspunkter för \(t\ge0\).', r'b) För vilka \(t\ge0\) är beloppen då lika stora?'),
                 (r'c) I vilka intervall är \(L\) respektive \(E\) störst?', r'c) När är \(L\) störst, och när är \(E\) störst?'),
                 (r'Vad är den linjära modellens värde vid \(t=8\)?', r'Hur stort är beloppet \(L\) efter 8 år?')],
        '6.77': [(r'Tre modeller visas:', r'Tre företag räknar med att ha så här många anställda om \(x\) år:'),
                 (r'För vilka \(x\) har varje modell störst värde?', r'För vilka \(x\) har A, B och C flest anställda?')],
        '6.79': [(r'De två modellerna är \(L(x)=100+5x\) och \(E(x)=80\cdot1{,}06^x\).', r'Två strömningstjänster har \(L(x)=100+5x\) och \(E(x)=80\cdot1{,}06^x\) tusen kunder efter \(x\) månader.'),
                 ('Vilket alternativ beskriver deras skärning och ordning bäst?', 'När har de lika många kunder, och vilken har flest före och efter?'),
                 (r'Vid vilket \(x\) är modellerna lika? Vilken ligger högst före det, och vilken efter?', r'Var skär graferna varandra? Vilken ligger högst före skärningen, och vilken efter?')],
    },
    'mato1': {
        '1.249': [(r'Jämför modellerna \(f(x)=1{,}8x+6\) och \(g(x)=0{,}12x^2+2\). När ger modellerna samma värde? Ange positiva \(x\)-värden.',
                   r'Meja går längs en perrong när ett tåg startar åt samma håll. Efter \(x\) sekunder är Meja \(f(x)=1{,}8x+6\) meter från perrongens början och tågets front \(g(x)=0{,}12x^2+2\) meter därifrån. Efter hur lång tid kör tågets front förbi Meja?'),
                  ('Vilka skärningspunkter har ett positivt', 'Vilken skärningspunkt har ett positivt'), ('Samma värde:', 'Samma avstånd:'), (r'</strong> \(x\approx16{,}96\).', r'</strong> Efter cirka 16,96 sekunder.')],
        '1.250': [(r'Jämför modellerna \(f(x)=40+3x\) och \(g(x)=12\cdot1{,}12^x\). När är modellerna lika stora? Ange positiva \(x\)-värden.',
                   r'Två appar har \(f(x)=40+3x\) och \(g(x)=12\cdot1{,}12^x\) tusen användare \(x\) veckor efter att de släpptes. Efter hur lång tid har de lika många användare?'),
                  ('Lika stora:', 'Lika många användare:'), (r'</strong> \(x\approx18{,}23\).', r'</strong> Efter cirka 18,23 veckor.')],
        '1.269': [(r'Två modeller beskriver samma storhet: \(f(x)=0{,}5x+2\) och \(g(x)=0{,}08x^2+1\), där \(0\le x\le8\).',
                   r'Två groddar mäts varje dag. Efter \(x\) dagar är den ena \(f(x)=0{,}5x+2\) cm hög och den andra \(g(x)=0{,}08x^2+1\) cm, där \(0\le x\le8\).'),
                  (r'Bestäm det \(x\)-värde där modellerna ger samma värde. Vilken modell ger störst värde före respektive efter skärningspunkten?', r'När är groddarna lika höga? Vilken är högst före den tidpunkten, och vilken är högst efter?'),
                  ('Vad gäller för modellerna där graferna skär varandra?', 'Vad gäller för höjderna där graferna skär varandra?'), ('Samma värde:', 'Samma höjd:'),
                  (r'</strong> \(x\approx7{,}84\). Före skärningspunkten ger \(f\) störst värde och efter den ger \(g\) störst värde.', r'</strong> Groddarna är lika höga efter cirka 7,84 dagar. Före dess är den första grodden (\(f\)) högst och efter det den andra (\(g\)).')],
        '2.322': [(r'Två modeller är \(f(t)=60\cdot1{,}08^t\) och \(g(t)=100\cdot1{,}03^t\). Tiden \(t\) mäts i samma tidsenheter i båda modellerna.</p><p>Rita graferna och bestäm när \(f\) blir större än \(g\) för första gången.',
                   r'Två aktier kostar \(f(t)=60\cdot1{,}08^t\) kr och \(g(t)=100\cdot1{,}03^t\) kr efter \(t\) år.</p><p>Rita graferna och bestäm när den första aktien blir dyrare än den andra.'),
                  (r'\(f\) växer med 8 % per tidsenhet', r'\(f\) växer med 8 % per år'), ('Rita båda modellerna i samma', 'Rita båda graferna i samma'), ('Rita båda modellerna och använd', 'Rita båda graferna och använd'),
                  ('</strong> 10,8 tidsenheter', '</strong> Efter 10,8 år')],
        '3.372': [(r'En odlares skörd per hektar modelleras av \(S(x)=-2x^2+24x+35\), där \(x\) är mängden gödsel. Bestäm den gödselmängd som ger störst skörd.',
                   r'En odlare sprider \(x\) säckar gödsel per hektar. Skörden blir då \(S(x)=-2x^2+24x+35\) deciton per hektar. Hur många säckar per hektar ger störst skörd?'),
                  ('Är det gödselmängden eller skörden som söks?', 'Är det antalet säckar eller skörden som söks?'), ('men frågan gäller gödselmängden', 'men frågan gäller antalet säckar'),
                  (r'</strong> \(x=6\)', '</strong> 6 säckar per hektar ger störst skörd.')],
        '3.382': [(r'Ljudnivån i en lokal beskrivs av \(L(t)=-t^2+10t+58\) under intervallet \(0\le t\le 8\). Bestäm den största ljudnivån på intervallet.',
                   r'Ljudnivån på en restaurang är \(L(t)=-t^2+10t+58\) dB, där \(t\) är tiden i timmar efter öppning och \(0\le t\le 8\). Hur hög är ljudnivån som mest?'),
                  ('</strong> 83', '</strong> Ljudnivån är som mest 83 dB.')],
        '3.384': [(r'En produktionskostnad modelleras av \(K(x)=x^3-12x^2+36x+90\) för \(0\le x\le 8\). Bestäm funktionens största och minsta värde på intervallet.',
                   r'Priset på en aktie är \(K(x)=x^3-12x^2+36x+90\) kr, där \(x\) är tiden i månader efter ett köp och \(0\le x\le 8\). Bestäm aktiens högsta och lägsta pris under de åtta månaderna.'),
                  ('Vad är kostnaden där derivatan är noll? Vad är den i', 'Vad är priset där derivatan är noll? Vad är det i'), ('Beräkna kostnaden där derivatan är noll', 'Beräkna priset där derivatan är noll'),
                  ('Beräkna kostnaden i ändpunkterna', 'Beräkna priset i ändpunkterna'),
                  (r'</strong> Det största värdet är 122, för \(x=2\) och \(x=8\). Det minsta är 90, för \(x=0\) och \(x=6\).', r'</strong> Det högsta priset är 122 kr, efter 2 och 8 månader. Det lägsta är 90 kr, vid köpet och efter 6 månader.')],
        '3.578': [(r'En brobåges höjd över vägbanan modelleras av \(h(x)=14-0{,}08x^2+0{,}0006x^4\) för \(-10\le x\le10\). Bestäm brobågens största och minsta höjd och var dessa värden antas.',
                   r'Ett vågigt tak är \(h(x)=14-0{,}08x^2+0{,}0006x^4\) meter högt, där \(x\) är avståndet i meter från takets mitt och \(-10\le x\le10\). Negativa \(x\) ligger till vänster om mitten. Bestäm takets största och minsta höjd, och var på taket de finns.'),
                  ('Hur hög är bågen där och i ändpunkterna?', 'Hur högt är taket där och i ändpunkterna?')],
        '3.767': [(r'dess area kan beskrivas av \(A(x)=8x-2x^2\) för \(0&lt;x&lt;4\).', r'dess area är \(A(x)=8x-2x^2\) m², där \(x\) är ena sidan i meter och \(0&lt;x&lt;4\).'),
                  (r'Den största arean är 8 areaenheter, vid \(x=2\). Arean kan anta värdena \(0\lt A\le8\).', r'Den största arean är 8 m², när sidan \(x\) är 2 m. Arean kan anta värdena \(0\lt A\le8\).')],
        '3.1341': [(r'där \(t\) är tiden i timmar och \(0\le t\le7\).</p><p>Vilken är den högsta koncentrationen under de sju timmarna?',
                    r'där \(t\) är tiden i timmar och \(0\le t\le6\). Efter sex timmar är läkemedlet borta.</p><p>Vilken är den högsta koncentrationen under de sex timmarna?'),
                   (r'\\&C(7)=343-588+252=7\end', r'\end')],
    },
    'mato2': {
        '1.530': [(r'En signal modelleras av \(S(t)=\tan(2t+45^\circ)\).', r'Vinkeln \(t\) mäts i grader i ekvationen \(\tan(2t+45^\circ)=1\).'),
                  (r'Bestäm de två första tidpunkterna \(t\ge0\) då signalvärdet är 1.', r'Bestäm de två minsta lösningarna som uppfyller \(t\ge0\).'),
                  (r'Signalen är 1: \(\tan(2t+45^\circ)=1\)', r'Tangens är 1 för vinkeln \(45^\circ\)'), (r'De två första med \(t\ge0\)', r'De två minsta med \(t\ge0\)')],
        '1.480': [(r'En periodisk storhet modelleras av \(f(t)=', r'För funktionen \(f\) gäller att \(f(t)='), ('Bestäm modellens största värde.', 'Bestäm funktionens största värde.')],
        '1.481': [(r'En periodisk storhet modelleras av \(f(t)=', r'För funktionen \(f\) gäller att \(f(t)='), ('Bestäm modellens minsta värde.', 'Bestäm funktionens minsta värde.')],
        '1.482': [(r'En periodisk storhet modelleras av \(f(t)=', r'För funktionen \(f\) gäller att \(f(t)='), ('Bestäm modellens period.', 'Bestäm funktionens period.')],
        '1.483': [(r'En periodisk storhet modelleras av \(f(t)=120+30\sin\left(\dfrac{2\pi t}{6}\right)\).', r'I en bassäng med vågmaskin är vattendjupet vid kanten \(f(t)=120+30\sin\left(\dfrac{2\pi t}{6}\right)\) cm efter \(t\) sekunder.'),
                  (r'Bestäm den första tidpunkten \(t&gt;0\) då modellen når sitt största värde.', r'Efter hur lång tid är vattnet som djupast första gången?'),
                  (r'</strong> \(t=1{,}5\).', '</strong> Efter 1,5 s.')],
        '1.484': [(r'En periodisk storhet modelleras av \(f(t)=', r'För funktionen \(f\) gäller att \(f(t)=')],
        '1.485': [(r'En periodisk storhet modelleras av \(f(t)=', r'För funktionen \(f\) gäller att \(f(t)='), ('a) Bestäm modellens minsta värde.<br>b) Bestäm modellens största värde.', 'a) Bestäm funktionens minsta värde.<br>b) Bestäm funktionens största värde.'),
                  ('Bestäm minsta värdet.', 'Bestäm funktionens minsta värde.'), ('Bestäm största värdet.', 'Bestäm funktionens största värde.')],
        '1.496': [(r'Storheten modelleras av \(h(t)=18+12\cdot \sin\left(\dfrac{\pi\cdot t}{10}-\dfrac{\pi}{2}\right)\).', r'För funktionen \(h\) gäller att \(h(t)=18+12\sin\left(\dfrac{\pi t}{10}-\dfrac{\pi}{2}\right)\).'),
                  (r'Bestäm värdet när \(t=0\).', r'Bestäm \(h(0)\).')],
        '1.283': [(r'En modell har formen \(f(t)=a+b\cos\left(\dfrac{\pi t}{6}\right)\). Man vet att \(f(0)=11\) och \(f(6)=3\).', r'För funktionen \(f(t)=a+b\cos\left(\dfrac{\pi t}{6}\right)\) gäller att \(f(0)=11\) och \(f(6)=3\).')],
        '1.76': [('En sensors höjd över ett golv varierar periodiskt. Grafen visar hur höjden varierar.', r'Vattendjupet i en hamn varierar med tidvattnet. Grafen visar djupet \(h(t)\) meter efter \(t\) timmar.'),
                 ('är sensorn minst 9 höjdenheter över golvet?', 'är vattnet minst 9 m djupt?'),
                 ('Hur högt når sensorn som mest och som minst? Vad ska cosinus vara när höjden är 9?', 'Hur djupt är vattnet som mest och som minst? Vad ska cosinus vara när djupet är 9 m?'),
                 ('Hur högt når sensorn som mest och som minst? När är den högst?', 'Hur djupt är vattnet som mest och som minst? När är det djupast?'),
                 ('Vad ska cosinus vara när höjden är 9? Hur långt', 'Vad ska cosinus vara när djupet är 9 m? Hur långt'),
                 ('Vad ska cosinus vara när höjden är 9? Vid vilka tider är sensorn som högst?', 'Vad ska cosinus vara när djupet är 9 m? Vid vilka tider är vattnet djupast?')],
        '1.757': [('svarar punkterna P och Q mot?', 'motsvarar punkterna P och Q?'), (r'P svarar mot \(210^\circ\) och Q mot \(330^\circ\).', r'P motsvarar \(210^\circ\) och Q motsvarar \(330^\circ\).')],
    },
}
FALT = {
    'ma1': {'6.32': {'svarEnhet': 'veckor'}},
    'mato1': {'2.322': {'svarEnhet': 'år'}, '3.382': {'svarEnhet': 'dB'}},
    'mato2': {'1.483': {'svarEnhet': 's'}},
}

for kurs, kort in BYT.items():
    k = Kortbyte(kurs)
    for uid, par in kort.items():
        q = k.kopia(uid)
        andrad = ersatt(q, par)
        for f, v in FALT.get(kurs, {}).get(uid, {}).items():
            if q.get(f) != v:
                q[f] = v
                andrad = True
        if andrad:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
