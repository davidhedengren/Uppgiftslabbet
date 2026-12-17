"""Ma3c kapitel 2: derivata_exponential handlar om a^x, e och ln i sina egna områden (användarbeslut 2026-12-17).

Användaren 2026-12-17, på frågan vad derivata_exponential ska handla om när området ligger före talet_e:
”a^x, e flyttas”. Ordningen i kapitel 2 är derivata_exponential, talet_e, naturliga_logaritmer, derivata_a_x och
exp_tillampningar.

- derivata_exponential: alla kort med e flyttas. Kort som deriverar e^kx går till talet_e. Kort som också löser en
  ekvation med ln går till naturliga_logaritmer (rena uppgifter) eller exp_tillampningar (modeller). 2.1627, där basen
  b = e^0,25 söks, går till derivata_a_x. Flervalet 2.1605 (nivå 1) får a^x i stället för e.
- talet_e: kort som använder D(a^x) = a^x ln a går till derivata_a_x, och kort som löser e^x = c med ln går till
  naturliga_logaritmer. I 2.1479 och 2.427 tas en onödig ln bort.
- andringskvoter 2.821 och numerisk_derivering 2.318 visade a^x ln a i lösningen. Nu uppskattas derivatan med en
  ändringskvot eller läses i verktyget.

Nivåerna och svaren är oförändrade. omrTidigare och familjTidigare sparar det gamla området.

  python -X utf8 tools/mato1-exponential-ordning-2026-12-17.py [--skriv]
"""
import json
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

E = re.compile(r'(?<![\\a-zA-Zåäö]{2})(?<!\\)e\^|\\mathrm\{e\}|e⁰|talet e\b|\be upphöjt|\\exp')
LN = re.compile(r'\\ln(?![a-zA-Z])|\bln\s*\(')

NL, EXP, AX, TE = 'naturliga_logaritmer', 'exp_tillampningar', 'derivata_a_x', 'talet_e'
MAL = {
    # derivata_exponential -> naturliga_logaritmer / exp_tillampningar / derivata_a_x
    '2.1123': (NL, 'Naturliga logaritmer och ekvationer'), '2.1624': (NL, 'Naturliga logaritmer och ekvationer'),
    '2.1630': (NL, 'Naturliga logaritmer och ekvationer'), '2.1633': (NL, 'Naturliga logaritmer och ekvationer'),
    '2.820': (EXP, 'Derivata i exponentialmodeller'), '2.1122': (EXP, 'Derivata i exponentialmodeller'),
    '2.1623': (EXP, 'Derivata i exponentialmodeller'), '2.1631': (EXP, 'Derivata i exponentialmodeller'),
    '2.1627': (AX, 'Skriva a^x med basen e'),
    # talet_e -> derivata_a_x / naturliga_logaritmer
    '2.56': (AX, 'Derivera a^x'), '2.159': (AX, 'Derivera a^x'), '2.169': (AX, 'Derivera a^x'), '2.174': (AX, 'Derivera a^x'),
    '2.179': (AX, 'Derivera a^x'), '2.224': (AX, 'Derivera a^x'), '2.229': (AX, 'Derivera a^x'), '2.547': (AX, 'Derivera a^x'),
    '2.1199': (AX, 'Skriva a^x med basen e'),
    '2.541': (NL, 'Naturliga logaritmer och ekvationer'), '2.826': (NL, 'Naturliga logaritmer och ekvationer'),
    '2.1198': (NL, 'Naturliga logaritmer och ekvationer'), '2.1283': (NL, 'Naturliga logaritmer och ekvationer'),
    '2.1284': (NL, 'Naturliga logaritmer och ekvationer'), '2.1486': (NL, 'Naturliga logaritmer och ekvationer'),
    '2.1499': (NL, 'Naturliga logaritmer och ekvationer'), '2.1504': (NL, 'Naturliga logaritmer och ekvationer'),
}
# Övriga e-kort i derivata_exponential går till talet_e med motsvarande familj.
FAM_TE = {'Derivatan är proportionell mot funktionsvärdet': 'Derivera e^kx', 'Proportionalitet i grafer och tabeller': 'Talet e i grafer och modeller'}

ALT_2_1605 = [
    {'txt': r'\(f(x)=3x^2\)', 'ratt': False, 'kommentar': r'\(f^{\prime}(x)=6x\). Kvoten \(\frac{6x}{3x^2}=\frac2x\) är inte konstant.'},
    {'txt': r'\(f(x)=x+4\)', 'ratt': False, 'kommentar': r'\(f^{\prime}(x)=1\) är konstant, men funktionsvärdet ändras. Kvoten är inte konstant.'},
    {'txt': r'\(f(x)=4\cdot0{,}5^x\)', 'ratt': True},
    {'txt': r'\(f(x)=2^x+1\)', 'ratt': False, 'kommentar': r'Derivatan är densamma som för \(2^x\), men funktionsvärdet är 1 större. Kvoten ändras med \(x\).'},
]
PA_PLATS = {
    '2.1605': dict(
        s=(r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
           r'<li><p class="facit-rubrik">För en exponentialfunktion gäller \(f^{\prime}(x)=k\cdot f(x)\)</p><p>Derivatan av \(4\cdot0{,}5^x\) är ett tal gånger funktionen själv. Talet är \(k\approx-0{,}69\), eftersom funktionen avtar.</p></li>'
           r'<li><p class="facit-rubrik">Kvoten \(\frac{f^{\prime}(x)}{f(x)}\) är konstant bara för exponentialfunktionen</p><p>För de andra funktionerna ändras kvoten med \(x\).</p></li>'
           r'</ol><p class="facit-svar"><strong>Svar:</strong> \(f(x)=4\cdot0{,}5^x\)</p></div>'),
        ledtrad=r'<p>Vilken typ av funktion har en derivata som är ett tal gånger funktionen själv?</p>',
        alternativ=ALT_2_1605, rättSvar=r'\(f(x)=4\cdot0{,}5^x\)'),
}
BYT = {
    '2.1479': [('s', r' Exakt är \(x=\ln3\approx1{,}10\).', '')],
    '2.427': [('s', r'e^x=1\quad\Rightarrow\quad x=\ln1=0', r'e^x=1\quad\Rightarrow\quad x=0')],
    '2.821': [('s', r"""<li><p class="facit-rubrik">Momentan förändring: \(N'(t)=2000\cdot1{,}05^t\cdot\ln1{,}05\)</p><div class="facit-matte">\[N'(5)=2000\cdot1{,}05^5\cdot\ln1{,}05\approx124{,}5\]</div></li>""",
               r'<li><p class="facit-rubrik">Momentan förändring: ändringskvot över ett mycket litet intervall kring \(t=5\)</p><div class="facit-matte">\[N^{\prime}(5)\approx\frac{N(5{,}001)-N(4{,}999)}{0{,}002}\approx124{,}5\]</div></li>'),
              ('ledtrad', r'<p>Den genomsnittliga förändringen är en förändringskvot. Den momentana är derivatan.</p>',
               r'<p>Den genomsnittliga förändringen är en ändringskvot över tio år. Den momentana kan du uppskatta med en ändringskvot över ett mycket litet intervall kring \(t=5\).</p>')],
    '2.318': [('s', r"f'(x)=2^x\ln2\quad\Rightarrow\quad f'(1)=2\ln2\approx1{,}386", r"f'(1)\approx1{,}386"),
              ('s', r'Konstanttermen: \(2-2\ln2\approx0{,}614\).', r'Konstanttermen: \(2-1{,}386=0{,}614\).')],
}


def synligt(q):
    return re.sub(r'<svg.*?</svg>', '', json.dumps([q.get('t'), q.get('s'), q.get('ledtrad'), q.get('alternativ'), q.get('spelDelar'), q.get('spelIntro')], ensure_ascii=False), flags=re.S)


def flytta(k, q, omr, fam):
    q['omrTidigare'] = list(dict.fromkeys((q.get('omrTidigare') or []) + [q['omr']]))
    q['familjTidigare'] = list(dict.fromkeys((q.get('familjTidigare') or []) + [q['familj']]))
    q.update(omr=omr, familj=fam, kap=2)
    k.byt(q)


def main():
    k = Kortbyte('mato1')
    # 1. på plats
    for uid, r in PA_PLATS.items():
        q = k.kopia(uid)
        if not E.search(synligt(q)):
            continue
        assert q['omr'] == 'derivata_exponential' and q['svarstyp'] == 'alternativ' and len(q['alternativ']) == 4, uid
        q.update(r)
        k.byt(q)
    for uid, par in BYT.items():
        q = k.kopia(uid)
        for f, a, b in par:
            if a not in q[f] and (b == '' or b in q[f]):
                continue
            assert q[f].count(a) == 1, (uid, f, a)
            q[f] = q[f].replace(a, b)
        k.byt(q)
    # 2. flytta
    flyttade = {}
    for q0 in [k.nya.get(q['id'], q) for q in k.bank]:
        uid, omr = q0['id'], q0.get('omr')
        if uid in MAL:
            if omr != MAL[uid][0]:
                assert omr in ('derivata_exponential', 'talet_e'), uid
                flyttade[uid] = (omr, MAL[uid][0])
                flytta(k, k.kopia(uid), *MAL[uid])
        elif omr == 'derivata_exponential' and E.search(synligt(q0)):
            assert not LN.search(synligt(q0)), uid
            flyttade[uid] = (omr, TE)
            flytta(k, k.kopia(uid), TE, FAM_TE[q0['familj']])
    # 3. kontroll
    aktuell = [k.nya.get(q['id'], q) for q in k.bank]
    for q in aktuell:
        if q.get('omr') == 'derivata_exponential':
            assert not E.search(synligt(q)) and not LN.search(synligt(q)), q['id']
        if q.get('omr') == 'talet_e':
            assert not LN.search(synligt(q)), q['id']
    from collections import Counter
    print(len(flyttade), 'flyttade:', Counter(v for v in flyttade.values()))
    for o in ('derivata_exponential', TE, NL, AX, EXP):
        U = [q for q in aktuell if q.get('omr') == o]
        print(o, len(U), sorted(Counter(q['traningsniva'] for q in U).items()))
    k.spara('--skriv' in sys.argv)


main()
