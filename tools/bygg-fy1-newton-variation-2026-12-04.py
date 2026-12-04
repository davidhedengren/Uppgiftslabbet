"""Fy1 kapitel 4: nya varierade kort i Newtons tredje lag, tyngdkraft och Newtons andra lag (2026-12-04).

Användaren 2026-12-04: ”fortsätt lägg till flera uppgifter i olika områden för att elever inte ska känna att de får
samma uppgifter hela tiden i kunskapsgymmet … variera kontext och vad man ska bestämma … inga malluppgifter”.
Områdena följer planeringen (v.49 Newtons andra lag, v.50 tredje lagen, v.51 tyngdkraft). Varje kort har ett eget
sammanhang; facit följer agent/FACITMALL.md och språket SPRAKOMSKRIVNING_INSTRUKTION.md. Tabellvärden (g på månen och
Mars, jordens massa, vattnets densitet) står bara i kgInstruktion. Logg: agent/FY1_NEWTON_VARIATION_2026-12-04.md.
python tools/bygg-fy1-newton-variation-2026-12-04.py [--skriv]"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, '..', 'uppgifter.js')
G = 9.82

# ---------------------------------------------------------------- facit och figurer


def facit(steg, svar):
    li = []
    for rub, kropp in steg:
        inre = ''
        for k in ([kropp] if isinstance(kropp, str) else kropp):
            if not k:
                continue
            inre += f'<div class="facit-matte">\\[{k[2:]}\\]</div>' if k.startswith('$$') else f'<p>{k}</p>'
        li.append(f'<li><p class="facit-rubrik">{rub}</p>{inre}</li>')
    return ('<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">' + ''.join(li) +
            f'</ol><p class="facit-svar"><strong>Svar:</strong> {svar}</p></div>')


T3 = 'Newtons tredje lag: \\(\\vec F_{A\\text{ på }B}=-\\vec F_{B\\text{ på }A}\\)'
N2L = 'Newtons andra lag: \\(F_{\\text{res}}=ma\\)'
TYN = 'Tyngdkraft: \\(F_g=mg\\)'


def etikett(x, y, txt, farg='#203746', stl=14, anchor='middle'):
    b = len(txt) * (stl * 0.6) + 8
    x0 = x - b / 2 if anchor == 'middle' else (x - 4 if anchor == 'start' else x - b + 4)
    return (f'<rect x="{x0:.1f}" y="{y - stl:.1f}" width="{b:.1f}" height="{stl + 6:.1f}" fill="#fff"/>'
            f'<text x="{x:.1f}" y="{y:.1f}" fill="{farg}" font-family="Arial,sans-serif" font-size="{stl}" '
            f'text-anchor="{anchor}" font-weight="bold">{txt}</text>')


def pil(x1, y1, x2, y2, farg='#b13b19', w=3):
    import math
    v = math.atan2(y2 - y1, x2 - x1)
    a = (x2 - 11 * math.cos(v) + 5 * math.sin(v), y2 - 11 * math.sin(v) - 5 * math.cos(v))
    b = (x2 - 11 * math.cos(v) - 5 * math.sin(v), y2 - 11 * math.sin(v) + 5 * math.cos(v))
    sx, sy = x2 - 10 * math.cos(v), y2 - 10 * math.sin(v)
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{sx:.1f}" y2="{sy:.1f}" stroke="{farg}" stroke-width="{w}"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="{farg}"/>')


def svg(b, h, inre, alt):
    return (f'<span class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {b} {h}" width="{b}" height="{h}" '
            f'role="img" aria-label="{alt}" style="max-width:100%;height:auto"><title>{alt}</title>'
            f'<rect width="{b}" height="{h}" fill="#fff"/>{inre}</svg></span>')


def mark(b, y):
    return (f'<rect x="0" y="{y}" width="{b}" height="30" fill="#f3f7fa"/>'
            f'<line x1="0" y1="{y}" x2="{b}" y2="{y}" stroke="#b7cad6" stroke-width="2"/>')


def lada(x, y, b, h, txt, farg='#5b9bd5'):
    return (f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="3" fill="{farg}" stroke="#203746" stroke-width="1.6"/>'
            + etikett(x + b / 2, y + h / 2 + 5, txt, stl=13))


def fig_kloss_tva_krafter():
    inre = mark(440, 130) + lada(170, 75, 100, 55, '6,0 kg') + pil(270, 102, 380, 102) + etikett(330, 90, '50 N')
    inre += pil(170, 102, 90, 102) + etikett(125, 90, '20 N')
    return svg(440, 160, inre, 'En låda med massan 6,0 kg på ett golv dras åt höger med 50 N och åt vänster med 20 N.')


def fig_ballong():
    inre = '<ellipse cx="180" cy="95" rx="42" ry="52" fill="#e8a33d" stroke="#203746" stroke-width="1.6"/>'
    inre += '<line x1="180" y1="147" x2="180" y2="175" stroke="#203746" stroke-width="1.5"/>'
    inre += pil(180, 43, 180, 8) + etikett(232, 30, 'lyftkraft 9,0 N', stl=13, anchor='start')
    inre += pil(180, 150, 180, 215, farg='#2e6f40') + etikett(232, 205, 'tyngdkraft 5,0 N', farg='#2e6f40', stl=13, anchor='start')
    return svg(400, 230, inre, 'En heliumballong. Lyftkraften 9,0 N är riktad uppåt och tyngdkraften 5,0 N nedåt.')


def fig_kraftmatare():
    inre = '<line x1="160" y1="5" x2="160" y2="22" stroke="#203746" stroke-width="2"/>'
    inre += '<rect x="140" y="22" width="40" height="190" rx="6" fill="#eef3f7" stroke="#203746" stroke-width="1.6"/>'
    for n in range(11):
        y = 35 + n * 16
        inre += f'<line x1="150" y1="{y}" x2="{165 if n % 2 == 0 else 158}" y2="{y}" stroke="#203746" stroke-width="1.4"/>'
        if n % 2 == 0:
            inre += f'<text x="190" y="{y + 4}" fill="#203746" font-family="Arial,sans-serif" font-size="12">{n}</text>'
    inre += '<text x="214" y="27" fill="#203746" font-family="Arial,sans-serif" font-size="12">N</text>'
    yp = 35 + 6 * 16
    inre += f'<polygon points="146,{yp} 136,{yp - 6} 136,{yp + 6}" fill="#b13b19"/><line x1="146" y1="{yp}" x2="170" y2="{yp}" stroke="#b13b19" stroke-width="2.4"/>'
    inre += '<line x1="160" y1="212" x2="160" y2="232" stroke="#203746" stroke-width="2"/>'
    inre += '<rect x="138" y="232" width="44" height="34" rx="4" fill="#8a96a3" stroke="#203746" stroke-width="1.6"/>'
    return svg(300, 280, inre, 'En kraftmätare med skala från 0 till 10 N. Visaren står vid 6 N. En vikt hänger i mätaren.')


def fig_krock():
    inre = mark(480, 130)
    inre += lada(60, 90, 110, 40, 'bil', farg='#5b9bd5') + lada(190, 60, 200, 70, 'lastbil', farg='#9aa9b6')
    inre += pil(186, 100, 120, 100) + etikett(150, 82, '60 kN')
    inre += pil(174, 116, 240, 116, farg='#2e6f40') + etikett(214, 148, '60 kN', farg='#2e6f40')
    return svg(480, 165, inre, 'En bil och en lastbil i en krock. Lastbilen påverkar bilen med 60 kN och bilen påverkar lastbilen med 60 kN åt motsatt håll.')


def fig_ladror():
    inre = mark(460, 130) + lada(130, 65, 90, 65, '25 kg') + lada(220, 85, 70, 45, '15 kg', farg='#7fb3e0')
    inre += pil(40, 98, 128, 98) + etikett(80, 86, '120 N')
    return svg(460, 160, inre, 'En låda på 25 kg skjuts åt höger med 120 N. Den trycker på en låda på 15 kg som står framför.')


def fig_magneter():
    inre = mark(460, 130)
    inre += lada(90, 85, 110, 45, 'A 0,50 kg') + lada(260, 85, 110, 45, 'B 0,80 kg', farg='#7fb3e0')
    inre += '<rect x="196" y="92" width="14" height="22" fill="#c0392b"/><rect x="250" y="92" width="14" height="22" fill="#2c6fbb"/>'
    return svg(460, 160, inre, 'Två vagnar med magneter som stöter bort varandra. Vagn A har massan 0,50 kg och vagn B massan 0,80 kg.')


# ---------------------------------------------------------------- kort

NY = []


def kort(id_, omr, familj, nyckel, typ, tn, t, s, h, formaga, svar=None, alt=None, kg=None, niva=None, delar=None):
    niva = niva or {1: 'E', 2: 'E', 3: 'C'}[tn]
    u = {'id': id_, 'kap': 4, 'omr': omr, 'niva': niva, 'typ': typ,
         'poang': {'E': '(1/0/0)', 'C': '(0/1/0)', 'A': '(0/0/1)'}[niva], 't': t}
    if kg:
        u['kgInstruktion'] = kg
    u.update({'s': s, 'familj': familj, 'familjNyckel': nyckel, 'formaga': formaga, 'ledtrad': h,
              'traningsniva': tn, 'arbetsinsats': 1 if tn < 3 else 2, 'miniräknare': True, 'geogebra': False, 'spel': True})
    if alt:
        assert sum(a['ratt'] for a in alt) == 1, id_
        u.update({'visaAlternativ': True, 'självrättning': True, 'svarstyp': 'alternativ', 'alternativ': alt,
                  'rättSvar': None, 'tolerans': None})
    elif delar:
        u.update({'självrättning': [True] * len(delar), 'svarstyp': 'flera_delar',
                  'rättSvar': [float(f'{d[0]:.12g}') for d in delar], 'tolerans': [abs(d[0]) * 0.01 for d in delar],
                  'svarFormat': ['numeriskt'] * len(delar), 'svarEnhet': [d[1] for d in delar],
                  'svarVardesiffror': [d[2] for d in delar], 'svarsstruktur': 'ordnad', 'svarEtiketter': [d[3] for d in delar]})
    else:
        v, enh, vs = svar
        u.update({'självrättning': True, 'svarstyp': 'numeriskt', 'svarFormat': 'numeriskt',
                  'rättSvar': float(f'{v:.12g}') if not float(v).is_integer() else int(v),
                  'tolerans': 0 if vs is None else float(f'{abs(v) * 0.01:.6g}')})
        if vs:
            u['svarVardesiffror'] = vs
        if enh:
            u['svarEnhet'] = enh
    NY.append(u)


def A(txt, ratt, komm):
    return {'txt': txt, 'ratt': ratt, 'kommentar': komm}


KM = ('Kraft och motkraft', 'newton3__kraft_och_motkraft')
TR = ('Tredje lagen och rörelse', 'newton3__tredje_lagen_och_rorelse')
MT = ('Massa och tyngd', 'tyngdkraft__massa_och_tyngd')
FM = ('F = ma', 'newton2__f_ma')
B, P, PL = ['begrepp'], ['procedur'], ['procedur', 'problemlösning']

# ======================== Newtons tredje lag ========================
kort('4.1020', 'newton3', *KM, 'hammare som slår i en spik', 1,
     '<p>En snickare slår i en spik med hammaren. Hammaren påverkar spiken med kraften 350 N. Hur stor kraft påverkar spiken hammaren med?</p>',
     facit([(T3, '$$F_{\\text{spik på hammare}}=F_{\\text{hammare på spik}}=350\\ \\mathrm N')], '350 N.'),
     '<p>Hammaren och spiken påverkar varandra. Vad säger tredje lagen om de två krafterna?</p>', B, svar=(350, 'N', 2))
kort('4.1021', 'newton3', *KM, 'vad som driver en bil framåt', 1,
     '<p>En bil accelererar på en torr väg. Vilken kraft är det som driver bilen framåt?</p>',
     facit([('Däcken trycker bakåt mot vägen', 'Hjulen snurrar och däcken trycker vägen bakåt.'),
            (T3, 'Vägen trycker då däcken framåt med en lika stor friktionskraft. Det är den kraften som verkar på bilen och driver den framåt.')],
           'Vägens friktionskraft framåt på däcken.'),
     '<p>Motorn får hjulen att snurra. Vad gör däcken mot vägen, och vad gör vägen tillbaka?</p>', B,
     alt=[A('Motorns kraft på bilen', False, 'Motorn sitter i bilen. En del av bilen kan inte ensam driva hela bilen framåt.'),
          A('Vägens friktionskraft framåt på däcken', True, 'Rätt. Det är motkraften till däckens kraft bakåt på vägen.'),
          A('Däckens kraft bakåt på vägen', False, 'Den kraften verkar på vägen, inte på bilen.'),
          A('Luftens kraft på bilens baksida', False, 'Luftmotståndet bromsar bilen.')])
kort('4.1022', 'newton3', *KM, 'simmare som tar fart från bassängväggen', 1,
     '<p>En simmare vänder vid bassängväggen och sparkar ifrån med fötterna. Vad är det som får simmaren att röra sig bort från väggen?</p>',
     facit([(T3, 'Fötterna trycker på väggen. Väggen trycker tillbaka på fötterna med en lika stor kraft åt motsatt håll, och den kraften verkar på simmaren.')],
           'Väggens kraft på simmarens fötter.'),
     '<p>Vilken kraft verkar på simmaren och inte på väggen?</p>', B,
     alt=[A('Simmarens kraft på väggen', False, 'Den kraften verkar på väggen. Den kan inte ändra simmarens rörelse.'),
          A('Vattnets lyftkraft', False, 'Lyftkraften är riktad uppåt och får inte simmaren att röra sig bort från väggen.'),
          A('Väggens kraft på simmarens fötter', True, 'Rätt. Det är motkraften till fötternas kraft på väggen.'),
          A('Tyngdkraften', False, 'Tyngdkraften är riktad nedåt.')])
kort('4.1023', 'newton3', *KM, 'gymnast som trycker ifrån golvet', 1,
     '<p>I början av ett upphopp trycker en gymnast mot golvet med kraften 1 240 N. Hur stor kraft trycker golvet på gymnasten med?</p>',
     facit([(T3, '$$F_{\\text{golv på gymnast}}=F_{\\text{gymnast på golv}}=1\\,240\\ \\mathrm N')], '1 240 N, riktad uppåt.'),
     '<p>Gymnasten och golvet påverkar varandra med lika stora krafter.</p>', B, svar=(1240, 'N', 3))
kort('4.1024', 'newton3', *KM, 'motkraft till tyngdkraften på en bok', 1,
     '<p>En bok ligger stilla på ett bord. Jorden drar boken nedåt med tyngdkraften. Vilken kraft är motkraften till tyngdkraften enligt Newtons tredje lag?</p>',
     facit([(T3, 'Tyngdkraften är jordens kraft på boken. Motkraften är bokens kraft på jorden, lika stor och riktad uppåt.'),
            ('Normalkraften är ingen motkraft', 'Bordets normalkraft verkar också på boken. Den tar ut tyngdkraften, men är en annan växelverkan.')],
           'Bokens dragningskraft på jorden.'),
     '<p>Tyngdkraften är en kraft mellan boken och jorden. Motkraften verkar på det andra föremålet.</p>', B,
     alt=[A('Bordets normalkraft uppåt på boken', False, 'Den verkar på boken, samma föremål som tyngdkraften. Motkrafter verkar på olika föremål.'),
          A('Bokens tryck nedåt på bordet', False, 'Det är motkraften till normalkraften.'),
          A('Bordets tyngdkraft', False, 'Den verkar på bordet och har inget med boken att göra.'),
          A('Bokens dragningskraft på jorden', True, 'Rätt. Boken drar jorden uppåt lika mycket som jorden drar boken nedåt.')])
kort('4.1025', 'newton3', *KM, 'dragkamp där repet står still', 1,
     '<p>I en dragkamp drar lag A i repet med 800 N. Repet står still. Hur stor kraft drar repet i lag A med?</p>',
     facit([(T3, ['Lag A drar i repet och repet drar lika hårt tillbaka i lag A.', '$$F=800\\ \\mathrm N'])], '800 N.'),
     '<p>Lag A och repet påverkar varandra.</p>', B, svar=(800, 'N', 2))
kort('4.1026', 'newton3', *KM, 'äpplets dragningskraft på jorden', 2,
     '<p>Ett äpple med massan 0,20 kg hänger på en gren. Hur stor kraft drar äpplet i jorden med?</p>',
     facit([(TYN + ' för jordens kraft på äpplet', '$$F_g=0{,}20\\cdot9{,}82\\approx1{,}96\\ \\mathrm N'),
            (T3, 'Äpplet drar jorden med en lika stor kraft, riktad uppåt mot äpplet.')], '2,0 N.'),
     '<p>Börja med jordens kraft på äpplet. Vad säger tredje lagen om motkraften?</p>', ['begrepp', 'procedur'], svar=(0.20 * G, 'N', 2))
kort('4.1027', 'newton3', *TR, 'astronaut som skjuter ifrån en satellit', 2,
     '<p>En astronaut med massan 90 kg arbetar ute i rymden. Hon skjuter ifrån en satellit med massan 450 kg med kraften 180 N. Hur stor acceleration får satelliten?</p>',
     facit([(T3, 'Satelliten påverkas av lika stor kraft som astronauten trycker med, 180 N.'),
            (N2L + ' för satelliten', '$$a=\\frac{F}{m}=\\frac{180}{450}=0{,}40\\ \\mathrm{m/s^2}')], '0,40 m/s².'),
     '<p>Vilken kraft verkar på satelliten? Använd satellitens massa.</p>', P, svar=(180 / 450, 'm/s²', 2))
kort('4.1028', 'newton3', *TR, 'skateboardåkare som knuffar en kompis', 2,
     '<p>Liam och Noor står still på var sin skateboard. Liam har massan 55 kg och Noor 75 kg. Liam knuffar Noor med kraften 110 N. Hur stor acceleration får Noor?</p>',
     facit([('Givet och sökt', ['$$\\begin{aligned}&F=110\\ \\mathrm N\\\\&m_{\\text{Noor}}=75\\ \\mathrm{kg}\\end{aligned}', 'Sökt: Noors acceleration.']),
            (N2L + ' för Noor', '$$a=\\frac{110}{75}\\approx1{,}47\\ \\mathrm{m/s^2}')], '1,5 m/s².'),
     '<p>Kraften på Noor är 110 N. Vilken massa ska du dela med?</p>', P, svar=(110 / 75, 'm/s²', 2))
kort('4.1029', 'newton3', *TR, 'lastbilens retardation i en krock', 2,
     '<p>En bil med massan 1 200 kg krockar med en lastbil med massan 9 000 kg. Under krocken påverkar lastbilen bilen med kraften 60 kN.</p>'
     + fig_krock() + '<p>Hur stor acceleration får lastbilen?</p>',
     facit([(T3, 'Bilen påverkar lastbilen med lika stor kraft, 60 kN, åt motsatt håll.'),
            (N2L + ' för lastbilen', '$$a=\\frac{60\\,000}{9\\,000}\\approx6{,}7\\ \\mathrm{m/s^2}')], '6,7 m/s².'),
     '<p>Krafterna är lika stora, men massorna är olika.</p>', P, svar=(60000 / 9000, 'm/s²', 2))
kort('4.1030', 'newton3', *TR, 'bowlingklot som träffar en kägla', 2,
     '<p>Ett bowlingklot med massan 6,0 kg träffar en kägla med massan 1,5 kg. Hur många gånger större acceleration får käglan än klotet under stöten?</p>',
     facit([(T3, 'Klotet och käglan påverkar varandra med lika stora krafter \\(F\\).'),
            (N2L + ' för båda', '$$\\frac{a_{\\text{kägla}}}{a_{\\text{klot}}}=\\frac{F/1{,}5}{F/6{,}0}=\\frac{6{,}0}{1{,}5}=4{,}0')], '4,0 gånger.'),
     '<p>Kraften är lika stor på båda. Hur beror accelerationen på massan?</p>', ['begrepp', 'procedur'], svar=(4.0, None, 2))
kort('4.1031', 'newton3', *TR, 'gevärets rekyl', 2,
     '<p>När en kula skjuts iväg trycker krutgaserna kulan framåt i pipan med kraften 2,4 kN. Geväret har massan 4,2 kg. Hur stor acceleration får geväret bakåt medan kulan är i pipan?</p>',
     facit([(T3, 'Gaserna trycker lika hårt bakåt på geväret, 2,4 kN.'),
            (N2L + ' för geväret', '$$a=\\frac{2\\,400}{4{,}2}\\approx571\\ \\mathrm{m/s^2}')], 'Ungefär 570 m/s².'),
     '<p>Gaserna trycker åt båda hållen. Vilken massa påverkas av kraften bakåt?</p>', P, svar=(2400 / 4.2, 'm/s²', 2))
kort('4.1032', 'newton3', *KM, 'lampans kraft i sladden', 2,
     '<p>En taklampa med massan 2,5 kg hänger stilla i en sladd. Hur stor kraft drar lampan i sladden med?</p>',
     facit([('Lampan är i jämvikt', 'Sladden drar lampan uppåt lika hårt som tyngdkraften drar nedåt.'),
            (TYN, '$$F_{\\text{sladd på lampa}}=2{,}5\\cdot9{,}82\\approx24{,}6\\ \\mathrm N'),
            (T3, 'Lampan drar i sladden med lika stor kraft nedåt.')], '25 N.'),
     '<p>Hur stor kraft måste sladden dra lampan med för att den ska hänga stilla?</p>', ['begrepp', 'procedur'], svar=(2.5 * G, 'N', 2))
kort('4.1033', 'newton3', *KM, 'kraften från en person på golvet', 2,
     '<p>Moa har massan 62 kg och står stilla på golvet. Hur stor kraft trycker hon på golvet med?</p>',
     facit([('Golvets normalkraft balanserar tyngdkraften', '$$F_N=mg=62\\cdot9{,}82\\approx609\\ \\mathrm N'),
            (T3, 'Moa trycker på golvet lika hårt som golvet trycker på henne.')], '610 N.'),
     '<p>Hur stor är golvets kraft på Moa? Vad säger tredje lagen om hennes kraft på golvet?</p>', ['begrepp', 'procedur'], svar=(62 * G, 'N', 2))
kort('4.1034', 'newton3', *TR, 'raketmotor i rymden', 2,
     '<p>En liten rymdfarkost med massan 240 kg befinner sig långt ute i rymden. Dess raketmotor stöter ut gas bakåt med kraften 3,6 kN. Hur stor acceleration får farkosten?</p>',
     facit([(T3, 'Gasen trycker farkosten framåt med lika stor kraft, 3,6 kN.'),
            (N2L, '$$a=\\frac{3\\,600}{240}=15\\ \\mathrm{m/s^2}')], '15 m/s².'),
     '<p>Motorn trycker gasen bakåt. Vad gör gasen med farkosten?</p>', P, svar=(15, 'm/s²', 2))
kort('4.1035', 'newton3', *TR, 'två vagnar med magneter', 2,
     '<p>Två vagnar med magneter stöter bort varandra.</p>' + fig_magneter()
     + '<p>Vagn A får accelerationen 1,2 m/s². Hur stor acceleration får vagn B? Bortse från friktionen.</p>',
     facit([(N2L + ' för vagn A', '$$F=0{,}50\\cdot1{,}2=0{,}60\\ \\mathrm N'),
            (T3, 'Vagn B påverkas av lika stor kraft, 0,60 N.'),
            ('Accelerationen för vagn B', '$$a_B=\\frac{0{,}60}{0{,}80}=0{,}75\\ \\mathrm{m/s^2}')], '0,75 m/s².'),
     '<p>Ta reda på kraften på vagn A först.</p>', P, svar=(0.75, 'm/s²', 2))
kort('4.1036', 'newton3', *TR, 'hopp från en eka', 2,
     '<p>Erik har massan 70 kg och hoppar i land från en eka med massan 35 kg. Ekan ligger stilla innan. Under hoppet trycker Erik på ekan med kraften 420 N bakåt. Bortse från vattnets motstånd.</p><p>Hur stor acceleration får ekan och hur stor får Erik?</p>',
     facit([(T3, 'Ekan trycker Erik framåt med 420 N, och Erik trycker ekan bakåt med 420 N.'),
            (N2L + ' för var och en', '$$\\begin{aligned}&a_{\\text{eka}}=\\frac{420}{35}=12\\ \\mathrm{m/s^2}\\\\&a_{\\text{Erik}}=\\frac{420}{70}=6{,}0\\ \\mathrm{m/s^2}\\end{aligned}')],
           'Ekan 12 m/s² bakåt och Erik 6,0 m/s² framåt.'),
     '<p>Båda påverkas av 420 N. Vem har minst massa?</p>', P, delar=[(12, 'm/s²', 2, 'Ekan'), (6, 'm/s²', 2, 'Erik')])
kort('4.1037', 'newton3', *TR, 'farter efter en knuff på isen', 3,
     '<p>Ida och Max står stilla på isen och knuffar ifrån varandra. Ida har massan 50 kg och Max 75 kg. Efter knuffen glider Ida med farten 1,8 m/s. Vilken fart får Max? Friktionen mot isen är försumbar.</p>',
     facit([(T3, 'Under knuffen påverkas Ida och Max av lika stora krafter under lika lång tid.'),
            (N2L + ' och \\(v=at\\)', '$$v=\\frac{F}{m}\\,t\\quad\\Rightarrow\\quad mv\\ \\text{är lika för båda}'),
            ('Lös ut Max fart', '$$v_{\\text{Max}}=\\frac{50\\cdot1{,}8}{75}=1{,}2\\ \\mathrm{m/s}')], '1,2 m/s.'),
     '<p>Kraften och tiden är lika för båda. Hur beror farten då på massan?</p>', PL, svar=(1.2, 'm/s', 2))
kort('4.1038', 'newton3', *TR, 'bil som knuffar en bil utan motor', 3,
     '<p>En bil med massan 1 200 kg knuffar en bil utan fungerande motor framför sig. Den knuffade bilen har massan 900 kg. Båda accelererar med 0,50 m/s². Bortse från friktion och luftmotstånd.</p><p>Hur stor kraft trycker den främre bilen på den bakre med?</p>',
     facit([(N2L + ' för den främre bilen', ['Den enda kraften framåt på den främre bilen kommer från den bakre bilen.', '$$F=900\\cdot0{,}50=450\\ \\mathrm N']),
            (T3, 'Den främre bilen trycker tillbaka på den bakre med lika stor kraft.')], '450 N.'),
     '<p>Frilägg den främre bilen. Vilken kraft ger den accelerationen 0,50 m/s²?</p>', PL, svar=(450, 'N', 2))
kort('4.1039', 'newton3', *TR, 'kraften mellan lok och vagn', 3,
     '<p>Ett lok drar två godsvagnar som har massan 20 ton vardera. Tåget accelererar med 0,30 m/s². Bortse från motståndskrafter.</p><p>Hur stor kraft drar den första vagnen i loket med?</p>',
     facit([(N2L + ' för båda vagnarna tillsammans', '$$F=40\\,000\\cdot0{,}30=12\\,000\\ \\mathrm N'),
            (T3, 'Loket drar vagnarna framåt med 12 kN, så den första vagnen drar loket bakåt med 12 kN.')], '12 000 N, alltså 12 kN.'),
     '<p>Kopplingen mellan loket och den första vagnen ska accelerera båda vagnarna.</p>', PL, svar=(12000, 'N', 2))
kort('4.1040', 'newton3', *TR, 'två lådor som skjuts på ett golv', 3,
     '<p>Två lådor står intill varandra på ett golv där friktionen är försumbar. Du skjuter på den tyngre lådan.</p>' + fig_ladror()
     + '<p>Hur stor kraft trycker den lättare lådan på den tyngre med?</p>',
     facit([(N2L + ' för båda lådorna', '$$a=\\frac{120}{25+15}=3{,}0\\ \\mathrm{m/s^2}'),
            ('Den lätta lådan accelereras bara av den tunga', '$$F=15\\cdot3{,}0=45\\ \\mathrm N'),
            (T3, 'Den lätta lådan trycker tillbaka på den tunga med 45 N.')], '45 N.'),
     '<p>Räkna först ut den gemensamma accelerationen. Vilken kraft behövs för den lätta lådan?</p>', PL, svar=(45, 'N', 2))
kort('4.1041', 'newton3', *TR, 'astronaut som kastar en verktygslåda', 3,
     '<p>En astronaut med massan 80 kg (med dräkt) svävar stilla i rymden. Hon kastar en verktygslåda med massan 4,0 kg. Kastet varar i 0,40 s och lådan får farten 3,0 m/s. Vilken fart får astronauten?</p>',
     facit([('Lådans acceleration och kraften på den', '$$a=\\frac{3{,}0}{0{,}40}=7{,}5\\ \\mathrm{m/s^2},\\quad F=4{,}0\\cdot7{,}5=30\\ \\mathrm N'),
            (T3, 'Lådan trycker astronauten bakåt med 30 N under samma 0,40 s.'),
            (N2L + ' och hastighetsformeln \\(v=at\\)', '$$a=\\frac{30}{80}=0{,}375\\ \\mathrm{m/s^2},\\quad v=0{,}375\\cdot0{,}40=0{,}15\\ \\mathrm{m/s}')], '0,15 m/s.'),
     '<p>Hur stor kraft behövs för att ge lådan farten 3,0 m/s på 0,40 s?</p>', PL, svar=(0.15, 'm/s', 2))
kort('4.1042', 'newton3', *TR, 'hästen och vagnen', 3,
     '<p>En häst drar en vagn. Enligt tredje lagen drar vagnen lika hårt bakåt i hästen som hästen drar framåt i vagnen. Varför kan hästen och vagnen ändå komma igång?</p>',
     facit([('Kraft och motkraft verkar på olika föremål', 'Hästens kraft verkar på vagnen och vagnens kraft på hästen. De tar inte ut varandra.'),
            ('Frilägg hästen', 'Hästen trycker hovarna bakåt mot marken. Marken trycker hästen framåt (tredje lagen). Om den kraften är större än vagnens kraft bakåt accelererar hästen.')],
           'Marken trycker hästen framåt med en större kraft än vagnen drar bakåt.'),
     '<p>Titta på alla krafter som verkar på hästen, inte bara kraften från vagnen.</p>', ['begrepp', 'problemlösning'],
     alt=[A('Hästen drar egentligen lite hårdare än vagnen', False, 'Kraft och motkraft är alltid exakt lika stora.'),
          A('Krafterna tar ut varandra, så de kommer igång av farten de redan har', False, 'De står stilla från början. Krafterna verkar dessutom på olika föremål och tar inte ut varandra.'),
          A('Marken trycker hästen framåt med en större kraft än vagnen drar bakåt', True, 'Rätt. Resultanten på hästen är framåt.'),
          A('Tredje lagen gäller inte när föremålen rör sig', False, 'Tredje lagen gäller alltid.')])
kort('4.1043', 'newton3', *TR, 'personvåg vid ett upphopp', 3,
     '<p>Saga har massan 60 kg och står på en personvåg som mäter kraft. När hon trycker ifrån för att hoppa visar vågen ett ögonblick 900 N. Hur stor acceleration har Saga då?</p>',
     facit([(T3, 'Saga trycker på vågen med 900 N, så vågen trycker Saga uppåt med 900 N.'),
            (TYN, '$$F_g=60\\cdot9{,}82\\approx589\\ \\mathrm N'),
            (N2L + ', uppåt positivt', '$$a=\\frac{900-589}{60}\\approx5{,}2\\ \\mathrm{m/s^2}')], '5,2 m/s² uppåt.'),
     '<p>Vilka två krafter verkar på Saga? Vilken av dem kan du få från vågens utslag?</p>', PL, svar=((900 - 60 * G) / 60, 'm/s²', 2))
kort('4.1044', 'newton3', *TR, 'jordens acceleration mot ett fallande äpple', 3,
     '<p>Ett äpple med massan 0,20 kg faller från ett träd. Äpplet drar jorden mot sig med lika stor kraft som jorden drar i äpplet. Hur stor acceleration får jorden mot äpplet?</p>',
     facit([(TYN + ' på äpplet', '$$F=0{,}20\\cdot9{,}82\\approx1{,}96\\ \\mathrm N'),
            (T3, 'Jorden dras mot äpplet med 1,96 N.'),
            (N2L + ' för jorden', ['Jordens massa är \\(5{,}97\\cdot10^{24}\\) kg.', '$$a=\\frac{1{,}96}{5{,}97\\cdot10^{24}}\\approx3{,}3\\cdot10^{-25}\\ \\mathrm{m/s^2}'])],
           '\\(3{,}3\\cdot10^{-25}\\) m/s², alltså omärkligt.'),
     '<p>Kraften är lika stor åt båda hållen. Slå upp jordens massa.</p>', PL, svar=(0.20 * G / 5.97e24, 'm/s²', 2),
     kg='Jordens massa är 5,97·10²⁴ kg.')

# ======================== Tyngdkraft ========================
kort('4.1050', 'tyngdkraft', *MT, 'tyngd för en ryggsäck', 1,
     '<p>En ryggsäck har massan 8,5 kg. Hur stor är tyngdkraften på ryggsäcken?</p>',
     facit([(TYN, '$$F_g=8{,}5\\cdot9{,}82\\approx83\\ \\mathrm N')], '83 N.'),
     '<p>Multiplicera massan med tyngdaccelerationen.</p>', P, svar=(8.5 * G, 'N', 2))
kort('4.1051', 'tyngdkraft', *MT, 'bilens massa ur tyngdkraften', 1,
     '<p>Tyngdkraften på en bil är 14,2 kN. Vilken massa har bilen?</p>',
     facit([(TYN + ', lös ut \\(m\\)', '$$m=\\frac{F_g}{g}=\\frac{14\\,200}{9{,}82}\\approx1\\,450\\ \\mathrm{kg}')], '1 450 kg.'),
     '<p>Gör om kN till N och dela med tyngdaccelerationen.</p>', P, svar=(14200 / G, 'kg', 3))
kort('4.1052', 'tyngdkraft', *MT, 'massa och tyngd på månen', 1,
     '<p>En astronaut reser från jorden till månen. Vad händer med astronautens massa och tyngd?</p>',
     facit([('Massan är mängden materia', 'Den är densamma var astronauten än befinner sig.'),
            (TYN, 'Tyngdaccelerationen är mindre på månen, så tyngden blir mindre.')], 'Massan är densamma men tyngden blir mindre.'),
     '<p>Vilken av storheterna beror på var man är?</p>', B,
     alt=[A('Både massan och tyngden blir mindre', False, 'Massan ändras inte.'),
          A('Massan blir mindre men tyngden är densamma', False, 'Det är tvärtom.'),
          A('Massan är densamma men tyngden blir mindre', True, 'Rätt.'),
          A('Båda är desamma som på jorden', False, 'Tyngden beror på tyngdaccelerationen, som är mindre på månen.')])
kort('4.1053', 'tyngdkraft', *MT, 'kattens massa ur tyngden', 1,
     '<p>En katt har tyngden 39 N. Vilken massa har katten?</p>',
     facit([(TYN + ', lös ut \\(m\\)', '$$m=\\frac{39}{9{,}82}\\approx4{,}0\\ \\mathrm{kg}')], '4,0 kg.'),
     '<p>Tyngden är massan gånger tyngdaccelerationen.</p>', P, svar=(39 / G, 'kg', 2))
kort('4.1054', 'tyngdkraft', *MT, 'massa ur en kraftmätares utslag', 1,
     '<p>En vikt hänger stilla i en kraftmätare.</p>' + fig_kraftmatare() + '<p>Vilken massa har vikten?</p>',
     facit([('Läs av kraftmätaren', 'Visaren står vid 6,0 N, som är viktens tyngd.'),
            (TYN + ', lös ut \\(m\\)', '$$m=\\frac{6{,}0}{9{,}82}\\approx0{,}61\\ \\mathrm{kg}')], '0,61 kg.'),
     '<p>Kraftmätaren visar viktens tyngd i newton.</p>', P, svar=(6.0 / G, 'kg', 2))
kort('4.1055', 'tyngdkraft', *MT, 'hissens maxlast som tyngd', 1,
     '<p>En hiss får lastas med högst 630 kg. Hur stor tyngdkraft motsvarar det?</p>',
     facit([(TYN, '$$F_g=630\\cdot9{,}82\\approx6\\,190\\ \\mathrm N')], 'Ungefär 6 200 N.'),
     '<p>Hur stor tyngd har 630 kg?</p>', P, svar=(630 * G, 'N', 2))
kort('4.1056', 'tyngdkraft', *MT, 'tyngden av en lastbilslast', 1,
     '<p>En lastbil får lastas med högst 18 ton. Hur stor är tyngdkraften på en full last?</p>',
     facit([('Gör om till kilogram', '$$18\\ \\text{ton}=18\\,000\\ \\mathrm{kg}'),
            (TYN, '$$F_g=18\\,000\\cdot9{,}82\\approx1{,}8\\cdot10^5\\ \\mathrm N')], '\\(1{,}8\\cdot10^{5}\\) N.'),
     '<p>Ett ton är 1 000 kg.</p>', P, svar=(18000 * G, 'N', 2))
kort('4.1057', 'tyngdkraft', *MT, 'astronautens tyngd på månen', 2,
     '<p>En astronaut med utrustning har tyngden 1 150 N på jorden. Hur stor är tyngden på månen?</p>',
     facit([(TYN + ', lös ut massan', '$$m=\\frac{1\\,150}{9{,}82}\\approx117\\ \\mathrm{kg}'),
            ('Tyngden på månen', '$$F_g=117{,}1\\cdot1{,}62\\approx190\\ \\mathrm N')], '190 N.'),
     '<p>Massan är densamma. Räkna ut den först.</p>', P, svar=(1150 / G * 1.62, 'N', 3), kg='Tyngdaccelerationen på månen är 1,62 m/s².')
kort('4.1058', 'tyngdkraft', *MT, 'kraftmätare på månen och jorden', 2,
     '<p>En kraftmätare visar 3,4 N när en sten hänger i den på månen. Vad skulle samma kraftmätare visa med stenen på jorden?</p>',
     facit([(TYN + ' på månen, lös ut \\(m\\)', '$$m=\\frac{3{,}4}{1{,}62}\\approx2{,}10\\ \\mathrm{kg}'),
            ('Tyngden på jorden', '$$F_g=2{,}10\\cdot9{,}82\\approx21\\ \\mathrm N')], '21 N.'),
     '<p>Ta reda på stenens massa med månens tyngdacceleration.</p>', P, svar=(3.4 / 1.62 * G, 'N', 2), kg='Tyngdaccelerationen på månen är 1,62 m/s².')
kort('4.1059', 'tyngdkraft', *MT, 'medelmassa för äpplen i en påse', 2,
     '<p>En påse med 24 äpplen har tyngden 47 N. Själva påsen väger 50 g. Vilken medelmassa har ett äpple?</p>',
     facit([(TYN + ', lös ut massan', '$$m=\\frac{47}{9{,}82}\\approx4{,}79\\ \\mathrm{kg}'),
            ('Dra bort påsen och dela på 24', '$$\\frac{4{,}79-0{,}050}{24}\\approx0{,}197\\ \\mathrm{kg}')], 'Ungefär 0,20 kg, alltså 200 g.'),
     '<p>Räkna ut hela massan först. Påsen ska inte räknas som äpple.</p>', P, svar=((47 / G - 0.05) / 24 * 1000, 'g', 2))
kort('4.1060', 'tyngdkraft', *MT, 'två lådors totala massa', 2,
     '<p>Två lådor har tyngderna 120 N och 85 N. Hur stor massa har lådorna tillsammans?</p>',
     facit([('Lägg ihop tyngderna', '$$F_g=120+85=205\\ \\mathrm N'),
            (TYN + ', lös ut \\(m\\)', '$$m=\\frac{205}{9{,}82}\\approx20{,}9\\ \\mathrm{kg}')], '21 kg.'),
     '<p>Du kan lägga ihop tyngderna först eller massorna efteråt.</p>', P, svar=(205 / G, 'kg', 2))
kort('4.1061', 'tyngdkraft', *MT, 'hantel på jorden och på Mars', 2,
     '<p>En hantel har massan 12 kg. Hur stor är tyngden på jorden och hur stor är den på Mars?</p>',
     facit([(TYN + ' på jorden', '$$F_g=12\\cdot9{,}82\\approx118\\ \\mathrm N'),
            (TYN + ' på Mars', '$$F_g=12\\cdot3{,}71\\approx44{,}5\\ \\mathrm N')], 'Ungefär 120 N på jorden och 45 N på Mars.'),
     '<p>Massan är densamma. Det är tyngdaccelerationen som skiljer.</p>', P,
     delar=[(12 * G, 'N', 2, 'Jorden'), (12 * 3.71, 'N', 2, 'Mars')], kg='Tyngdaccelerationen på Mars är 3,71 m/s².')
kort('4.1062', 'tyngdkraft', *MT, 'tyngd vid Jupiters molntoppar', 2,
     '<p>Vid Jupiters molntoppar är tyngdaccelerationen 24,8 m/s². Hur många gånger större tyngd skulle en person ha där än på jorden?</p>',
     facit([(TYN + ' på båda ställena', '$$\\frac{F_{\\text{Jupiter}}}{F_{\\text{jorden}}}=\\frac{m\\cdot24{,}8}{m\\cdot9{,}82}=\\frac{24{,}8}{9{,}82}\\approx2{,}53')], '2,53 gånger.'),
     '<p>Massan är densamma på båda ställena och tar ut sig.</p>', ['begrepp', 'procedur'], svar=(24.8 / G, None, 3))
kort('4.1063', 'tyngdkraft', *MT, 'tyngden av en full vattenhink', 2,
     '<p>En hink rymmer 10 liter och väger 0,80 kg tom. Hur stor är tyngden när hinken är full med vatten?</p>',
     facit([('Vattnets massa', '10 liter vatten har massan 10 kg.'),
            (TYN + ' för hink och vatten', '$$F_g=(10+0{,}80)\\cdot9{,}82\\approx106\\ \\mathrm N')], 'Ungefär 110 N.'),
     '<p>Hur mycket väger 1 liter vatten?</p>', P, svar=(10.8 * G, 'N', 2), kg='Vattnets densitet är 1,00 kg/liter.')
kort('4.1064', 'tyngdkraft', *MT, 'balansvåg och personvåg på månen', 2,
     '<p>En balansvåg jämför ett föremåls massa med kända vikter. En personvåg mäter hur hårt man trycker på den. Båda vågarna tas med till månen. Vilken av dem visar samma värde för ett föremål som på jorden?</p>',
     facit([('Balansvågen jämför två massor', 'Både föremålet och vikterna får mindre tyngd på månen, lika mycket mindre. Vågen väger därför jämnt vid samma massa.'),
            ('Personvågen mäter en kraft', 'Tyngden är mindre på månen, så personvågen visar mindre.')], 'Balansvågen.'),
     '<p>Vilken våg påverkas av att tyngdaccelerationen är mindre?</p>', B,
     alt=[A('Personvågen', False, 'Den mäter kraften mot vågen, och tyngden är mindre på månen.'),
          A('Balansvågen', True, 'Rätt. Båda sidor påverkas lika mycket av den lägre tyngdaccelerationen.'),
          A('Båda vågarna', False, 'Personvågen visar mindre på månen.'),
          A('Ingen av vågarna', False, 'Balansvågen visar samma massa.')])
kort('4.1065', 'tyngdkraft', *MT, 'vilken himlakropp ger en viss tyngd', 2,
     '<p>En rymdsond har massan 720 kg. På vilken himlakropp har den tyngden ungefär 2,7 kN?</p>',
     facit([(TYN + ', lös ut \\(g\\)', '$$g=\\frac{2\\,700}{720}\\approx3{,}8\\ \\mathrm{m/s^2}'),
            ('Jämför med tabellen', 'Det stämmer med Mars, 3,71 m/s².')], 'Mars.'),
     '<p>Vilken tyngdacceleration ger tyngden 2,7 kN?</p>', ['procedur', 'begrepp'],
     alt=[A('Månen', False, 'På månen blir tyngden 720 · 1,62 ≈ 1,2 kN.'),
          A('Jorden', False, 'På jorden blir tyngden 720 · 9,82 ≈ 7,1 kN.'),
          A('Mars', True, 'Rätt. 720 · 3,71 ≈ 2,7 kN.'),
          A('Jupiter', False, 'Vid Jupiter blir tyngden mycket större än på jorden.')],
     kg='Tyngdaccelerationen är 1,62 m/s² på månen och 3,71 m/s² på Mars.')
kort('4.1066', 'tyngdkraft', *MT, 'robotens massa ur tyngdskillnaden', 3,
     '<p>En robot väger 1 400 N mindre på Mars än på jorden. Vilken massa har roboten?</p>',
     facit([('Skillnaden i tyngd', '$$m\\cdot9{,}82-m\\cdot3{,}71=1\\,400\\ \\mathrm N'),
            ('Lös ut \\(m\\)', '$$m=\\frac{1\\,400}{9{,}82-3{,}71}=\\frac{1\\,400}{6{,}11}\\approx229\\ \\mathrm{kg}')], 'Ungefär 230 kg.'),
     '<p>Skriv tyngden på båda platserna med samma okända massa \\(m\\).</p>', PL, svar=(1400 / (G - 3.71), 'kg', 2),
     kg='Tyngdaccelerationen på Mars är 3,71 m/s².')
kort('4.1067', 'tyngdkraft', *MT, 'tyngdacceleration på en okänd himlakropp', 3,
     '<p>På jorden visar en kraftmätare 7,5 N när en sten hänger i den. På en annan himlakropp visar samma kraftmätare 2,9 N med samma sten. Vilken tyngdacceleration har himlakroppen?</p>',
     facit([(TYN + ' på jorden, lös ut \\(m\\)', '$$m=\\frac{7{,}5}{9{,}82}\\approx0{,}764\\ \\mathrm{kg}'),
            ('Lös ut \\(g\\) på himlakroppen', '$$g=\\frac{2{,}9}{0{,}764}\\approx3{,}8\\ \\mathrm{m/s^2}')], '3,8 m/s².'),
     '<p>Stenens massa är densamma på båda platserna.</p>', PL, svar=(2.9 * G / 7.5, 'm/s²', 2))
kort('4.1068', 'tyngdkraft', *MT, 'antal böcker i en ryggsäck', 3,
     '<p>Elsa orkar bära högst tyngden 150 N i ryggsäcken. Själva ryggsäcken väger 1,2 kg och varje bok väger 0,45 kg. Hur många böcker kan hon som mest ha i ryggsäcken?</p>',
     facit([(TYN + ', lös ut största massan', '$$m=\\frac{150}{9{,}82}\\approx15{,}3\\ \\mathrm{kg}'),
            ('Massan som blir kvar till böcker', '$$\\frac{15{,}3-1{,}2}{0{,}45}\\approx31{,}3')],
           '31 böcker.'),
     '<p>Hur stor massa får ryggsäcken ha totalt? Avrunda antalet böcker nedåt.</p>', PL, svar=(31, None, None))
kort('4.1069', 'tyngdkraft', *MT, 'tyngd på månen ur tyngdskillnaden', 3,
     '<p>På månen väger en person 650 N mindre än på jorden. Hur stor är personens tyngd på månen?</p>',
     facit([('Skillnaden ger massan', '$$m=\\frac{650}{9{,}82-1{,}62}=\\frac{650}{8{,}20}\\approx79{,}3\\ \\mathrm{kg}'),
            (TYN + ' på månen', '$$F_g=79{,}3\\cdot1{,}62\\approx128\\ \\mathrm N')], 'Ungefär 130 N.'),
     '<p>Skillnaden i tyngd beror på skillnaden i tyngdacceleration.</p>', PL, svar=(650 / (G - 1.62) * 1.62, 'N', 2),
     kg='Tyngdaccelerationen på månen är 1,62 m/s².')
kort('4.1070', 'tyngdkraft', *MT, 'samma tyngd på Mars som på jorden', 3,
     '<p>En sten med massan 2,0 kg ligger på jorden. Hur stor massa ska en sten på Mars ha för att få samma tyngd?</p>',
     facit([(TYN + ' på jorden', '$$F_g=2{,}0\\cdot9{,}82=19{,}64\\ \\mathrm N'),
            ('Lös ut massan på Mars', '$$m=\\frac{19{,}64}{3{,}71}\\approx5{,}3\\ \\mathrm{kg}')], '5,3 kg.'),
     '<p>Tyngden ska vara lika. Vilken massa ger den tyngden med Mars tyngdacceleration?</p>', PL, svar=(2.0 * G / 3.71, 'kg', 2),
     kg='Tyngdaccelerationen på Mars är 3,71 m/s².')

# ======================== Newtons andra lag, nivå 1 ========================
kort('4.1080', 'newton2', *FM, 'kundvagnens acceleration', 1,
     '<p>En kundvagn med massan 18 kg påverkas av den resulterande kraften 27 N. Hur stor acceleration får den?</p>',
     facit([(N2L + ', lös ut \\(a\\)', '$$a=\\frac{27}{18}=1{,}5\\ \\mathrm{m/s^2}')], '1,5 m/s².'),
     '<p>Dela kraften med massan.</p>', P, svar=(1.5, 'm/s²', 2))
kort('4.1081', 'newton2', *FM, 'kraften på en hockeypuck', 1,
     '<p>En hockeypuck har massan 0,17 kg. Under skottet får den accelerationen 240 m/s². Hur stor är den resulterande kraften på pucken?</p>',
     facit([(N2L, '$$F_{\\text{res}}=0{,}17\\cdot240\\approx41\\ \\mathrm N')], '41 N.'),
     '<p>Multiplicera massan med accelerationen.</p>', P, svar=(0.17 * 240, 'N', 2))
kort('4.1082', 'newton2', *FM, 'massan för elsparkcykel med förare', 1,
     '<p>En elsparkcykel med förare accelererar med 1,4 m/s² när den resulterande kraften är 126 N. Hur stor är den totala massan?</p>',
     facit([(N2L + ', lös ut \\(m\\)', '$$m=\\frac{126}{1{,}4}=90\\ \\mathrm{kg}')], '90 kg.'),
     '<p>Lös ut massan ur \\(F=ma\\).</p>', P, svar=(90, 'kg', 2))
kort('4.1083', 'newton2', *FM, 'kraften på en tennisboll i en serve', 1,
     '<p>En tennisboll har massan 58 g. Under en serve får bollen accelerationen 3 500 m/s². Hur stor resulterande kraft verkar på bollen?</p>',
     facit([('Gör om massan till kilogram', '$$58\\ \\mathrm g=0{,}058\\ \\mathrm{kg}'),
            (N2L, '$$F_{\\text{res}}=0{,}058\\cdot3\\,500=203\\ \\mathrm N')], 'Ungefär 200 N.'),
     '<p>Massan ska vara i kilogram.</p>', P, svar=(0.058 * 3500, 'N', 2))
kort('4.1084', 'newton2', *FM, 'lastbil som bromsar', 1,
     '<p>En lastbil med massan 12 ton bromsar. Den resulterande kraften bakåt är 36 kN. Hur stor är retardationen?</p>',
     facit([(N2L + ', lös ut \\(a\\)', '$$a=\\frac{36\\,000}{12\\,000}=3{,}0\\ \\mathrm{m/s^2}')], '3,0 m/s².'),
     '<p>Gör om ton till kg och kN till N.</p>', P, svar=(3.0, 'm/s²', 2))
kort('4.1085', 'newton2', *FM, 'flygplan på startbanan', 1,
     '<p>Ett flygplan med massan 75 ton accelererar på startbanan med 2,2 m/s². Hur stor är den resulterande kraften på planet?</p>',
     facit([(N2L, '$$F_{\\text{res}}=75\\,000\\cdot2{,}2=165\\,000\\ \\mathrm N')], '\\(1{,}7\\cdot10^{5}\\) N.'),
     '<p>Ett ton är 1 000 kg.</p>', P, svar=(165000, 'N', 2))
kort('4.1086', 'newton2', *FM, 'dubbel kraft och accelerationen', 1,
     '<p>Den resulterande kraften på en vagn fördubblas. Massan är densamma. Vad händer med vagnens acceleration?</p>',
     facit([(N2L + ': \\(a=\\dfrac{F_{\\text{res}}}{m}\\)', 'Med samma massa är accelerationen proportionell mot kraften.')], 'Accelerationen fördubblas.'),
     '<p>Hur beror \\(a\\) på \\(F\\) när \\(m\\) är densamma?</p>', B,
     alt=[A('Den halveras', False, 'Det gäller om massan fördubblas.'),
          A('Den är densamma', False, 'En större resulterande kraft ger större acceleration.'),
          A('Den fördubblas', True, 'Rätt.'),
          A('Den blir fyra gånger så stor', False, 'Accelerationen är proportionell mot kraften, inte mot kraften i kvadrat.')])
kort('4.1087', 'newton2', *FM, 'samma kraft på olika massor', 1,
     '<p>Två slädar påverkas av lika stora resulterande krafter. Släde A har dubbelt så stor massa som släde B. Hur förhåller sig accelerationerna till varandra?</p>',
     facit([(N2L + ': \\(a=\\dfrac{F_{\\text{res}}}{m}\\)', 'Med samma kraft blir accelerationen mindre om massan är större.')], 'A:s acceleration är hälften så stor som B:s.'),
     '<p>Kraften är densamma. Vad händer med \\(a\\) när \\(m\\) fördubblas?</p>', B,
     alt=[A('A:s acceleration är hälften så stor som B:s', True, 'Rätt.'),
          A('A:s acceleration är dubbelt så stor som B:s', False, 'Större massa ger mindre acceleration.'),
          A('Accelerationerna är lika stora', False, 'Det gäller bara om massorna är lika.'),
          A('A:s acceleration är en fjärdedel av B:s', False, 'Accelerationen är omvänt proportionell mot massan, inte mot massan i kvadrat.')])
kort('4.1088', 'newton2', *FM, 'låda med två horisontella krafter', 1,
     '<p>En låda dras åt två håll på ett golv där friktionen är försumbar.</p>' + fig_kloss_tva_krafter() + '<p>Hur stor acceleration får lådan?</p>',
     facit([('Den resulterande kraften', '$$F_{\\text{res}}=50-20=30\\ \\mathrm N\\ \\text{åt höger}'),
            (N2L + ', lös ut \\(a\\)', '$$a=\\frac{30}{6{,}0}=5{,}0\\ \\mathrm{m/s^2}')], '5,0 m/s² åt höger.'),
     '<p>Börja med att räkna ut den resulterande kraften.</p>', P, svar=(5.0, 'm/s²', 2))
kort('4.1089', 'newton2', *FM, 'heliumballong som släpps', 2,
     '<p>En heliumballong hålls fast och släpps sedan.</p>' + fig_ballong() + '<p>Hur stor acceleration får ballongen precis när den släpps?</p>',
     facit([('Den resulterande kraften uppåt', '$$F_{\\text{res}}=9{,}0-5{,}0=4{,}0\\ \\mathrm N'),
            (TYN + ', lös ut massan', '$$m=\\frac{5{,}0}{9{,}82}\\approx0{,}509\\ \\mathrm{kg}'),
            (N2L + ', lös ut \\(a\\)', '$$a=\\frac{4{,}0}{0{,}509}\\approx7{,}9\\ \\mathrm{m/s^2}')], '7,9 m/s² uppåt.'),
     '<p>Massan får du ur tyngdkraften.</p>', P, svar=(4.0 / (5.0 / G), 'm/s²', 2))
kort('4.1090', 'newton2', *FM, 'cyklist som ökar farten', 1,
     '<p>En cyklist och cykeln har massan 80 kg tillsammans. Farten ökar med 0,60 m/s varje sekund. Hur stor är den resulterande kraften?</p>',
     facit([('Accelerationen', 'Farten ökar med 0,60 m/s per sekund, alltså \\(a=0{,}60\\ \\mathrm{m/s^2}\\).'),
            (N2L, '$$F_{\\text{res}}=80\\cdot0{,}60=48\\ \\mathrm N')], '48 N.'),
     '<p>Vad betyder det att farten ökar med 0,60 m/s varje sekund?</p>', P, svar=(48, 'N', 2))
kort('4.1091', 'newton2', *FM, 'kraften på en stötkula', 1,
     '<p>En kulstötare ger kulan, som har massan 7,26 kg, accelerationen 55 m/s². Hur stor resulterande kraft verkar på kulan?</p>',
     facit([(N2L, '$$F_{\\text{res}}=7{,}26\\cdot55\\approx399\\ \\mathrm N')], 'Ungefär 400 N.'),
     '<p>Multiplicera kulans massa med accelerationen.</p>', P, svar=(7.26 * 55, 'N', 2))
kort('4.1092', 'newton2', *FM, 'hiss som startar uppåt', 1,
     '<p>En hiss med massan 850 kg påverkas av den resulterande kraften 1 700 N uppåt när den startar. Hur stor acceleration har hissen?</p>',
     facit([(N2L + ', lös ut \\(a\\)', '$$a=\\frac{1\\,700}{850}=2{,}0\\ \\mathrm{m/s^2}')], '2,0 m/s² uppåt.'),
     '<p>Det är den resulterande kraften som är given.</p>', P, svar=(2.0, 'm/s²', 2))
kort('4.1093', 'newton2', *FM, 'motorcykel som accelererar', 1,
     '<p>En motorcykel med förare har massan 320 kg. Vilken resulterande kraft behövs för att ge den accelerationen 4,5 m/s²?</p>',
     facit([(N2L, '$$F_{\\text{res}}=320\\cdot4{,}5=1\\,440\\ \\mathrm N')], 'Ungefär 1 400 N.'),
     '<p>Använd \\(F=ma\\) direkt.</p>', P, svar=(1440, 'N', 2))
kort('4.1094', 'newton2', *FM, 'bil som accelererar', 1,
     '<p>En bil med massan 1 350 kg påverkas av den resulterande kraften 4,05 kN framåt. Hur stor är accelerationen?</p>',
     facit([(N2L + ', lös ut \\(a\\)', '$$a=\\frac{4\\,050}{1\\,350}=3{,}0\\ \\mathrm{m/s^2}')], '3,0 m/s².'),
     '<p>Gör om kN till N.</p>', P, svar=(3.0, 'm/s²', 2))


# ---------------------------------------------------------------- inläggning


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    i0, i1 = src.index('['), src.rindex(']') + 1
    arr = json.loads(src[i0:i1])
    ids = {u['id'] for u in arr}
    for u in NY:
        assert u['id'] not in ids, u['id']
    # sista uppgiften i varje område i bankordningen
    sist = {}
    for u in arr:
        sist[u['omr']] = u['id']
    nl = '\r\n' if '\r\n' in src[:2000] else '\n'
    dec = json.JSONDecoder()
    for omr in ('newton2', 'newton3', 'tyngdkraft'):
        nya = [u for u in NY if u['omr'] == omr]
        ankare = sist[omr]
        m = src.index(f'"id": "{ankare}"')
        start = src.rindex('{', 0, m)
        _, slut = dec.raw_decode(src, start)
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('newton2', 'newton3', 'tyngdkraft')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_NEWTON_VARIATION_2026-12-04.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
