"""Ma1a, linjära funktioner. Torrkör utan flagga. --skriv lägger bara till 2.823–2.878."""
import json
import sys
from pathlib import Path
from a_uppgifter_hjalp import m, mt, p, li, facit, delad

FIL = Path(__file__).resolve().parents[1] / 'uppgifterma1.js'
E = 'Egenskaper hos linjära funktioner'
G = 'Linjära funktioner i graf och formel'
V = 'Linjära funktioner i vardagliga sammanhang'
NYA = []
GRUND = m('y=kx+m')


def tal(v):
    return str(v).replace('.', '{,}')


def tecken(v):
    return ('+' if v > 0 else '') + tal(v) if v else ''


def form(k, b, omvand=False):
    x = {1: 'x', -1: '-x', 0: ''}.get(k, tal(k)+'x')
    if omvand and b and x:
        return tal(b) + ('+' if k > 0 else '') + x
    return x + tecken(b) if x else tal(b)


def ek(k, b, omvand=False):
    return m('y='+form(k, b, omvand))


def punkt(x, y):
    return m(f'({x},{y})')


def graf(k, b, a, c):
    """En ruta per enhet. Talen ligger intill axlarna, med vit kontur mot linjen."""
    def X(x):
        return 160 + 29*x

    def Y(y):
        return 160 - 29*y

    def text(x, y, t):
        return (f'<text x="{x}" y="{y}" text-anchor="middle" fill="#192b3e" '
                f'stroke="white" stroke-width="3" paint-order="stroke">{t}</text>')

    assert a < c
    pts = [(x, k*x+b) for x in (a, c)]
    assert all(abs(x) <= 4 and abs(y) <= 4 and int(y) == y for x, y in pts)
    alt = 'Rät linje med markerade punkter ' + ' och '.join(f'({x}, {int(y)})' for x, y in pts)
    s = [f'<span class="fig"><svg viewBox="-8 -8 336 336" width="300" role="img" aria-label="{alt}" '
         'xmlns="http://www.w3.org/2000/svg"><rect x="-6" y="-6" width="332" height="332" rx="8" fill="white"/>',
         '<g font-family="Arial,sans-serif" font-size="13">']
    for i in range(-5, 6):
        s.append(f'<line x1="{X(i)}" y1="15" x2="{X(i)}" y2="305" stroke="#cad6e1"/>')
        s.append(f'<line x1="15" y1="{Y(i)}" x2="305" y2="{Y(i)}" stroke="#cad6e1"/>')
    s.append('<g stroke="#223950" stroke-width="1.6" fill="none">'
             '<path d="M10 160H312M305 156L312 160L305 164"/>'
             '<path d="M160 310V8M156 15L160 8L164 15"/></g>')
    ends = sorted([-5, 5] + ([(-5-b)/k, (5-b)/k] if k else [-5, 5]))
    lo, hi = ends[1:3]
    s.append(f'<line x1="{X(lo):.4f}" y1="{Y(k*lo+b):.4f}" x2="{X(hi):.4f}" y2="{Y(k*hi+b):.4f}" '
             'stroke="#1555b5" stroke-width="2.8"/>')
    for x, y in pts:
        s.append(f'<circle cx="{X(x)}" cy="{Y(y):g}" r="4.6" fill="#a5300c" stroke="white" stroke-width="1.2"/>')
    for i in range(-5, 6):
        if i:
            # Sätt graderingen på andra sidan axeln om linjen annars passerar genom talet.
            rad = 146 if -1 <= k*i+b < 0 else (183 if k*i+b == 0 else 178)
            kol = 175 if -1 <= (i-b)/k < 0 else (138 if i == b else 145)
            if i == b == 1 and k == 2:
                kol = 179  # Lämna plats för −1 på x-axeln.
            s += [text(X(i), rad, str(i).replace('-', '−')), text(kol, Y(i)+4, str(i).replace('-', '−'))]
    s += [text(316, 149, 'x'), text(186, 6, 'y'), '</g></svg></span>']
    return ''.join(s)


def delkort(fr, svar, tips, steg, slut, nivå=1, enhet=None, räknare=False):
    fmt = 'uttryck' if isinstance(svar, str) else 'numeriskt'
    d = dict(t=p(fr), rättSvar=svar, ledtrad=p(tips), s=facit(steg, slut),
             svarFormat=fmt, tolerans=None if fmt == 'uttryck' else 1e-9, niva='E',
             poang='1/0/0', traningsniva=nivå, arbetsinsats=1, miniräknare=räknare, geogebra=False)
    if enhet:
        d['svarEnhet'] = enhet
    return d


def ny(familj, **fält):
    NYA.append(dict(id=f'2.{823+len(NYA)}', kap=2, omr='linjara_funktioner', kurs=['1a'],
                    familj=familj, formaga=['modellering'] if familj == V else ['procedur'],
                    spel=True, självrättning=True, **fält))


def enkel(familj, d, intro=''):
    ny(familj, **{**d, 't': intro+d['t']}, svarstyp=d['svarFormat'])


def tre(familj, intro, delar, tips, kortintro=None):
    assert len(delar) == 3
    dkort = [dict(d, etikett=et, t=(kortintro or intro)+d['t']) for et, d in zip('abc', delar)]
    t = intro + ''.join(p(et+') '+d['t'][3:-4]) for et, d in zip('abc', delar))
    f = {fält: [d.get(fält) for d in delar] for fält in ('rättSvar', 'svarFormat', 'tolerans', 'svarEnhet')}
    if not any(f['svarEnhet']):
        del f['svarEnhet']
    ny(familj, t=t, s=delad([d['s'] for d in delar]), ledtrad=p(tips), niva='E', poang='3/0/0',
       arbetsinsats=2, traningsniva=max(d['traningsniva'] for d in delar),
       miniräknare=any(d['miniräknare'] for d in delar), geogebra=False, spelIntro=kortintro or intro,
       spelDelning='deluppgifter', spelDelar=dkort, svarstyp='flera_delar',
       svarsstruktur='ordnad', svarEtiketter=list('abc'), **f)


def par(familj, t, k, b, tips, steg, nivå):
    ny(familj, t=t, ledtrad=p(tips), niva='E', poang='1/0/0', traningsniva=nivå, arbetsinsats=1,
       miniräknare=False, geogebra=False, svarstyp='flera_delar', svarsstruktur='ordnad',
       svarEtiketter=['k', 'm'], rättSvar=[k, b], svarFormat=['numeriskt']*2, tolerans=[1e-9]*2,
       s=facit(steg, m('k='+tal(k))+' och '+m('m='+tal(b))+'.'))


def las(k, b, typ, omv=False):
    if typ == 'k':
        rad = {1: m('x=1x'), -1: m('-x=-1x'), 0: 'Det finns ingen term med '+m('x')+'.'}.get(k)
        return li('Talet framför '+m('x')+' i '+GRUND, p(rad or 'I '+ek(k,b)+' hör tecknet till talet framför '+m('x')+'.'),
                  mt('k='+tal(k)))
    if typ == 'm':
        return li(m('m')+' är '+m('y')+' när '+m('x=0'), mt('y='+tal(k)+r'\cdot 0'+tecken(b)+'='+tal(b)))
    visa = {1: 'Skriv x som 1 gånger x.', -1: 'Skriv −x som −1 gånger x.',
            0: 'När y är konstant kan vi skriva 0 framför x.'}.get(k)
    if not b:
        visa = 'Det finns inget extra tal. Vi kan lägga till 0.'
    if omv:
        visa = 'Flytta fram termen med x. Tecknet följer med.'
    return [li('Jämför med '+GRUND, p(visa) if visa else '',
               mt('y='+tal(k)+'x'+(tecken(b) or '+0'))),
            li('Läs av k och m', p('Framför x står '+m(tal(k))+'. När '+m('x=0')+
               ' återstår '+m(tal(b))+'.'))]


# 2.823–2.834. Båda värdena i samma kort och två tydligt namngivna svarsrutor.
for k, b, omv, fråga, tips in [
    (2, 3, False, 'Vilka är k- och m-värdena i @?', 'Titta först på talet framför x. Vilket tal står för sig?'),
    (5, 1, False, 'Linjen har formeln @. Bestäm k och m.', 'Jämför formeln med y = kx + m.'),
    (3, -4, False, 'Läs av k och m i @.', 'Ta med tecknet som står framför det sista talet.'),
    (-2, 6, False, 'Vilket k-värde och vilket m-värde har @?', 'Minustecknet framför x-termen hör till k.'),
    (-4, -1, False, 'Bestäm k och m för linjen @.', 'Båda minustecknen behövs. Vilket hör till talet framför x?'),
    (1, 7, False, 'Vad är k och m i @?', 'Du kan skriva x som 1 gånger x.'),
    (-1, 4, False, 'Vad har linjen @ för k-värde och m-värde?', 'Skriv −x som ett tal gånger x.'),
    (6, 0, False, 'Bestäm k-värdet och m-värdet i @.', 'Vad blir y när x är noll?'),
    (0, 3, False, 'En horisontell linje har formeln @. Vad är k och m?', 'Hur mycket ändras y om x ökar med ett steg?'),
    (2, 9, True, 'I @ står talet utan x först. Bestäm k och m.', 'Leta upp x även när det står sist.'),
    (-3, 8, True, 'Vilka värden har k och m i @?', 'Skriv x-termen först och låt dess tecken följa med.'),
    (0.5, -3, False, 'Läs av k-värdet och m-värdet för @.', 'Hela decimaltalet framför x är k-värdet.')
]:
    par(E, p(fråga.replace('@', ek(k, b, omv))), k, b, tips, las(k, b, 'km', omv), 2 if omv or k in (0,-1,.5) else 1)


def ändring(k, b, a, c):
    y1, y2 = int(k*a+b), int(k*c+b)
    dy, dx = y2-y1, c-a
    steg = 'ett steg' if dx == 1 else f'{dx} steg'
    rörelse = 'ökar' if dy > 0 else 'minskar'
    return li('Hur mycket ändras y per steg åt höger?',
              p(f'Från {punkt(a,y1)} till {punkt(c,y2)} ökar x med {steg}. Då {rörelse} y med {abs(dy)}.'),
              mt('k='+tal(k) if dx == 1 else 'k='+tal(dy)+'/'+str(dx)+'='+tal(k)))


def skär(b):
    return li('Läs av där '+m('x=0'), p('Linjen skär y-axeln i '+punkt(0, b)+'.'))


# 2.835–2.842. Enhetssteg, fallande linjer och till sist två steg för en halv.
for k, b, a, c, fr in [
    (1, 2, 0, 1, 'Läs av k och m i grafen.'),
    (2, -3, 0, 1, 'Vilka k- och m-värden har den blå linjen?'),
    (-1, 2, 0, 1, 'Bestäm k och m med hjälp av de två punkterna.'),
    (-2, -1, -1, 0, 'Linjen går nedåt åt höger. Vad är k och m?'),
    (3, 0, 0, 1, 'Linjen går genom origo. Bestäm k-värdet och m-värdet.'),
    (1, -3, 0, 3, 'Vad är k och m för linjen som skär x-axeln vid '+m('x=3')+'?'),
    (0.5, 1, 0, 2, 'Det är två steg i x-led mellan punkterna. Läs av k och m.'),
    (-0.5, 3, 0, 2, 'Vilket k-värde och vilket m-värde visar grafen?')
]:
    par(G, p(fr)+graf(k, b, a, c), k, b,
        'Läs av m på y-axeln. Hur mycket ändras y för varje steg åt höger?',
        [skär(b), ändring(k, b, a, c)], 2 if c-a > 1 or k < 0 else 1)


def kfr(k, b, fr, nivå=1):
    return delkort(fr, k, 'Hur mycket ändras y när x ökar med 1? Titta på talet framför x.',
                   [las(k,b,'k')], m('k='+tal(k))+'.', nivå)


def mfr(k, b, fr, nivå=1):
    return delkort(fr, b, 'Sätt x till noll. Vad står kvar?', [las(k,b,'m')], m('m='+tal(b))+'.', nivå)


def yfr(k, b, x, fr, nivå=1):
    ins = tal(x) if x >= 0 else '('+tal(x)+')'
    y = k*x+b
    steg = [li('Sätt in '+m('x='+tal(x))+' i '+ek(k,b),
               mt('y='+tal(k)+r'\cdot '+ins+tecken(b))),
            li('Lägg till '+str(b) if b>0 else 'Dra bort '+str(-b) if b else 'Beräkna produkten',
               mt('y='+tal(k*x)+tecken(b)+'='+tal(y) if b else 'y='+tal(y)))]
    return delkort(fr, y, 'Byt ut x mot '+str(x)+'. '+('Sätt parentes runt det negativa talet.' if x < 0
                   else 'Börja med multiplikationen.'), steg, m('y='+tal(y))+'.', nivå)


def gk(k,b,a,c,fr):
    return delkort(fr, k, 'Följ linjen åt höger. Hur mycket ändras y per steg?',
                   [ändring(k,b,a,c)], m('k='+tal(k))+'.', 2 if k < 0 or c-a > 1 else 1)


def gm(b,fr):
    return delkort(fr, b, 'Hitta y-axeln. Där är x noll.', [skär(b)], m('m='+tal(b))+'.')


def gy(k,b,x,fr):
    y = k*x+b
    return delkort(fr, y, 'Börja på x-axeln. Gå rakt upp eller ner till linjen.',
                   [li('Läs av vid '+m('x='+tal(x)), p('Gå från punkten '+punkt(x,y)+
                       ' rakt åt sidan till y-axeln.'))], m('y='+tal(y))+'.')


# 2.843–2.848. En och samma linje på bladet, fullständig information på vart och ett av korten.
for k,b,x,omv,intro,fr in [
    (3,2,2,False,'Utgå från @.', ('Vad är k?', 'Vad är m?', 'Vad är y när #?')),
    (4,-2,3,False,'En linje har formeln @.', ('Ange k-värdet.', 'Ange m-värdet.', 'Beräkna y när #.')),
    (-2,5,4,False,'För en linje gäller @.', ('Vilket är k-värdet?', 'Vilket är m-värdet?', 'Vilket y-värde får du när #?')),
    (-1,6,-2,True,'Linjen beskrivs av @.', ('Bestäm k.', 'Bestäm m.', 'Bestäm y för #.'))
]:
    tre(E, p(intro.replace('@',ek(k,b,omv))), [
        kfr(k,b,fr[0],2 if omv else 1), mfr(k,b,fr[1]), yfr(k,b,x,fr[2].replace('#',m('x='+str(x))),2)
    ], 'Jämför med y = kx + m och sätt sedan in det givna x-värdet.')

for k,b,x,fr in [(2,1,-2,'Använd grafen för att svara på frågorna.'),
                 (-1,-2,2,'Den blå linjen går genom de två markerade punkterna.')]:
    tre(G, p(fr)+graf(k,b,0,1), [
        gm(b,'Vilket m-värde har linjen?'),
        gk(k,b,0,1,'Vad är linjens k-värde?'),
        gy(k,b,x,'Läs av y när '+m('x='+str(x))+'.')
    ], 'Varje ruta är ett steg. Leta först upp y-axeln.')


# 2.849–2.854. Tre olika linjer per uppgift. Delarna kan också tränas var för sig.
for typ, instr, rader in [
    ('k','Bestäm k-värdet för varje linje.', [(4,3,False), (-5,2,False), (1,-6,False)]),
    ('m','Läs av m-värdet i varje formel.', [(2,8,False), (3,-7,False), (-4,0,False)]),
    ('k','Vilket k-värde har var och en av linjerna?', [(7,-1,False), (-1,-5,False), (-2,9,True)]),
    ('m','Ange m för var och en av de tre linjerna.', [(5,6,False), (-2,-4,False), (3,-8,True)])
]:
    ds = []
    for i,(k,b,omv) in enumerate(rader):
        d = (kfr if typ == 'k' else mfr)(k,b,ek(k,b,omv),2 if i==2 else 1)
        ds.append(d)
    tre(E,p(instr),ds,ds[0]['ledtrad'][3:-4],p(f'Bestäm {typ}-värdet för linjen.'))

for x, rader in [(2,[(1,5),(3,-1),(-4,7)]),(-1,[(1,4),(2,-5),(-3,-2)])]:
    intro = 'Vad blir y i varje formel när '+m('x=2')+'?' if x==2 else 'Sätt in '+m('x=-1')+' i linjernas formler. Beräkna y.'
    tre(E,p(intro),
        [yfr(k,b,x,ek(k,b),2 if x < 0 or k < 0 else 1) for k,b in rader],
        'Sätt in samma x-värde i alla tre formlerna.',p('Vad blir y när '+m('x='+str(x))+'?'))


# 2.855–2.858. x = 0 finns i varje tabell. I sista tabellen är steget två.
for k,b,a,steg,fr in [
    (2,4,0,1,'Tabellen visar en rät linje.'),
    (-1,5,0,1,'Värdena i tabellen hör till en fallande linje.'),
    (3,-2,-1,1,'Här är tre punkter på samma räta linje.'),
    (2,-1,0,2,'Tabellen hör till en rät linje. Här ökar x med två steg i taget.')
]:
    xs = [a+i*steg for i in range(3)]
    def rad(namn, värden):
        return '<tr><th scope="row">'+namn+'</th>'+''.join('<td>'+str(v).replace('-', '−')+'</td>' for v in värden)+'</tr>'
    tab = '<table class="data"><tbody>'+rad('x',xs)+rad('y',[k*x+b for x in xs])+'</tbody></table>'
    x = xs[-1]+steg
    tre(G,p(fr)+tab,[
        delkort('Vad är m?', b, 'Leta upp kolumnen där x är noll.',
                [li('Läs av där '+m('x=0'), p('I samma kolumn står '+m('y='+tal(b))+'.'))], m('m='+tal(b))+'.'),
        delkort('Vilket k-värde har linjen?', k, 'Jämför de två första kolumnerna. Hur många steg ökar x?',
                [ändring(k,b,a,a+steg)], m('k='+tal(k))+'.', 2 if steg==2 or k<0 else 1),
        delkort('Vad blir y när '+m('x='+tal(x))+'?', k*x+b, 'Fortsätt tabellen en kolumn till.',
                [li('Från '+m('x='+str(xs[-1]))+' till '+m('x='+str(x)),
                    p('För varje ny kolumn '+('ökar' if k>0 else 'minskar')+' y med '+str(abs(k*steg))+'.'),
                    mt('y='+tal(k*xs[-1]+b)+tecken(k*steg)+'='+tal(k*x+b)))], m('y='+tal(k*x+b))+'.',2)
    ], 'Leta efter x = 0. Jämför sedan två kolumner bredvid varandra.')


# 2.859–2.866. Ett enda tal per fråga.
for k,b,x,fr in [(2,5,3,'Vad blir y i @ när #?'), (5,-3,2,'Sätt in # i @. Vilket y-värde får du?'),
                 (-3,10,4,'Linjen har formeln @. Beräkna y för #.'), (4,1,-2,'När #, vad är då y i @?')]:
    enkel(E,yfr(k,b,x,fr.replace('@',ek(k,b)).replace('#',m('x='+str(x))), 2 if k<0 or x<0 else 1))

for k,b,a,c,d in [
    (1,-1,0,1,gy(1,-1,4,'Vilket y-värde har linjen vid '+m('x=4')+'?')),
    (-2,1,0,1,gy(-2,1,-1,'Läs av y i grafen när '+m('x=-1')+'.')),
    (2,-2,0,1,gk(2,-2,0,1,'Hur stort är k-värdet för den stigande linjen?')),
    (-1,4,0,2,gm(4,'Vilket m-värde har linjen i figuren?'))
]:
    enkel(G,d,graf(k,b,a,c))


# 2.867–2.878. Från pris till formel, från formel till pris och tre frågor om samma kostnad.
def formelfråga(k,b,fr,steg1,steg2,tips):
    return delkort(fr, f'y={k}*x+{b}', tips,
                   [li(steg1,p(f'Den fasta avgiften är {b} kr. Den betalas en gång.')),
                    li(steg2,mt(f'y={k}x+{b}'))],ek(k,b)+'.',2)


enkel(V,formelfråga(450,300,'Skriv en formel för priset y kr för x timmars arbete.',
    'Framkörningen', 'Arbetet kostar '+m('450x')+' kr',
    'Vad betalar du en gång? Vad betalar du för varje timme?'),
    p('En snickare tar 300 kr för att köra ut och 450 kr per timme.'))

enkel(V,formelfråga(80,50,'Hur kan du räkna ut priset y kr för x timmar? Skriv en formel.',
    'Startavgiften för kajaken','Hyran för x timmar är '+m('80x')+' kr före startavgiften',
    'Vilket av beloppen ska du multiplicera med antalet timmar?'),
    p('När du hyr en kajak betalar du 80 kr i timmen och en startavgift på 50 kr.'))

enkel(V,formelfråga(20,90,'Skriv en formel för priset y kr för tryck på x tröjor.',
    'Avgiften för att göra i ordning trycket','Tryck på x tröjor kostar '+m('20x')+' kr utöver avgiften',
    'Räkna först ut vad själva trycket kostar för x tröjor.'),
    p('Ett tryckeri tar 90 kr i startavgift för en beställning och 20 kr för varje tröja som trycks.'))

enkel(V,formelfråga(12,40,'Skriv en formel för resans pris y kr om du åker x kilometer.',
    'Avgiften när resan börjar','Sträckan kostar '+m('12x')+' kr',
    'För varje kilometer tillkommer samma belopp. Vad blir det för x kilometer?'),
    p('En taxi tar 40 kr i startavgift. Varje kilometer kostar 12 kr.'))


def prisdel(k,b,fr,per,namn,fast=False):
    if fast:
        return delkort(fr,b,'Vilket belopp är kvar när x är noll?',
                       [li('Den fasta delen av priset',p(f'{b} kr ingår en gång oavsett {namn}.'),
                           mt(f'y={k}'+r'\cdot 0+'+str(b)+'='+str(b)))],f'{b} kr.',enhet='kr')
    return delkort(fr,k,'Vilket tal multipliceras med x?',
                   [li('Priset per '+per,p('I '+m(str(k)+'x')+' multipliceras '+namn+f' med {k}.'))],
                   f'{k} kr per {per}.',enhet='kr')


enkel(V,prisdel(520,250,'Vad tar snickaren per timme?','timme','antalet timmar'),
      p('En snickare räknar ut priset y kr för x timmar med formeln '+ek(520,250)+'.'))
enkel(V,prisdel(60,150,'Hur stor är den fasta avgiften?','dag','antalet dagar',True),
      p('För att hyra en borrmaskin i x dagar betalar du y kr. Priset är '+ek(60,150,True)+'.'))
enkel(V,prisdel(35,100,'Vad kostar varje extra timme?','timme','antalet timmar'),
      p('Att hyra en cykel i x timmar kostar y kr enligt '+ek(35,100,True)+'.'))
enkel(V,prisdel(8,65,'Hur mycket kostar själva leveransen?','låda','antalet lådor',True),
      p('En butik tar betalt för leverans och för varje flyttlåda. Priset y kr för x lådor med leverans ges av '+ek(8,65)+'.'))


def total(k,b,x,fr,verktyg=False):
    summa = k*x+b
    return delkort(fr,summa,'Ta priset per timme gånger antalet timmar. Lägg till den fasta avgiften en gång.',
                   [li(f'Kostnaden för {x} timmar',mt(f'{k}'+r'\cdot '+str(x)+'='+str(k*x)+r'\ \mathrm{kr}')),
                    li('Lägg till den fasta avgiften',mt(f'{k*x}+{b}={summa}'+r'\ \mathrm{kr}'))],
                   f'{summa:,} kr.'.replace(',','\u00a0'),2,'kr',verktyg)


tre(V,p('En målare tar 200 kr i fast avgift och 400 kr per timme.'),[
    delkort('Vad kostar en timmes arbete utan den fasta avgiften?',400,'Leta efter priset per timme.',
            [li('En timmes arbete',p('Timpriset är 400 kr. Avgiften på 200 kr tillkommer separat.'))],'400 kr.',enhet='kr'),
    total(400,200,3,'Vad blir hela priset för 3 timmars arbete?'),
    formelfråga(400,200,'Skriv en formel för hela priset y kr för x timmar.',
                'Avgiften för besöket','Lägg till '+m('400x')+' kr för arbetet','Vilken del av priset ska du multiplicera med x?')
], 'Avgiften för besöket är densamma oavsett hur lång tid arbetet tar.')

tre(V,p('En bilverkstad tar y kr för x timmars arbete. Priset ges av '+ek(600,350,True)+'.'),[
    prisdel(600,350,'Vad är den fasta avgiften?','timme','antalet timmar',True),
    prisdel(600,350,'Vad kostar arbetet per timme?','timme','antalet timmar'),
    total(600,350,2,'Hur mycket kostar besöket om arbetet tar 2 timmar?')
], 'I formeln står den fasta avgiften först.')

tre(V,p('Du hyr en släpvagn. Det kostar 75 kr i startavgift och 45 kr per timme.'),[
    total(45,75,1,'Vad kostar det totalt att hyra släpvagnen i en timme?'),
    formelfråga(45,75,'Skriv en formel för kostnaden y kr när du hyr släpvagnen i x timmar.',
                'Startavgiften','Hyran blir '+m('45x')+' kr plus startavgiften',
                'Vilket belopp ändras med antalet timmar?'),
    total(45,75,6,'Hur mycket betalar du för 6 timmar?',True)
], 'Startavgiften betalar du bara en gång.')

tre(V,p('En snickare tar y kr för x timmars arbete enligt '+ek(500,300)+'.'),[
    prisdel(500,300,'Vad kostar varje arbetstimme?','timme','antalet timmar'),
    total(500,300,4,'Hur mycket betalar du för 4 timmars arbete?'),
    delkort('Fakturan är på 1\u00a0800 kr. Hur många timmar har snickaren arbetat?',3,
            'Börja med att dra bort den fasta avgiften från fakturan.',
            [li('Priset för arbetet',mt(r'1800-300=1500\ \mathrm{kr}')),
             li('Antalet timmar med 500 kr per timme',mt('x=1500/500=3'))],'3 timmar.',2,'h')
], 'Skilj på den fasta avgiften och priset per arbetstimme.')


def bygg():
    assert len(NYA) == 56
    with FIL.open(encoding='utf-8', newline='') as fh:
        src = fh.read()
    start, slut = src.index('['), src.rindex(']')
    gamla = json.loads(src[start:slut+1])
    ids = {q['id'] for q in NYA}
    assert len(ids) == len(NYA)
    finns = [q for q in gamla if q['id'] in ids]
    if finns:
        assert finns == NYA, 'Ett id är upptaget eller har redigerats. Inget skrivs över.'
        print('Redan infört.')
        return
    nl = '\r\n' if '\r\n' in src else '\n'
    nya = json.dumps(NYA,ensure_ascii=False,indent=2)[2:-2].replace('\n',nl)
    ut = src[:slut].rstrip()+','+nl+nya+nl+src[slut:]
    assert json.loads(ut[start:ut.rindex(']')+1]) == gamla+NYA
    print(len(NYA), 'nya uppgifter,',sum(len(q.get('spelDelar',[q])) for q in NYA),'kort')
    if '--skriv' in sys.argv:
        with FIL.open('w',encoding='utf-8',newline='') as fh:
            fh.write(ut)


if __name__ == '__main__':
    bygg()
