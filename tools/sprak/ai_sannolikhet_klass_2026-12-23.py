"""Logistisk regression 4.132–4.139 och 4.142–4.149 skrivs om (språkgranskning 2026-12-23).

De sexton uppgifterna var byggda på två mallar (”En modell uppskattar sannolikheten för att … till 82 %. Modellen väljer
klass 1 om …”, ”Sannolikheter för 3 mejl i ordning: … Facit i samma ordning: …”). Nu har varje uppgift en egen avsändare
(spamfilter, väderapp, reseapp …). Klasserna får namn som i lärarens presentation, ”elakartad” (1) och ”godartad” (0), och
jämförelsen står i en liten tabell med en kolumn för det verkliga svaret. Facit och ledtrådar skrivs om. Svaren
(rättSvar) ändras inte; skriptet räknar om dem ur tabellerna och stoppar om något inte stämmer. Idempotent.
"""
import json
import os
import sys

BANK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'uppgifterai.js')


def facit(steg, svar):
    li = ''.join(f'<li><p class="facit-rubrik">{r}</p><p>{t}</p></li>' for r, t in steg)
    return (f'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">{li}</ol>'
            f'<p class="facit-svar"><strong>Svar:</strong> {svar}.</p></div>')


# id: (sammanhang, sannolikhet som text, värde, gräns, klass 1, klass 0, fråga, ledtråd)
KLASS = {
    '4.132': ('Ett spamfilter räknar ut att sannolikheten för att ett mejl är spam är 82 %.', '82 %', 82, 50,
              'spam', 'inte spam', 'Vilket svar ger filtret?', 'Ligger 82 % över eller under gränsen?'),
    '4.133': ('En väderapp räknar ut att sannolikheten för regn i morgon är 24 %.', '24 %', 24, 50,
              'regn', 'uppehåll', 'Vad visar appen?', 'Jämför 24 % med gränsen.'),
    '4.134': ('En sportapp ger sannolikheten 50 % för att hemmalaget vinner kvällens match.', '50 %', 50, 50,
              'vinst', 'inte vinst', 'Vad tippar appen?', 'Räcker det att sannolikheten är lika stor som gränsen?'),
    '4.135': ('En reseapp räknar ut att sannolikheten för att bussen blir försenad är 51 %.', '51 %', 51, 50,
              'försenad', 'i tid', 'Vilket svar ger appen?', 'Ligger 51 % över eller under gränsen?'),
    '4.136': ('En bildtjänst bedömer att sannolikheten för att en bild visar en katt är 49 %.', '49 %', 49, 50,
              'katt', 'inte katt', 'Vilket svar ger tjänsten?', 'Jämför 49 % med gränsen.'),
    '4.137': ('En webbutiks modell räknar ut att sannolikheten för att ett paket kommer fram i tid är 0,7.', '0,7', 0.7, 0.5,
              'i tid', 'försenat', 'Vilket svar ger modellen?', 'Gränsen 0,5 är samma sak som 50 %.'),
    '4.138': ('En klädbutiks modell räknar ut att sannolikheten för att en ny kund handlar igen är 0,45.', '0,45', 0.45, 0.5,
              'handlar igen', 'handlar inte igen', 'Vilket svar ger modellen?', 'Vilket tal är störst, 0,45 eller 0,5?'),
    '4.139': ('En odlingsapp räknar ut att sannolikheten för att ett frö gror är 0,5.', '0,5', 0.5, 0.5,
              'gror', 'gror inte', 'Vilket svar ger appen?', 'Räcker det att sannolikheten är lika stor som gränsen?'),
}


def tal(x):
    return f'{x:g}'.replace('.', ',')


def klassuppgift(id_, u):
    sam, sann, v, g, k1, k0, fraga, led = KLASS[id_]
    gtxt = f'{g} %' if g > 1 else tal(g)
    u['t'] = (f'<p>{sam} Är sannolikheten högre än {gtxt} blir svaret ”{k1}” (1), annars ”{k0}” (0).</p>'
              f'<p>{fraga}</p>')
    klass = 1 if v > g else 0
    assert u['rättSvar'] == klass, id_
    if v > g:
        jmf = f'{sann} är högre än {gtxt}.'
    elif v == g:
        jmf = f'{sann} är lika med gränsen. Svaret blir ”{k1}” bara om sannolikheten är högre.'
    else:
        jmf = f'{sann} är lägre än {gtxt}.'
    u['s'] = facit([(f'Jämför med gränsen {gtxt}', jmf)], f'{klass} (”{k1 if klass else k0}”)')
    u['ledtrad'] = f'<p>{led}</p>'
    u['kgInstruktion'] = 'Svara med 1 eller 0.'


# id: (inledning, sak, kolumnrubrik för sannolikheten, rad för verkligheten, sannolikheter, verkligt, fråga,
#      vad som räknas, ledtråd)
JMF = {
    '4.142': ('Ett spamfilter svarar ”spam” när sannolikheten för spam är över 50 %. Tabellen visar tre mejl.',
              'Mejl', 'Sannolikhet (%)', 'Är spam', [80, 20, 90], ['ja', 'nej', 'ja'],
              'Hur många av filtrets svar är rätt?', 'ratt', 'Räkna både rätt ”spam” och rätt ”inte spam”.'),
    '4.143': ('En app svarar ”katt” när sannolikheten för att bilden visar en katt är över 50 %. Tabellen visar tre bilder.',
              'Bild', 'Sannolikhet (%)', 'Visar en katt', [10, 70, 30], ['nej', 'nej', 'nej'],
              'Hur många av appens svar är fel?', 'fel', 'Ingen av bilderna visar en katt. När svarar appen ändå ”katt”?'),
    '4.144': ('En app svarar ”hund” när sannolikheten för att bilden visar en hund är över 50 %. Tabellen visar fyra bilder.',
              'Bild', 'Sannolikhet (%)', 'Visar en hund', [50, 60, 20, 80], ['ja', 'ja', 'nej', 'nej'],
              'Hur många av appens svar är rätt?', 'ratt', 'Vad svarar appen för bilden med exakt 50 %?'),
    '4.145': ('Ett spamfilter svarar ”spam” när sannolikheten för spam är över 50 %. Tabellen visar fyra mejl.',
              'Mejl', 'Sannolikhet (%)', 'Är spam', [40, 65, 75, 30], ['ja', 'ja', 'ja', 'ja'],
              'Hur många av spammejlen missar filtret?', 'fn', 'Alla fyra är spam. Vilka mejl släpper filtret igenom?'),
    '4.146': ('En trafikkamera svarar ”cykel” när sannolikheten för att bilden visar en cykel är över 50 %. '
              'Tabellen visar fyra bilder.',
              'Bild', 'Sannolikhet (%)', 'Visar en cykel', [95, 51, 50, 5], ['nej', 'nej', 'ja', 'nej'],
              'Hur många gånger svarar kameran ”cykel” fast det inte finns någon cykel på bilden?', 'fp',
              'Börja med bilderna där kameran svarar ”cykel”.'),
    '4.147': ('En app för sportbilder svarar ”boll” när sannolikheten för att bilden visar en boll är över 50 %. '
              'Tabellen visar fyra bilder.',
              'Bild', 'Sannolikhet (%)', 'Visar en boll', [70, 80, 30, 55], ['ja', 'nej', 'nej', 'ja'],
              'Hur många gånger svarar appen ”boll” när det verkligen finns en boll på bilden?', 'tp',
              'Titta först på bilderna som verkligen visar en boll.'),
    '4.148': ('Ett spamfilter svarar ”spam” när sannolikheten för spam är över 50 %. Tabellen visar fem mejl.',
              'Mejl', 'Sannolikhet (%)', 'Är spam', [80, 40, 50, 90, 25], ['ja', 'nej', 'nej', 'ja', 'ja'],
              'Hur stor är filtrets träffsäkerhet?', 'acc',
              'Träffsäkerheten är andelen rätta svar av alla svar.'),
    '4.149': ('En parkeringsapp svarar ”bil” när sannolikheten för att en ruta i kamerabilden visar en bil är över 50 %. '
              'Tabellen visar fem rutor.',
              'Ruta', 'Sannolikhet (%)', 'Visar en bil', [10, 90, 70, 20, 60], ['ja', 'nej', 'ja', 'nej', 'ja'],
              'Hur stor är appens träffsäkerhet?', 'acc',
              'Träffsäkerheten är andelen rätta svar av alla svar.'),
}


def jmfuppgift(id_, u):
    intro, sak, kol, rad, p, verk, fraga, typ, led = JMF[id_]
    ord_ = intro.split('”')[1]
    n = len(p)
    rader = ''.join(f'<tr><td>{i + 1}</td><td>{x}</td><td>{y}</td></tr>' for i, (x, y) in enumerate(zip(p, verk)))
    th = '<th scope="col" style="white-space:nowrap">'  # Kunskapsgymmet bryter annars ”Nr” mitt i ordet på mobil.
    tabell = (f'<table class="data"><thead><tr>{th}Nr</th><th scope="col">{kol}</th>'
              f'<th scope="col">{rad}</th></tr></thead><tbody>{rader}</tbody></table>')
    u['t'] = f'<p>{intro}</p>{tabell}<p>{fraga}</p>'
    svar = ['ja' if x > 50 else 'nej' for x in p]
    ratt = [i + 1 for i in range(n) if svar[i] == verk[i]]
    fel = [i + 1 for i in range(n) if svar[i] != verk[i]]
    fn = [i + 1 for i in range(n) if svar[i] == 'nej' and verk[i] == 'ja']
    fp = [i + 1 for i in range(n) if svar[i] == 'ja' and verk[i] == 'nej']
    tp = [i + 1 for i in range(n) if svar[i] == 'ja' and verk[i] == 'ja']
    sm = sak.lower()

    def lista(ix):
        if not ix:
            return 'inget'
        s = [str(i) for i in ix]
        return s[0] if len(s) == 1 else ', '.join(s[:-1]) + ' och ' + s[-1]

    svarsrad = ', '.join(f'{x} % → ”{ord_}”' if x > 50 else f'{x} % → inte ”{ord_}”' for x in p)
    steg = [(f'Svaren med gränsen 50 % (bara högre än 50 % ger ”{ord_}”)', svarsrad + '.')]
    if typ == 'ratt':
        v, txt = len(ratt), f'Svaret stämmer för {sm} {lista(ratt)}.'
    elif typ == 'fel':
        v, txt = len(fel), f'Svaret är fel för {sm} {lista(fel)}.'
    elif typ == 'fn':
        v, txt = len(fn), f'Filtret svarar inte ”spam” för {sm} {lista(fn)}, fast de är spam.'
    elif typ == 'fp':
        v, txt = len(fp), f'Kameran svarar ”cykel” för {sm} {lista(fp)}, men där finns ingen cykel.'
    elif typ == 'tp':
        v, txt = len(tp), f'Både appen och verkligheten säger ”boll” för {sm} {lista(tp)}.'
    else:
        v = round(100 * len(ratt) / n)
        txt = f'Svaret stämmer för {sm} {lista(ratt)}: {len(ratt)} av {n} rätt. {len(ratt)}/{n} = {v} %.'
    steg.append(('Jämför med den sista kolumnen i tabellen', txt))
    assert u['rättSvar'] == v, (id_, u['rättSvar'], v)
    u['s'] = facit(steg, f'{v} %' if typ == 'acc' else str(v))
    if typ == 'acc':
        u['kgInstruktion'] = 'Svara i procent.'
    u['ledtrad'] = f'<p>{led}</p>'


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    U = {u['id']: u for u in bank}
    for id_ in KLASS:
        klassuppgift(id_, U[id_])
    for id_ in JMF:
        jmfuppgift(id_, U[id_])
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    print(f'{len(KLASS) + len(JMF)} uppgifter. Ändrad: {ut != src}')
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
