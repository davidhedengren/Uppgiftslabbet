"""Ett svar i varje facit-del (kvalitetslyftet, 2026-12-18).

Många facit med deluppgifter hade bara ett svar, sist i facitet. Antingen gällde det alla delar (”a) … b) …”) eller
bara den sista. Här får varje del sitt eget svar:
  1. Svaret ”a) … b) …” delas upp på delarna.
  2. Annars hämtas svaren från deluppgifterna (spelDelar), om alla har svar.
  3. Annars står svaren i HAND. HAND går före 1 och 2, och för korten i SPEL_FORST går 2 före 1.
Facit utan delar, där svaret inte gäller alla deluppgifter, får ett nytt samlat svar ur SAMLAT.
NYBYGGE ger tre facit riktiga delar, och ERSATT rättar skrivfel, till exempel uppräkningar som blivit decimaltal.

    python -X utf8 tools/delsvar-2026-12-18.py <bank> [--skriv] [--visa]     bank: ma2, matf1, mato1
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402
from svarsrader import bygg, bygg_om, delsvar, packa_upp, slut_div, svarsrad  # noqa: E402

RAD = re.compile(r'<p class="facit-svar">(?:<strong>Svar:</strong> ?)?(.*?)</p>', re.S)
DEL = '<div class="facit-del">'
OMBYGGDA = []

HAND = {
    'ma2': {
        '1.141': [r'Till exempel \(6x+4y=30\).', r'Till exempel \(6x+4y=24\).', r'Till exempel \(x+y=5\).'],
        '2.12': ['2.', '1,5.', 'Växande.'],
        '2.232': [r'\(x=-3\) eller \(x=3\). Här är \(x\) basen, så man drar fjärde roten.',
                  r'\(x=4\). Här står \(x\) i exponenten, så man jämför exponenter eller använder logaritmer.'],
        '2.248': ['1.', '8.', '2.'],
        '2.477': ['Den linjära modellen passar bra, eftersom punkterna ligger nära linjen utan något böjt mönster.',
                  'Till exempel om sambandet fortfarande är linjärt utanför intervallet.'],
        '2.480': ['Efter ungefär 19,9 veckor.',
                  'Idén är inte bra. Fem år är långt utanför de 12 veckor som modellerna gäller för.'],
        '4.15': [r'En möjlig modell är \(y\approx3{,}4x+20\).', r'\(y\approx44\).',
                 r'Mätpunkterna ligger mellan \(x=1\) och \(x=6\), så \(x=20\) är långt utanför mätintervallet.'],
        '4.168': ['Korrelationskoefficienten kommer ofta närmare 0.',
                  'Linjen dras mot punkten, så att både lutningen och skärningen med \\(y\\)-axeln kan ändras.'],
        '4.182': ['Testresultatet ökar enligt modellen med ungefär 3,8 för varje träningsvecka.',
                  r'Mätvärdena ligger mellan \(x=1\) och \(x=6\), så 30 veckor är långt utanför mätintervallet.'],
        '5.05': [r'\(O(t)\approx3{,}20\cdot1{,}10^t\), där \(O\) är omsättningen i miljoner kronor.', '6,24 miljoner kr.',
                 'Priser och efterfrågan kan förändras, så ökningen behöver inte fortsätta i samma takt.'],
        '5.07': [r'\(r\approx1{,}00\).', r'\(r\approx0{,}62\).',
                 'En enda punkt som avviker från mönstret kan ge ett mycket lägre värde på korrelationskoefficienten.'],
        '5.15': [r'Linjär modell: \(y=13{,}6x+64{,}7\). Exponentialmodell: \(y=71{,}84\cdot1{,}129^x\). Exponentialmodellen passar bäst.',
                 'Ungefär 190 enheter.',
                 'Modellen bygger bara på de första sex månaderna, och efterfrågan kan förändras.'],
        '5.19': ['9 annonser i kanal A och 12 i kanal B.', '915 kundkontakter.'],
        '5.23': ['Alternativ B.', 'Efter ungefär 9,8 år.',
                 'Alternativen är då värda lika mycket. Före den tidpunkten är B störst och efter den är A störst.'],
        '5.26': ['Efter ungefär 8,3 år.', 'Efter ungefär 9,6 år.',
                 'Slutsatsen är känslig. En halv procentenhet lägre tillväxt flyttar skärningen med ungefär 1,3 år.'],
        '5.29': [r'\(V(q)=(p-35)q-8000=(60-0{,}05q)q-8000=-0{,}05q^2+60q-8000\).',
                 '600 enheter ger den största vinsten, 10 000 kr.'],
        '5.31': ['15 kortare och 9 längre besök.', '927 minuter.'],
        '5.32': [r'\(S(4)=50\).', '5 m.'],
        '5.35': ['Efter ungefär 8,7 timmar.',
                 'Modellen är bara jämförd med mätningar under 10 timmar, så 30 timmar är långt utanför mätintervallet.'],
        '5.36': ['Varje ärende tar 14 minuter, och 30 minuter går åt oavsett antalet ärenden.', '198 minuter.'],
        '5.37': [r'\(TF=10\) m, \(TR=6\) m och \(RF=8\) m.', r'Rutten \(T\to R\to F\) är kortast, med 4 m.'],
        '5.39': [r'\(a\approx0{,}894\).', 'Efter ungefär 10,8 timmar.'],
        '5.43': ['6 personer arbetar 8 timmar och 8 personer arbetar 6 timmar.', '17 520 kr.'],
        '5.50': [r'\(U(x)=-x^2+15x-26\).', '7,5 m × 7,5 m.', '30,25 m².'],
        '5.54': ['Efter ungefär 6,7 timmar.', 'Mätningen är ungefär 5,3 procentenheter högre än modellens värde.',
                 'Mätningen visar att batteriet just nu inte följer modellen, så tiden till laddning behöver räknas om.'],
        '5.56': ['8 och 12 personer.', '12 personer.',
                 r'\(P(x)=x(20-x)\) har sitt största värde \(P(10)=100\), så det kan bli som mest 100 par.'],
        '5.57': ['17 korta och 13 långa besök.', '1 170 minuter.'],
        '5.59': ['Efter ungefär 20,2 månader.', 'Ungefär 228 ärenden enligt den linjära modellen och 216 enligt exponentialmodellen.',
                 'Modellerna bygger på antaganden, och bemanning, arbetssätt och efterfrågan kan förändras.'],
        '5.60': [r'\(a=-2\) och \(C=720\).', '4 m.'],
        '5.61': [r'\(t=5\).', r'\(t\approx8{,}2\).',
                 r'I \(200t^2=5000\) är \(t\) basen, så man drar roten. I \(800\cdot1{,}25^t=5000\) står \(t\) i exponenten, så man använder logaritmer.'],
        '5.62': [r'\(a=2000\).', '600 enheter. Den största vinsten är 6 000 kr.', '100 kr.'],
    },
    'matf1': {
        '4.43': [r'\(r^2+6r+9=0\).', r"\(y''+6y'+9y=0\)."],
        '4.485': [r'\(k=\frac{\ln2{,}5}{8}\approx0{,}115\ \text{h}^{-1}\).', r'\(N(t)=200e^{(\ln(2{,}5)/8)t}\).', 'Ungefär 3 100 bakterier.'],
        '4.490': [r'\(a=3\), eftersom både \(e^{3x}\) och \(xe^{3x}\) ingår i den homogena lösningen.', r'\(y_p=\frac12x^2e^{3x}\).'],
    },
    'mato1': {
        '1.222': [r'\(x=3\).', 'Udda, eftersom grafens ändar går åt motsatta håll.', '3.'],
        '2.231': ['Vid tiden 12 minuter minskar volymen med 3,5 liter per minut.', 'Liter per minut.'],
        '3.84': ['Vattenmängden ökar med 43,2 liter.',
                 'Tecknet visar om vattenmängden ökar eller minskar. Ett positivt värde betyder att den ökar.'],
        '3.231': [r'Maximipunkten är \((-1,2)\) och minimipunkten är \((1,-2)\).', r'\(y=-3x\).'],
        '3.293': [r'Efter \(10\ln16\approx27{,}7\) minuter.', 'Ungefär 14,7 m³.'],
        '3.506': ['Arbete, med enheten J (samma som Nm).', 'Sträcka, med enheten m.'],
    },
}

# Här säger svaren i deluppgifterna mer än det uppdelade svaret.
SPEL_FORST = {'ma2': {'2.50', '2.122', '2.179', '2.210', '2.630', '2.768', '3.507', '3.529'}, 'matf1': set(), 'mato1': set()}

SAMLAT = {
    'ma2': {
        '1.10': r'a) Till exempel \((-1,1)\) och \((1,2)\). b) \(y=0{,}5x+1{,}5\).',
        '1.103': r'a) \(k=-0{,}5\). b) \(m=3\). c) \(y=-0{,}5x+3\).',
        '1.107': r'a) \(x=2\) och \(y=3\). b) Skärningspunkten ligger på båda linjerna och uppfyller därför båda ekvationerna.',
        '1.227': r'a) \(x=6{,}5\) och \(y=7{,}1\). b) När \(x=6\) är \(y=6{,}4\) på den första linjen. Punkten \((6,6)\) ligger alltså inte på linjen.',
        '2.92': r'a) En exponentiell modell, eftersom kvoterna är nästan lika stora. b) \(y=50\cdot1{,}5^x\). c) Ungefär 380.',
        '2.195': r'a) \(f(x)=(x+3)^2-11\). b) Det minsta värdet är \(-11\).',
        '3.39': r'a) \(x=3\). b) \(y=-\frac12x+\frac52\). c) Centrum är \((3,1)\) och radien är \(\sqrt{10}\).',
        '4.179': 'a) Material A. b) Korrelationskoefficienten ökar och kommer ännu närmare 1.',
        '5.11': r'a) \(V(p)=-15p^2+1500p-30000\). b) Priset 50 kr ger den största vinsten, 7 500 kr per månad.',
    },
    'matf1': {},
    'mato1': {
        '1.213': r'a) \(H(x)=\frac{x(18-x)}{9}\). b) \(0\lt x\lt18\).',
        '2.39': r'a) Lutningen är 2. b) \(y=2x+1\).',
        '2.43': r'a) Lutningen är \(-1\). b) \(y=-x+4\).',
        '2.234': 'a) Ungefär 436. b) Celler per timme.',
        '3.07': r'a) \(x=-2\) och \(x=2\). b) \(f\) är växande när \(x\lt-2\) och när \(x\gt2\), och avtagande när \(-2\lt x\lt2\).',
        '3.97': r'a) \(x=-2\) och \(x=2\). b) \(f\) är växande när \(x\lt-2\) och när \(x\gt2\), och avtagande när \(-2\lt x\lt2\).',
    },
}

# (kort, gammal text, ny text). Den gamla texten finns exakt en gång i huvudfacit, eller inte alls efter första körningen.
SVAR2_92 = ('</ol><p class="facit-svar"><strong>Svar:</strong> En exponentiell modell passar bäst.</p>'
            '<ol class="facit-steglista" role="list">')
ERSATT = {
    'ma2': [
        ('2.92', SVAR2_92, '<li><p>En exponentiell modell passar därför bäst.</p></li>'),
        ('3.53', r'\approx(5{,}40,8{,}40)\)', r'\approx(5{,}40;\ 8{,}40)\)'),
        ('3.237', r'x=13{,}14,\ldots,95', r'x=13,14,\ldots,95'),
        ('4.15', r'En prognos vid \(x=20\) blir en prognos långt utanför mätintervallet långt utanför det område där modellen byggdes upp.',
         r'Värdet \(x=20\) ligger långt utanför det intervallet, och vi vet inte om sambandet är linjärt så långt.'),
        ('4.15', '=43,8', '=43{,}8'),
        ('5.05', r'\sqrt[4]{4,685/3,20}\approx1,10', r'\sqrt[4]{4{,}685/3{,}20}\approx1{,}10'),
        ('5.39', r'\sqrt[4]{0,64}\approx0,894', r'\sqrt[4]{0{,}64}\approx0{,}894'),
        ('1.71', '=7,5', '=7{,}5'),
        ('1.71', 'f(6,5)', 'f(6{,}5)'),
        ('1.71#t', 'f(6,5)', 'f(6{,}5)'),
        ('1.103', '=-0,5', '=-0{,}5'),
        ('1.227', '=6,4', '=6{,}4'),
    ],
    'matf1': [
        ('1.67', r'\(0{,}1,\ldots,n-1\)', r'\(0,1,\ldots,n-1\)'),
        ('1.169', r'k=0{,}1,\ldots,n', r'k=0,1,\ldots,n'),
        ('1.171#t', r'\(1{,}2,\ldots,300\)', r'\(1,2,\ldots,300\)'),
        ('1.172#t', r'\(1{,}2,\ldots,1000\)', r'\(1,2,\ldots,1000\)'),
        ('1.728', r'k=0{,}1,\dots,13', r'k=0,1,\dots,13'),
        ('1.728#2', r'k=0{,}1,\dots,13', r'k=0,1,\dots,13'),
        ('2.638', r'\(10, 5, 2{,}5,\dots\)', r'\(10;\ 5;\ 2{,}5;\ \dots\)'),
        ('2.638#1', r'\(10, 5, 2{,}5,\dots\)', r'\(10;\ 5;\ 2{,}5;\ \dots\)'),
    ],
    'mato1': [
        ('2.39', r'Linjen skär y-axeln vid \(1\), så', r'Linjen skär y-axeln vid \(1\), så \(m=1\).'),
        ('2.43', r'Linjen skär y-axeln vid \(4\), så', r'Linjen skär y-axeln vid \(4\), så \(m=4\).'),
        ('2.325', r'\(-\sqrt2{,}0,\sqrt2\)', r'\(-\sqrt2\), \(0\) och \(\sqrt2\)'),
        ('2.340', r'\[x=-3,-\sqrt2{,}0,\sqrt2{,}3\]', r'\[x=-3,\ -\sqrt2,\ 0,\ \sqrt2,\ 3\]'),
        ('2.350', r'\[x=-\sqrt2{,}0,\sqrt2\]', r'\[x=-\sqrt2,\ 0,\ \sqrt2\]'),
        ('2.364', r'\[x=-3,-\sqrt{10}/2{,}0,\sqrt{10}/2{,}3\]', r'\[x=-3,\ -\sqrt{10}/2,\ 0,\ \sqrt{10}/2,\ 3\]'),
        ('3.84', r'(6-0,4t)\,dt=[6t-0,2t^2]_0^{12}=43,2', r'(6-0{,}4t)\,dt=[6t-0{,}2t^2]_0^{12}=43{,}2'),
        ('3.293', '(0,8-0,05e^{0,1t})dt', r'(0{,}8-0{,}05e^{0{,}1t})\,dt'),
        ('3.737', r'\(1{,}2,\ldots,6\)', r'\(1,2,\ldots,6\)'),
    ],
}


def L(text):
    return '<li><p>%s</p></li>' % text


# Facit vars deluppgifter saknade eller bara delvis hade riktiga delar.
NYBYGGE = {
    'ma2': {'2.620': [
        ([r'Sätt uttrycken lika: \(x^2+2=kx+1\), alltså \(x^2-kx+1=0\).',
          r'pq-formeln ger \(x=\frac k2\pm\sqrt{\frac{k^2}{4}-1}\). Ekvationen saknar reella lösningar när uttrycket under rottecknet är negativt: \[\frac{k^2}{4}-1\lt0.\]',
          r'Det ger \(k^2\lt4\), alltså \(-2\lt k\lt2\).'], r'\(-2\lt k\lt2\).'),
        ([r'Gemensamma punkter uppfyller \(x^2+2=2x+1\).', r'\[x^2-2x+1=(x-1)^2=0.\]', r'Alltså är \(x=1\). Parabelns ekvation ger \(y=1^2+2=3\).'],
         r'\((1,3)\).'),
        ([r'Sätt linjens uttryck lika med parabelns: \[x^2+2=k(x-1)-2.\]', r'Samla termerna i vänsterledet: \[x^2-kx+k+4=0.\]',
          r'pq-formeln ger \(x=\frac k2\pm\sqrt{\frac{k^2}{4}-k-4}\). Det finns exakt en gemensam punkt när uttrycket under rottecknet är noll: \[\frac{k^2}{4}-k-4=0.\]',
          r'Multiplicera med 4: \[k^2-4k-16=0.\]', r'\[k=2\pm\sqrt{4+16}=2\pm2\sqrt5.\]'],
         r'\(k=2+2\sqrt5\) och \(k=2-2\sqrt5\).')],
        '3.452': [
        ([r'\(PA\cdot PB=2\cdot6=12\) och \(PC\cdot PD=3\cdot4=12\).', 'Produkterna är lika, så längderna stämmer med kordasatsen.'],
         r'\(2\cdot6=3\cdot4=12\).'),
        ([r'Medelpunkten \(O\) ligger på mittpunktsnormalen till varje korda.',
          r'Kordan \(AB\) har längden 8, så dess mittpunkt \(M_1\) ligger 4 från \(A\), alltså \(4-2=2\) från \(P\).',
          r'Kordan \(CD\) har längden 7, så dess mittpunkt \(M_2\) ligger 3,5 från \(C\), alltså \(3{,}5-3=0{,}5\) från \(P\).',
          r'Kordorna är vinkelräta, så \(P\), \(M_1\), \(O\) och \(M_2\) bildar en rektangel. Avståndet från \(O\) till kordan \(AB\) är därför \(OM_1=PM_2=0{,}5\).',
          r'I den rätvinkliga triangeln \(OM_1A\) är kateterna \(M_1A=4\) och \(OM_1=0{,}5\). Pythagoras sats ger \[r^2=4^2+0{,}5^2=16{,}25=\frac{65}{4}.\]'],
         r'\(r=\frac{\sqrt{65}}{2}\approx4{,}03\).')]},
    'matf1': {},
    'mato1': {'1.214': [
        ([r'Punkterna ger \[5=c+k,\qquad 4=c+\frac{k}{2}.\]', r'Subtraktion ger \(1=\frac k2\), alltså \(k=2\).',
          r'Då är \(c=3\), så \[f(x)=3+\frac{2}{x-2}.\]'], r'\(c=3\) och \(k=2\).'),
        ([r'Nämnaren blir noll när \(x=2\), så funktionen är inte definierad där.'], r'\(x=2\).'),
        ([r'När \(|x|\) blir mycket stort närmar sig \(\frac{2}{x-2}\) värdet 0.', r'Därför närmar sig \(f(x)\) värdet 3.'], '3.')]},
}


def delar(s):
    """(start, slut) för varje facit-del, utan den stängande </div>."""
    return [(m.start(), slut_div(s, m.start())) for m in re.finditer(re.escape(DEL), s)]


def punkt(t):
    t = t.strip().rstrip(',;').strip()
    if t[:1].islower():
        t = t[0].upper() + t[1:]
    # decimalkomma i formler; koordinater som (3,-4) lämnas
    t = re.sub(r'\\\([^()]*?\\\)', lambda m: re.sub(r'(?<=\d),(?=\d)', '{,}', m.group()), t)
    return t if t.endswith(('.', '!', '?')) else t + '.'


def spelsvar(q, n):
    sv = [RAD.findall(e.get('s') or '') for e in q.get('spelDelar') or []]
    return [x[0] for x in sv] if len(sv) == n and all(len(x) == 1 for x in sv) else None


def fordela(q, hand, spel_forst):
    """Nytt facit, källa och det gamla svaret; None om inget behöver göras."""
    s = q['s'] or ''
    d = delar(s)
    if len(d) < 2 or all(RAD.search(s[a:b]) for a, b in d) or not RAD.search(s):
        return None
    gamla = [re.sub(r'^(?:<strong>)?(?:Svar:)? ?(.*?)(?:</strong>)?$', r'\1', x, flags=re.S) if x.startswith('<strong>') else x
             for x in RAD.findall(s)]
    if hand:
        sv, kalla = hand, 'hand'
    elif spel_forst:
        sv, kalla = spelsvar(q, len(d)), 'spel'
    elif len(gamla) == 1 and delsvar('<p class="facit-svar"><strong>Svar:</strong> %s</p>' % gamla[0], len(d)):
        sv, kalla = delsvar('<p class="facit-svar"><strong>Svar:</strong> %s</p>' % gamla[0], len(d)), 'uppdelat'
    elif len(gamla) == len(d):
        sv, kalla = gamla, 'i ordning'  # bara det sista svaret stod utanför sin del
    elif spelsvar(q, len(d)):
        sv, kalla = spelsvar(q, len(d)), 'spel'
    else:
        return None, 'SAKNAS', gamla, []
    assert len(sv) == len(d), (q['id'], len(sv), len(d))
    sv = [punkt(x) for x in sv]
    ren = re.sub(r'<p class="facit-svar">.*?</p>', '', s, flags=re.S)
    if any('class="facit-arbete"' not in ren[a:b] for a, b in delar(ren)) or re.search(r'</div><ol class="facit-steglista"', ren[delar(ren)[0][0]:]):
        ren = bygg_om(ren)  # stegen låg efter sin del i stället för i den
        OMBYGGDA.append(q['id'])
    for (a, b), x in sorted(zip(delar(ren), sv), reverse=True):
        arb = re.search(r'<div class="facit-arbete">', ren[a:b])
        i = slut_div(ren, a + arb.start()) if arb else b
        ren = ren[:i] + svarsrad(x) + ren[i:]
    return ren, kalla, gamla, sv


def steg_i_delar(q):
    """Alla delar har svar, men stegen ligger efter sin del. De flyttas in, och svaret hamnar sist i delen."""
    s = q['s'] or ''
    d = delar(s)
    if len(d) < 2 or not all(len(RAD.findall(s[a:b])) == 1 for a, b in d) or len(RAD.findall(s)) != len(d):
        return None
    if '</div><ol class="facit-steglista"' not in s[d[0][0]:]:
        return None
    sv = [RAD.findall(s[a:b])[0] for a, b in d]
    ren = bygg_om(packa_upp(re.sub(r'<p class="facit-svar">.*?</p>', '', s, flags=re.S)))
    assert len(delar(ren)) == len(sv), q['id']
    for (a, b), x in sorted(zip(delar(ren), sv), reverse=True):
        i = slut_div(ren, a + re.search(r'<div class="facit-arbete">', ren[a:b]).start())
        ren = ren[:i] + svarsrad(x) + ren[i:]
    OMBYGGDA.append(q['id'])
    return ren


def main():
    bank = next(a for a in sys.argv[1:] if not a.startswith('--'))
    k = Strangbyte(bank)
    antal = {}
    for q0 in list(k.bank):
        uid = q0['id']
        q = k.kopia(uid)
        for nyckel, gammal, ny in ERSATT[bank]:
            if nyckel.split('#')[0] == uid:
                falt = nyckel.partition('#')[2]
                obj = q if falt in ('', 't') else q['spelDelar'][int(falt)]
                f = 't' if falt == 't' else 's'
                assert obj[f].count(gammal) == 1 or ny in obj[f], (nyckel, gammal, obj[f].count(gammal))
                if obj[f].count(gammal) == 1 and not (gammal in ny and ny in obj[f]):
                    obj[f] = obj[f].replace(gammal, ny)
        if uid in NYBYGGE[bank]:
            q['s'] = bygg([(chr(97 + i) + ')', [L(t) for t in steg], sv) for i, (steg, sv) in enumerate(NYBYGGE[bank][uid])])
        r = fordela(q, HAND[bank].get(uid), uid in SPEL_FORST[bank])
        if r:
            ny, kalla, gamla, sv = r
            antal[kalla] = antal.get(kalla, 0) + 1
            if '--visa' in sys.argv and kalla != 'hand':
                print(uid, kalla, '|', ' ¦ '.join(gamla), '\n     =>', ' ¦ '.join(sv))
            if ny:
                q['s'] = ny
        q['s'] = steg_i_delar(q) or q['s']
        if uid in SAMLAT[bank]:
            ny = svarsrad(SAMLAT[bank][uid])
            if ny not in q['s']:
                assert len(RAD.findall(q['s'])) == 1, uid
                q['s'] = RAD.sub(lambda m: ny, q['s'])
        k.byt(q)
    print(antal, 'steg inflyttade i sin del:', len(OMBYGGDA), ' '.join(OMBYGGDA))
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
