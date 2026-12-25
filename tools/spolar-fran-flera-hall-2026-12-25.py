# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 333: 24 Fy2-kort om spolar och slingor ställde fyra frågor, sex gånger var.

Tretton av dem (3.189–3.192, 3.211–3.214, 3.216–3.218, 3.227, 3.228) prövar nu samma regel på nya sätt: slingan ses ovanifrån
eller bakifrån, någon blandar ihop fältets och strömmens riktning, strömmen fördubblas, en järnkärna skjuts in, en
kompassnål hålls framför spolen eller fältlinjerna är givna. Svaren på kort med inskrivet svar är oförändrade.

    python -X utf8 tools/spolar-fran-flera-hall-2026-12-25.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402


def facit(steglista, svar):
    li = ''.join(f'<li><p class="facit-rubrik">{r}</p>' + ''.join(f'<p>{x}</p>' for x in t) + '</li>' for r, *t in steglista)
    return (f'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">{li}</ol>'
            f'<p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


SPOLE, SLINGA = 'Högerhandsregeln för en spole', 'Högerhandsregeln för en slinga'
MOT = 'Fingrarna böjs moturs längs strömmen. Tummen pekar då mot dig, ut ur pappret.'
MED = 'Fingrarna böjs medurs längs strömmen. Tummen pekar då bort från dig, in i pappret.'
POLER = 'Fältlinjer går ut ur nordpolen och in i sydpolen'
ETT_ORD = 'Svara med ett ord: nordpol eller sydpol.'
MITT = 'I mitten är fältet vinkelrätt mot slingans plan, alltså in i eller ut ur pappret.'
LANGS = 'Så går strömmen. I mitten är fältet vinkelrätt mot slingans plan.'

# id: (figur eller None, figurens beskrivning, inledning, fråga, facit, ledtråd, kgInstruktion eller None, alternativ eller None)
KORT = {
    '3.189': ('slinga moturs', 'Strömslinga sedd ovanifrån med strömmen moturs', 'En strömslinga ligger på ett bord. Figuren visar slingan ovanifrån.',
              'Vilken riktning har magnetfältet i punkten P?',
              facit([(SLINGA, 'Sett ovanifrån böjs fingrarna moturs längs strömmen. Tummen pekar då rakt upp från bordet.')], 'Magnetfältet pekar rakt uppåt.'),
              'Lägg höger hand på bordet så att fingrarna följer strömmen. Åt vilket håll pekar tummen?', None,
              [('rakt uppåt', 1, 'Fingrarna följer strömmen moturs, och tummen pekar upp från bordet.'),
               ('rakt nedåt', 0, 'Så blir det om strömmen går medurs sedd ovanifrån.'),
               ('moturs', 0, LANGS), ('medurs', 0, 'Strömmen går moturs, och fältet i mitten är vinkelrätt mot slingans plan.')]),
    '3.190': ('spole medurs', 'Spole sedd framifrån med strömmen medurs',
              'En spole ses framifrån. Elin säger att magnetfältet i P går medurs, precis som strömmen. Det stämmer inte.',
              'Vilken riktning har magnetfältet i P?',
              facit([(SPOLE, MED), ('Strömmen går runt, men fältet går rakt genom spolen', 'Fältets riktning är tummens riktning, inte fingrarnas.')],
                    'Magnetfältet pekar in i pappret.'),
              'Vad visar fingrarna i högerhandsregeln, och vad visar tummen?', None, None),
    '3.191': ('slinga moturs', 'Strömslinga sedd framifrån med strömmen moturs', 'Figuren visar en strömslinga framifrån. Magnetfältet i P pekar ut ur pappret.',
              'Vilken ändring gör att fältet i stället pekar in i pappret?',
              facit([(SLINGA, 'Fält in i pappret betyder att tummen pekar bort från dig. Då böjs fingrarna medurs.'),
                     ('Strömmen går moturs från början', 'Strömmen måste alltså byta riktning. Strömmens storlek, antalet varv och radien ändrar bara fältets styrka.')],
                    'Strömmens riktning ska vändas.'),
              'Vad bestämmer fältets riktning? Vad bestämmer bara hur starkt det är?', None,
              [('Strömmen vänds.', 1, 'Medurs ström ger ett fält in i pappret i slingans mitt.'),
               ('Strömmen ökas.', 0, 'Fältet blir starkare men behåller sin riktning.'),
               ('Slingan görs mindre.', 0, 'Mindre radie ger ett starkare fält med samma riktning.'),
               ('Slingan får fler varv.', 0, 'Varje varv bidrar med ett fält åt samma håll, så riktningen ändras inte.')]),
    '3.192': ('slinga medurs', 'Strömslinga sedd framifrån med strömmen medurs', 'Figuren visar en strömslinga framifrån. Du går runt och ser samma slinga bakifrån.',
              'Hur går strömmen, och hur går magnetfältet i P, sett från baksidan?',
              facit([('Framifrån: högerhandsregeln för en slinga', MED), ('Bakifrån ser du slingan från andra hållet',
                     'Strömmen går då moturs. Fältet går från framsidan till baksidan, alltså mot dig.')],
                    'Strömmen går moturs och magnetfältet pekar mot dig.'),
              'Åt vilket håll går fältet genom slingan? På vilken sida av slingan står du nu?', None,
              [('Strömmen går moturs, fältet mot dig.', 1, 'Moturs ström hör ihop med ett fält mot den som tittar, från vilken sida man än ser slingan.'),
               ('Strömmen går moturs, fältet från dig.', 0, 'Moturs ström ger ett fält mot den som tittar.'),
               ('Strömmen går medurs, fältet mot dig.', 0, 'Strömmen går medurs bara sedd framifrån.'),
               ('Strömmen går medurs, fältet från dig.', 0, 'Så ser det ut framifrån.')]),
    '3.211': ('spole moturs', 'Spole sedd framifrån med strömmen moturs', 'Strömmen i spolen i figuren ökas till det dubbla men behåller sin riktning.',
              'Går magnetfältet i punkten P efter ändringen ut ur eller in i bildplanet?',
              facit([(SPOLE, 'Fingrarna böjs moturs längs strömmen. Tummen pekar då mot dig, ut ur bildplanet.'),
                     ('Strömmen har samma riktning som förut', 'Fältet blir dubbelt så starkt, men riktningen ändras inte.')], 'Magnetfältet går ut ur bildplanet.'),
              'Vad händer med fältets riktning när strömmen ökar? Åt vilket håll pekar höger tumme när fingrarna följer strömmen?', None, None),
    '3.212': ('spole medurs', 'Spole sedd framifrån med strömmen medurs', 'En järnkärna skjuts in i spolen i figuren. Strömmen är oförändrad.',
              'Går magnetfältet i punkten P, inne i järnkärnan, ut ur eller in i bildplanet?',
              facit([(SPOLE, 'Fingrarna böjs medurs längs strömmen. Tummen pekar då bort från dig, in i bildplanet.'),
                     ('Järnet magnetiseras längs spolens fält', 'Fältet blir mycket starkare men behåller sin riktning.')], 'Magnetfältet går in i bildplanet.'),
              'Åt vilket håll går spolens eget fält? Förstärker järnet det fältet eller vänder det?', None, None),
    '3.213': (None, '', 'Du ser den ena änden av en elektromagnet. Fältlinjerna kommer ut ur den änden, mot dig.', 'Är änden en nordpol eller en sydpol?',
              facit([(POLER, 'Här går de ut.')], 'Änden är en nordpol.'), 'Vid vilken pol lämnar fältlinjerna en magnet?', ETT_ORD, None),
    '3.214': (None, '', 'Nordpolen på en stavmagnet förs mot den ena änden av en elektromagnet. Magneterna dras till varandra.',
              'Är elektromagnetens ände en nordpol eller en sydpol?',
              facit([('Olika poler dras till varandra', 'Stavmagnetens nordpol dras alltså mot en sydpol.')], 'Änden är en sydpol.'),
              'Vad händer när två lika poler förs mot varandra? Vad händer med två olika?', ETT_ORD, None),
    '3.216': (None, '', 'En elektromagnet har en nordpol och en sydpol, precis som en stavmagnet. Du ser den ände som är sydpol.',
              'Går fältlinjerna ut ur eller in i den änden?',
              facit([(POLER, 'Utanför magneten går de från nordpolen till sydpolen.')], 'Fältlinjerna går in i sydpolen.'),
              'Åt vilket håll går fältlinjerna utanför en stavmagnet, från vilken pol till vilken?', None, None),
    '3.217': ('spole medurs', 'Spole sedd framifrån med strömmen medurs', 'Figuren visar en spole framifrån. En kompassnål hålls framför den synliga änden.',
              'Vilken pol på nålen dras mot spolen?',
              facit([(SPOLE, MED, 'Fältlinjerna går in i den synliga änden, som alltså är en sydpol.'), ('Olika poler dras till varandra', 'Spolens sydpol drar till sig nålens nordpol.')],
                    'Nålens nordpol dras mot spolen.'),
              'Vilken pol är den synliga änden? Vilka poler dras till varandra?', ETT_ORD, None),
    '3.218': ('spole moturs', 'Spole sedd framifrån med strömmen moturs', 'Figuren visar en spole framifrån. En kompassnål hålls framför den synliga änden.',
              'Vilken pol på nålen vänder sig mot spolen?',
              facit([(SPOLE, MOT, 'Fältlinjerna går ut ur den synliga änden, som alltså är en nordpol.'), ('Olika poler dras till varandra', 'Spolens nordpol drar till sig nålens sydpol.')],
                    'Nålens sydpol vänder sig mot spolen.'),
              'Vilken pol är den synliga änden? Vilka poler dras till varandra?', ETT_ORD, None),
    '3.227': (None, '', 'En strömslinga ligger på ett bord. Magnetfältet i slingans mitt ska peka rakt uppåt.', 'Vilken riktning ska strömmen ha, sedd ovanifrån?',
              facit([(SLINGA, 'Tummen pekar rakt uppåt längs fältet. Sett ovanifrån böjs fingrarna då moturs.')], 'Strömmen ska gå moturs.'),
              'Rikta höger tumme uppåt. Åt vilket håll böjs fingrarna när du ser dem ovanifrån?', 'Svara medurs eller moturs.', None),
    '3.228': (None, '', 'I Sverige pekar jordens magnetfält snett nedåt. En strömslinga på golvet ska ge ett fält som förstärker den nedåtriktade delen.',
              'Vilken riktning ska strömmen i slingan ha, sedd ovanifrån?',
              facit([('Slingans fält ska peka rakt nedåt i mitten', 'Då läggs det till den nedåtriktade delen av jordens fält.'),
                     (SLINGA, 'Tummen pekar nedåt, bort från den som ser slingan ovanifrån. Fingrarna böjs då medurs.')], 'Strömmen ska gå medurs.'),
              'Åt vilket håll ska slingans eget fält peka? Åt vilket håll böjs höger hands fingrar när tummen pekar dit?', 'Svara medurs eller moturs.', None),
}

if __name__ == '__main__':
    k = Kortbyte('fy2')
    fig = lambda i: re.search(r'<span class="fig[^"]*">[\s\S]*?</svg></span>', k.kopia(i)['t']).group(0)  # noqa: E731
    MALL = {'spole moturs': fig('3.185'), 'spole medurs': fig('3.186'), 'slinga moturs': fig('3.187'), 'slinga medurs': fig('3.188')}
    for i, (typ, namn, intro, fraga, s, led, kg, alt) in KORT.items():
        q = k.kopia(i)
        fore = repr(q)
        f = re.sub(r'(aria-label="|<title>)[^"<]*', lambda m: m.group(1) + namn, MALL[typ]) if typ else ''
        if 'P' not in fraga + intro:
            f = re.sub(r'<circle [^>]*r="5"[^>]*/>|<text [^>]*>P</text>', '', f)
        q['t'], q['s'], q['ledtrad'] = f'<p>{intro}</p>{f}<p>{fraga}</p>', s, f'<p>{led}</p>'
        if kg:
            q['kgInstruktion'] = kg
        if alt:
            q['alternativ'] = [{'txt': t, 'ratt': bool(r), 'kommentar': m} for t, r, m in alt]
        if repr(q) != fore:
            k.byt(q)
    print(*k.spara('--skriv' in sys.argv), sep='\n')
