r"""Kvalitetslyftet fas 5, Ma1a (2026-12-16): område `procent` (Procentuella förändringar och jämförelser).

Hela området (57 uppgifter) är läst som ett träningspass. Ändrat, för hand:

- Mallserierna från lärarens prov ”Matematik 1a – Tal och beräkningar – HT2026” (uppgift 22 och 24). Variant 0
  (3.547, 3.550) är lärarens original och lämnas orörd. Varianterna gör nu något annat än originalet:
  3.548 räknar ut lönen efter skatt, 3.549 räknar baklänges till lönen före skatt, 3.551 jämför avdraget med hela
  priset och 3.552 räknar baklänges till arbetskostnaden. Ny lösning, ledtråd och rättning.
- Sex enkla prisuppgifter med samma byggnad (”… sänks med … %. Vad blir det nya priset?”, två jackor): egna
  sammanhang och frågor (3.79, 3.445, 3.446, 3.447, 3.69). Svaren är oförändrade.
- Abstrakta texter utan sammanhang: 3.449, 3.450 (”Ett antal ökar …”) och procentenhetsserien 3.235–3.239
  (”Andelen ökar …”). Svaren är oförändrade.
- Ledtråden ”Procent betyder hundradelar. Delen = andelen · det hela.” passade inte på procentuella förändringar och
  är ersatt i 3.445, 3.446, 3.447, 3.449 och 3.450. Lösningarna har fått rubriker som säger vad som händer i just
  den uppgiften.

Lämnat: drillen 3.440–3.444 och 3.22 (nivå 1, mängdträning), provuppgiften 8.01, problemlösningen på nivå 3–5 och
uppgifter som redan har eget sammanhang. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md.
Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-procent-2026-12-16.py [--skriv]
"""
import json
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from a_uppgifter_hjalp import mt, al, p, li, facit  # noqa: E402

FIL = 'uppgifterma1.js'
MARKERING = 'kvalitetslyft fas 5 2026-12-16'


def lika(a, b):
    assert a == b, (a, b)


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften än den som lästes."""
    assert fras in g['t'], (g['id'], fras)


# ------------------------------------------------------------------ prisförändringar
def u_3_79(g):
    har(g, 'En vara kostar 2 400 kr och rabatten är 15 %')
    lika(Fr(2400) * Fr(85, 100), 2040)
    return dict(
        t=p('En diskmaskin kostar 2 400 kr. Under en kampanj får du 15 % rabatt. Vad betalar du för diskmaskinen?'),
        s=facit([
            li('Med 15 % rabatt betalar du 85 % av priset', mt(r'1-0{,}15=0{,}85')),
            li('Multiplicera priset med förändringsfaktorn 0,85', mt(r'2\,400\cdot0{,}85=2\,040\ \text{kr}')),
        ], '2 040 kr'))


def u_3_445(g):
    har(g, 'En vara kostar 400 kr. Priset höjs med 15 %.')
    lika(Fr(400) * Fr(115, 100), 460)
    return dict(
        t=p('Ett gymkort kostar 400 kr i månaden. Vid årsskiftet höjs priset med 15 %. Vad kostar kortet efter '
            'höjningen?'),
        s=facit([
            li('Efter höjningen kostar kortet 115 % av det gamla priset', mt(r'1+0{,}15=1{,}15')),
            li('Multiplicera det gamla priset med förändringsfaktorn', mt(r'400\cdot1{,}15=460\ \text{kr}')),
        ], '460 kr'),
        ledtrad=p('Hur många procent av det gamla priset kostar kortet efter höjningen?'))


def u_3_446(g):
    har(g, 'En jacka kostar 250 kr och sänks med 12 %.')
    lika(Fr(250) * Fr(88, 100), 220)
    return dict(
        t=p('Ett par hörlurar kostar 250 kr. Priset sänks med 12 %. Vad kostar hörlurarna efter sänkningen?'),
        s=facit([
            li('Efter sänkningen återstår 88 % av priset', mt(r'1-0{,}12=0{,}88')),
            li('Multiplicera det gamla priset med förändringsfaktorn', mt(r'250\cdot0{,}88=220\ \text{kr}')),
        ], '220 kr'),
        ledtrad=p('Hur många procent av det gamla priset återstår när priset sänks med 12 %?'))


def u_3_447(g):
    har(g, 'Ett pris sänks från 500 kr till 425 kr.')
    lika(Fr(500 - 425, 500), Fr(15, 100))
    return dict(
        t=p('Ett par skor kostade 500 kr. Nu säljs de för 425 kr. Hur många procent har priset sänkts?'),
        s=facit([
            li('Sänkningen i kronor', mt(r'500-425=75\ \text{kr}')),
            li('Jämför sänkningen med det gamla priset, 500 kr',
               mt(r'\frac{75}{500}=0{,}15=15\ \%')),
        ], '15 %'),
        ledtrad=p('Hur många kronor har priset sänkts? Jämför med vad skorna kostade från början.'))


def u_3_69(g):
    har(g, 'Ett pris sänks från 640 kr till 544 kr.')
    lika(Fr(640 - 544, 640), Fr(15, 100))
    return dict(
        t=p('Ett par jeans kostar 640 kr. På rean sänks priset till 544 kr. Hur stor är sänkningen i procent?'),
        s=facit([
            li('Sänkningen i kronor', mt(r'640-544=96\ \text{kr}')),
            li('Jämför sänkningen med ordinarie pris, 640 kr', mt(r'\frac{96}{640}=0{,}15=15\ \%')),
        ], '15 %'),
        ledtrad=p('Beräkna först sänkningen i kronor och jämför den med ordinarie pris, 640 kr.'))


# ------------------------------------------------------------------ ökning och minskning i antal
def u_3_449(g):
    har(g, 'Ett antal ökar från 60 till 75.')
    lika(Fr(75 - 60, 60), Fr(25, 100))
    return dict(
        t=p('En skolkör hade 60 medlemmar i höstas. Nu är de 75. Hur många procent har antalet medlemmar ökat?'),
        s=facit([
            li('Ökningen i antal medlemmar', mt(r'75-60=15')),
            li('Jämför ökningen med antalet i höstas, 60', mt(r'\frac{15}{60}=0{,}25=25\ \%')),
        ], '25 %'),
        ledtrad=p('Hur många nya medlemmar har kören fått? Jämför med hur många de var i höstas.'))


def u_3_450(g):
    har(g, 'Ett antal minskar från 80 till 60.')
    lika(Fr(80 - 60, 80), Fr(25, 100))
    return dict(
        t=p('Förra säsongen gjorde ett innebandylag 80 mål. I år gjorde laget 60 mål. Hur många procent färre mål '
            'gjorde laget i år?'),
        s=facit([
            li('Minskningen i antal mål', mt(r'80-60=20')),
            li('Jämför minskningen med antalet mål förra säsongen, 80', mt(r'\frac{20}{80}=0{,}25=25\ \%')),
            li('Kontroll', p('Om man i stället delar med 60 får man ungefär 33 %. Det är fel, eftersom jämförelsen '
                             'ska göras med det man utgår från, förra säsongen.')),
        ], '25 %'),
        ledtrad=p('Med vilket antal mål ska minskningen jämföras: förra säsongens eller årets?'))


def u_3_200(g):
    har(g, 'En klass har 32 elever. 75 % är närvarande. Hur många elever är det?')
    return dict(t=p('En klass har 32 elever. En dag är 75 % av eleverna närvarande. Hur många elever är närvarande?'))


# ------------------------------------------------------------------ procentenheter
def u_3_235(g):
    har(g, 'Andelen ökar från 30 % till 38 %.')
    return dict(
        t=p('Andelen elever som cyklar till skolan ökar från 30 % till 38 %. Hur många procentenheter är ökningen?'),
        s=facit([
            li('Ökningen i procentenheter är skillnaden mellan andelarna', mt(r'38-30=8')),
        ], '8 procentenheter'))


def u_3_236(g):
    har(g, 'Andelen minskar från 52 % till 39 %.')
    return dict(
        t=p('Andelen hushåll som har en fast telefon minskar under några år från 52 % till 39 %. Hur många '
            'procentenheter är minskningen?'),
        s=facit([
            li('Minskningen i procentenheter är skillnaden mellan andelarna', mt(r'52-39=13')),
        ], '13 procentenheter'))


def u_3_237(g):
    har(g, 'En andel ökar från 40 % till 50 %.')
    lika(Fr(10, 40), Fr(25, 100))
    return dict(
        t=p('Andelen ekologiska varor i en butik ökar från 40 % till 50 %. Med hur många procent har andelen ökat?'),
        s=facit([
            li('Ökningen är 10 procentenheter', mt(r'50-40=10')),
            li('Jämför ökningen med den ursprungliga andelen, 40 %', mt(r'\frac{10}{40}=0{,}25=25\ \%'),
               p('Andelen har ökat med 10 procentenheter, vilket är 25 %.')),
        ], '25 %'),
        ledtrad=p('Ökningen är 10 procentenheter. Hur stor del av den ursprungliga andelen, 40 %, är det?'))


def u_3_239(g):
    har(g, 'En andel sjunker från 25 % till 20 %.')
    lika(Fr(5, 25), Fr(20, 100))
    return dict(
        t=p('Bland nya bilar i en kommun sjunker andelen med dieselmotor från 25 % till 20 %. Med hur många procent '
            'har andelen minskat?'),
        s=facit([
            li('Minskningen är 5 procentenheter', mt(r'25-20=5')),
            li('Jämför minskningen med den ursprungliga andelen, 25 %', mt(r'\frac{5}{25}=0{,}20=20\ \%'),
               p('Andelen har minskat med 5 procentenheter, vilket är 20 %.')),
        ], '20 %'),
        ledtrad=p('Minskningen är 5 procentenheter. Hur stor del av den ursprungliga andelen, 25 %, är det?'))


# ------------------------------------------------------------------ provvarianter: skatt (uppgift 22)
def u_3_548(g):
    har(g, 'En månadslön är 28 000 kr före skatt. Efter skatt betalas 21 560 kr ut.')
    lika(Fr(28000) * Fr(77, 100), 21560)
    return dict(
        t=p('Jonna har 28 000 kr i månadslön före skatt. Hon betalar 23 % i skatt. Hur mycket får hon ut efter '
            'skatt?'),
        s=facit([
            li('Efter skatten är dragen återstår 77 % av lönen', mt(r'100\ \%-23\ \%=77\ \%')),
            li('Beräkna 77 % av lönen före skatt', mt(r'0{,}77\cdot28\,000=21\,560\ \text{kr}')),
            li('Kontroll', p('Skatten är 28 000 − 21 560 = 6 440 kr, och 6 440/28 000 = 0,23 = 23 %.')),
        ], '21 560 kr'),
        ledtrad=p('Hur många procent av lönen blir kvar när skatten är dragen?'),
        rättSvar=21560, tolerans=1e-09, svarEnhet='kr', svarFormat='numeriskt', svarstyp='numeriskt')


def u_3_549(g):
    har(g, 'En månadslön är 32 000 kr före skatt. Efter skatt betalas 24 000 kr ut.')
    lika(Fr(24000) / Fr(75, 100), 32000)
    return dict(
        t=p('Efter skatt får Omar ut 24 000 kr i månaden. Skatten är 25 % av lönen före skatt. Hur stor är hans '
            'lön före skatt?'),
        s=facit([
            li('24 000 kr är det som återstår, alltså 75 % av lönen före skatt', mt(r'100\ \%-25\ \%=75\ \%')),
            li(r'Räkna baklänges: lönen \(x\) gånger 0,75 ska bli 24 000 kr',
               al(r'0{,}75\cdot x=24\,000', r'x=\frac{24\,000}{0{,}75}=32\,000\ \text{kr}')),
            li('Kontroll', p('25 % av 32 000 kr är 8 000 kr, och 32 000 − 8 000 = 24 000 kr.')),
        ], '32 000 kr'),
        ledtrad=p('Hur många procent av lönen före skatt är de 24 000 kr som Omar får ut?'),
        rättSvar=32000, tolerans=1e-09, svarEnhet='kr', svarFormat='numeriskt', svarstyp='numeriskt')


# ------------------------------------------------------------------ provvarianter: avdrag (uppgift 24)
def u_3_551(g):
    har(g, 'Priset för ett nytt kök är 80 000 kr. Av detta är 20 000 kr arbetskostnad.')
    lika(Fr(30, 100) * 20000, 6000)
    lika(Fr(6000, 80000), Fr(75, 1000))
    return dict(
        t=p('Ett nytt kök kostar 80 000 kr, varav 20 000 kr är arbetskostnad. Familjen Berg får ett avdrag på 30 % '
            'av arbetskostnaden. Med hur många procent blir hela köket billigare tack vare avdraget?'),
        s=facit([
            li('Avdraget är 30 % av arbetskostnaden', mt(r'0{,}30\cdot20\,000=6\,000\ \text{kr}')),
            li('Jämför avdraget med hela priset, 80 000 kr', mt(r'\frac{6\,000}{80\,000}=0{,}075=7{,}5\ \%'),
               p('Avdraget är 30 % av arbetskostnaden men bara 7,5 % av hela priset, eftersom arbetet är en liten '
                 'del av kostnaden.')),
        ], '7,5 %'),
        ledtrad=p('Hur många kronor är avdraget? Jämför sedan med hela priset, inte med arbetskostnaden.'),
        rättSvar=7.5, tolerans=0.05, svarEnhet='%', svarFormat='numeriskt', svarstyp='numeriskt')


def u_3_552(g):
    har(g, 'Priset för en renovering är 65 000 kr. Av detta är 15 000 kr arbetskostnad.')
    lika(Fr(65000 - 62000) / Fr(20, 100), 15000)
    return dict(
        t=p('Lina bytte fönster i sitt radhus. Hon fick ett avdrag på 20 % av arbetskostnaden och betalade då '
            '62 000 kr. Utan avdraget hade fönsterbytet kostat 65 000 kr. Hur stor var arbetskostnaden?'),
        s=facit([
            li('Avdraget i kronor är skillnaden mellan priserna', mt(r'65\,000-62\,000=3\,000\ \text{kr}')),
            li(r'3 000 kr är 20 % av arbetskostnaden \(x\)',
               al(r'0{,}20\cdot x=3\,000', r'x=\frac{3\,000}{0{,}20}=15\,000\ \text{kr}')),
            li('Kontroll', p('20 % av 15 000 kr är 3 000 kr, och 65 000 − 3 000 = 62 000 kr.')),
        ], '15 000 kr'),
        ledtrad=p('Hur många kronor var avdraget? Det beloppet är 20 % av arbetskostnaden.'),
        rättSvar=15000, tolerans=1e-09, svarEnhet='kr', svarFormat='numeriskt', svarstyp='numeriskt')


ANDRINGAR = {
    '3.79': u_3_79, '3.445': u_3_445, '3.446': u_3_446, '3.447': u_3_447, '3.69': u_3_69,
    '3.449': u_3_449, '3.450': u_3_450, '3.200': u_3_200,
    '3.235': u_3_235, '3.236': u_3_236, '3.237': u_3_237, '3.239': u_3_239,
    '3.548': u_3_548, '3.549': u_3_549, '3.551': u_3_551, '3.552': u_3_552,
}


def span(src, uid):
    nyckel = f'"id": "{uid}"'
    assert src.count(nyckel) == 1, uid
    start = src.rindex('{', 0, src.index(nyckel))
    _, slut = json.JSONDecoder().raw_decode(src, start)
    return start, slut


def hart_mellanslag(v):
    """Tusentalsavgränsare i löptext blir hårt mellanslag (2 400 bryts inte på mobilen). Taggar rörs inte."""
    if isinstance(v, str):
        delar = re.split(r'(<[^>]*>)', v)
        return ''.join(d if d.startswith('<') else re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', d) for d in delar)
    return v


def ny_uppgift(gammal, fn):
    andr = {k: (hart_mellanslag(v) if k in ('t', 's', 'ledtrad') else v) for k, v in fn(gammal).items()}
    q = dict(gammal)
    q.update(andr)
    q['ändrad'] = MARKERING
    return q


def main():
    src = (HERE.parent / FIL).read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    antal = 0
    for uid, fn in ANDRINGAR.items():
        g = finns[uid]
        assert g['omr'] == 'procent' and not g.get('spelDelar'), uid
        if g.get('ändrad') == MARKERING:
            continue  # redan körd
        q = ny_uppgift(g, fn)
        a, b = span(src, uid)
        indrag = src[src.rindex('\n', 0, a) + 1:a]
        src = src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]
        antal += 1
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    for q0, q1 in zip(bank, ut):
        if q0['id'] not in ANDRINGAR:
            assert q0 == q1, q0['id']
    print(f'{len(ANDRINGAR)} uppgifter, {antal} ändrade')
    if '--skriv' in sys.argv:
        with open(HERE.parent / FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL)


if __name__ == '__main__':
    main()
