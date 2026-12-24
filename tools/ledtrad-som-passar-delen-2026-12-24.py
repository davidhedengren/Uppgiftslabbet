r"""Kvalitetslyftet omgång 247: ledtråden passar den del som eleven ser.

Delar utan egen ledtråd visar kortets. I Ma4 frågade den till exempel "I vilken kvadrant ligger vinkeln?" vid cos 270°,
som ligger på en axel. De delarna har nu en egen ledtråd. I Ma1 4.581 b hade "Jämför med a)" blivit variabeln a.

    python -X utf8 tools/ledtrad-som-passar-delen-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

LED = {
    '1.05a': r'Vilken rätvinklig triangel har vinkeln \(30^\circ\)? Hur lång är den motstående kateten jämfört med hypotenusan?',
    '1.05d': r'Var på enhetscirkeln ligger punkten för \(270^\circ\)? Vilken av koordinaterna är sinus?',
    '1.08a': r'Vilken rätvinklig triangel har vinkeln \(60^\circ\)? Hur lång är den närliggande kateten jämfört med hypotenusan?',
    '1.12d': r'Var på enhetscirkeln ligger punkten för \(270^\circ\)? Vilken av koordinaterna är cosinus?',
    '1.112a': r'Hur långa är kateterna jämfört med varandra i en rätvinklig triangel med vinkeln \(45^\circ\)?',
    '1.140a': r'Vilken rätvinklig triangel har vinkeln \(60^\circ\)? Vilken katet ligger mitt emot den?',
    '1.323d': r'På vilken axel ligger punkten för \(270^\circ\)? Vilken av koordinaterna är cosinus?',
    '1.09d': r'Var på enhetscirkeln är \(y\)-koordinaten \(-1\)? Hur många sådana punkter finns det?',
    '1.71d': r'Var på enhetscirkeln är \(x\)-koordinaten 0? Hur många sådana punkter finns det på ett varv?',
    '1.84a': r'Vilka är de största och minsta värdena för sinus? Vad gör talen 6 och \(-2\) med dem?',
    '1.84c': r'Hur högt når kurvan? Vilken linje svänger den kring när inget tal läggs till?',
    '1.113a': r'För vilka vinklar är cosinus noll? Hur långt är det mellan två sådana vinklar?',
    '1.133c': r'Kan en amplitud vara negativ? Blir svängningen längre eller kortare när \(x\) delas med 2?',
    '2.108b': r'Vad är täljaren och nämnaren? Vad är derivatan av var och en?',
    '2.108c': r'Vad är täljaren och nämnaren? Vilken gemensam faktor får termerna efter deriveringen?',
    '4.55c': r'På vilken axel ligger talet? Vilka värden har cosinus och sinus där?',
    '4.133d': r'Hur stor är imaginärdelen när talet är reellt?',
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Kortbyte('mato2')
    kort = {}
    for id_, text in LED.items():
        q = kort.setdefault(id_[:-1], k.kopia(id_[:-1]))
        next(d for d in q['spelDelar'] if d['etikett'][0] == id_[-1])['ledtrad'] = f'<p>{text}</p>'
    q = kort['4.189'] = k.kopia('4.189')
    q['ledtrad'] = q['ledtrad'].replace('Vad ska varje bråk förlängas med?', 'Vad ska ett bråk med en komplex nämnare förlängas med?')
    for q in kort.values():
        k.byt(q)
    k.spara(skriv)
    k = Kortbyte('ma1')
    q = k.kopia('4.581')
    ersatt(q, [(r'Jämför med \(a\)', r'Rottecknet kan inte delas upp över en summa'),
               (r'Svaren är olika. Roten ur en summa får inte delas upp:', r'Roten ur 25 är 5, inte 7:')])
    k.byt(q)
    k.spara(skriv)
