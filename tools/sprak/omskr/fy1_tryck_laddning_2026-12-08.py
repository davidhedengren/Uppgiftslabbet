# Fy1 tryck och laddning: genomläsning 2026-12-08 av de 32 kort som tillkommit efter 2026-11-18.
# 27 kort lät redan som lärarens egna. Fem skrivs om, alla i tryck:
# - 6.745 och 6.746 var abstrakta (”Trycket 2,5 kPa verkar på en yta …”, ”Hur stor area behövs för att kraften 900 N ska ge …”);
#   nu handlar de om en reklamskylt och ett bord på mjukt underlag.
# - 6.749 hade ett långt villkor sist i frågan (”om tyngden fördelas lika … och trycket mot marken är lika med övertrycket”).
# - 6.750 började med ”En hydraulisk lyft fungerar som i figuren.”
# - 6.755 frågade ”innan det trycket nås”; nu står det vad som händer.
# Laddningskorten lät redan naturliga.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


FIG = '<span class="fig">[F1]</span>'

R = {
    '6.745': {'t': p('Vinden ger trycket 2,5 kPa mot en reklamskylt med arean 0,60 m². Hur stor kraft verkar på skylten?')},
    '6.746': {'t': p('Ett bord står på en mjuk matta som tål trycket 15 kPa. Bordet och det som står på det trycker mot mattan med '
                     'kraften 900 N. Hur stor area måste bordsbenen ha tillsammans?')},
    '6.749': {'t': p('En cyklist och cykeln har massan 90 kg tillsammans, och tyngden fördelas lika på de två däcken. Övertrycket i '
                     'däcken är 400 kPa, och trycket mot marken är ungefär lika stort. Ungefär hur stor är varje däcks kontaktyta '
                     'mot marken?')},
    '6.750': {'t': p('Figuren visar en hydraulisk lyft.') + FIG + p('Hur stor kraft ger vätskan på den stora kolven?')},
    '6.755': {'t': p('Ett torn byggs av betongblock med densiteten 2 400 kg/m³. Betongen i det nedersta lagret tål trycket 5,0 MPa. '
                     'Hur högt kan tornet bli innan betongen längst ned går sönder?')},
}
