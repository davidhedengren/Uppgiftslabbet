# Fy1 vätsketryck och kollisioner: genomläsning 2026-12-07 av de 36 kort som tillkommit efter 2026-11-18.
# 31 kort lät redan som lärarens egna. Fem skrivs om:
# - 6.700 frågade efter ”vattnets tryck vid botten, utöver lufttrycket”; nu frågar den vilket tryck vattnet ger.
# - 6.712 hade ”sänker trycket i munnen 8,0 kPa under lufttrycket” (nu ”till”).
# - 6.717 hade ”I ett kar finns 0,50 m vatten”; nu står det hur högt vattnet står och hur tjockt oljelagret är.
# - 5.721 hade ”en hängande måltavla … som hänger stilla”.
# - 5.730 hade ”Hon” och ”Han” utan namn; nu heter isdansarna Lina och Oskar.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '6.700': {'t': p('En pool är 2,5 m djup. Hur stort tryck ger vattnet vid botten? Räkna inte med lufttrycket.')},
    '6.712': {'t': p('Du suger i ett långt sugrör och sänker trycket i munnen till 8,0 kPa under lufttrycket. Hur högt kan vattnet '
                     'som mest stiga i röret?')},
    '6.717': {'t': p('I ett kar står vattnet 0,50 m högt. Ovanpå vattnet flyter ett 0,20 m tjockt lager olja med densiteten '
                     '850 kg/m³. Hur stort tryck ger vätskorna vid botten av karet?')},
    '5.721': {'t': p('En pil med massan 0,030 kg flyger med farten 60 m/s och fastnar i en måltavla med massan 1,5 kg. Tavlan hänger '
                     'stilla i ett snöre före träffen. Vilken fart får tavlan och pilen tillsammans?')},
    '5.730': {'t': p('Två isdansare krockar och håller fast i varandra. Lina har massan 50 kg och åker med farten 3,0 m/s åt höger. '
                     'Oskar har massan 70 kg och åker med farten 1,5 m/s åt vänster. Vilken fart har de efter krocken, och åt vilket '
                     'håll rör de sig?')},
}
