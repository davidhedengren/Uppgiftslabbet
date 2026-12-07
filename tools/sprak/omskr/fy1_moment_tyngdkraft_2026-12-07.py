# Fy1 kraftmoment och tyngdkraft: genomläsning 2026-12-07 av de 44 kort som tillkommit efter 2026-11-18.
# 35 kort lät redan som lärarens egna. Nio skrivs om:
# - 4.1246 hade ”en spett” och ”för jämvikt”, 4.1247 ”en last som drar nedåt med 12 kN”, 4.1253 ”Hur stor kraft
#   lyfter händerna med”, 4.1254 ”Stångens massa är försumbar”, 4.1255 ”hänga horisontellt” och 4.1257
#   ”Du skjuter horisontellt på kylskåpet 1,5 m över golvet. Det glider inte.”
# - I tyngdkraftsområdet blandades ”väger” med newton och gram: 4.1059 (påsen ”väger 50 g” bredvid tyngden 47 N),
#   4.1066 (”väger 1 400 N mindre”) och 4.1069 (”väger 650 N mindre”). Där skrivs nu tyngd och massa.


def p(*s):
    return ''.join(f'<p>{x}</p>' for x in s)


R = {
    '4.1246': {'t': p('Du ska lyfta en sten med ett spett. Stenen trycker på spettet med 450 N, 0,20 m från vridpunkten. '
                      'Hur stor kraft behöver du minst trycka med på andra sidan, 1,2 m från vridpunkten?')},
    '4.1247': {'t': p('En byggkran lyfter en last med tyngden 12 kN. Lasten hänger 8,0 m från kranens torn. '
                      'Hur stort kraftmoment ger lasten kring tornet?')},
    '4.1253': {'t': p('Lasten i en skottkärra har tyngden 600 N och ligger 0,45 m från hjulaxeln. Du lyfter i handtagen, '
                      '1,4 m från hjulaxeln. Hur stor kraft måste du lyfta med för att hålla skottkärran stilla?')},
    '4.1254': {'t': p('En hantel består av en 0,60 m lång stång med en vikt i varje ände. Den ena vikten har massan 6,0 kg och den '
                      'andra 2,0 kg. Bortse från stångens massa. Hur långt från den tyngre vikten ligger tyngdpunkten?')},
    '4.1255': {'t': p('En mobil hänger i taket. Den består av en lätt pinne som är 0,60 m lång. I vänstra änden hänger en fågel med '
                      'massan 0,30 kg och i högra en fisk med massan 0,20 kg. Hur långt från vänstra änden ska tråden till taket sitta för att '
                      'pinnen ska hänga rakt?')},
    '4.1257': {'t': p('Ett kylskåp med massan 70 kg är 0,60 m djupt och har tyngdpunkten i mitten. Du trycker horisontellt mot '
                      'kylskåpets sida, 1,5 m över golvet. Kylskåpet glider inte. Hur stor kraft behövs för att det ska börja tippa?')},
    '4.1059': {'t': p('En påse med 24 äpplen har tyngden 47 N. Själva påsen har massan 50 g. Vilken medelmassa har ett äpple?')},
    '4.1066': {'t': p('En robots tyngd är 1 400 N mindre på Mars än på jorden. Vilken massa har roboten?')},
    '4.1069': {'t': p('En persons tyngd är 650 N mindre på månen än på jorden. Hur stor är personens tyngd på månen?')},
}
