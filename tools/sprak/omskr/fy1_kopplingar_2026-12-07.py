# Fy1 blandade kopplingar (omr kopplingar): språkgenomläsning av korten som tillkommit efter handgenomläsningen
# 2026-11-18 (8.740–8.811), gjord för hand 2026-12-07. Figurerna visar kopplingen och värdena, så stela
# ordbeskrivningar av kopplingen (”Kopplingen har tre nivåer: …”, ”R₄ är kopplad parallellt med en gren som
# innehåller …”) är ersatta med ”enligt figuren” eller en mening om batteriet. Text som gav bort resonemanget
# (”R₂ och R₃ sitter efter varandra i samma gren”) är borttagen. ”Bestäm ersättningsresistansen mellan A och B.”
# stod i många kort i följd och är varierad.
FIG = '<span class="fig">[F1]</span>'


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


def u(fore, fraga):
    return p(fore) + FIG + p(fraga)


R = {
    '8.742': {'t': u('Resistorerna R₂ och R₃ i figuren har resistansen 8,0 Ω vardera.',
                     'Hur stor är ersättningsresistansen för R₂ och R₃ tillsammans?')},
    '8.743': {'t': u('Figuren visar en krets med tre resistorer.', 'Hur stor resistans har grenen med R₂ och R₃?')},
    '8.747': {'t': u('Voltmetern i kretsen visar 7,5 V.', 'Hur stor är spänningen över R₃?')},
    '8.751': {'t': u('Fyra resistorer är kopplade mellan punkterna A och B.', 'Hur stor är ersättningsresistansen mellan A och B?')},
    '8.758': {'t': u('Fem resistorer är kopplade mellan punkterna A och B.', 'Beräkna ersättningsresistansen mellan A och B.')},
    '8.759': {'t': u('Tre resistorer är kopplade till ett batteri på 12 V enligt figuren.', 'Hur stor är spänningen över R₃?')},
    '8.764': {'t': u('Kretsen i figuren drivs av ett batteri på 12 V.', 'Hur stor ström går genom R₃?')},
    '8.765': {'t': u('Fyra resistorer är kopplade till ett batteri på 24 V enligt figuren.', 'Beräkna spänningen över R₄.')},
    '8.767': {'t': u('Batteriet i kretsen ger 12 V.', 'Vad visar amperemetern?')},
    '8.771': {'t': u('Batteriet i kretsen ger 24 V.', 'Hur stor ström går genom R₂?')},
    '8.775': {'t': u('Fem resistorer är kopplade till ett batteri på 10 V enligt figuren.', 'Beräkna spänningen över R₃.')},
    '8.786': {'t': u('När brytaren i figuren sluts kopplas R₄ in i kretsen.', 'Hur ändras strömmen genom R₁?')},
    '8.793': {'t': u('Strömmen genom R₂ är 0,30 A.', 'Hur stor är strömmen genom R₃?')},
    '8.794': {'t': u('Spänningen över R₂ är 2,5 V och spänningen över R₃ är 3,5 V.', 'Hur stor är spänningen över R₁?')},
    '8.796': {'t': u('I ett akvarium sitter en lampa och en liten pump. De är kopplade till ett batteri på 9,0 V tillsammans '
                     'med en resistor R enligt figuren, och kretsens ersättningsresistans är 12 Ω.',
                     'Hur stor ström går genom resistorn R?')},
    '8.798': {'t': u('Grenen med R₂ och R₃ har resistansen 20 Ω.', 'Hur stor är ersättningsresistansen mellan A och B?')},
    '8.801': {'t': u('Tre lika resistorer är parallellkopplade, och R₄ = 15 Ω ligger i serie med dem.',
                     'Beräkna ersättningsresistansen mellan A och B.')},
    '8.807': {'t': u('Resistorerna R₂ och R₃ har tillsammans ersättningsresistansen 4,0 Ω. R₁ = 8,0 Ω och batteriet ger 12 V.',
                     'Hur stor är spänningen över R₂?')},
    '8.809': {'t': u('Spänningen över grenen med lamporna L₂ och L₃ är 6,0 V.', 'Hur stor är spänningen över L₃?')},
    '8.810': {'t': u('Strömmen i huvudledningen är 0,60 A.', 'Hur stor är spänningen över R₂?')},
    '8.811': {'t': u('R₂ är en sensor och R₃ en lysdiodskrets. Strömmen är 20 mA genom R₂ och 30 mA genom R₃.',
                     'Hur stor är spänningen över R₁?')},
}
