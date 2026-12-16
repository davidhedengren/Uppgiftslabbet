# -*- coding: utf-8 -*-
"""Kvalitetslyftet fas 4 (2026-12-16): dubbla förklaringar i Fy1, Ma1 och Ma3c (användarens finslipning, punkt 1).

När eleven väljer fel visar Kunskapsgymmet kommentaren till det valda felet och till det rätta alternativet. Här
sa de två nästan samma sak, eller var identiska. Den rätta kommentaren ska kunna stå ensam, eftersom den också
visas när eleven svarar rätt. Därför behåller den hela resonemanget, medan felkommentaren bara säger vad som är
fel i just det alternativet (och inte upprepar den rätta förklaringen). Där den rätta kommentaren var för tunn
för att stå ensam (8.547, 8.623, 8.965, 8.300, 8.301) har den byggts ut i stället.

Korten är valda för hand ur granskning/2026-12-16/dubbla-forklaringar.md (tools/bygg-dubbla-forklaringar-lista.js).
Varje kort är läst med fråga och facit, och svaren är räknade. Övriga fynd i listan är rimliga par (felet pekas ut,
det rätta förklaras) och lämnas. Serien Fy1 4.927d–4.958d (resultantens riktning, 24 nästan likadana kort) lämnas
till fas 5, se loggen.

Samma kontroller som fas 4:s övriga skript (första Fy1-skriptets `main`): varje alternativ har en rad, den gamla
kommentaren måste stämma, och inget annat än kommentarer ändras. Logg: agent/KVALITETSLYFT_FAS4_DUBBLA_2026-12-16.md.

    python tools/bygg-dubbla-forklaringar-2026-12-16.py          # kontrollera
    python tools/bygg-dubbla-forklaringar-2026-12-16.py --skriv  # skriv bankerna
"""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('forsta_omgangen', HERE / 'bygg-fy1-aterkoppling-2026-12-16.py')
forsta = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(forsta)

# bankfil → kort-id → {alternativets text: (gammal kommentar, ny kommentar)}. Alternativ som inte står med behåller
# sin kommentar.
ANDRINGAR = {
    'uppgifter.js': {
        # Al-27 + He-4 → P-30 + X: masstal 31 − 30 = 1, atomnummer 15 − 15 = 0, en neutron.
        '9.197': {
            'En neutron.': ('Jämför A och Z i reaktionen.',
                            'Masstalen: 27 + 4 = 31, så X har masstalet 31 − 30 = 1. Atomnumren: 13 + 2 = 15, så X har '
                            'atomnumret 15 − 15 = 0. Masstal 1 och ingen laddning är en neutron.'),
            'En proton.': ('Jämför A och Z i reaktionen.',
                           'Masstalet stämmer, men en proton har atomnumret 1. Då skulle höger sida få summan 16, '
                           'och vänster sida har bara 13 + 2 = 15.'),
            'En alfapartikel.': ('Jämför A och Z i reaktionen.',
                                 'En alfapartikel har masstalet 4. Då skulle höger sida få masstalet 34, men vänster '
                                 'sida har bara 27 + 4 = 31.'),
        },
        # Parallellkoppling, L₂ går sönder.
        '8.623': {
            'Lika starkt som innan': ('L₁ har kvar hela batterispänningen.',
                                      'L₁ sitter i en egen gren direkt mellan batteriets poler. Spänningen över den är '
                                      'densamma som innan, så strömmen genom den och ljusstyrkan ändras inte.'),
            'Svagare': ('L₁ har kvar hela batterispänningen.',
                        'Ingenting i L₁:s gren har ändrats. Att L₂ går sönder tar bara bort en av vägarna för strömmen '
                        'från batteriet.'),
            'Starkare': ('Spänningen över L₁ är densamma, så strömmen genom den ändras inte.',
                         'Strömmen som gick genom L₂ flyttar inte över till L₁. Batteriet ger i stället mindre ström '
                         'totalt.'),
        },
        # 100 kΩ torr hud, 1,0 kΩ våt hud, 230 V.
        '8.76c': {
            'Våt hud har lägre resistans.': (
                r'Vatten med salter från svett leder ström, så våt hud har lägre resistans. Vid samma spänning ger '
                r'mindre resistans större ström, \(I=U/R\).',
                r'Med 1,0 kΩ i stället för 100 kΩ blir strömmen 100 gånger större vid samma spänning, \(I=U/R\). '
                'Vatten med salter från svett leder ström bra.'),
            'Våt hud har högre resistans.': (
                r'Högre resistans skulle ge mindre ström, inte större, eftersom \(I=U/R\). Vatten med salter från svett '
                'leder ström bra, så våt hud har lägre resistans.',
                'Titta på värdena: våt hud har 1,0 kΩ och torr hud 100 kΩ. Högre resistans skulle dessutom ge mindre '
                'ström, inte större.'),
        },
        # +Q till vänster, −Q till höger, positiv q i mitten.
        '8.942': {
            'Åt vänster': ('+Q stöter bort q åt höger, och −Q drar q åt höger. Ingen av krafterna pekar åt vänster.',
                           'Åt vänster skulle det bli om q var negativ. Med positiv q pekar båda krafterna åt andra '
                           'hållet.'),
        },
        '9.283': {
            'Alfapartiklar får högre energi inne i kroppen.': (
                'Alfapartiklarna får samma energi var källan än finns. Skillnaden är var energin avges: inne i kroppen '
                'i levande celler, utanför i döda hudceller.',
                'Varje alfapartikel har samma rörelseenergi, vare sig ämnet sitter i lungan eller på huden. Det är '
                'något annat som skiljer.'),
        },
        # Fullständigt oelastisk stöt.
        '5.725': {
            'Rörelseenergin bevaras men rörelsemängden minskar': (
                'Det är rörelsemängden som alltid bevaras när inga yttre krafter verkar. Rörelseenergin bevaras inte '
                'här, eftersom vagnarna fastnar och en del energi blir värme och deformation.',
                'Du har bytt plats på de två storheterna. Tänk på vad som händer med energin när vagnarna bucklas och '
                'blir varma.'),
            'Både rörelsemängden och rörelseenergin bevaras': (
                'Det gäller bara vid elastiska stötar.',
                'Det gäller bara vid elastiska stötar, där kropparna studsar isär utan att deformeras. Här fastnar '
                'vagnarna.'),
            'Ingen av dem bevaras': (
                'Rörelsemängden bevaras.',
                'Att en del av energin blir värme ändrar inte rörelsemängden. Den kan bara ändras av en yttre kraft.'),
        },
        # Elstängsel 0,20 J per puls, 5,0 kV.
        '8.46b': {
            'Spänningen avgör ensam hur mycket energi kroppen får.': (
                r'Energin beror också på strömmen och tiden: \(E=UIt\). En puls på 5,0 kV överför bara 0,20 J, '
                'eftersom den varar en mycket kort stund.',
                r'Energin beror också på strömmen och tiden, \(E=UIt\). Samma spänning kan ge mycket eller lite energi '
                'beroende på hur länge strömmen går.'),
        },
        # Halveringstid 10 dygn i stället för 110 minuter.
        '9.56c': {
            'Transporten blir svårare och aktiviteten minskar snabbare i patienten.': (
                'Du har vänt på effekten. En längre halveringstid gör att aktiviteten minskar långsammare, både under '
                'transporten och i patienten.',
                'Du har vänt på effekten: 10 dygn är mycket längre än 110 minuter, så ämnet sönderfaller '
                'långsammare.'),
            'Halveringstiden påverkar varken transport eller aktivitet efteråt.': (
                'Halveringstiden avgör hur fort aktiviteten minskar. Den påverkar därför både hur mycket som finns kvar '
                'efter transporten och hur länge patienten bestrålas.',
                'Halveringstiden avgör hur fort aktiviteten minskar, både på vägen till sjukhuset och i patienten.'),
        },
        # Tre likadana lampor i serie (A) och parallellt (B).
        '8.126a': {
            'Krets A, med seriekopplade lampor.': (
                'I seriekopplingen delar de tre lamporna på batteriets spänning, så varje lampa får bara en tredjedel. '
                'I parallellkopplingen får varje lampa hela spänningen och därmed större effekt.',
                'Seriekopplingen har större total resistans, så batteriet ger mindre ström. Varje lampa får då mindre '
                'effekt, inte mer.'),
            'Lamporna lyser lika starkt i båda kretsarna.': (
                'Lamporna är likadana, men de får olika spänning. I serie delar de på batteriets spänning, medan varje '
                'lampa i parallellkopplingen får hela spänningen. Större spänning ger större effekt i samma lampa.',
                'Lamporna är likadana, men det är spänningen över varje lampa som avgör hur starkt den lyser. Den är '
                'inte lika stor i de två kretsarna.'),
        },
        # Trä och järn i samma frys.
        '7.11': {
            'Järnet har lägre temperatur än träet.': (
                'Efter lång tid i samma frys har plattorna samma temperatur. Att järnet känns kallare beror på att det '
                'leder bort värmen från handen snabbare.',
                'Efter lång tid i samma frys har plattorna samma temperatur. Känslan av kyla mäter inte plattans '
                'temperatur.'),
        },
        # Fusion av lätta kärnor.
        '9.33b': {
            'Den skapas ur ingenting.': (
                'Energi kan inte skapas ur ingenting. Energin fanns redan i de två kärnorna. När nukleonerna binds '
                'hårdare får produkten lägre energi, och skillnaden avges.',
                'Energi kan inte skapas ur ingenting. Den fanns redan i de två kärnorna innan de slogs ihop.'),
            'Den måste alltid tillföras.': (
                'Energi måste tillföras för att bryta bindningar, inte när de bildas. Här blir nukleonerna hårdare '
                'bundna, så systemet får lägre energi och skillnaden avges.',
                'Energi måste tillföras för att ta isär en kärna, inte när nukleonerna binds hårdare.'),
        },
        '4.1052': {
            'Massan blir mindre men tyngden är densamma': (
                r'Det är tyngden som ändras, inte massan. Astronauten består av lika mycket materia på månen, men månen '
                r'drar svagare i astronauten eftersom \(g\) är mindre där.',
                'Du har bytt plats på massa och tyngd. Det är tyngden som beror på var astronauten befinner sig.'),
        },
        # Voltmeter i serie med lampan.
        '8.547': {
            'Lampan lyser inte, och mätaren visar ungefär batteriets spänning.': (
                'Voltmeterns stora resistans gör strömmen nästan noll.',
                'Voltmeterns stora resistans gör strömmen nästan noll, så lampan lyser inte. Nästan hela batteriets '
                'spänning ligger då över voltmetern.'),
            'Mätaren går sönder eftersom strömmen blir mycket stor.': (
                'Voltmeterns stora resistans gör att strömmen blir liten, inte stor.',
                'Det kan hända med en amperemeter, som har liten resistans. En voltmeter i serie gör tvärtom strömmen '
                'mycket liten.'),
        },
        '8.892': {
            'Lika stor och lika riktad': ('Laddningarna har olika tecken, så krafterna är motsatt riktade.',
                                          'Storleken stämmer, men det är laddningens tecken som avgör åt vilket håll '
                                          'kraften pekar.'),
        },
        # Fjärde lampan i serie: U/3 → U/4.
        '8.965': {
            'Den minskar': ('Batteriets spänning delas nu lika mellan fyra lampor i stället för tre.',
                            'Lamporna är likadana och delar lika på batteriets spänning. Före fick varje lampa en '
                            'tredjedel, nu får den en fjärdedel, och det är mindre.'),
        },
        # 10, 20 och 30 Ω parallellt.
        '8.949': {
            'Genom resistorn på 10 Ω': ('Alla grenar har samma spänning, och minst resistans ger störst ström.',
                                        r'Alla grenar har samma spänning, så \(I=U/R\) blir störst där resistansen är '
                                        'minst.'),
            'Genom resistorn på 20 Ω': ('Spänningen är lika stor över alla tre. Då avgör resistansen strömmen.',
                                        '20 Ω är varken den största eller den minsta resistansen. Jämför strömmen '
                                        'genom de tre resistorerna vid samma spänning.'),
            'Genom resistorn på 30 Ω': ('Störst resistans ger minst ström när spänningen är lika stor.',
                                        'Du har valt den största resistansen. Där har strömmen svårast att gå, så där '
                                        'blir den minst.'),
        },
        # Elektron mellan plattorna, övre positiv.
        '8.891': {
            'Nedåt, i fältets riktning': ('Kraften på en negativ laddning är motsatt fältets riktning.',
                                          'Fältet pekar nedåt, men fältets riktning är riktningen för kraften på en '
                                          'positiv laddning.'),
        },
        # Båda kulorna positiva.
        '8.300': {
            'Kulorna stöter bort varandra.': ('Kulor med samma tecken på laddningen stöter bort varandra.',
                                              'Båda kulorna är positiva, och laddningar med samma tecken stöter bort '
                                              'varandra.'),
            'Kulorna dras mot varandra.': ('Kulor med olika tecken på laddningen dras mot varandra.',
                                           'Kulor dras mot varandra bara när laddningarna har olika tecken.'),
        },
        # En positiv och en negativ kula.
        '8.301': {
            'Kulorna dras mot varandra.': ('Kulor med olika tecken på laddningen dras mot varandra.',
                                           'Den ena kulan är positiv och den andra negativ, och laddningar med olika '
                                           'tecken drar i varandra.'),
            'Kulorna stöter bort varandra.': ('Kulor med samma tecken på laddningen stöter bort varandra.',
                                              'Kulor stöter bort varandra bara när laddningarna har samma tecken.'),
        },
    },
    'uppgifterma1.js': {
        '5.97a': {
            'Falskt': ('Inte signifikant betyder inte att grupperna måste vara exakt lika; undersökningen kan vara för '
                       'osäker för att påvisa en verklig skillnad.',
                       'En verklig skillnad kan finnas fast undersökningen är för liten eller för osäker för att '
                       'påvisa den. Grupperna behöver alltså inte vara exakt lika.'),
            'Sant': ('Inte signifikant betyder inte att grupperna måste vara exakt lika; undersökningen kan vara för '
                     'osäker för att påvisa en verklig skillnad.',
                     '”Inte signifikant” betyder att skillnaden inte kunde säkerställas, inte att den är noll.'),
        },
        '5.97b': {
            'Sant': ('En skillnad kan vara liten men ändå statistiskt signifikant om den statistiska osäkerheten är '
                     'tillräckligt liten.',
                     'I en stor undersökning blir osäkerheten liten, och då kan även en liten skillnad bli '
                     'statistiskt signifikant.'),
            'Falskt': ('En skillnad kan vara liten men ändå statistiskt signifikant om den statistiska osäkerheten är '
                       'tillräckligt liten.',
                       'Signifikant betyder att skillnaden troligen inte beror på slumpen. Det betyder inte att den är '
                       'stor.'),
        },
        # Vågen visar 2,4 kg för 2,35 ≤ m < 2,45.
        '2.656': {
            '2,35 < m ≤ 2,45': ('Gränserna har bytt plats. Pröva ändpunkterna: 2,35 kg avrundas uppåt till 2,4 och hör '
                                'hit, medan 2,45 kg avrundas uppåt till 2,5 och hör till nästa visning.',
                                'Gränserna har bytt plats. Pröva vad vågen visar för exakt 2,35 kg och för exakt '
                                '2,45 kg.'),
            '2,35 ≤ m ≤ 2,45': ('En massa kan bara visas på ett sätt. Exakt 2,45 kg avrundas uppåt och visas som '
                                '2,5 kg, så den gränsen ska inte vara med.',
                                'En massa kan bara visas på ett sätt. Exakt 2,45 kg kan inte visas både som 2,4 kg '
                                'och som 2,5 kg.'),
        },
    },
    'uppgiftermato1.js': {
        '1.164': {
            'Den måste vara 20,3 mm.': ('20,3 mm ger visserligen 0,3, men absolutbeloppet tar bort tecknet. Även '
                                        '19,7 mm ligger 0,3 mm från 20 mm och ger samma visning.',
                                        '20,3 mm ger visserligen 0,3, men absolutbeloppet tar bort tecknet. Det finns '
                                        'ett värde till som ger samma visning.'),
        },
    },
}


def alternativ(q, et):
    if et == '':
        return q['alternativ']
    return [d for d in q['spelDelar'] if d.get('etikett') == et][0]['alternativ']


def rader_for(fil, andringar):
    """Bygg main():s rader: ändrade alternativ med gammal och ny text, övriga oförändrade."""
    src = (HERE.parent / fil).read_text(encoding='utf-8')
    bank = {q['id']: q for q in json.loads(src[src.index('['):src.rindex(']') + 1])}
    ut = {}
    for kid, nya in andringar.items():
        uid, et = (kid, '') if kid in bank else forsta.dela(kid)
        alt = alternativ(bank[uid], et)
        okanda = set(nya) - {a['txt'] for a in alt}
        assert not okanda, (kid, okanda)
        rader = []
        for a in alt:
            if a['txt'] in nya:
                gammal, ny = nya[a['txt']]
                rader.append((a['txt'], gammal, ny))
            else:
                rader.append((a['txt'], a.get('kommentar'), a.get('kommentar')))
        ut[kid] = rader
    return ut


if __name__ == '__main__':
    for fil, andringar in ANDRINGAR.items():
        forsta.main(rader_for(fil, andringar), HERE.parent / fil)
