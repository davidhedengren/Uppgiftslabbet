r"""Ma4: svarsformen ("med tre decimaler") stod i uppgiftstexten på 40 kort. Den ska bara stå i kgInstruktion (CLAUDE.md).

  python -X utf8 tools/ma4-svarsform-2026-12-22.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TRE, TVÅ = 'Avrunda till tre decimaler.', 'Avrunda till två decimaler.'
BORT = [(' med tre decimaler', '')]
RV = (r'<p>Ange \(R\) exakt och \(v\) med en decimal.</p>', '')
INTEGRAL = [(r'\,dx\]</p><p>med tre decimaler.</p>', r'\,dx.\]</p>')]
# id: (byten i t, kgInstruktion). None: delarna har redan sina instruktioner
FORM = {
    '1.178': ([(r'Bestäm \(c\) exakt och \(v\) med tre decimaler.', r'Bestäm \(c\) och \(v\).')], r'Svara exakt för \(c\). Avrunda \(v\) till tre decimaler.'),
    '1.344': ([(' <strong>Avrunda till tre decimaler om svaret inte är exakt.</strong>', '')], 'Avrunda till tre decimaler om svaret inte är exakt.'),
    '1.332': ([(' Ange gränserna med tre decimaler.', '')], 'Avrunda gränserna till tre decimaler.'),
    '1.333': ([('<p>Avrunda till tre decimaler.</p>', '')], TRE),
    '2.573': ([(' med två decimaler. Lös ekvationen.', '.')], TVÅ),
    '1.127': ([(' och avrunda till två decimaler', '')], TVÅ),
    '2.110': (BORT, TRE),
    '2.277': ([(' Avrunda till tre decimaler.', '')], TRE),
    '2.490': ([(' med två decimaler', '')], TVÅ),
    '2.264': (BORT, None),
    '3.234': (INTEGRAL, TRE),
    '3.235': (INTEGRAL, TRE),
    '3.236': (INTEGRAL, TRE),
    '3.237': (INTEGRAL, TRE),
    '3.238': ([(r'\,dx\]</p><p>med tre decimaler. Förklara', r'\,dx.\]</p><p>Förklara')], TRE),
    '3.62': ([(' med minst tre decimaler. Digitalt verktyg får användas.', '.')], TRE),
    '3.240': (BORT, TRE),
    '3.241': (BORT, TRE),
    '3.258': ([(' med fyra decimaler', '')] + BORT, None),
    '3.249': (BORT, TRE),
    '3.250': (BORT, TRE),
    '3.252': (BORT, TRE),
    '3.253': (BORT, TRE),
    '4.320': (BORT, TRE),
    '4.524': ([(r'\(zw\) med tre decimaler, samt \(\dfrac wz\) på formen \(a+bi\) exakt.', r'\(zw\). Bestäm också \(\dfrac wz\) på formen \(a+bi\).')],
              r'Avrunda realdelen till tre decimaler. Svara exakt för \(\frac wz\).'),
    '4.329': (BORT, TRE),
    '4.330': (BORT, TRE),
    '4.331': (BORT, None),
    '2.612': ([(r' (Avrunda \(a\) till två decimaler.)', '')], r'Avrunda \(a\) till två decimaler.'),
    '2.722': ([(' Ange intervallets gränser med två decimaler.', '')], 'Avrunda gränserna till två decimaler.'),
    '4.622': ([('Bestäm med tre decimaler', 'Beräkna integralen')], TRE),
    '4.623': (INTEGRAL, TRE),
    '4.625': (BORT, TRE),
    '4.626': ([(', med tre decimaler', '')], TRE),
    '4.627': (INTEGRAL, TRE),
    '4.628': ([], TRE),  # saknade instruktion helt
    '1.81': ([RV], None),
    '1.131': ([RV], None),
    '2.564': ([(r' Ange \(x\) i grader med en decimal.', '')], r'Ange \(x\) i grader. Avrunda till en decimal.'),
    '2.594': ([(' Ange vinkeln med en decimal.', '')], 'Avrunda vinkeln till en decimal.'),
    '3.59': ([(' Svara både exakt och med en decimal.', '')], 'Svara både exakt och avrundat till en decimal.'),
}
EN = r'Svara exakt för \(R\). Avrunda \(v\) till en decimal.'
DELAR = {'1.81': dict.fromkeys(range(4), EN), '1.131': dict.fromkeys(range(2), EN), '3.258': {0: 'Avrunda till fyra decimaler.'}, '4.331': {0: TRE, 1: TRE}}

k = Kortbyte('mato2')
for uid, (byten, instruktion) in FORM.items():
    q = k.kopia(uid)
    for i, ny in DELAR.get(uid, {}).items():
        d = q['spelDelar'][i]
        d['fraga'] = d['fraga'].replace(' med fyra decimaler', '').replace(' med tre decimaler', '')
        d['kgInstruktion'] = ny
    for a, b in byten:
        q['t'] = q['t'].replace(a, b)
        assert a not in q['t'], uid
        if 'spelIntro' in q:
            q['spelIntro'] = q['spelIntro'].replace(a, b)
    text = q['t'].split('<svg')[0] + q['t'].split('</svg>')[-1]
    assert 'decimal' not in text, uid
    if instruktion:
        q['kgInstruktion'] = instruktion
    k.byt(q)
k.spara('--skriv' in sys.argv)
