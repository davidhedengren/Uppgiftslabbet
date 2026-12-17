# Fy1 newton1, kvalitetslyftet fas 5 (2026-12-17). Kör: python -X utf8 tools/sprak/omskr/fy1_newton1_2026-12-17.py [--skriv]
#
# Genomläsning av alla 94 kort. Området har gått igenom två språkrundor tidigare och läses mestadels som en lärobok.
# Korten i stegserierna (frilägga en bil, en lampa, en fallskärmshoppare på nivå 1–3) upprepar samma situation med
# olika svårighet. Det är medvetet enligt variationsbeslutet (mer upprepning på nivå 1–2) och lämnas.
# Sju kort skrivs om:
# - Massor i parentes, ”(60 kg)”, och ”väger 8,0 kg” blir ”med massan …” som i resten av banken (4.52, 4.671–4.674).
# - 4.673 slutade med ”Bestäm det.” och jämförde friktionen ”mellan klossarna och mot bordet”.
# - 4.111 ”viktmagasinet på 40 kg”, 4.230 ”Varje kraft är 800 N” om linorna.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from textbyte import kor

ERS = {
    '4.1402': [('Tabellen visar alla krafter som verkar på fyra föremål.', 'I tabellen visas alla krafter som verkar på fyra föremål.')],
    '4.52': [('Om lådan väger 8,0 kg', 'Om lådan har massan 8,0 kg')],
    '4.671': [('En person (60 kg) hänger i ett rep över en trissa. I repets andra ände sitter en motvikt (100 kg) som '
               'står på golvet.',
               'En person med massan 60 kg hänger i ett rep över en trissa. I repets andra ände sitter en motvikt med '
               'massan 100 kg, som står på golvet.'),
              ('En person som väger 60 kg hänger stilla', 'En person med massan 60 kg hänger stilla')],
    '4.672': [('En vikt (7,0 kg) står på ett bord under en trissa i taket. Ett snöre från vikten går över trissan till '
               'en hängande vikt (4,0 kg).',
               'En vikt med massan 7,0 kg står på ett bord under en trissa i taket. Ett snöre från vikten går över '
               'trissan till en hängande vikt med massan 4,0 kg.')],
    '4.673': [('En kloss Y (2,0 kg) ligger på en kloss X (3,0 kg) på ett bord.',
               'En kloss Y med massan 2,0 kg ligger på en kloss X med massan 3,0 kg på ett bord.'),
              ('Friktionstalet är detsamma mellan klossarna och mot bordet. Bestäm det.',
               'Friktionstalet är detsamma mellan klossarna som mellan kloss X och bordet. Bestäm friktionstalet.')],
    '4.674': [('En fjäder (50 N/m) är fäst i ett bord. Ett snöre från fjädern går över en trissa i taket till en '
               'hängande vikt (1,0 kg).',
               'En fjäder med fjäderkonstanten 50 N/m är fäst i ett bord. Ett snöre från fjädern går över en trissa i '
               'taket till en hängande vikt med massan 1,0 kg.')],
    '4.111': [('hänger viktmagasinet på 40 kg i en rörlig trissa', 'hänger ett viktmagasin med massan 40 kg i en rörlig trissa')],
    '4.230': [('Varje kraft är 800 N och bildar 30° med färdriktningen åt var sin sida.',
               'Varje lina drar med 800 N och bildar 30° med färdriktningen, åt var sin sida.')],
}

if __name__ == '__main__':
    kor('fy1', ERS, '--skriv' in sys.argv)
