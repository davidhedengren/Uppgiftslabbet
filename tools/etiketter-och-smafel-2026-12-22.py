#!/usr/bin/env python3
"""Kvalitetslyftet omgång 38: riktiga beskrivningar i stället för kodord ("slade", "vaggpush") i Fy1:s kraftfigurer,
och små språkfel från en stavnings- och grammatikgenomgång av alla sex banker.
python -X utf8 tools/etiketter-och-smafel-2026-12-22.py [--skriv]"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

ETIKETT = {  # kort: {gammal etikett: ny}
    '4.400': {'bord': 'En bok ligger på ett horisontellt bord.'},
    '4.401': {'hangande': 'En rund lampa hänger i en lodrät sladd.'},
    '4.402': {'fall': 'En boll i luften en bit ovanför marken.'},
    '4.403': {'vatten': 'Ett block är helt omgivet av vatten och rör inte botten.'},
    '4.404': {'bil': 'En bil på en horisontell väg.'},
    '4.405': {'slade': 'En pulka på horisontell mark dras med ett rep snett uppåt höger.'},
    '4.406': {'hiss': 'En person står på en våg på golvet i en hiss.'},
    '4.408': {'taklinor': 'En skylt hänger i två sneda linor från taket.'},
    '4.409': {'ballong': 'En varmluftsballong med korg.'},
    '4.410': {'bil': 'En bil på en horisontell väg.'},
    '4.412': {'hiss': 'En person står på en våg på golvet i en hiss.'},
    '4.414': {'bat': 'En motorbåt på en vattenyta.', 'Kraftdiagram': 'Fyra krafter på båten: tyngdkraften nedåt, lyftkraften uppåt, drivkraften framåt och motståndskraften bakåt.'},
    '4.415': {'tva': 'Två lådor på ett bord sitter ihop med ett snöre. Den vänstra lådan dras åt vänster.', 'Kraftdiagram': 'Tre krafter på den högra lådan: tyngdkraften nedåt, normalkraften uppåt och snörkraften åt vänster.'},
    '4.416': {'vaggpush': 'En låda pressas vågrätt mot en lodrät vägg.', 'Kraftdiagram': 'Fyra krafter på lådan: tyngdkraften nedåt, friktionskraften uppåt, tryckkraften in mot väggen och normalkraften ut från väggen.'},
    '4.417': {'Kraftdiagram': 'Tre krafter på lådan: tyngdkraften nedåt, normalkraften vinkelrätt ut från planet och friktionskraften uppför planet.'},
    '4.418': {'vatten': 'Ett block är helt nedsänkt i vatten. Ett lodrätt snöre håller fast det i botten.', 'Kraftdiagram': 'Tre krafter på blocket: lyftkraften uppåt, tyngdkraften nedåt och snörkraften nedåt.'},
    '4.419': {'pendel': 'En pendelkula i ett snöre är till höger om sitt lägsta läge.', 'Kraftdiagram': 'Två krafter på kulan: tyngdkraften nedåt och snörkraften längs snöret mot upphängningen.'},
    '4.420': {'truck': 'En lastbil med en låda på flaket.', 'Kraftdiagram': 'Tre krafter på lådan: tyngdkraften nedåt, normalkraften uppåt och friktionskraften bakåt.'},
    '4.421': {'vagg': 'En kula ligger an mot en lodrät vägg och hålls av ett snöre som är fäst högre upp på väggen.', 'Kraftdiagram': 'Tre krafter på kulan: tyngdkraften nedåt, normalkraften vågrätt ut från väggen och snörkraften snett uppåt mot väggen.'},
    '4.424': {'slade': 'En pulka på horisontell mark dras med ett rep snett uppåt höger.', 'Kraftdiagram': 'Fyra krafter på pulkan: tyngdkraften nedåt, normalkraften uppåt, dragkraften snett uppåt framåt och friktionskraften bakåt.'},
}
# personen svävade som en cirkel mitt i hissen, och pulkan svävade ovanför marken
PERSON = ('<circle cx="210" cy="125" r="20" fill="#dbeafe" stroke="#374151" stroke-width="2"/>',
          '<rect x="178" y="163" width="64" height="10" rx="2" fill="#fef3c7" stroke="#374151" stroke-width="2"/>'
          '<circle cx="210" cy="84" r="12" fill="#dbeafe" stroke="#374151" stroke-width="2"/>'
          '<path d="M210 96 V134 M210 134 L200 162 M210 134 L220 162 M210 104 L194 124 M210 104 L226 124" fill="none" stroke="#374151" stroke-width="3" stroke-linecap="round"/>')
MEDAR = ('<rect x="145" y="115" width="120" height="38" rx="6" fill="#dbeafe" stroke="#374151" stroke-width="2"/>',
         '<path d="M170 145 V162 M240 145 V162 M138 162 H262 Q280 162 284 148" fill="none" stroke="#374151" stroke-width="3" stroke-linecap="round"/>'
         '<rect x="145" y="107" width="120" height="38" rx="6" fill="#dbeafe" stroke="#374151" stroke-width="2"/>')
REP = ('<line x1="265" y1="118" x2="345" y2="78" stroke="#374151" stroke-width="3"/>', '<line x1="265" y1="118" x2="345" y2="78" stroke="#8a5a2b" stroke-width="3"/>')
TEXT = {
    # barnet satt framför pulkan
    ('fy1', '4.1325'): [('<polygon points="199.7,201.9 303.1,164.2 300.5,139.6 185.9,181.4" fill="#d9534f" stroke="#203746" stroke-width="2" stroke-linejoin="round"/><rect x="183.8" y="126.1" width="24" height="44" rx="9" fill="#5b9bd5" stroke="#203746" stroke-width="2"/><circle cx="195.8" cy="114.1" r="12" fill="#f1c9a5" stroke="#203746" stroke-width="2"/>',
                         '<rect x="236" y="116" width="26" height="54" rx="10" fill="#5b9bd5" stroke="#203746" stroke-width="2"/><circle cx="249" cy="104" r="12" fill="#f1c9a5" stroke="#203746" stroke-width="2"/><polygon points="199.7,201.9 303.1,164.2 300.5,139.6 185.9,181.4" fill="#d9534f" stroke="#203746" stroke-width="2" stroke-linejoin="round"/>'),
                        ('<g data-force-origin="207.802,144.084" data-force-vector="16.9145,-6.15636"><line x1="207.8" y1="144.1" x2="214.4" y2="141.7" stroke="#a8590b" stroke-width="3.2"/><polygon points="224.7,137.9 211.6,136.9 215.3,147.2" fill="#a8590b"/><circle cx="207.8" cy="144.1" r="3" fill="#a8590b"/></g>', '<g data-force-origin="160,161.483" data-force-vector="16.9145,-6.15636"><line x1="160" y1="161.5" x2="166.6" y2="159.1" stroke="#a8590b" stroke-width="3.2"/><polygon points="176.9,155.3 163.8,154.3 167.5,164.6" fill="#a8590b"/><circle cx="160" cy="161.5" r="3" fill="#a8590b"/></g>'),
                        ('<rect x="228.7" y="115.9" width="57.3" height="22" fill="#fff" opacity="0.92"/><text x="232.7" y="131.9" fill="#a8590b"', '<rect x="98" y="150" width="54" height="22" fill="#fff" opacity="0.92"/><text x="102" y="166" fill="#a8590b"')],
    # barnet satt med benen uppför rutschkanan
    ('fy1', '4.1451'): [('<circle cx="205.5" cy="86.6" r="9" fill="#fff" stroke="#172b3a" stroke-width="2"/><line x1="222.7" y1="111.2" x2="210.7" y2="94.0" stroke="#172b3a" stroke-width="2.6" stroke-linecap="round"/><line x1="222.7" y1="111.2" x2="242.4" y2="97.4" stroke="#172b3a" stroke-width="2.6" stroke-linecap="round"/>',
                         '<circle cx="236" cy="50" r="11" fill="#fff" stroke="#172b3a" stroke-width="2"/><path d="M234 61 L226 109 L188 135 M232 74 L207 97" fill="none" stroke="#172b3a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')],
    # mobilen stod på högkant fast den ligger
    ('fy1', '4.1447'): [('<polygon points="216.7,128.0 255.3,117.7 237.2,50.0 198.6,60.4" fill="#2f3b46" stroke="#172b3a" stroke-width="1.6"/><polygon points="219.3,122.2 250.2,113.9 234.6,55.9 203.7,64.2" fill="#8fb5d9" stroke="#172b3a" stroke-width="1.6"/>',
                         '<polygon points="196.4,132.5 273.6,111.8 271,102 193.8,122.7" fill="#2f3b46" stroke="#172b3a" stroke-width="1.6" stroke-linejoin="round"/><line x1="200" y1="119.5" x2="265" y2="102.1" stroke="#8fb5d9" stroke-width="3"/>')],
    ('fy1', '5.859'): [('<line x1="20.0" y1="150.0" x2="420.0" y2="150.0" stroke="#172b3a" stroke-width="2" stroke-linecap="round"/>', '<line x1="20.0" y1="142.0" x2="420.0" y2="142.0" stroke="#172b3a" stroke-width="2" stroke-linecap="round"/>')],
    ('fy2', '1.38'): [('viewBox="19.043 28.268 398.057 191.732"', 'viewBox="19.043 72 398.057 150"'), ('width="620" height="299"', 'width="620" height="234"'),
                      ('Kastbana med kastlängden R och flygtiden T markerade.', 'En kastbana. Bollen landar 32,0 m från kastpunkten efter 2,40 s.'),
                      ('font-family="IBM Plex Mono" font-size="13" fill="#5C575E">R</text>', 'font-family="Arial,sans-serif" font-size="14" fill="#2B2527">32,0 m</text>'),
                      ('<text x="210" y="48" text-anchor="middle" font-family="IBM Plex Mono" font-size="13" fill="#5C575E">T</text>', '<text x="210" y="97" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#2B2527">2,40 s i luften</text>')],
    ('fy1', '4.402'): [('<line x1="120" y1="50" x2="120" y2="165" stroke="#9ca3af" stroke-width="2" stroke-dasharray="7 7"/>', '<line x1="60" y1="200" x2="360" y2="200" stroke="#374151" stroke-width="3"/>')],
    ('fy1', '4.405'): [MEDAR, REP],
    ('fy1', '4.424'): [MEDAR, REP],
    ('fy1', '4.406'): [PERSON],
    ('fy1', '4.412'): [PERSON],
    ('fy1', '8.529'): [('ampermeter mellan', 'amperemeter mellan')],
    ('fy1', '9.445'): [('Neutronen har udd. uud hör till protonen.', 'Neutronen har udd. Kvarkarna uud hör till protonen.')],
    ('ma1', '0.13'): [('<strong>-0,4</strong>', '<strong>−0,4</strong>')],
    ('ma1', '1.167'): [('samtliga', 'alla')],
    ('ma1', '0.25'): [('<strong>-0,2</strong>', '<strong>−0,2</strong>')],
    ('ma1', '0.43'): [('<strong>-0,3</strong>', '<strong>−0,3</strong>')],
    ('ma1', '1.1786'): [('Vilket av nedanstående uttryck är lika', 'Vilket av uttrycken är lika')],
    ('ma1', '1.1799'): [('Vilket av nedanstående uttryck är lika', 'Vilket av uttrycken är lika')],
}


def byt(v, par):
    if isinstance(v, str):
        for a, b in par:
            v = v.replace(a, b)
        return v
    if isinstance(v, list):
        return [byt(x, par) for x in v]
    if isinstance(v, dict):
        return {k: byt(x, par) for k, x in v.items()}
    return v


def main():
    par = {(k, u): list(p) for (k, u), p in TEXT.items()}
    for uid, d in ETIKETT.items():
        par.setdefault(('fy1', uid), []).extend((f'aria-label="{a}"', f'aria-label="{b}"') for a, b in d.items())
    for kurs in ('fy1', 'fy2', 'ma1'):
        k = Strangbyte(kurs)
        for (ku, uid), p in par.items():
            if ku != kurs:
                continue
            q = k.kopia(uid)
            ny = byt(q, p)
            text = json.dumps(ny, ensure_ascii=False).replace('\\"', '"')
            for a, b in p:
                assert b in text, (uid, a)
            if ny != q:
                k.byt(ny)
        print(kurs)
        k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
