"""Ma3c kapitel 2 före derivata_exponential: inget talet e och inga naturliga logaritmer (2026-12-17).

Uppföljning av användarbeslutet 2026-12-17 (”talet e har vi heller inte gått igenom vid detta skede”), se
agent/MA3C_FORKUNSKAPER_2026-12-17.md. Ordningen i kapitel 2 är andringskvoter, begreppet_derivata,
numerisk_derivering, derivatans_definition, deriveringsregler, derivata_polynom, derivata_potens, tangenter,
derivata_exponential, talet_e, naturliga_logaritmer, derivata_a_x och exp_tillampningar.

Flyttas oförändrade till det område där innehållet gås igenom (nivån behålls):
- 2.113 (tangent till e^x) och 2.323 (för vilket a sammanfaller a^x och derivatan: definitionen av e) till talet_e.
  2.323 får en lösning med glidare i stället för ln a = 1, eftersom talet_e kommer före naturliga_logaritmer.
- 2.118, 2.209 och 2.255 (tangenter till 2^x, 3^x och 4^x med a^x ln a) till derivata_a_x.
- 2.1254 (två bakterieodlingar med e och ln) till exp_tillampningar.

Skrivs om i numerisk_derivering, där det digitala verktyget deriverar: e^(kx) blir a^x (till exempel 1,08^t för
8 % tillväxt), lösningarna läser derivatan i verktyget i stället för att använda deriveringsregler och ln, och svaren
räknas om här: 2.321, 2.332, 2.333, 2.346, 2.363, 2.373, 2.713, 2.1278, 2.1306, 2.1847 och 2.1850.

  python -X utf8 tools/mato1-kap2-forkunskaper-2026-12-17.py [--skriv]
"""
import json
import math
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FLYTT = {'2.113': ('talet_e', 'Tangenter och lutning för e^kx'), '2.323': ('talet_e', 'Talet e i grafer och modeller'),
         '2.118': ('derivata_a_x', 'Derivera a^x'), '2.209': ('derivata_a_x', 'Derivera a^x'), '2.255': ('derivata_a_x', 'Derivera a^x'),
         '2.1254': ('exp_tillampningar', 'Derivata i exponentialmodeller')}


def sv(x, d):
    s = f'{x:.{d}f}'.replace('.', '{,}').replace('-', '-')
    return s


def txt(x, d):
    return f'{x:.{d}f}'.replace('.', ',').replace('-', '−')


def nd(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def nollst(g, a, b):
    for _ in range(200):
        m = (a + b) / 2
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


VERKTYG = r'<p>Med kommandot Derivata(f) ritar verktyget derivatans graf, och \(f^{\prime}(a)\) ger derivatans värde direkt.</p>'


def omskrivningar():
    R = {}
    # 2.321: P(t)=1200*1,08^t, när är P'(t)=150?
    P = lambda t: 1200 * 1.08 ** t
    t321 = math.log(150 / (1200 * math.log(1.08))) / math.log(1.08)
    assert abs(nd(P, t321) - 150) < 1e-5
    R['2.321'] = dict(
        t=r'<p>Antalet individer i en population beskrivs av \(P(t)=1200\cdot1{,}08^t\), där \(t\) är tiden i år.</p><p>Bestäm när tillväxthastigheten är 150 individer per år.</p>',
        s=(r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">Tillväxthastigheten är derivatan \(P^{\prime}(t)\)</p><p>Skriv in \(P(t)=1200\cdot1{,}08^t\) i verktyget och låt det rita derivatans graf med kommandot Derivata(P).</p></li>'
           r'<li><p class="facit-rubrik">Lös \(P^{\prime}(t)=150\) grafiskt</p><p>Rita också linjen \(y=150\) och använd Skärning. Skärningspunkten ligger där \(t\approx' + sv(t321, 2) + r'\).</p></li>'
           r'<li><p class="facit-rubrik">Tolkning</p><p>Efter drygt 6 år ökar populationen med 150 individer per år.</p></li>'
           r'</ol><p class="facit-svar"><strong>Svar:</strong> ' + txt(t321, 1) + ' år</p></div>'),
        ledtrad=r'<p>Tillväxthastigheten är \(P^{\prime}(t)\). Låt verktyget rita derivatans graf och bestäm var den är 150.</p>',
        rättSvar=t321)
    # 2.332: bara verktygets utskrift med ln tas bort
    R['2.332'] = dict(byt=[('s', r'<p>GeoGebra ger</p><div class="facit-matte">\[f^{\prime}(x)=3^{x} \ln{\left(3 \right)}\].</div>', VERKTYG)])
    assert abs(nd(lambda x: 3 ** x, 1) - 3.296) < 5e-4
    # 2.333: e^(2x/5) -> 1,5^x
    v333 = nd(lambda x: 1.5 ** x, 3)
    R['2.333'] = dict(byt=[('t', r'f(x)=e^{\frac{2 x}{5}}', r'f(x)=1{,}5^{x}'),
                           ('s', r'<p>GeoGebra ger</p><div class="facit-matte">\[f^{\prime}(x)=\frac{2 e^{\frac{2 x}{5}}}{5}\].</div>', VERKTYG),
                           ('s', r'f^{\prime}(3)\approx 1{,}328', r'f^{\prime}(3)\approx ' + sv(v333, 3))])
    # 2.346: f''(2) för 3^x med verktyget
    v346 = 9 * math.log(3) ** 2
    R['2.346'] = dict(
        s=(r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">Låt verktyget derivera två gånger: \(f^{\prime\prime}(2)\)</p><p>Skriv in \(f(x)=3^x\) och sedan \(f^{\prime\prime}(2)\). Verktyget ger \(f^{\prime\prime}(2)\approx' + sv(v346, 4) + r'\).</p></li>'
           r'<li><p class="facit-rubrik">Avrunda först i sista ledet</p><div class="facit-matte">\[f^{\prime\prime}(2)\approx' + sv(v346, 1) + r'\]</div><p>10,8 vore att stryka decimaler, inte att avrunda.</p></li>'
           r'</ol><p class="facit-svar"><strong>Svar:</strong> 10,9</p></div>'),
        rättSvar=v346)
    # 2.363: f(x)=-x+1,4^x på [-2, 5]
    f = lambda x: -x + 1.4 ** x
    x0 = nollst(lambda x: nd(f, x), 0, 5)
    R['2.363'] = dict(
        t=r'<p>För funktionen \(f\) gäller att \(f(x)=-x+1{,}4^{x}\). Bestäm funktionens största och minsta värde i intervallet \(-2\le x\le 5\).</p>',
        s=(r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">Derivatans nollställe: \(f^{\prime}(x)=0\)</p><p>Rita derivatans graf i verktyget. Den skär x-axeln en gång, där \(x\approx' + sv(x0, 2) + r'\). Där har grafen en minimipunkt.</p></li>'
           r'<li><p class="facit-rubrik">Jämför med ändpunkterna \(x=-2\) och \(x=5\)</p><div class="facit-matte">\[\begin{aligned}f(-2)&\approx' + sv(f(-2), 3) + r'\\f(' + sv(x0, 2) + r')&\approx' + sv(f(x0), 3) + r'\\f(5)&\approx' + sv(f(5), 3) + r'\end{aligned}\]</div></li>'
           r'</ol><p class="facit-svar"><strong>Svar:</strong> Största värdet är ' + txt(f(-2), 2) + r' (för \(x=-2\)) och minsta värdet är ' + txt(f(x0), 2) + r' (för \(x\approx' + sv(x0, 2) + r'\)).</p></div>'))
    # 2.373: f(x)=-2x+1,28^x på [-2, 8]
    g = lambda x: -2 * x + 1.28 ** x
    assert all(nd(g, -2 + i * 0.01) < 0 for i in range(1001))
    R['2.373'] = dict(
        t=r'<p>Funktionen \(f(x)=-2x+1{,}28^{x}\) undersöks i intervallet \(-2\le x\le 8\). Vilka maximi- och minimipunkter har grafen där, och vilket är funktionens största och minsta värde i intervallet?</p>',
        s=(r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">Derivatans tecken: \(f^{\prime}(x)\lt0\) i hela intervallet</p><p>Rita derivatans graf i verktyget. Den ligger under x-axeln i hela intervallet, till exempel är \(f^{\prime}(8)\approx' + sv(nd(g, 8), 2) + r'\). Funktionen är avtagande och har inga maximi- eller minimipunkter där.</p></li>'
           r'<li><p class="facit-rubrik">Största och minsta värdet finns i ändpunkterna</p><div class="facit-matte">\[f(-2)\approx' + sv(g(-2), 3) + r'\qquad f(8)\approx' + sv(g(8), 3) + r'\]</div></li>'
           r'</ol><p class="facit-svar"><strong>Svar:</strong> Grafen har inga maximi- eller minimipunkter i intervallet. Största värdet är ' + txt(g(-2), 2) + ' och minsta värdet är ' + txt(g(8), 2) + '.</p></div>'),
        ledtrad=r'<p>Rita derivatans graf i verktyget. Byter derivatan tecken i intervallet? Om inte ligger största och minsta värdet i ändpunkterna.</p>')
    # 2.713: 3^x-2x
    h = lambda x: 3 ** x - 2 * x
    x713 = math.log(2 / math.log(3)) / math.log(3)
    R['2.713'] = dict(
        t=r'<p>Derivatan till \(f(x)=3^x-2x\) är noll för ett enda \(x\). Bestäm det \(x\)-värdet med två decimaler.</p>',
        s=(r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">Rita derivatans graf: Derivata(f)</p><p>Skriv in \(f(x)=3^x-2x\) i verktyget. Derivatans graf skär x-axeln en gång.</p></li>'
           r'<li><p class="facit-rubrik">Nollstället till \(f^{\prime}(x)\)</p><div class="facit-matte">\[x\approx' + sv(x713, 3) + r'\]</div></li>'
           r'<li><p class="facit-rubrik">Avrunda till två decimaler</p><div class="facit-matte">\[x\approx' + sv(x713, 2) + r'\]</div></li>'
           r'</ol><p class="facit-svar"><strong>Svar:</strong> ' + txt(x713, 2) + '</p></div>'),
        rättSvar=round(x713, 2))
    # 2.1278: minimipunkt till 2^x-3x
    m = lambda x: 2 ** x - 3 * x
    x1278 = math.log(3 / math.log(2)) / math.log(2)
    p = f'({txt(x1278, 2)}; {txt(m(x1278), 2)})'
    R['2.1278'] = dict(
        t=r'<p>Bestäm minimipunkten till \(f(x)=2^x-3x\).</p>',
        s=(r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">Rita grafen och använd verktygets funktion för extrempunkter</p><p>Verktyget ger minimipunkten \((' + sv(x1278, 2) + r';\ ' + sv(m(x1278), 2) + r')\).</p></li>'
           r'<li><p class="facit-rubrik">Kontrollera att \(f^{\prime}(x)=0\) där</p><p>Verktyget ger \(f^{\prime}(' + sv(x1278, 2) + r')\approx0\), så tangenten är horisontell i punkten.</p></li>'
           r'</ol><p class="facit-svar"><strong>Svar:</strong> Minimipunkten är cirka \((' + sv(x1278, 2) + r';\ ' + sv(m(x1278), 2) + r')\).</p></div>'),
        rättSvar=[round(x1278, 2), round(m(x1278), 2)], _koll=p)
    # 2.1306: c(t)=50*0,82^t
    c = lambda t: 50 * 0.82 ** t
    v1306 = 50 * 0.82 ** 5 * math.log(0.82)
    kvot = (c(5.01) - c(4.99)) / 0.02
    R['2.1306'] = dict(
        t=r'<p>Koncentrationen av ett läkemedel i blodet är \(c(t)=50\cdot0{,}82^t\) mg/l, där \(t\) är tiden i timmar efter injektionen.</p><p>Bestäm \(c^{\prime}(5)\) med GeoGebra.</p>',
        s=(r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">Låt verktyget beräkna derivatan i \(t=5\)</p><p>Skriv in \(c(t)=50\cdot0{,}82^t\) och beräkna \(c^{\prime}(5)\).</p><div class="facit-matte">\[c^{\prime}(5)\approx' + sv(v1306, 2) + r'\]</div></li>'
           r'<li><p class="facit-rubrik">Kontroll med en ändringskvot: \(\dfrac{c(5{,}01)-c(4{,}99)}{0{,}02}\)</p><div class="facit-matte">\[\frac{c(5{,}01)-c(4{,}99)}{0{,}02}\approx' + sv(kvot, 2) + r'\]</div></li>'
           r'<li><p class="facit-rubrik">Tolka</p><p>Fem timmar efter injektionen minskar koncentrationen med cirka 3,7 mg/l per timme.</p></li>'
           r'</ol><p class="facit-svar"><strong>Svar:</strong> \(c^{\prime}(5)\approx' + sv(v1306, 2) + r'\).</p></div>'),
        rättSvar=v1306)
    # 2.1847: P(t)=2000*1,03^t
    Pp = lambda t: 2000 * 1.03 ** t
    v1847 = 2000 * 1.03 ** 10 * math.log(1.03)
    R['2.1847'] = dict(
        byt=[('t', r'\(P(t)=2\,000\cdot e^{0{,}03t}\)', r'\(P(t)=2\,000\cdot1{,}03^t\)'),
             ('s', r'P^{\prime}(10)\approx81{,}0', r'P^{\prime}(10)\approx' + sv(v1847, 1)),
             ('s', 'ökar antalet invånare med cirka 81 per år', f'ökar antalet invånare med cirka {round(v1847)} per år'),
             ('s', r'\(P^{\prime}(10)\approx81\) invånare per år', r'\(P^{\prime}(10)\approx' + str(round(v1847)) + r'\) invånare per år')],
        rättSvar=v1847)
    # 2.1850: tangent till 1,5^x i x=2 skär x-axeln
    q = lambda x: 1.5 ** x
    k2 = q(2) * math.log(1.5)
    x1850 = 2 - 1 / math.log(1.5)
    R['2.1850'] = dict(
        t=r'<p>Bestäm var tangenten till \(f(x)=1{,}5^x\) i punkten där \(x=2\) skär \(x\)-axeln. Använd räknare eller digitalt verktyg.</p>',
        s=(r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">Derivatan i en punkt med digitalt verktyg: \(f^{\prime}(a)\)</p><div class="facit-matte">\[\begin{aligned}&f(2)=1{,}5^2=2{,}25\\&f^{\prime}(2)\approx' + sv(k2, 3) + r'\end{aligned}\]</div></li>'
           r'<li><p class="facit-rubrik">Derivatan är tangentens lutning: \(f^{\prime}(a)=k=\dfrac{\Delta y}{\Delta x}\)</p><div class="facit-matte">\[y=2{,}25+' + sv(k2, 3) + r'(x-2)\]</div></li>'
           r'<li><p class="facit-rubrik">Tangenten skär \(x\)-axeln där \(y=0\)</p><div class="facit-matte">\[\begin{aligned}&' + sv(k2, 3) + r'(x-2)=-2{,}25\\&x-2\approx' + sv(x1850 - 2, 3) + r'\\&x\approx' + sv(x1850, 2) + r'\end{aligned}\]</div></li>'
           r'</ol><p class="facit-svar"><strong>Svar:</strong> Tangenten skär \(x\)-axeln i \(x\approx' + sv(x1850, 2) + r'\).</p></div>'),
        rättSvar=x1850)
    return R


# 2.323 hamnar i talet_e, som kommer före naturliga_logaritmer: lösningen får inte använda ln.
S_2323 = (r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
          r'<li><p class="facit-rubrik">Derivatan av \(a^x\) är \(a^x\) gånger ett tal: \(f_a^{\prime}(x)=f_a^{\prime}(0)\cdot a^x\)</p><p>Det syns när man ritar \(f_a\) och \(f_a^{\prime}\) med en glidare för \(a\). Derivatans graf är grafen till \(a^x\) multiplicerad med ett tal.</p></li>'
          r'<li><p class="facit-rubrik">Graferna sammanfaller när \(f_a^{\prime}(0)=1\)</p><p>Dra i glidaren tills graferna ligger på varandra. Det sker när \(a\approx2{,}718\).</p></li>'
          r'<li><p class="facit-rubrik">Basen är talet \(e\)</p><p>Talet \(e\approx2{,}718\) är den bas där exponentialfunktionen är lika med sin derivata.</p></li>'
          r'</ol><p class="facit-svar"><strong>Svar:</strong> \(a=e\approx2{,}718\)</p></div>')
L_2323 = r'<p>Rita \(f_a\) och \(f_a^{\prime}\) med en glidare för \(a\). För vilket \(a\) ligger graferna på varandra?</p>'

E_LN = re.compile(r'(?<![a-zA-Zåäö\\])e\^|\\mathrm\{e\}|e⁰|\\ln\b|\bln\s*\(')


def main():
    k = Kortbyte('mato1')
    for uid, (omr, fam) in FLYTT.items():
        q = k.kopia(uid)
        if q['omr'] == omr:
            continue
        assert q['omr'] in ('tangenter', 'numerisk_derivering', 'begreppet_derivata'), uid
        q['omrTidigare'] = list(dict.fromkeys((q.get('omrTidigare') or []) + [q['omr']]))
        q['familjTidigare'] = list(dict.fromkeys((q.get('familjTidigare') or []) + [q['familj']]))
        q.update(omr=omr, familj=fam, kap=2)
        k.byt(q)
    q = k.kopia('2.323')
    if r'\ln' in q['s']:
        q['s'], q['ledtrad'] = S_2323, L_2323
        k.byt(q)
    for uid, r in omskrivningar().items():
        q = k.kopia(uid)
        assert q['omr'] == 'numerisk_derivering', uid
        if not E_LN.search(json.dumps([q['t'], q['s'], q['ledtrad']], ensure_ascii=False)):
            if 'rättSvar' in r and q['rättSvar'] != r['rättSvar']:  # redan omskrivet, svaret exakt
                q['rättSvar'] = r['rättSvar']
                k.byt(q)
            continue
        for f, a, b in r.get('byt', []):
            assert q[f].count(a) == 1, (uid, f, a)
            q[f] = q[f].replace(a, b)
        for f in ('t', 's', 'ledtrad', 'rättSvar'):
            if f in r:
                q[f] = r[f]
        assert not E_LN.search(json.dumps([q['t'], q['s'], q['ledtrad']], ensure_ascii=False)), uid
        print(uid, json.dumps(q.get('rättSvar')), r.get('_koll', ''))
        k.byt(q)
    # inget nytt svar får krocka med ett annat kort i området
    U = [q for q in k.bank if q.get('omr') == 'numerisk_derivering']
    for uid in ('2.321', '2.713', '2.1278', '2.1306', '2.1847', '2.1850', '2.346'):
        s = json.dumps(next(q for q in U if q['id'] == uid)['rättSvar'])
        assert [q['id'] for q in U if json.dumps(q.get('rättSvar')) == s] == [uid], uid
    k.spara('--skriv' in sys.argv)


main()
