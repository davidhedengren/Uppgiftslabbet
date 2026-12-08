# Fy1 gaslagen och sönderfall: genomläsning 2026-12-08 av de 31 kort som tillkommit efter 2026-11-18.
# 22 kort lät redan som lärarens egna. Nio skrivs om:
# - Fem gaslagskort slutade med samma mall (”Temperaturen ändras inte. Vilket blir trycket?”) eller med villkoret efter
#   frågan. Nu kommer villkoret i frågan eller före den, och 6.760, 6.764 och 6.766 har fått en vardaglig situation.
# - 6.774 och 6.775 hade villkoret sist, efter frågan.
# - 9.723 frågade ”Hur mycket minskar massan?” men svaret ska ges i u. Nu frågar den efter massminskningen i atommassenheter.
# - 9.720 och 9.726 hade samma mall som 9.724 och 9.727 (”har atomnumret … och beta-…-sönderfaller”). De har fått ett
#   sammanhang: natrium-24 som spårämne vid läcksökning och fluor-18 vid PET-undersökningar.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '6.760': {'t': p('Du håller för öppningen på en spruta som innehåller 30 mL luft vid det absoluta trycket 100 kPa. Sedan '
                     'trycker du in kolven tills luften bara tar 12 mL. Hur stort är trycket i sprutan då, om temperaturen '
                     'inte ändras?')},
    '6.764': {'t': p('En sprayburk har det absoluta trycket 300 kPa vid 290 K. Burken glöms kvar i en varm bil och värms '
                     'till 348 K. Hur stort blir trycket i burken?')},
    '6.766': {'t': p('Du håller för ventilen på en cykelpump och trycker in kolven. Från början finns 0,50 liter luft vid '
                     '100 kPa i pumpen, och du trycker tills luften tar 0,25 liter. Hur stort är trycket i pumpen då? '
                     'Räkna med att temperaturen är densamma.')},
    '6.767': {'t': p('Luften i ett bildäck har det absoluta trycket 300 kPa vid 10 °C. Efter en lång körning är luften '
                     '40 °C varm. Hur stort är trycket nu, om däckets volym inte har ändrats?')},
    '6.774': {'t': p('Ett cykeldäck har volymen 2,0 liter och innehåller luft vid det absoluta trycket 100 kPa. Varje '
                     'pumptag trycker in 0,40 liter luft som har trycket 100 kPa. Däckets volym och temperaturen ändras '
                     'inte. Hur många pumptag behövs för att trycket i däcket ska bli 300 kPa?')},
    '6.775': {'t': p('En syrgastub på 10 liter har det absoluta trycket 15 MPa. En patient andas 5,0 liter syrgas per minut, '
                     'räknat vid 100 kPa. Tuben kan användas tills trycket har sjunkit till 100 kPa. Hur många minuter '
                     'räcker den, om temperaturen är konstant?')},
    '9.720': {'t': p('Natrium-24 används som spårämne när man letar efter läckor i vattenledningar. Natrium har atomnumret '
                     '11, och natrium-24 sönderfaller med beta-minus. Vilket grundämne bildas?')},
    '9.723': {'t': p('Vid ett beta-minus-sönderfall frigörs energin 2,2 MeV. Hur stor är massminskningen i '
                     'atommassenheter?')},
    '9.726': {'t': p('Fluor-18 används vid PET-undersökningar på sjukhus. Fluor har atomnumret 9, och fluor-18 sönderfaller '
                     'med beta-plus. Hur många neutroner har dotterkärnan?')},
}
