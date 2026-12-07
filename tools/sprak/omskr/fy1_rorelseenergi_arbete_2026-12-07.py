# Fy1 rörelseenergi och arbete: genomläsning 2026-12-07 av de 37 kort som tillkommit efter 2026-11-18.
# 30 kort lät redan som lärarens egna. Sju skrivs om:
# - 5.784 hade ”när den flyttar en låda i sin egen riktning”, 5.786 ”Hur stort arbete uträttas på personerna?” och
#   5.791 en abstrakt kraft som ”ökar jämnt … medan ett föremål flyttas” (nu en expander).
# - 5.708, 5.711 och 5.714 hade ”startar/släpps/glider från vila”.
# - 5.709 frågade efter ”nettoarbete”; nu står det vad som uträttar arbetet.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '5.784': {'t': p('Du skjuter en låda med kraften 250 N i rörelseriktningen. Kraften uträttar arbetet 2 000 J. Hur långt flyttas lådan?')},
    '5.786': {'t': p('En hiss lyfter sex personer med den totala massan 450 kg 20 m uppåt. Hur stort arbete uträttar hissen på personerna?')},
    '5.791': {'t': p('Du drar ut en expander. Kraften ökar jämnt från 0 till 40 N medan handtaget flyttas 0,50 m. '
                     'Hur stort arbete uträttar du?')},
    '5.708': {'t': p('En skidåkare står stilla överst i en backe och åker sedan ned. Höjdskillnaden är 20 m. Bortse från friktion '
                     'och luftmotstånd. Vilken fart har skidåkaren nedanför backen?')},
    '5.711': {'t': p('En pendelkula dras ut så att den är 0,45 m högre än i det lägsta läget och släpps. Vilken fart har kulan i det '
                     'lägsta läget? Bortse från luftmotståndet.')},
    '5.714': {'t': p('En pulka med massan 20 kg glider nedför en 8,0 m hög backe. Den startar stillastående och har farten 10 m/s '
                     'längst ned. Hur mycket energi har omvandlats till värme?')},
    '5.709': {'t': p('En bil med massan 1 200 kg ökar farten från 10 m/s till 20 m/s. Hur stort arbete har den resulterande kraften '
                     'uträttat på bilen?')},
}
