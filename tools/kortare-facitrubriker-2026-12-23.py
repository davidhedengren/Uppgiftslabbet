# Omgång 70: de längsta rubrikerna i facit. Rubriken har lagen eller formeln, och det som gäller
# just den här uppgiften står i steget under.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

VEK = r'Vektoraddition komposantvis: lägg ihop \\\(x\\\)-komposanterna till \\\([^)]*\\\) och \\\(y\\\)-komposanterna till \\\([^)]*\\\)'
VEKNY = r'Vektoraddition: lägg ihop \(x\)- och \(y\)-komposanterna var för sig'
MOM = r'\(M_{\text{moturs}}=M_{\text{medurs}}\)'
N1 = r'Newtons första lag: konstant hastighet ger \(F_{\text{res}}=0\)'
BALK = r'tyngdkraften angriper i mitten, \(l=\dfrac{L}{2}\)'
E = re.escape
# (kurs, id eller None, mönster för hela rubriken, ny rubrik, mening som läggs först i steget)
REGLER = [
    ('fy1', '4.232', VEK + ': sidokrafterna tar ut varandra', VEKNY, 'Krafterna i sidled tar ut varandra.'),
    ('fy1', '3.731', VEK + ' för de två kända krafterna', VEKNY, 'Börja med de två kända krafterna.'),
    ('fy1', '4.230', VEK + ', bara framåt blir kvar', VEKNY, 'Krafterna i sidled tar ut varandra. Bara krafterna framåt blir kvar.'),
    ('fy1', None, VEK + r', bara \\\([xy]\\\)-led blir kvar', VEKNY, ''),
    ('fy1', '3.696', VEK + ', räknat i rutor', VEKNY, 'En ruta är 10 N.'),
    ('fy1', None, VEK, VEKNY, ''),
    ('fy1', '4.218', E('Tippgräns: tyngdpunkten rakt över kanten, ' + MOM + ' kring kanten, tyngdpunkten 0,20 m innanför kanten'),
     'Tippgräns: ' + MOM + ' kring kanten', 'Tyngdpunkten ligger 0,20 m innanför kanten.'),
    ('fy1', '4.191', E('Tippgräns: tyngdpunkten rakt över kanten, ' + MOM + ' kring kanten, kraften från andra stödet är noll'),
     'Tippgräns: ' + MOM + ' kring stödet', 'Kraften från det andra stödet är noll precis när stången börjar tippa.'),
    ('fy1', '4.243', E('Tippgräns: tyngdpunkten rakt över kanten, ' + MOM + ' kring högra stödet'),
     'Tippgräns: ' + MOM + ' kring högra stödet', ''),
    ('fy1', '4.255', E('Tippgräns: tyngdpunkten rakt över kanten, ' + MOM + ' kring bordskanten'),
     'Tippgräns: ' + MOM + ' kring bordskanten', ''),
    # Här räknas inget moment. Då räcker villkoret.
    ('fy1', '4.79', 'Tippgräns: (?:tyngdpunkten rakt över kanten, )?' + E(MOM + ' kring kanten'), 'Tippgräns: tyngdpunkten rakt över kanten', ''),
    ('fy1', '4.310', 'Tippgräns: (?:tyngdpunkten rakt över kanten, )?' + E(MOM + ' kring kanten'), 'Tippgräns: tyngdpunkten rakt över kanten', ''),
    ('fy1', '4.507', 'Tippgräns: (?:tyngdpunkten rakt över kanten, )?' + E(MOM + ' kring kanten'), 'Tippgräns: tyngdpunkten rakt över kanten', ''),
    ('fy1', '4.874', 'Tippgräns: (?:tyngdpunkten rakt över kanten, )?' + E(MOM + ' kring kanten'), 'Tippgräns: tyngdpunkten rakt över kanten', ''),
    ('fy1', None, E('Tippgräns: tyngdpunkten rakt över kanten, ' + MOM + ' kring kanten'), 'Tippgräns: ' + MOM + ' kring kanten', ''),
    ('fy1', '4.452', E('Jämntjock balk: ' + BALK + ' och momentjämvikt: ' + MOM + ' kring leden'),
     'Momentjämvikt: ' + MOM + ' kring leden', 'Balkens tyngdkraft angriper i mitten av balken.'),
    ('fy1', '4.254', E('Jämntjock planka: ' + BALK + ': 0,50 m till höger om stödet'),
     'Jämntjock planka: ' + BALK, 'Mitten ligger 0,50 m till höger om stödet.'),
    ('fy1', '4.569', E(N1 + ': hinkens tyngd är mindre, systemet står still'), N1,
     'Hinkens tyngd är mindre än den största vilofriktionen, så allt står stilla.'),
    ('fy1', '4.598', E(N1 + ': friktionen verkar nedför när A glider uppför'), N1, 'Friktionen verkar nedför när A glider uppför.'),
    ('fy1', '4.598', E(N1 + ': friktionen verkar uppför när A glider nedför'), N1, 'Friktionen verkar uppför när A glider nedför.'),
    ('fy1', '4.567', E(N1 + ' för den övre lådan: snöret tar ut friktionen'), N1 + ' för den övre lådan',
     'Kraften från snöret är lika stor som friktionen.'),
    ('fy1', '4.557', E(N1 + ': Bob drar lika hårt som släden bromsas'), N1, 'Bob drar lika hårt som släden bromsas.'),
    ('fy1', '4.665', E(N1 + ': drivkraften tar ut alla bromskrafter'), N1, 'Drivkraften är lika stor som alla bromskrafter tillsammans.'),
    ('fy1', '4.562', E(N1 + ': friktionen tar ut 6,30 N'), N1, 'Friktionen är lika stor som de två krafternas resultant, 6,30 N.'),
    ('fy1', '4.228', E(N1 + ': vid gränsfarten'), N1, 'Vid gränsfarten är hastigheten konstant.'),
    ('fy1', '4.222', E(r'Vila längs planet: friktionen tar ut \(mg\sin\alpha\): \(f=mg\sin\alpha\) växer med \(\alpha\)'),
     r'Vila längs planet: \(f=mg\sin\alpha\)', ''),
    # Ekvationen för just den här uppgiften står i steget, på en egen rad.
    ('fy1', None, E(N1) + r': \\\(((?:(?!\\\))[\s\S])*)\\\)', N1, r'[[\1]]'),
    ('fy1', '4.698', E(r'Newtons andra lag: \(F_{\text{res}}=ma\); enligt Newtons tredje lag är kraften på handsken lika stor'),
     r'Newtons andra lag: \(F_{\text{res}}=ma\)', 'Enligt Newtons tredje lag är kraften på handsken lika stor som kraften på bollen.'),
    ('fy1', '4.111', E(r'Ideal trissa: samma spännkraft \(F_s\) i hela vajern; två vajerdelar bär den rörliga trissan'),
     r'Ideal trissa: samma spännkraft \(F_s\) i hela vajern', 'Två vajerdelar bär den rörliga trissan.'),
    ('fy1', None, r'(Energiprincipen utan förluster: \\\([\s\S]*?\\\)), med höjdminskningen ([^<]*?) m', r'\1', r'Höjden minskar med \2 m.'),
    ('fy1', '3.175', r'(Hastigheter adderas med tecken: \\\([\s\S]*?\\\)), motvinden har motsatt tecken', r'\1', 'Motvinden har motsatt tecken.'),
    ('fy1', '3.173', r'(Hastigheter adderas med tecken: \\\([\s\S]*?\\\)), strömmen åt samma håll', r'\1', 'Strömmen går åt samma håll.'),
    ('fy1', '3.461', r'(Hastigheter adderas med tecken: \\\([\s\S]*?\\\)), personen går västerut', r'\1', 'Personen går västerut.'),
    ('fy1', '5.70', E(r'Arbetet är arean under grafen, en trapets: \(W=\dfrac{F_1+F_2}{2}\cdot s\), tre stycken med bredden 0,20 m'),
     r'Arbetet är arean under grafen, en trapets: \(W=\dfrac{F_1+F_2}{2}\cdot s\)', 'Det blir tre parallelltrapetser med bredden 0,20 m.'),
    ('fy1', '3.617', r'(Hastighetsändringen är arean under a-t-grafen: \\\([\s\S]*?\\\)), arean ligger under \\\(t\\\)-axeln', r'\1',
     r'Arean ligger under \(t\)-axeln, så ändringen är negativ.'),
    ('fy1', '4.718', r'På väg upp verkar båda krafterna nedåt\. (Newtons andra lag[\s\S]*)', r'\1', 'På väg upp verkar båda krafterna nedåt.'),
    ('fy1', '4.676', r'Gör om: ([^<]*?)\. (Newtons andra lag[\s\S]*)', r'\2', r'Gör om till N och kg: \1.'),
    ('fy1', '4.707', r'Dubbel massa, samma kraft\. (Newtons andra lag[\s\S]*)', r'\1', 'Massan är dubbelt så stor, men kraften är densamma.'),
    ('fy1', None, r'(Momentarmen är det vågräta avståndet till skålens lodlinje: \\\(M=mgl\\\)), båda armarna \\\((L\\cos[^)]*?)\\\)', r'\1',
     r'Båda armarna är \(\2\).'),
    ('mato1', '1.1195', E('Grafen till ett tredjegradspolynom går från ett oändligt stort negativt värde till ett oändligt stort positivt, eller tvärtom'),
     'Ett tredjegradspolynom har både positiva och negativa värden',
     'När \\(x\\) växer går värdena från hur stora negativa tal som helst till hur stora positiva tal som helst, eller tvärtom.'),
    ('mato1', '4.842', r'Toppvinkeln ligger mellan de lika långa sidorna, mitt emot basen\. (Cosinussatsen[\s\S]*)', r'\1',
     'Toppvinkeln ligger mellan de lika långa sidorna, mitt emot basen.'),
    ('mato1', '3.1524', r'Nollställen (\\\(x=1\\\) och \\\(x=2\\\))\. (Slutet intervall: [\s\S]*)', r'\2', r'Derivatan är noll för \1.'),
    ('mato1', None, r'En linjär målfunktion får sitt största och minsta värde i ett hörn: beräkna (\\\([\s\S]*?\\\)) i hörnen',
     r'Beräkna \1 i hörnen', 'En linjär målfunktion får sitt största och minsta värde i ett hörn.'),
    ('mato1', '2.1703', r'(Derivera term för term: \\\([\s\S]*?\\\)), med variabeln \\\(t\\\) i stället för \\\(x\\\)', r'\1', r'Här heter variabeln \(t\).'),
    ('mato1', '4.857', r'(Efter \\\(t\\\) timmar har båtarna kört [\s\S]*? km)\. (Cosinussatsen[\s\S]*)', r'\2', r'\1.'),
    ('mato1', '4.846', r'Undersök den största vinkeln, mitt emot 10 cm\. (Cosinussatsen[\s\S]*)', r'\1', 'Den största vinkeln ligger mitt emot sidan 10 cm.'),
    ('mato1', '3.1481', r'Läget \\\(s\(t\)\\\) är en primitiv funktion till \\\(v\(t\)\\\)\. (Primitiv funktion[\s\S]*)', r'\1',
     r'Läget \(s(t)\) är en primitiv funktion till \(v(t)\).'),
]
RUB = re.compile(r'<p class="facit-rubrik">((?:(?!</p>)[\s\S])*)</p>')


def satt(men):
    if men.startswith('[['):
        return '<div class="facit-matte">\\[' + men[2:-2].replace(r'\dfrac', r'\frac') + '\\]</div>'
    return '<p>' + men + '</p>' if men else ''


def ny(kurs, uid, s, traff):
    def byt(m):
        r = m.group(1)
        for i, (k, u, mon, rub, men) in enumerate(REGLER):
            if k != kurs or (u and u != uid):
                continue
            t = re.fullmatch(mon, r)
            if t:
                traff.add(i)
                # En grupp (\1, \2) sätts in från träffen, övrig text är ordagrann LaTeX.
                fyll = lambda x: re.sub(r'\\([12])(?![0-9])', lambda g: t.group(int(g.group(1))), x) if t.groups() else x
                return '<p class="facit-rubrik">' + fyll(rub) + '</p>' + satt(fyll(men))
        return m.group(0)
    s = RUB.sub(byt, s)
    if kurs == 'mato1':
        s = re.sub(r'\bZ\((\d+);(\d+)\)', r'Z(\1,\2)', s)
    return s


def main(skriv, ex):
    traff = set()
    for kurs in ('fy1', 'mato1'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q = k.kopia(uid)
            for o in [q] + [d for d in q.get('spelDelar') or [] if isinstance(d, dict)]:
                if isinstance(o.get('s'), str):
                    n = ny(kurs, uid, o['s'], traff)
                    if n != o['s'] and ex and o is q:
                        for m in RUB.finditer(n):
                            if m.group(0) not in o['s'] or '</p><p>' in n[m.end() - 4:m.end() + 3]:
                                if n[m.start():m.end() + 40] not in o['s']:
                                    print(kurs, uid, '|', re.sub(r'<[^>]+>', '/', n[m.start():m.end() + 170]))
                    o['s'] = n
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
    if not skriv and ex:
        for i, r in enumerate(REGLER):
            if i not in traff:
                print('EJ', r[0], r[1], r[3][:80])


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--ex' in sys.argv)
