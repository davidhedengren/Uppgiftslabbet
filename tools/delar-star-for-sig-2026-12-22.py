"""Omgång 30: delkorten i Kunskapsgymmet visas ett och ett, så de får inte luta sig på "a)" eller "b)".

1. Facit och ledtrådar som sade "från a)" visar i stället räkningen eller värdet.
2. Delfrågor som hade tappat en förutsättning från uppgiften har fått tillbaka den.
3. Femton lagrade svar låg lite fel jämfört med facits svarsrad. Nu är de lika.

    python -X utf8 tools/delar-star-for-sig-2026-12-22.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = ('t', 'spelIntro', 'fraga', 's', 'ledtrad')
M = lambda x: '<div class="facit-matte">\\[' + x + '\\]</div>'
A = lambda *r: '\\begin{aligned}' + '\\\\'.join('&' + x for x in r) + '\\end{aligned}'
H = lambda x: '<p class="facit-rubrik">' + x + '</p>'
MS, MSS, N_ = '\\ \\mathrm{m/s}', '\\ \\mathrm{m/s^2}', '\\ \\mathrm N'

TEXT = {
 'fy1': {
  '2.9': [('Filmens längd från a) är 155 minuter.', 'Från 18:40 till 21:15 är det 2 h 35 min, alltså 155 minuter.')],
  '3.30': [(H('Jämför med kastet (1,4534 s från b)'),
            H('Falltid vid kastet: \\(s=v_0t+\\dfrac{gt^2}{2}\\)') + M('22=8{,}0t+\\frac{9{,}82t^2}{2}\\quad\\Rightarrow\\quad t\\approx1{,}4534\\ \\mathrm s') + '</li><li>' + H('Jämför tiderna'))],
  '3.62': [(H('Sträckorna från b) och c)') + M(A('s_A\\approx88{,}89\\ \\mathrm m', 's_B\\approx77{,}78\\ \\mathrm m')),
            H('Sträcka med medelhastighet: \\(s=\\dfrac{v_0+v}{2}\\cdot t\\)') + M(A('s_A=\\frac{19{,}44+25{,}00}{2}\\cdot4{,}0\\approx88{,}89\\ \\mathrm m', 's_B=19{,}44\\cdot4{,}0\\approx77{,}78\\ \\mathrm m')))],
  '3.88': [(H('Accelerationen från a)') + M(A('a\\approx2521' + MSS, 'g=9{,}82' + MSS)),
            H('Accelerationen: \\(v^2-v_0^2=2as\\), lös ut \\(a\\)') + M('a=\\frac{55^2-0^2}{2\\cdot0{,}60}\\approx2521' + MSS))],
  '3.120': [('Med accelerationen från a):', 'Accelerationen är \\(a=\\dfrac{6{,}0-55}{3{,}0}\\approx-16{,}33\\) m/s².')],
  '3.137': [('Startläge och hastighet från a) och b)', 'Läs av startläget och linjens lutning i diagrammet')],
  '3.166': [('Accelerationen är \\(a=-4\\) m/s² (från a).', 'På samma sätt ger 10 m under fjärde sekunden \\(v(3{,}5)=10\\) m/s. Accelerationen är \\(a=\\dfrac{10-22}{3{,}0}=-4\\) m/s².')],
  '3.169': [('Mötet sker vid \\(t=10\\) s (från c)', 'Bilarna möts när sträckorna är lika: \\(20t=\\dfrac{4{,}0t^2}{2}\\) ger \\(t=10\\) s')],
  '3.374': [(' för resten (12,5 m/s från a)', ' för resten')],
  '3.375': [('Från 25,28 m/s (a) till 0', 'Från 25,28 m/s till 0')],
  '3.408': [('Startfarten 39,16 m/s från b).', 'Startfarten är 39,16 m/s.')],
  '4.93': [(H('Tiden från b): \\(t=\\dfrac{\\Delta v}{a}\\)') + M('t=5{,}0\\cdot10^{6}\\ \\mathrm s'),
            H('Newtons andra lag: \\(F_{\\text{res}}=ma\\), lös ut \\(a\\)') + M('a=\\frac{0{,}090}{500}=1{,}8\\cdot10^{-4}' + MSS) + '</li><li>' + H('Tiden: \\(t=\\dfrac{\\Delta v}{a}\\)') + M('t=\\frac{900}{1{,}8\\cdot10^{-4}}=5{,}0\\cdot10^{6}\\ \\mathrm s'))],
  '4.534': [('Du vet accelerationen från a. Är tiden eller sträckan känd här?', 'Vilken acceleration ger dragkraften och friktionen tillsammans? Är tiden eller sträckan känd här?')],
  '4.558': [(H('Snörkraften från a)') + M('F_s=600' + N_), H('Newtons andra lag för släden: \\(F_s-500=ma\\)') + M('F_s=100\\cdot1{,}0+500=600' + N_))],
  '4.572': [(H('Värden från a) och b)') + M(A('a=0{,}375' + MSS, 'F_s\\approx9{,}445' + N_)),
             H('Accelerationen ur \\(s=\\dfrac{at^2}{2}\\) och snörkraften ur \\(mg-F_s=ma\\) för vikten') + M(A('a=\\frac{2\\cdot0{,}75}{2{,}0^2}=0{,}375' + MSS, 'F_s=1{,}0(9{,}82-0{,}375)=9{,}445' + N_)))],
  '5.370': [('Farten ökar från 0 till 41,25 m/s, som i a).', 'Farten ökar från 0 till 41,25 m/s.')],
  '5.384': [('Impulsen från a) är 14,5 Ns.', 'Impulsen är 14,5 Ns.')],
  '7.144': [(' Då behöver vi inte avrunda temperaturökningen från a).', ' Då behöver vi inte räkna ut temperaturökningen.')],
  '8.115': [('Avståndet är dubbelt så stort som i c. Därför är fältstyrkan en fjärdedel så stor.', 'Kontroll: Avståndet är dubbelt så stort som 2,0 cm, där fältstyrkan är 899 000 V/m. Därför är fältstyrkan en fjärdedel så stor.')],
  '8.170': [('Vilka två krafter är lika stora i uppgift b?', 'Vilka två krafter är lika stora, och vad verkar de på?')],
  '2.180': [('Använd den oavrundade densiteten från a).', 'Använd den oavrundade densiteten.')],
 },
 'fy2': {
  '6.57': [('Beräkningen i a visar 20 förflutna år på jorden och 12 ombord.', 'Hela resan tar 20 år på jorden och 12 år ombord.')],
  '6.58': [('Dess stora massa gör att rekylenergin kan vara liten, vilket motiverar approximationen i a och b.', 'Dess stora massa gör att rekylenergin är så liten att den ofta kan försummas.')],
 },
 'ma1': {
  '2.280': [('Vad gjorde du i a) och b)? Beskriv de två stegen.', 'Vilket tal räknar du ut först, och vad läser du sedan av i grafen? Beskriv de två stegen.')],
  '4.108': [(H('Jämför med b)'), H('Jämför med \\(\\vec u-\\vec v\\)'))],
  '4.132': [(H('Jämför med b)') + '<p>Svaret är den motsatta vektorn till svaret i b).</p>', H('Jämför med \\(\\vec u-\\vec v\\)') + '<p>\\(\\vec v-\\vec u\\) är den motsatta vektorn till \\(\\vec u-\\vec v\\).</p>'),
            ('Ordningen är omvänd jämfört med b).', 'Ordningen är omvänd jämfört med \\(\\vec u-\\vec v\\).')],
  '5.154': [('Vilket av värdena i b är större än 0,5?', 'Vilken av sannolikheterna 0,216 och 0,784 är större än 0,5?')],
 },
 'mato1': {
  '2.790': [('Varför inte samma som b)?', 'Varför inte samma som \\(E\'(4)\\)?')],
  '2.793': [('Använd det oavrundade \\(t\\) från a).', 'Medlemsantalen är lika när \\(e^{0{,}06t}=1{,}5\\), alltså när \\(t=\\frac{\\ln1{,}5}{0{,}06}\\approx6{,}76\\) år.')],
 },
 'mato2': {
  '1.26': [('Punkten \\(P\\) från a) har koordinaterna', 'Punkten \\(P\\) för vinkeln \\(120^\\circ\\) har koordinaterna')],
  '1.58': [('Använd \\(\\sin2x\\) och \\(\\cos2x\\) från a) och b).', 'Formlerna för dubbla vinkeln ger \\(\\sin2x=\\frac{120}{169}\\) och \\(\\cos2x=\\frac{119}{169}\\).')],
  '1.85': [('Det stämmer med svaret i a).', '\\(\\cos75^\\circ=\\cos(45^\\circ+30^\\circ)\\) ger samma värde.')],
 },
}
# (kurs, id, del): (gammal fråga, ny fråga) i både fraga och t
FRAGA = {
 ('fy1', '5.138', 'd'): ('Hur högt kommer tyngdpunkten efter nästa studs?', 'Lika stor andel av energin finns kvar efter varje studs. Hur högt kommer tyngdpunkten efter nästa studs?'),
 ('fy1', '6.74', 'a'): ('Hur stor är vattnets lyftkraft på flotten?', 'Hur stor är vattnets lyftkraft på flotten när den precis är helt nedsänkt?'),
 ('fy1', '6.76', 'e'): ('Hur stor uppåtriktad kraft behövs för att hålla linan stilla?', 'Den tätare linan är helt under vattenytan. Hur stor uppåtriktad kraft behövs för att hålla den stilla?'),
 ('fy1', '5.480', 'a'): ('Vilken fart har hon 5,00 m över vattenytan?', 'Hon faller rakt ner från stillastående. Vilken fart har hon 5,00 m över vattenytan?'),
 ('fy1', '5.480', 'b'): ('Vilken fart har hon precis innan hon når vattnet?', 'Hon faller rakt ner från stillastående. Vilken fart har hon precis innan hon når vattnet?'),
 ('fy1', '6.508', 'b'): ('Hur stor är vattnets lyftkraft på ballongen?', 'Hur stor är vattnets lyftkraft på ballongen när den precis är under vattenytan?'),
 ('fy1', '7.144', 'b'): ('Hur mycket energi tar vattnet upp?', 'Hur mycket energi tar 20 g vatten upp för att få samma temperaturökning som kvicksilvret?'),
 ('mato2', '2.267', 'a'): ('Asymptoterna skrivs \\(x=a\\) och \\(y=g(x)\\).', 'Bestäm funktionens lodräta asymptot \\(x=a\\) och sneda asymptot \\(y=g(x)\\).'),
 ('mato2', '3.116', 'a'): ('<p>Figuren hör till del a.</p>', ''),
}
EF, MEV = 200e6 * 1.602e-19, 1.602e-13
ATOM = 235.04 * 1.6605e-27
SVAR = {   # räknade ur talen som står i respektive delkort
 ('fy1', '9.5', 'c'): 1.373e-11 * 2.665e21, ('fy1', '9.19', 'b'): 3.5 * 1.078e22, ('fy1', '9.46', 'c'): 1.352e17 * 4.6e9 / 1.989e30 * 100,
 ('fy1', '9.69', 'b'): 5.22 * MEV, ('fy1', '9.395', 'b'): 1622.3 / 206, ('fy1', '9.407', 'b'): 2.562e21 * EF,
 ('fy1', '9.408', 'b'): 7.49e18 * ATOM, ('fy1', '9.408', 'c'): 2.924e-6 * 3.156e7, ('fy1', '9.410', 'c'): 1.3255e17 / EF * ATOM,
 ('fy1', '9.345', 'd'): 1.085e14 * 2 ** (-480 / 20.39), ('fy1', '9.360', 'b'): 6.97e15 * 5.59e6 * 1.602e-19,
 ('fy1', '9.360', 'c'): 6240 * 2 ** (-12 / 87.7), ('fy1', '9.386', 'b'): 6.13e-6 * 5040 / 62,
 ('fy1', '9.418', 'b'): 4.033 * MEV / (2 * 2.0141018 * 1.6605e-27),
}


def main():
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid, byten in TEXT.get(kurs, {}).items():
            q = k.kopia(uid)
            for a, b in byten:
                n = klar = 0
                for o in [q] + (q.get('spelDelar') or []):
                    for f in FALT:
                        if o.get(f):
                            if b not in o[f] or a not in b and a in o[f]:
                                n += o[f].count(a)
                                o[f] = o[f].replace(a, b)
                            else:
                                klar += 1
                if not n and not klar:
                    print('SAKNAS', kurs, uid, a[:70])
            k.byt(q)
        for (kk, uid, e), (a, b) in FRAGA.items():
            if kk != kurs:
                continue
            q = k.kopia(uid)
            d = next(x for x in q['spelDelar'] if x['etikett'] == e)
            n = 0
            for f in ('t', 'fraga'):
                if d.get(f) and a in d[f] and not (b and b in d[f]):
                    d[f] = d[f].replace(a, b)
                    n += 1
            if not n and not any(b and b in (d.get(f) or '') for f in ('t', 'fraga')) and b:
                print('SAKNAS fråga', uid, e)
            k.byt(q)
        for (kk, uid, e), v in SVAR.items():
            if kk != kurs:
                continue
            q = k.kopia(uid)
            d = next(x for x in q['spelDelar'] if x['etikett'] == e)
            gammal = d['rättSvar']
            assert abs(v / gammal - 1) < 0.02, (uid, e, gammal)
            d['rättSvar'] = v
            if isinstance(q.get('rättSvar'), list):
                q['rättSvar'] = [v if x == gammal else x for x in q['rättSvar']]
            elif q.get('rättSvar') == gammal:
                q['rättSvar'] = v
            k.byt(q)
        print(kurs, end=': ')
        k.spara(skriv)


if __name__ == '__main__':
    main()
