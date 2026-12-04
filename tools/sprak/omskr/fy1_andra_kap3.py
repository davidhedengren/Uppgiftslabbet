# Fy1 kapitel 3 (rörelse), andra språkgenomläsningen (2026-12-04). Logg: agent/FY1_SPRAK_ANDRA_2026-12-04.md
# 3.380–3.384 var fem drillistor med samma inledning (”En partikel rör sig längs en rät linje …”) och delfrågor i
# telegramstil (”Farten i B är 3,0 m/s 15 s efter A, och AB = 247,5 m.”). Talen och svaren är oförändrade; varje
# lista får ett fordon som passar farterna, och delfrågorna skrivs som hela meningar.
INTRO = '<p>En partikel rör sig längs en rät linje med konstant acceleration. Den passerar först punkten A och sedan punkten B.</p>'
def lista(intro, delar):
    return [(INTRO, intro)] + list(delar)
R = {
    '3.380': {'ers': lista('<p>En bil kör längs en rak väg med konstant acceleration. Den passerar först vägskylten A och sedan vägskylten B.</p>', [
        ('Farten i A är 32 m/s och retardationen 2,4 m/s². Bestäm farten i B 11 s senare.',
         'I A är farten 32 m/s, och bilen bromsar med retardationen 2,4 m/s². Vilken fart har den i B, 11 s senare?'),
        ('Farten i A är 34,0 m/s och retardationen 0,750 m/s². Bestäm avståndet AB om det tar 14,0 s.',
         'I A är farten 34,0 m/s och retardationen 0,750 m/s². Det tar 14,0 s att köra från A till B. Hur långt är det mellan A och B?'),
        ('Farten i A är 7,5 m/s och accelerationen 1,8 m/s². Bestäm farten i B om AB = 50,0 m.',
         'I A är farten 7,5 m/s, och bilen accelererar med 1,8 m/s². Avståndet mellan A och B är 50,0 m. Vilken fart har bilen i B?'),
        ('Farten är 7,5 m/s i A och 28 m/s i B 14 s senare. Bestäm AB.',
         'Farten ökar från 7,5 m/s i A till 28 m/s i B på 14 s. Hur långt är det mellan A och B?')])},
    '3.381': {'ers': lista('<p>Ett tåg bromsar med konstant retardation på ett rakt spår. Det passerar först signalen A och sedan signalen B.</p>', [
        ('Farten i A är 24 m/s och retardationen 0,60 m/s². I B är farten 13 m/s. Hur lång tid tar det?',
         'Tåget har farten 24 m/s i A och bromsar med 0,60 m/s². Hur lång tid tar det innan farten har sjunkit till 13 m/s i B?'),
        ('Farten i A är 24 m/s. Partikeln färdas 60 m till B på 3,5 s. Bestäm retardationens storlek.',
         'Tåget har farten 24 m/s i A och kör de 60 m till B på 3,5 s. Hur stor är retardationen?'),
        ('Farten i A är 27 m/s, retardationen 2,40 m/s² och farten i B 18 m/s. Bestäm AB.',
         'Farten sjunker från 27 m/s i A till 18 m/s i B, och retardationen är 2,40 m/s². Hur långt är det mellan A och B?'),
        ('Farten är 23 m/s i A och 20 m/s i B, och AB = 24 m. Hur lång tid tar det?',
         'Mellan A och B, som ligger 24 m från varandra, sjunker farten från 23 m/s till 20 m/s. Hur lång tid tar det?')])},
    '3.382': {'ers': lista('<p>En motorcykel kör längs en rak väg med konstant acceleration. Den passerar först lyktstolpen A och sedan lyktstolpen B.</p>', [
        ('Farten i B är 3,0 m/s 15 s efter A, och AB = 247,5 m. Bestäm retardationens storlek.',
         'Motorcykeln saktar in och når B 15 s efter A, med farten 3,0 m/s. Avståndet AB är 247,5 m. Hur stor är retardationen?'),
        ('Accelerationen är 2,5 m/s², och AB = 282,75 m nås på 13 s. Bestäm farten i A.',
         'Motorcykeln accelererar med 2,5 m/s² och kör de 282,75 m från A till B på 13 s. Vilken fart hade den i A?'),
        ('Farten är 4,0 m/s i A och 28 m/s i B, och AB = 320 m. Bestäm accelerationen.',
         'Farten ökar från 4,0 m/s i A till 28 m/s i B, och avståndet AB är 320 m. Bestäm accelerationen.'),
        ('Farten i B är 8,5 m/s 11 s efter A, och AB = 130 m. Bestäm farten i A.',
         'Motorcykeln når B 11 s efter A och har då farten 8,5 m/s. Avståndet AB är 130 m. Vilken fart hade den i A?')])},
    '3.383': {'ers': lista('<p>En bil kör rakt fram med konstant acceleration och passerar först punkten A och sedan punkten B.</p>', [
        ('Retardationen är 1,50 m/s², det tar 9,00 s och AB = 85,0 m. Bestäm farten i B.',
         'Bilen bromsar med retardationen 1,50 m/s² och behöver 9,00 s för de 85,0 m från A till B. Vilken fart har bilen i B?'),
        ('Farten i A är 23 m/s, accelerationen 4,0 m/s² och AB = 59,5 m. Hur lång tid tar det?',
         'I A är farten 23 m/s, och bilen accelererar med 4,0 m/s². Hur lång tid tar det att köra de 59,5 m till B?'),
        ('Retardationen är 5,5 m/s², farten i B 13 m/s och AB = 42 m. Bestäm farten i A.',
         'Bilen bromsar med 5,5 m/s² och har farten 13 m/s när den når B, 42 m efter A. Vilken fart hade den i A?'),
        ('Farten i A är 7,00 m/s, det tar 4,00 s och AB = 56,8 m. Bestäm farten i B.',
         'Bilen har farten 7,00 m/s i A och kör de 56,8 m till B på 4,00 s. Vilken fart har den i B?')])},
    '3.384': {'ers': lista('<p>Ett tåg rör sig längs ett rakt spår med konstant acceleration. Det passerar först punkten A och sedan punkten B.</p>', [
        ('Farten i A är 11,0 m/s och AB = 111 m nås på 6,0 s. Bestäm accelerationen.',
         'Tåget har farten 11,0 m/s i A och kör de 111 m till B på 6,0 s. Bestäm accelerationen.'),
        ('Farten är 32,0 m/s i A och 18 m/s i B med retardationen 1,75 m/s². Bestäm AB.',
         'Tåget bromsar med 1,75 m/s² från 32,0 m/s i A till 18 m/s i B. Hur långt är det mellan A och B?'),
        ('Farten är 9,0 m/s i A och 18 m/s i B, och AB = 162 m. Bestäm accelerationen.',
         'Farten ökar från 9,0 m/s i A till 18 m/s i B på sträckan 162 m. Bestäm accelerationen.'),
        ('Farten i B är 9,6 m/s 2,5 s efter A, och AB = 27 m. Bestäm retardationens storlek.',
         'Tåget når B 2,5 s efter A och har då farten 9,6 m/s. Avståndet AB är 27 m. Hur stor är retardationen?')])},
    # at_diagram: två ordagrant lika inledningar
    '3.733': {'ers': [(r'<p>En vagn startar från stillastående. Diagrammet visar dess acceleration.</p>',
                       r'<p>En leksaksvagn startar från vila. Diagrammet visar hur dess acceleration varierar med tiden.</p>')]},
}
