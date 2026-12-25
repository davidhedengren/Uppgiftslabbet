r"""Kvalitetslyftet omgång 222: facitfiguren visar läget i det aktuella ögonblicket, inte frågans figur en gång till.

I tio Matf1-kort om förändringshastigheter stod frågans figur oförändrad i facit. Nu står den efter beräkningen och har de
uträknade måtten utsatta. Gatlyktans ljusstråle (3.68) gick under personens huvud och helikopterns avstånd (3.115) slutade
bredvid höjden; båda är omritade i skala.

    python -X utf8 tools/facitfigur-visar-ogonblicket-2026-12-24.py [--skriv]
"""
import glob
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)

SVG = re.compile(r'<svg[\s\S]*?</svg>')
STYCKE = re.compile(r'<p>(<svg[\s\S]*?</svg>)</p>')

# Geometrin i både frågan och facit.
RITA_OM = {
    '3.68': [
        ('<circle cx="105" cy="47" r="7"', '<circle cx="90" cy="55" r="7"'),
        ('<line x1="90" y1="55" x2="90" y2="185" stroke="#555"', '<line x1="90" y1="62" x2="90" y2="185" stroke="#555"'),
        ('<line x1="240" y1="185" x2="240" y2="128"', '<line x1="240" y1="185" x2="240" y2="158"'),
        ('<circle cx="240" cy="118" r="10"', '<circle cx="240" cy="153" r="7"'),
        ('<line x1="105" y1="47" x2="305" y2="185"', '<line x1="90" y1="55" x2="304.3" y2="185"'),
        ('<line x1="240" y1="185" x2="305" y2="185"', '<line x1="240" y1="185" x2="304.3" y2="185"'),
        ('<text x="250" y="150" font-size="13"', '<text x="231" y="170" text-anchor="end" font-size="13"'),
        ('<text x="156" y="177"', '<text x="150" y="179"'),
        ('<text x="266" y="177"', '<text x="258" y="181"'),
    ],
    '3.115': [
        ('<line x1="250" y1="85" x2="282" y2="85" stroke="#333" stroke-width="3"/>', ''),
        ('<rect x="250" y="90" width="34" height="13"', '<rect x="233" y="68" width="34" height="13"'),
        ('<line x1="267" y1="85" x2="267" y2="72"', '<line x1="250" y1="68" x2="250" y2="56"'),
        ('<line x1="245" y1="72" x2="289" y2="72"', '<line x1="226" y1="56" x2="274" y2="56"'),
        ('<line x1="250" y1="195" x2="250" y2="98"', '<line x1="250" y1="195" x2="250" y2="75"'),
        ('<line x1="90" y1="195" x2="267" y2="96"', '<line x1="90" y1="195" x2="250" y2="75"'),
        ('<text x="178" y="136"', '<text x="150" y="130"'),
        ('<text x="254" y="151"', '<text x="257" y="140"'),
    ],
}

# Kort: (rubriken på steget som figuren hör till, ändringar i facitfiguren, tillägg till figurbeskrivningen).
OGONBLICK = {
    '3.09': ('Pythagoras sats', [('>y</text>', '>0,3 km</text>'), ('>x</text>', '>0,4 km</text>'), ('>s</text>', '>s = 0,5 km</text>')],
             ' Avståndet mellan bilarna är s = 0,5 km.'),
    '3.10': ('Bestäm avstånden efter 4,0 s', [
        ('width="360" height="215" viewBox="0 0 420 250"', 'width="360" height="243" viewBox="0 0 420 282"'),
        ('width="390" height="220" rx="8"', 'width="390" height="252" rx="8"'),
        *((f'y1="{a}"', f'y1="{b}"') for a, b in ((195, 227), (187, 219))),
        *((f'y2="{a}"', f'y2="{b}"') for a, b in ((195, 227), (178, 210))),
        ('cy="195"', 'cy="227"'), ('cy="171"', 'cy="203"'), ('358,195 348,190 348,200', '358,227 348,222 348,232'),
        ('<text x="265" y="188" font-size="15">x<', '<text x="248" y="246" font-size="14">24 m<'),
        ('<text x="214" y="168" font-size="15">y<', '<text x="194" y="191" font-size="14">24 m<'),
        ('<text x="270" y="154"', '<text x="277" y="180"'), ('<text x="331" y="185"', '<text x="331" y="217"'),
        ('<text x="316" y="166"', '<text x="316" y="196"'),
    ], ' Efter 4,0 s är x = 24 m och y = 24 m.'),
    '3.11': ('Likformighet ger radien', [('font-size="14" fill="#1f5687">r</text>', 'font-size="14" fill="#1f5687">r = h/2</text>'),
                                         ('<text x="229" y="98"', '<text x="211" y="98"')], ' Radien är hälften av höjden.'),
    '3.19': ('Pythagoras sats', [('>y</text>', '>4,0 m</text>'), ('<text x="334" y="128"', '<text x="331" y="128"')], ' Höjden är 4,0 m.'),
    '3.47': ('Pythagoras sats', [('>y</text>', '>8,0 m</text>'), ('<text x="334" y="128"', '<text x="331" y="128"')], ' Höjden är 8,0 m.'),
    '3.68': ('Likformiga trianglar', [
        ('<rect x="35" y="185" width="355" height="8" rx="4" fill="#d6c7b2"/>',
         '<rect x="35" y="185" width="355" height="8" rx="4" fill="#d6c7b2"/>'
         '<polygon points="90,55 304.3,185 90,185" fill="#f3ca62" opacity="0.25"/>'
         '<polygon points="240,146 304.3,185 240,185" fill="#a92d51" opacity="0.25"/>'),
    ], ' Den stora triangeln med lyktan och den lilla med personen är likformiga.'),
    '3.100': ('Pythagoras sats', [('>x</text>', '>x = 4,0 m</text>'), ('<text x="214" y="163"', '<text x="200" y="163"'),
                                  ('<text x="224" y="113" font-size="14"', '<text x="214" y="113" text-anchor="end" font-size="14"'),
                                  ('>s</text>', '>s = 5,0 m</text>')], ' I ögonblicket är x = 4,0 m och s = 5,0 m.'),
    '3.112': ('Pythagoras sats', [('>y</text>', '>1,2 km</text>'), ('>x</text>', '>0,5 km</text>'), ('>s</text>', '>s = 1,3 km</text>')],
              ' Avståndet mellan dem är s = 1,3 km.'),
    '3.114': (r'Bestäm \(\cos v\) när \(y=5{,}0\) m', [
        ('>y</text>', '>5,0 m</text>'),
        ('<text x="194" y="198"', '<text x="186" y="172" text-anchor="end" font-size="14" fill="#8a6a10">13 m</text>\n<text x="194" y="198"'),
    ], ' Höjden är 5,0 m och hypotenusan 13 m.'),
    '3.115': ('Pythagoras sats', [('>x</text>', '>x = 1,6 km</text>'), ('<text x="171" y="188"', '<text x="140" y="188"'),
                                  ('<text x="150" y="130" font-size="14"', '<text x="160" y="130" text-anchor="end" font-size="14"'),
                                  ('>s</text>', '>s = 2,0 km</text>')], ' I ögonblicket är x = 1,6 km och s = 2,0 km.'),
}


def byt(t, par, uid):
    for gammal, ny in par:
        assert gammal in t, f'{uid}: hittar inte {gammal!r}'
        t = t.replace(gammal, ny)
    return t


def klart(uid, q):
    return OGONBLICK[uid][2] in q['s']


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    filer = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya = dict(filer)
    k = Strangbyte('matf1')
    for uid, (rubrik, par, tillagg) in OGONBLICK.items():
        q = k.kopia(uid)
        if klart(uid, q):
            continue

        def om(m):
            ut = byt(m[0], RITA_OM.get(uid, ()), uid)
            for f in nya:
                nya[f] = nya[f].replace(f'matf1 {uid} {cirklar.nyckel(m[0])} |', f'matf1 {uid} {cirklar.nyckel(ut)} |')
            return ut
        if uid in RITA_OM:
            q['t'] = SVG.sub(om, q['t'])
            q['s'] = SVG.sub(om, q['s'])
        m = STYCKE.search(q['s'])
        svg = byt(m[1], par, uid)
        svg = re.sub(r'aria-label="([^"]*)"', lambda a: f'aria-label="{a[1]}{tillagg}"', svg)
        s = q['s'].replace(m[0], '', 1)
        i = s.index(f'<p class="facit-rubrik">{rubrik}</p>')
        slut = s.index('</li>', i)
        q['s'] = s[:slut] + f'<span class="fig">{svg}</span>' + s[slut:]
        k.byt(q)
    k.spara(skriv)
    for f, t in nya.items():
        if t != filer[f]:
            print('  ', os.path.basename(f))
            if skriv:
                open(f, 'w', encoding='utf-8', newline='').write(t)
