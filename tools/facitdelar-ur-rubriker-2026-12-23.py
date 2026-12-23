# Omgång 65: facit där delarna bara märktes med "a)" i rubrikerna och svaren stod hopskrivna sist.
# Varje del får eget märke (facit-del) och egen svarsrad. Steg före a) är gemensamma och står först.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

LI = re.compile(r'<li>(?:(?!</?li\b).)*</li>', re.S)
RUB = re.compile(r'<p class="facit-rubrik">\s*(?:([a-h])\)\s*)?')
SVAR = re.compile(r'<p class="facit-svar"><strong>Svar:</strong>(.*?)</p>', re.S)
HEL = re.compile(r'^(<div class="facit-v2 facit-stegvis">)<ol class="facit-steglista" role="list">(.*)</ol>(<p class="facit-svar">.*?</p>)(</div>(?:<span class="fig">[^<]*</span>)?)$', re.S)
KVAR = {('ma1', '7.86')}  # b) bygger på c), så ordningen a, c, b är avsiktlig


def steg(rubrik, *kropp):
    ut = f'<li><p class="facit-rubrik">{rubrik}</p>'
    for k in kropp:
        ut += f'<div class="facit-matte">{k}</div>' if k.startswith('\\[') else f'<p>{k}</p>'
    return ut + '</li>'


GRAF = ('b) och c) Se värdetabellen och grafen ovan.', 'b) Se värdetabellen ovan. c) Se grafen ovan.')
# Byten i facit innan det delas upp.
FORE = {
 'ma1': {u: [GRAF] for u in ('2.668', '2.714', '2.721', '2.727', '2.734')} | {
  '5.35': [('b) 0,64, c)', 'a) Trädet har de fyra vägarna TT, TM, MT och MM. b) 0,64 c)')],
 },
 'mato1': {
  '1.03': [('facit-rubrik">Uttrycket är odef', 'facit-rubrik">a) Uttrycket är odef')],
  '1.582': [('</strong> 0,99', '</strong> a) \\(\\dfrac1x-\\dfrac1{x+1}=\\dfrac1{x(x+1)}\\) b) 0,99'), (' med hjälp av a)', ' med sambandet \\(\\dfrac1{x(x+1)}=\\dfrac1x-\\dfrac1{x+1}\\)')],
  '3.328': [(steg('a) Förflyttning med tecken, b) sträcka utan', '\\[4-1=3\\ \\text{m},\\qquad 4+1=5\\ \\text{m}\\]'),
             steg('a) Förflyttning: arean under axeln räknas negativ', '\\[4-1=3\\ \\text{m}\\]') + steg('b) Sträcka: båda areorna räknas positiva', '\\[4+1=5\\ \\text{m}\\]'))],
  '3.556': [(steg('a) Förflyttning med tecken, b) sträcka utan', '\\[10-2=8\\ \\text{m},\\qquad 10+2=12\\ \\text{m}\\]'),
             steg('a) Förflyttning: arean under axeln räknas negativ', '\\[10-2=8\\ \\text{m}\\]') + steg('b) Sträcka: båda areorna räknas positiva', '\\[10+2=12\\ \\text{m}\\]'))],
  '3.424': [(steg("a) Växande där \\(F'\\gt0\\), b) avtagande där \\(F'\\lt0\\)", '\\(F\\) är växande för \\(x\\le1\\) och \\(x\\ge3\\) och avtagande för \\(1\\le x\\le3\\).'),
             steg("a) \\(F\\) är växande där \\(F'(x)\\gt0\\)", "Tabellen har plustecken före \\(x=1\\) och efter \\(x=3\\).") + steg("b) \\(F\\) är avtagande där \\(F'(x)\\lt0\\)", 'Tabellen har minustecken mellan \\(x=1\\) och \\(x=3\\).'))],
  '3.416': [("facit-rubrik\">\\(f=F'\\) är lutningen", "facit-rubrik\">a) \\(f=F'\\) är lutningen"), ('<p>a) \\(f(x)=0\\) där', '<p>\\(f(x)=0\\) där')],
 },
}


def linjer(s):
    """Rita och läs av: figuren hör till a), skärningspunkten till b)."""
    fig = re.search(r'<span class="fig[^"]*">.*?</span>', s, re.S)
    if not fig or 'Graferna skär varandra i' not in s:
        return s
    s = s.replace(fig.group(0), '')
    i = s.index('<li><p class="facit-rubrik">b)')
    s = s[:i][:-len('</li>')] + fig.group(0) + '</li>' + s[i:]
    return s.replace('</strong> Graferna skär varandra i', '</strong> a) Se graferna ovan. b) Graferna skär varandra i')


def svaren(text):
    matte = []
    t = re.sub(r'\\\(.*?\\\)', lambda m: matte.append(m.group(0)) or f'\u0001{len(matte) - 1}\u0002', text, flags=re.S)
    bitar = re.split(r'(?:^|(?<=[\s,.;\u0002]))([a-h])\)\s', t.replace('&nbsp;', ' '))
    if bitar[0].strip():
        return None
    ut = {}
    for m, b in zip(bitar[1::2], bitar[2::2]):
        b = re.sub(r'[\s,;]+$', '', b).strip()
        b = b[:1].upper() + b[1:] if re.match(r'[a-zåäö]{2}', b) else b
        ut[m] = re.sub('\u0001(\\d+)\u0002', lambda x: matte[int(x.group(1))], b)
    return ut


def dela(kurs, uid, s):
    if (kurs, uid) in KVAR or 'facit-del' in s or not re.search(r'facit-rubrik">\s*[a-h]\)', s):
        return s
    for a, b in FORE.get(kurs, {}).get(uid, []):
        assert a in s, (kurs, uid, a)
        s = s.replace(a, b)
    s = linjer(s)
    svg = []
    s2 = re.sub(r'<svg.*?</svg>', lambda m: svg.append(m.group(0)) or f'\u0003{len(svg) - 1}\u0004', s, flags=re.S)
    m = HEL.match(s2)
    if not m:
        return 'FORM'
    li = LI.findall(m.group(2))
    if ''.join(li) != m.group(2):
        return 'STEG'
    sv = svaren(SVAR.match(m.group(3)).group(1).strip())
    gem, del_, nu = [], {}, None
    for x in li:
        r = RUB.search(x)
        if r.group(1):
            nu = r.group(1)
        x = RUB.sub('<p class="facit-rubrik">', x, count=1)
        x = re.sub(r'(<p class="facit-rubrik">)([a-zåäö])(?=[a-zåäö])', lambda y: y.group(1) + y.group(2).upper(), x)
        (gem if nu is None else del_.setdefault(nu, [])).append(x)
    if not sv or list(sv) != sorted(del_) or list(del_) != sorted(del_):
        return f'SVAR {list(del_)} {sv}'
    ol = lambda r: '<ol class="facit-steglista" role="list">' + ''.join(r) + '</ol>'
    ut = m.group(1) + (ol(gem) if gem else '')
    for k in del_:
        ut += (f'<div class="facit-del"><span class="facit-mark">{k})</span><div class="facit-arbete">{ol(del_[k])}'
               f'<p class="facit-svar"><strong>Svar:</strong> {sv[k]}</p></div></div>')
    return re.sub('\u0003(\\d+)\u0004', lambda x: svg[int(x.group(1))], ut + m.group(4))


def main(skriv):
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        n = 0
        for gammal in list(k.bank):
            s = gammal.get('s')
            if not isinstance(s, str):
                continue
            ny = dela(kurs, gammal['id'], s)
            if ny == s:
                continue
            if not ny.startswith('<div'):
                print('EJ', kurs, gammal['id'], ny)
                continue
            q = k.kopia(gammal['id'])
            q['s'] = ny
            n += 1
            if '--ex' in sys.argv:
                print(kurs, gammal['id'], ' || '.join(re.sub(r'<[^>]+>', '', x) for x in SVAR.findall(ny)))
            k.byt(q)
        print(kurs, n)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
